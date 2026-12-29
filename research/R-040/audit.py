"""R-040. Pass the frozen R-013 evidence directory. Python 3.12 standard library."""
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

def replay(bars,sign,entry,target,stop,start=1,intra=False):
    assert entry>0 and math.isfinite(stop) and stop>0
    for day,(o,h,l,c) in enumerate(bars[start-1:],start):
        hit=l<=stop if sign==1 else h>=stop
        win=h>=target if sign==1 else l<=target
        dual=hit and win
        if intra and day==start:
            win=sign*(c-target)>=0
        gap=sign*(o-stop)<0 and not (intra and day==start)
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
            both=int(dual))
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
            limit=close,through=dates[i+20],limit_end=dates[i+5],pending=0)
        if not filled:
            row.update(execution='skip',base_status='S',test_status='S',base_exit='',test_exit='',
                base_fill='',test_fill='',base_net=0,test_net=0,migration='SS',delta=0)
            rows.append(row)
            continue
        def record(arm,z,day,px):
            p=arm+'_'
            row.update({p+k:value for k,value in z.items()})
            row[p+'fill']=dates[i+day]
            row[p+'entry']=px
            row[p+'exit']=dates[i+z['day']]
            row[p+'reward_pct']=100*sign*(target-px)/px
            row[p+'exit_open']=bars[z['day']-1][0]
            row[p+'hold']=z['day']-day+1
        record('base',v,1,entry)
        s=sign
        first_touch=next((k for k,b in enumerate(bars[:5],1) if s*(b[2 if s==1 else 1]-close)<=0),None)
        for day,(op,h,l,c) in enumerate(bars[:5],1):
            row['pending']=day
            for key,val in zip(('date','open','high','low','close'),(dates[i+day],op,h,l,c)):
                row[f'p{day}_{key}']=val
            marketable=s*(op-close)<=0
            adverse=l if s==1 else h
            if not marketable and s*(adverse-close)>0: continue
            assert first_touch==day
            px=op if marketable else close
            assert s*(target-px)>0 and s*(px-close)<=0
            stop=px*(1-s*.05)
            u=replay(bars,s,px,target,stop,day,not marketable)
            record('test',u,day,px)
            touch=s*((h if s==1 else l)-target)>=0
            confirmed=s*(c-target)>=0
            stopped=s*(adverse-stop)<=0
            assert not confirmed or touch
            ambiguous=not marketable and touch and not confirmed
            if stopped: assert u['day']==day and u['price']==stop and not u['gap']
            elif not marketable:
                assert (u['day']==day)==confirmed
            if day==1 and marketable: assert v==u
            row.update(execution='open' if marketable else 'intraday',delay=day-1,
                open_equal=int(op==close),extreme_equal=int(adverse==close),
                touch_only=int(not marketable and adverse==close),
                same_stop=int(stopped),same_target_touch=int(touch),same_dual=int(touch and stopped),
                close_confirms=int(confirmed),unconfirmed=int(ambiguous),
                ambiguous_without_stop=int(ambiguous and not stopped),
                target_equal=int((h if s==1 else l)==target),stop_equal=int(adverse==stop),
                improvement=100*s*(entry-px)/entry,price_relation='same' if entry==px else
                'better' if s*(entry-px)>0 else 'worse')
            break
        else:
            assert first_touch is None
            row.update(execution='expired',test_status='U',test_fill='',test_exit='',test_net=0)
        row.update(migration=status+row['test_status'],delta=row['test_net']-net)
        rows.append(row)
    assert sum(r['base_status']!='S' for r in rows)==(3702 if j else 2447)
    for arm in ('base','test'):
        last={}
        for row in sorted(rows,key=lambda r:(r[arm+'_fill'],r['signal'],r['ticker'])):
            t=row['ticker']
            ex=row[arm+'_exit']
            row[arm+'_overlap']=int(bool(ex) and row[arm+'_fill']<=last.get(t,''))
            if ex: last[t]=max(last.get(t,''),ex)
    for k in range(0,len(rows),760):
        write(f'{label}-{k//760}.csv',rows[k:k+760])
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
    x=[r for r in group if r[status] in 'WLE']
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
        events[r[arm+'_fill'],0]+=1
        events[r[ex],1]-=1
    peak=active=0
    for k in sorted(events):
        active+=events[k]
        peak=max(peak,active)
    return dict(eligible=len(group),fills=n,skips=sum(r[status]=='S' for r in group),expired=sum(r[status]=='U' for r in group),W=w,L=l,E=e,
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
        mean_delay=div(sum(ix[r[arm+'_fill']]-ix[r['auction']] for r in x),n),
        gap_extra_sum=sum(r[arm+'_gap_extra'] for r in x),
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
        mean_bars=div(sum(ix[r[ex]]-ix[r[arm+'_fill']]+1 for r in x),n),
        overlap=sum(r[arm+'_overlap'] for r in x),peak_slots=peak,
        dd_signal=dd(x,arm,'signal'),dd_exit=dd(x,arm,ex))

def bootstrap(group,start,m):
    blocks=[[0]*9 for _ in range(m)]
    for r in group:
        v=blocks[month(r['signal'])-month(start)]
        v[0]+=1
        for arm,k in [('base',1),('test',5)]:
            if r[arm+'_status'] in ('S','U'): continue
            v[k]+=1
            v[k+1]+=r[arm+'_status']=='W'
            v[k+2]+=r[arm+'_net']>0
            v[k+3]+=r[arm+'_net']
    rng=random.Random(10040)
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
        y=[r for r in x if r['test_status']!='U']
        missed=[r for r in x if r['test_status']=='U']
        stat=dict(**key,filled=len(y),missed=len(missed),missed_net=sum(r['base_net'] for r in missed),
            missed_contribution=sum(r['base_net'] for r in missed)/len(group),
            matched_delta=sum(r['delta'] for r in y)/len(group),
            mean_improvement=div(sum(r['improvement'] for r in y),len(y)))
        for kind in ('open','intraday'):
            z=[r for r in y if r['execution']==kind]
            stat[kind]=len(z)
            for f in ('same_stop','same_target_touch','same_dual','close_confirms','unconfirmed',
                      'ambiguous_without_stop','open_equal','extreme_equal','touch_only','target_equal','stop_equal'):
                stat[kind+'_'+f]=sum(r[f] for r in z)
        for kind in ('better','same','worse'):
            stat[kind]=sum(r['price_relation']==kind for r in y)
        for day in range(1,6):
            stat['day'+str(day)]=sum(r['pending']==day for r in y)
        for pair in [p+q for p in 'WLE' for q in 'WLEU']:
            z=[r for r in x if r['migration']==pair]
            migrations.append(dict(**key,pair=pair,count=len(z),base=sum(r['base_net'] for r in z),
                test=sum(r['test_net'] for r in z),delta=sum(r['delta'] for r in z),
                per_eligible=sum(r['delta'] for r in z)/len(group),
                extra_sessions=sum(r.get('test_hold',0)-r['base_hold'] for r in z),
                positive=sum(r['test_net']>0 for r in z)))
        blocks.append(stat)
        arms=['base','test']
        a,b=[measure(group,arm,m) for arm in arms]
        for arm,v in zip(arms,[a,b]):
            metrics.append(dict(**key,arm=arm,**v))
        assert a['fills']==b['fills']+len(missed)==len(x) and b['fills']==len(y)
        assert abs(b['net_sum']-a['net_sum']-sum(r['delta'] for r in x))<1e-8
        delta={k:b[k]-a[k] if a[k]!=None and b[k]!=None else None for k in
            ('target_fill','positive_pct','target_eligible','avg_negative','loss_p95','loss_p99','worst_net','mean_fill','mean_eligible','dd_signal','dd_exit','per_month')}
        for k in ('dd_signal','dd_exit','per_month'):
            delta[k+'_relative']=div(100*delta[k],a[k])
        delta['warning']=any(b[k]>1.10*a[k]+1e-10 for k in ('dd_signal','dd_exit'))
        delta['miss_target']=delta['target_fill'] is None or delta['target_fill']<2
        for f in ('positive_pct','mean_fill','mean_eligible','avg_negative','worst_net'):
            delta[f+'_lower']=None if delta[f] is None else delta[f]<0
        for f in ('loss_p95','loss_p99'): delta[f+'_higher']=None if delta[f] is None else delta[f]>0
        diff.append(dict(**key,**delta))
        if m>1:
            intervals.append(dict(**key,months=m,**bootstrap(group,start,m)))
for name,records in [('migrations',migrations),('metrics',metrics),('distribution',blocks),('changes',diff),('intervals',intervals)]:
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
(out/'tables.md').write_text('## Next open → five-session limit\n\n'+'\n'.join(panel)+'\n\n## five-session limit minus original, percentage points with 95% paired intervals\n\n'+'\n'.join(paired)+'\n')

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
