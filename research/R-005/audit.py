"""R-005 fixed-key audit. Python 3.12. Pass the prior R-003 run0.txt path."""
import base64, csv, hashlib, json, random, sys, zlib
from collections import defaultdict
from pathlib import Path

out=Path(__file__).resolve().parent
prior=Path(sys.argv[1])
assert hashlib.sha256(prior.read_bytes()).hexdigest()=='d4eafd03ae02c45d817ee169cff24ff5a12c4b5af459ffc790a2b7dd1c22ad6b'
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
assert len(archive)==6150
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

def validate(rows):
    dates=universe["sessions"]
    seen=set()
    last={}
    side_last={}
    for r in sorted(rows,key=lambda x:x[2]):
        schedule,t,d,side,o=r[:5]
        assert len(r)==12 and 0<=r[11]<=100
        rsi=r.pop()
        passed=rsi<30 if side=='LONG' else rsi>70
        k=(schedule,t,d)
        assert k not in seen and side in ('LONG','SHORT')
        seen.add(k)
        j=ix[d]
        assert j>=len(dates)-(504 if schedule==0 else 1008) and o==dates[j+1]
        assert j+25<len(dates) and not d<'2026'<=dates[j+25]
        for p in (5,8):
            status,exit_day,net=r[p:p+3]
            if status=='S':
                assert p==8 and net==0 and exit_day==''
                r.append(0)
                continue
            assert status in ('W','L','E') and 1<=ix[exit_day]-j<=20
            assert status!='E' or ix[exit_day]==j+20
            key=(schedule,t,p)
            prior=last.get(key,'')
            r.append(int((d if p==5 else o)<=prior))
            last[key]=max(prior,exit_day)
        assert r[11]==0
        for p in (5,8):
            key=(schedule,t,p,passed)
            prior=side_last.get(key,'')
            r.append(int(r[p]!='S' and (d if p==5 else o)<=prior))
            side_last[key]=max(prior,r[p+1])

        reason=('LT30' if passed else 'GE30') if side=='LONG' else ('GT70' if passed else 'LE70')
        r.extend([rsi,passed,reason])
    write('keys.csv','schedule ticker signal side next_session close_status close_exit close_net open_status open_exit open_net close_overlap open_overlap group_close_overlap group_open_overlap rsi7 passed reason',rows)
    return [[r for r in rows if r[0]==s] for s in (0,1)]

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

def metrics(rows,p,arm,m):
    fills=[r for r in rows if r[p]!='S' and (arm=='All' or r[16]==(arm=='RSI'))]
    n=len(fills)
    w,l,e=[sum(r[p]==s for r in fills) for s in 'WLE']
    assert n==w+l+e
    pos=sum(r[p+2]>0 for r in fills)
    neg=sum(r[p+2]<0 for r in fills)
    def avg(test):
        x=[r[p+2] for r in fills if test(r)]
        return div(sum(x),len(x))
    total=sum(r[p+2] for r in fills)
    events=defaultdict(int)
    for r in fills:
        events[(r[2 if p==5 else 4],0)]+=1
        events[(r[p+1],1)]-=1
    peak=active=0
    for k in sorted(events):
        active+=events[k]
        peak=max(peak,active)
    return dict(eligible=len(rows),fills=n,skips=len(rows)-n,W=w,L=l,E=e,
        target_fill=div(100*w,n),target_eligible=100*w/len(rows),decided=div(100*w,w+l),
        positive=pos,negative=neg,positive_pct=div(100*pos,n),
        avg_target=avg(lambda r:r[p]=='W'),avg_stop=avg(lambda r:r[p]=='L'),
        avg_positive=avg(lambda r:r[p+2]>0),avg_negative=avg(lambda r:r[p+2]<0),
        mean_fill=div(total,n),mean_eligible=total/len(rows),net_sum=total,months=m,
        failed=sum(not r[16] for r in rows),active_months=len({r[2][:7] for r in fills}),
        per_active=div(n,len({r[2][:7] for r in fills})),empty_months=m-len({r[2][:7] for r in fills}),per_month=n/m,
        dd_signal=drawdown(fills,p,2),dd_exit=drawdown(fills,p,p+1),
        overlap=sum(r[11+int(p==8)] for r in fills),
        within_arm_overlap=sum(r[(11 if arm=='All' else 13)+int(p==8)] for r in fills),
        peak_slots=peak)
    
def bootstrap(rows,p,start,m):
    blocks=[[0]*7 for _ in range(m)]
    for r in rows:
        v=blocks[month(r[2])-start]
        v[0]+=1
        if r[p]!='S':
            for j in ([1,4] if r[16] else [1]):
                v[j]+=1
                v[j+1]+=int(r[p]=='W')
                v[j+2]+=r[p+2]
    rng=random.Random(5005)
    draws=[[],[],[]]
    for _ in range(12000):
        k,a,w,x,b,z,y=map(sum,zip(*rng.choices(blocks,k=m)))
        if b:
            draws[0].append(100*(z/b-w/a))
            draws[1].append(y/b-x/a)
        if k:
            draws[2].append((y-x)/k)
    result={}
    for key,x in zip(('target_fill','mean_fill','mean_eligible'),draws):
        x.sort()
        n=len(x)
        result[key+'_n']=n
        result[key+'_lo']=x[int(.025*n)] if n else None
        result[key+'_hi']=x[int(.975*n)-1] if n else None
    return result


stats=[]
diffs=[]
intervals=[]
for label,group,start,end in panels(*validate(rows)):
    for side in ('Both','LONG','SHORT'):
        rows=[r for r in group if side=='Both' or r[3]==side]
        if not rows: continue
        m=month(end)-month(start)+1
        for p,entry in [(8,'Open'),(5,'Close')]:
            key=dict(side=side,period=label,entry=entry)
            a,b,s=[metrics(rows,p,arm,m) for arm in ('All','RSI','Excluded')]
            assert a['fills']==b['fills']+s['fills']
            assert abs(b['mean_eligible']-a['mean_eligible']+s['mean_eligible'])<1e-9
            for arm,values in zip(('All','RSI','Excluded'),(a,b,s)):
                stats.append(dict(**key,arm=arm,**values))
            delta={k:b[k]-a[k] if b[k]!=None and a[k]!=None else None for k in
                   ('target_fill','target_eligible','mean_fill','mean_eligible','per_month','dd_signal','dd_exit')}
            for k in ('per_month','dd_signal','dd_exit'):
                delta[k+'_relative']=div(100*delta[k],a[k])
            delta['dd_warning']=any(b[k]>a[k]*1.10+1e-10 for k in ('dd_signal','dd_exit'))
            diffs.append(dict(**key,**delta))
            if m>1:
                intervals.append(dict(**key,months=m,**bootstrap(rows,p,month(start),m)))

for filename,records in [('metrics',stats),('changes',diffs),('intervals',intervals)]:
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
pan=table('Period|Side|Entry|Eligible|Fail RSI|Fills|Target/fill %|Net/fill %|Net/eligible %|Signal DD %|Exit DD %')
paired=table('Period|Side|Entry|Months|Target/fill Δ pp|Net/fill Δ pp|Net/eligible Δ pp')
for j,change in enumerate(diffs):
    a,b,s=stats[j*3:j*3+3]
    label=[change['period'],change['side'],change['entry']]
    if label[1]!='Both' and label[0] not in ('Full','Validation'): continue
    if label[2]=='Close' and label[0] not in ('Full','Validation'): continue
    if label[0].startswith('Reset2'): continue
    pan.append('|'.join(label+[str(a['eligible']),str(a['failed'])]+[
        render(a,k)+' → '+render(b,k) for k in ('fills','target_fill','mean_fill','mean_eligible','dd_signal','dd_exit')]))
    if label[0] not in ('Full','Earlier','Reset','Recent','Development','Validation'): continue
    item=next(x for x in intervals if [x['period'],x['side'],x['entry']]==label)
    paired.append('|'.join(label+[str(item['months'])]+[
        f"{render(change,k)} [{render(item,k+'_lo')}, {render(item,k+'_hi')}]" for k in ('target_fill','mean_fill','mean_eligible')]))
(out/'tables.md').write_text('## Matched results, control → mandatory RSI\n\n'+'\n'.join(pan)+'\n\n## Paired differences with 95% monthly intervals\n\n'+'\n'.join(paired)+'\n')
