"""R-102. Ten-session intraday downside. Pass R-013, R-076, R-085 and R-101."""
from fractions import Fraction
import struct,base64,zlib
import csv,hashlib,json,math,sys
from datetime import date
from collections import Counter,defaultdict
from statistics import mean
from pathlib import Path
import numpy as np

if not __debug__: raise RuntimeError('Assertions required')
out=Path(__file__).resolve().parent
archive,ref,primary,night=map(Path,sys.argv[1:])
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def verify(root,manifest):
    for line in manifest.strip().splitlines():
        h,name=line.split()
        assert name==Path(name).name and digest(root/name)==h,name

verify(ref,"""23b292e37b51f18baafd80f19ad98c7a1681f152da590f5584c7835e2bed4036  audit.py
e480abe02abeb83bf5904dee9ea6bdc154489bc9f87f14d640b35246adc47fa1  inputs.sha256
15ebad0e9133337393be93f4b68770f15ba1f498b9823d46d324059eec23d83f  intervals.csv
3f784c4db757939d7bce03a916bb613ddb61769ba1a2fe6eddbe4dea5a2b7ffe  metrics.csv
99c5e2d42071e5eca58226a94f7390207a427b913755614104e61b3d496c3bb5  monthly.csv
05443f4bddb121421121acff18fd82583967fe2f28a1bb53a64786a6c4837117  costs.csv
ccb0d3b6c694b0a18d6d8cb0d537c59685eeb601c8f002225da4da8ba9348284  tables.md
e769cd469a0b19b8020f6e426eabad6297973d82402334887ffb7a5dd391f77e  local.sha256""")
verify(ref,(ref/'local.sha256').read_text())
verify(archive,(ref/'inputs.sha256').read_text())
dates=json.loads((archive/'frozen.json').read_text())['sessions']
ix={d:i for i,d in enumerate(dates)}
def read(path):
    with path.open() as f: return list(csv.DictReader(f))

def write(name,records):
    with (out/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in records for k in r)),lineterminator='\n')
        w.writeheader()
        w.writerows(records)


prior=archive
frozen=json.loads((prior/'frozen.json').read_text())
assert digest(out/'inputs.sha256')==digest(ref/'inputs.sha256')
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

def replay(bars,sign,entry,target,stop,limit):
    assert entry>0 and math.isfinite(stop) and stop>0
    for day,(o,h,l,c) in enumerate(bars,1):
        hit=l<=stop if sign==1 else h>=stop
        win=h>=target if sign==1 else l<=target
        gap=sign*(o-stop)<0
        if hit: status,price='L',o if gap else stop
        elif win: status,price='W',target
        elif day==limit: status,price='E',c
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


verify(primary,"""a7a4a8fdf5714f730315c474070c0f0b4ec87f2e5c88b6fe25113a0d85766326  audit.py
e480abe02abeb83bf5904dee9ea6bdc154489bc9f87f14d640b35246adc47fa1  inputs.sha256
711eee573c007b71e7d80d4937c5550a73a4c00472d79c759de1277c94bfd7de  intervals.csv
ed949333df2ec0821e1e899b0cfed069bb20b51c0f47387683da41a6ae3d036a  local.sha256
c8959c0c32b6926683d29bcf5a0b7d0a7890de0800bbc9e9e6dcfa929cc524b7  metrics.csv
54219bcbd62e08e5e1ba262e71db2730acc1dc93d1483d23727a59715513b7fb  changes.csv
33b0ccf3cb33c2f730a7428c97d0829132615d4ae3e6115ef884ea8d43071bfa  monthly.csv
5b18d7f58bdd27056d0addf5e49263edee4f480400b1bee3788b14917ef42093  tables.md
4851bfa2ff15779d02e5006acf4e8a87144dca23b97f520ee14713ca1ebdd519  daily.csv
370b504cbb1b9feb284100372c566da79baafb06e87be611a596cc334d62d796  attribution.csv""")
verify(primary,(primary/'local.sha256').read_text())

verify(night,"""72424856076fb315d61a9fef50312db523fdb4798cbbb5acff45afc798d93e52  audit.py
e480abe02abeb83bf5904dee9ea6bdc154489bc9f87f14d640b35246adc47fa1  inputs.sha256
3238658549e0cf0f71d7480cb4bfb5dd0b788ac54add4aefe6ff2892c2484e0c  intervals.csv
cc1e2829d7704992054c3ea979e54d535d7982721b1f6ff8a3ea1aea5852eeac  local.sha256
540f501c0dafc0397a1d9d5ed2759716b7fa26eb3298fb38058670218d726226  metrics.csv
11d6a5e4638d9a8a6abde98b3561ddc8acc4a01cecda3a6e1e3af3f4fcaabc1f  changes.csv
368ea5e958a6d4aedea51996f59ed5a76b71228a849559693d21f82ce0b801c8  monthly.csv
e386fc35722fff56265cabc9639ba4fda5fdf193f78bcb24356824d35d85a8de  daily.csv
96ed27603ce23bc511ed36f77edb8ee7163673e83ae80e556dac8ff26eb5bb71  tables.md""")
verify(night,(night/'local.sha256').read_text())

def ranks_for(keys,window_type):
    groups=defaultdict(list)
    for t,d,side in keys:
        if side!='LONG': continue
        if ix[d] not in prices[t]: raise ValueError((t,d))
        _,h,l,c=prices[t][ix[d]]
        assert 0<l<=c<=h and math.isfinite(h)
        target=keys[t,d,side][13]
        assert math.isfinite(target) and target>c>0
        if window_type=='intraday':
            end=ix[d]
            downside=Fraction(0)
            for i in range(end-9,end+1):
                if i not in prices[t]: raise ValueError((t,d,i))
                opening,_,_,close=prices[t][i]
                assert opening>0 and close>0
                downside+=min(Fraction(close)/Fraction(opening)-1,0)**2
            score=downside/10
        elif window_type=='overnight':
            end=ix[d]
            window=range(end-10,end+1)
            missing=[j for j in window if j not in prices[t]]
            if missing: raise ValueError((t,d,'missing session indices',missing))
            downside=Fraction(0)
            for i in range(end-9,end+1):
                opening=prices[t][i][0]
                previous=prices[t][i-1][3]
                assert opening>0 and previous>0
                downside+=min(Fraction(opening)/Fraction(previous)-1,0)**2
            score=downside/10
        else:
            score=(Fraction(h)-Fraction(l))/Fraction(c)
        groups[d].append((score,t.encode('ascii')))
    ranking={}
    for d,g in groups.items():
        g.sort()
        n=len(g)
        limit=(n+1)//2
        freq=Counter(x for x,t in g)
        boundary=limit<n and g[limit-1][0]==g[limit][0]
        for j,(x,t) in enumerate(g,1):
            ranking[t.decode(),d]=dict(rank=j,n=n,ratio=str(x),tie=freq[x]>1,
                                      boundary=boundary,retained=j<=limit)
    return ranking

def replay_arm(label,count,window_type):
    source=keyed(current,int(label=='full'))
    ranking=ranks_for(source,window_type)
    audit=counts[int(label=='full')]
    assert audit['passed']==count+audit['split_purge']+audit['end_purge']+audit['unresolved']
    assert all(ix[d]+25<len(dates) and not d<'2026'<=dates[ix[d]+25] for t,d,side in source)
    rows=read(ref/(label+'-ledger.csv'))
    assert len(rows)==len(source)==count
    last={}
    assert [r['auction'] for r in rows]==sorted(r['auction'] for r in rows)
    for r in rows:
        t,d,side=[r[k] for k in ('ticker','signal','side')]
        target=source.pop((t,d,side))[13]
        i=ix[d]
        r.update(ranking.pop((t,d)) if side=='LONG' else dict(retained=True,tie=False,n=0,rank=0,ratio='',boundary=False))
        keep=r['retained']
        entry=float(r['entry'])
        short=side=='SHORT'
        sign=-1 if short else 1
        bars=[prices[t][j] for j in range(i+1,i+21)]
        assert bars[0][0]==entry and r['auction']==dates[i+1]
        cover=short and target<.95*entry
        level=.95*entry if cover else target
        for k,v in list(r.items()):
            if k.startswith('carry_'):
                if k not in ('carry_status','carry_exit'):
                    v=float(v) if v else None
                    if k in ('carry_gap','carry_overlap','carry_both','carry_entry_touch') and v is not None:
                        v=int(v)
                r[k]=r[k.replace('carry_','filtered_')]=v
        r.update(filtered_days=0,filtered_debit=0.,filtered_price='',sma20=target)
        if r['carry_status']=='S':
            assert sign*(target-entry)<=0 and r['carry_net']==0
            continue
        assert sign*(target-entry)>0
        v=replay(bars,sign,entry,level,entry*(1-sign*.05),20)
        status='C' if cover and v['status']=='W' else v['status']
        ex=dates[i+v['day']]
        nights=(date.fromisoformat(ex)-date.fromisoformat(r['auction'])).days if short else 0
        debit=3.*nights/360
        assert nights==int(r['short_days']) and ex==r['carry_exit'] and status==r['carry_status']
        assert math.isclose(v['price'],float(r['price'])) and abs(v['net']-debit-r['carry_net'])<1e-10
        assert (v['gap'],v['both'])==(r['carry_gap'],r['carry_both'])
        if keep:
            r.update(filtered_days=nights,filtered_debit=debit,filtered_price=r['price'],
                     filtered_overlap=int(r['auction']<=last.get(t,'')))
            last[t]=max(last.get(t,''),ex)
            assert all(r['filtered_'+k]==r['carry_'+k] for k in ('status','exit','net','gap','both'))
        else:
            assert not short
            for k in list(r):
                if k.startswith('filtered_'): r[k]=None
            r.update(filtered_status='S',filtered_exit='',filtered_net=0.,filtered_days=0,filtered_debit=0.,filtered_overlap=0)
    assert not source and not ranking
    return rows

def schedule(label,count):
    new=replay_arm(label,count,'intraday')
    rows=replay_arm(label,count,'overnight')
    old=replay_arm(label,count,'range')
    name=label+'-ledger.csv'
    write(name,old)
    assert digest(out/name)==digest(primary/name)
    for r,v in zip(rows,old,strict=True):
        assert all(r[k]==v[k] for k in ('ticker','signal','side','entry','sma20','n'))
        for k in list(r):
            if k.startswith('filtered_'):
                r[k.replace('filtered_','overnight_')]=r[k]
                r[k]=v[k]
                if r['side']=='SHORT': assert r[k]==r[k.replace('filtered_','overnight_')]
        for k in ('retained','tie','boundary','rank','ratio'):r['old_'+k]=v[k]
        r['bucket']={(True,True):'common',(True,False):'added',(False,True):'displaced',(False,False):'neither'}[r['retained'],v['retained']]
        if r['side']=='LONG' and r['carry_exit']:
            assert abs(100*(r['sma20']/float(r['entry'])-1)-r['carry_reward_pct'])<1e-9
    write(name,rows)
    assert digest(out/name)==digest(night/name)
    for r,v in zip(rows,new,strict=True):
        assert all(r[k]==v[k] for k in ('ticker','side','signal','sma20','entry','n'))
        for k in ('retained','rank','ratio','tie','boundary'):
            r['night_'+k]=r[k]
            r[k]=v[k]
        for k,x in v.items():
            if k.startswith('filtered_'):
                r[k.replace('filtered_','intraday_')]=x
                if r['side']=='SHORT': assert r[k]==x
        for prefix in ('old_','night_'):
            r[prefix+'bucket']={(True,True):'common',(True,False):'added',(False,True):'displaced',(False,False):'neither'}[r['retained'],r[prefix+'retained']]
        del r['bucket']
    write(name,rows)
    return rows

full=schedule('full',3704)
reset=schedule('reset',2447)
def panels():
    yield 'Full',full,'2022-12','2026-12'
    yield 'Earlier',[r for r in full if r['signal']<'2024-12-16'],'2022-12','2024-12'
    yield 'Recent',[r for r in full if r['signal']>='2024-12-16'],'2024-12','2026-12'
    yield 'Reset',reset,'2024-12','2026-12'
    yield 'Development',[r for r in reset if r['signal']<'2026'],'2024-12','2025-12'
    yield 'Validation',[r for r in reset if r['signal']>='2026'],'2026-01','2026-12'
def month(d): return 12*int(d[:4])+int(d[5:7])-1
def div(x,y): return x/y if y else None
def dd(rows,arm,day):
    daily=defaultdict(float)
    for r in rows:
        daily[r[day]]+=r[arm+'_net']*.01
    assert math.isclose(sum(daily.values()),sum(r[arm+'_net'] for r in rows)*.01,abs_tol=1e-9)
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
    c=sum(r[status]=='C' for r in x)
    assert w+l+e+c==n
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
    return dict(eligible=len(group),fills=n,skips=sum(r['carry_status']=='S' for r in group),
        rejected=sum(not r[{'overnight':'night_retained','filtered':'old_retained','intraday':'retained'}[arm]] and r['carry_status']!='S' for r in group) if arm!='carry' else 0,W=w,L=l,E=e,C=c,shadow_hits=sum(r['base_status']=='W' for r in x),
        positive_expiry=sum(r[status]=='E' and r[net]>0 for r in x),
        negative_expiry=sum(r[status]=='E' and r[net]<0 for r in x),
        gap_rate=100*sum(r[arm+'_gap'] for r in x)/len(x) if x else None,
        dual_rate=100*sum(r[arm+'_both'] for r in x)/len(x) if x else None,
        nongap_stops=l-sum(r[arm+'_gap'] for r in x),gaps=sum(r[arm+'_gap'] for r in x),ambiguous=sum(r[arm+'_both'] for r in x),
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
        combined=div(100*(w+c),n),cover_pct=div(100*c,n),target_fill=div(100*w,n),target_eligible=div(100*w,len(group)),decided=div(100*w,w+l),
        positive=positive,negative=negative,positive_pct=div(100*positive,n),
        avg_target=avg(lambda r:r[status]=='W'),avg_stop=avg(lambda r:r[status]=='L'),
        avg_positive=avg(lambda r:r[net]>0),avg_negative=avg(lambda r:r[net]<0),
        mean_fill=div(total,n),mean_eligible=div(total,len(group)),net_sum=total,months=m,
        empty_months=m-len({r['signal'][:7] for r in x}),per_month=n/m,
        mean_bars=div(sum(ix[r[ex]]-ix[r['signal']] for r in x),n),
        entry_touches=sum(r[arm+'_entry_touch'] for r in x),overlap=sum(r[arm+'_overlap'] for r in x),peak_slots=peak,
        dd_signal=dd(x,arm,'signal'),dd_exit=dd(x,arm,ex))

days={'Full':dates[-1008:],'Earlier':dates[-1008:-504],'Recent':dates[-504:],'Reset':dates[-504:],
      'Development':[d for d in dates[-504:] if d<'2026'],'Validation':[d for d in dates[-504:] if d>='2026']}
def bootstrap(group,period,arm):
    sessions=days[period]
    pos={d:j for j,d in enumerate(sessions)}
    cohort=np.zeros((len(sessions),13))
    for r in group:
        row=[1]
        for tag in (arm,'intraday'):
            status=r[tag+'_status']
            net=r[tag+'_net']
            row.extend([status!='S',status in ('W','C'),status=='C',status=='W',net>0,net])
        cohort[pos[r['signal']]]+=row
    prefix=np.vstack((np.zeros(13),cohort.cumsum(axis=0)))
    rng=np.random.default_rng(10102)
    draws=np.zeros((12000,13))
    for start in range(0,len(sessions),63):
        j=rng.integers(len(sessions)-62,size=12000)
        draws+=prefix[j+min(63,len(sessions)-start)]-prefix[j]
    n=draws[:,0]
    result={}
    with np.errstate(divide='ignore',invalid='ignore'):
        def stats(data):
            f,u,c,h,p,x=data.T
            return np.array([100*u/f,100*c/f,100*h/f,100*p/f,x/f,x/n])
        control=stats(draws[:,1:7])
        test=stats(draws[:,7:])
        for name,diff in zip(fields,test-control):
            vals=diff[np.isfinite(diff)]
            result[name+'_undefined']=len(diff)-len(vals)
            result[name+'_lo'],result[name+'_hi']=np.quantile(vals,[.025,.975]) if len(vals) else (None,None)
    return result
fields=('combined','cover_pct','target_fill','positive_pct','mean_fill','mean_eligible')

metrics=[]
monthly=[]
intervals=[]
changes=[]
daily=[]
for period,rows,start,end in panels():
    for d in days[period]:
        g=[r for r in rows if r['side']=='LONG' and r['signal']==d]
        n=len(g)
        item=dict(period=period,signal=d,n=n,quota=(n+1)//2)
        for prefix,arm in [('old_','filtered'),('night_','overnight'),('','intraday')]:
            keep=[r for r in g if r[prefix+'retained']]
            assert len(keep)==(n+1)//2
            scores=[(Fraction(r[prefix+'ratio']),r['ticker']) for r in g]
            for r,score in zip(g,scores):
                assert r[prefix+'rank']==1+sum(s<score for s in scores)
            item.update({arm+'_ties':sum(r[prefix+'tie'] for r in g),arm+'_boundary':int(any(r[prefix+'boundary'] for r in g)),
                         arm+'_fills':sum(bool(r[arm+'_exit']) for r in g),arm+'_skips':sum(not r['carry_exit'] for r in keep)})
            assert item[arm+'_fills']+item[arm+'_skips']==len(keep)
        for prefix,tag in [('old_','filtered'),('night_','overnight')]:
            for bucket in ('common','added','displaced','neither'):
                item[tag+"_"+bucket]=sum(r[prefix+'bucket']==bucket for r in g)
                item[tag+"_"+bucket+'_fills']=sum(r[prefix+'bucket']==bucket and bool(r['carry_exit']) for r in g)
            assert item[tag+'_added']==item[tag+'_displaced']
        daily.append(item)
    m=month(end)-month(start)+1
    for side in ('Both','LONG','SHORT'):
        group=[r for r in rows if side=='Both' or side==r['side']]
        for subset in (('all','retained','excluded','singleton','multi') if side=='LONG' else ('all','retained','excluded')):
            key=dict(period=period,side=side,subset=subset)
            sample=[r for r in group if {'all':True,'retained':r['retained'],'excluded':not r['retained'],'singleton':r['n']==1,'multi':r['n']>1}[subset]]
            stats={arm:measure(sample,arm,m) for arm in ('carry','filtered','overnight','intraday')}
            for arm,stat in stats.items():
                assert stat['fills']+stat['skips']+stat['rejected']==len(sample)
                metrics.append(dict(**key,arm=arm,**stat,per_original=stat['net_sum']/len(group)))
            b=stats['intraday']
            for tag in ('filtered','overnight','carry'):
                a=stats[tag]
                diff={k:b[k]-a[k] if b[k] is not None and a[k] is not None else None for k in fields}
                for k in ('dd_signal','dd_exit','loss_p95','loss_p99'):
                    if a[k] is not None and b[k] is not None:
                        diff[k+'_relative']=div(100*(b[k]-a[k]),a[k])
                        diff[k+'_pass']=b[k]<=1.1*a[k]+1e-10
                intervals.append(dict(**key,versus=tag,**diff,**bootstrap(sample,period,tag)))
            for prefix,tag in [('old_','filtered'),('night_','overnight')]:
                net=hits=wins=filled=0
                for bucket,sign in [('common',0),('added',1),('displaced',-1),('neither',0)]:
                    sub=[r for r in sample if r[prefix+'bucket']==bucket]
                    z=measure(sub,'carry',m)
                    active=Counter(r['signal'][:7] for r in sub if r['carry_exit'])
                    changes.append(dict(**key,versus=tag,bucket=bucket,active_months=len(active),peak_month=max(active.values(),default=0),**z))
                    net+=sign*z['net_sum']
                    hits+=sign*z['W']
                    wins+=sign*z['positive']
                    filled+=sign*z['fills']
                a=stats[tag]
                assert abs(net-b['net_sum']+a['net_sum'])<1e-8
                assert (hits,wins,filled)==tuple(b[k]-a[k] for k in ('W','positive','fills'))
            for idx in range(month(start),month(end)+1):
                ym=f'{idx//12:04}-{idx%12+1:02}'
                sub=[r for r in sample if r['signal'][:7]==ym]
                item=dict(**key,month=ym,keys=len(sub))
                for arm in stats:
                    item[arm+'_net']=sum(r[arm+'_net'] for r in sub)
                    item[arm+'_fills']=sum(bool(r[arm+'_exit']) for r in sub)
                for prefix,tag in [('old_','filtered'),('night_','overnight')]:
                    for bucket in ('common','added','displaced'):
                        item[tag+"_"+bucket]=sum(r[prefix+'bucket']==bucket and bool(r['carry_exit']) for r in sub)
                item['delta']=item['intraday_net']-item['filtered_net']
                item['vs_night']=item['intraday_net']-item['overnight_net']
                monthly.append(item)

for name,records in [('metrics',metrics),('monthly',monthly),('intervals',intervals),('changes',changes),('daily',daily)]:
    write(name+'.csv',[{k:round(v,8) if isinstance(v,float) else v for k,v in row.items()} for row in records])
for root,tag in [(ref,'carry'),(primary,'filtered'),(night,'overnight')]:
    control={(r['period'],r['side']):r for r in read(root/'metrics.csv') if r['arm']==tag and r['subset']=='all'}
    assert len(control)==18
    for r in read(out/'metrics.csv'):
        if r['arm']==tag and r['subset']=='all':
            assert all(r[k]==v for k,v in control[r['period'],r['side']].items())
print('54 matched control panels')
def table(labels):
    return [labels,'|'.join(['---']*len(labels.split('|')))]
def fmt(v):
    return '—' if v is None else f'{v:.3f}' if isinstance(v,float) else str(v)

panel=table('Period|Side|Group|Arm|Keys|Fills|5% exits|SMA20|Stops|Expiry|Either %|Cover %|SMA20 %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %')
paired=table('Period|Side|Group|Versus|Either Δ|Cover Δ|SMA20 Δ|Positive Δ|Net/fill Δ|Net/key Δ')
for r in metrics:
    panel.append('|'.join(fmt(r[k]) for k in ('period','side','subset','arm','eligible','fills','C','W','L','E',*fields,'dd_signal','dd_exit')))
for d in intervals:
    paired.append('|'.join([d[k] for k in ('period','side','subset','versus')]+[fmt(d[k])+' ['+fmt(d[k+'_lo'])+', '+fmt(d[k+'_hi'])+']' for k in fields]))
(out/'tables.md').write_text('## Outcomes\n\n'+'\n'.join(panel)+'\n\n## Paired differences\n\n'+'\n'.join(paired)+'\n')
with (out/'local.sha256').open('w') as hashes:
    for label in ('full','reset'):
        f=out/(label+'-ledger.csv')
        hashes.write(digest(f)+'  '+f.name+'\n')
