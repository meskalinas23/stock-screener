"""R-074. Pass R-013, reproduced R-071 and reproduced R-050 directories. Python 3.12.16, NumPy 2.3.5."""
if not __debug__:
    raise RuntimeError("Validation requires assertions")
import base64,csv,hashlib,json,math,random,sys,zlib,struct
from collections import Counter,defaultdict
from pathlib import Path
from statistics import mean

out=Path(__file__).resolve().parent
prior=Path(sys.argv[1])
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
for line in (out/'inputs.sha256').read_text().splitlines():
    h,file=line.split()
    assert digest(prior/file)==h,file
frozen=json.loads((prior/'frozen.json').read_text())
dates=frozen['sessions']
ix={x:i for i,x in enumerate(dates)}
assert len(ix)==1520 and dates==sorted(ix) and dates[-1]=='2026-12-18'

def decode(lines,name):
    meta,=[x for x in lines if x.startswith('DIGEST '+name+' ')]
    _,_,n,h,length=meta.split()
    buf=''
    for line in lines:
        if line.startswith('DATA '+name+' '):
            _,_,pos,s=line.split()
            assert len(buf)==int(pos)
            buf+=s
    assert len(buf)==int(length)
    raw=zlib.decompress(base64.b64decode(buf,validate=True))
    assert hashlib.sha256(raw).hexdigest()==h
    if name=='rows': assert h=='54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467'
    if name=='windows': assert h=='a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c'
    obj=json.loads(raw)
    assert len(obj)==int(n)
    return obj

def write(name,records):
    with (out/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in records for k in r)),lineterminator='\n')
        w.writeheader()
        w.writerows(records)

new=[]
for file in ('payload.txt','windows-0.txt','windows-1.txt','windows-2.txt','windows-3.txt'):
    new.extend((prior/file).read_text().splitlines())
assert decode(new,'sessions')==dates
b=decode(new,'coverage')
assert [x[0] for x in b]==frozen['symbols']
first={t:ix[s] for t,n,s,end,missing,h in b}
assert len(first)==503 and all(n==len(dates)-ix[s] and end==dates[-1] and missing==ix[s] for t,n,s,end,missing,h in b)
current=decode(new,'rows')
counts=json.loads(next(x[7:] for x in new if x.startswith('COUNTS ')))
assert len(current)==6151
def keyed(rows,j):
    result={tuple(r[1:4]):r for r in rows if r[0]==j}
    assert len(result)==sum(r[0]==j for r in rows)
    return result

anomalies=set()
prices={}
first={t:ix[s] for t,n,s,end,missing,h in b}
for t,segments,encoded in decode(new,'windows'):
    assert all(start>=first[t] and n>0 for start,n in segments)
    ids=[i for start,n in segments for i in range(start,start+n)]
    assert ids==sorted(set(ids)) and ids[-1]<len(dates) and t not in prices
    data=list(struct.iter_unpack('<4d',base64.b64decode(encoded,validate=True)))
    assert len(ids)==len(data)
    assert all(math.isfinite(v) and v>0 for bar in data for v in bar)
    for k,(o,h,l,c) in zip(ids,data):
        assert l<=o<=h and math.nextafter(l,-math.inf)<=c<=math.nextafter(h,math.inf)
        if not l<=c<=h:
            assert c==math.nextafter(h,math.inf)
            anomalies.add((t,dates[k]))
    prices[t]=dict(zip(ids,data))
assert set(prices)=={r[1] for r in current}
print('Stocks, distinct OHLC bars',len(prices),sum(map(len,prices.values())))

def replay(bars,sign,entry,target,stop):
    assert entry>0 and math.isfinite(stop) and stop>0
    for day,(o,h,l,c) in enumerate(bars,1):
        hit=l<=stop if sign==1 else h>=stop
        win=h>=target if sign==1 else l<=target
        gap=sign*(o-stop)<0
        if hit: status,price='L',o if gap else stop
        elif win: status,price='W',target
        elif day==20: status,price='E',c
        else: continue
        gross=100*sign*(price/entry-1)
        net=gross-.1
        risk=100*sign*(entry-stop)/entry
        return dict(stop=stop,distance=abs(entry-stop),risk=risk,
            reward_risk=sign*(target-entry)/abs(entry-stop),status=status,
            day=day,price=price,gross=gross,net=net,loss=min(0,net),
            gap=int(gap),gap_extra=100*abs(o-stop)/entry if gap else 0,
            both=int(hit and win))
    raise AssertionError('Incomplete path')

assert anomalies=={('IP','2023-01-20'),('DOC','2023-10-04')}
assert len(prices)==454 and sum(map(len,prices.values()))==88512

import numpy as np

def schedule(j,label):
    c=counts[j]
    ledger=[]
    for part in range(3 if j else 2):
        with (prior/f'{label}-{part}.csv').open() as f:
            ledger.extend(csv.DictReader(f))
    assert c['matched']==len(ledger)==len(keyed(current,j))==(3704 if j else 2447)
    assert len(ledger)==c['passed']-c['split_purge']-c['end_purge']-c['unresolved']
    assert (c['split_purge'],c['end_purge'],c['unresolved'])==(41,68,84)
    rows=[]
    for r in sorted(keyed(current,j).values(),key=lambda r:(r[4],r[1],r[3])):
        _,t,d,side,o,cs,ce,cn,status,ex,net,close,entry,target,total=r
        i=ix[d]
        assert side in ('LONG','SHORT') and i>=len(dates)-(1008 if j else 504)
        assert dates[i+1]==o and i+25<len(dates) and not d<'2026'<=dates[i+25]
        sign=1 if side=='LONG' else -1
        price=prices[t]
        assert price[i][3]==close
        col=1 if sign==1 else 2
        assert i-first[t]>=260 and sign*(target-close)>=.1*close-1e-9
        assert math.isclose(math.fsum(price[k][3] for k in range(i-19,i+1))/20,target,rel_tol=1e-11)
        original=ledger[len(rows)]
        assert [original[k] for k in ('ticker','signal','side','auction','base_status','base_exit','through')]==[t,d,side,o,status,ex or '',dates[i+20]]
        assert [float(original[k]) for k in ('close','entry','target','base_net')]==[close,entry,target,net]
        bars=[price[k] for k in range(i+1,i+21)]
        assert entry==bars[0][0]
        filled=status!='S'
        assert filled==(sign*(target-entry)>0)
        if filled:
            v=replay(bars,sign,entry,target,entry*(1-sign*.05))
            assert (v['status'],dates[i+v['day']],v['net'])==(status,ex,net)
            for field in ('stop','price','day','gap','both'):
                assert float(original['base_'+field])==v[field]
        else: assert not ex and net==0
        level=entry*(1.05 if sign==1 else .95)
        eligible=filled and side=='SHORT' and target<level
        row=dict(ticker=t,signal=d,side=side,auction=o,entry=entry,target=target,threshold=level,
                 eligible_partial=eligible,changed=False,partial_date='',partial_net=0.,
                 final_net=net,partial_weight=0.,final_weight=float(filled),
                 stop_conflict=False,entry_touch=False,partial_open_gap=False,
                 same_bar_target=False,target_open_gap=False,adverse_stop_gap=False,
                 base_exit=ex or '',test_exit=ex or '',base_status=status,test_status=status,
                 base_net=net,test_net=net,delta=0.)
        if filled:
            row.update(stop=v['stop'],final_price=v['price'],
                       target_open_gap=status=='W' and sign*(bars[v['day']-1][0]-target)>0,
                       adverse_stop_gap=bool(v['gap']))
            for arm in ('base','test'):
                for k in ('gap','gap_extra','both','reward_risk','day'):
                    row[arm+'_'+k]=v[k]
                row[arm+'_entry_touch']=int(sign*(bars[0][col]-target)>=0)
                row[arm+'_reward_pct']=100*sign*(target-entry)/entry
            if eligible:
                row['entry_touch']=sign*(bars[0][col]-level)>=0
                for day,bar in enumerate(bars[:v['day']],1):
                    if sign*(bar[col]-level)<0: continue
                    row['partial_open_gap']=sign*(bar[0]-level)>0
                    if sign*(bar[3-col]-v['stop'])<=0:
                        row['stop_conflict']=True
                        row['test_both']=1
                        break
                    first_net=.6*(100*sign*(level/entry-1)-.1)
                    last_net=.4*net
                    row.update(changed=True,partial_date=dates[i+day],partial_weight=.6,
                               final_weight=.4,partial_net=first_net,final_net=last_net,
                               test_net=first_net+last_net,test_gap_extra=.4*v['gap_extra'],
                               same_bar_target=day==v['day'] and status=='W')
                    break
                # Cross-check first touch against immutable original exit day.
                touches=[k for k,b in enumerate(bars,1) if sign*(b[col]-level)>=0]
                limit=v['day']-int(status=='L')
                assert row['changed']==bool(touches and touches[0]<=limit)
                if row['changed']:
                    assert row['partial_date']==dates[i+touches[0]]
                    assert abs(row['test_net']-(2.94+.4*net))<1e-10
                if status=='W': assert row['changed']
            row['delta']=row['test_net']-net
        row['partial_cost']=.1*row['partial_weight']
        row['final_cost']=.1*row['final_weight']
        assert math.isclose(row['partial_cost']+row['final_cost'],.1*filled)
        assert row['partial_net']+row['final_net']==row['test_net']
        if not row['changed']: assert row['delta']==0
        rows.append(row)
    assert sum(r['base_status']!='S' for r in rows)==(3702 if j else 2447)
    for arm in ('base','test'):
        last={}
        for row in rows:
            t=row['ticker']
            ex=row[arm+'_exit']
            row[arm+'_overlap']=int(bool(ex) and row['auction']<=last.get(t,''))
            if ex: last[t]=max(last.get(t,''),ex)
    for k in range(0,len(rows),1000):
        write(f'{label}-{k//1000}.csv',rows[k:k+1000])
        path=out/f'{label}-{k//1000}.csv'
        original=Path(sys.argv[2])/path.name
        assert digest(original)==reference[path.name]
        with path.open() as f,original.open() as h:
            for now,old in zip(csv.DictReader(f),csv.DictReader(h),strict=True):
                assert now==old
    return rows

candidate=Path(sys.argv[2])
cap=Path(sys.argv[3])
for root,manifest in [(candidate,"""9b3e1de87d885c06110caa08b40d2e0720b24bdf6510a4937b3d4b1a25092f51  audit.py
e480abe02abeb83bf5904dee9ea6bdc154489bc9f87f14d640b35246adc47fa1  inputs.sha256
4202db8ea4ccda98f072b99ff7d02ad628e3c908725d1fa8ae3ae564c2eb2152  intervals.csv
0ab8ad956043e57a7f754cc439af967c7504b02259e38c7c291011a6ec3830d6  metrics.csv
1ccbc030cd3f56ed25a33b2d9264ae2e1df83fa920ce3d49d97bebeeb87a9c08  monthly.csv
f35bcd0dd387d7239f8b23100803060c17cdf05ec67dad53615b43b8f37b210e  migrations.csv
774bc0f3d21f4ac00d95a4d2ec01974305d2ddd679803cfb1737e5157fbc8c11  tables.md
fca3f9596eafbedcb736833d602d492b38d3c1f0bc9286f9b7e2efc01ca41958  local.sha256"""),(cap,"""59cf11fd94e656e7acc32c943edc632dbc56e03e62f0d1c6109b5eb8c5ffbee7  changes.csv
424bca22f872ecdfc04677ce8f05f06fa2f7eebe8ff5e9a1a5842fe72ca7c362  daily.csv
f7ab34afd38443ef199948602fe2dc364d9117188f920a41a8f641684993b6b9  distribution.csv
b36b9e36f79146c9fe443ea8033052d20dea5d35bed7ee0639acd45910751c4c  full-0.csv
3dac757b80634860192db4c12f6690b2d0596ffcdb7fcc31dc1ff268265ab4ba  full-1.csv
e116eff4ab82b7964dc1d19838fb49e830de8e1116f71f7674872c68e5b7d3aa  full-2.csv
d7b6f215a00c49db80dad8dbaca36c57933f0478728e240fac4ffe3cc7a9a174  full-3.csv
2be8ce84b47a4ca412256d0cf74d4f8e1baeee1c16624bffdd68b5cf5e35a467  intervals.csv
633b2f88cd91fddeff9608bdd67ed65359b9b93e03a25ba1d3ae6873432814d6  metrics.csv
58e169315fab2d5616be867728f2ab4ae1b581326aca2f0b185e5a4103c82d40  monthly.csv
ee831218faee1a6112a6faef718a93a9c08dc5880c6a0cc1b2cd257a3412ce79  reset-0.csv
4f9ac1b205dfd845fc9b4292968bcf08da384f6a911143ae9f9f6b66ba60b4d8  reset-1.csv
a8843bc64c075fca64e3bc908657abd4f523253abb708b3d9ebd821193cf3ddd  reset-2.csv
0245bb136cb9d7bd5a6a5344ed1c758efdb7f5f768bf3f5143ec8e8aa79b826c  tables.md
872f80a86d8a57fcffea431c7d44ec6e426994ea245ce4b6aa127a4ad74da7a4  audit.py
e480abe02abeb83bf5904dee9ea6bdc154489bc9f87f14d640b35246adc47fa1  inputs.sha256""")]:
    for line in manifest.splitlines():
        h,name=line.split()
        assert digest(root/name)==h
reference={name:h for h,name in (line.split() for line in (candidate/'local.sha256').read_text().splitlines())}
full=schedule(1,'full')
reset=schedule(0,'reset')

def read(path):
    with path.open() as f: return list(csv.DictReader(f))

daily=read(cap/'daily.csv')
for label,rows in [('full',full),('reset',reset)]:
    def priority(r):
        return (r['auction'],r['ticker'].encode('ascii'),r['side'].encode('ascii'),r['signal'])
    rows.sort(key=priority)
    original=[r for j in range((len(rows)+999)//1000) for r in read(cap/f'{label}-{j}.csv')]
    original.sort(key=priority)
    active=[]
    last={}
    occupancy=Counter()
    blocked=Counter()
    accepted=Counter()
    for r,o in zip(rows,original,strict=True):
        assert priority(r)==priority(o)
        assert (r['base_status'],r['base_exit'],r['base_net'])==(o['base_status'],o['base_exit'],float(o['base_net']))
        date=r['auction']
        active=[d for d in active if d>=date]
        reason='original_skip' if r['base_status']=='S' else 'blocked' if len(active)>=100 else 'accepted'
        assert reason==o['reason'] and len(active)==int(o['occupied_pre'])
        r.update(reason=reason,occupied_pre=len(active),excluded_cover=reason=='blocked' and r['changed'])
        if reason=='accepted':
            active.append(r['base_exit'])
            accepted[date]+=1
            assert r['entry']==float(o['capped_entry']) and r['final_price']==float(o['capped_exit_price'])
            assert r['test_exit']==r['base_exit']==o['capped_exit']
            assert r['base_net']==float(o['capped_net'])
            occupancy.update(dates[ix[date]:ix[r['base_exit']]+1])
            t=r['ticker']
            r['base_overlap']=r['test_overlap']=int(date<=last.get(t,''))
            last[t]=max(last.get(t,''),r['base_exit'])
            assert r['base_overlap']==int(o['capped_overlap'])
        elif reason=='blocked':
            blocked[date]+=1
            for arm in ('base','test'):
                for key in list(r):
                    if key.startswith(arm+'_'): r[key]=None
                r.update({arm+'_net':0.,arm+'_exit':'',arm+'_status':'S',arm+'_overlap':0})
            r.update(changed=False,partial_date='',partial_weight=0.,final_weight=0.,
                     partial_net=0.,final_net=0.,partial_cost=0.,final_cost=0.,delta=0.,final_price=None)
        r['occupied_post']=len(active)
        assert len(active)==int(o['occupied_post'])<=100
    for rec in daily:
        if rec['schedule']==label:
            d=rec['date']
            assert (occupancy[d],accepted[d],blocked[d])==tuple(int(rec[k]) for k in ('occupied','accepted','blocked'))
    assert sum(accepted.values())==(3466 if label=='full' else 2211)
    print(label,sum(accepted.values()),sum(blocked.values()),max(occupancy.values()),sum(r['excluded_cover'] for r in rows))
    for k in range(0,len(rows),1000):
        write(f'{label}-{k//1000}.csv',rows[k:k+1000])
write('occupancy.csv',daily)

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
        if arm=='test' and day=='test_exit':
            if r['changed']: daily[r['partial_date']]+=r['partial_net']*.01
            daily[r[day]]+=r['final_net']*.01
        else: daily[r[day]]+=r[arm+'_net']*.01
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
    assert w+l+e==n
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
    return dict(eligible=len(group),fills=n,skips=len(group)-n,W=w,L=l,E=e,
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
def bootstrap(group,period):
    sessions=days[period]
    pos={d:j for j,d in enumerate(sessions)}
    cohort=np.zeros((len(sessions),5))
    for r in group:
        cohort[pos[r['signal']]]+=[1,r['base_status']!='S',int(r['test_status']=='W')-int(r['base_status']=='W'),
            int(r['test_net']>0)-int(r['base_net']>0),r['delta']]
    prefix=np.vstack((np.zeros(5),cohort.cumsum(axis=0)))
    rng=np.random.default_rng(10074)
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
migrations=[]
for period,rows,start,end in panels():
    m=month(end)-month(start)+1
    for side in ('Both','LONG','SHORT'):
        group=[r for r in rows if side=='Both' or side==r['side']]
        for subset in ('all','partial','unchanged'):
            key=dict(period=period,side=side,subset=subset)
            sample=[r for r in group if subset=='all' or r['changed']==(subset=='partial')]
            x=[r for r in sample if r['base_status']!='S']
            a,b=[measure(sample,arm,m) for arm in ('base','test')]
            assert a['fills']==b['fills']==len(x)
            for arm,stats in [('base',a),('test',b)]:
                metrics.append(dict(**key,arm=arm,**stats,per_original=stats['net_sum']/len(group)))
            for idx in range(month(start),month(end)+1):
                ym=f'{idx//12:04}-{idx%12+1:02}'
                sub=[r for r in sample if r['signal'][:7]==ym]
                monthly.append(dict(**key,month=ym,eligible=len(sub),fills=sum(r['base_status']!='S' for r in sub),
                    changed=sum(r['changed'] for r in sub),base_hits=sum(r['base_status']=='W' for r in sub),
                    test_hits=sum(r['test_status']=='W' for r in sub),base_net=sum(r['base_net'] for r in sub),
                    test_net=sum(r['test_net'] for r in sub),delta=sum(r['delta'] for r in sub)))
            delta={k:b[k]-a[k] if x else None for k in fields}
            for k in fields: delta[k+'_pass']=None if not x else (delta[k]>=2 if k=='positive_pct' else delta[k]==0 if k=='target_fill' else delta[k]>0)
            for k in ('dd_signal','dd_exit','loss_p95','loss_p99'):
                if not x or a[k] is None or b[k] is None:
                    delta[k+'_relative']=delta[k+'_pass']=None
                    continue
                delta[k+'_relative']=div(100*(b[k]-a[k]),a[k])
                delta[k+'_pass']=b[k]<=1.1*a[k]+1e-10
            changed=[r for r in x if r['changed']]
            assert sum(r['eligible'] for r in monthly[-m:])==len(sample)
            active=len({r['signal'][:7] for r in changed})
            intervals.append(dict(**key,changed=len(changed),active=active,sample_pass=len(changed)>=100 and active>=6,
                                  **delta,**bootstrap(sample,period)))
            stat=dict(**key,blocked=sum(r['reason']=='blocked' for r in sample),excluded_covers=sum(r['excluded_cover'] for r in sample),fills=len(x),partials=len(changed),
                closer_or_equal=sum(r['side']=='SHORT' and not r['eligible_partial'] for r in x),
                entry_partial=sum(r['partial_date']==r['auction'] for r in changed),
                favorable_partial_gaps=sum(r['partial_open_gap'] for r in changed),
                saved=sum(r['base_net']<0<r['test_net'] for r in x),
                lost=sum(r['base_net']>0>=r['test_net'] for r in x),
                partial_losses=sum(r['test_net']<0 for r in changed),
                gains_forgone=sum(max(0,max(0,r['base_net'])-max(0,r['test_net'])) for r in x),
                loss_reduction=sum(min(0,r['test_net'])-min(0,r['base_net']) for r in x),
                improvements=sum(max(0,r['delta']) for r in x),
                deterioration=sum(max(0,-r['delta']) for r in x),
                delta=sum(r['delta'] for r in x))
            for flag in ('entry_touch','partial_open_gap','stop_conflict','same_bar_target','target_open_gap','adverse_stop_gap'):
                stat[flag]=sum(r[flag] for r in x)
            for code in 'WLE':
                sub=[r for r in changed if r['base_status']==code]
                stat[code]=len(sub)
                stat[code+'_delta']=sum(r['delta'] for r in sub)
                stat[code+'_saved']=sum(r['base_net']<0<r['test_net'] for r in sub)
            migrations.append(stat)
for name,records in [('metrics',metrics),('monthly',monthly),('intervals',intervals),('migrations',migrations)]:
    write(name+'.csv',[{k:round(v,8) if isinstance(v,float) else v for k,v in row.items()} for row in records])

def table(labels):
    return [labels,'|'.join(['---']*len(labels.split('|')))]
def fmt(v):
    return '—' if v is None else f'{v:.3f}' if isinstance(v,float) else str(v)
# Check every common control metric against the immutable reference.
def controls(path,arm='base'):
    with path.open() as f:
        return {(r['period'],r['side']):r for r in csv.DictReader(f) if r['arm']==arm and r.get('subset','all')=='all'}
ref={k:v for k,v in controls(cap/'metrics.csv','capped').items() if k[0] in days}
observed=controls(out/'metrics.csv')
assert ref.keys()==observed.keys()
for key,row in observed.items():
    assert all(v==ref[key][field] for field,v in row.items() if field in ref[key] and field!='arm'),key
print('Control panels matched',len(ref))


panel=table('Period|Side|Group|Keys|Fills|Hit %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %')
paired=table('Period|Side|Group|Hit Δ|Positive Δ|Net/fill Δ|Net/key Δ')
for j,d in enumerate(intervals):
    a,b=metrics[2*j:2*j+2]
    key=[d['period'],d['side'],d['subset']]
    panel.append('|'.join(key+[str(a['eligible']),str(a['fills'])]+[fmt(a[k])+' → '+fmt(b[k]) for k in (*fields,'dd_signal','dd_exit')]))
    paired.append('|'.join(key+[fmt(d[k])+' ['+fmt(d[k+'_lo'])+', '+fmt(d[k+'_hi'])+']' for k in fields]))
(out/'tables.md').write_text('## Capped original → capped short-only partial\n\n'+'\n'.join(panel)+'\n\n## Paired differences in pp with 95% intervals\n\n'+'\n'.join(paired)+'\n')
with (out/'local.sha256').open('w') as hashes:
    for label,rows in [('full',full),('reset',reset)]:
        for j in range((len(rows)+999)//1000):
            f=out/f'{label}-{j}.csv'
            hashes.write(digest(f)+'  '+f.name+'\n')
