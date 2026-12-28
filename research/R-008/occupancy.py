"""R-008. Python 3.12, standard library. Argument is the R-006 evidence directory."""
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
    with (root/(label+'_open.csv')).open() as f:
        data=list(csv.DictReader(f))
    assert len(keys)==len(data)==n
    assert {(x['ticker'],x['signal'],x['side']) for x in data}==keys.keys()
    # Total priority independent of exit, status and returns.
    data.sort(key=lambda x:(x['entry_day'],x['ticker'],x['signal'],x['side']))
    collisions=Counter((x['ticker'],x['entry_day']) for x in data)
    print(label,'same-ticker opening collisions',[(k,v) for k,v in collisions.items() if v>1])
    result=[]
    accepted={}
    original=defaultdict(list)
    for x in data:
        t,d,side=x['ticker'],x['signal'],x['side']
        r=keys[t,d,side]
        entry=x['entry_day']
        i=ix[d]
        assert side in ('LONG','SHORT') and i>=len(dates)-(1008 if j else 504)
        assert entry==r[4]==dates[i+1] and i+25<len(dates) and not d<'2026'<=dates[i+25]
        sign=1 if side=='LONG' else -1
        price,target,stop=float(x['entry_quote']),float(x['sma20']),float(x['stop'])
        assert price==r[18] and target==r[19] and stop==price*(1-sign*.05)
        status,ex,net=r[8:11]
        assert (status,ex,net)==(x['base_status'],x['base_exit'],float(x['base_net']))
        filled=status!='S'
        assert filled==(sign*(target-price)>0)
        if filled:
            assert status in ('W','L','E') and 1<=ix[ex]-i==int(x['base_bars'])<=20
            assert float(x['base_price'])==r[23] and float(x['full_distance'])==abs(target-price)
            assert math.isclose(net,100*sign*(r[23]/price-1)-.1,abs_tol=1e-10)
            if status=='W': assert r[23]==target
            if status=='L': assert sign*(r[23]-stop)<=0
            if status=='E': assert ix[ex]-i==20
        else:
            assert not ex and net==0 and r[23] is None and not x['base_price']
        # Only a strictly earlier exit releases the ticker. No archived mask is consulted.
        prior=accepted.get(t)
        busy=prior is not None and prior['base_exit']>=entry
        keep=filled and not busy
        blocked=filled and busy
        original[t]=[day for day in original[t] if day>=entry]
        row=dict(ticker=t,signal=d,side=side,auction=entry,quote=price,target=target,stop=stop,
            base_status=status,base_exit=ex,base_price=r[23],base_net=net,
            prior_base_open=len(original[t]),prior_kept_open=int(busy),
            prior_signal=prior['signal'] if prior else '',prior_side=prior['side'] if prior else '',
            prior_entry=prior['auction'] if prior else '',prior_exit=prior['base_exit'] if prior else '',
            prior_exited_before=int(not busy) if prior else '',
            reason='original_skip' if not filled else 'blocked' if blocked else 'accepted',
            blocker_key='/'.join((t,prior['signal'],prior['side'])) if blocked else '',
            blocker_relation=('same' if side==prior['side'] else 'opposite') if blocked else '',
            blocker_exits_today=int(prior['base_exit']==entry) if blocked else '',
            keep=int(keep),single_status=status if keep else 'S',single_exit=ex if keep else '',
            single_price=r[23] if keep else None,single_net=net if keep else 0)
        if keep: accepted[t]=row
        if filled: original[t].append(ex)
        result.append(row)
    # Independent inclusive overlap pass over each actual fill sequence.
    for arm in ('base','single'):
        last={}
        for x,row in zip(data,result):
            t=row['ticker']
            ex=row[arm+'_exit']
            flag=int(bool(ex) and row['auction']<=last.get(t,''))
            row[arm+'_overlap']=flag
            if arm=='base': assert flag==int(x['base_overlap'])
            else: assert not flag
            if ex: last[t]=max(last.get(t,''),ex)
    write(label+'.csv',result)
    return result

full=schedule(1,'full',3704)
reset=schedule(0,'reset',2447)
assert sum(r['base_status']!='S' for r in full)==3702
assert sum(r['base_overlap'] for r in full)==275

assert all(r['base_status']!='S' for r in reset)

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
        for arm,k in [('base',1),('single',5)]:
            if r[arm+'_status']=='S': continue
            v[k]+=1
            v[k+1]+=r[arm+'_status']=='W'
            v[k+2]+=r[arm+'_net']>0
            v[k+3]+=r[arm+'_net']
    rng=random.Random(8008)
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
        rejected=[r for r in group if r['reason']=='blocked']
        blocks.append(dict(**key,eligible=len(group),original_skips=sum(r['reason']=='original_skip' for r in group),
            rejected=len(rejected),same=sum(r['blocker_relation']=='same' for r in rejected),
            opposite=sum(r['blocker_relation']=='opposite' for r in rejected),
            same_day_exit=sum(r['blocker_exits_today'] for r in rejected),
            base_overlap_kept=sum(r['base_overlap']*r['keep'] for r in group),
            max_prior_base=max(r['prior_base_open'] for r in group),
            max_prior_accepted=max(r['prior_kept_open'] for r in group),
            prior_1=sum(r['prior_base_open']==1 for r in group if r['base_status']!='S'),
            prior_2=sum(r['prior_base_open']==2 for r in group if r['base_status']!='S'),
            prior_3plus=sum(r['prior_base_open']>=3 for r in group if r['base_status']!='S')))
        arms=['base','single','blocked']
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
for name,records in [('metrics',metrics),('blocks',blocks),('changes',diff),('intervals',intervals)]:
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
(out/'tables.md').write_text('## Original open → one position per ticker\n\n'+'\n'.join(panel)+'\n\n## Single minus original, percentage points with 95% paired intervals\n\n'+'\n'.join(paired)+'\n')
