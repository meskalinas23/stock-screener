"""R-096. Ten-session short return. Pass R-013, R-076, R-085, R-094 and R-095 directories."""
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
archive,ref,primary,control94,control95=map(Path,sys.argv[1:])
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def verify(root,manifest):
    for line in manifest.strip().splitlines():
        h,name=line.split()
        assert name==Path(name).name and digest(root/name)==h,name

verify(control94,"""4794cb2aca86dba5e87b6429ad457fab80f1b5a2892d0a81156581def1339c8b  audit.py
e480abe02abeb83bf5904dee9ea6bdc154489bc9f87f14d640b35246adc47fa1  inputs.sha256
87947ccecccad22ac44373ca8e9beaceda88a65ce3db0de06a5e98ba5e8c19b9  intervals.csv
a6bf7b2093f11b2f0c17e326b24cee3e2e9e279eb4ceb80c4c26a977c8b8c201  local.sha256
8f153d9fd65cbeed671bcbc79137b8a4ecfbb319c00b51939055a56fb6b6256c  metrics.csv
cd5a89e8891f2e7e1c8338d9d6b65e29f29adbb657422a4157081aa4d6a8e920  changes.csv
8730469518370116bfa471f5453896d7f2be841ae1ca1cbc6b91c9f4d21261d3  monthly.csv
9eaefa50fb8cd8cf8f8f85c8c8def58c480a3ec5a88bea517e1c17f96e124822  attribution.csv
b8cf73041f22503a89d72429fa9a51e385b9cd12d2e58726c4adf186b446843d  tables.md""")
verify(control94,(control94/'local.sha256').read_text())
verify(control95,"""33b2a797b4054c4eab80bcdcf988677f75ad35682eb1daa581630bf191def126  audit.py
e480abe02abeb83bf5904dee9ea6bdc154489bc9f87f14d640b35246adc47fa1  inputs.sha256
59ef05849990512c857feaed38b3ab9b1cdcf6c6a88e2209b41491a269eb6c52  intervals.csv
ea3788f74c176e3be52129148ae1c3daf4b3069c64194973dd4d1bcf8280030f  local.sha256
d802279500c1132ce5441d201740edb9c44d0c75f00a9f6ed3914d0af2d0cb23  metrics.csv
9802b8bccb40e0da151b8a13d5b8f118f4a429be36f1c81992de25a9de302142  changes.csv
f899240c91ba8539a58aef36b9f1a15296472ae63f9f864b862ddb180bc42700  monthly.csv
e894b2fcf005f51012a0bce79594aa21fe3d5ff391bbd916b24623c6b22b25a6  attribution.csv
3c1853d7d83faf852e4145ad132d74dfc85af7d1d1abd8650d20c808abfc7e94  quotas.csv
85d68b3af9b25ba4dd6dabaf306ef382cbf4c8e93d4a3c81488f6a4ab90301a0  tables.md""")
verify(control95,(control95/'local.sha256').read_text())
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


def ranks_for(keys,location):
    groups=defaultdict(list)
    for t,d,side in keys:
        if side!=('SHORT' if location else 'LONG'): continue
        if ix[d] not in prices[t]: raise ValueError((t,d))
        _,h,l,c=prices[t][ix[d]]
        assert 0<l<=c<=h and math.isfinite(h)
        h,l,c=map(Fraction,(h,l,c))
        score=(h-l)/c
        if location=='return10':
            i=ix[d]
            if i<10 or any(j not in prices[t] or prices[t][j][3]<=0 for j in range(i-10,i+1)):
                raise ValueError(('invalid close window',t,d))
            score=c/Fraction(prices[t][i-10][3])-1
        elif location is True:
            score=(c-l)/(h-l) if h!=l else Fraction(1,2)
            assert 0<=score<=1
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

def replay_schedule(label,count,location):
    source=keyed(current,int(label=='full'))
    ranking=ranks_for(source,False)
    if location: ranking.update(ranks_for(source,location))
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
        r.update(ranking.pop((t,d)) if location or side=='LONG' else dict(retained=True,tie=False,n=0,rank=0,ratio='',boundary=False))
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
            assert location or not short
            for k in list(r):
                if k.startswith('filtered_'): r[k]=None
            r.update(filtered_status='S',filtered_exit='',filtered_net=0.,filtered_days=0,filtered_debit=0.,filtered_overlap=0)
    assert not source and not ranking
    return rows

quotas=[]
def schedule(label,count):
    rows=replay_schedule(label,count,False)
    write(label+'-ledger.csv',rows)
    assert digest(out/(label+'-ledger.csv'))==digest(primary/(label+'-ledger.csv'))
    groups=defaultdict(list)
    for r,v in zip(rows,replay_schedule(label,count,True),strict=True):
        assert all(r[k]==v[k] for k in ('ticker','signal','side','entry','sma20','carry_status','carry_net'))
        for k,val in v.items():
            if k.startswith('filtered_'): r[k.replace('filtered_','location_')]=val
            if k in ('rank','tie','ratio','boundary','retained','n'): r['location_'+k]=val
        r['switch']={(True,True):'common',(False,True):'added',(True,False):'displaced',(False,False):'neither'}[r['retained'],v['retained']]
        r['flat_bar']=False
        if r['side']=='LONG':
            assert r['retained']==v['retained']
            assert all(r['location_'+k]==r['filtered_'+k] for k in ('status','exit','net','days','debit','price','gap','both'))
        else:
            _,h,l,_=prices[r['ticker']][ix[r['signal']]]
            r['flat_bar']=h==l
            groups[r['signal']].append(r)
        assert bool(r['location_exit'])==(bool(r['carry_exit']) and v['retained'])
    for g in groups.values():
        assert sum(r['location_retained'] for r in g)==(len(g)+1)//2
        assert sorted(r['location_rank'] for r in g)==list(range(1,len(g)+1))
    write(label+'-ledger.csv',rows)
    assert digest(out/(label+'-ledger.csv'))==digest(control94/(label+'-ledger.csv'))
    groups=defaultdict(list)
    for r,v in zip(rows,replay_schedule(label,count,'narrow'),strict=True):
        assert all(r[k]==v[k] for k in ('ticker','signal','side','entry','sma20','carry_status','carry_net'))
        for k,val in v.items():
            if k.startswith('filtered_'): r[k.replace('filtered_','narrow_')]=val
            if k in ('rank','tie','ratio','boundary','retained','n'): r['narrow_'+k]=val
        r['comparison']={(True,True):'common',(False,True):'added',(True,False):'displaced',(False,False):'neither'}[r['location_retained'],v['retained']]
        r['flat_bar']=False
        if r['side']=='LONG':
            assert r['location_retained']==v['retained']
            assert all(r['narrow_'+k]==r['filtered_'+k] for k in ('status','exit','net','days','debit','price','gap','both'))
        else:
            _,h,l,_=prices[r['ticker']][ix[r['signal']]]
            r['flat_bar']=h==l
            groups[r['signal']].append(r)
        assert bool(r['narrow_exit'])==(bool(r['carry_exit']) and v['retained'])
    for g in groups.values():
        assert sum(r['location_retained'] for r in g)==sum(r['narrow_retained'] for r in g)==(len(g)+1)//2
        assert sorted(r['narrow_rank'] for r in g)==list(range(1,len(g)+1))
        assert sum(bool(r['location_exit']) for r in g)==sum(bool(r['narrow_exit']) for r in g)
    write(label+'-ledger.csv',rows)
    assert digest(out/(label+'-ledger.csv'))==digest(control95/(label+'-ledger.csv'))
    groups=defaultdict(list)
    for r,v in zip(rows,replay_schedule(label,count,'return10'),strict=True):
        assert all(r[k]==v[k] for k in ('ticker','signal','side','entry','sma20','carry_status','carry_net'))
        for k,val in v.items():
            if k.startswith('filtered_'): r[k.replace('filtered_','return10_')]=val
            if k in ('rank','tie','ratio','boundary','retained','n'): r['return10_'+k]=val
        r['versus95']={(True,True):'common',(False,True):'added',(True,False):'displaced',(False,False):'neither'}[r['narrow_retained'],v['retained']]
        r['flat_bar']=False
        if r['side']=='LONG':
            assert r['narrow_retained']==v['retained']
            assert all(r['return10_'+k]==r['filtered_'+k] for k in ('status','exit','net','days','debit','price','gap','both'))
        else:
            _,h,l,_=prices[r['ticker']][ix[r['signal']]]
            r['flat_bar']=h==l
            groups[r['signal']].append(r)
        assert bool(r['return10_exit'])==(bool(r['carry_exit']) and v['retained'])
    for g in groups.values():
        assert sum(r['narrow_retained'] for r in g)==sum(r['return10_retained'] for r in g)==(len(g)+1)//2
        assert sorted(r['return10_rank'] for r in g)==list(range(1,len(g)+1))
        assert sum(bool(r['narrow_exit']) for r in g)==sum(bool(r['return10_exit']) for r in g)
        quotas.append(dict(schedule=label,signal=g[0]['signal'],keys=len(g),quota=(len(g)+1)//2,
            old_fills=sum(bool(r['narrow_exit']) for r in g),new_fills=sum(bool(r['return10_exit']) for r in g),
            ties=sum(r['return10_tie'] for r in g),boundary=g[0]['return10_boundary']))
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
        rejected=sum(not r[arm+'_retained' if arm in ('narrow','return10') else 'retained'] and r['carry_status']!='S' for r in group) if arm!='carry' else 0,W=w,L=l,E=e,C=c,shadow_hits=sum(r['base_status']=='W' for r in x),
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
        for tag in (arm,'return10'):
            status=r[tag+'_status']
            net=r[tag+'_net']
            row.extend([status!='S',status in ('W','C'),status=='C',status=='W',net>0,net])
        cohort[pos[r['signal']]]+=row
    prefix=np.vstack((np.zeros(13),cohort.cumsum(axis=0)))
    rng=np.random.default_rng(10096)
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
attribution=[]
for period,rows,start,end in panels():
    m=month(end)-month(start)+1
    shorts=[r for r in rows if r['side']=='SHORT' and r['filtered_exit']]
    bydate=defaultdict(list)
    for r in shorts: bydate[r['signal']].append(r)
    for cohort in ('all','singleton','multi'):
        subset=[r for r in shorts if cohort=='all' or (r['return10_n']==1)==(cohort=='singleton')]
        weight={d:sum(bool(r['return10_exit']) for r in g)/len(g) for d,g in bydate.items()}
        chosen=[r for r in subset if r['return10_exit']]
        assert math.isclose(sum(weight[r['signal']] for r in subset),len(chosen))
        for metric,fn in [('tp_pct',lambda r:100*(r['filtered_status'] in ('W','C'))),
                          ('positive_pct',lambda r:100*(r['filtered_net']>0)),
                          ('mean_fill',lambda r:r['filtered_net'])]:
            base=mean(map(fn,subset))
            actual=mean(map(fn,chosen))
            weighted=sum(weight[r['signal']]*fn(r) for r in subset)/len(chosen)
            attribution.append(dict(period=period,cohort=cohort,metric=metric,n=len(subset),k=len(chosen),
                base=base,weighted=weighted,actual=actual,allocation=weighted-base,selection=actual-weighted,total=actual-base))
    for side in ('Both','LONG','SHORT'):
        group=[r for r in rows if side=='Both' or side==r['side']]
        for subset in (('all','retained','excluded','singleton','multi') if side=='SHORT' else ('all','retained','excluded')):
            key=dict(period=period,side=side,subset=subset)
            sample=[r for r in group if {'all':True,'retained':r['return10_retained'],'excluded':not r['return10_retained'],'singleton':r['return10_n']==1,'multi':r['return10_n']>1}[subset]]
            stats={arm:measure(sample,arm,m) for arm in ('carry','filtered','narrow','return10')}
            b=stats['return10']
            for arm,stat in stats.items():
                metrics.append(dict(**key,arm=arm,**stat,per_original=stat['net_sum']/len(group)))
            split={k:[r for r in sample if r['versus95']==k and r['carry_exit']] for k in ('common','added','displaced','neither')}
            assert sum(r['filtered_days']-r['return10_days'] for r in sample)==sum(int(r['short_days']) for r in split['displaced']+split['neither'])
            added=split['added']
            displaced=split['displaced']
            assert b['fills']==len(split['common'])+len(added)
            assert stats['narrow']['fills']==len(split['common'])+len(displaced)
            assert abs(b['net_sum']-stats['narrow']['net_sum']-sum(r['carry_net'] for r in added)+sum(r['carry_net'] for r in displaced))<1e-8
            for kind,g in split.items():
                changes.append(dict(**key,selection=kind,gaps=sum(r["carry_gap"] for r in g),keys=sum(r['versus95']==kind for r in sample),
                    fills=len(g),months=len({r['signal'][:7] for r in g}),positive=sum(r['carry_net']>0 for r in g),
                    days=sum(int(r['short_days']) for r in g),borrow_pp=sum(float(r['debit']) for r in g),
                    net=sum(r['carry_net'] for r in g),**{k:sum(r['carry_status']==k for r in g) for k in 'WCLE'}))
            for tag in ('narrow','filtered','carry'):
                a=stats[tag]
                diff={k:b[k]-a[k] if b[k] is not None and a[k] is not None else None for k in fields}
                bounds=bootstrap(sample,period,tag)
                if b['fills'] and a['fills']:
                    diff.update(short_rates_pass=all(diff[k]>=2 and bounds[k+'_lo']>0 for k in ('positive_pct','combined')) if side=='SHORT' else None,
                        pooled_rates_pass=diff['positive_pct']>=0 and diff['combined']>=0 if side=='Both' else None,
                        net_pass=all(b[k]>0 and b[k]>=a[k] for k in ('mean_fill','mean_eligible')))
                    for k in ('dd_signal','dd_exit','loss_p95','loss_p99'):
                        if a[k] is not None and b[k] is not None:
                            diff[k+'_relative']=div(100*(b[k]-a[k]),a[k])
                            diff[k+'_pass']=b[k]<=1.1*a[k]+1e-10
                intervals.append(dict(**key,versus=tag,**diff,**bounds))
            for idx in range(month(start),month(end)+1):
                ym=f'{idx//12:04}-{idx%12+1:02}'
                sub=[r for r in sample if r['signal'][:7]==ym]
                monthly.append(dict(**key,month=ym,keys=len(sub),fills=sum(bool(r['return10_exit']) for r in sub),
                    saved_days=sum(r['filtered_days']-r['return10_days'] for r in sub),
                    displaced=sum(r['versus95']=='displaced' and bool(r['carry_exit']) for r in sub),
                    delta=sum(r['return10_net']-r['narrow_net'] for r in sub),
                    unfiltered=sum(r['carry_net'] for r in sub),before=sum(r['narrow_net'] for r in sub),safeguard=sum(r['filtered_net'] for r in sub),after=sum(r['return10_net'] for r in sub)))
for name,records in [('quotas',quotas),('attribution',attribution),('metrics',metrics),('monthly',monthly),('intervals',intervals),('changes',changes)]:
    write(name+'.csv',[{k:round(v,8) if isinstance(v,float) else v for k,v in row.items()} for row in records])
control={(r['period'],r['side']):r for r in read(ref/'metrics.csv') if r['arm']=='carry' and r['subset']=='all'}
assert len(control)==18
for r in read(out/'metrics.csv'):
    if r['arm']=='carry' and r['subset']=='all':
        assert all(r[k]==v for k,v in control[r['period'],r['side']].items())
assert [sum(int(r['filtered_days']) for r in rows) for period,rows,_,_ in panels() if period in ('Full','Validation')]==[10437,2868]
assert control['Full','Both']['fills']=='3702' and control['Full','Both']['C']=='547'
assert control['Validation','Both']['C']=='195'
rawstats={(r['period'],r['side']):r for r in read(primary/'metrics.csv') if r['arm']=='filtered' and r['subset']=='all'}
assert len(rawstats)==18
for r in read(out/'metrics.csv'):
    if r['arm']=='filtered' and r['subset']=='all':
        assert all(r[k]==v for k,v in rawstats[r['period'],r['side']].items())
controls={(r['period'],r['side']):r for r in read(control95/'metrics.csv') if r['arm']=='narrow' and r['subset']=='all'}
assert len(controls)==18
for r in read(out/'metrics.csv'):
    if r['arm']=='narrow' and r['subset']=='all':
        assert all(r[k]==v for k,v in controls[r['period'],r['side']].items())
print('54 matched control panels')
for label,rows in [('full',full),('reset',reset)]:
    longs=[r for r in rows if r['side']=='SHORT']
    print(label,len(longs),sum(r['flat_bar'] for r in longs),sum(r['return10_tie'] for r in longs),
          len({r['signal'] for r in longs if r['return10_boundary']}))
def table(labels):
    return [labels,'|'.join(['---']*len(labels.split('|')))]
def fmt(v):
    return '—' if v is None else f'{v:.3f}' if isinstance(v,float) else str(v)

panel=table('Period|Side|Group|Arm|Keys|Fills|Short cover|SMA20|Stops|Expiry|TP %|Cover %|SMA20 %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %')
paired=table('Period|Side|Group|Versus|TP Δ|Cover Δ|SMA20 Δ|Positive Δ|Net/fill Δ|Net/key Δ')
for r in metrics:
    panel.append('|'.join(fmt(r[k]) for k in ('period','side','subset','arm','eligible','fills','C','W','L','E',*fields,'dd_signal','dd_exit')))
for d in intervals:
    paired.append('|'.join([d[k] for k in ('period','side','subset','versus')]+[fmt(d[k])+' ['+fmt(d[k+'_lo'])+', '+fmt(d[k+'_hi'])+']' for k in fields]))
(out/'tables.md').write_text('## Outcomes\n\n'+'\n'.join(panel)+'\n\n## Paired differences\n\n'+'\n'.join(paired)+'\n')
with (out/'local.sha256').open('w') as hashes:
    for label in ('full','reset'):
        f=out/(label+'-ledger.csv')
        hashes.write(digest(f)+'  '+f.name+'\n')

