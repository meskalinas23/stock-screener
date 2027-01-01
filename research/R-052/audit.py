"""R-052. Pass the frozen R-013 and R-051 evidence directory. Python 3.12 standard library."""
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

labels=Path(sys.argv[2])
for line in (out/'r051.sha256').read_text().splitlines():
    h,file=line.split()
    assert digest(labels/file)==h,file
assert (labels/'inputs.sha256').read_bytes()==(out/'inputs.sha256').read_bytes()
assert digest(labels/'labels.txt')=='e5b19c6bec01d8336363f1d758f4cc048f185f82cdf44bb8b17ee1721fc719c3'
codes=(labels/'labels.txt').read_text().strip()
assert len(codes)==1008 and set(codes)==set('BRN'),'missing or unknown frozen regime'
units={'bullish':10,'neutral':5,'bearish':1}
names=dict(B='bullish',R='bearish',N='neutral',U='unknown')
regimes=dict(zip(dates[-1008:],map(names.get,codes)))
episode={}
last=None
n=0
for d,v in regimes.items():
    if v!=last: n+=1
    episode[d]=n
    last=v
with (labels/'sessions.csv').open() as f:
    assert list(csv.DictReader(f))==[dict(date=d,regime=v,episode=str(episode[d])) for d,v in regimes.items()]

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
        mask=dict(regime=regimes[d],episode=episode[d])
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
            base_status=status,base_exit=ex,base_net=net,entry=entry if filled else None))
    assert sum(r['base_status']!='S' for r in rows)==(3702 if j else 2447)
    for arm in ('base',):
        last={}
        for row in rows:
            t=row['ticker']
            ex=row[arm+'_exit']
            row[arm+'_overlap']=int(bool(ex) and row['auction']<=last.get(t,''))
            if ex: last[t]=max(last.get(t,''),ex)
    verified=[]
    for k in range(4 if j else 3):
        with (labels/f'{label}-{k}.csv').open() as f:
            verified.extend(csv.DictReader(f))
    assert len(verified)==len(rows)
    for r,old in zip(rows,verified):
        assert {k:str(v) if v is not None else '' for k,v in r.items()}==old
        w=units[r['regime']]
        assert 0<w<=10
        filled=r['base_status']!='S'
        r.update(multiplier=w/10,units=w if filled else 0,
            equal_pp=r['base_net']/100,sized_pp=w*r['base_net']/1000)
        assert (r['sized_pp']>0)==(r['base_net']>0)
    for k in range(0,len(rows),1200):
        write(f'{label}-{k//1200}.csv',rows[k:k+1200])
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
        target_fill=div(100*w,n),target_eligible=div(100*w,len(group)),decided=div(100*w,w+l),
        positive=positive,negative=negative,flat=n-positive-negative,
        flat_pct=div(100*(n-positive-negative),n),negative_pct=div(100*negative,n),positive_pct=div(100*positive,n),
        avg_target=avg(lambda r:r[status]=='W'),avg_stop=avg(lambda r:r[status]=='L'),
        avg_positive=avg(lambda r:r[net]>0),avg_negative=avg(lambda r:r[net]<0),
        mean_fill=div(total,n),mean_eligible=div(total,len(group)),net_sum=total,months=m,
        empty_months=m-len({r['signal'][:7] for r in x}),per_month=n/m,
        mean_bars=div(sum(ix[r[ex]]-ix[r['signal']] for r in x),n),
        overlap=sum(r[arm+'_overlap'] for r in x),peak_slots=peak,
        dd_signal=dd(x,arm,'signal'),dd_exit=dd(x,arm,ex))


daily=[]
def account(sub,arm,period,export):
    x=[r for r in sub if r['base_status']!='S']
    events=Counter()
    books={'signal':Counter(),'base_exit':Counter()}
    col=arm+'_pp'
    for r in x:
        u=r['units'] if arm=='sized' else 10
        events[ix[r['auction']]]+=u
        events[ix[r['base_exit']]+1]-=u
        for k in books: books[k][ix[r[k]]]+=r[col]
    total=math.fsum(r[col] for r in x)
    by_regime=math.fsum(math.fsum(r['base_net'] for r in x if r['regime']==g)*
                        (w if arm=='sized' else 10)/1000 for g,w in units.items())
    assert abs(total-by_regime)<1e-10
    invested=sum(r['units'] if arm=='sized' else 10 for r in x)/10
    running,peak=0,0
    level=Counter()
    high=Counter()
    worst=Counter()
    if export:
        days=range(len(dates)-(1008 if period=='Full' else 504),len(dates))
    else:
        days=sorted(set(events)|set(books['signal'])|set(books['base_exit']))
    for j in days:
        running+=events[j]
        assert running>=0
        peak=max(peak,running)
        if export:
            d=dates[j]
            active=[r for r in x if r['auction']<=d<=r['base_exit']]
            assert running==sum(r['units'] if arm=='sized' else 10 for r in active)
            row=dict(schedule=period,date=d,arm=arm,slots=len(active),gross_pct=running/10,stop_risk_pct=running/200)
        for k in books:
            amount=books[k][j]
            level[k]+=amount
            high[k]=max(high[k],level[k])
            draw=high[k]-level[k]
            worst[k]=max(worst[k],draw)
            if export:
                name='signal' if k=='signal' else 'exit'
                row[name+'_pp']=amount
                row[name+'_cumulative_pp']=level[k]
                row[name+'_dd_pp']=draw
        if export: daily.append(row)
    assert running==0 and all(abs(level[k]-total)<1e-9 for k in books)
    losses=sorted(-r[col] for r in x if r[col]<0)
    stats=dict(total_pp=total,per_eligible_pp=div(total,len(sub)),per_fill_pp=div(total,len(x)),
        sum_weights=invested,gross_deployed_pct=invested,stop_risk_sum_pct=invested*.05,
        net_invested_pct=div(100*total,invested),peak_pct=peak/10,peak_stop_risk_pct=peak/200,
        signal_dd=worst['signal'],exit_dd=worst['base_exit'],
        loss95_pp=losses[int(.95*(len(losses)-1))] if losses else None,
        loss99_pp=losses[int(.99*(len(losses)-1))] if losses else None,
        worst_loss_pp=max(losses,default=None))
    return {arm+'_'+k:v for k,v in stats.items()}

def bootstrap(group,start,m):
    blocks=[[0,0,0.] for _ in range(m)]
    for r in group:
        z=blocks[month(r['signal'])-month(start)]
        z[0]+=1
        z[1]+=r['base_status']!='S'
        z[2]+=r['sized_pp']-r['equal_pp']
    rng=random.Random(10052)
    draws=[[],[],[]]
    for _ in range(12000):
        n,f,x=map(sum,zip(*rng.choices(blocks,k=m)))
        draws[0].append(x)
        if n: draws[1].append(x/n)
        if f: draws[2].append(x/f)
    result={}
    for k,col in zip(('total','eligible','fill'),draws):
        col.sort()
        n=len(col)
        result[k+'_undefined']=12000-n
        result[k+'_lo']=col[int(.025*n)] if n else None
        result[k+'_hi']=col[math.ceil(.975*n)-1] if n else None
    return result

metrics=[]
intervals=[]
monthly=[]
for period,rows,start,end in panels():
    m=month(end)-month(start)+1
    sessions=[d for d in regimes if start<=d[:7]<=end
              and (period!='Earlier' or d<'2024-12-16')
              and (not period.startswith('Reset') and period not in ('Recent','Development','Validation') or d>='2024-12-16')]
    assert all(r['signal'] in sessions for r in rows)
    for side in ('Both','LONG','SHORT'):
        group=[r for r in rows if side=='Both' or r['side']==side]
        if not group: continue
        panel=[]
        for name in ['all',*names.values()]:
            sub=[r for r in group if name=='all' or r['regime']==name]
            days=[d for d in sessions if name=='all' or regimes[d]==name]
            v=measure(sub,'base',m)
            for arm in ('equal','sized'):
                v.update(account(sub,arm,period,period in ('Full','Reset') and side=='Both' and name=='all'))
            assert abs(v['equal_signal_dd']-v['dd_signal'])<1e-9
            assert abs(v['equal_exit_dd']-v['dd_exit'])<1e-9
            assert v['equal_peak_pct']==v['peak_slots'] and v['sized_peak_pct']<=v['peak_slots']
            for k in ('total_pp','signal_dd','exit_dd','per_eligible_pp','per_fill_pp'):
                a,b=v['equal_'+k],v['sized_'+k]
                v['delta_'+k]=b-a if a is not None else None
            for k in ('signal_dd','exit_dd'):
                v[k+'_reduction_pct']=div(-100*v['delta_'+k],v['equal_'+k])
            panel.append(v)
            metrics.append(dict(period=period,side=side,regime=name,**v,
                sessions=len(days),episodes=len({episode[d] for d in days}),
                signal_sessions=len({r['signal'] for r in sub}),signal_months=len({r['signal'][:7] for r in sub}),
                signal_episodes=len({r['episode'] for r in sub}),panel_eligible=len(group),
                target_panel_eligible=100*v['W']/len(group),net_panel_eligible=v['net_sum']/len(group)))
            if period in ('Full','Reset'):
                for ym in sorted({d[:7] for d in sessions}):
                    z=[r for r in sub if r['signal'][:7]==ym]
                    monthly.append(dict(schedule=period,side=side,regime=name,month=ym,
                        sessions=sum(d[:7]==ym for d in days),eligible=len(z),
                        fills=sum(r['base_status']!='S' for r in z),
                        targets=sum(r['base_status']=='W' for r in z),
                        equal_pp=math.fsum(r['equal_pp'] for r in z),sized_pp=math.fsum(r['sized_pp'] for r in z),
                        sum_weights=sum(r['units'] for r in z)/10,positive=sum(r['base_net']>0 for r in z),net_sum=math.fsum(r['base_net'] for r in z)))
        for key in ('eligible','fills','skips','W','L','E','positive','flat','negative','gaps','ambiguous','overlap','net_sum','equal_total_pp','sized_total_pp'):
            assert abs(panel[0][key]-sum(r[key] for r in panel[1:]))<1e-8
        if period in ('Full','Earlier','Recent','Reset','Development','Validation'):
            intervals.append(dict(period=period,side=side,months=m,**bootstrap(group,start,m)))
write('daily.csv',daily)
for name,records in [('metrics',metrics),('intervals',intervals),('monthly',monthly)]:
    write(name+'.csv',[{k:round(v,8) if isinstance(v,float) else v for k,v in row.items()} for row in records])
with (prior/'metrics.csv').open() as f:
    ref={(r['period'],r['side']):r for r in csv.DictReader(f) if r['arm']=='base'}
with (out/'metrics.csv').open() as f:
    observed={(r['period'],r['side']):r for r in csv.DictReader(f) if r['regime']=='all'}
assert ref.keys()==observed.keys()
for key,row in observed.items():
    assert all(v==ref[key][field] for field,v in row.items() if field in ref[key]),key
print('Control panels matched',len(ref))


with (labels/'metrics.csv').open() as f:
    reference=list(csv.DictReader(f))
with (out/'metrics.csv').open() as f:
    checked=list(csv.DictReader(f))
assert len(reference)==len(checked)==210
for original,record in zip(reference,checked):
    assert all(record[k]==v for k,v in original.items()),(original['period'],original['side'],original['regime'])
print('Unweighted rows reconciled',len(checked))

def fmt(v):
    return '—' if v is None else f'{v:.4f}' if isinstance(v,float) else str(v)
lines=['Period|Side|Regime|Fills|Target %|Positive %|Net/fill %|Total pp|Net/invested %|Peak %|Signal DD pp|Exit DD pp',
       '|'.join(['---']*12)]
for r in metrics:
    lines.append('|'.join([fmt(r[k]) for k in ('period','side','regime','fills','target_fill','positive_pct','mean_fill')]+
        [fmt(r['equal_'+k])+' → '+fmt(r['sized_'+k]) for k in ('total_pp','net_invested_pct','peak_pct','signal_dd','exit_dd')]))
lines+=['','## Sized minus equal, paired 95% intervals in percentage points','',
        'Period|Side|Total|Per eligible|Per fill','---|---|---|---|---']
for r in intervals:
    lines.append('|'.join([r['period'],r['side']]+[f"[{r[k+'_lo']:.6f}, {r[k+'_hi']:.6f}]" if r[k+'_lo']!=None else '—' for k in ('total','eligible','fill')]))
(out/'tables.md').write_text('\n'.join(lines)+'\n')
