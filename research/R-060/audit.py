"""R-060 offline rolling signal-cohort deletions. Adapted from R-013 validation."""
import numpy as np
from statistics import median
import base64,csv,hashlib,json,math,random,sys,zlib,struct
from collections import Counter,defaultdict
from pathlib import Path
from statistics import mean
if not __debug__: raise RuntimeError('Run with assertions enabled')

out=Path(__file__).resolve().parent
prior=Path(sys.argv[1])
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
for line in (out/'inputs.sha256').read_text().splitlines():
    h,f=line.split()
    assert digest(prior/f)==h
assert digest(prior/'frozen.json')=='233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb'
frozen=json.loads((prior/'frozen.json').read_text())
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


new=(prior/'payload.txt').read_text().splitlines()
for file in sorted([prior/f'windows-{j}.txt' for j in range(4)]):
    new.extend(file.read_text().splitlines())
assert decode(new,'sessions')==dates
b=decode(new,'coverage')
assert [x[0] for x in b]==frozen['symbols']
assert len(b)==503 and all(n==len(dates)-ix[s] and end==dates[-1] and missing==ix[s] for t,n,s,end,missing,h in b)
current=decode(new,'rows')
counts=json.loads(next(x[7:] for x in new if x.startswith('COUNTS ')))
assert all(len(r)==15 and r[0] in (0,1) for r in current)
def keyed(rows,j):
    result={tuple(r[1:4]):r for r in rows if r[0]==j}
    assert len(result)==sum(r[0]==j for r in rows)
    return result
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

assert len(prices)==454 and sum(map(len,prices.values()))==88512
def read(file):
    with (prior/file).open() as fp: return list(csv.DictReader(fp))
ref={(r['period'],r['side']):r for r in read('metrics.csv') if r['arm']=='base'}
def schedule(j,label):
    rows=[]
    ledger=[r for k in range(3 if j else 2) for r in read(f'{label}-{k}.csv')]
    c=counts[j]
    assert len(ledger)==c['matched']==len(keyed(current,j))==(3704 if j else 2447)
    assert c['matched']==c['passed']-c['split_purge']-c['end_purge']-c['unresolved']
    assert (c['split_purge'],c['end_purge'],c['unresolved'])==(41,68,84)
    occupied={}
    last=defaultdict(list)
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
        assert i>occupied.get(t,-1)
        occupied[t]=ix[ce]
        z=ledger[len(rows)]
        assert [z[k] for k in ('ticker','signal','side','auction','base_status','base_exit')]==[t,d,side,o,status,ex or '']
        assert [float(z[k]) for k in ('close','entry','target','base_net')]==[close,entry,target,net]
        assert (status!='S')==(sign*(target-entry)>0)
        prev=[]
        if status!='S':
            v=replay(bars,sign,entry,target,entry*(1-sign*.05))
            assert (v['status'],dates[i+v['day']],v['net'])==(status,ex,net)
            for k in ('stop','day','gap','both','price'):
                assert v[k]==float(z['base_'+k])
            prev=[k for k,e in last[t] if e>=i+1]
            last[t].append((i,ix[ex]))
        else:
            assert net==0 and not ex
            v=dict(gap=0,both=0,day=0,gap_extra=0)
        assert int(z['base_overlap'])==bool(prev)
        rows.append(dict(i=i,t=t,side=side,status=status,exit=ix[ex] if ex else -1,
            net=net,gap=v['gap'],extra=v['gap_extra'],dual=v['both'],day=v['day'],prev=prev))
    assert sum(r['status']!='S' for r in rows)==(3702 if j else 2447)
    return rows
full=schedule(1,'full')
reset=schedule(0,'reset')
cut=next(i for i,d in enumerate(dates) if d>='2026')
end=len(dates)
summary=[]
baseline=[]
boot=[]
all_windows=[]
def panel(label,rows,left,right,side):
    key=dict(period=label,side=side)
    n=right-left
    starts=np.arange(left,right-62)
    # Row zero in every array is the unchanged panel.
    starts=np.r_[-100,starts]
    size=len(starts)
    group=[r for r in rows if left<=r['i']<right and side in ('Both',r['side'])]
    sessions=np.full(size,n-63)
    sessions[0]=n
    def retained(i): return (i<starts)|(i>starts+62)
    fields='eligible fills W L E positive negative gaps ambiguous overlap holding'.split()
    v={k:np.zeros(size,dtype=int) for k in fields}
    for k in ('net_sum','wins','losses','gap_extra','gap_net'): v[k]=np.zeros(size)
    daily=np.zeros((n,8))
    events=defaultdict(list)
    byexit=defaultdict(list)
    bysignal=defaultdict(list)
    losses=[]
    for r in group:
        i=r['i']
        keep=retained(i)
        x=r['net']
        status=r['status']
        daily[i-left]+=[1,status!='S',status=='W',x>0,x,status=='L',status=='E',r['gap']]
        v['eligible']+=keep
        if status=='S': continue
        v['fills']+=keep
        v[status]+=keep
        v['net_sum']+=keep*x
        v['holding']+=keep*r['day']
        if x>0:
            v['positive']+=keep
            v['wins']+=keep*x
        if x<0:
            v['negative']+=keep
            v['losses']+=keep*x
            losses.append((-x,i))
        if r['gap']:
            v['gaps']+=keep
            v['gap_extra']+=keep*r['extra']
            v['gap_net']+=keep*x
        if r['dual']: v['ambiguous']+=keep
        if r['prev']:
            v['overlap']+=keep&np.logical_or.reduce([retained(k) for k in r['prev']])
        events[i+1,0].append(i)
        events[r['exit'],1].append(i)
        byexit[r['exit']].append((i,x))
        bysignal[i].append((i,x))
    assert np.array_equal(v['fills'],v['W']+v['L']+v['E'])
    v['skips']=v['eligible']-v['fills']
    v['flat']=v['fills']-v['positive']-v['negative']
    def ratio(x,y): return np.divide(x,y,out=np.full(size,np.nan),where=y!=0)
    for field,num,den,scale in [('target_fill','W','fills',100),('positive_pct','positive','fills',100),
        ('mean_fill','net_sum','fills',1),('mean_eligible','net_sum','eligible',1),
        ('avg_positive','wins','positive',1),('avg_negative','losses','negative',1),
        ('mean_bars','holding','fills',1),('avg_gap','gap_net','gaps',1),('gap_pct','gaps','fills',100)]:
        v[field]=ratio(v[num]*scale,v[den])
    v['fills_per_21']=21*v['fills']/sessions
    peak=np.zeros(size,int)
    live=peak.copy()
    for day,k in sorted(events):
        for i in events[day,k]: live+=retained(i)*(1-2*k)
        np.maximum(peak,live,out=peak)
    assert not live.any()
    v['peak_slots']=peak
    for field,book in [('dd_signal',bysignal),('dd_exit',byexit)]:
        level=np.zeros(size)
        high=level.copy()
        dd=level.copy()
        for d in sorted(book):
            change=np.zeros(size)
            for i,x in book[d]: change+=retained(i)*(x*.01)
            level+=change
            np.maximum(high,level,out=high)
            np.maximum(dd,high-level,out=dd)
        v[field]=dd
    rank=np.zeros(size,int)
    for field in ('loss_p95','loss_p99','worst_net'): v[field]=np.full(size,np.nan)
    for loss,i in sorted(losses,reverse=True):
        mask=retained(i)
        for f,q in [('loss_p95',.95),('loss_p99',.99),('worst_net',1)]:
            take=mask&(rank==v['negative']-1-np.floor(q*(v['negative']-1)))
            v[f][take]=loss if q<1 else -loss
        rank+=mask
        if (rank>v['negative']*.05+1).all(): break
    for field in ('holding','wins','losses','gap_net'): del v[field]
    control=ref[label,side]
    for k,x in v.items():
        if k in control: assert abs(float(control[k])-x[0])<1e-7,(label,side,k,x[0],control[k])
    baseline.append(dict(**key,start=dates[left],end=dates[right-1],sessions=n,**{k:x[0] for k,x in v.items()}))
    prefix=np.vstack([np.zeros(8),daily.cumsum(axis=0)])
    blocks=prefix[63:]-prefix[:-63]
    for j,k in enumerate(('eligible','fills','W','positive','net_sum','L','E','gaps')):
        assert np.allclose(v[k][0]-v[k][1:],blocks[:,j],rtol=0,atol=1e-8)
    rng=np.random.default_rng(10060)
    draws=np.zeros((12000,8))
    for offset in range(0,n,63):
        length=min(63,n-offset)
        indices=rng.integers(len(blocks),size=12000)
        draws+=prefix[indices+length]-prefix[indices]
    eligible,fills,hits,pos,net,stops,expiries,gaps=draws.T
    with np.errstate(invalid='ignore',divide='ignore'):
        for field,x in dict(target_fill=100*hits/fills,positive_pct=100*pos/fills,
                mean_fill=net/fills,mean_eligible=net/eligible,fills_per_21=21*fills/n,gap_pct=100*gaps/fills).items():
            vals=x[np.isfinite(x)]
            lo,hi=np.quantile(vals,[.025,.975])
            boot.append(dict(**key,metric=field,baseline=v[field][0],lo=lo,hi=hi,undefined=12000-len(vals)))
    for j,x in enumerate(starts[1:],1):
        rec=dict(**key,start=dates[x],end=dates[x+62],remaining_sessions=n-63)
        for k in ('eligible','fills','skips','W','L','E','positive','negative','net_sum','gaps'):
            rec['omitted_'+k]=v[k][0]-v[k][j]
        rec['omitted_net_per_original']=rec['omitted_net_sum']/v['eligible'][0]
        rec['undefined']=' '.join(k for k,z in v.items() if not np.isfinite(z[j]))
        for k,z in v.items():
            rec[k]=z[j] if np.isfinite(z[j]) else None
            rec['delta_'+k]=z[j]-z[0] if np.isfinite(z[j]) and np.isfinite(z[0]) else None
        all_windows.append(rec)
    vals=v['mean_eligible'][1:]
    assert np.isfinite(vals).all()
    summary.append(dict(**key,sessions=n,windows=len(vals),baseline=v['mean_eligible'][0],
        minimum=min(vals),median=median(vals),maximum=max(vals),positive=int((vals>0).sum()),
        fraction_positive=(vals>0).mean(),min_start=dates[starts[1+vals.argmin()]],min_end=dates[starts[1+vals.argmin()]+62]))
for label,rows,left,right in [('Full',full,end-1008,end),('Earlier',full,end-1008,end-504),
        ('Recent',full,end-504,end),('Reset',reset,end-504,end),('Development',reset,end-504,cut),('Validation',reset,cut,end)]:
    for side in ('Both','LONG','SHORT'): panel(label,rows,left,right,side)
assert summary[0]['windows']==946 and summary[9]['windows']==442
write('summary.csv',summary)
write('baseline.csv',baseline)
write('bootstrap.csv',boot)
for j in range(0,len(all_windows),650):
    write(f'windows-{j//650:02}.csv',all_windows[j:j+650])
print(len(all_windows),'panel windows')

lines=['Period|Side|Baseline %|Min %|Median %|Max %|Positive windows|Positive %',
       '|'.join(['---']*8)]
for r in summary:
    lines.append('|'.join([r['period'],r['side'],*[f'{r[k]:.4f}' for k in ('baseline','minimum','median','maximum')],
                           f"{r['positive']}/{r['windows']}",f"{100*r['fraction_positive']:.2f}"]))
(out/'tables.md').write_text('\n'.join(lines)+'\n')
# Independent ledger check, filtering by ISO dates and retaining whole trade outcomes.
original=[r for k in range(3) for r in read(f'full-{k}.csv')]
for w in all_windows:
    if w['period']!='Full' or w['side']!='Both': continue
    x=[r for r in original if not w['start']<=r['signal']<=w['end']]
    assert len(x)==w['eligible']
    assert abs(math.fsum(float(r['base_net']) for r in x)/len(x)-w['mean_eligible'])<1e-10
    if w['mean_eligible']<=0:
        slots=Counter()
        for r in x:
            if r['base_status']!='S': slots.update(range(ix[r['auction']],ix[r['base_exit']]+1))
        assert max(slots.values())==w['peak_slots']
