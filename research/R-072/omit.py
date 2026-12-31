"""R-072. Run after reproducing R-071. No price or trade rows exported."""
import csv, hashlib, json, sys
from pathlib import Path
from statistics import median
import numpy as np

if not __debug__:
    raise RuntimeError("Assertions required")
out=Path(__file__).resolve().parent
archive,ref=map(Path,sys.argv[1:])
def verify(root,manifest):
    for line in manifest.strip().splitlines():
        h,f=line.split()
        assert Path(f).name==f and hashlib.sha256((root/f).read_bytes()).hexdigest()==h,f

verify(ref,"""9b3e1de87d885c06110caa08b40d2e0720b24bdf6510a4937b3d4b1a25092f51  audit.py
e480abe02abeb83bf5904dee9ea6bdc154489bc9f87f14d640b35246adc47fa1  inputs.sha256
4202db8ea4ccda98f072b99ff7d02ad628e3c908725d1fa8ae3ae564c2eb2152  intervals.csv
0ab8ad956043e57a7f754cc439af967c7504b02259e38c7c291011a6ec3830d6  metrics.csv
1ccbc030cd3f56ed25a33b2d9264ae2e1df83fa920ce3d49d97bebeeb87a9c08  monthly.csv
f35bcd0dd387d7239f8b23100803060c17cdf05ec67dad53615b43b8f37b210e  migrations.csv
774bc0f3d21f4ac00d95a4d2ec01974305d2ddd679803cfb1737e5157fbc8c11  tables.md
fca3f9596eafbedcb736833d602d492b38d3c1f0bc9286f9b7e2efc01ca41958  local.sha256""")
verify(archive,(ref/'inputs.sha256').read_text())
verify(ref,(ref/'local.sha256').read_text())
for name in ('inputs.sha256','local.sha256','metrics.csv','tables.md','intervals.csv','monthly.csv','migrations.csv'):
    (out/name).write_bytes((ref/name).read_bytes())

def read(f):
    with f.open() as stream:
        return list(csv.DictReader(stream))

def write(name,rows):
    with (out/name).open('w',newline='') as stream:
        w=csv.DictWriter(stream,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        for row in rows:
            w.writerow({k:round(v,9) if isinstance(v,(float,np.floating)) else v for k,v in row.items()})

dates=json.loads((archive/'frozen.json').read_text())['sessions']
idx={d:i for i,d in enumerate(dates)}
days={'Full':dates[-1008:],'Earlier':dates[-1008:-504],'Recent':dates[-504:],'Reset':dates[-504:],
      'Development':[d for d in dates[-504:] if d<'2026'],'Validation':[d for d in dates[-504:] if d>='2026']}

controls={(r['period'],r['arm']):r for r in read(ref/'metrics.csv') if r['side']=='Both' and r['subset']=='all'}
summary=[]
def dd(t,w):
    flows=np.bincount(t,weights=w,minlength=len(dates))
    path=np.cumsum(flows)*.01
    assert abs(path[-1]-.01*sum(w.tolist()))<1e-8
    return float(max(np.maximum.accumulate(path)-path))

def run(period,sessions):
    full=period in ('Full','Earlier','Recent')
    label='full' if full else 'reset'
    rows=[r for i in range(4 if full else 3) for r in read(ref/f'{label}-{i}.csv')]
    assert len(rows)==(3704 if full else 2447)
    rows=[r for r in rows if sessions[0]<=r['signal']<=sessions[-1]]
    assert len(rows)==len({(r['ticker'],r['side'],r['signal']) for r in rows})
    def col(k): return np.array([r[k] for r in rows])
    def date(k): return np.array([idx.get(r[k],0) for r in rows])
    s,e,p=date('signal'),date('base_exit'),date('partial_date')
    months=np.array([d[:7] for d in col('signal')])
    fill=col('base_status')!='S'
    hit=col('base_status')=='W'
    short=col('side')=='SHORT'
    part=p>0
    base,test,first,last=[col(k).astype(float) for k in ('base_net','test_net','partial_net','final_net')]
    assert np.array_equal(hit,col('test_status')=='W') and np.array_equal(e,date('test_exit'))
    assert np.array_equal(first+last,test) and np.array_equal(base[~part],test[~part])
    assert np.all(short[part] & (s[part]<p[part]) & (p[part]<=e[part]))
    assert np.allclose(test[part],2.94+.4*base[part],rtol=0,atol=1e-10)
    assert np.all((e>0)==fill) and np.all(base[~fill]==0)
    def evaluate(mask):
        f=mask & fill
        a=f & part
        n,m=int(mask.sum()),int(f.sum())
        assert n and m
        rec=dict(keys=n,fills=m,skips=n-m,partials=int(a.sum()),active=len(set(months[a])))
        for arm,v in [('base',base),('test',test)]:
            z=v[f]
            losses=np.sort(-z[z<0])
            assert len(losses)>0
            booked=dd(e[f],z) if arm=='base' else dd(np.r_[p[a],e[f]],np.r_[first[a],last[f]])
            values=dict(target_fill=100*hit[f].mean(),positive_pct=100*(z>0).mean(),
                mean_fill=z.mean(),mean_eligible=z.sum()/n,dd_signal=dd(s[f],z),dd_exit=booked,
                loss_p95=losses[int(.95*(len(losses)-1))],loss_p99=losses[int(.99*(len(losses)-1))])
            rec.update({arm+'_'+k:v for k,v in values.items()})
        for k in values:
            b,t=rec['base_'+k],rec['test_'+k]
            if k.startswith(('dd_','loss_')):
                assert b>0
                rec[k+'_relative']=100*(t-b)/b
            else: rec[k]=t-b
        for name,side in [('long',~short),('short',short)]:
            h=f & side
            rec[name+'_fills']=int(h.sum())
            for arm,v in [('base',base),('test',test)]:
                rec[name+'_'+arm+'_contribution']=v[h].sum()/m
            rec[name+'_positive_lift']=100*((test[h]>0).sum()-(base[h]>0).sum())/m
            rec[name+'_net_lift']=(test[h]-base[h]).sum()/m
        assert abs(rec['short_net_lift']-rec['mean_fill'])<1e-10
        assert abs(rec['short_positive_lift']-rec['positive_pct'])<1e-10
        return rec

    intact=evaluate(np.ones(len(s),bool))
    for arm in ('base','test'):
        ctrl=controls[period,arm]
        assert intact['keys']==int(ctrl['eligible']) and intact['fills']==int(ctrl['fills'])
        for k,v in intact.items():
            if k.startswith(arm+'_'): assert abs(v-float(ctrl[k[len(arm)+1:]]))<1e-7
    gates=dict(positive_pct=lambda x:x>=2,target_fill=lambda x:x==0,mean_fill=lambda x:x>0,
               mean_eligible=lambda x:x>0,partials=lambda x:x>=100,active=lambda x:x>=6)
    for k in ('dd_signal','dd_exit','loss_p95','loss_p99'):
        gates[k+'_relative']=lambda x:x<=10
    results=[]
    for j in range(len(sessions)-62):
        lo,hi=idx[sessions[j]],idx[sessions[j+62]]
        assert hi-lo==62
        mask=(s<lo)|(s>hi)
        rec=evaluate(mask)
        omitted=~mask
        assert abs(rec['mean_fill']*rec['fills']+sum((test-base)[omitted])-sum(test-base))<1e-7
        assert rec['partials']+int(part[omitted].sum())==intact['partials']
        rec.update(start=dates[lo],end=dates[hi],removed=int(omitted.sum()),
            final_in_block=int((mask & (lo<=e)&(e<=hi)).sum()),
            partial_in_block=int((mask & (lo<=p)&(p<=hi)).sum()))
        rec['failures']=' '.join(k for k,fn in gates.items() if not fn(rec[k]))
        results.append(rec)
    assert len(results)==len(sessions)-62
    write(period+'.csv',results)
    for k in list(intact)+['removed','final_in_block','partial_in_block']:
        vals=[r[k] for r in results]
        assert all(np.isfinite(vals))
        summary.append(dict(period=period,metric=k,windows=len(vals),intact=intact.get(k),
            minimum=min(vals),median=median(vals),maximum=max(vals),
            failures=sum(not gates[k](v) for v in vals) if k in gates else None,
            undefined=0))
    print(period,len(sessions),len(results),sum(bool(r['failures']) for r in results))

for panel,sessions in days.items():
    run(panel,sessions)
write('summary.csv',summary)
