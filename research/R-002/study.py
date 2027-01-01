"""R-002. Run from baseline root. Local cache is private, outside checkout."""
import base64, csv, hashlib, io, json, re, tempfile, time, zlib, sys
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import pandas as pd
import exchange_calendars as xc
import yfinance as yf
import requests

cache = Path(tempfile.gettempdir())/'R002-prices-v1'
cache.mkdir(mode=0o700, exist_ok=True)
start, end = '2020-12-01', '2026-12-18'
days = xc.get_calendar('XNYS').sessions_in_range(start,end).strftime('%Y-%m-%d').tolist()
early, late = days[-1008], days[-504]
assert days[-1]==end and len(days)>1400
def sha(b):
    return hashlib.sha256(b).hexdigest()

def universe():
    local=Path(__file__).with_name('symbols.txt')
    file=local if local.exists() else cache/'symbols.txt'
    if not file.exists():
        for attempt in range(3):
            try:
                r=requests.get('https://en.wikipedia.org/wiki/List_of_S%26P_500_companies',
                               headers={'User-Agent':'StockScreenerResearch/1.0 (public historical study)'},timeout=20)
                r.raise_for_status()
                syms=pd.read_html(io.BytesIO(r.content),attrs={'id':'constituents'})[0]['Symbol']
                names=sorted(s.replace('.','-') for s in syms)
                assert 490<=len(set(names))==len(names)<=515
                file.write_text('\n'.join(names)+'\n')
                break
            except Exception as exc:
                print('list error',type(exc).__name__,flush=True)
                time.sleep(2**attempt)
    names=file.read_text().splitlines()
    assert len(set(names))==len(names) and all(re.fullmatch('[A-Z][A-Z0-9-]{0,9}',t) for t in names)
    return names

def get(t):
    path=cache/(t+'.csv')
    for attempt in range(3):
        try:
            if not path.exists():
                f=yf.download(t,start=start,end='2026-12-19',auto_adjust=True,progress=False,
                              threads=False,multi_level_index=False,timeout=10)
                f=f[['Open','High','Low','Close','Volume']].astype(float).sort_index()
                f.index=f.index.strftime('%Y-%m-%d')
                f=f.loc[f.index.isin(days)].dropna()
                f=f[(f.iloc[:,:4]>0).all(axis=1)&(f.Volume>=0)]
                assert len(f) and f.index.is_unique
                tmp=path.with_suffix('.tmp')
                tmp.write_text(f.to_csv(lineterminator='\n'))
                tmp.replace(path)
            return pd.read_csv(path,index_col=0,float_precision='round_trip'),sha(path.read_bytes())
        except Exception:
            time.sleep(1+attempt)
    return None,''

def trial(bars,s,p,target):
    stop=p*(1-s*.05)
    for j,(day,o,h,l,c) in enumerate(bars,1):
        bad,good=(l,h) if s==1 else (h,l)
        if s*(bad-stop)<=0:
            return 'L',day,100*s*((o if s*(o-stop)<=0 else stop)/p-1)-.1,j
        if s*(good-target)>=0:
            return 'W',day,100*s*(target/p-1)-.1,j
        if j==20:
            return 'E',day,100*s*(c/p-1)-.1,j
    return None

def scan(t,f,bound,counts):
    dates=f.index.tolist()
    n=len(f)
    if n<285:
        counts['short_history']+=1
        return []
    c=f.Close
    d=c.diff()
    def smooth(x):
        return x.ewm(alpha=1/7,min_periods=7).mean()
    rsi=(100-100/(1+smooth(d.clip(lower=0))/smooth(-d.clip(upper=0)))).to_numpy()
    ma=c.rolling(20).mean().to_numpy()
    w=2*c.rolling(20).std().to_numpy()
    vol=f.Volume.rolling(20).mean().to_numpy()
    c=c.to_numpy()
    bars=list(f.iloc[:,:4].itertuples(index=True,name=None))
    # As in backtest_hold_time, each fresh RSI crossing votes once, expiries abstain.
    def gate(i,s):
        votes=[]
        lo=max(0,i-344)
        for a in range(lo+20,i-21):
            if not (rsi[a]<30 and not rsi[a-1]<30 if s==1 else rsi[a]>70 and not rsi[a-1]>70):
                continue
            for j in range(a+1,a+21):
                assert j<i
                if s*(c[j]-ma[a])>=0:
                    votes.append(1)
                    break
                if s*(c[j]-c[a]*(1-s*.05))<=0:
                    votes.append(0)
                    break
        return bool(votes) and round(100*sum(votes)/len(votes),0)>=50
    first=max(260,dates.index(next((x for x in dates if x>=bound),dates[-1])))
    if first>=n-1:
        counts['no_window']+=1
        return []
    counts['screened']+=1
    counts['pre260']+=sum(x>=bound for x in dates[:260])
    counts['possible']+=n-1-first
    out=[]
    block=-1
    for i in range(first,n-1):
        if i<=block:
            counts['occupied']+=1
            continue
        counts['scanned']+=1
        p,m=c[i],ma[i]
        pct=(p-m)/m
        if pd.isna(rsi[i]) or vol[i]<300000:
            continue
        if rsi[i]<30 or p<m-w[i] or pct<=-.06:
            s=1
        elif rsi[i]>70 or p>m+w[i] or pct>=.06:
            s=-1
        else:
            continue
        if s*(m-p)/abs(p-p*(1-s*.05))<2:
            continue
        counts['before_gate']+=1
        if not gate(i,s):
            continue
        counts['passed']+=1
        b=bars[i+1:i+21]
        a=trial(b,s,p,m)
        if a is None:
            counts['unresolved']+=1
            continue
        block=i+a[3]
        if i+25>=n:
            counts['end_purge']+=1
            continue
        if dates[i]<'2026-01-01'<=dates[i+25]:
            counts['split_purge']+=1
            continue
        op=b[0][1]
        v=trial(b,s,op,m) if s*(m-op)>0 else ('S','',0,0)
        counts['matched']+=1
        out.append([t,dates[i],'LONG' if s==1 else 'SHORT',b[0][0],*a[:3],*v[:3]])
    return out

def main():
    print('BOUNDS',early,late,end,days[-26],len(days),datetime.now(timezone.utc),sys.version.split()[0],pd.__version__,yf.__version__,xc.__version__,flush=True)
    names=universe()
    print('UNIVERSE',','.join(names),flush=True)
    rows=[]
    coverage=[]
    counts=[Counter(),Counter()]
    for k,t in enumerate(names):
        f,h=get(t)
        if f is None:
            coverage.append([t,0])
        else:
            coverage.append([t,len(f),f.index[0],f.index[-1],len(set(days)-set(f.index)),h])
            for j,bound in enumerate((late,early)):
                rows.extend([[j]+r for r in scan(t,f,bound,counts[j])])
        if k%25==0:
            print('progress',k,len(rows),flush=True)
        if k==11 and not any(x[1] for x in coverage):
            print('No usable bars across first 12 symbols after 36 attempts')
            break
        time.sleep(.32)
    print('COUNTS',json.dumps(counts),flush=True)
    for name,data in [('coverage',coverage),('rows',rows),('sessions',days)]:
        raw=json.dumps(data,separators=(',',':')).encode()
        (cache/(name+'.json')).write_bytes(raw)
        encoded=base64.b64encode(zlib.compress(raw,9)).decode()
        print('DIGEST',name,len(data),sha(raw),len(encoded))
        for i in range(0,len(encoded),3000):
            print('DATA',name,i,encoded[i:i+3000])
if __name__=='__main__':
    main()
