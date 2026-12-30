"""R-056 bounded acquisition. Run once on a clean standard Ubuntu runner."""
import base64, hashlib, json, math, platform, time, zlib
from collections import Counter
from datetime import datetime,timezone
import exchange_calendars as xc
import pandas as pd
import yfinance as yf

names=["A","AAPL","ABBV","ABNB","ABT","ACGL","ACN","ADBE","ADI","ADM","ADP","ADSK","AEE","AEP","AFL","AIG","AIZ","AJG","AKAM","ALB","ALGN","ALL","ALLE","AMAT","AMCR","AMD","AME","AMGN","AMP","AMT","AMZN","ANET","AON","AOS","APA","APD","APH","APO","APP","APTV","ARES","ATO","AVGO","AVY","AWK","AXON","AXP","AZO","BA","BAC","BALL","BAX","BBY","BDX","BE","BEN","BF-B","BG","BIIB","BKNG","BKR","BLK","BMY","BNY","BR","BRK-B","BRO","BSX","BX","BXP","C","CAH","CARR","CASY","CAT","CB","CBOE","CBRE","CCI","CCL","CDNS","CDW","CEG","CF","CFG","CHD","CHRW","CHTR","CI","CIEN","CINF","CL","CLX","CMCSA","CME","CMG","CMI","CMS","CNC","CNP","COF","COHR","COIN","COO","COP","COR","COST","CPAY","CPRT","CPT","CRH","CRL","CRM","CRWD","CSCO","CSGP","CSX","CTAS","CTSH","CVNA","CVS","CVX","D","DAL","DASH","DD","DDOG","DE","DECK","DELL","DG","DGX","DHI","DHR","DIS","DLR","DLTR","DOC","DOV","DOW","DPZ","DRI","DTE","DUK","DVA","DVN","DXCM","EBAY","ECHO","ECL","ED","EFX","EG","EIX","EL","ELV","EME","EMR","EOG","EQIX","EQT","ERIE","ES","ESS","ETN","ETR","EVRG","EW","EXC","EXE","EXPD","EXPE","EXR","F","FANG","FAST","FCX","FDS","FDX","FDXF","FE","FERG","FFIV","FICO","FIS","FISV","FITB","FIX","FLEX","FOX","FOXA","FRT","FSLR","FTNT","FTV","GD","GDDY","GE","GEHC","GEN","GEV","GILD","GIS","GL","GLW","GM","GNRC","GOOG","GOOGL","GPC","GPN","GRMN","GS","GWW","HAL","HAS","HBAN","HCA","HD","HIG","HII","HLT","HON","HONA","HOOD","HPE","HPQ","HRL","HSIC","HST","HSY","HUBB","HUM","HWM","IBKR","IBM","ICE","IDXX","IEX","IFF","ILMN","INCY","INTC","INTU","INVH","IP","IQV","IR","IRM","ISRG","IT","ITW","IVZ","J","JBHT","JBL","JCI","JKHY","JNJ","JPM","KDP","KEY","KEYS","KHC","KIM","KKR","KLAC","KMB","KMI","KO","KR","L","LDOS","LEN","LH","LHX","LII","LIN","LITE","LLY","LMT","LNG","LNT","LOW","LRCX","LULU","LUV","LVS","LYB","LYV","MA","MAA","MAR","MAS","MCD","MCHP","MCK","MCO","MDLZ","MDT","MET","META","MGM","MKC","MLM","MMM","MNST","MO","MPC","MPWR","MRK","MRNA","MRSH","MRVL","MS","MSCI","MSFT","MSI","MTB","MTD","MU","NCLH","NDAQ","NDSN","NEE","NEM","NFLX","NI","NKE","NOC","NOW","NRG","NSC","NTAP","NTRS","NUE","NVDA","NVR","NWS","NWSA","NXPI","O","ODFL","OKE","OKTA","OMC","ON","ORCL","ORLY","OTIS","OXY","P","PANW","PAYX","PCAR","PCG","PEG","PEP","PFE","PFG","PG","PGR","PH","PHM","PKG","PLD","PLTR","PM","PNC","PNR","PNW","PODD","PPG","PPL","PRU","PSA","PSX","PTC","PWR","PYPL","Q","QCOM","RCL","RDDT","REG","REGN","RF","RJF","RKT","RL","RMD","ROIV","ROK","ROL","ROP","ROST","RSG","RTX","RVTY","SBAC","SBUX","SCHW","SHW","SJM","SKYD","SLB","SMCI","SN","SNA","SNDK","SNPS","SO","SOLV","SPG","SPGI","SRE","STE","STLD","STT","STX","STZ","SW","SWK","SWKS","SYF","SYK","SYY","T","TDG","TDY","TEL","TER","TFC","TGT","TJX","TKO","TMO","TMUS","TPL","TPR","TRGP","TRMB","TROW","TRV","TSCO","TSLA","TSN","TT","TTWO","TWLO","TXN","TXT","TYL","UAL","UBER","UDR","UHS","ULTA","UNH","UNP","UPS","URI","USB","V","VEEV","VICI","VLO","VLTO","VMC","VMRK","VRSK","VRSN","VRT","VRTX","VST","VTR","VTRS","VYLR","VZ","WAB","WAT","WDAY","WDC","WEC","WELL","WFC","WM","WMB","WMT","WRB","WSM","WST","WTW","WY","WYNN","XEL","XOM","XYL","XYZ","YUM","ZBH","ZBRA","ZTS"]
cal=xc.get_calendar('XNYS',start='2010-01-01',end='2022-12-12')
all_days=cal.sessions.strftime('%Y-%m-%d').tolist()
days=all_days[all_days.index('2012-12-13')-512:]
assert days[512]=='2012-12-13' and days[-1]=='2022-12-12'
start=days[0]
split=days.index('2017-12-13')
assert len(set(names))==len(names)==503
def get(t):
    for attempt in range(1,4):
        try:
            f=yf.download(t,start=start,end='2022-12-13',auto_adjust=True,progress=False,
                          threads=False,multi_level_index=False,timeout=10)
            f=f[['Open','High','Low','Close','Volume']].astype(float).sort_index()
            f.index=f.index.strftime('%Y-%m-%d')
            f=f.loc[f.index.isin(days)].dropna()
            f=f[(f.iloc[:,:4]>0).all(axis=1)&(f.Volume>=0)]
            assert len(f) and f.index.is_unique
            return f,attempt
        except Exception:
            time.sleep(attempt)
    return None,3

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
        op=b[0][1]
        v=trial(b,s,op,m) if s*(m-op)>0 else ('S','',0,0)
        counts['matched']+=1
        out.append([t,dates[i],'LONG' if s==1 else 'SHORT',b[0][0],*a[:3],*v[:3],p,op,m,math.fsum(c[i-199:i+1]),i])
    return out


def emit(name,data):
    raw=json.dumps(data,separators=(',',':'),allow_nan=False).encode()
    enc=base64.b64encode(zlib.compress(raw,9)).decode()
    print('DIGEST',name,len(data),hashlib.sha256(raw).hexdigest(),len(enc))
    for i in range(0,len(enc),3000):
        print('DATA',name,i,enc[i:i+3000])

def main():
    versions=[datetime.now(timezone.utc).isoformat(),platform.python_version(),pd.__version__,yf.__version__,xc.__version__]
    print('START056',versions,start,len(days),flush=True)
    counts=[Counter() for _ in range(3)]
    coverage=[]
    rows=[]
    windows={}
    for k,t in enumerate(names):
        f,attempts=get(t)
        if f is None:
            coverage.append([t,attempts,0,[],None])
        else:
            missing=sorted(set(days)-set(f.index))
            coverage.append([t,attempts,len(f),missing,hashlib.sha256(f.to_csv(lineterminator='\n').encode()).hexdigest()])
            for j,(left,right) in enumerate([(512,len(days)),(512,split),(split,len(days))]):
                piece=f.loc[days[left-512]:days[right-1]]
                for r in scan(t,piece,days[left],counts[j]):
                    i=r[-1]
                    window=piece.iloc[i-19:i+21,:4]
                    if list(window.index)!=days[days.index(r[1])-19:days.index(r[1])+21]:
                        counts[j]['incomplete_window']+=1
                        continue
                    rows.append([j]+r[:-1])
                    key=t+'_'+r[1]
                    if key not in windows:
                        windows[key]=window.to_numpy().tolist()
        if k%25==0: print('PROGRESS056',k,len(rows),flush=True)
        if k==11 and not any(x[2] for x in coverage): break
        time.sleep(.32)
    for name,obj in [('versions',versions),('sessions',days),('coverage',coverage),('counts',counts),('rows',rows),('windows',windows)]:
        emit(name,obj)
    print('END056',len(coverage),len(rows))
if __name__=='__main__':
    main()
