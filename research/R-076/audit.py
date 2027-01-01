"""R-076 fixed short carry. Pass R-013 and reproduced R-075 directories."""
import csv,hashlib,json,math,sys
from datetime import date
from collections import Counter,defaultdict
from statistics import mean
from pathlib import Path
import numpy as np

if not __debug__: raise RuntimeError('Assertions required')
out=Path(__file__).resolve().parent
archive,ref=map(Path,sys.argv[1:])
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def verify(root,manifest):
    for line in manifest.strip().splitlines():
        h,name=line.split()
        assert name==Path(name).name and digest(root/name)==h,name

verify(ref,"""d8b3f91e0d507cc051855dc6fdc292c45da6686ae12de39cdecb02649dc4f16a  audit.py
e480abe02abeb83bf5904dee9ea6bdc154489bc9f87f14d640b35246adc47fa1  inputs.sha256
5321e65e05d65efce0ac7583abc5d4cb79859a2ff61257bc6adf049c559ac12f  intervals.csv
1ab7203bcdb72bba5fcff21788c50eea17868c4ea1f20edc3273dac67795fe24  metrics.csv
a5566a6a7a991ae64f121dd138991807b5befcf9a184c8642c71fb092b1b184a  monthly.csv
9c315754bfb9a124df0e947bb22b011843e26a981f534e2255c286c6070be72c  migrations.csv
6c7ba14fa100a28a84b08e9d125f24ca47abeecafdf28857a038f5615bd7bb4f  tables.md
cc30db82b7a2e265b852668f015d8dfe78053fecc197cc02e2fea7d4b71a0a99  local.sha256""")
verify(ref,(ref/'local.sha256').read_text())
verify(archive,(ref/'inputs.sha256').read_text())
dates=json.loads((archive/'frozen.json').read_text())['sessions']
ix={d:i for i,d in enumerate(dates)}
def read(path):
    with path.open() as f: return list(csv.DictReader(f))

def write(name,records):
    with (out/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in records for k in r)),lineterminator='\n')
        w.writeheader()
        w.writerows(records)


def schedule(label,count):
    rows=[]
    for j in range((count+999)//1000):
        for a in read(ref/f'{label}-{j}.csv'):
            r={k:a[k] for k in ('ticker','side','signal','auction','base_status')}
            for field in ('status','exit','net','gap','gap_extra','both','reward_pct','reward_risk','entry_touch','overlap'):
                x=a['cover_'+field]
                if field in ('gap','both','entry_touch','overlap'): x=int(x) if x else None
                elif field not in ('status','exit'): x=float(x) if x else None
                for arm in ('cover','carry'): r[arm+'_'+field]=x
            e=a['auction']
            d=r['cover_exit']
            filled=r['cover_status']!='S'
            assert filled==bool(d) and ix[e]==ix[r['signal']]+1
            elapsed=(date.fromisoformat(d)-date.fromisoformat(e)).days if filled else 0
            assert elapsed>=0
            days=elapsed if a['side']=='SHORT' else 0
            cost=3.0*days/360
            r.update(entry=a['entry'],price=a['cover_price'],calendar_days=elapsed,short_days=days,
                debit=cost,carry_net=r['cover_net']-cost,charged=days>0)
            r['gross']=0.
            if filled:
                g=1 if r['side']=='LONG' else -1
                r['gross']=100*g*(float(r['price'])/float(r['entry'])-1)
                assert math.isclose(r['gross']-.1-cost,r['carry_net'],abs_tol=1e-10)
                if r['cover_status']=='C':
                    assert g==-1 and d==a['partial_date'] and float(a['target'])<float(r['price'])==.95*float(r['entry'])
            if not days: assert r['carry_net']==r['cover_net']
            rows.append(r)
    assert len(rows)==count==len({(r['ticker'],r['side'],r['signal']) for r in rows})
    write(label+'-ledger.csv',rows)
    return rows

full=schedule('full',3704)
reset=schedule('reset',2447)
def panels():
    yield 'Full',full,'2022-12','2026-12'
    yield 'Earlier',[r for r in full if r['signal']<'2024-12-16'],'2022-12','2024-12'
    yield 'Recent',[r for r in full if r['signal']>='2024-12-16'],'2024-12','2026-12'
    yield 'Reset',reset,'2024-12','2026-12'
    yield 'Development',[r for r in reset if r['signal']<'2026'],'2024-12','2025-12'
    yield 'Validation',[r for r in reset if r['signal']>='2026'],'2026-01','2026-12'
def month(d): return 12*int(d[:4])+int(d[5:7])-1
def div(x,y): return x/y if y else None
def dd(rows,arm,day):
    daily=defaultdict(float)
    for r in rows:
        daily[r[day]]+=r[arm+'_net']*.01
    assert math.isclose(sum(daily.values()),sum(r[arm+'_net'] for r in rows)*.01,abs_tol=1e-9)
    level=peak=worst=0
    for d in sorted(daily):
        level+=daily[d]
        peak=max(peak,level)
        worst=max(worst,peak-level)
    return worst

def measure(group,arm,m):
    status,net,ex=[arm+'_'+x for x in ('status','net','exit')]
    x=[r for r in group if r[status]!='S']
    n=len(x)
    w,l,e=[sum(r[status]==s for r in x) for s in 'WLE']
    c=sum(r[status]=='C' for r in x)
    assert w+l+e+c==n
    positive=sum(r[net]>0 for r in x)
    negative=sum(r[net]<0 for r in x)
    def avg(test):
        v=[r[net] for r in x if test(r)]
        return mean(v) if v else None
    losses=sorted(-r[net] for r in x if r[net]<0)
    total=sum(r[net] for r in x)
    events=Counter()
    for r in x:
        events[r['auction'],0]+=1
        events[r[ex],1]-=1
    peak=active=0
    for k in sorted(events):
        active+=events[k]
        peak=max(peak,active)
    return dict(eligible=len(group),fills=n,skips=len(group)-n,W=w,L=l,E=e,C=c,shadow_hits=sum(r['base_status']=='W' for r in x),
        positive_expiry=sum(r[status]=='E' and r[net]>0 for r in x),
        negative_expiry=sum(r[status]=='E' and r[net]<0 for r in x),
        gap_rate=100*sum(r[arm+'_gap'] for r in x)/len(x) if x else None,
        dual_rate=100*sum(r[arm+'_both'] for r in x)/len(x) if x else None,
        gaps=sum(r[arm+'_gap'] for r in x),ambiguous=sum(r[arm+'_both'] for r in x),
        mean_gap_net=avg(lambda r:r[arm+'_gap']),worst_gap_extra=max((r[arm+'_gap_extra'] for r in x),default=None),
        gap_extra_sum=sum(r[arm+'_gap_extra'] for r in x),mean_dual_net=avg(lambda r:r[arm+'_both']),
        worst_dual_net=min((r[net] for r in x if r[arm+'_both']),default=None),
        flat=n-positive-negative,flat_pct=div(100*(n-positive-negative),n),negative_pct=div(100*negative,n),
        negative_hits=sum(r[status]=='W' and r[net]<0 for r in x),
        zero_hits=sum(r[status]=='W' and r[net]==0 for r in x),
        mean_reward_pct=div(sum(r[arm+'_reward_pct'] for r in x),n),
        mean_rr=div(sum(r[arm+'_reward_risk'] for r in x),n),
        avg_expiry=avg(lambda r:r[status]=='E'),
        worst_expiry=min((r[net] for r in x if r[status]=='E'),default=None),
        worst_net=min((r[net] for r in x),default=None),
        loss_p95=losses[int(.95*(len(losses)-1))] if losses else None,
        loss_p99=losses[int(.99*(len(losses)-1))] if losses else None,
        target_fill=div(100*w,n),target_eligible=div(100*w,len(group)),decided=div(100*w,w+l),
        positive=positive,negative=negative,positive_pct=div(100*positive,n),
        avg_target=avg(lambda r:r[status]=='W'),avg_stop=avg(lambda r:r[status]=='L'),
        avg_positive=avg(lambda r:r[net]>0),avg_negative=avg(lambda r:r[net]<0),
        mean_fill=div(total,n),mean_eligible=div(total,len(group)),net_sum=total,months=m,
        empty_months=m-len({r['signal'][:7] for r in x}),per_month=n/m,
        mean_bars=div(sum(ix[r[ex]]-ix[r['signal']] for r in x),n),
        entry_touches=sum(r[arm+'_entry_touch'] for r in x),overlap=sum(r[arm+'_overlap'] for r in x),peak_slots=peak,
        dd_signal=dd(x,arm,'signal'),dd_exit=dd(x,arm,ex))

days={'Full':dates[-1008:],'Earlier':dates[-1008:-504],'Recent':dates[-504:],'Reset':dates[-504:],
      'Development':[d for d in dates[-504:] if d<'2026'],'Validation':[d for d in dates[-504:] if d>='2026']}
def bootstrap(group,period,arm):
    sessions=days[period]
    pos={d:j for j,d in enumerate(sessions)}
    cohort=np.zeros((len(sessions),5))
    for r in group:
        cohort[pos[r['signal']]]+=[1,r['base_status']!='S',int(r['carry_status']=='W')-int(r[arm+'_status']=='W'),
            int(r['carry_net']>0)-int(r[arm+'_net']>0),r['carry_net']-r[arm+'_net']]
    prefix=np.vstack((np.zeros(5),cohort.cumsum(axis=0)))
    rng=np.random.default_rng(10076)
    draws=np.zeros((12000,5))
    for start in range(0,len(sessions),63):
        j=rng.integers(len(sessions)-62,size=12000)
        draws+=prefix[j+min(63,len(sessions)-start)]-prefix[j]
    n,f,h,p,x=draws.T
    result={}
    with np.errstate(divide='ignore',invalid='ignore'):
        for name,diff in zip(fields,(100*h/f,100*p/f,x/f,x/n)):
            vals=diff[np.isfinite(diff)]
            result[name+'_undefined']=len(diff)-len(vals)
            result[name+'_lo'],result[name+'_hi']=np.quantile(vals,[.025,.975]) if len(vals) else (None,None)
    return result
fields=('target_fill','positive_pct','mean_fill','mean_eligible')

metrics=[]
monthly=[]
intervals=[]
costs=[]
for period,rows,start,end in panels():
    m=month(end)-month(start)+1
    for side in ('Both','LONG','SHORT'):
        group=[r for r in rows if side=='Both' or side==r['side']]
        for subset in ('all','charged','uncharged'):
            key=dict(period=period,side=side,subset=subset)
            sample=[r for r in group if subset=='all' or r['charged']==(subset=='charged')]
            a,b=[measure(sample,k,m) for k in ('cover','carry')]
            for arm,stat in [('cover',a),('carry',b)]:
                metrics.append(dict(**key,arm=arm,**stat,per_original=stat['net_sum']/len(group)))
            assert all(a[k]==b[k] for k in ('W','L','E','C','fills','peak_slots','target_fill','mean_bars'))
            charged=[r for r in sample if r['charged']]
            nights=sum(r['short_days'] for r in charged)
            debit=math.fsum(r['debit'] for r in charged)
            assert math.isclose(debit,nights/120,abs_tol=1e-10)
            assert abs(a['net_sum']-debit-b['net_sum'])<1e-8
            active=len({r['signal'][:7] for r in charged})
            costs.append(dict(**key,overnight=len(charged),active=active,days=nights,debit=debit,
                notional_days=.01*nights,portfolio_debit_pp=.01*debit,
                before=a['net_sum'],after=b['net_sum'],wins_lost=a['positive']-b['positive'],
                break_even_pct=div(a['net_sum']*360,nights),
                status='undefined_no_days' if not nights else 'already_negative' if a['net_sum']<0 else 'defined'))
            for idx in range(month(start),month(end)+1):
                ym=f'{idx//12:04}-{idx%12+1:02}'
                sub=[r for r in sample if r['signal'][:7]==ym]
                booked=[r for r in charged if r['cover_exit'][:7]==ym]
                monthly.append(dict(**key,month=ym,keys=len(sub),fills=sum(bool(r['cover_exit']) for r in sub),
                    overnight=sum(r['charged'] for r in sub),days=sum(r['short_days'] for r in sub),
                    before=sum(r['cover_net'] for r in sub),after=sum(r['carry_net'] for r in sub),
                    signal_debit=sum(r['debit'] for r in sub),exit_debit=sum(r['debit'] for r in booked)))
            # Earlier signals can have exits after the panel's last signal month.
            for ym in sorted({r['cover_exit'][:7] for r in charged if r['cover_exit'][:7]>end}):
                monthly.append(dict(**key,month=ym,keys=0,fills=0,overnight=0,days=0,before=0,after=0,
                    signal_debit=0,exit_debit=sum(r['debit'] for r in charged if r['cover_exit'][:7]==ym)))
            diff={k:b[k]-a[k] if a['fills'] else None for k in fields}
            if a['fills']:
                diff.update(positive_pass=diff['positive_pct']>=-.5,target_pass=diff['target_fill']==0,
                    net_pass=b['mean_fill']>0 and b['mean_eligible']>0,sample_pass=len(charged)>=100 and active>=6)
                for k in ('dd_signal','dd_exit','loss_p95','loss_p99'):
                    if a[k] is not None and b[k] is not None:
                        diff[k+'_relative']=div(100*(b[k]-a[k]),a[k])
                        diff[k+'_pass']=b[k]<=1.1*a[k]+1e-10
            intervals.append(dict(**key,versus='cover',**diff,**bootstrap(sample,period,'cover')))

for name,records in [('metrics',metrics),('monthly',monthly),('intervals',intervals),('costs',costs)]:
    write(name+'.csv',[{k:round(v,8) if isinstance(v,float) else v for k,v in row.items()} for row in records])
control={(r['period'],r['side']):r for r in read(ref/'metrics.csv') if r['arm']=='cover' and r['subset']=='all'}
assert len(control)==18
for r in read(out/'metrics.csv'):
    if r['arm']=='cover' and r['subset']=='all':
        assert r==control[r['period'],r['side']]
assert control['Full','Both']['fills']=='3702' and control['Full','Both']['C']=='547'
assert control['Validation','Both']['C']=='195'
print('18 matched control panels')
def table(labels):
    return [labels,'|'.join(['---']*len(labels.split('|')))]
def fmt(v):
    return '—' if v is None else f'{v:.3f}' if isinstance(v,float) else str(v)

panel=table('Period|Side|Group|Arm|Keys|Fills|5% exits|SMA20|Stops|Expiry|SMA20 %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %')
paired=table('Period|Side|Group|Versus|SMA20 Δ|Positive Δ|Net/fill Δ|Net/key Δ')
for r in metrics:
    panel.append('|'.join(fmt(r[k]) for k in ('period','side','subset','arm','eligible','fills','C','W','L','E',*fields,'dd_signal','dd_exit')))
for d in intervals:
    paired.append('|'.join([d[k] for k in ('period','side','subset','versus')]+[fmt(d[k])+' ['+fmt(d[k+'_lo'])+', '+fmt(d[k+'_hi'])+']' for k in fields]))
(out/'tables.md').write_text('## Outcomes\n\n'+'\n'.join(panel)+'\n\n## Paired differences\n\n'+'\n'.join(paired)+'\n')
with (out/'local.sha256').open('w') as hashes:
    for label in ('full','reset'):
        f=out/(label+'-ledger.csv')
        hashes.write(digest(f)+'  '+f.name+'\n')
