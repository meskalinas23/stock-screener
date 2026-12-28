"""Python 3.11+, standard library. Run from repository root."""
from collections import defaultdict, Counter
import csv, hashlib, json, random, statistics
from pathlib import Path

root=Path(__file__).resolve().parent
manifest=json.loads((root/'manifest.json').read_text())
for path,key in [(root/'pairs.csv','pairs'),(Path('reports/backtest_stops.csv'),'source')]:
    assert hashlib.sha256(path.read_bytes()).hexdigest()==manifest[key+'_sha256']
with (root/'pairs.csv').open() as f:
    data=list(csv.DictReader(f))
with open('reports/backtest_stops.csv') as f:
    frozen=list(csv.DictReader(f))
def key(r):
    return (r['ticker'],r['date'],r['direction'])
assert len(data)==2400 and set(map(key,data))==set(map(key,frozen))
for r in data:
    if r['c_status']!='missing':
        assert r['date']<r['open_date']<=r['c_exit']<='2026-12-18'
        if r['v_status']!='skip':
            assert r['open_date']<=r['v_exit']<='2026-12-18'
        if r['date']<'2026':
            assert max(r['c_exit'],r['v_exit'])<'2026'
def avg(a):
    return statistics.mean(a) if a else float('nan')

print('# R-001 paired execution audit')
print('Recovered control / total',sum(r['c_status']!='missing' for r in data),len(data))
print('Status reconciliation',dict(Counter(r['frozen']+' > '+r['c_status'] for r in data)))
covered=[r for r in data if r['c_status']!='missing']
if not covered:
    raise SystemExit('No price coverage')
print('Control exit dates changed',sum(r['c_exit']!=r['frozen_exit'] for r in covered))
print('Mean / max absolute net revision (pp)',avg([abs(float(r['c_net'])-float(r['frozen_net'])) for r in covered]),max(abs(float(r['c_net'])-float(r['frozen_net'])) for r in covered))
for field in ['close_revision_bp','target_revision_bp']:
    xs=sorted(abs(float(r[field])) for r in covered)
    print(field,'absolute median / max / count over 1 bp',xs[len(xs)//2],xs[-1],sum(v>1 for v in xs))
for r in covered:
    if r['c_status']!=r['frozen'] or r['c_exit']!=r['frozen_exit'] or abs(float(r['c_net'])-float(r['frozen_net']))>.02:
        print('Revision',key(r),r['frozen'],r['c_status'],r['frozen_exit'],r['c_exit'],round(float(r['c_net'])-float(r['frozen_net']),4))
rng=random.Random(411)
def stat(group,k):
    filled=[r for r in group if r[k+'_status'] in ('win','loss','expired')]
    wins=[float(r[k+'_net']) for r in filled if r[k+'_status']=='win']
    losses=[float(r[k+'_net']) for r in filled if r[k+'_status']=='loss']
    w,l,n=len(wins),len(losses),len(filled)
    daily=defaultdict(float)
    last={}
    overlaps=0
    for r in filled:
        daily[r['date']]+=float(r[k+'_net'])/100
        entry=r['date'] if k=='c' else r['open_date']
        overlaps+=entry<=last.get(r['ticker'],'')
        last[r['ticker']]=max(last.get(r['ticker'],''),r[k+'_exit'])
    peak=level=dd=0
    for d in sorted(daily):
        level+=daily[d]
        peak=max(level,peak)
        dd=max(dd,peak-level)
    total=sum(daily.values())*100
    m=len({r['date'][:7] for r in group})
    print(f'|{k}|{len(group)}|{n}|{100*n/len(group):.2f}|{w}/{l}/{n-w-l}|{100*w/n:.2f}|{100*w/len(group):.2f}|{100*w/(w+l):.2f}|{avg(wins):+.3f}|{avg(losses):+.3f}|{total/n:+.4f}|{total/len(group):+.4f}|{dd:.3f}|{n/m:.1f}|{overlaps}|')
    return w,n,total

def bootstrap(group):
    months=defaultdict(lambda:[0.]*7)
    for r in group:
        b=months[r['date'][:7]]
        b[6]+=1
        for offset,k in [(0,'c'),(3,'v')]:
            st=r[k+'_status']
            b[offset]+=st=='win'
            b[offset+1]+=st in ('win','loss','expired')
            b[offset+2]+=float(r[k+'_net'] or 0)
    def metrics(blocks):
        w,n,p,u,m,q,e=map(sum,zip(*blocks))
        return (100*w/n,100*u/m,100*(u/m-w/n),100*(u-w)/e,p/n,q/m,q/m-p/n,(q-p)/e)
    blocks=list(months.values())
    values=metrics(blocks)
    draws=[metrics(rng.choices(blocks,k=len(blocks))) for _ in range(4000)]
    out=[]
    for est,col in zip(values,zip(*draws)):
        col=sorted(col)
        out.append(f'{est:+.3f} [{col[100]:+.3f}, {col[3899]:+.3f}]')
    print('\n'+' / '.join(out)+'\n')

for val in (False,True):
    for side in ('All','LONG','SHORT'):
        rows=[r for r in data if (r['date']>='2026')==val and (side=='All' or r['direction']==side)]
        print('\n##','Validation' if val else 'Development',side,'\n')
        print('Missing',sum(r['c_status']=='missing' for r in rows),'open skips',sum(r['v_status']=='skip' for r in rows))
        print('Stop gaps c/v',*[sum(int(r[k+'_gap_stop']) for r in rows) for k in ['c','v']])
        for name,g in [('Eligible',rows),('Common',[r for r in rows if r['v_status'] not in ('skip','missing')])]:
            print('\n###',name,'\n')
            print('|Arm|Keys|Fills|Fill %|W/L/E|T/F|T/K|Decided|Win|Loss|Net/F|Net/K|DD|F/mo|Overlap|')
            print('|---|'+'---:|'*14)
            for k in ['c','v']:
                stat(g,k)
            bootstrap(g)
        pairs=[r for r in rows if r['v_status'] not in ('missing','skip')]
        print('Mean directional overnight move, percent',round(avg([float(r['gap_pct']) for r in pairs]),4))
        print('Lost / gained targets',sum(r['c_status']=='win' and r['v_status']!='win' for r in pairs),sum(r['v_status']=='win' and r['c_status']!='win' for r in pairs))
