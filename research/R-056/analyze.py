"""R-056. Offline decade replay from verified encoded snapshot. Python 3.12 standard library."""
if not __debug__:
    raise RuntimeError("Validation requires assertions")
import base64,csv,hashlib,json,math,random,sys,zlib,struct
from collections import Counter,defaultdict
from pathlib import Path
from statistics import mean

out=Path(__file__).resolve().parent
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
    obj=json.loads(raw)
    assert len(obj)==int(n)
    return obj

def write(name,records):
    with (out/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in records for k in r)),lineterminator='\n')
        w.writeheader()
        w.writerows(records)

from fractions import Fraction
parts=sorted(out.glob('snapshot-*.txt'))
assert parts,'Missing historical acquisition'
lines=''.join(p.read_text() for p in parts).splitlines()
dates=decode(lines,'sessions')
ix={d:i for i,d in enumerate(dates)}
assert dates==sorted(ix) and dates[512]=='2012-12-13' and dates[-1]=='2022-12-12'
coverage=decode(lines,'coverage')
assert [r[0] for r in coverage]==json.loads((Path(sys.argv[1])/'frozen.json').read_text())['symbols']
counts=decode(lines,'counts')
windows=decode(lines,'windows')
current=decode(lines,'rows')
print(decode(lines,'versions'),len(dates),counts)
byyear=[]
for t,attempts,n,missing,h in coverage:
    observed=set(dates)-set(missing) if n else set()
    assert len(observed)==n
    start=min(observed,default=None)
    for y in sorted({d[:4] for d in dates}):
        sessions=[d for d in dates if d[:4]==y]
        byyear.append(dict(ticker=t,year=y,attempts=attempts,first=start,hash=h,
          expected=len(sessions),observed=len(observed.intersection(sessions)),
          leading=sum(d<start for d in sessions) if start else None,
          missing_after_start=sum(d>=start and d not in observed for d in sessions) if start else None))
write('coverage.csv',byyear)
annual=[]
for year in sorted({r['year'] for r in byyear}):
    sample=[r for r in byyear if r['year']==year]
    annual.append(dict(year=year,stocks=sum(r['observed']>0 for r in sample),
        unknown=sum(not r['first'] for r in sample),expected=sum(r['expected'] for r in sample),
        valid=sum(r['observed'] for r in sample),leading=sum(r['leading'] or 0 for r in sample),
        missing=sum(r['missing_after_start'] or 0 for r in sample)))
write('annual.csv',annual)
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

split=ix['2017-12-13']
spans=[('Decade',512,len(dates)),('Early',512,split),('Late',split,len(dates))]
def schedule(j,label,left,right):
    rows=[]
    source=[r for r in current if r[0]==j]
    assert len(source)==counts[j].get('matched',0)-counts[j].get('incomplete_window',0)
    assert len(source)==len({(r[1],r[2]) for r in source})
    occupied={}
    for r in sorted(source,key=lambda r:(r[4],r[1],r[3])):
        _,t,d,side,o,cs,ce,cn,status,ex,net,close,entry,target,total=r
        i=ix[d]
        assert left<=i and i+25<right and dates[i+1]==o
        price=dict(enumerate(windows[t+'_'+d],i-19))
        assert len(price)==40 and all(math.isfinite(p) and p>0 for bar in price.values() for p in bar)
        assert i>occupied.get(t,-1)
        occupied[t]=ix[ce]
        sign=1 if side=='LONG' else -1
        assert price[i][3]==close
        column=2 if sign==1 else 1
        points={k:price[k][column] for k in range(i-19,i+1)}
        level=(min if sign==1 else max)(points[k] for k in range(i-19,i))
        touches=[k for k,p in points.items() if abs(p-level)<=.01*level]
        prior_hits=[k for k in touches if k<i]
        pair=next(((a,b) for a in prior_hits for b in prior_hits if b-a>=3),())
        reclaim=sign*(close-level)>0
        keep=bool(pair and i in touches and reclaim)
        # Independent exact inclusive band and earliest feasible second index.
        exact=[k for k,p in points.items() if abs(Fraction(p)-Fraction(level))*100<=Fraction(level)]
        assert exact==touches, (t,d,exact,touches)
        earlier=exact[:-1] if i in exact else exact
        assert keep==bool(earlier and earlier[-1]-earlier[0]>=3 and i in exact and reclaim)
        if pair: assert pair==(earlier[0],min(k for k in earlier if k>=earlier[0]+3))
        assert sign*(target-close)>=.1*close-1e-9
        assert math.isclose(math.fsum(price[k][3] for k in range(i-19,i+1))/20,target,rel_tol=1e-11)
        bars=[price[k] for k in range(i+1,i+21)]
        anchor=replay(bars,sign,close,target,close*(1-sign*.05))
        assert (anchor['status'],dates[i+anchor['day']],anchor['net'])==(cs,ce,cn)
        assert entry==bars[0][0]
        filled=status!='S'
        assert filled==(sign*(target-entry)>0)
        if filled:
            v=replay(bars,sign,entry,target,entry*(1-sign*.05))
            assert (v['status'],dates[i+v['day']],v['net'])==(status,ex,net)
        else: assert not ex and net==0
        row=dict(ticker=t,signal=d,side=side,signal_ix=i,start=dates[i-19],end=dates[i-1],
            level=level,prior_extremes=' '.join(str(points[k]) for k in range(i-19,i)),
            prior_touch_indices=' '.join(map(str,prior_hits)),touch_count=len(prior_hits),
            pair_indices=' '.join(map(str,pair)),pair_dates=' '.join(dates[k] for k in pair),
            signal_extreme=points[i],signal_touch=i in touches,close=close,reclaim=reclaim,
            cohort='retained' if keep else 'excluded',auction=o,open_quote=entry,target=target,
            base_status=status,base_exit=ex or '',base_net=net,retained_net=net if keep else 0)
        if filled:
            row['entry']=entry
            row['base_reward_pct']=100*sign*(target-entry)/entry
            for k in ('stop','price','day','gap','gap_extra','both','reward_risk'):
                row['base_'+k]=v[k]
        rows.append(row)
    for cohort in ('base','retained','excluded'):
        last={}
        for row in rows:
            if cohort!='base' and row['cohort']!=cohort: continue
            t,ex=row['ticker'],row['base_exit']
            row[cohort+'_overlap']=int(bool(ex) and row['auction']<=last.get(t,''))
            if ex: last[t]=max(last.get(t,''),ex)
    return rows

def panels():
    for j,(label,left,right) in enumerate(spans):
        rows=schedule(j,label,left,right)
        print(label,len(rows),sum(r['cohort']=='retained' for r in rows))
        for k in range(0,len(rows),1200):
            write(f'{label}-{k//1200:02}.csv',rows[k:k+1200])
        if not j:
            sensitivity=[]
            for start in range(left,right,63):
                end=min(start+63,right)
                group=[r for r in rows if not start<=r['signal_ix']<end]
                sub=[r for r in group if r['cohort']=='retained']
                n,a,w,p,x=summary(group)
                _,b,z,q,y=summary(sub)
                sensitivity.append(dict(start=dates[start],end=dates[end-1],sessions=end-start,
                  removed=len(rows)-n,eligible=n,base_fills=a,retained=b,
                  hit=100*(z/b-w/a) if b else None,positive=100*(q/b-p/a) if b else None,
                  net_fill=y/b-x/a if b else None,net_original=div(y-x,n)))
            write('omit63.csv',sensitivity)
        yield label,rows,dates[left][:7],dates[right-1][:7]
        for year in sorted({d[:4] for d in dates[left:right]}):
            days=[d for d in dates[left:right] if d.startswith(year)]
            yield label+year,[r for r in rows if r['signal'].startswith(year)],days[0][:7],days[-1][:7]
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

def bootstrap(blocks):
    rng=random.Random(10056)
    draws=[[] for _ in range(4)]
    for _ in range(12000):
        n,a,w,p,x,_,b,z,q,y=map(sum,zip(*rng.choices(blocks,k=len(blocks))))
        if b:
            draws[0].append(100*(z/b-w/a))
            draws[1].append(100*(q/b-p/a))
            draws[2].append(y/b-x/a)
        if n: draws[3].append((y-x)/n)
    result={}
    for name,values in zip(fields,draws):
        values.sort()
        n=len(values)
        result[name+'_n']=n
        result[name+'_lo']=values[int(n*.025)] if n else None
        result[name+'_hi']=values[int(n*.975)-1] if n else None
    return result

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
        blocks=defaultdict(list)
        stats={}
        for arm,sample in groups.items():
            stats[arm]=measure(sample,arm,m,len(group))
            metrics.append(dict(**key,arm=arm,**stats[arm]))
            for idx in range(month(start),month(end)+1):
                ym=f'{idx//12:04}-{idx%12+1:02}'
                subset=[r for r in sample if r['signal'][:7]==ym]
                item=summary(subset)
                blocks[arm].append(item)
                monthly.append(dict(**key,arm=arm,month=ym,eligible=item[0],fills=item[1],hits=item[2],
                    positive=item[3],net_sum=item[4],share_pct=div(100*item[1],stats[arm]['fills'])))
        base=stats['base']
        for k in ('eligible','fills','skips','W','L','E','positive','net_sum'):
            assert math.isclose(base[k],stats['retained'][k]+stats['excluded'][k],abs_tol=1e-9)
        for arm in ('retained','excluded'):
            test=stats[arm]
            delta={k:test[k]-base[k] if test[k]!=None and base[k]!=None else None for k in fields}
            for k in ('dd_signal','dd_exit','loss_p95','loss_p99'):
                delta[k+'_relative']=div(100*(test[k]-base[k]),base[k]) if base[k] and test[k] is not None else None
            ci=bootstrap([x+y for x,y in zip(blocks['base'],blocks[arm])]) if m>1 and group else {}
            intervals.append(dict(**key,arm=arm,months=m,**delta,**ci))
for name,records in [('metrics',metrics),('monthly',monthly),('intervals',intervals)]:
    write(name+'.csv',[{k:round(v,8) if isinstance(v,float) else v for k,v in row.items()} for row in records])

def table(labels):
    return [labels,'|'.join(['---']*len(labels.split('|')))]
def fmt(v):
    return '—' if v is None else f'{v:.3f}' if isinstance(v,float) else str(v)

panel=table('Period|Side|Group|Keys|Fills|Active months|Target %|Positive %|Net/fill %|Net/original %|Signal DD %|Exit DD %')
for r in metrics:
    panel.append('|'.join(fmt(r[k]) for k in ('period','side','arm','eligible','fills','active_months',*fields,'dd_signal','dd_exit')))
paired=table('Period|Side|Group|Hit Δ|Positive Δ|Net/fill Δ|Net/original Δ')
for r in intervals:
    if not 'target_fill_lo' in r: continue
    paired.append('|'.join([r['period'],r['side'],r['arm']]+[
        fmt(r[k])+' ['+fmt(r[k+'_lo'])+', '+fmt(r[k+'_hi'])+']' for k in fields]))
(out/'tables.md').write_text('## Results by signal period\n\n'+'\n'.join(panel)+'\n\n## Differences from baseline in pp with 95% paired intervals\n\n'+'\n'.join(paired)+'\n')

