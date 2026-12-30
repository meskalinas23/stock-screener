"""R-059. Offline, Python 3.12.16 and numpy 2.3.5."""
import csv,hashlib,shutil,sys,subprocess,tempfile
from collections import defaultdict
from pathlib import Path
import numpy as np
assert __debug__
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
    control={(r['period'],r['side'],r['arm']):r for r in read(root/'metrics.csv')}
    calendar=read(root/'daily.csv')
N=12000
rng=np.random.default_rng(10059)
daily=[]
metrics=[]
months=[]
tests=[]
intervals=[]
def month(d): return 12*int(d[:4])+int(d[5:7])-1
def bounds(x): return np.quantile(x,[.025,.975],method='linear')
def simulate(name,rows):
    days=[r['date'] for r in calendar if r['schedule']==name]
    batches=defaultdict(list)
    closing=defaultdict(list)
    last=defaultdict(list)
    A=np.zeros((len(rows),N+2),bool)
    overlap=np.zeros_like(A)
    for i,r in enumerate(rows):
        if r['base_status']=='S': continue
        batches[r['auction']].append(i)
        closing[r['base_exit']].append(i)
        assert r['signal']<r['auction']<=r['base_exit']
    live=np.zeros(N+2,dtype=int)
    for day in days:
        ids=batches[day]
        k=len(ids)
        if k:
            free=100-live[1:]
            assert free.min()>=0
            # Row-wise independent uniform permutations, even when everyone fits.
            order=rng.permuted(np.broadcast_to(np.arange(k),(N,k)),axis=1)
            A[ids,0]=True
            A[ids,1]=np.arange(k)<free[0]
            for rank in range(k):
                A[np.asarray(ids)[order[:,rank]],np.arange(N)+2]=free[1:]>rank
            admitted=A[ids].sum(axis=0,dtype=int)
            assert np.array_equal(admitted[1:],np.minimum(free,k))
            for i in ids:
                r=rows[i]
                t=r['ticker']
                last[t]=[j for j in last[t] if rows[j]['base_exit']>=day]
                if last[t]: overlap[i]=A[i]&A[last[t]].any(axis=0)
                last[t].append(i)
            live+=admitted
            daily.append(dict(schedule=name,auction=day,candidates=k,alpha_blocked=k-admitted[1],
                binding_paths=int((admitted[2:]<k).sum()),mean_blocked=k-admitted[2:].mean(),
                min_admitted=admitted[2:].min(),max_admitted=admitted[2:].max(),max_slots=live[2:].max()))
        assert live[1:].max()<=100
        if closing[day]: live-=A[closing[day]].sum(axis=0,dtype=int)
        assert live.min()>=0
    assert not live.any()
    assert np.array_equal(A[:,1],[int(r['keep']) for r in rows])
    assert np.array_equal(overlap[:,1],[int(r['capped_overlap']) for r in rows])
    cols='ticker signal side auction base_status base_exit base_net keep'.split()
    write(name+'.csv',[dict(**{c:r[c] for c in cols},admitted=int(a[2:].sum()),probability=a[2:].mean())
                       for r,a in zip(rows,A)])
    # Independently follow active lists on a deterministic subset of paths.
    for j in range(2,N+2,101):
        active=[]
        for day in days:
            active=[i for i in active if rows[i]['base_exit']>=day]
            chosen=[i for i in batches[day] if A[i,j]]
            assert len(chosen)==min(len(batches[day]),100-len(active))
            active.extend(chosen)
    return A,overlap

def bootstrap(key,B):
    # B[month, path, (fills, hits, profitable, net, eligible)].
    # Group paths by identical vectors of monthly fill counts. Within a group
    # the denominator is common in every resample, so means commute exactly.
    w=np.random.default_rng(10059).multinomial(NMONTH,[1/NMONTH]*NMONTH,size=N)
    base=w@B[:,0,:]
    counts,groups,freq=np.unique(B[:,2:,0].T,axis=0,return_inverse=True,return_counts=True)
    delta=np.zeros((N,4))
    for j,c in enumerate(counts):
        sub=w@B[:,2:,:][:,groups==j,:].mean(axis=1)
        assert np.allclose(sub[:,0],w@c)
        with np.errstate(invalid='ignore',divide='ignore'):
            delta[:,:3]+=(sub[:,1:4]/sub[:,0,None]-base[:,1:4]/base[:,0,None])*(freq[j]/N)
            delta[:,3]+=(sub[:,3]-base[:,3])/base[:,4]*(freq[j]/N)
    delta[:,:2]*=100
    for field,x in zip(('target_fill','positive_pct','mean_fill','mean_eligible'),delta.T):
        v=x[np.isfinite(x)]
        lo,hi=bounds(v)
        intervals.append(dict(**key,metric=field,lo=lo,hi=hi,valid=len(v),undefined=N-len(v),patterns=len(counts)))

def panel(label,side,rows,A,O,start,end):
    global NMONTH
    NMONTH=month(end)-month(start)+1
    key=dict(period=label,side=side)
    ids=[i for i,r in enumerate(rows) if start<=r['signal']<=end and side in ('Both',r['side'])]
    B=np.zeros((NMONTH,N+2,5))
    events=defaultdict(list)
    books=[defaultdict(list),defaultdict(list)]
    losses=[]
    totals={k:np.zeros(N+2) for k in ('L','E','gaps','ambiguous','negative','avg_positive','avg_negative','overlap','mean_bars')}
    for i in ids:
        r=rows[i]
        m=month(r['signal'])-month(start)
        B[m,:,4]+=1
        status=r['base_status']
        if status=='S': continue
        a=A[i]
        x=float(r['base_net'])
        B[m,:,0]+=a
        if status=='W': B[m,:,1]+=a
        else: totals[status]+=a
        if x>0: B[m,:,2]+=a
        if x<0:
            totals['negative']+=a
            losses.append((-x,i))
        B[m,:,3]+=a*x
        totals['avg_positive' if x>0 else 'avg_negative']+=a*x
        if int(r['gap']): totals['gaps']+=a
        if int(r['both']): totals['ambiguous']+=a
        totals['overlap']+=O[i]
        totals['mean_bars']+=a*(ix[r['base_exit']]-ix[r['signal']])
        events[r['auction'],0].append(i)
        events[r['base_exit'],1].append(i)
        for book,field in zip(books,('signal','base_exit')): book[r[field]].append((i,x))
    n,w,p,net,eligible=B.sum(axis=0).T
    assert np.all(n==w+totals['L']+totals['E']) and n.min()>0
    totals.update(eligible=eligible,fills=n,W=w,positive=p,net_sum=net,per_month=n/NMONTH,
        active_months=(B[:,:,0]>0).sum(axis=0),target_fill=100*w/n,positive_pct=100*p/n,
        mean_fill=net/n,mean_eligible=net/eligible)
    totals['mean_bars']/=n
    totals['avg_positive']/=p
    totals['avg_negative']/=totals['negative']
    live=np.zeros(N+2)
    peak=live.copy()
    for day,k in sorted(events):
        live+=A[events[day,k]].sum(axis=0,dtype=int)*(1-2*k)
        np.maximum(peak,live,out=peak)
    totals['peak_slots']=peak
    assert not live.any() and peak[1:].max()<=100
    for book,field in zip(books,('dd_signal','dd_exit')):
        level=np.zeros(N+2)
        top=level.copy()
        dd=level.copy()
        for day in sorted(book):
            daynet=np.zeros(N+2)
            for i,x in book[day]: daynet+=A[i]*(x*.01)
            level+=daynet
            np.maximum(top,level,out=top)
            np.maximum(dd,top-level,out=dd)
        totals[field]=dd
    rank=np.zeros(N+2)
    for f in ('loss_p95','loss_p99','worst_net'): totals[f]=rank.copy()
    for loss,i in sorted(losses,reverse=True):
        for q,f in ((.95,'loss_p95'),(.99,'loss_p99'),(1,'worst_net')):
            mask=A[i]&(rank==totals['negative']-1-np.floor(q*(totals['negative']-1)))
            totals[f][mask]=loss if q<1 else -loss
        rank+=A[i]
        if (rank>totals['negative']*.05+1).all(): break
    for f,v in totals.items():
        assert np.isfinite(v).all()
        for j,arm in enumerate(('base','capped')):
            ref=control[label,side,arm]
            if f in ref: assert abs(v[j]-float(ref[f]))<1e-7,(key,f,v[j],ref[f])
        x=v[2:]
        lo,hi=bounds(x)
        metrics.append(dict(**key,metric=f,uncapped=v[0],alphabetical=v[1],random_mean=x.mean(),lo=lo,hi=hi,
            alpha_percentile=100*((x<v[1]).mean()+.5*(x==v[1]).mean()),delta=x.mean()-v[0]))
    hit=w[2:]*n[0]<w[0]*n[2:]
    below=net[2:]<net[0]
    tests.append(dict(**key,paths=N,hit_lower=hit.mean(),net_lower=below.mean(),joint_count=(hit&below).sum(),
        joint=(hit&below).mean(),binding_paths=(n[2:]<n[0]).sum()))
    for j,b in enumerate(B):
        y=month(start)+j
        ym=f'{y//12}-{y%12+1:02}'
        assert b[0,4]==sum(rows[i]['signal'][:7]==ym for i in ids)
        for f,v in zip(('fills','targets','profitable','net_sum','eligible'),b.T):
            lo,hi=bounds(v[2:])
            months.append(dict(**key,month=f'{y//12}-{y%12+1:02}',field=f,uncapped=v[0],alphabetical=v[1],
                random_mean=v[2:].mean(),lo=lo,hi=hi,mean_change=v[2:].mean()-v[0]))
    bootstrap(key,B)

for name,rows,num,valid,accepted,spec in [
 ('full',full,3704,3702,3466,[('Full','2022-12-13','2026-12-18'),('Earlier','2022-12-13','2024-12-15'),('Recent','2024-12-16','2026-12-18')]),
 ('reset',reset,2447,2447,2211,[('Reset','2024-12-16','2026-12-18'),('Development','2024-12-16','2025-12-31'),('Validation','2026-01-01','2026-12-18')])]:
    rows.sort(key=lambda r:(r['auction'],r['ticker'],r['side'],r['signal']))
    assert len(rows)==num and sum(r['base_status']!='S' for r in rows)==valid
    ix={d:j for j,d in enumerate(r['date'] for r in calendar if r['schedule']==name)}
    A,O=simulate(name,rows)
    assert A[:,1].sum()==accepted
    for label,start,end in spec:
        for side in ('Both','LONG','SHORT'):
            panel(label,side,rows,A,O,start,end)
        print(tests[-3],flush=True)
for file,data in [('auctions',daily),('metrics',metrics),('monthly',months),('hypothesis',tests),('bootstrap',intervals)]:
    write(file+'.csv',data)

lines=['Period|Side|Measure|Uncapped|Alphabetical|Random mean|95% ordering range|Alpha percentile|Mean Δ|95% month Δ',
       '|'.join(['---']*10)]
for b in intervals:
    r=next(r for r in metrics if all(r[k]==b[k] for k in ('period','side','metric')))
    lines.append('|'.join([r['period'],r['side'],r['metric'],*[f'{r[k]:.4f}' for k in ('uncapped','alphabetical','random_mean')],
        f"{r['lo']:.4f} to {r['hi']:.4f}",f"{r['alpha_percentile']:.2f}",f"{r['delta']:.4f}",f"{b['lo']:.4f} to {b['hi']:.4f}"]))
(out/'tables.md').write_text('\n'.join(lines)+'\n')
