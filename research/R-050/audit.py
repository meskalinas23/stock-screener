"""R-050. Pass the frozen R-013 evidence directory. Python 3.12 standard library."""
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

daily=[]
def allocate(rows,label,sessions):
    by_day=defaultdict(list)
    for r in rows:
        by_day[r['auction']].append(r)
    active=[]
    seen=set()
    for day in sessions:
        previous=len(active)
        active=[r for r in active if r['base_exit']>=day]
        released=previous-len(active)
        start=len(active)
        batch=by_day[day]
        for order,r in enumerate(batch,1):
            key=(r['ticker'],r['signal'],r['side'])
            assert key not in seen
            seen.add(key)
            pre=len(active)
            valid=(r['target']>r['quote'] if r['side']=='LONG' else r['target']<r['quote'])
            keep=valid and pre<100
            if keep: active.append(r)
            r.update(auction_order=order,released_today=released,occupied_pre=pre,occupied_post=len(active),
                     reason='original_skip' if not valid else 'accepted' if keep else 'blocked',
                     keep=int(keep),base_entry=r['quote'] if valid else '',
                     capped_entry=r['quote'] if keep else '',capped_status=r['base_status'] if keep else 'S',
                     capped_exit=r['base_exit'] if keep else '',capped_exit_price=r['exit_price'] if keep else '',
                     capped_net=r['base_net'] if keep else 0)
        daily.append(dict(schedule=label,date=day,prior=previous,released=released,carried=start,
            candidates=len(batch),skips=sum(r['reason']=='original_skip' for r in batch),
            accepted=len(active)-start,blocked=sum(r['reason']=='blocked' for r in batch),
            occupied=len(active),exits_today=sum(r['base_exit']==day for r in active),
            same_day=sum(r['auction']==day==r['base_exit'] for r in active)))
    assert len(seen)==len(rows)
    # Independent close-event reconstruction. Remove exits only after the auction.
    inventory=0
    closing=Counter()
    original=Counter()
    for d in daily:
        if d['schedule']!=label: continue
        day=d['date']
        ordered=sorted(by_day[day],key=lambda r:tuple(r[k].encode('ascii') for k in ('ticker','side','signal')))
        assert d['carried']==inventory and d['released']==closing[dates[ix[day]-1]]
        valid=[r for r in ordered if r['base_status']!='S']
        chosen=valid[:100-inventory]
        assert d['blocked']==len(valid)-len(chosen) and d['accepted']==len(chosen)
        for n,r in enumerate(ordered,1):
            assert r['auction_order']==n and r['occupied_pre']==inventory
            assert r['keep']==(r in chosen)
            inventory+=int(r in chosen)
            assert r['occupied_post']==inventory<=100
        for r in chosen: closing[r['base_exit']]+=1
        for r in valid:
            for j in range(ix[day],ix[r['base_exit']]+1): original[dates[j]]+=1
        d['original_occupied']=original[day]
        assert d['occupied']==inventory and closing[day]==d['exits_today']
        inventory-=closing[day]
        assert inventory>=0
    assert inventory==0 and max(original.values())==211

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
        mask={}
        assert price[i][3]==close
        mask['signal_close']=close
        mask['target_error']=math.fsum(price[k][3] for k in range(i-19,i+1))/20-target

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

        rows.append(dict(ticker=t,signal=d,side=side,**mask,auction=o,quote=entry,
            target=target,stop=original['base_stop'],exit_price=original['base_price'],
            gap_extra=v['gap_extra'] if filled else 0,gap=v['gap'] if filled else 0,both=v['both'] if filled else 0,
            base_status=status,base_exit=ex,base_net=net))
    allocate(rows,label,dates[-(1008 if j else 504):])
    assert sum(r['base_status']!='S' for r in rows)==(3702 if j else 2447)
    for arm in ('base','capped'):
        last={}
        for row in rows:
            t=row['ticker']
            ex=row[arm+'_exit']
            row[arm+'_overlap']=int(bool(ex) and row['auction']<=last.get(t,''))
            if ex: last[t]=max(last.get(t,''),ex)
    last={}
    for r in rows:
        t=r['ticker']
        blocked=r['reason']=='blocked'
        r['blocked_overlap']=int(blocked and r['auction']<=last.get(t,''))
        if blocked: last[t]=max(last.get(t,''),r['base_exit'])
    for k in range(0,len(rows),1200):
        write(f'{label}-{k//1200}.csv',rows[k:k+1200])
    return rows

full=schedule(1,'full')
reset=schedule(0,'reset')
write('daily.csv',daily)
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
        gaps=sum(r['gap'] for r in x),ambiguous=sum(r['both'] for r in x),
        dual_mean_net=avg(lambda r:r['both']),dual_worst_net=min((r[net] for r in x if r['both']),default=None),
        gap_rate=div(100*sum(r['gap'] for r in x),n),
        gap_per_stop=div(100*sum(r['gap'] for r in x),l),
        extra_sum=sum(r['gap_extra'] for r in x),
        extra_per_fill=div(sum(r['gap_extra'] for r in x),n),
        extra_per_gap=div(sum(r['gap_extra'] for r in x),sum(r['gap'] for r in x)),
        mean_gap_net=avg(lambda r:r['gap']),
        worst_gap_extra=max((r['gap_extra'] for r in x),default=None),
        worst_net=min((r[net] for r in x),default=None),
        loss_p95=losses[int(.95*(len(losses)-1))] if losses else None,
        loss_p99=losses[int(.99*(len(losses)-1))] if losses else None,
        target_fill=div(100*w,n),target_eligible=100*w/len(group),decided=div(100*w,w+l),
        positive=positive,negative=negative,flat=n-positive-negative,
        flat_pct=div(100*(n-positive-negative),n),negative_pct=div(100*negative,n),positive_pct=div(100*positive,n),
        avg_target=avg(lambda r:r[status]=='W'),avg_stop=avg(lambda r:r[status]=='L'),
        avg_positive=avg(lambda r:r[net]>0),avg_negative=avg(lambda r:r[net]<0),
        mean_fill=div(total,n),mean_eligible=total/len(group),net_sum=total,months=m,
        empty_months=m-len({r['signal'][:7] for r in x}),per_month=n/m,
        mean_bars=div(sum(ix[r[ex]]-ix[r['signal']] for r in x),n),
        overlap=sum(r[arm+'_overlap'] for r in x) if not excluded else sum(r['blocked_overlap'] for r in x),peak_slots=peak,
        dd_signal=dd(x,arm,'signal'),dd_exit=dd(x,arm,ex))

def bootstrap(group,start,m):
    blocks=[[0]*9 for _ in range(m)]
    for r in group:
        v=blocks[month(r['signal'])-month(start)]
        v[0]+=1
        for arm,k in [('base',1),('capped',5)]:
            if r[arm+'_status']=='S': continue
            v[k]+=1
            v[k+1]+=r[arm+'_status']=='W'
            v[k+2]+=r[arm+'_net']>0
            v[k+3]+=r[arm+'_net']
    rng=random.Random(10050)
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
        result[name+'_undefined']=12000-n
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


        stat=dict(**key,eligible=len(group),accepted=sum(r['keep'] for r in group),
            existing_skips=sum(r['base_status']=='S' for r in group),
            blocked=sum(r['reason']=='blocked' for r in group))
        assert stat['eligible']==stat['accepted']+stat['blocked']+stat['existing_skips']
        blocks.append(stat)
        arms=['base','capped','blocked']
        a,b,c=[measure(group,arm,m) for arm in arms]
        for arm,v in zip(arms,[a,b,c]):
            metrics.append(dict(**key,arm=arm,**v))
        assert all(a[k]==b[k]+c[k] for k in ['fills','W','L','E','positive','negative'])
        assert abs(a['net_sum']-b['net_sum']-c['net_sum'])<1e-8
        delta={k:b[k]-a[k] if a[k]!=None and b[k]!=None else None for k in
            ('target_fill','positive_pct','target_eligible','gap_rate','extra_per_fill','loss_p95','loss_p99','worst_net','mean_fill','mean_eligible','dd_signal','dd_exit','per_month')}
        for k in ('dd_signal','dd_exit','per_month'):
            delta[k+'_relative']=div(100*delta[k],a[k])
        delta['warning']=any(b[k]>1.10*a[k]+1e-10 for k in ('dd_signal','dd_exit'))
        for f,cut in [('target_fill',2),('positive_pct',0),('mean_fill',0),('mean_eligible',0)]:
            delta[f+'_miss']=delta[f]<cut if delta[f] is not None else None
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
(out/'tables.md').write_text('## Original open → 100-slot cap\n\n'+'\n'.join(panel)+'\n\n## 100-slot cap minus original, percentage points with 95% paired intervals\n\n'+'\n'.join(paired)+'\n')

# Check every common control metric against the immutable reference.
def controls(path):
    with path.open() as f:
        return {(r['period'],r['side']):r for r in csv.DictReader(f) if r['arm']=='base'}
ref=controls(prior/'metrics.csv')
observed=controls(out/'metrics.csv')
assert ref.keys()==observed.keys()
for key,row in observed.items():
    assert all(v==ref[key][field] for field,v in row.items() if field in ref[key]),key
print('Control panels matched',len(ref))

# Descriptive concentration by signal month. No exclusions or new rules.
monthly=[]
for schedule_name,records in [('Full',full),('Reset',reset)]:
    for ym in sorted(set(d[:7] for d in dates[-(1008 if schedule_name=='Full' else 504):])):
        sample=[r for r in records if r['signal'][:7]==ym]
        for arm in ('base','capped'):
            fills=[r for r in sample if r[arm+'_status']!='S']
            monthly.append(dict(schedule=schedule_name,month=ym,arm=arm,eligible=len(sample),
                fills=len(fills),signal_days=len(set(r['signal'] for r in fills)),
                targets=sum(r[arm+'_status']=='W' for r in fills),
                positive=sum(r[arm+'_net']>0 for r in fills),
                net_sum=math.fsum(r[arm+'_net'] for r in fills)))
write('monthly.csv',monthly)
