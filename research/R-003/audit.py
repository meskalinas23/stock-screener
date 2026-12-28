"""Run from this directory with the immutable R-001 pairs.csv path as argument."""
import sys, json, zlib, base64, hashlib, csv, random, statistics
from pathlib import Path
from collections import Counter, defaultdict
def digest(raw):
    return hashlib.sha256(raw).hexdigest()
def decode(i):
    lines=Path(f'run{i}.txt').read_text().splitlines()
    def field(name):
        (v,)=[x[len(name)+1:] for x in lines if x.startswith(name+' ')]
        return v
    def read(name):
        n,h,size=field('DIGEST '+name).split()
        buf=''
        for line in lines:
            if line.startswith('DATA '+name+' '):
                _,_,pos,b=line.split()
                assert int(pos)==len(buf)
                buf+=b
        assert len(buf)==int(size)
        raw=zlib.decompress(base64.b64decode(buf,validate=True))
        assert digest(raw)==h
        obj=json.loads(raw)
        assert len(obj)==int(n)
        Path(f'{name}{i}.json').write_bytes(raw)
        return obj
    cov=read('coverage')
    assert field('UNIVERSE').split(',')==[x[0] for x in cov]
    rows=read('rows')
    counts=json.loads(field('COUNTS'))
    for j,c in enumerate(counts):
        assert sum(x[0]==j for x in rows)==c['matched']
        assert c['passed']==sum(c[k] for k in ('matched','split_purge','end_purge','unresolved'))
        assert c['possible']==c['occupied']+c['scanned']
    return cov,rows,read('sessions')
a,A,D=decode(0)
b,B,E=decode(1)
assert D==E==sorted(set(D)) and len(D)==1520
assert [D[i] for i in (-1008,-504,-26,-1)]==['2022-12-13','2024-12-16','2026-11-12','2026-12-18']
assert [x[:-1] for x in a]==[x[:-1] for x in b]
ix={d:i for i,d in enumerate(D)}

assert len(set(x[0] for x in a))==len(a)==503
starts={t:ix[s] for t,n,s,e,miss,h in a}
assert all(e==D[-1] and n==len(D)-ix[s] and miss==ix[s] for t,n,s,e,miss,h in a)
src=Path(sys.argv[1])
assert digest(src.read_bytes())=='5669e3dadfd4f4a3ad8eb43801c839c5364244cb75d41d007aecc70183e71dad'
with src.open() as f:
    old={(r['ticker'],r['date'],r['direction']):r for r in csv.DictReader(f)}
assert len(old)==2400
def cohort(rows,j):
    result={}
    last={}
    for r in sorted(rows,key=lambda r:r[2]):
        if r[0]!=j: continue
        _,t,d,side,o,*_=r
        k=tuple(r[1:4])
        i=ix[d]
        assert k not in result and side in ('LONG','SHORT') and i>=len(D)-(504 if j==0 else 1008)
        assert i-starts[t]>=260 and i+25<len(D) and D[i+1]==o
        assert not d<'2026'<=D[i+25]
        overlaps=[]
        for p in (5,8):
            status,exit_date,net=r[p:p+3]
            if status=='S':
                assert p==8 and not exit_date and net==0
                overlaps.append(0)
                continue
            assert status in 'WLE' and 1<=ix[exit_date]-i<=20
            if status=='E': assert ix[exit_date]-i==20
            if status=='L': assert net<=-5.099999
            if status=='W': assert net>-.1
            prior=last.get((t,p),'')
            overlaps.append(int((d if p==5 else o)<=prior))
            last[t,p]=max(exit_date,prior)
        assert not overlaps[0]
        result[k]=r+overlaps
    return result
C,F,G,H=[cohort(rows,j) for rows in [A,B] for j in (0,1)]
late=D[-504]
L={k:v for k,v in F.items() if k[1]>=late}
T={k:v for k,v in F.items() if k[1]<late}

def fmt(x):
    return '—' if x is None else f'{x:.3f}'
def panel(rows,p):
    eligible=len(rows)
    fills=[r for r in rows if r[p]!='S']
    n=len(fills)
    outcomes=Counter(r[p] for r in fills)
    w,l,e=[outcomes[k] for k in 'WLE']
    def avg(status):
        z=[r[p+2] for r in fills if r[p]==status]
        return fmt(sum(z)/len(z) if z else None)
    daily=defaultdict(float)
    months=defaultdict(lambda:[0,0,0.0])
    for r in fills:
        daily[r[2]]+=r[p+2]/100
        m=months[r[2][:7]]
        m[0]+=1
        m[1]+=r[p]=='W'
        m[2]+=r[p+2]
    peak=level=dd=0
    for date in sorted(daily):
        level+=daily[date]
        peak=max(peak,level)
        dd=max(dd,peak-level)
    total=sum(r[p+2] for r in fills)
    blocks=list(months.values())
    rng=random.Random(3003)
    rates=[]
    means=[]
    if len(blocks)>1:
        for _ in range(3000):
            count,wins,net=map(sum,zip(*rng.choices(blocks,k=len(blocks))))
            rates.append(100*wins/count)
            means.append(net/count)
    def interval(xs):
        if not xs: return '—'
        xs.sort()
        return f'{xs[75]:.3f} to {xs[2924]:.3f}'
    return [len({r[1] for r in rows}),len(daily),eligible,n,eligible-n,f'{w}/{l}/{e}',
            fmt(100*w/n),interval(rates),fmt(100*w/eligible),fmt(100*w/(w+l) if w+l else None),
            fmt(total/n),interval(means),fmt(total/eligible),avg('W'),avg('L'),fmt(total),fmt(dd),
            len(blocks),fmt(n/len(blocks)),sum(r[11+(p==8)] for r in fills)]
def subset(x,y):
    return {k:r for k,r in x.items() if k[1].startswith(y)}
groups=[('Added',T),('Reset',C),('Continuous recent',L),('Full',F),
        ('Reset dev',{k:r for k,r in C.items() if k[1]<'2026'}),('Reset validation',subset(C,'2026'))]
for name,x in [('Full',F),('Reset',C),('Added',T),('Recent',L)]:
    for y in sorted({k[1][:4] for k in x}):
        groups.append((name+' '+y,subset(x,y)))
groups.extend([('Second reset',G),('Second full',H)])
header='Period|Side|Entry|Symbols|Dates|Eligible|Fills|Skipped|W/L/E|Target/fill|95% block|Target/eligible|Decided|Mean/fill|95% block|Mean/eligible|Avg W|Avg L|Sum|DD|Months|Fills/month|Overlap'
lines=[header,'|'.join(['---']*len(header.split('|')))]
for label,x in groups:
    for side in ('All','LONG','SHORT'):
        rows=[v for k,v in x.items() if side=='All' or k[2]==side]
        if not rows: continue
        for p,entry in [(5,'Close'),(8,'Open')]:
            lines.append('|'.join(map(str,[label,side,entry]+panel(rows,p))))
Path('metrics.md').write_text('\n'.join(lines)+'\n')
with open('differences.csv','w',newline='') as f:
    writer=csv.writer(f,lineterminator='\n')
    writer.writerow(['left','right','ticker','date','side','only_in'])
    for u,v,x,y in [('archive','reset',old,C),('reset','recent',C,L),('reset','secondReset',C,G),('full','secondFull',F,H)]:
        for k in sorted(x.keys()^y.keys()):
            writer.writerow([u,v,*k,u if k in x else v])
        print(u,v,'shared/left only/right only',len(x.keys()&y.keys()),len(x.keys()-y.keys()),len(y.keys()-x.keys()))
print('Different bar hashes',sum(x!=y for x,y in zip(a,b)))
for x,y in [(C,G),(F,H),(C,L)]:
    common=x.keys()&y.keys()
    for p in (5,8):
        print('changed status/exit',sorted(k for k in common if x[k][p:p+2]!=y[k][p:p+2]),'max pp',max(abs(x[k][p+2]-y[k][p+2]) for k in common))
for p,u in [(5,'c'),(8,'v')]:
    common=old.keys()&C.keys()
    print('archive changes',sorted(k for k in common if old[k][u+'_exit']!=C[k][p+1] or old[k][u+'_status'][0].upper()!=C[k][p]),max(abs(float(old[k][u+'_net'])-C[k][p+2]) for k in common))
print('Early/late new keys',sum(k[1]<'2024-12-20' for k in C.keys()-old.keys()),sum(k[1]>D[-26] for k in old.keys()-C.keys()))
print('Cross-boundary',sum(r[6]>=late for r in T.values()),'last divergence',max(k[1] for k in C.keys()^L.keys()))
for x in [T,C,L,F]:
    print(min(k[1] for k in x),max(k[1] for k in x),sum(ix[k[1]]-starts[k[0]]<344 for k in x),sum(r[7]<-5.100001 for r in x.values()),sum(r[10]<-5.100001 for r in x.values()))
# Independent trading holiday check from November 2022 to cutoff.
from datetime import date,timedelta
holidays="""2022 1124 1226
2023 0102 0116 0220 0407 0529 0619 0704 0904 1123 1225
2024 0101 0115 0219 0329 0527 0619 0704 0902 1128 1225
2025 0101 0109 0120 0217 0418 0526 0619 0704 0901 1127 1225
2026 0101 0119 0216 0403 0525 0619 0703 0907 1126"""
closed=set()
for line in holidays.splitlines():
    y,*ds=line.split()
    closed.update(y+d for d in ds)
dates=[]
dt=date(2022,11,1)
while dt<=date(2026,12,18):
    if dt.weekday()<5 and dt.strftime('%Y%m%d') not in closed:
        dates.append(dt.isoformat())
    dt+=timedelta(days=1)
assert dates==D[-len(dates):]
for i,(rows,cov) in enumerate(((A,a),(B,b))):
    with open(f'trades{i}.csv','w',newline='') as out:
        writer=csv.writer(out,lineterminator='\n')
        writer.writerow('schedule ticker signal side next_session close_result close_exit close_net open_result open_exit open_net close_overlap open_overlap'.split())
        for group in ((C,F) if i==0 else (G,H)):
            writer.writerows(group.values())
    with open(f'manifest{i}.csv','w',newline='') as out:
        writer=csv.writer(out,lineterminator='\n')
        writer.writerow('ticker bars first last missing_before_first sha256'.split())
        writer.writerows(cov)
