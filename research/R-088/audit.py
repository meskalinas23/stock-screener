"""R-088. Prioritize holds of support. Pass R-013, R-076, R-085, R-087 directories."""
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
archive,ref,rawref,nearref=map(Path,sys.argv[1:])
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def verify(root,manifest):
    for line in manifest.strip().splitlines():
        h,name=line.split()
        assert name==Path(name).name and digest(root/name)==h,name

verify(nearref,"""e137ae443b0146fb2d46718f780d7e2171724cfbfb52094687380e7a71472d79  audit.py
e480abe02abeb83bf5904dee9ea6bdc154489bc9f87f14d640b35246adc47fa1  inputs.sha256
4ecf8e35472b19250fd3460a2a6e3dd0875c73c145d266b6f7b89e31a9c52b9d  intervals.csv
4a7d16e37ec22860576f93aa397354b2cc7df53ab5868d8e476a3959574bd443  local.sha256
8d057467c14339f4d8d0b0be1adecd697a06b9638d7b68a56379303c5a47d796  metrics.csv
57110957601ae6de1061203532bf427a8b114e6a77a6ddbc0c6cb6e4e382f099  changes.csv
a95875f902f3f88783553375745389c90b8e88254dd09362bc79b93734c067e8  monthly.csv
80faf891622b54d500de0715c446d9c20e77f2d6c31b62de00716e3c49885f25  tables.md
9bf0f8fe65a97b203f04c04d9beb0b556269a6bada213bd457fe29a8529eabfc  daily.csv
7d200f7a3e1a01fd6d58804d115be9f023fc14ef7ea0b3ec294469f7de751efb  attribution.csv""")
verify(nearref,(nearref/'local.sha256').read_text())
verify(rawref,"""a7a4a8fdf5714f730315c474070c0f0b4ec87f2e5c88b6fe25113a0d85766326  audit.py
e480abe02abeb83bf5904dee9ea6bdc154489bc9f87f14d640b35246adc47fa1  inputs.sha256
711eee573c007b71e7d80d4937c5550a73a4c00472d79c759de1277c94bfd7de  intervals.csv
ed949333df2ec0821e1e899b0cfed069bb20b51c0f47387683da41a6ae3d036a  local.sha256
c8959c0c32b6926683d29bcf5a0b7d0a7890de0800bbc9e9e6dcfa929cc524b7  metrics.csv
54219bcbd62e08e5e1ba262e71db2730acc1dc93d1483d23727a59715513b7fb  changes.csv
33b0ccf3cb33c2f730a7428c97d0829132615d4ae3e6115ef884ea8d43071bfa  monthly.csv
5b18d7f58bdd27056d0addf5e49263edee4f480400b1bee3788b14917ef42093  tables.md
4851bfa2ff15779d02e5006acf4e8a87144dca23b97f520ee14713ca1ebdd519  daily.csv
370b504cbb1b9feb284100372c566da79baafb06e87be611a596cc334d62d796  attribution.csv""")
verify(rawref,(rawref/'local.sha256').read_text())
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


def ranks_for(keys):
    groups=defaultdict(list)
    history={}
    for t,d,side in keys:
        if side!='LONG': continue
        i=ix[d]
        if i<10 or any(j not in prices[t] for j in range(i-10,i+1)):
            raise ValueError((t,d,'missing history'))
        support=Fraction(min(prices[t][j][2] for j in range(i-10,i)))
        if support<=0: raise ValueError((t,d,'nonpositive support'))
        _,h,l,c=prices[t][i]
        close=Fraction(c)
        history[t,d]=((Fraction(h)-Fraction(l))/close,support,close)
        groups[d].append(((close<support,abs(close-support)/support),t.encode('ascii')))
    ranking={}
    for d,g in groups.items():
        g.sort()
        n=len(g)
        limit=(n+1)//2
        freq=Counter(x for x,t in g)
        boundary=limit<n and g[limit-1][0]==g[limit][0]
        for j,(x,t) in enumerate(g,1):
            raw,support,close=history[t.decode(),d]
            ranking[t.decode(),d]=dict(raw_fraction=str(raw),support=str(support),close=str(close),rank=j,n=n,ratio=str(x[1]),tie=freq[x]>1,
                                      boundary=boundary,retained=j<=limit)
    return ranking

def schedule(label,count):
    source=keyed(current,int(label=='full'))
    ranking=ranks_for(source)
    audit=counts[int(label=='full')]
    assert audit['passed']==count+audit['split_purge']+audit['end_purge']+audit['unresolved']
    assert all(ix[d]+25<len(dates) and not d<'2026'<=dates[ix[d]+25] for t,d,side in source)
    rows=read(ref/(label+'-ledger.csv'))
    original=read(rawref/(label+'-ledger.csv'))
    proximity=read(nearref/(label+'-ledger.csv'))
    assert len(rows)==len(source)==len(original)==len(proximity)==count
    last={}
    assert [r['auction'] for r in rows]==sorted(r['auction'] for r in rows)
    for r,old,near in zip(rows,original,proximity):
        assert all(r[k]==old[k] for k in ('ticker','signal','side','auction','carry_net','carry_exit'))
        assert all(r[k]==near[k] for k in ('ticker','signal','side','auction','carry_net','carry_exit'))
        r.update(near_keep=near['retained']=='True',near_rank=int(near['rank']))
        r.update(raw_keep=old['retained']=='True',raw_rank=int(old['rank']))
        for prefix,source_row in [('raw_',old),('near_',near)]:
          for k,x in source_row.items():
            if k.startswith('filtered_'):
                if k not in ('filtered_status','filtered_exit'):
                    x=float(x) if x else None
                    if k in ('filtered_gap','filtered_both','filtered_entry_touch','filtered_overlap') and x is not None:
                        x=int(x)
                r[k.replace('filtered_',prefix)]=x
        t,d,side=[r[k] for k in ('ticker','signal','side')]
        target=source.pop((t,d,side))[13]
        i=ix[d]
        r.update(ranking.pop((t,d)) if side=='LONG' else dict(retained=True,tie=False,n=0,rank=0,ratio='',boundary=False))
        if side=='LONG':assert r['raw_fraction']==old['ratio']
        if side=='LONG': assert all(r[k]==near[k] for k in ('ratio','support','close'))
        keep=r['retained']
        r['switch']={(True,True):'common',(True,False):'out',(False,True):'in',(False,False):'neither'}[r['near_keep'],keep]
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
    write(label+'-ledger.csv',rows)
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
        rejected=sum(r[status]=='S' and r['carry_status']!='S' for r in group),W=w,L=l,E=e,C=c,shadow_hits=sum(r['base_status']=='W' for r in x),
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
        for tag in (arm,'filtered'):
            status=r[tag+'_status']
            net=r[tag+'_net']
            row.extend([status!='S',status in ('W','C'),status=='C',status=='W',net>0,net])
        cohort[pos[r['signal']]]+=row
    prefix=np.vstack((np.zeros(13),cohort.cumsum(axis=0)))
    rng=np.random.default_rng(10088)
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
for period,rows,start,end in panels():
    m=month(end)-month(start)+1
    for side in ('Both','LONG','SHORT'):
        group=[r for r in rows if side=='Both' or side==r['side']]
        for subset in (('all','retained','excluded','singleton','multi','common','in','out','neither') if side=='LONG' else ('all','retained','excluded')):
            key=dict(period=period,side=side,subset=subset)
            sample=[r for r in group if {'all':True,'retained':r['retained'],'excluded':not r['retained'],'singleton':r['n']==1,'multi':r['n']>1}.get(subset,r['switch']==subset)]
            a,b=[measure(sample,k,m) for k in ('carry','filtered')]
            raw=measure(sample,'raw',m)
            near=measure(sample,'near',m)
            for arm,stat in [('carry',a),('filtered',b),('raw',raw),('near',near)]:
                metrics.append(dict(**key,arm=arm,**stat,per_original=stat['net_sum']/len(group)))
            cut=[r for r in sample if not r['retained'] and r['carry_exit']]
            kept=[r for r in sample if r['side']=='LONG' and r['filtered_exit']]
            multi=[r for r in kept if r['n']>1]
            active=Counter(r['signal'][:7] for r in kept)
            nights=sum(int(r['short_days']) for r in sample)
            new=sum(r['filtered_days'] for r in sample)
            lost=math.fsum(r['carry_net'] for r in cut)
            assert a['fills']==b['fills']+len(cut) and abs(a['net_sum']-lost-b['net_sum'])<1e-8
            assert nights==new and nights-new==sum(int(r['short_days']) for r in cut)
            assert abs((nights-new)/120-sum(float(r['debit'])-r['filtered_debit'] for r in sample))<1e-8
            changes.append(dict(**key,retained_longs=len(kept),months=len(active),max_month=max(active.values(),default=0),
                ties=sum(r['tie'] for r in sample),signal_bars=sum(r['side']=='LONG' for r in sample),missing=0,
                old_days=nights,new_days=new,saved=(nights-new)/120,excluded=len(cut),lost_per_month=len(cut)/m,
                excluded_net=lost,excluded_positive=sum(r['carry_net']>0 for r in cut),
                **{'excluded_'+k:sum(r['carry_status']==k for r in cut) for k in 'WCLE'}))
            for idx in range(month(start),month(end)+1):
                ym=f'{idx//12:04}-{idx%12+1:02}'
                sub=[r for r in sample if r['signal'][:7]==ym]
                monthly.append(dict(**key,month=ym,keys=len(sub),fills=sum(bool(r['carry_exit']) for r in sub),
                    retained_fills=sum(bool(r['filtered_exit']) for r in sub),longs=active[ym],
                    saved=sum(float(r['debit'])-r['filtered_debit'] for r in sub),
                    delta=-sum(r['carry_net'] for r in sub if not r['retained']),
                    near_net=sum(r['near_net'] for r in sub),near_fills=sum(bool(r['near_exit']) for r in sub),
                    raw_net=sum(r['raw_net'] for r in sub),raw_fills=sum(bool(r['raw_exit']) for r in sub),
                    before=sum(r['carry_net'] for r in sub),after=sum(r['filtered_net'] for r in sub)))
            entered=[r for r in kept if r['switch']=='in']
            for tag,prev in [('near',near),('raw',raw),('carry',a)]:
                diff={k:b[k]-prev[k] if b[k] is not None and prev[k] is not None else None for k in fields}
                bounds=bootstrap(sample,period,tag)
                if b['fills'] and prev['fills']:
                    diff.update(long_rates_pass=all(diff[k]>=2 and bounds[k+'_lo']>0 for k in ('positive_pct','target_fill')) if side=='LONG' else None,
                        pooled_rates_pass=diff['positive_pct']>=0 and diff['combined']>=0 if side=='Both' else None,
                        net_pass=all(b[k]>0 and b[k]>=prev[k] for k in ('mean_fill','mean_eligible')),
                        sample_pass=len(entered)>=100 and len({r["signal"][:7] for r in entered})>=6)
                    for k in ('dd_signal','dd_exit','loss_p95','loss_p99'):
                        if prev[k] is not None and b[k] is not None:
                            diff[k+'_relative']=div(100*(b[k]-prev[k]),prev[k])
                            diff[k+'_pass']=b[k]<=1.1*prev[k]+1e-10
                intervals.append(dict(**key,versus=tag,**diff,**bounds))

for name,records in [('metrics',metrics),('monthly',monthly),('intervals',intervals),('changes',changes)]:
    write(name+'.csv',[{k:round(v,8) if isinstance(v,float) else v for k,v in row.items()} for row in records])
control={(r['period'],r['side']):r for r in read(ref/'metrics.csv') if r['arm']=='carry' and r['subset']=='all'}
assert len(control)==18
for r in read(out/'metrics.csv'):
    if r['arm']=='carry' and r['subset']=='all':
        assert all(r[k]==v for k,v in control[r['period'],r['side']].items())
assert [r['old_days'] for r in changes if r['period'] in ('Full','Validation') and r['subset']=='all' and r['side']=='Both']==[10437,2868]
assert control['Full','Both']['fills']=='3702' and control['Full','Both']['C']=='547'
assert control['Validation','Both']['C']=='195'
oldstats={(r['period'],r['side']):r for r in read(rawref/'metrics.csv') if r['arm']=='filtered' and r['subset']=='all'}
assert len(oldstats)==18
for r in read(out/'metrics.csv'):
    if r['arm']=='raw' and r['subset']=='all':
        assert all(r[k]==v for k,v in oldstats[r['period'],r['side']].items() if k!='arm'),r
nearstats={(r['period'],r['side']):r for r in read(nearref/'metrics.csv') if r['arm']=='filtered' and r['subset']=='all'}
assert len(nearstats)==18
for r in read(out/'metrics.csv'):
    if r['arm']=='near' and r['subset']=='all':
        assert all(r[k]==v for k,v in nearstats[r['period'],r['side']].items() if k!='arm')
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

daily=[]
attribution=[]
for period,rows,start,end in panels():
    groups=defaultdict(list)
    for r in rows:
        if r['side']=='LONG':groups[r['signal']].append(r)
    assert set(groups)<=set(days[period])
    for d in days[period]:
        g=groups[d]
        n=len(g)
        k=sum(r['retained'] for r in g)
        assert k==(n+1)//2 and sorted(r['rank'] for r in g)==list(range(1,n+1))
        f=sum(bool(r['carry_exit']) for r in g)
        b=sum(bool(r['filtered_exit']) for r in g)
        assert b==sum(r['retained'] and bool(r['carry_exit']) for r in g)
        w=b/f if f else 0.
        raw_count=sum(r['raw_keep'] for r in g)
        assert raw_count==k==sum(r['near_keep'] for r in g)
        nf=sum(bool(r['near_exit']) for r in g)
        held=sum(Fraction(r['close'])>=Fraction(r['support']) for r in g)
        assert sum(r['retained'] and Fraction(r['close'])>=Fraction(r['support']) for r in g)==min(held,k)
        raw_fills=sum(bool(r['raw_exit']) for r in g)
        assert sum(r['switch']=='in' for r in g)==sum(r['switch']=='out' for r in g)
        record=dict(below=sum(Fraction(r['close'])<Fraction(r['support']) for r in g),
            at_support=sum(Fraction(r['close'])==Fraction(r['support']) for r in g),
            near_fills=nf,below_kept=max(0,k-held),raw_fills=raw_fills,common=sum(r['switch']=='common' for r in g),
            swaps=sum(r['switch']=='in' for r in g),period=period,date=d,signals=n,kept=k,fills=f,selected=b,
            tied_keys=sum(r['tie'] for r in g),boundary=int(any(r['boundary'] for r in g)),weight=w)
        for name,fn in [('target',lambda r:r['carry_status']=='W'),('positive',lambda r:r['carry_net']>0),('net',lambda r:r['carry_net'])]:
            total=math.fsum(fn(r) for r in g)
            selected=math.fsum(fn(r) for r in g if r['retained'])
            if b in (0,f):assert abs(selected-w*total)<1e-9
            record[name+'_near_expected']=total*nf/f if f else 0
            record[name+'_near']=math.fsum(fn(r) for r in g if r['near_keep'])
            record[name+'_raw_expected']=total*raw_fills/f if f else 0
            record[name+'_raw']=math.fsum(fn(r) for r in g if r['raw_keep'])
            record[name+'_all']=total
            record[name+'_expected']=w*total
            record[name+'_selected']=selected
        daily.append(record)
    for scope in ('all','singleton','multi'):
        panel=[r for r in daily if r['period']==period and r['signals'] and
               (scope=='all' or (r['signals']==1)==(scope=='singleton'))]
        def total(k):return math.fsum(r[k] for r in panel)
        f,b,n=map(total,('fills','selected','signals'))
        controls=[r for r in metrics if r['period']==period and r['side']=='LONG' and r['subset']==scope]
        for metric,name,scale in [('target_fill','target',100),('positive_pct','positive',100),
                                  ('mean_fill','net',1),('mean_eligible','net',1)]:
            per_key=metric=='mean_eligible'
            a=scale*total(name+'_all')/(n if per_key else f)
            e=scale*total(name+'_expected')/(n if per_key else b)
            z=scale*total(name+'_selected')/(n if per_key else b)
            assert abs(a-controls[0][metric])<1e-8 and abs(z-controls[1][metric])<1e-8
            rf=total('raw_fills')
            re=scale*total(name+'_raw_expected')/(n if per_key else rf)
            rv=scale*total(name+'_raw')/(n if per_key else rf)
            assert abs(rv-controls[2][metric])<1e-8
            assert abs((e-re)+(z-e)-(rv-re)-(z-rv))<1e-9
            nf=total('near_fills')
            ne=scale*total(name+'_near_expected')/(n if per_key else nf)
            nv=scale*total(name+'_near')/(n if per_key else nf)
            assert abs(nv-controls[3][metric])<1e-8
            assert abs((e-ne)+(z-e)-(nv-ne)-(z-nv))<1e-9
            attribution.append(dict(near=nv,near_expected=ne,vs_near_allocation=e-ne,
                vs_near_selection=(z-e)-(nv-ne),vs_near_change=z-nv,raw=rv,raw_expected=re,vs_raw_allocation=e-re,
                vs_raw_selection=(z-e)-(rv-re),vs_raw_change=z-rv,period=period,scope=scope,metric=metric,dates=len(panel),
                active_months=len({r['date'][:7] for r in panel if r['selected']}),keys=int(n),
                fills=int(f),retained=int(b),control=a,expected=e,filtered=z,
                allocation=e-a,selection=z-e,change=z-a))
write('daily.csv',daily)
write('attribution.csv',attribution)
