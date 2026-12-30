"""R-046. Pass the frozen R-013 evidence directory. Python 3.12 standard library."""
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
        window=[Fraction(price[k][3]) for k in range(i-19,i+1)]
        indices=range(i-5,i)
        for k in indices:
            if k not in price or not all(math.isfinite(p) and p>0 for p in price[k]):
                raise ValueError(('invalid prior bar',t,dates[k],d))
        hi=max(indices,key=lambda k:price[k][1])
        lo=min(indices,key=lambda k:price[k][2])
        high,low=price[hi][1],price[lo][2]
        source=hi if sign==1 else lo
        operative=high if sign==1 else low
        ties=[dates[k] for k in indices if price[k][1 if sign==1 else 2]==operative]
        assert ties[0]==dates[source] and dates[source]<d
        exact=Fraction(operative)
        assert operative==float(exact) and price[i][3]==close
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
        use=filled and (operative>entry if sign==1 else operative<entry)
        level=operative if use else target
        reason=('skip' if not filled else 'prior_extreme' if use else
                'equal' if operative==entry else 'adverse')
        row=dict(ticker=t,signal=d,side=side,first_index=i-5,last_index=i-1,
            start=dates[i-5],exact_prior_extreme=str(exact),
            prior_dates=' '.join(dates[i-5:i]),source_date=dates[source],extreme_dates=' '.join(ties),
            prior_highs=' '.join(str(price[k][1]) for k in indices),
            prior_lows=' '.join(str(price[k][2]) for k in indices),tied=int(len(ties)>1),
            high=high,low=low,high_date=dates[hi],low_date=dates[lo],
            round_error=float(Fraction(operative)-exact),signed_candidate_change=sign*(operative-target),
            entry=entry if filled else None,signed_target_change=sign*(level-target) if filled else None,
            signed_gap=str(sign*(exact-Fraction(entry))),
            float_vs_open=sign*((operative>entry)-(operative<entry)),
            sma_error=math.fsum(map(float,window))/20-target,
            exact_sma_error=float(sum(window)/20-Fraction(target)),
            prior_extreme=operative,mean=target,close=close,auction=o,open_quote=entry,
            exact_vs_open=int(sign*(exact-Fraction(entry))>0)-int(sign*(exact-Fraction(entry))<0),
            reason=reason,stop=v['stop'] if filled else None)
        for arm,tgt in [('base',target),('test',level)]:
            u=replay(bars,sign,entry,tgt,v['stop']) if filled else dict(status='S',net=0)
            if filled:
                assert sign*(tgt-entry)>0
                row[arm+'_target']=tgt
                row[arm+'_reward_pct']=100*sign*(tgt-entry)/entry
                row[arm+'_exit']=dates[i+u['day']]
                row[arm+'_nonpositive_hit']=int(u['status']=='W' and u['net']<=0)
            else: row[arm+'_exit']=''
            for k in ('reward_risk','status','price','day','gap','gap_extra','both','net'):
                row[arm+'_'+k]=u.get(k)
        row['migration']=status+row['test_status']
        row['delta']=row['test_net']-net
        if filled:
            row['delta_distance_pct']=100*sign*(level-target)/entry
            row['direction']='nearer' if row['delta_distance_pct']<0 else 'farther' if row['delta_distance_pct']>0 else 'equal'
            if not use: assert row['delta']==0
            if status!=row['test_status']:
                assert 'W' in row['migration']
                assert (status=='W')==(row['direction']=='farther')
        rows.append(row)
    # Independent first-crossing check with exact rational prior_extreme.
    for row in rows:
        t,d=row['ticker'],row['signal']
        i=ix[d]
        highs,lows=zip(*[(prices[t][k][1],prices[t][k][2]) for k in range(i-5,i)])
        assert row['high_date']==dates[i-5+highs.index(max(highs))]
        assert row['low_date']==dates[i-5+lows.index(min(lows))]
        s=1 if row['side']=='LONG' else -1
        values=[s*Fraction(x) for x in (highs if s==1 else lows)]
        verified_prior_extreme=s*max(values)
        assert row['source_date']==dates[i-5+values.index(max(values))]

        assert Fraction(row['exact_prior_extreme'])==verified_prior_extreme and row['prior_extreme']==float(verified_prior_extreme)
        if row['base_status']=='S':
            assert row['test_status']=='S'
            continue
        s=1 if row['side']=='LONG' else -1
        e=row['open_quote']
        target=float(verified_prior_extreme) if s*(float(verified_prior_extreme)-e)>0 else row['mean']
        assert row['test_target']==target
        if row['reason']=='prior_extreme':
            assert all((s*(Fraction(p)-verified_prior_extreme)>=0)==(s*(p-target)>=0)
                       for p in (prices[t][k][1 if s==1 else 2] for k in range(i+1,i+21)))
        stop=e*(.95 if s==1 else 1.05)
        path=[prices[t][k] for k in range(i+1,i+21)]
        w=next((k for k,bar in enumerate(path) if s*(bar[1 if s==1 else 2]-target)>=0),20)
        l=next((k for k,bar in enumerate(path) if s*(bar[2 if s==1 else 1]-stop)<=0),20)
        k=min(19,w,l)
        status='E' if w==l==20 else 'W' if w<l else 'L'
        px={'E':path[-1][3],'W':target,'L':s*min(s*stop,s*path[k][0])}[status]
        assert (row['test_status'],row['test_exit'],row['test_price'])==(status,dates[i+k+1],px)
        assert abs(row['test_net']-(s*(px-e)*100/e-.1))<1e-10
    assert sum(r['base_status']!='S' for r in rows)==(3702 if j else 2447)
    for arm in ('base','test'):
        last={}
        for row in rows:
            t=row['ticker']
            ex=row[arm+'_exit']
            row[arm+'_overlap']=int(bool(ex) and row['auction']<=last.get(t,''))
            if ex: last[t]=max(last.get(t,''),ex)
    for k in range(0,len(rows),720):
        write(f'{label}-{k//720}.csv',rows[k:k+720])
    fills=[r for r in rows if r['base_status']!='S']
    nearest=min(fills,key=lambda r:abs(Fraction(r['signed_gap'])))
    print(label,nearest['ticker'],nearest['signal'],nearest['signed_gap'],nearest['open_quote'],nearest['prior_extreme'])
    print('SMA errors',*[max(abs(r[k]) for r in rows) for k in ['sma_error','exact_sma_error']])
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
        mean_gap_net=avg(lambda r:r[arm+'_gap']),worst_gap_extra=max((r[arm+'_gap_extra'] for r in x),default=None),
        gap_extra_sum=sum(r[arm+'_gap_extra'] for r in x),mean_dual_net=avg(lambda r:r[arm+'_both']),
        worst_dual_net=min((r[net] for r in x if r[arm+'_both']),default=None),
        flat=n-positive-negative,flat_pct=div(100*(n-positive-negative),n),negative_pct=div(100*negative,n),
        negative_hits=sum(r[status]=='W' and r[net]<0 for r in x),
        zero_hits=sum(r[status]=='W' and r[net]==0 for r in x),
        mean_reward_pct=div(sum(r[arm+'_reward_pct'] for r in x),n),
        mean_rr=div(sum(r[arm+'_reward_risk'] for r in x),n),
        avg_expiry=avg(lambda r:r[status]=='E'),
        worst_expiry=min((r[net] for r in x if r[status]=='E'),default=None),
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
    rng=random.Random(10046)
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

        x=[r for r in group if r['base_status']!='S']
        stat=dict(**key,fills=len(x),fallback=sum(r['reason']!='prior_extreme' for r in x),
            tied_keys=sum(r['tied'] for r in group),tied_fills=sum(r['tied'] for r in x),
            changed_net=sum(r['delta']!=0 for r in x),
            changed_outcome=sum(r['base_status']!=r['test_status'] for r in x),
            mean_distance_delta=div(sum(r['delta_distance_pct'] for r in x),len(x)))
        for field,values in [('reason',['skip','prior_extreme','equal','adverse']),
                             ('direction',['nearer','farther','equal']),
                             ('migration',[u+v for u in 'WLE' for v in 'WLE'])]:
            for value in values:
                stat[field+'_'+value]=sum(r.get(field)==value for r in group)
        stat['float_disagreement']=sum(r['float_vs_open']!=r['exact_vs_open'] for r in x)
        stat['min_abs_gap']=min((abs(float(Fraction(r['signed_gap']))) for r in x),default=None)
        for label,subset in [('old_hits',[r for r in x if r['base_status']=='W']),
                             ('both_hits',[r for r in x if r['migration']=='WW']),
                             ('new_hits',[r for r in x if r['migration'] in ('LW','EW')]),
                             ('lost_hits',[r for r in x if r['migration'] in ('WL','WE')])]:
            stat[label+'_count']=len(subset)
            for field in ('base_net','test_net','delta'):
                stat[label+'_'+field+'_sum']=math.fsum(r[field] for r in subset)
            stat[label+'_foregone']=math.fsum(max(0,-r['delta']) for r in subset)
        for direction in ('nearer','farther','equal'):
            subset=[r for r in x if r['direction']==direction]
            stat[direction+'_avg_delta']=div(sum(r['delta_distance_pct'] for r in subset),len(subset))
            stat[direction+'_net_per_eligible']=math.fsum(r['delta'] for r in subset)/len(group)
            stat[direction+'_hit_change']=sum((r['test_status']=='W')-(r['base_status']=='W') for r in subset)
        blocks.append(stat)
        arms=['base','test']
        a,b=[measure(group,arm,m) for arm in arms]
        for arm,v in zip(arms,[a,b]):
            metrics.append(dict(**key,arm=arm,**v))
        assert a['fills']==b['fills']==len(x)
        assert abs(b['net_sum']-a['net_sum']-sum(r['delta'] for r in x))<1e-8
        delta={k:b[k]-a[k] if a[k]!=None and b[k]!=None else None for k in
            ('target_fill','positive_pct','target_eligible','mean_fill','mean_eligible','dd_signal','dd_exit','per_month')}
        for k in ('dd_signal','dd_exit','per_month'):
            delta[k+'_relative']=div(100*delta[k],a[k])
        delta['warning']=any(b[k]>1.10*a[k]+1e-10 for k in ('dd_signal','dd_exit'))
        for field,cut in [('target_fill',2),('positive_pct',0),('mean_fill',0),('mean_eligible',0)]:
            delta[field+'_miss']=delta[field]<cut if delta[field] is not None else None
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
    a,b=metrics[2*i:2*i+2]
    key=[d['period'],d['side']]
    panel.append('|'.join(key+[str(a['eligible'])]+[fmt(a[k])+' → '+fmt(b[k]) for k in
        ('fills','target_fill','positive_pct','mean_fill','mean_eligible','dd_signal','dd_exit')]))
    if key[0] not in ('Full','Earlier','Recent','Reset','Development','Validation'): continue
    ci=next(r for r in intervals if [r['period'],r['side']]==key)
    paired.append('|'.join(key+[str(ci['months'])]+[fmt(d[k])+' ['+fmt(ci[k+'_lo'])+', '+fmt(ci[k+'_hi'])+']'
        for k in ('target_fill','positive_pct','mean_fill','mean_eligible')]))
(out/'tables.md').write_text('## Archived SMA20 → fixed prior five-session extreme with fallback\n\n'+'\n'.join(panel)+'\n\n## fixed prior five-session extreme with fallback minus original, percentage points with 95% paired intervals\n\n'+'\n'.join(paired)+'\n')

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
