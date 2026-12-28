"""R-007. Python 3.12, standard library. Argument is the R-006 evidence directory."""
import base64,csv,hashlib,json,math,random,sys,zlib
from collections import Counter,defaultdict
from pathlib import Path
from statistics import mean

out=Path(__file__).resolve().parent
root=Path(sys.argv[1])
for line in (out/'inputs.sha256').read_text().splitlines():
    h,file=line.split()
    assert hashlib.sha256((root/file).read_bytes()).hexdigest()==h
lines=(root/'payload.txt').read_text().splitlines()
def decode(name):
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
    if name=='rows': assert h=='2a30d8b73139ad7e0b2f88b540982bc139ac6dc8a0ba643484bd46a88cf9904d'
    obj=json.loads(raw)
    assert len(obj)==int(n)
    return obj
dates=decode('sessions')
cov=decode('coverage')
raw=decode('rows')
assert json.loads((root/'frozen.json').read_text())==dict(symbols=[r[0] for r in cov],sessions=dates)
assert len(cov)==503 and len(dates)==1520 and dates==sorted(set(dates)) and dates[-1]=='2026-12-18'
ix={x:i for i,x in enumerate(dates)}
assert all(n==len(dates)-ix[s] and e==dates[-1] for t,n,s,e,_,h in cov)
assert len(raw)==6151
def write(name,records):
    with (out/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(records[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(records)

def schedule(j,label,n):
    keys={tuple(r[1:4]):r for r in raw if r[0]==j}
    assert len(keys)==n and len({k[:2] for k in keys})==n
    for timing,k in [('close',0),('open',1)]:
        with (root/(label+'_'+timing+'.csv')).open() as f:
            rows=list(csv.DictReader(f))
        data={(r['ticker'],r['signal'],r['side']):r for r in rows}
        assert len(rows)==n and data.keys()==keys.keys()
        last={}
        for key in sorted(keys,key=lambda x:x[1]):
            r=keys[key]
            a=data[key]
            t,d,side=key
            assert side in ('LONG','SHORT')
            sign=1 if side=='LONG' else -1
            i=ix[d]
            assert i>=len(dates)-(1008 if j else 504) and dates[i+1]==r[4]
            assert i+25<len(dates) and not d<'2026'<=dates[i+25]
            entry,target=r[17+k],r[19]
            assert entry==float(a['entry_quote']) and target==float(a['sma20'])
            assert sign*(target-r[17])>=.1*r[17]-1e-9
            assert a['entry_day']==dates[i+k]
            stop=entry*(1-sign*.05)
            assert float(a['stop'])==stop
            status,exit_day,net=r[5+3*k:8+3*k]
            assert (status,exit_day,net)==(a['base_status'],a['base_exit'],float(a['base_net']))
            if sign*(target-entry)<=0:
                assert k and status=='S' and net==0 and not exit_day and not a['base_price']
                assert r[22+k] is None and not a['full_distance'] and int(a['base_bars'])==0
                continue
            assert float(a['full_distance'])==abs(target-entry)
            price=r[22+k]
            assert price==float(a['base_price'])
            assert math.isclose(net,100*sign*(price/entry-1)-.1,abs_tol=1e-10)
            assert 1<=ix[exit_day]-i==int(a['base_bars'])<=20
            assert status in ('W','L','E')
            if status=='W': assert price==target
            if status=='L': assert sign*(price-stop)<=0
            if status=='E': assert ix[exit_day]-i==20
            assert int(a['base_overlap'])==int(dates[i+k]<=last.get(t,''))
            last[t]=max(last.get(t,''),exit_day)
    result=[]
    for key,r in sorted(keys.items(),key=lambda kv:kv[0][1]):
        ticker,date,side=key
        sign=1 if side=='LONG' else -1
        close,op,target=r[17:20]
        gap=100*sign*(op/close-1)
        passes=gap<=0
        assert passes==(op<=close if sign==1 else op>=close)
        assert (gap==0)==(op==close)
        base,exit_day,net=r[8:11]
        fill=base!='S' and passes
        reason='original_skip' if base=='S' else 'cancel' if not passes else 'equal' if gap==0 else 'better'
        result.append(dict(ticker=ticker,signal=date,side=side,limit=close,auction=r[4],open=op,
            signed_gap=gap,price_pass=int(passes),fill=int(fill),reason=reason,target=target,
            stop=op*(1-sign*.05) if base!='S' else '',base_status=base,base_exit=exit_day,
            base_price=r[23],base_net=net,limit_status=base if fill else 'S',
            limit_exit=exit_day if fill else '',limit_price=r[23] if fill else None,limit_net=net if fill else 0))
    for arm in ('base','limit'):
        last={}
        for r in result:
            t=r['ticker']
            ex=r[arm+'_exit']
            r[arm+'_overlap']=int(bool(ex) and r['auction']<=last.get(t,''))
            if ex: last[t]=max(last.get(t,''),ex)
    write(label+'.csv',result)
    return result

full=schedule(1,'full',3704)
reset=schedule(0,'reset',2447)
assert sum(r['base_status']!='S' for r in full)==3702
assert sum(r['base_overlap'] for r in full)==275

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
    excluded=arm=='cancelled'
    if excluded: arm='base'
    status,net,ex=[arm+'_'+x for x in ('status','net','exit')]
    x=[r for r in group if r[status]!='S' and (not excluded or r['reason']=='cancel')]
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
        for arm,k in [('base',1),('limit',5)]:
            if r[arm+'_status']=='S': continue
            v[k]+=1
            v[k+1]+=r[arm+'_status']=='W'
            v[k+2]+=r[arm+'_net']>0
            v[k+3]+=r[arm+'_net']
    rng=random.Random(7007)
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
gaps=[]
diff=[]
intervals=[]
for period,rows,start,end in panels():
    m=month(end)-month(start)+1
    for side in ('Both','LONG','SHORT'):
        group=[r for r in rows if side=='Both' or side==r['side']]
        if not group: continue
        key=dict(period=period,side=side)
        x=sorted(r['signed_gap'] for r in group)
        def quantile(q): return x[int((len(x)-1)*q)]
        gaps.append(dict(**key,eligible=len(group),better=sum(v<0 for v in x),equal=x.count(0),
            worse=sum(v>0 for v in x),mean=mean(x),minimum=x[0],p10=quantile(.1),p25=quantile(.25),
            p50=quantile(.5),p75=quantile(.75),p90=quantile(.9),maximum=x[-1],
            original_skip_pass=sum(r['reason']=='original_skip' and r['price_pass'] for r in group),
            filled_equal=sum(r['reason']=='equal' for r in group),
            cancelled=sum(r['reason']=='cancel' for r in group)))
        arms=['base','limit','cancelled']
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
for name,records in [('metrics',metrics),('gaps',gaps),('changes',diff),('intervals',intervals)]:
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
(out/'tables.md').write_text('## Original open → limit-on-open\n\n'+'\n'.join(panel)+'\n\n## Limit minus original, percentage points with 95% paired intervals\n\n'+'\n'.join(paired)+'\n')
