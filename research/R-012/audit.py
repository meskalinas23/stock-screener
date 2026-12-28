"""R-012. Pass the frozen R-010 evidence directory. Python 3.12 standard library."""
if not __debug__:
    raise RuntimeError("Validation requires assertions")
import base64,csv,hashlib,json,math,random,sys,zlib,struct
from collections import Counter,defaultdict
from pathlib import Path
from statistics import mean
from fractions import Fraction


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
    if name=='rows': assert h=='87f0bc57b0554e3736261741999458086f7193490b8d5d69f715d03a3bdbbf9d'
    if name=='windows': assert h=='c02c2d3590c4b5ffffe55a18af7c2361bb028cb6cd97901fbdd5f183adbf2f65'
    obj=json.loads(raw)
    assert len(obj)==int(n)
    return obj

def write(name,records):
    with (out/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in records for k in r)),lineterminator='\n')
        w.writeheader()
        w.writerows(records)


new=[]
for file in ('payload.txt','windows-0.txt','windows-1.txt'):
    new.extend((prior/file).read_text().splitlines())
assert decode(new,'sessions')==dates
b=decode(new,'coverage')
assert [x[0] for x in b]==frozen['symbols']
first={t:ix[s] for t,n,s,end,missing,h in b}
assert len(first)==503 and all(n==len(dates)-ix[s] and end==dates[-1] and missing==ix[s] for t,n,s,end,missing,h in b)
current=decode(new,'rows')
counts=json.loads(next(x[7:] for x in new if x.startswith('COUNTS ')))
assert len(current)==6149
def keyed(rows,j):
    result={tuple(r[1:4]):r for r in rows if r[0]==j}
    assert len(result)==sum(r[0]==j for r in rows)
    return result
prices={}
for t,segments,encoded in decode(new,'windows'):
    assert all(start>=first[t] and n>0 for start,n in segments)
    ids=[i for start,n in segments for i in range(start,start+n)]
    assert ids==sorted(set(ids)) and ids[-1]<len(dates) and t not in prices
    values=struct.unpack('<%dd'%len(ids),base64.b64decode(encoded,validate=True))
    assert all(math.isfinite(v) and v>0 for v in values)
    prices[t]=dict(zip(ids,values))
assert set(prices)=={r[1] for r in current}
print('Window stocks and unique closes',len(prices),sum(map(len,prices.values())))
assert len(prices)==454 and sum(map(len,prices.values()))==275423
print('Starts',dates[-1008],dates[-504])
def schedule(j,label):
    c=counts[j]
    with (prior/(label+'.csv')).open() as f:
        ledger=list(csv.DictReader(f))
    assert c['matched']==len(ledger)==len(keyed(current,j))==(3703 if j else 2446)
    assert len(ledger)==c['passed']-c['split_purge']-c['end_purge']-c['unresolved']
    assert (c['split_purge'],c['end_purge'],c['unresolved'])==(41,68,84)
    rows=[]
    for r in sorted(keyed(current,j).values(),key=lambda r:(r[4],r[1],r[3])):
        _,t,d,side,o,cs,ce,cn,status,ex,net,close,entry,target,total=r
        i=ix[d]
        assert side in ('LONG','SHORT') and i>=len(dates)-(1008 if j else 504)
        assert dates[i+1]==o and i+25<len(dates) and not d<'2026'<=dates[i+25]
        w=[prices[t][idx] for idx in range(i-199,i+1)]
        assert len(w)==200 and w[-1]==close and math.fsum(w)==total
        assert math.isclose(math.fsum(w[-20:])/20,target,rel_tol=1e-11)
        original=ledger[len(rows)]
        assert [original[k] for k in ('ticker','signal','side','auction','base_status','base_exit')]==[t,d,side,o,status,ex or '']
        assert [float(original[k]) for k in ('close','quote','target','base_net')]==[close,entry,target,net]
        assert entry>0 and math.isfinite(entry) and math.isfinite(net)
        sign=1 if side=='LONG' else -1
        sample=w[-20:]
        mu=math.fsum(sample)/20
        sd=math.sqrt(math.fsum((v-mu)**2 for v in sample)/19)
        lower,upper=mu-2*sd,mu+2*sd
        passed=close<lower if sign==1 else close>upper
        distance=sign*(mu-close)/sd if sd else None
        # Independent exact comparison using raw moments on the binary inputs.
        exact=list(map(Fraction,sample))
        center=sum(exact)/20
        variance=(sum(v*v for v in exact)-20*center**2)/19
        delta=sign*(center-exact[-1])
        tie=delta>=0 and delta**2==4*variance
        assert passed==(delta>0 and delta**2>4*variance)
        assert tie==(close==(lower if sign==1 else upper))
        assert math.isclose(mu,float(center),rel_tol=1e-14)
        assert math.isclose(sd,math.sqrt(variance),rel_tol=1e-14)
        assert sign*(target-close)>=.1*close-1e-9
        filled=status!='S'
        assert filled==(sign*(target-entry)>0)
        if filled:
            assert 1<=ix[ex]-i<=20 and status in ('W','L','E')
            if status=='E': assert ix[ex]-i==20
            if status=='W': assert math.isclose(net,100*sign*(target/entry-1)-.1,abs_tol=1e-9)
            if status=='L': assert net<=-5.09999999
        else: assert not ex and net==0
        keep=filled and passed
        rows.append(dict(ticker=t,signal=d,side=side,start=dates[i-19],count=len(sample),
            close=close,mean20=mu,sd=sd,lower=lower,upper=upper,equal=int(tie),directional_z=distance,passed=int(passed),auction=o,
            quote=entry,target=target,base_status=status,base_exit=ex,base_net=net,
            reason='original_skip' if not filled else 'accepted' if keep else 'blocked',
            keep=int(keep),band_status=status if keep else 'S',band_exit=ex if keep else '',band_net=net if keep else 0))
    assert sum(r['base_status']!='S' for r in rows)==(3701 if j else 2446)
    for arm in ('base','band'):
        last={}
        for row in rows:
            t=row['ticker']
            ex=row[arm+'_exit']
            row[arm+'_overlap']=int(bool(ex) and row['auction']<=last.get(t,''))
            if ex: last[t]=max(last.get(t,''),ex)
    write(label+'.csv',rows)
    return rows

full=schedule(1,'full')
reset=schedule(0,'reset')
for panel in (full,reset):
    print('Min distance to threshold, max SMA error',
          min(abs(r['directional_z']-2) for r in panel if r['sd']),
          max(abs(r['target']-r['mean20']) for r in panel))
def panels():
    yield 'Full',full,'2022-12','2026-12'
    yield 'Earlier',[r for r in full if r['signal']<'2024-12-16'],'2022-12','2024-12'
    yield 'Recent',[r for r in full if r['signal']>='2024-12-16'],'2024-12','2026-12'
    yield 'Reset',reset,'2024-12','2026-12'
    yield 'Development',[r for r in reset if r['signal']<'2026'],'2024-12','2025-12'
    yield 'Validation',[r for r in reset if r['signal']>='2026'],'2026-01','2026-12'
    for name,x,y0 in [('Full',full,2022),('Reset',reset,2024)]:
        for y in range(y0,2027):
            yield name+str(y),[r for r in x if r['signal'][:4]==str(y)],str(y)+('-12' if y==y0 else '-01'),str(y)+'-12'

def month(d): return 12*int(d[:4])+int(d[5:7])
def div(x,y): return x/y if y else None
def dd(rows,arm,day):
    daily=defaultdict(float)
    for r in rows: daily[r[day]]+=r[arm+'_net']*.01
    level=peak=worst=0
    for d in sorted(daily):
        level+=daily[d]
        peak=max(peak,level)
        worst=max(worst,peak-level)
    return worst

def measure(group,arm,m):
    excluded=arm=='blocked'
    if excluded: arm='base'
    status,net,ex=[arm+'_'+x for x in ('status','net','exit')]
    x=[r for r in group if r[status]!='S' and (not excluded or r['reason']=='blocked')]
    n=len(x)
    w,l,e=[sum(r[status]==s for r in x) for s in 'WLE']
    assert w+l+e==n
    positive=sum(r[net]>0 for r in x)
    negative=sum(r[net]<0 for r in x)
    def avg(test):
        v=[r[net] for r in x if test(r)]
        return mean(v) if v else None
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
        target_fill=div(100*w,n),target_eligible=100*w/len(group),decided=div(100*w,w+l),
        positive=positive,negative=negative,positive_pct=div(100*positive,n),
        avg_target=avg(lambda r:r[status]=='W'),avg_stop=avg(lambda r:r[status]=='L'),
        avg_positive=avg(lambda r:r[net]>0),avg_negative=avg(lambda r:r[net]<0),
        mean_fill=div(total,n),mean_eligible=total/len(group),net_sum=total,months=m,
        empty_months=m-len({r['signal'][:7] for r in x}),per_month=n/m,
        mean_bars=div(sum(ix[r[ex]]-ix[r['signal']] for r in x),n),
        overlap=sum(r[arm+'_overlap'] for r in x) if not excluded else None,peak_slots=peak,
        dd_signal=dd(x,arm,'signal'),dd_exit=dd(x,arm,ex))

def bootstrap(group,start,m):
    blocks=[[0]*9 for _ in range(m)]
    for r in group:
        v=blocks[month(r['signal'])-month(start)]
        v[0]+=1
        for arm,k in [('base',1),('band',5)]:
            if r[arm+'_status']=='S': continue
            v[k]+=1
            v[k+1]+=r[arm+'_status']=='W'
            v[k+2]+=r[arm+'_net']>0
            v[k+3]+=r[arm+'_net']
    rng=random.Random(10012)
    draws=[[],[],[],[]]
    for _ in range(12000):
        n,a,w,p,x,b,z,q,y=map(sum,zip(*rng.choices(blocks,k=m)))
        if b:
            draws[0].append(100*(z/b-w/a))
            draws[1].append(100*(q/b-p/a))
            draws[2].append(y/b-x/a)
        if n: draws[3].append((y-x)/n)
    result={}
    for name,values in zip(('target_fill','positive_pct','mean_fill','mean_eligible'),draws):
        values.sort()
        n=len(values)
        result[name+'_n']=n
        result[name+'_lo']=values[int(n*.025)] if n else None
        result[name+'_hi']=values[int(n*.975)-1] if n else None
    return result

metrics=[]
blocks=[]
diff=[]
intervals=[]
for period,rows,start,end in panels():
    m=month(end)-month(start)+1
    for side in ('Both','LONG','SHORT'):
        group=[r for r in rows if side=='Both' or side==r['side']]
        if not group: continue
        key=dict(period=period,side=side)

        xs=sorted(r['directional_z'] for r in group if r['sd'])
        stat=dict(**key,n=len(group),zero_sd=len(group)-len(xs),passed=sum(r['passed'] for r in group),
            failed=sum(not r['passed'] for r in group),ties=sum(r["equal"] for r in group),missing=0,invalid=0,
            existing_skips=sum(r['base_status']=='S' for r in group),
            blocked=sum(r['reason']=='blocked' for r in group),mean=mean(xs))
        for q in (0,10,25,50,75,90,100): stat['p'+str(q)]=xs[int((len(xs)-1)*q/100)]
        blocks.append(stat)
        arms=['base','band','blocked']
        a,b,c=[measure(group,arm,m) for arm in arms]
        for arm,v in zip(arms,[a,b,c]):
            metrics.append(dict(**key,arm=arm,**v))
        assert all(a[k]==b[k]+c[k] for k in ['fills','W','L','E','positive','negative'])
        assert abs(a['net_sum']-b['net_sum']-c['net_sum'])<1e-8
        delta={k:b[k]-a[k] if a[k]!=None and b[k]!=None else None for k in
            ('target_fill','positive_pct','target_eligible','mean_fill','mean_eligible','dd_signal','dd_exit','per_month')}
        for k in ('dd_signal','dd_exit','per_month'):
            delta[k+'_relative']=div(100*delta[k],a[k])
        delta['warning']=any(b[k]>1.10*a[k]+1e-10 for k in ('dd_signal','dd_exit'))
        diff.append(dict(**key,**delta))
        if m>1:
            intervals.append(dict(**key,months=m,**bootstrap(group,start,m)))
for name,records in [('metrics',metrics),('distribution',blocks),('changes',diff),('intervals',intervals)]:
    write(name+'.csv',[{k:round(v,8) if isinstance(v,float) else v for k,v in row.items()} for row in records])

def table(labels):
    return [labels,'|'.join(['---']*len(labels.split('|')))]
def fmt(v):
    return '—' if v is None else f'{v:.3f}' if isinstance(v,float) else str(v)
panel=table('Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %')
paired=table('Period|Side|Months|Target/fill Δ|Positive Δ|Mean/fill Δ|Mean/eligible Δ')
for i,d in enumerate(diff):
    a,b,c=metrics[3*i:3*i+3]
    key=[d['period'],d['side']]
    panel.append('|'.join(key+[str(a['eligible'])]+[fmt(a[k])+' → '+fmt(b[k]) for k in
        ('fills','target_fill','positive_pct','mean_fill','mean_eligible','dd_signal','dd_exit')]))
    if key[0] not in ('Full','Earlier','Recent','Reset','Development','Validation'): continue
    ci=next(r for r in intervals if [r['period'],r['side']]==key)
    paired.append('|'.join(key+[str(ci['months'])]+[fmt(d[k])+' ['+fmt(ci[k+'_lo'])+', '+fmt(ci[k+'_hi'])+']'
        for k in ('target_fill','positive_pct','mean_fill','mean_eligible')]))
(out/'tables.md').write_text('## Original open → mandatory Bollinger breach\n\n'+'\n'.join(panel)+'\n\n## Band minus original, percentage points with 95% paired intervals\n\n'+'\n'.join(paired)+'\n')
