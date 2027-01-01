"""R-039. Pass the frozen R-013 evidence directory. Python 3.12 standard library."""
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

from fractions import Fraction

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
        row=dict(ticker=t,signal=d,side=side,auction=o,quote=entry,target=target,
                 through=dates[i+20],planned_rr=sign*(target-close)/(.05*close))
        source=[price[k][2 if sign==1 else 1] for k in range(i-2,i+1)]
        level=min(source) if sign==1 else max(source)
        ties=[dates[i-2+k] for k,x in enumerate(source) if x==level]
        row.update(signal_index=i,signal_close=close,structural=level,extreme_dates='|'.join(ties),
            tied=int(len(ties)>1),entry_equal=int(level==entry),
            signed_distance=str(sign*(Fraction(entry)-Fraction(level))))
        for lag in (2,1,0):
            row['date_'+str(lag)]=dates[i-lag]
            row['extreme_'+str(lag)]=source[2-lag]
        if not filled:
            row['cohort']='skip'
            row.update(base_status='S',test_status='S',base_exit='',test_exit='',base_net=0,test_net=0,migration='SS',delta=0)
            rows.append(row)
            continue
        valid=sign*(entry-level)>0
        chosen=level if valid else v['stop']
        change=sign*(chosen-v['stop'])
        cohort=('fallback_equal' if entry==level else 'fallback_gap') if not valid else (
            'tighter' if change>0 else 'wider' if change<0 else 'unchanged')
        row.update(cohort=cohort,fallback=int(not valid),same_price=int(not change))
        u=replay(bars,sign,entry,target,chosen)
        if change>0:
            assert u['day']<=v['day']
            if u['status']=='W': assert status=='W' and u['day']==v['day']
        elif change<0:
            assert u['day']>=v['day']
            if status=='W': assert u['status']=='W' and u['day']==v['day']
        else: assert u==v
        for arm,z in [('base',v),('test',u)]:
            p=arm+'_'
            row.update({p+k:value for k,value in z.items()})
            row[p+'exit']=dates[i+z['day']]
            row[p+'reward_pct']=100*sign*(target-entry)/entry
            row[p+'exit_open']=bars[z['day']-1][0]
            exact=Fraction(level) if arm=='test' and valid else Fraction(entry)*(20-sign)/20
            stop=z['stop']
            row[p+'round_error']=float(Fraction(stop)-exact)
            row[p+'nonnearest']=int(stop!=float(exact))
            seen=bars[:z['day']]
            adverse=[bar[2 if sign==1 else 1] for bar in seen]
            row[p+'boundary']=sum(x==stop for x in adverse)
            row[p+'open_equal']=sum(bar[0]==stop for bar in seen)
            row[p+'hit_diff']=sum((sign*(x-stop)<=0)!=(sign*(Fraction(x)-exact)<=0) for x in adverse)
            row[p+'gap_diff']=sum((sign*(bar[0]-stop)<0)!=(sign*(Fraction(bar[0])-exact)<0) for bar in seen)
            # Independent first crossing, with stop priority.
            l=next((k for k,bar in enumerate(bars) if sign*(bar[2 if sign==1 else 1]-stop)<=0),20)
            w=next((k for k,bar in enumerate(bars) if sign*(bar[1 if sign==1 else 2]-target)>=0),20)
            k=min(l,w,19)
            kind='E' if l==w==20 else 'L' if l<=w else 'W'
            px={'E':bars[k][3],'L':sign*min(sign*bars[k][0],sign*stop),'W':target}[kind]
            assert (z['status'],z['day'],z['price'])==(kind,k+1,px)
        row.update(migration=status+u['status'],delta=u['net']-net,extra_days=u['day']-v['day'])
        rows.append(row)
    assert sum(r['base_status']!='S' for r in rows)==(3702 if j else 2447)
    for arm in ('base','test'):
        last={}
        for row in rows:
            t=row['ticker']
            ex=row[arm+'_exit']
            row[arm+'_overlap']=int(bool(ex) and row['auction']<=last.get(t,''))
            if ex: last[t]=max(last.get(t,''),ex)
    for k in range(0,len(rows),850):
        write(f'{label}-{k//850}.csv',rows[k:k+850])
    return rows

full=schedule(1,'full')
reset=schedule(0,'reset')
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
        gaps=sum(r[arm+'_gap'] for r in x),ambiguous=sum(r[arm+'_both'] for r in x),
        negative_hits=sum(r[status]=='W' and r[net]<0 for r in x),
        zero_hits=sum(r[status]=='W' and r[net]==0 for r in x),
        mean_reward_pct=div(sum(r[arm+'_reward_pct'] for r in x),n),
        mean_rr=div(sum(r[arm+'_reward_risk'] for r in x),n),
        avg_expiry=avg(lambda r:r[status]=='E'),
        worst_expiry=min((r[net] for r in x if r[status]=='E'),default=None),
        flat=n-positive-negative,flat_pct=div(100*(n-positive-negative),n),negative_pct=div(100*negative,n),
        gap_extra_sum=sum(r[arm+'_gap_extra'] for r in x),
        gap_rate=div(100*sum(r[arm+'_gap'] for r in x),n),
        worst_gap_extra=max((r[arm+'_gap_extra'] for r in x),default=None),
        worst_net=min((r[net] for r in x),default=None),
        loss_p95=losses[int(.95*(len(losses)-1))] if losses else None,
        loss_p99=losses[int(.99*(len(losses)-1))] if losses else None,
        target_fill=div(100*w,n),target_eligible=100*w/len(group),decided=div(100*w,w+l),
        positive=positive,negative=negative,positive_pct=div(100*positive,n),
        avg_target=avg(lambda r:r[status]=='W'),avg_stop=avg(lambda r:r[status]=='L'),
        avg_positive=avg(lambda r:r[net]>0),avg_negative=avg(lambda r:r[net]<0),
        mean_fill=div(total,n),mean_eligible=total/len(group),net_sum=total,months=m,
        empty_months=m-len({r['signal'][:7] for r in x}),per_month=n/m,
        mean_bars=div(sum(ix[r[ex]]-ix[r['signal']] for r in x),n),
        overlap=sum(r[arm+'_overlap'] for r in x),peak_slots=peak,
        dd_signal=dd(x,arm,'signal'),dd_exit=dd(x,arm,ex))

def bootstrap(group,start,m):
    blocks=[[0]*9 for _ in range(m)]
    for r in group:
        v=blocks[month(r['signal'])-month(start)]
        v[0]+=1
        for arm,k in [('base',1),('test',5)]:
            if r[arm+'_status']=='S': continue
            v[k]+=1
            v[k+1]+=r[arm+'_status']=='W'
            v[k+2]+=r[arm+'_net']>0
            v[k+3]+=r[arm+'_net']
    rng=random.Random(10039)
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

cohorts=[]
migrations=[]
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


        x=[r for r in group if r['base_status']!='S']
        stat=dict(**key,fills=len(x),later=sum(r['extra_days']>0 for r in x),
            earlier=sum(r['extra_days']<0 for r in x),tied=sum(r['tied'] for r in x),
            fallback=sum(r['fallback'] for r in x),
            additional_sessions=sum(r['extra_days'] for r in x),
            improved=sum(r['delta']>0 for r in x),worse=sum(r['delta']<0 for r in x),
            gained=sum(max(0,r['delta']) for r in x),lost=sum(min(0,r['delta']) for r in x))
        for arm in ('base','test'):
            rr=sorted(r[arm+'_reward_risk'] for r in x)
            risks=sorted(r[arm+'_risk'] for r in x)
            for pct in (0,1,10,25,50,75,90,99,100):
                stat[arm+'_risk'+str(pct)]=risks[(len(risks)-1)*pct//100] if risks else None
            stat[arm+'_below_two']=sum(v<2 for v in rr)
            for pct in (0,10,25,50,75,90,100):
                stat[arm+'_rr'+str(pct)]=rr[(len(rr)-1)*pct//100] if rr else None
            for f in ('boundary','open_equal','nonnearest','hit_diff','gap_diff'):
                stat[arm+'_'+f]=sum(r[arm+'_'+f] for r in x)
        for pair in [p+q for p in 'WLE' for q in 'WLE']:
            z=[r for r in x if r['migration']==pair]
            migrations.append(dict(**key,pair=pair,count=len(z),base=sum(r['base_net'] for r in z),
                test=sum(r['test_net'] for r in z),delta=sum(r['delta'] for r in z),
                per_eligible=sum(r['delta'] for r in z)/len(group),
                extra_sessions=sum(r['extra_days'] for r in z),
                positive=sum(r['test_net']>0 for r in z)))
        for cohort in ('tighter','wider','unchanged','fallback_gap','fallback_equal'):
            z=[r for r in x if r['cohort']==cohort]
            item=dict(**key,cohort=cohort,n=len(z),delta=sum(r['delta'] for r in z),
                per_eligible=sum(r['delta'] for r in z)/len(group),
                extra_sessions=sum(r['extra_days'] for r in z),
                gains=sum(max(0,r['delta']) for r in z),losses=sum(min(0,r['delta']) for r in z))
            for arm in ('base','test'):
                for f in ('net','gap','gap_extra','both','day'):
                    item[arm+'_'+f]=sum(r[arm+'_'+f] for r in z)
                item[arm+'_positive']=sum(r[arm+'_net']>0 for r in z)
                item[arm+'_loss_sum']=sum(min(0,r[arm+'_net']) for r in z)
            for pair in [p+q for p in 'WLE' for q in 'WLE']:
                item[pair]=sum(r['migration']==pair for r in z)
            cohorts.append(item)
        blocks.append(stat)
        arms=['base','test']
        a,b=[measure(group,arm,m) for arm in arms]
        for arm,v in zip(arms,[a,b]):
            metrics.append(dict(**key,arm=arm,**v))
        assert a['fills']==b['fills']==len(x)
        assert abs(b['net_sum']-a['net_sum']-sum(r['delta'] for r in x))<1e-8
        delta={k:b[k]-a[k] if a[k]!=None and b[k]!=None else None for k in
            ('target_fill','positive_pct','target_eligible','avg_negative','loss_p95','loss_p99','worst_net','mean_fill','mean_eligible','dd_signal','dd_exit','per_month')}
        for k in ('dd_signal','dd_exit','per_month'):
            delta[k+'_relative']=div(100*delta[k],a[k])
        delta['warning']=any(b[k]>1.10*a[k]+1e-10 for k in ('dd_signal','dd_exit'))
        delta['miss_target']=delta['target_fill']<2
        for f in ('positive_pct','mean_fill','mean_eligible','avg_negative','worst_net'):
            delta[f+'_lower']=delta[f]<0
        for f in ('loss_p95','loss_p99'): delta[f+'_higher']=delta[f]>0
        diff.append(dict(**key,**delta))
        if m>1:
            intervals.append(dict(**key,months=m,**bootstrap(group,start,m)))
for name,records in [('cohorts',cohorts),('migrations',migrations),('metrics',metrics),('distribution',blocks),('changes',diff),('intervals',intervals)]:
    write(name+'.csv',[{k:round(v,8) if isinstance(v,float) else v for k,v in row.items()} for row in records])

def table(labels):
    return [labels,'|'.join(['---']*len(labels.split('|')))]
def fmt(v):
    return '—' if v is None else f'{v:.3f}' if isinstance(v,float) else str(v)
panel=table('Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %')
paired=table('Period|Side|Months|Target/fill Δ|Positive Δ|Mean/fill Δ|Mean/eligible Δ')
for i,d in enumerate(diff):
    a,b=metrics[2*i:2*i+2]
    key=[d['period'],d['side']]
    panel.append('|'.join(key+[str(a['eligible'])]+[fmt(a[k])+' → '+fmt(b[k]) for k in
        ('fills','target_fill','positive_pct','mean_fill','mean_eligible','dd_signal','dd_exit')]))
    if key[0] not in ('Full','Earlier','Recent','Reset','Development','Validation'): continue
    ci=next(r for r in intervals if [r['period'],r['side']]==key)
    paired.append('|'.join(key+[str(ci['months'])]+[fmt(d[k])+' ['+fmt(ci[k+'_lo'])+', '+fmt(ci[k+'_hi'])+']'
        for k in ('target_fill','positive_pct','mean_fill','mean_eligible')]))
(out/'tables.md').write_text('## 5% stop → three-session stop\n\n'+'\n'.join(panel)+'\n\n## three-session stop minus original, percentage points with 95% paired intervals\n\n'+'\n'.join(paired)+'\n')

# Check every common control metric against the immutable reference.
def controls(path):
    with path.open() as f:
        return {(r['period'],r['side']):r for r in csv.DictReader(f) if r['arm']=='base'}
ref=controls(prior/'metrics.csv')
observed=controls(out/'metrics.csv')
assert ref.keys()==observed.keys()
for key,row in observed.items():
    assert all(v==ref[key][field] for field,v in row.items() if field in ref[key] and field not in ("loss_p95","loss_p99")),key
print('Control panels matched',len(ref))
