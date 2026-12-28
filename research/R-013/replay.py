"""R-013. Run from baseline root. Local cache is private, outside checkout."""
import math, struct
import base64, csv, hashlib, io, json, re, tempfile, time, zlib, sys
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import pandas as pd
import yfinance as yf

cache = Path(tempfile.gettempdir())/'R013-prices-v1'
cache.mkdir(mode=0o700, exist_ok=True)
start, end = '2020-12-01', '2026-12-18'
frozen=Path(__file__).with_name('frozen.json').read_bytes()
assert hashlib.sha256(frozen).hexdigest()=='233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb'
days=json.loads(frozen)['sessions']
early, late = days[-1008], days[-504]
assert days[-1]==end and len(days)>1400
def sha(b):
    return hashlib.sha256(b).hexdigest()

def universe():
    names=json.loads(frozen)['symbols']
    assert len(set(names))==len(names)==503 and all(re.fullmatch('[A-Z][A-Z0-9-]{0,9}',t) for t in names)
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
        out.append([t,dates[i],'LONG' if s==1 else 'SHORT',b[0][0],*a[:3],*v[:3],p,op,m,math.fsum(c[i-199:i+1]),i])
    return out

def main():
    print('BOUNDS',early,late,end,days[-26],len(days),datetime.now(timezone.utc),sys.version.split()[0],pd.__version__,yf.__version__,flush=True)
    names=universe()
    print('UNIVERSE',','.join(names),flush=True)
    rows=[]
    coverage=[]
    windows=[]
    counts=[Counter(),Counter()]
    for k,t in enumerate(names):
        f,h=get(t)
        if f is None:
            coverage.append([t,0])
        else:
            coverage.append([t,len(f),f.index[0],f.index[-1],len(set(days)-set(f.index)),h])
            used=set()
            for j,bound in enumerate((late,early)):
                for r in scan(t,f,bound,counts[j]):
                    rows.append([j]+r[:-1])
                    used.update(range(r[-1]-19,r[-1]+21))
            if used:
                # Disjoint runs of dates, indexed into frozen calendar, lossless OHLC.
                indexes=[days.index(f.index[q]) for q in sorted(used)]
                segments=[]
                for idx in indexes:
                    if not segments or idx!=sum(segments[-1]):
                        segments.append([idx,1])
                    else:
                        segments[-1][1]+=1
                raw=struct.pack('<%dd'%(4*len(used)),*f.iloc[sorted(used),:4].to_numpy().ravel())
                windows.append([t,segments,base64.b64encode(raw).decode()])
        if k%25==0:
            print('progress',k,len(rows),flush=True)
        if k==11 and not any(x[1] for x in coverage):
            print('No usable bars across first 12 symbols after 36 attempts')
            break
        time.sleep(.32)
    print('COUNTS',json.dumps(counts),flush=True)
    for name,data in [('coverage',coverage),('rows',rows),('sessions',days),('windows',windows)]:
        raw=json.dumps(data,separators=(',',':')).encode()
        (cache/(name+'.json')).write_bytes(raw)
        encoded=base64.b64encode(zlib.compress(raw,9)).decode()
        print('DIGEST',name,len(data),sha(raw),len(encoded))
        for i in range(0,len(encoded),3000):
            print('DATA',name,i,encoded[i:i+3000])
if __name__=='__main__':
    main()
