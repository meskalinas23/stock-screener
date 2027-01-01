"""R-038. Pass the frozen R-013 evidence directory. Python 3.12 standard library."""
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

def eligibility(t,i,s):
    bars=prices[t]
    candidates=[]
    evidence={}
    differences=ties=0
    for k in range(i-14,i):
        if k not in bars or k-1 not in bars:
            raise ValueError(('missing gap input',t,dates[k-1],dates[k]))
        c,o=bars[k-1][3],bars[k][0]
        if not all(v>0 and math.isfinite(v) for v in (c,o)):
            raise ValueError(('invalid gap input',t,dates[k],c,o))
        C,O=Fraction(c),Fraction(o)
        margin=20*s*(O-C)+C
        ratio=s*(O-C)/C
        candidates.append((ratio,k,margin))
        ties+=margin==0
        differences+=((s*(o-c)/c>-.05)!=(margin>0))
        evidence[f'date_lag{i-k}']=dates[k]
        evidence[f'gap_pct_lag{i-k}']=float(100*ratio)
    worst,k,margin=min(candidates)
    near=min(candidates,key=lambda p:abs(p[0]+Fraction(1,20)))
    passed=all(m>0 for _,_,m in candidates)
    return dict(prior_close_date=dates[i-15],first_open=i-14,last_open=i-1,
        worst_date=dates[k],worst_pct=float(100*worst),worst_exact=str(worst),
        signed_diff=float(margin),exact_margin=str(margin),
        signed_pct=float(100*worst+5),nearest_open=dates[near[1]],
        nearest_margin_pp=str(100*near[0]+5),tie=int(worst==Fraction(-1,20)),
        tied_pairs=ties,float_mismatch=differences,passed=int(passed),
        float_mask_diff=int(passed!=all(s*(bars[j][0]-bars[j-1][3])/bars[j-1][3]>-.05
                                       for j in range(i-14,i))),
        mask_reason='pass' if passed else 'tie' if margin==0 else 'adverse',**evidence)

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
        mask=eligibility(t,i,sign)
        assert price[i][3]==close
        mask['signal_close']=close
        mask['target_error']=math.fsum(price[k][3] for k in range(i-19,i+1))/20-target
        passed=bool(mask['passed'])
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
        keep=filled and passed
        rows.append(dict(ticker=t,signal=d,side=side,**mask,auction=o,quote=entry,
            target=target,stop=original['base_stop'],exit_price=original['base_price'],
            gap_extra=v['gap_extra'] if filled else 0,gap=v['gap'] if filled else 0,both=v['both'] if filled else 0,
            base_status=status,base_exit=ex,base_net=net,
            reason='original_skip' if not filled else 'accepted' if keep else 'blocked',
            keep=int(keep),filtered_status=status if keep else 'S',filtered_exit=ex if keep else '',filtered_net=net if keep else 0))
    print(label,'max SMA20 error',max(abs(r['target_error']) for r in rows),'float discrepancies',sum(r['float_mismatch'] for r in rows))
    for field in ('signed_diff','signed_pct'):
        nearest=min((r for r in rows if r[field]),key=lambda r:abs(r[field]))
        print(label,field,nearest['ticker'],nearest['signal'],nearest[field])
    assert sum(r['base_status']!='S' for r in rows)==(3702 if j else 2447)
    for arm in ('base','filtered'):
        last={}
        for row in rows:
            t=row['ticker']
            ex=row[arm+'_exit']
            row[arm+'_overlap']=int(bool(ex) and row['auction']<=last.get(t,''))
            if ex: last[t]=max(last.get(t,''),ex)
    # Recheck using open/previous close with exact directional ratio cutoffs.
    for r in rows:
        bars=prices[r['ticker']]
        ratios=[Fraction(bars[j][0])/Fraction(bars[j-1][3]) for j in range(ix[r['signal']]-14,ix[r['signal']])]
        long=r['side']=='LONG'
        check=min(ratios)>Fraction(19,20) if long else max(ratios)<Fraction(21,20)
        assert check==r['passed']
        assert Fraction(r['worst_exact'])==(min(ratios)-1 if long else 1-max(ratios))
    last={}
    for r in rows:
        t=r['ticker']
        blocked=r['reason']=='blocked'
        r['blocked_overlap']=int(blocked and r['auction']<=last.get(t,''))
        if blocked: last[t]=max(last.get(t,''),r['base_exit'])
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
        for arm,k in [('base',1),('filtered',5)]:
            if r[arm+'_status']=='S': continue
            v[k]+=1
            v[k+1]+=r[arm+'_status']=='W'
            v[k+2]+=r[arm+'_net']>0
            v[k+3]+=r[arm+'_net']
    rng=random.Random(10038)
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


        stat=dict(**key,eligible=len(group),passed=sum(r['passed'] for r in group),
            failed=sum(not r['passed'] for r in group),ties=sum(r['tie'] for r in group),
            pair_ties=sum(r['tied_pairs'] for r in group),
            mask_disagreements=sum(r['float_mask_diff'] for r in group),
            float_mismatches=sum(r['float_mismatch'] for r in group),missing=0,invalid=0,existing_skips=sum(r['base_status']=='S' for r in group),
            blocked=sum(r['reason']=='blocked' for r in group),
            retained=len([r for r in group if r['keep']]))
        for reason in ('tie','adverse'):
            stat['fail_'+reason]=sum(r['mask_reason']==reason for r in group)
        assert stat['failed']==sum(v for k,v in stat.items() if k.startswith('fail_'))
        for field in ('signed_diff','signed_pct'):
            stat[field+'_nearest_nonzero']=min((abs(r[field]) for r in group if r[field]),default=None)
        blocks.append(stat)
        arms=['base','filtered','blocked']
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
(out/'tables.md').write_text('## Original open → prior adverse gap filter\n\n'+'\n'.join(panel)+'\n\n## prior adverse gap filter minus original, percentage points with 95% paired intervals\n\n'+'\n'.join(paired)+'\n')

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
