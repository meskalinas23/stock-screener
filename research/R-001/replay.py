"""Frozen-key execution replay. Run from repository root with Python 3.11."""
import csv, hashlib, json, time, datetime, platform
from pathlib import Path
from collections import defaultdict
import yfinance as yf
import pandas as pd

root = Path(__file__).resolve().parent
source = Path('reports/backtest_stops.csv')
def digest(data):
    return hashlib.sha256(data).hexdigest()

def trial(bars, sign, price, target):
    stop = price * (1 - sign*.05)
    for j,(day,o,h,l,c) in enumerate(bars,1):
        adverse, favorable = (l,h) if sign==1 else (h,l)
        if sign*(adverse-stop)<=0:
            gap = sign*(o-stop)<=0
            return 'loss',day,sign*((o if gap else stop)/price-1)*100-.1,int(gap)
        if sign*(favorable-target)>=0:
            return 'win',day,sign*(target/price-1)*100-.1,0
        if j==20:
            return 'expired',day,sign*(c/price-1)*100-.1,0
    return ('missing','',None,0)

def replay(r, frame):
    day = r['date']
    sign = 1 if r['direction']=='LONG' else -1
    result = dict(ticker=r['ticker'], date=day, direction=r['direction'],
                  frozen=r['base_status'], frozen_net=r['base_pnl'], frozen_exit=r['base_exit_date'])
    empty = ('missing','',None,0)
    control = variant = empty
    result.update(open_date='', gap_pct='', close_revision_bp='', target_revision_bp='')
    if frame is not None and day in frame.index:
        i = frame.index.get_loc(day)
        window = frame.iloc[i-19:i+21] if i>=19 else frame.iloc[0:0]
        if len(window)==40 and (window>0).all().all():
            price = float(frame.iloc[i].Close)
            target = float(window.iloc[:20].Close.mean())
            bars = list(window.iloc[20:].itertuples(index=True,name=None))
            entry = bars[0][1]
            result.update(open_date=bars[0][0],gap_pct=100*sign*(entry/price-1),
                          close_revision_bp=10000*(price/float(r['base_entry'])-1),
                          target_revision_bp=10000*(target/float(r['base_target'])-1))
            control = trial(bars,sign,price,target)
            variant = trial(bars,sign,entry,target) if sign*(target-entry)>0 else ('skip','',0,0)
    for pre, values in [('c',control),('v',variant)]:
        for field,val in zip(('status','exit','net','gap_stop'),values):
            result[pre+'_'+field] = val
    return result

def main():
    with source.open() as f:
        signals=list(csv.DictReader(f))
    assert len({(r['ticker'],r['date']) for r in signals})==len(signals)==2400
    by=defaultdict(list)
    for r in signals:
        by[r['ticker']].append(r)
    rows=[]
    manifest=dict(source_sha256=digest(source.read_bytes()), provider='Yahoo Finance via yfinance, auto_adjust=True, daily OHLC',
                  start='2024-11-01',end_exclusive='2026-12-19',retrieved_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                  python=platform.python_version(),yfinance=yf.__version__,pandas=pd.__version__,tickers={})
    for k,t in enumerate(sorted(by)):
        frame=None
        for retry in range(3):
            try:
                x=yf.download(t,start=manifest['start'],end=manifest['end_exclusive'],auto_adjust=True,
                              progress=False,threads=False,multi_level_index=False)
                x=x[['Open','High','Low','Close']].astype(float).sort_index()
                x.index=x.index.strftime('%Y-%m-%d')
                if len(x) and x.index.is_unique and x.index[-1]<manifest['end_exclusive']:
                    frame=x
                    break
            except Exception:
                pass
            time.sleep(1+retry)
        manifest['tickers'][t]=None if frame is None else [len(frame),digest(frame.to_csv(float_format='%.12g',lineterminator='\n').encode())]
        rows.extend(replay(r,frame) for r in by[t])
        if k%50==0:
            print(k,len(by),len(rows),flush=True)
        time.sleep(.3)
    with (root/'pairs.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(sorted(rows,key=lambda r:(r['date'],r['ticker'])))
    manifest['pairs_sha256']=digest((root/'pairs.csv').read_bytes())
    (root/'manifest.json').write_text(json.dumps(manifest,indent=2,sort_keys=True)+'\n')

if __name__=='__main__':
    main()
