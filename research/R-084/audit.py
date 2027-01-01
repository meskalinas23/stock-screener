"""R-084. Conditional random selection from the reproduced R-083 ledgers."""
import csv,hashlib,json,math,sys
from collections import Counter,defaultdict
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

verify(ref,"""edd1e7ca29a30bc6eb96cfc451a2ee138617e32772e0d4a0dafee1143320a79b  audit.py
e480abe02abeb83bf5904dee9ea6bdc154489bc9f87f14d640b35246adc47fa1  inputs.sha256
1f8999d6647a7d96fe922babd8aa8f3a16dd06be63811f0aafcc3e296f29a610  intervals.csv
6822696bad946d2e5e04269e137f983d0a3648d49e219900ea0f71d978d47dad  metrics.csv
7e8a7ac050a49d35db992f4a47209f0abfb94608ca56328021d861d00518cdcb  monthly.csv
240aed23aa5c3fe84f1f99c1204195f6ebeaea28f3a0fa0fff566234e7c6b025  changes.csv
7b739d95c3bcfe8869534589cfa2191be404af115c8f36cff4ad35f17486b11c  tables.md
ecc5228abde0f35bfd384fdf03986def8d8c913f4308e5c767d9bb546b3e3b02  local.sha256""")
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



for name in ('inputs.sha256','metrics.csv','changes.csv','monthly.csv','intervals.csv','tables.md'):
    (out/name).write_bytes((ref/name).read_bytes())

D=10000
rng=np.random.default_rng(84)
full,reset=[read(ref/(label+'-ledger.csv')) for label in ('full','reset')]
assert [len(full),len(reset)]==[3704,2447]
universe=defaultdict(set)
for rows in (full,reset):
    for r in rows:
        r['net']=float(r['carry_net'])
        r['filled']=bool(r['carry_exit'])
        r['selected']=bool(r['filtered_exit'])
        if r['side']=='LONG' and r['filled']:
            universe[r['signal']].add(r['ticker'])
        if r['side']=='SHORT':
            assert r['filtered_net']==r['carry_net'] and r['filtered_debit']==r['debit']
        assert r['selected']==(r['filled'] and r['retained']=='True')
# Restrict each common permutation to each schedule's own eligible tickers.
ranks={}
for d in sorted(universe):
    names=sorted(universe[d])
    perm=rng.permuted(np.broadcast_to(np.arange(len(names),dtype=np.int16),(D,len(names))),axis=1)
    ranks[d]=dict(zip(names,perm.T))
local=[]
for label,rows in [('full',full),('reset',reset)]:
    groups=defaultdict(list)
    for r in rows:
        if r['side']=='LONG' and r['filled']: groups[r['signal']].append(r)
        r['weight']=float(r['selected'])
        r['draw']=np.full(D+1,r['selected'],bool)
    for d,g in sorted(groups.items()):
        g.sort(key=lambda r:r['ticker'])
        n=len(g)
        k=sum(r['selected'] for r in g)
        assert len(set(r['ticker'] for r in g))==n
        order=np.stack([ranks[d][r['ticker']] for r in g])
        if 0<k<n:
            threshold=np.partition(order,k-1,axis=0)[k-1]
        for r,a in zip(g,order):
            r['weight']=k/n
            if 0<k<n: r['draw'][1:]=a<=threshold
        assert np.all(np.sum([r['draw'] for r in g],axis=0)==k)
    last=defaultdict(lambda:np.full(D+1,-1,dtype=np.int32))
    for r in rows:
        t=r['ticker']
        r['ov']=r['draw'] & (last[t]>=ix[r['auction']])
        if r['filled']:
            np.maximum(last[t],ix[r['carry_exit']],out=last[t],where=r['draw'])
            assert r['ov'][0]==bool(int(r['filtered_overlap']))
    path=out/(label+'-draws.csv')
    write(path.name,[dict(ticker=r['ticker'],signal=r['signal'],side=r['side'],weight=r['weight'],
        selected=r['selected'],bits=np.packbits(r['draw'][1:]).tobytes().hex()) for r in rows])
    local.append(digest(path)+'  '+path.name)
(out/'local.sha256').write_text('\n'.join(local)+'\n')
del ranks
def panels():
    yield 'Full',full,'2022-12','2026-12'
    yield 'Earlier',[r for r in full if r['signal']<'2024-12-16'],'2022-12','2024-12'
    yield 'Recent',[r for r in full if r['signal']>='2024-12-16'],'2024-12','2026-12'
    yield 'Reset',reset,'2024-12','2026-12'
    yield 'Development',[r for r in reset if r['signal']<'2026'],'2024-12','2025-12'
    yield 'Validation',[r for r in reset if r['signal']>='2026'],'2026-01','2026-12'
def month(d): return 12*int(d[:4])+int(d[5:7])-1
def div(x,y): return x/y if y else None
days={'Full':dates[-1008:],'Earlier':dates[-1008:-504],'Recent':dates[-504:],'Reset':dates[-504:],
      'Development':[d for d in dates[-504:] if d<'2026'],'Validation':[d for d in dates[-504:] if d>='2026']}

def bootstrap(group,period,reverse):
    sessions=days[period]
    pos={d:j for j,d in enumerate(sessions)}
    cohort=np.zeros((len(sessions),13))
    for r in group:
        status=r['carry_status']
        x=r['net']
        u=np.array([1,status in ('W','C'),status=='C',status=='W',x>0,x])
        a,b=r['weight'],int(r['selected'])
        if reverse: a,b=int(r['filled'])-a,int(r['filled'])-b
        cohort[pos[r['signal']]]+=np.r_[1,u*a,u*b]
    assert np.allclose(cohort[:,1],cohort[:,7])
    cohort[:,1]=cohort[:,7]
    prefix=np.vstack((np.zeros(13),cohort.cumsum(axis=0)))
    rng=np.random.default_rng(10084)
    draws=np.zeros((12000,13))
    for start in range(0,len(sessions),63):
        j=rng.integers(len(sessions)-62,size=12000)
        draws+=prefix[j+min(63,len(sessions)-start)]-prefix[j]
    n=draws[:,0]
    result={}
    with np.errstate(divide='ignore',invalid='ignore'):
        def stats(data):
            f,u,c,h,p,x=data.T
            return np.array([100*u/f,100*c/f,100*h/f,100*p/f,x/f,x/n])
        control=stats(draws[:,1:7])
        test=stats(draws[:,7:])
        for name,diff in zip(fields,test-control):
            vals=diff[np.isfinite(diff)]
            result[name+'_undefined']=len(diff)-len(vals)
            result[name+'_lo'],result[name+'_hi']=np.quantile(vals,[.025,.975]) if len(vals) else (None,None)
    return result
fields=('combined','cover_pct','target_fill','positive_pct','mean_fill','mean_eligible')


def zero():return np.zeros(D+1)
def risk(rows,masks):
    events=defaultdict(list)
    losses=[]
    for r,a in zip(rows,masks):
        if not r['filled']: continue
        events[r['signal']].append((0,a,r['net']))
        events[r['auction']].append((1,a,0))
        events[r['carry_exit']].append((2,a,r['net']))
        if r['net']<0: losses.append((-r['net'],a))
    level,peak,dd=[np.zeros((2,D+1)) for _ in range(3)]
    active,slots=zero(),zero()
    for d in sorted(events):
        for kind,a,x in sorted(events[d],key=lambda z:z[0]):
            if kind==1:
                active+=a
                np.maximum(slots,active,out=slots)
            else:
                if kind==2:active-=a
                level[kind//2]+=x*a
        np.maximum(peak,level,out=peak)
        np.maximum(dd,peak-level,out=dd)
    assert not active.any()
    count=sum((a for x,a in losses),zero())
    ranks=np.floor(np.array([[.95],[.99]])*(count-1))
    tails=np.full_like(ranks,np.nan)
    seen=zero()
    for x,a in sorted(losses,key=lambda z:z[0]):
        for j in (0,1):tails[j,a & (seen==ranks[j])]=x
        seen+=a
    return dict(dd_signal=dd[0]/100,dd_exit=dd[1]/100,peak_slots=slots,loss_p95=tails[0],loss_p99=tails[1])

summary=[]
allocation=[]
calendar=[]
analytic=[]
base={(r['period'],r['side']):r for r in read(ref/'metrics.csv') if r['subset']=='all' and r['arm']=='filtered'}
def evaluate(group,side,scope,reverse=False):
    key=dict(period=period,side=side,scope=scope)
    masks=[~r['draw'] if reverse and r['filled'] else r['draw'] for r in group]
    weights=np.array([int(r['filled'])-r['weight'] if reverse else r['weight'] for r in group])
    q=bootstrap(group,period,reverse)
    def vector(r):
        st=r['carry_status']
        x=r['net']
        return [1,st=='W',st=='C',st=='L',st=='E',x>0,x<0,x,max(x,0),min(x,0),
                int(r['carry_gap'] or 0),int(r['carry_both'] or 0),float(r['debit'])]
    names='fills W C L E positive negative net_sum gains losses gaps ambiguous debit'.split()
    data=np.array([vector(r) for r in group])
    totals=np.zeros((len(names),D+1))
    for a,v in zip(masks,data):
        for j in np.flatnonzero(v): totals[j]+=v[j]*a
    z=dict(zip(names,totals))
    f=z['fills']
    assert np.all(f==f[0]) and f[0]>0
    assert np.array_equal(f,z['W']+z['C']+z['E']+z['L'])
    exact=dict(zip(names,weights@data))
    control=dict(zip(names,np.array([int(r['filled']) for r in group])@data))
    def derived(u):
        n=u['fills']
        return dict(combined=100*(u['W']+u['C'])/n,target_fill=100*u['W']/n,
            cover_pct=100*u['C']/n,positive_pct=100*u['positive']/n,
            mean_fill=u['net_sum']/n,mean_eligible=u['net_sum']/len(group),
            per_month=n/months)
    for u in (exact,control,z):u.update(derived(u))
    assert abs(exact['fills']-f[0])<1e-8
    for k in names:
        vals=z[k][1:]
        err=vals.mean()-exact[k]
        se=vals.std(ddof=1)/100
        assert abs(err)<6*se+1e-7
        analytic.append(dict(**key,metric=k,expected=exact[k],sample=vals.mean(),error=err,mc_se=se))
    with np.errstate(invalid='ignore',divide='ignore'):
        z.update(avg_positive=z['gains']/z['positive'],avg_negative=z['losses']/z['negative'])
    z.update(risk(group,masks))
    if not reverse:z['overlap']=sum((r['ov'] for r in group),zero())
    for k,v in z.items():
        actual=v[0]
        if scope=='all' and k in base[period,side] and base[period,side][k]:
            assert abs(float(base[period,side][k])-actual)<1e-7,(key,k)
        draws=v[1:][np.isfinite(v[1:])]
        lo,mid,hi=np.quantile(draws,[.025,.5,.975])
        pct=100*((draws<actual-1e-9).sum()+.5*(abs(draws-actual)<=1e-9).sum())/len(draws)
        summary.append(dict(**key,metric=k,filter=actual,mean=draws.mean(),median=mid,lo=lo,hi=hi,
            percentile=pct,undefined=D-len(draws),exact=exact.get(k)))
        if k in fields:
            alloc=exact[k]-control[k]
            lift=actual-exact[k]
            assert abs(alloc+lift-(actual-control[k]))<1e-8
            allocation.append(dict(**key,metric=k,control=control[k],expected=exact[k],filter=actual,
                allocation=alloc,selection=lift,total=actual-control[k],lo=q[k+'_lo'],hi=q[k+'_hi'],undefined=q[k+'_undefined']))
    return exact

for period,rows,start,end in panels():
    months=month(end)-month(start)+1
    longs=[r for r in rows if r['side']=='LONG']
    shorts=[r for r in rows if r['side']=='SHORT']
    mixed=set()
    for d in days[period]:
        g=[r for r in longs if r['signal']==d and r['filled']]
        n=len(g)
        k=sum(r['selected'] for r in g)
        if 0<k<n:mixed.add(d)
        rec=dict(period=period,date=d,n=n,k=k,kind='empty' if not n else 'none' if not k else 'all' if k==n else 'mixed')
        for name,fn in [('target',lambda r:r['carry_status']=='W'),('positive',lambda r:r['net']>0),('net',lambda r:r['net'])]:
            rec[name+'_expected']=sum(fn(r) for r in g)*k/n if n else 0
            rec[name+'_filter']=sum(fn(r) for r in g if r['selected'])
        calendar.append(rec)
    e=evaluate(longs,'LONG','all')
    for a,b in [('W','target'),('positive','positive'),('net_sum','net')]:
        assert abs(e[a]-sum(r[b+'_expected'] for r in calendar if r['period']==period))<1e-7
    evaluate(shorts,'SHORT','all')
    evaluate(rows,'Both','all')
    evaluate([r for r in longs if r['signal'] in mixed],'LONG','mixed')
    ex=evaluate(longs,'LONG','removed',True)
    for a in ('fills','W','positive','net_sum'):
        assert abs(e[a]+ex[a]-float(next(r[a] for r in read(ref/'metrics.csv') if r['period']==period and r['side']=='LONG' and r['arm']=='carry' and r['subset']=='all')))<1e-7
    print(period,Counter(r['kind'] for r in calendar if r['period']==period),sum(r['selected'] for r in longs if r['signal'] in mixed),len({d[:7] for d in mixed}),flush=True)
for name,records in [('random',summary),('attribution',allocation),('dates',calendar),('reconciliation',analytic)]:
    write(name+'.csv',[{k:round(float(v),9) if isinstance(v,(float,np.floating)) else v for k,v in r.items()} for r in records])
