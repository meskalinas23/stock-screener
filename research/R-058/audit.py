"""R-058 offline matched selection diagnostic. Python 3.12.16, standard library."""
import csv,hashlib,math,random,shutil,subprocess,sys,tempfile
from collections import Counter,defaultdict
from pathlib import Path
from statistics import stdev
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
assert sha(study/'outputs.sha256')=='bbdea95d0ae4c07c97d0dd19f9bb299bc3b18deb217e4b247bd5da465779e825'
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
    controls={(r['period'],r['side']):r for r in read(root/'metrics.csv') if r['arm']=='retained'}

N=12000
seed=10058
rng=random.Random(seed)
def month(d): return 12*int(d[:4])+int(d[5:7])
def avg(x): return math.fsum(x)/len(x) if x else None
def bounds(x):
    v=sorted(x)
    return (v[len(v)//40],v[len(v)-1-len(v)//40]) if v else (None,None)
def dd(rows,field):
    daily=defaultdict(float)
    for r in rows: daily[r[field]]+=r['net']*.01
    level=peak=worst=0
    for d in sorted(daily):
        level+=daily[d]
        peak=max(peak,level)
        worst=max(worst,peak-level)
    return worst
def measure(rows,eligible):
    n=len(rows)
    nets=[r['net'] for r in rows]
    losses=sorted(-p for p in nets if p<0)
    w,l,e=[sum(r['base_status']==z for r in rows) for z in 'WLE']
    assert w+l+e==n
    positive=sum(x>0 for x in nets)
    events=Counter()
    last={}
    overlap=slots=peak=0
    for r in sorted(rows,key=lambda r:r['auction']):
        t=r['ticker']
        overlap+=r['auction']<=last.get(t,'')
        last[t]=max(last.get(t,''),r['base_exit'])
        events[r['auction'],0]+=1
        events[r['base_exit'],1]-=1
    for k in sorted(events):
        slots+=events[k]
        peak=max(peak,slots)
    assert slots==0
    return dict(target=100*w/n,positive=100*positive/n,net_fill=avg(nets),net_original=math.fsum(nets)/eligible,
        W=w,L=l,E=e,profitable=positive,negative=len(losses),flat=n-positive-len(losses),
        avg_win=avg([p for p in nets if p>0]),avg_loss=avg([p for p in nets if p<0]),
        gaps=sum(int(r['base_gap']) for r in rows),dual=sum(int(r['base_both']) for r in rows),
        p95=losses[int(.95*(len(losses)-1))] if losses else None,
        p99=losses[int(.99*(len(losses)-1))] if losses else None,worst=min(nets),
        mean_days=avg([int(r['base_day']) for r in rows]),overlap=overlap,peak_slots=peak,
        dd_signal=dd(rows,'signal'),dd_exit=dd(rows,'base_exit'))

def totals(rows,weight):
    return [math.fsum(r[weight]*r[k] for r in rows) for k in ('hit','profit','net')]
def rates(t,n,E):
    return [100*t[0]/n if n else None,100*t[1]/n if n else None,t[2]/n if n else None,t[2]/E if E else None]
fields=['target','positive','net_fill','net_original']
panels=[]
stats=[]
boot=[]
months=[]
strata=[]
draw_hash=[]
for name,rows,keys,fills,keep in [('Full',full,3704,3702,21),('Reset',reset,2447,2447,10)]:
    rows.sort(key=lambda r:(r['signal'],r['side'],r['ticker']))
    groups=defaultdict(list)
    assert len(rows)==keys==len({(r['signal'],r['side'],r['ticker']) for r in rows})
    for idx,r in enumerate(rows):
        r.update(idx=idx,net=float(r['base_net']),hit=int(r['base_status']=='W'),profit=int(float(r['base_net'])>0),
                 actual=int(r['base_status']!='S' and r['cohort']=='retained'),weight=0,draws=0)
        if r['base_status']!='S': groups[r['signal'],r['side']].append(idx)
    assert sum(map(len,groups.values()))==fills and sum(r['actual'] for r in rows)==keep
    active=[]
    for (day,side),pool in sorted(groups.items()):
        k=sum(rows[i]['actual'] for i in pool)
        for i in pool: rows[i]['weight']=k/len(pool)
        strata.append(dict(schedule=name,signal=day,side=side,pool=len(pool),selected=k,choice=0<k<len(pool),
            retained=' '.join(rows[i]['ticker'] for i in pool if rows[i]['actual'])))
        if k: active.append((pool,k))
    draws=[]
    digest=hashlib.sha256()
    for trial in range(N):
        sample=[]
        for pool,k in active:
            picks=rng.sample(pool,k) if len(pool)>k else pool
            assert len(set(picks))==k
            sample.extend(picks)
        assert len(set(sample))==keep
        digest.update((','.join(map(str,sorted(sample)))+'\n').encode())
        for i in sample: rows[i]['draws']+=1
        draws.append([rows[i] for i in sorted(sample)])
    draw_hash.append(dict(schedule=name,seed=seed,draws=N,sha256=digest.hexdigest()))
    columns='idx signal side ticker auction base_exit base_status base_net base_gap base_both cohort actual weight draws'.split()
    write(name+'.csv',[{k:r[k] for k in columns} for r in rows])
    specs=([('Full','2022-12-13','2026-12-18'),('Earlier','2022-12-13','2024-12-15'),('Recent','2024-12-16','2026-12-18')]
           if name=='Full' else [('Reset','2024-12-16','2026-12-18'),('Development','2024-12-16','2025-12-31'),('Validation','2026-01-01','2026-12-18')])
    for label,start,end in specs:
        m=month(end)-month(start)+1
        for side in ('Both','LONG','SHORT'):
            key=dict(period=label,side=side)
            def match(r): return start<=r['signal']<=end and side in ('Both',r['side'])
            pop=[r for r in rows if match(r)]
            selected=[r for r in pop if r['actual']]
            n,E=len(selected),len(pop)
            assert n==int(controls[label,side]['fills'])
            chosen=[(p,k) for p,k in active if match(rows[p[0]])]
            assert sum(k for p,k in chosen)==n
            panels.append(dict(**key,eligible=E,pool_fills=sum(r['base_status']!='S' for r in pop),
                slots=n,strata=len(chosen),choice_slots=sum(k for p,k in chosen if len(p)>k),
                choice_strata=sum(len(p)>k for p,k in chosen),months=m,
                active_months=len({r['signal'][:7] for r in selected}),frequency=n/m))
            if not n:
                assert (label,side)==('Development','SHORT')
                for k in fields:
                    val=0 if k=='net_original' else None
                    stats.append(dict(**key,metric=k,actual=val,exact=val,random_mean=val,lo=val,hi=val,
                        ge=1 if val==0 else None,valid=N if val==0 else 0,mc_se=val))
                for j in range(month(start),month(end)+1):
                    months.append(dict(**key,ym=f'{j//12}-{j%12+1:02}',eligible=sum(month(r['signal'])==j for r in pop),
                        slots=0,hits=0,expected_hits=0,positive=0,expected_positive=0,net=0,expected_net=0))
                actual=dict.fromkeys(fields,None)
                actual['net_original']=0
                exact=actual.copy()
            else:
                exact=dict(zip(fields,rates(totals(pop,'weight'),n,E)))
                actual=measure(selected,E)
                for k,c in zip(fields,['target_fill','positive_pct','mean_fill','per_original']):
                    assert abs(actual[k]-float(controls[label,side][c]))<1e-7
                values=defaultdict(list)
                for trial in draws:
                    sample=[r for r in trial if match(r)]
                    assert len(sample)==n
                    for k,x in measure(sample,E).items():
                        if x is not None: values[k].append(x)
                for k,x in actual.items():
                    vals=values[k]
                    mu=avg(vals)
                    se=stdev(vals)/math.sqrt(len(vals)) if len(vals)>1 else None
                    if k in fields: assert abs(mu-exact[k])<=6*se+1e-10
                    lo,hi=bounds(vals)
                    stats.append(dict(**key,metric=k,actual=x,exact=exact.get(k),random_mean=mu,lo=lo,hi=hi,
                        ge=sum(z>=x for z in vals)/len(vals) if vals and x is not None else None,
                        valid=len(vals),mc_se=se))
            blocks=[]
            for j in range(month(start),month(end)+1):
                group=[r for r in pop if month(r['signal'])==j]
                a,b=totals(group,'actual'),totals(group,'weight')
                slots=sum(r['actual'] for r in group)
                blocks.append([len(group),slots,*[u-v for u,v in zip(a,b)]])
                months.append(dict(**key,ym=f'{j//12}-{j%12+1:02}',eligible=len(group),slots=slots,
                    hits=a[0],expected_hits=b[0],positive=a[1],expected_positive=b[1],net=a[2],expected_net=b[2]))
            br=random.Random(seed)
            changes=[[] for _ in fields]
            for _ in range(N):
                count,size,*diff=map(math.fsum,zip(*br.choices(blocks,k=m)))
                for dest,x in zip(changes,rates(diff,size,count)):
                    if x is not None: dest.append(x)
            for k,vals in zip(fields,changes):
                lo,hi=bounds(vals)
                boot.append(dict(**key,metric=k,delta=actual[k]-exact[k] if actual[k] is not None else None,lo=lo,hi=hi,valid=len(vals),undefined=N-len(vals)))
for f,data in [('panels',panels),('summary',stats),('bootstrap',boot),('monthly',months),('strata',strata),('draws',draw_hash)]:
    write(f+'.csv',data)
print(len(panels),'panels',len(boot),'paired contrasts')

def fmt(v): return '—' if v is None else f'{v:.4f}' if abs(v)>=.00005 else '0'
lines=['Period|Side|Measure|Actual|Exact random|Draw mean|95% draw range|Draws ≥ actual %|Δ vs exact|95% month interval|Undefined draws',
       '|'.join(['---']*11)]
for r,b in zip([x for x in stats if x['metric'] in fields],boot,strict=True):
    assert all(r[k]==b[k] for k in ('period','side','metric'))
    lines.append('|'.join([r['period'],r['side'],r['metric'],fmt(r['actual']),fmt(r['exact']),fmt(r['random_mean']),
        fmt(r['lo'])+' to '+fmt(r['hi']),fmt(100*r['ge'] if r['ge']!=None else None),
        fmt(b['delta']),fmt(b['lo'])+' to '+fmt(b['hi']),str(b['undefined'])]))
(out/'tables.md').write_text('\n'.join(lines)+'\n')
