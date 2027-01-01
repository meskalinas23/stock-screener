"""R-006 paired targets. Python 3.12. Pass the prior R-005 payload.txt path."""
import base64, csv, hashlib, json, random, sys, zlib
from collections import defaultdict
from pathlib import Path

out=Path(__file__).resolve().parent
prior=Path(sys.argv[1])
assert hashlib.sha256(prior.read_bytes()).hexdigest()=='1d7cbfc01469052d1d3ad671c0d2379784554d36047e92672fd033e8336e7d98'
frozen=(out/'frozen.json').read_bytes()
assert hashlib.sha256(frozen).hexdigest()=='233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb'
universe=json.loads(frozen)
def decode(path):
    lines=path.read_text().splitlines()
    def payload(name):
        (meta,)=[x for x in lines if x.startswith('DIGEST '+name+' ')]
        _,_,n,h,size=meta.split()
        buf=''
        for x in lines:
            if x.startswith('DATA '+name+' '):
                _,_,offset,s=x.split()
                assert len(buf)==int(offset)
                buf+=s
        assert len(buf)==int(size)
        raw=zlib.decompress(base64.b64decode(buf,validate=True))
        assert hashlib.sha256(raw).hexdigest()==h
        obj=json.loads(raw)
        assert len(obj)==int(n)
        return obj
    dates=payload('sessions')
    assert len(dates)==1520 and dates==sorted(set(dates)) and dates[-1]=='2026-12-18'
    ix={d:j for j,d in enumerate(dates)}
    coverage=payload('coverage')
    assert len(coverage)==503 and all(n==len(dates)-ix[s] and end==dates[-1] for t,n,s,end,miss,h in coverage)
    rows=payload('rows')

    assert dates==universe['sessions'] and [r[0] for r in coverage]==universe['symbols']
    counts=json.loads(next(x[7:] for x in lines if x.startswith('COUNTS ')))
    for j,c in enumerate(counts):
        assert c['matched']==sum(r[0]==j for r in rows)
        assert c['matched']+c['split_purge']+c['end_purge']+c['unresolved']==c['passed']
    return rows,coverage,ix

def write(name,header,rows):
    with (out/name).open('w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(header.split())
        writer.writerows(rows)

archive,old_cov,_=decode(prior)
rows,cov,ix=decode(out/'payload.txt')
assert len(archive)==6151
write('manifest.csv','ticker bars first last missed sha256 old_sha256',
      [x+[y[-1]] for x,y in zip(cov,old_cov)])
print('Changed bar hashes',sum(x[-1]!=y[-1] for x,y in zip(cov,old_cov)))
print('Changed coverage',[(x[:-1],y[:-1]) for x,y in zip(cov,old_cov) if x[:-1]!=y[:-1]])
def keyed(seq,j):
    result={tuple(r[1:4]):r for r in seq if r[0]==j}
    assert len(result)==sum(r[0]==j for r in seq)
    return result
changes=[]
for j in (0,1):
    a,b=keyed(archive,j),keyed(rows,j)
    common=a.keys()&b.keys()
    print('Schedule, shared, lost, gained',j,len(common),len(a)-len(common),len(b)-len(common))
    for k in sorted(a.keys()^b.keys()):
        changes.append([j,*k,'prior_only' if k in a else 'new_only'])
    for p in (5,8):
        print('Entry column, status, exit, maximum abs pp, over .01 pp',p,
              sum(a[k][p]!=b[k][p] for k in common),sum(a[k][p+1]!=b[k][p+1] for k in common),
              max(abs(a[k][p+2]-b[k][p+2]) for k in common),
              sum(abs(a[k][p+2]-b[k][p+2])>.01 for k in common))
        for k in sorted(common):
            if a[k][p:p+2]!=b[k][p:p+2] or abs(a[k][p+2]-b[k][p+2])>.01:
                changes.append([j,*k,'close_change' if p==5 else 'open_change'])
write('drift.csv','schedule ticker date side reason',changes)

def month(d):
    return 12*int(d[:4])+int(d[5:7])-1

def panels(reset,full):
    yield 'Full',full,'2022-12','2026-12'
    yield 'Earlier',[r for r in full if r[2]<'2024-12-16'],'2022-12','2024-12'
    yield 'Recent',[r for r in full if r[2]>='2024-12-16'],'2024-12','2026-12'
    yield 'Reset',reset,'2024-12','2026-12'
    yield 'Development',[r for r in reset if r[2]<'2026'],'2024-12','2025-12'
    yield 'Validation',[r for r in reset if r[2]>='2026'],'2026-01','2026-12'
    for name,cohort,first in [('Full',full,2022),('Reset',reset,2024)]:
        for year in range(first,2027):
            yield name+str(year),[r for r in cohort if r[2][:4]==str(year)],str(year)+('-12' if year==first else '-01'),str(year)+'-12'

def div(x,y):
    return x/y if y else None

def drawdown(rows,p,date):
    daily=defaultdict(float)
    for r in rows:
        daily[r[date]]+=r[p+2]*.01
    peak=level=dd=0
    for day in sorted(daily):
        level+=daily[day]
        peak=max(level,peak)
        dd=max(dd,peak-level)
    return dd


from statistics import mean
from collections import Counter
from math import isclose

def check(rows):
    dates=universe['sessions']
    seen=set()
    last={}
    export=defaultdict(list)
    for r in sorted(rows,key=lambda r:r[2]):
        j,t,d,side,o=r[:5]
        assert len(r)==26 and side in ('LONG','SHORT') and j in (0,1)
        assert (j,t,d) not in seen
        seen.add((j,t,d))
        i=ix[d]
        assert i>=len(dates)-(504 if j==0 else 1008) and o==dates[i+1]
        assert i+25<len(dates) and not d<'2026'<=dates[i+25]
        sign=1 if side=='LONG' else -1
        assert sign*(r[19]-r[17])>=.1*r[17]-1e-9
        for k,p in enumerate((5,8)):
            entry,target,half=r[17+k],r[19],r[20+k]
            day=o if k else d
            stop=entry*(1-sign*.05)
            skipped=sign*(target-entry)<=0
            assert skipped==(r[p]=='S')==(r[p+6]=='S')
            if skipped:
                assert k and half is None
            else:
                assert half==entry+.5*(target-entry) and sign*(half-entry)>0
                assert r[p+7]<=r[p+1]
                assert r[p+6]=='W' or r[p:p+3]==r[p+6:p+9]
            item=[t,d,side,day,entry,target,half,stop,abs(target-entry) if not skipped else None,
                  abs(half-entry) if not skipped else None]
            for arm in (0,1):
                col=p+6*arm
                status,exit_day,net=r[col:col+3]
                price=r[22+k+2*arm]
                if skipped:
                    assert price is None and not exit_day and net==0
                    overlap=0
                    held=0
                else:
                    held=ix[exit_day]-i
                    assert 1<=held<=20 and status in ('W','L','E')
                    assert isclose(net,100*sign*(price/entry-1)-.1,abs_tol=1e-10)
                    if status=='W': assert price==(half if arm else target)
                    if status=='L': assert sign*(price-stop)<=0
                    if status=='E': assert held==20
                    key=(j,t,col)
                    overlap=int(day<=last.get(key,''))
                    last[key]=max(exit_day,last.get(key,''))
                    if not k: assert overlap==0
                item.extend([status,exit_day,price,net,held,overlap])
                r.append(overlap)
            export[j,k].append(item)
    for (j,k),records in export.items():
        write(('full' if j else 'reset')+('_open.csv' if k else '_close.csv'),
              'ticker signal side entry_day entry_quote sma20 halfway stop full_distance half_distance base_status base_exit base_price base_net base_bars base_overlap half_status half_exit half_price half_net half_bars half_overlap',records)
    return [[r for r in rows if r[0]==s] for s in (0,1)]

def percentile(values,q):
    if not values: return None
    return sorted(values)[int((len(values)-1)*q)]

def metrics(group,p,arm,m):
    c=p+arm*6
    fills=[r for r in group if r[c]!='S']
    n=len(fills)
    w,l,e=[sum(r[c]==s for r in fills) for s in 'WLE']
    assert n==w+l+e
    pos=sum(r[c+2]>0 for r in fills)
    neg=sum(r[c+2]<0 for r in fills)
    def avg(test):
        x=[r[c+2] for r in fills if test(r)]
        return div(sum(x),len(x))
    total=sum(r[c+2] for r in fills)
    events=Counter()
    rewards=[]
    realized=[]
    held=[]
    k=int(p==8)
    for r in fills:
        events[(r[4 if k else 2],0)]+=1
        events[(r[c+1],1)]-=1
        held.append(ix[r[c+1]]-ix[r[2]])
        rewards.append(abs((r[20+k] if arm else r[19])/r[17+k]-1)/.05)
        realized.append(r[c+2]/5)
    peak=active=0
    for key in sorted(events):
        active+=events[key]
        peak=max(peak,active)
    result=dict(eligible=len(group),fills=n,skips=len(group)-n,W=w,L=l,E=e,
        target_fill=div(100*w,n),target_eligible=100*w/len(group),decided=div(100*w,w+l),
        positive=pos,negative=neg,positive_pct=div(100*pos,n),
        W_nonpositive=sum(r[c]=='W' and r[c+2]<=0 for r in fills),
        avg_target=avg(lambda r:r[c]=='W'),avg_stop=avg(lambda r:r[c]=='L'),
        avg_positive=avg(lambda r:r[c+2]>0),avg_negative=avg(lambda r:r[c+2]<0),
        mean_fill=div(total,n),mean_eligible=total/len(group),net_sum=total,months=m,
        empty_months=m-len({r[2][:7] for r in fills}),per_month=n/m,
        dd_signal=drawdown(fills,c,2),dd_exit=drawdown(fills,c,c+1),
        overlap=sum(r[26+2*k+arm] for r in fills),peak_slots=peak,
        mean_bars=mean(held) if held else None)
    for name,values in [('gross_target_R',rewards),('realized_net_R',realized)]:
        for q in (10,25,50,75,90):
            result[name+str(q)]=percentile(values,q/100)
    return result

def bootstrap(group,p,start,m):
    blocks=[[0]*5 for _ in range(m)]
    for r in group:
        v=blocks[month(r[2])-start]
        v[0]+=1
        if r[p]!='S':
            v[1]+=1
            v[2]+=int(r[p+6]=='W')-int(r[p]=='W')
            v[3]+=int(r[p+8]>0)-int(r[p+2]>0)
            v[4]+=r[p+8]-r[p+2]
    rng=random.Random(6006)
    draws=[[],[],[],[]]
    for _ in range(12000):
        eligible,n,w,pos,x=map(sum,zip(*rng.choices(blocks,k=m)))
        if n:
            draws[0].append(100*w/n)
            draws[1].append(100*pos/n)
            draws[2].append(x/n)
        if eligible:
            draws[3].append(x/eligible)
    result={}
    for key,x in zip(('target_fill','positive_pct','mean_fill','mean_eligible'),draws):
        x.sort()
        n=len(x)
        result[key+'_n']=n
        result[key+'_lo']=x[int(.025*n)] if n else None
        result[key+'_hi']=x[int(.975*n)-1] if n else None
    return result

stats=[]
diffs=[]
intervals=[]
migrations=[]
for label,group,start,end in panels(*check(rows)):
    for side in ('Both','LONG','SHORT'):
        subset=[r for r in group if side=='Both' or r[3]==side]
        if not subset: continue
        m=month(end)-month(start)+1
        for p,entry in [(8,'Open'),(5,'Close')]:
            key=dict(side=side,period=label,entry=entry)
            a,b=[metrics(subset,p,arm,m) for arm in (0,1)]
            assert a['fills']==b['fills'] and a['peak_slots']>=b['peak_slots']
            for arm,values in zip(('Original','Half'),(a,b)):
                stats.append(dict(**key,arm=arm,**values))
            cells=defaultdict(list)
            for r in subset:
                cells[r[p]+r[p+6]].append(r)
            for cell,v in sorted(cells.items()):
                net=[r[p+8]-r[p+2] for r in v]
                migrations.append(dict(**key,transition=cell,count=len(v),
                    original_sum=sum(r[p+2] for r in v),half_sum=sum(r[p+8] for r in v),
                    delta_sum=sum(net),forgone=sum(-x for x in net if x<0),gained=sum(x for x in net if x>0),
                    positive_lost=sum(r[p+2]>0>=r[p+8] for r in v),
                    positive_gained=sum(r[p+8]>0>=r[p+2] for r in v),
                    earlier=sum(r[p+7]<r[p+1] for r in v),
                    earlier_forgone=sum(max(0,r[p+2]-r[p+8]) for r in v if r[p+7]<r[p+1])))
            delta={k:b[k]-a[k] if b[k]!=None and a[k]!=None else None for k in
                   ('target_fill','target_eligible','positive_pct','mean_fill','mean_eligible','mean_bars','dd_signal','dd_exit')}
            for k in ('dd_signal','dd_exit'):
                delta[k+'_relative']=div(100*delta[k],a[k])
            delta['dd_warning']=any(b[k]>a[k]*1.10+1e-10 for k in ('dd_signal','dd_exit'))
            diffs.append(dict(**key,**delta))
            if m>1:
                intervals.append(dict(**key,months=m,**bootstrap(subset,p,month(start),m)))

for filename,records in [('metrics',stats),('changes',diffs),('intervals',intervals),('migration',migrations)]:
    with (out/(filename+'.csv')).open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(records[0]),lineterminator='\n')
        writer.writeheader()
        for row in records:
            writer.writerow({k:round(v,6) if isinstance(v,float) else v for k,v in row.items()})

def render(row,k):
    v=row[k]
    return '—' if v is None else (str(v) if isinstance(v,int) else f'{v:.3f}')
def table(head):
    return [head,'|'.join(['---']*len(head.split('|')))]
pan=table('Period|Side|Entry|Eligible|Fills|Target/fill %|Positive %|Net/fill %|Net/eligible %|Signal DD %|Exit DD %|Bars')
paired=table('Period|Side|Entry|Months|Target/fill Δ pp|Positive Δ pp|Net/fill Δ pp|Net/eligible Δ pp')
for j,change in enumerate(diffs):
    a,b=stats[j*2:j*2+2]
    label=[change['period'],change['side'],change['entry']]
    if label[1]!='Both' and label[0] not in ('Full','Validation'): continue
    if label[2]=='Close' and label[0] not in ('Full','Validation'): continue
    if label[0].startswith('Reset2'): continue
    pan.append('|'.join(label+[str(a['eligible']),str(a['fills'])]+[
        render(a,k)+' → '+render(b,k) for k in ('target_fill','positive_pct','mean_fill','mean_eligible','dd_signal','dd_exit','mean_bars')]))
    if label[0] not in ('Full','Earlier','Reset','Recent','Development','Validation'): continue
    item=next(x for x in intervals if [x['period'],x['side'],x['entry']]==label)
    paired.append('|'.join(label+[str(item['months'])]+[
        f"{render(change,k)} [{render(item,k+'_lo')}, {render(item,k+'_hi')}]" for k in ('target_fill','positive_pct','mean_fill','mean_eligible')]))
(out/'tables.md').write_text('## Matched results, original → halfway\n\n'+'\n'.join(pan)+'\n\n## Paired differences with 95% monthly intervals\n\n'+'\n'.join(paired)+'\n')
