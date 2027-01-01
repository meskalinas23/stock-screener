"""R-063. Pass the frozen R-013 evidence directory. Python 3.12.16 and NumPy 2.3.5."""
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

import numpy as np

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
        column=2 if sign==1 else 1
        prior_extremes=[price[k][column] for k in range(i-19,i)]
        # Only completed sessions before the signal enter this search.
        centers=[]
        tied=[]
        for k in range(i-17,i-2):
            p=sign*price[k][column]
            neighbors=[sign*price[k+j][column] for j in (-2,-1,1,2)]
            if p<min(neighbors): centers.append(k)
            elif p==min(neighbors): tied.append(k)
        # Independently scan five-bar windows from most recent to oldest.
        reverse=[]
        for offset in reversed(range(15)):
            five=prior_extremes[offset:offset+5]
            extreme=(min if sign==1 else max)(five)
            if extreme==five[2] and five.count(extreme)==1:
                reverse.append(i-17+offset)
        assert reverse==centers[::-1]
        newer=centers[-1] if centers else None
        older=centers[-2] if len(centers)>=2 else None
        recent=price[newer][column] if newer is not None else None
        previous=price[older][column] if older is not None else None
        if older is None: reason='insufficient'
        elif recent==previous: reason='equal'
        elif sign*(recent-previous)>0: reason='favorable'
        else: reason='opposite'
        keep=reason=='favorable'
        assert all(i-19<=k-2 and k+2<i for k in centers)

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
        row=dict(ticker=t,signal=d,side=side,signal_ix=i,start=dates[i-19],end=dates[i-1],
            older_level=previous,newer_level=recent,prior_extremes=' '.join(map(str,prior_extremes)),
            centers=' '.join(map(str,centers)),tied_centers=' '.join(map(str,tied)),
            older=dates[older] if older else '',older_confirm=dates[older+2] if older else '',
            newer=dates[newer] if newer else '',newer_confirm=dates[newer+2] if newer else '',
            overlap_windows=int(older is not None and newer-older<=4),
            close=close,reason=reason,
            cohort='retained' if keep else 'excluded',auction=o,open_quote=entry,target=target,
            base_status=status,base_exit=ex or '',base_net=net,retained_net=net if keep else 0)
        if filled:
            row['entry']=entry
            row['base_reward_pct']=100*sign*(target-entry)/entry
            for k in ('stop','price','day','gap','gap_extra','both','reward_risk'):
                row['base_'+k]=v[k]
        rows.append(row)
    assert sum(r['base_status']!='S' for r in rows)==(3702 if j else 2447)
    for cohort in ('base','retained','excluded'):
        last={}
        for row in rows:
            if cohort!='base' and row['cohort']!=cohort: continue
            t,ex=row['ticker'],row['base_exit']
            row[cohort+'_overlap']=int(bool(ex) and row['auction']<=last.get(t,''))
            if ex: last[t]=max(last.get(t,''),ex)
    for k in range(0,len(rows),950):
        write(f'{label}-{k//950}.csv',rows[k:k+950])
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

def measure(group,cohort,m,N):
    arm='base'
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
        gap_rate=100*sum(r[arm+'_gap'] for r in x)/len(x) if x else None,
        dual_rate=100*sum(r[arm+'_both'] for r in x)/len(x) if x else None,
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
        target_fill=div(100*w,n),target_eligible=div(100*w,len(group)),decided=div(100*w,w+l),
        positive=positive,negative=negative,positive_pct=div(100*positive,n),
        avg_target=avg(lambda r:r[status]=='W'),avg_stop=avg(lambda r:r[status]=='L'),
        avg_positive=avg(lambda r:r[net]>0),avg_negative=avg(lambda r:r[net]<0),
        mean_fill=div(total,n),mean_eligible=div(total,len(group)),original=N,per_original=div(total,N),active_months=len({r["signal"][:7] for r in x}),sparse=n<100,net_sum=total,months=m,
        empty_months=m-len({r['signal'][:7] for r in x}),per_month=n/m,
        mean_bars=div(sum(ix[r[ex]]-ix[r['signal']] for r in x),n),
        overlap=sum(r[cohort+'_overlap'] for r in x),peak_slots=peak,
        dd_signal=dd(x,arm,'signal'),dd_exit=dd(x,arm,ex))

def summary(rows):
    fills=[r for r in rows if r['base_status']!='S']
    return (len(rows),len(fills),sum(r['base_status']=='W' for r in fills),
            sum(r['base_net']>0 for r in fills),sum(r['base_net'] for r in fills))

def bootstrap(group,arm,days):
    daymap={d:i for i,d in enumerate(days)}
    cohort=np.zeros((len(days),9))
    for r in group:
        v=cohort[daymap[r['signal']]]
        v[0]+=1
        if r['base_status']=='S': continue
        item=[1,r['base_status']=='W',r['base_net']>0,r['base_net']]
        v[1:5]+=item
        if r['cohort']==arm: v[5:]+=item
    prefix=np.vstack((np.zeros(9),cohort.cumsum(axis=0)))
    rng=np.random.default_rng(10063)
    draws=np.zeros((12000,9))
    for start in range(0,len(days),63):
        j=rng.integers(len(days)-62,size=12000)
        draws+=prefix[j+min(63,len(days)-start)]-prefix[j]
    n,a,w,p,x,b,z,q,y=draws.T
    result={}
    with np.errstate(divide='ignore',invalid='ignore'):
        for name,diff in zip(fields,(100*(z/b-w/a),100*(q/b-p/a),y/b-x/a,(y-x)/n)):
            vals=diff[np.isfinite(diff)]
            result[name+'_undefined']=len(diff)-len(vals)
            result[name+'_lo'],result[name+'_hi']=np.quantile(vals,[.025,.975]) if len(vals) else (None,None)
    return result

sets={'Full':dates[-1008:],'Earlier':dates[-1008:-504],'Recent':dates[-504:],'Reset':dates[-504:],
      'Development':[d for d in dates[-504:] if d<'2026'],'Validation':[d for d in dates[-504:] if d>='2026']}
decisions=[]
fields=('target_fill','positive_pct','mean_fill','per_original')
metrics=[]
monthly=[]
intervals=[]
for period,rows,start,end in panels():
    m=month(end)-month(start)+1
    for side in ('Both','LONG','SHORT'):
        group=[r for r in rows if side in ('Both',r['side'])]
        key=dict(period=period,side=side)
        groups={'base':group,**{c:[r for r in group if r['cohort']==c] for c in ('retained','excluded')}}
        decisions.append(dict(**key,**{reason:sum(r['reason']==reason for r in group)
            for reason in ('favorable','opposite','insufficient','equal')},
            with_tied_centers=sum(bool(r['tied_centers']) for r in group),
            overlapping=sum(r['overlap_windows'] for r in group),
            no_pivots=sum(not r['centers'] for r in group)))
        stats={}
        for arm,sample in groups.items():
            stats[arm]=measure(sample,arm,m,len(group))
            metrics.append(dict(**key,arm=arm,**stats[arm]))
            for idx in range(month(start),month(end)+1):
                ym=f'{idx//12:04}-{idx%12+1:02}'
                subset=[r for r in sample if r['signal'][:7]==ym]
                item=summary(subset)
                monthly.append(dict(**key,arm=arm,month=ym,eligible=item[0],fills=item[1],hits=item[2],
                    positive=item[3],net_sum=item[4],share_pct=div(100*item[1],stats[arm]['fills'])))
        base=stats['base']
        for k in ('eligible','fills','skips','W','L','E','positive','net_sum'):
            assert math.isclose(base[k],stats['retained'][k]+stats['excluded'][k],abs_tol=1e-9)
        for arm in ('retained','excluded'):
            test=stats[arm]
            delta={k:test[k]-base[k] if test[k]!=None else None for k in fields}
            for k in ('dd_signal','dd_exit','loss_p95','loss_p99'):
                delta[k+'_relative']=div(100*(test[k]-base[k]),base[k])
                delta[k+'_pass']=test[k]<=1.10*base[k]+1e-10
            for k in fields:
                delta[k+'_pass']=delta[k]>=(2 if k=='target_fill' else 0)
            delta['sample_pass']=test['fills']>=100 and test['active_months']>=6
            ci=bootstrap(group,arm,sets[period])
            intervals.append(dict(**key,arm=arm,months=m,sessions=len(sets[period]),**delta,**ci))
write('decisions.csv',decisions)
for name,records in [('metrics',metrics),('monthly',monthly),('intervals',intervals)]:
    write(name+'.csv',[{k:round(v,8) if isinstance(v,float) else v for k,v in row.items()} for row in records])

def table(labels):
    return [labels,'|'.join(['---']*len(labels.split('|')))]
def fmt(v):
    return '—' if v is None else f'{v:.3f}' if isinstance(v,float) else str(v)

# Check every common control metric against the immutable reference.
def controls(path):
    with path.open() as f:
        return {(r['period'],r['side']):r for r in csv.DictReader(f) if r['arm']=='base'}
ref={k:v for k,v in controls(prior/'metrics.csv').items() if k[0] in sets}
observed=controls(out/'metrics.csv')
assert ref.keys()==observed.keys()
for key,row in observed.items():
    assert all(v==ref[key][field] for field,v in row.items() if field in ref[key]),key
print('Control panels matched',len(ref))

panel=table('Period|Side|Group|Keys|Fills|Active months|Target %|Positive %|Net/fill %|Net/original %|Signal DD %|Exit DD %')
for r in metrics:
    panel.append('|'.join(fmt(r[k]) for k in ('period','side','arm','eligible','fills','active_months',*fields,'dd_signal','dd_exit')))
paired=table('Period|Side|Group|Hit Δ|Positive Δ|Net/fill Δ|Net/original Δ')
for r in intervals:
    if r['months']<2: continue
    paired.append('|'.join([r['period'],r['side'],r['arm']]+[
        fmt(r[k])+' ['+fmt(r[k+'_lo'])+', '+fmt(r[k+'_hi'])+']' for k in fields]))
(out/'tables.md').write_text('## Results by signal period\n\n'+'\n'.join(panel)+'\n\n## Differences from baseline in pp with 95% paired intervals\n\n'+'\n'.join(paired)+'\n')

