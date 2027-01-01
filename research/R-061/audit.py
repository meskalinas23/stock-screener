"""R-061 offline. Python 3.12.16, NumPy 2.3.5."""
from collections import Counter,defaultdict
from pathlib import Path
import hashlib,csv,math,sys,tempfile,subprocess,shutil
import numpy as np
if not __debug__: raise RuntimeError('Assertions required')
out=Path(__file__).resolve().parent
archive,study=map(Path,sys.argv[1:])
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
def read(f):
    with f.open() as fp: return list(csv.DictReader(fp))
def write(name,rows):
    with (out/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
assert sha(study/'outputs.sha256')=='3caea30d52495529ab8c0a7e63cd053fbeb55adc476d7134a3c11903c274221c'
hashes={f:h for h,f in (line.split() for line in (study/'outputs.sha256').read_text().splitlines())}
with tempfile.TemporaryDirectory() as d:
    root=Path(d)
    for f in ('audit.py','inputs.sha256'):
        shutil.copyfile(study/f,root/f)
        assert sha(root/f)==hashes[f]
    subprocess.run([sys.executable,str(root/'audit.py'),str(archive)],check=True)
    assert all(sha(root/f)==h for f,h in hashes.items())
    def ledger(name):
        return [r for f in sorted(root.glob(name+'-*.csv')) for r in read(f)]
    full,reset=ledger('full'),ledger('reset')
    control={(r['period'],r['side']):r for r in read(root/'metrics.csv') if r['arm']=='capped'}
    calendar=read(root/'daily.csv')
arms=('both','long_only')
metrics=[]
monthly=[]
intervals=[]
changes=[]
daily=[]
omissions=[]
def allocate(rows,days,label,arm):
    batches=defaultdict(list)
    for r in rows: batches[r['auction']].append(r)
    live=[]
    last={}
    for day in days:
        live=[r for r in live if r['base_exit']>=day]
        carried=len(live)
        batch=sorted(batches[day],key=lambda r:tuple(r[k].encode('ascii') for k in ('ticker','side','signal')))
        expected=[r for r in batch if r['base_status']!='S' and (arm=='both' or r['side']=='LONG')][:100-carried]
        for r in batch:
            reason=('skip' if r['base_status']=='S' else 'excluded' if arm=='long_only' and r['side']=='SHORT'
                    else 'overflow' if len(live)==100 else 'admit')
            r[arm]=reason
            r[arm+'_pre']=len(live)
            take=reason=='admit'
            assert take==any(x is r for x in expected)
            if arm=='both': assert take==bool(int(r['keep'])) and len(live)==int(r['occupied_pre'])
            t=r['ticker']
            r[arm+'_overlap']=int(take and last.get(t,'')>=day)
            r[arm+'_net']=float(r['base_net']) if take else 0
            if take:
                live.append(r)
                last[t]=max(last.get(t,''),r['base_exit'])
        assert len(live)<=100
        daily.append(dict(schedule=label,arm=arm,auction=day,carried=carried,candidates=len(batch),
                          admitted=len(expected),overflow=sum(r[arm]=='overflow' for r in batch),
                          occupied=len(live),closing=sum(r['base_exit']==day for r in live)))
    # Independent occupancy from all original entry and exit endpoints.
    chosen=[r for r in rows if r[arm]=='admit']
    active=Counter()
    idx={d:i for i,d in enumerate(days)}
    for r in chosen: active.update(range(idx[r['auction']],idx[r['base_exit']]+1))
    assert all(active[i]==r['occupied'] for i,r in enumerate(daily[-len(days):]))
def div(x,y): return x/y if y else None
def avg(x): return div(math.fsum(x),len(x))
def dd(x,day):
    totals=defaultdict(float)
    for r in x: totals[r[day]]+=float(r['base_net'])*.01
    peak=level=worst=0
    for d in sorted(totals):
        level+=totals[d]
        peak=max(peak,level)
        worst=max(worst,peak-level)
    return worst
def measure(group,arm,months):
    x=[r for r in group if r[arm]=='admit']
    n=len(x)
    nets=[float(r['base_net']) for r in x]
    w,l,e=[sum(r['base_status']==z for r in x) for z in 'WLE']
    assert w+l+e==n
    gains=[v for v in nets if v>0]
    losses=sorted(-v for v in nets if v<0)
    gaps=[float(r['base_net']) for r in x if int(r['gap'])]
    events=Counter()
    for r in x:
        events[r['auction'],0]+=1
        events[r['base_exit'],1]-=1
    peak=live=0
    for k in sorted(events):
        live+=events[k]
        peak=max(peak,live)
    assert live==0 and peak<=100
    return dict(eligible=len(group),fills=n,original_skips=sum(r[arm]=='skip' for r in group),
        excluded=sum(r[arm]=='excluded' for r in group),overflow=sum(r[arm]=='overflow' for r in group),
        months=months,active_months=len({r['signal'][:7] for r in x}),per_month=n/months,
        W=w,L=l,E=e,target_fill=div(100*w,n),positive=len(gains),negative=len(losses),flat=n-len(gains)-len(losses),
        positive_pct=div(100*len(gains),n),avg_positive=avg(gains),avg_negative=avg([-v for v in losses]),
        mean_fill=avg(nets),mean_eligible=math.fsum(nets)/len(group),net_sum=math.fsum(nets),
        gaps=len(gaps),gap_pct=div(100*len(gaps),n),avg_gap=avg(gaps),worst_gap=min(gaps,default=None),
        ambiguous=sum(int(r['dual']) for r in x),worst_net=min(nets,default=None),
        loss_p95=losses[int(.95*(len(losses)-1))] if losses else None,
        loss_p99=losses[int(.99*(len(losses)-1))] if losses else None,
        mean_bars=avg([ix[r['base_exit']]-ix[r['signal']] for r in x]),
        overlap=sum(r[arm+'_overlap'] for r in x),peak_slots=peak,dd_signal=dd(x,'signal'),dd_exit=dd(x,'base_exit'))

def contribution(group,arm):
    x=[r for r in group if r[arm]=='admit']
    return [len(x),sum(r['base_status']=='W' for r in x),sum(r[arm+'_net']>0 for r in x),
            math.fsum(r[arm+'_net'] for r in x)]
def panel(period,side,days,rows):
    key=dict(period=period,side=side)
    dates=set(days)
    group=[r for r in rows if r['signal'] in dates and side in ('Both',r['side'])]
    months=sorted({d[:7] for d in days})
    stats=[]
    for arm in arms:
        m=measure(group,arm,len(months))
        stats.append(m)
        metrics.append(dict(**key,arm=arm,**m))
        for ym in months:
            cohort=[r for r in group if r['signal'][:7]==ym]
            f,w,p,x=contribution(cohort,arm)
            monthly.append(dict(**key,arm=arm,month=ym,eligible=len(cohort),fills=f,targets=w,positive=p,
                net_sum=x,contribution=x/len(group)))
    a,b=stats
    for k,v in a.items():
        if k in control[period,side]:
            assert abs(v-float(control[period,side][k]))<1e-7,(key,k,v,control[period,side][k])
    delta=dict(**key)
    for change in ('new_long','lost_long','removed_short'):
        sub=[r for r in group if r['migration']==change]
        delta[change]=len(sub)
        delta[change+'_net']=math.fsum(float(r['base_net']) for r in sub)
    assert b['fills']-a['fills']==delta['new_long']-delta['lost_long']-delta['removed_short']
    assert abs(b['net_sum']-a['net_sum']-delta['new_long_net']+delta['lost_long_net']+delta['removed_short_net'])<1e-8
    for k,cut in [('target_fill',2),('positive_pct',0),('mean_fill',0),('mean_eligible',0)]:
        delta[k]=b[k]-a[k] if b[k]!=None else None
        delta[k+'_pass']=delta[k]>=cut if delta[k]!=None else None
    delta['retained']=b['fills']/a['fills']
    delta['retained_pass']=delta['retained']>=.60
    for k in ('dd_signal','dd_exit','loss_p95','loss_p99'):
        delta[k+'_relative']=100*(b[k]/a[k]-1) if a[k] and b[k]!=None else None
        delta[k+'_pass']=b[k]<=a[k]*1.10+1e-10 if b[k]!=None else None
    changes.append(delta)
    cohorts=defaultdict(list)
    for r in group: cohorts[r['signal']].append(r)
    vals=np.array([[len(cohorts[d]),*contribution(cohorts[d],arms[0]),*contribution(cohorts[d],arms[1])] for d in days])
    prefix=np.vstack((np.zeros(9),vals.cumsum(axis=0)))
    if period=='Full':
        for i,omitted in enumerate(prefix[63:]-prefix[:-63]):
            n,f,w,p,x,g,z,q,y=prefix[-1]-omitted
            omissions.append(dict(side=side,start=days[i],end=days[i+62],remaining=int(n),both_fills=int(f),
                long_only_fills=int(g),both=x/n,long_only=y/n,delta=(y-x)/n))
    rng=np.random.default_rng(10061)
    draws=np.zeros((12000,9))
    for offset in range(0,len(days),63):
        start=rng.integers(len(days)-62,size=len(draws))
        draws+=prefix[start+min(63,len(days)-offset)]-prefix[start]
    n,f,w,p,x,g,z,q,y=draws.T
    with np.errstate(divide='ignore',invalid='ignore'):
        for k,diff in dict(target_fill=100*(z/g-w/f),positive_pct=100*(q/g-p/f),
                           mean_fill=y/g-x/f,mean_eligible=(y-x)/n,retained=g/f).items():
            v=diff[np.isfinite(diff)]
            lo,hi=np.quantile(v,[.025,.975]) if len(v) else (None,None)
            intervals.append(dict(**key,metric=k,estimate=delta[k],lo=lo,hi=hi,undefined=len(draws)-len(v)))

for name,rows,num,valid,accepted in [('full',full,3704,3702,3466),('reset',reset,2447,2447,2211)]:
    days=[r['date'] for r in calendar if r['schedule']==name]
    ix={d:j for j,d in enumerate(days)}
    assert len(rows)==num==len({(r['ticker'],r['signal'],r['side']) for r in rows})
    assert sum(r['base_status']!='S' for r in rows)==valid
    for r in rows: r['dual']=r['both']
    for arm in arms: allocate(rows,days,name,arm)
    assert sum(r['both']=='admit' for r in rows)==accepted
    for r in rows:
        a,b=[r[arm]=='admit' for arm in arms]
        r['migration']='shared' if a and b else 'new_long' if b else ('removed_short' if r['side']=='SHORT' else 'lost_long') if a else 'neither'
    cols='ticker signal side auction base_status base_exit base_net both_pre both both_net long_only_pre long_only long_only_net migration'.split()
    write(name+'.csv',[{k:r[k] for k in cols} for r in rows])
    specs=([('Full',days),('Earlier',days[:-504]),('Recent',days[-504:])] if name=='full' else
           [('Reset',days),('Development',[d for d in days if d<'2026']),('Validation',[d for d in days if d>='2026'])])
    for label,dates in specs:
        for side in ('Both','LONG','SHORT'): panel(label,side,dates,rows)
assert len(omissions)==946*3
for file,data in [('metrics',metrics),('changes',changes),('monthly',monthly),('daily',daily),('intervals',intervals),('omissions',omissions)]:
    write(file+'.csv',data)
def fmt(v): return '—' if v is None else f'{v:.4f}' if isinstance(v,float) else str(v)
lines=['Period|Side|Arm|Keys|Fills|W/L/E|Hit %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %|Loss p95 %|Loss p99 %','|'.join(['---']*14)]
for r in metrics:
    lines.append('|'.join([fmt(r[k]) for k in ('period','side','arm','eligible','fills')]+
        [f"{r['W']}/{r['L']}/{r['E']}"]+[fmt(r[k]) for k in ('target_fill','positive_pct','mean_fill','mean_eligible','dd_signal','dd_exit','loss_p95','loss_p99')]))
(out/'tables.md').write_text('\n'.join(lines)+'\n')
