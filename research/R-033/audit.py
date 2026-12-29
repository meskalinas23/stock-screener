"""R-033. Pass the frozen R-013 evidence directory. Python 3.12 standard library."""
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

def replay(bars,sign,entry,target,stop,activate=None):
    assert entry>0 and math.isfinite(stop) and stop>0
    for day,(o,h,l,c) in enumerate(bars,1):
        if day==activate: stop=entry*(1+sign*.001)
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

EPS=1e-9
def outcome(n): return 'P' if n>EPS else 'N' if n< -EPS else 'F'
flags=['cross_be','close_adverse','open_beyond','old_touch','target_touch','triple','any_ambiguity']
hist=Path(sys.argv[2])
for line in (out/'historical.sha256').read_text().splitlines():
    h,file=line.split()
    assert digest(hist/file)==h,file

def schedule(j,label,fixed=False):
    with (hist/(label+'_open.csv')).open() as f:
        old=list(csv.DictReader(f))
    lookup={(r['ticker'],r['signal'],r['side']):r for r in old}
    assert len(lookup)==len(old)==len(keyed(current,j))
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
        row=dict(ticker=t,signal=d,side=side,auction=o,quote=entry,target=target,through=dates[i+20])
        archive=lookup[t,d,side]
        assert archive['entry_day']==o and filled==(archive['half_status']!='S')
        old_e,old_t=map(float,(archive['entry_quote'],archive['sma20']))
        if filled: assert float(archive['halfway'])==old_e+.5*(old_t-old_e)
        row.update(old_entry=old_e,old_sma=old_t,old_half=archive['halfway'],
            old_status=archive['half_status'],old_exit=archive['half_exit'],
            old_price=archive['half_price'],old_net=float(archive['half_net']))
        if not filled:
            row.update(base_status='S',test_status='S',base_exit='',test_exit='',base_net=0,test_net=0,migration='SS',delta=0)
            rows.append(row)
            continue
        s=sign
        if fixed:
            row.update(base_status=status,base_exit=ex,base_kind=status)
            for field in ('day','price','gap','both','net','gap_extra'):
                row['base_'+field]=v[field]
            rows.append(row)
            continue
        target=entry+.5*(target-entry)
        row['halfway']=target
        assert s*(target-entry)>0
        v=replay(bars,s,entry,target,v['stop'])
        status,net=v['status'],v['net']
        row['drift']=net-row['old_net']
        threshold=Fraction(entry)*(20+s)/20
        be=entry*(1+s*.001)
        margins=[]
        first_day=None
        mismatches=0
        for day,(op,h,l,c) in enumerate(bars[:v['day']],1):
            fav,adv=(h,l) if s==1 else (l,h)
            margin=s*(Fraction(fav)-threshold)
            margins.append(margin)
            mismatches+=int((margin>=0)!=(s*(fav-entry*(1+s*.05))>=0))
            if margin>=0:
                first_day=day
                break
        # Cross-check by exact gross return instead of price threshold.
        independent=next((k for k,bar in enumerate(bars[:v['day']],1)
            if s*(Fraction(bar[1 if s==1 else 2])/Fraction(entry)-1)>=Fraction(1,20)),None)
        assert first_day==independent
        activation=first_day+1 if first_day and first_day<v['day'] else None
        row.update(initial=v['stop'],threshold=str(threshold),trigger_price=float(threshold),be=be,
            boundary=str(margins[-1] if first_day else max(margins)),float_mismatch=mismatches,
            trigger_day=first_day,trigger_date=dates[i+first_day] if first_day else '',
            active_day=activation,active_date=dates[i+activation] if activation else '',
            activated=int(bool(activation)))
        row.update(dict.fromkeys(flags,0))
        if first_day:
            old=s*(adv-v['stop'])<=0
            tgt=s*(fav-target)>=0
            cross=s*(adv-be)<=0
            row.update(trigger_open=op,trigger_high=h,trigger_low=l,trigger_close=c,
                cross_be=int(cross),close_adverse=int(s*(c-be)<0),
                open_beyond=int(s*(Fraction(op)-threshold)>0),old_touch=int(old),
                target_touch=int(tgt),triple=int(old and tgt),any_ambiguity=int(cross or old or tgt))
            assert bool(activation)==(not old and not tgt and first_day<20)
        row['crossed']=int(activation is not None and s*(target-be)<=0)
        row['equal']=int(activation is not None and target==be)
        u=replay(bars,s,entry,target,v['stop'],activation)
        # Independent first passage through the tighter stop before or on original exit.
        k=next((k for k in range(activation or 21,v['day']+1)
                if s*(bars[k-1][2 if s==1 else 1]-be)<=0),None)
        if k:
            assert (u['day'],u['status'],u['price'])==(k,'L',s*min(s*be,s*bars[k-1][0]))
        else: assert (u['status'],u['day'],u['price'])==(status,v['day'],v['price'])
        assert u['status']!='W' or (status=='W' and u['day']==v['day'] and u['price']==target)
        for arm,z in [('base',v),('test',u)]:
            for field in ('status','price','stop','day','gap','gap_extra','both','net'):
                row[arm+'_'+field]=z[field]
            row[arm+'_exit']=dates[i+z['day']]
            row[arm+'_open']=bars[z['day']-1][0]
            row[arm+'_kind']='B' if arm=='test' and k else z['status']
            row[arm+'_result']=outcome(z['net'])
        if k and u['gap']: assert u['price']==bars[k-1][0]
        if k and not u['gap']: assert abs(u['net'])<=EPS
        row.update(migration=status+u['status'],detail=status+row['test_kind'],
                   delta=u['net']-net,result_pair=outcome(net)+outcome(u['net']))
        rows.append(row)
    assert sum(r['base_status']!='S' for r in rows)==(3702 if j else 2447)
    for arm in (('base',) if fixed else ('base','test')):
        last={}
        for row in rows:
            t=row['ticker']
            ex=row[arm+'_exit']
            row[arm+'_overlap']=int(bool(ex) and row['auction']<=last.get(t,''))
            if ex: last[t]=max(last.get(t,''),ex)
    if fixed: return rows
    for k in range(0,len(rows),1100):
        write(f'{label}-{k//1100}.csv',rows[k:k+1100])
    return rows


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
    positive=sum(r[net]>EPS for r in x)
    negative=sum(r[net]< -EPS for r in x)
    def avg(test):
        v=[r[net] for r in x if test(r)]
        return mean(v) if v else None
    losses=sorted(-r[net] for r in x if r[net]< -EPS)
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
        positive_expiry=sum(r[status]=='E' and r[net]>EPS for r in x),
        negative_expiry=sum(r[status]=='E' and r[net]< -EPS for r in x),
        gaps=sum(r[arm+'_gap'] for r in x),ambiguous=sum(r[arm+'_both'] for r in x),
        negative_hits=sum(r[status]=='W' and r[net]< -EPS for r in x),
        zero_hits=sum(r[status]=='W' and abs(r[net])<=EPS for r in x),
        flat=n-positive-negative,flat_pct=div(100*(n-positive-negative),n),negative_pct=div(100*negative,n),
        initial=sum(r[arm+'_kind']=='L' for r in x),be_stop=sum(r[arm+'_kind']=='B' for r in x),
        initial_gap=sum(r[arm+'_kind']=='L' and r[arm+'_gap'] for r in x),
        be_gap=sum(r[arm+'_kind']=='B' and r[arm+'_gap'] for r in x),
        be_gap_loss=sum(r[arm+'_kind']=='B' and r[arm+'_gap'] and r[net]< -EPS for r in x),
        avg_initial=avg(lambda r:r[arm+'_kind']=='L'),avg_be=avg(lambda r:r[arm+'_kind']=='B'),
        avg_be_gap=avg(lambda r:r[arm+'_kind']=='B' and r[arm+'_gap']),
        avg_expiry=avg(lambda r:r[status]=='E'),
        worst_expiry=min((r[net] for r in x if r[status]=='E'),default=None),
        worst_gap_extra=max((r[arm+'_gap_extra'] for r in x),default=None),
        worst_net=min((r[net] for r in x),default=None),
        loss_p95=losses[int(.95*(len(losses)-1))] if losses else None,
        loss_p99=losses[int(.99*(len(losses)-1))] if losses else None,
        target_fill=div(100*w,n),target_eligible=100*w/len(group),decided=div(100*w,w+l),
        positive=positive,negative=negative,positive_pct=div(100*positive,n),
        avg_target=avg(lambda r:r[status]=='W'),avg_stop=avg(lambda r:r[status]=='L'),
        avg_positive=avg(lambda r:r[net]>EPS),avg_negative=avg(lambda r:r[net]< -EPS),
        mean_fill=div(total,n),mean_eligible=total/len(group),net_sum=total,months=m,
        empty_months=m-len({r['signal'][:7] for r in x}),per_month=n/m,
        mean_bars=div(sum(ix[r[ex]]-ix[r['signal']] for r in x),n),
        overlap=sum(r[arm+'_overlap'] for r in x),peak_slots=peak,
        dd_signal=dd(x,arm,'signal'),dd_exit=dd(x,arm,ex))

def bootstrap(group,start,m):
    blocks=[[0]*11 for _ in range(m)]
    for r in group:
        v=blocks[month(r['signal'])-month(start)]
        v[0]+=1
        for arm,k in [('base',1),('test',6)]:
            if r[arm+'_status']=='S': continue
            v[k]+=1
            v[k+1]+=r[arm+'_status']=='W'
            v[k+2]+=r[arm+'_net']>EPS
            v[k+4]+=r[arm+'_net']< -EPS
            v[k+3]+=r[arm+'_net']
    rng=random.Random(10033)
    draws=[[] for _ in range(6)]
    for _ in range(12000):
        n,a,w,p,x,l,b,z,q,y,h=map(sum,zip(*rng.choices(blocks,k=m)))
        if b:
            draws[0].append(100*(z/b-w/a))
            draws[1].append(100*(q/b-p/a))
            draws[2].append(y/b-x/a)
            draws[4].append(100*((p+l)/a-(q+h)/b))
            draws[5].append(100*(h/b-l/a))
        if n: draws[3].append((y-x)/n)
    result={}
    for name,values in zip(('target_fill','positive_pct','mean_fill','mean_eligible','flat_pct','negative_pct'),draws):
        values.sort()
        n=len(values)
        result[name+'_n']=n
        result[name+'_lo']=values[int(n*.025)] if n else None
        result[name+'_hi']=values[int(n*.975)-1] if n else None
    return result

full=schedule(1,'full',True)
reset=schedule(0,'reset',True)
with (prior/'metrics.csv').open() as f:
    ref={(r['period'],r['side']):r for r in csv.DictReader(f) if r['arm']=='base'}
for period,rows,start,end in panels():
    for side in ('Both','LONG','SHORT'):
        group=[r for r in rows if side=='Both' or side==r['side']]
        if not group: continue
        expected=ref.pop((period,side))
        got=measure(group,'base',month(end)-month(start)+1)
        for key,value in expected.items():
            if key in ('period','arm','side'): continue
            assert (got[key] is None and not value) or (value and abs(float(value)-got[key])<1e-8),(period,side,key,value,got[key])
assert not ref
print('Fixed control reconciled')
full=schedule(1,'full')
reset=schedule(0,'reset')
with (hist/'metrics.csv').open() as f:
    historical={(r['period'],r['side']):r for r in csv.DictReader(f) if r['arm']=='Half' and r['entry']=='Open'}
drift=[]
migrations=[]
timing=[]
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
        active=[r for r in x if r['activated']]
        stat=dict(**key,fills=len(x),trigger=sum(bool(r['trigger_day']) for r in x),
            activated=len(active),not_activated=len(x)-len(active),
            float_mismatch=sum(r['float_mismatch'] for r in x),
            saved_to_flat=sum(r['result_pair']=='NF' for r in x),
            positive_to_flat=sum(r['result_pair']=='PF' for r in x),
            positive_to_loss=sum(r['result_pair']=='PN' for r in x),
            changed=sum(abs(r['delta'])>EPS for r in x))
        for prefix,subset in [('',x),('survived_',active)]:
            for f in flags: stat[prefix+f]=sum(r[f] for r in subset)
        for day in range(1,21):
            z=[r for r in x if r['trigger_day']==day]
            timing.append(dict(**key,day=day,first_touch=len(z),survived=sum(r['activated'] for r in z),
                crossed=sum(r['cross_be'] for r in z),survived_cross=sum(r['activated']*r['cross_be'] for r in z)))
        for field in ('migration','detail','result_pair'):
            for pair in sorted(set(r[field] for r in x)):
                z=[r for r in x if r[field]==pair]
                migrations.append(dict(**key,classification=field,pair=pair,count=len(z),
                    original=sum(r['base_net'] for r in z),candidate=sum(r['test_net'] for r in z),
                    delta=sum(r['delta'] for r in z),per_eligible=sum(r['delta'] for r in z)/len(group)))
        stat.update(crossed=sum(r['crossed'] for r in x),equal=sum(r['equal'] for r in x))
        blocks.append(stat)
        arms=['base','test']
        a,b=[measure(group,arm,m) for arm in arms]
        for arm,v in zip(arms,[a,b]):
            metrics.append(dict(**key,arm=arm,**v))
        old=historical.pop((period,side))
        assert int(old['eligible'])==len(group) and int(old['fills'])==len(x)
        assert all(int(old[z])==sum(r['old_status']==z for r in x) for z in 'WLE')
        assert abs(float(old['net_sum'])-math.fsum(r['old_net'] for r in x))<1e-6
        audit=dict(**key,n=len(x),entry_changed=sum(r['old_entry']!=r['quote'] for r in x),
            half_changed=sum(float(r['old_half'])!=r['halfway'] for r in x),
            status_changed=sum(r['old_status']!=r['base_status'] for r in x),
            date_changed=sum(r['old_exit']!=r['base_exit'] for r in x),
            net_changed=sum(abs(r['drift'])>EPS for r in x),
            max_abs_net=max((abs(r['drift']) for r in x),default=None))
        for field in ('W','L','E','target_fill','positive_pct','mean_fill','mean_eligible','dd_signal','dd_exit','mean_bars'):
            audit['old_'+field]=old[field]
            audit['new_'+field]=a[field]
        drift.append(audit)
        assert a['fills']==b['fills']==len(x)
        assert abs(b['net_sum']-a['net_sum']-sum(r['delta'] for r in x))<1e-8
        delta={k:b[k]-a[k] if a[k]!=None and b[k]!=None else None for k in
            ('target_fill','positive_pct','flat_pct','negative_pct','avg_negative','target_eligible','mean_fill','mean_eligible','dd_signal','dd_exit','per_month')}
        for k in ('dd_signal','dd_exit','per_month'):
            delta[k+'_relative']=div(100*delta[k],a[k])
        delta['warning']=any(b[k]>1.10*a[k]+1e-10 for k in ('dd_signal','dd_exit'))
        diff.append(dict(**key,**delta))
        if m>1:
            intervals.append(dict(**key,months=m,**bootstrap(group,start,m)))
assert not historical
for name,records in [('drift',drift),('timing',timing),('migrations',migrations),('metrics',metrics),('distribution',blocks),('changes',diff),('intervals',intervals)]:
    write(name+'.csv',[{k:round(v,8) if isinstance(v,float) else v for k,v in row.items()} for row in records])

def table(labels):
    return [labels,'|'.join(['---']*len(labels.split('|')))]
def fmt(v):
    return '—' if v is None else f'{v:.3f}' if isinstance(v,float) else str(v)
panel=table('Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %')
paired=table('Period|Side|Months|Target/fill Δ|Positive Δ|Flat Δ|Negative Δ|Mean/fill Δ|Mean/eligible Δ')
for i,d in enumerate(diff):
    a,b=metrics[2*i:2*i+2]
    key=[d['period'],d['side']]
    panel.append('|'.join(key+[str(a['eligible'])]+[fmt(a[k])+' → '+fmt(b[k]) for k in
        ('fills','target_fill','positive_pct','mean_fill','mean_eligible','dd_signal','dd_exit')]))
    if key[0] not in ('Full','Earlier','Recent','Reset','Development','Validation'): continue
    ci=next(r for r in intervals if [r['period'],r['side']]==key)
    paired.append('|'.join(key+[str(ci['months'])]+[fmt(d[k])+' ['+fmt(ci[k+'_lo'])+', '+fmt(ci[k+'_hi'])+']'
        for k in ('target_fill','positive_pct','flat_pct','negative_pct','mean_fill','mean_eligible')]))
(out/'tables.md').write_text('## Halfway control → next-session breakeven\n\n'+'\n'.join(panel)+'\n\n## next-session breakeven minus halfway control, percentage points with 95% paired intervals\n\n'+'\n'.join(paired)+'\n')

