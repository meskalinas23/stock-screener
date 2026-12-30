import csv, hashlib, io, sys, datetime, urllib.request
from decimal import Decimal
from fractions import Fraction
from collections import Counter

URL='https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500&cosd=2022-03-01&coed=2026-12-18'
def download():
    print('UTC',datetime.datetime.now(datetime.timezone.utc).isoformat(),URL,flush=True)
    with urllib.request.urlopen(URL,timeout=45) as response:
        assert response.geturl()==URL
        return response.read(500000)

def classify(raw,calendar,export=None):
    assert len(calendar)==1207 and calendar==sorted(set(calendar))
    print('RAW',hashlib.sha256(raw).hexdigest(),len(raw))
    reader=csv.reader(io.StringIO(raw.decode('utf-8-sig')))
    assert next(reader) in (['observation_date','SP500'],['DATE','SP500'])
    levels={}
    reasons={}
    for d,v in reader:
        assert calendar[0]<=d<=calendar[-1] and d not in reasons
        reasons[d]='invalid'
        if v in ('','.'):
            reasons[d]='missing'
            continue
        x=Decimal(v)
        if not x.is_finite() or x<=0: continue
        assert d in calendar and -8<=x.as_tuple().exponent<=2 and x<10000000
        levels[d]=int(x*100000000)
        reasons[d]=''
    norm=''.join(f'{d},{levels.get(d,"")},{reasons.get(d,"absent")}\n' for d in calendar)
    print('NORMALIZED',hashlib.sha256(norm.encode()).hexdigest(),len(levels),min(levels,default=None),max(levels,default=None))
    values=[levels.get(d) for d in calendar]
    rows=[]
    prefix=[0]
    for i,(d,x) in enumerate(zip(calendar,values)):
        prefix.append(prefix[-1]+(x or 0))
        label='U'
        why=reasons.get(d,'absent')
        row=dict(date=d,close=Decimal(x)/10**8 if x else None)
        for n in (50,200):
            w=values[max(0,i+1-n):i+1]
            row['n'+str(n)]=sum(v is not None for v in w)
            row['sma'+str(n)]=Decimal(sum(w))/(n*10**8) if row['n'+str(n)]==n else None
        if row['n200']==200:
            a=prefix[-1]-prefix[-51]
            b=prefix[-1]-prefix[-201]
            label='B' if x*200>b and 4*a>b else 'R' if x*200<b and 4*a<b else 'N'
            c,f,g=row['close'],row['sma50'],row['sma200']
            assert label==('B' if min(c,f)>g else 'R' if max(c,f)<g else 'N')
        elif not why: why='warmup' if i<199 else 'incomplete_window'
        rows.append(dict(**row,regime=label,reason=why))
    if export:
        with open(export,'x',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
            writer.writeheader()
            writer.writerows(rows)
    labels=''.join(r['regime'] for r in rows[199:])
    print('CLASS',labels)
    print('COUNTS',dict(Counter(labels)))
    return labels
