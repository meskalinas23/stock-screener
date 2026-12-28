"""R-013. Pass R-010 payload.txt. Python 3.12, standard library only."""
import base64,csv,hashlib,json,math,random,sys,zlib,struct
from collections import Counter,defaultdict
from pathlib import Path
from statistics import mean
if not __debug__: raise RuntimeError('Run with assertions enabled')

out=Path(__file__).resolve().parent
prior=Path(sys.argv[1])
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
assert digest(prior)=='ffd5540ee2d9e44171171d6ef5972990bf240fa54269b8d270fc653d61efc3c5'
assert digest(out/'frozen.json')=='233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb'
frozen=json.loads((out/'frozen.json').read_text())
dates=frozen['sessions']
ix={x:i for i,x in enumerate(dates)}
assert len(ix)==1520 and dates==sorted(ix) and dates[-1]=='2026-12-18'

def decode(lines,name,archive=False):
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
    if archive and name=='rows': assert h=='87f0bc57b0554e3736261741999458086f7193490b8d5d69f715d03a3bdbbf9d'
    obj=json.loads(raw)
    assert len(obj)==int(n)
    return obj

def write(name,records):
    with (out/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in records for k in r)),lineterminator='\n')
        w.writeheader()
        w.writerows(records)


old=prior.read_text().splitlines()
new=(out/'payload.txt').read_text().splitlines()
for file in sorted(out.glob('windows-*.txt')):
    new.extend(file.read_text().splitlines())
assert decode(old,'sessions')==decode(new,'sessions')==dates
a,b=decode(old,'coverage'),decode(new,'coverage')
assert [x[0] for x in a]==[x[0] for x in b]==frozen['symbols']
assert len(b)==503 and all(n==len(dates)-ix[s] and end==dates[-1] and missing==ix[s] for t,n,s,end,missing,h in b)
write('manifest.csv',[dict(ticker=t,bars=n,first=s,last=end,missing=missing,sha256=h,prior_sha256=o[-1]) for (t,n,s,end,missing,h),o in zip(b,a)])
print('Changed input hashes',sum(x[-1]!=y[-1] for x,y in zip(a,b)),'coverage changes',sum(x[:-1]!=y[:-1] for x,y in zip(a,b)))
archive=decode(old,'rows',True)
current=decode(new,'rows')
counts=json.loads(next(x[7:] for x in new if x.startswith('COUNTS ')))
assert len(archive)==6149
assert all(len(r)==15 and r[0] in (0,1) for r in current)
def keyed(rows,j):
    result={tuple(r[1:4]):r for r in rows if r[0]==j}
    assert len(result)==sum(r[0]==j for r in rows)
    return result
drift=[]
for j in (0,1):
    x,y=keyed(archive,j),keyed(current,j)
    assert len(x)==(3703 if j else 2446) and sum(r[8]!='S' for r in x.values())==(3701 if j else 2446)
    c=counts[j]
    assert c['matched']==len(y)==c['passed']-c['split_purge']-c['end_purge']-c['unresolved']
    common=x.keys()&y.keys()
    print('schedule, shared, lost, new',j,len(common),len(x)-len(common),len(y)-len(common))
    for key in sorted(x.keys()|y.keys()):
        p,q=x.get(key),y.get(key)
        rec=dict(schedule=j,ticker=key[0],signal=key[1],side=key[2],state='new' if not p else 'lost' if not q else 'shared')
        if p and q:
            assert p[4]==q[4]
            for name,i,k in [('close',11,11),('open',12,12),('target',13,13)]:
                rec[name+'_change']=q[k]-p[i]
            for name,k in [('close',5),('open',8)]:
                rec[name+'_status_changed']=int(p[k]!=q[k])
                rec[name+'_exit_changed']=int(p[k+1]!=q[k+1])
                rec[name+'_net_change']=q[k+2]-p[k+2]
        drift.append(rec)
    for field in ('close_change','open_change','target_change','close_status_changed','close_exit_changed','close_net_change','open_status_changed','open_exit_changed','open_net_change'):
        z=[abs(r[field]) for r in drift if r['schedule']==j and r['state']=='shared']
        print(field,'nonzero/max/over .01',sum(v!=0 for v in z),max(z),sum(v>.01 for v in z))
write('drift.csv',drift)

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
        if not l<=c<=h: print('One ULP close discrepancy',t,dates[k],l,h,c)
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

def test_path():
    for sign in (1,-1):
        target=100+sign*10
        stop=100-sign*5
        def check(bars,status,price,day,gap=0,both=0):
            r=replay(bars,sign,100,target,stop)
            assert (r['status'],r['price'],r['day'],r['gap'],r['both'])==(status,price,day,gap,both)
            assert math.isclose(r['net'],sign*(price-100)-.1,abs_tol=1e-10)
        check([(100,112,88,100)],'L',stop,1,both=1)
        gap=100-8*sign
        check([(gap,gap+1,gap-1,gap)],'L',gap,1,gap=1)
        better=100+sign*12
        check([(better,better+1,better-1,better)],'W',target,1)
        check([(100,102,98,101)]*20,'E',101,20)
        check([(100,102,98,101)]*19+[(100,max(100,target),min(100,target),100)],'W',target,20)
test_path()

def parts(label,rows):
    for k in range(0,len(rows),1850):
        write(f'{label}-{k//1850}.csv',rows[k:k+1850])

def schedule(j,label):
    rows=[]
    ranges=[]
    for r in sorted(keyed(current,j).values(),key=lambda r:(r[4],r[1],r[3])):
        _,t,d,side,o,cs,ce,cn,status,ex,net,close,entry,target,total=r
        i=ix[d]
        assert side in ('LONG','SHORT') and i>=len(dates)-(1008 if j else 504)
        assert dates[i+1]==o and i+25<len(dates) and not d<'2026'<=dates[i+25]
        assert i-first[t]>=260
        p=prices[t]
        bars=[p[k] for k in range(i+1,i+21)]
        assert p[i][3]==close and bars[0][0]==entry
        assert math.isclose(math.fsum(p[k][3] for k in range(i-19,i+1))/20,target,rel_tol=1e-11)
        sign=1 if side=='LONG' else -1
        assert sign*(target-close)>=.1*close-1e-9
        sched=replay(bars,sign,close,target,close*(1-sign*.05))
        assert (sched['status'],dates[i+sched['day']],sched['net'])==(cs,ce,cn)
        tr=[]
        for k in range(i-13,i+1):
            _,high,low,_=p[k]
            prev=p[k-1][3]
            tr.append(max(high-low,abs(high-prev),abs(low-prev)))
        atr=math.fsum(tr)/14
        filled=sign*(target-entry)>0
        assert filled==(status!='S')
        key=dict(ticker=t,signal=d,side=side)
        ranges.append(dict(**key,prior=dates[i-14],start=dates[i-13],end=d,
                           **{f'tr{k+1}':v for k,v in enumerate(tr)},atr14=atr))
        row=dict(**key,auction=o,close=close,entry=entry,target=target,atr14=atr,through=dates[i+20])
        if filled and (not math.isfinite(atr) or atr<=0 or entry-sign*2*atr<=0):
            raise ValueError((key,entry,atr,entry-sign*2*atr))
        for arm,stop in [('base',entry*(1-sign*.05)),('atr',entry-sign*2*atr)]:
            if filled:
                v=replay(bars,sign,entry,target,stop)
                v['exit']=dates[i+v['day']]
            else:
                v=dict(status='S',exit='',net=0)
            if arm=='base': assert (v['status'],v['exit'],v['net'])==(status,ex,net)
            row.update({arm+'_'+k:x for k,x in v.items()})
        row['migration']=status+'-'+row['atr_status']
        row['delta']=row['atr_net']-net
        rows.append(row)
    parts(label+'-tr',ranges)
    for arm in ('base','atr'):
        last={}
        for row in rows:
            t=row['ticker']
            ex=row[arm+'_exit']
            row[arm+'_overlap']=int(bool(ex) and row['auction']<=last.get(t,''))
            if ex: last[t]=max(last.get(t,''),ex)
    parts(label,rows)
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
        worst_net=min((r[net] for r in x),default=None),
        gaps=sum(r[arm+'_gap'] for r in x),
        worst_gap_extra=max((r[arm+'_gap_extra'] for r in x),default=None),
        ambiguous=sum(r[arm+'_both'] for r in x),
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
        for arm,k in [('base',1),('atr',5)]:
            if r[arm+'_status']=='S': continue
            v[k]+=1
            v[k+1]+=r[arm+'_status']=='W'
            v[k+2]+=r[arm+'_net']>0
            v[k+3]+=r[arm+'_net']
    rng=random.Random(10013)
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
migrations=[]
diff=[]
intervals=[]
for period,rows,start,end in panels():
    m=month(end)-month(start)+1
    for side in ('Both','LONG','SHORT'):
        group=[r for r in rows if side=='Both' or side==r['side']]
        if not group: continue
        key=dict(period=period,side=side)

        arms=['base','atr']
        a,b=[measure(group,arm,m) for arm in arms]
        assert a['fills']==b['fills']
        for arm,v in zip(arms,[a,b]):
            metrics.append(dict(**key,arm=arm,**v))
            fills=[r for r in group if r[arm+'_status']!='S']
            stat=dict(**key,arm=arm,n=len(fills))
            if fills:
                for field in ('risk','reward_risk','net'):
                    xs=sorted(r[arm+'_'+field] for r in fills)
                    stat[field+'_mean']=mean(xs)
                    for q in (0,1,5,10,25,50,75,90,95,99,100):
                        stat[field+'_p'+str(q)]=xs[int((len(xs)-1)*q/100)]
                for name,sign in [('wider',1),('narrower',-1)]:
                    stat[name+'_pct']=100*sum(sign*(r[arm+'_distance']-r['base_distance'])>0 for r in fills)/len(fills)
            blocks.append(stat)
        for pair in sorted(set(r['migration'] for r in group)):
            subset=[r for r in group if r['migration']==pair]
            migrations.append(dict(**key,migration=pair,n=len(subset),
                base_sum=sum(r['base_net'] for r in subset),atr_sum=sum(r['atr_net'] for r in subset),
                contribution=sum(r['delta'] for r in subset)/len(group)))
        delta={k:b[k]-a[k] if a[k]!=None and b[k]!=None else None for k in
            ('target_fill','positive_pct','target_eligible','mean_fill','mean_eligible','dd_signal','dd_exit','per_month')}
        for k in ('dd_signal','dd_exit','per_month'):
            delta[k+'_relative']=div(100*delta[k],a[k])
        delta['warning']=any(b[k]>1.10*a[k]+1e-10 for k in ('dd_signal','dd_exit'))
        diff.append(dict(**key,**delta))
        if m>1:
            intervals.append(dict(**key,months=m,**bootstrap(group,start,m)))
for name,records in [('metrics',metrics),('migration',migrations),('distribution',blocks),('changes',diff),('intervals',intervals)]:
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
(out/'tables.md').write_text('## Fixed 5% → 2 × ATR14\n\n'+'\n'.join(panel)+'\n\n## ATR minus original, percentage points with 95% paired intervals\n\n'+'\n'.join(paired)+'\n')
