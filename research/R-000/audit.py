"""R-000. Run from the root of the result branch with Python 3.11+."""
import csv
import random
from collections import defaultdict
from pathlib import Path
from statistics import mean

def load(name):
    with open('reports/backtest_' + name + '.csv', encoding='utf8') as f:
        rows = list(csv.DictReader(f))
    keyed = {(r['ticker'], r.get('date') or r['date_flagged']): r for r in rows}
    assert len(keyed) == len(rows)
    return keyed

lab, rec, stops = map(load, ('lab', 'record', 'stops'))
cut = '2026-01-01'
keys = sorted(stops, key=lambda t: (t[1], t[0]))
assert lab.keys() == rec.keys() and stops.keys() <= lab.keys()
last = {}
for key in sorted(rec, key=lambda t: t[1]):
    ticker, date = key
    r = rec[key]
    assert date > last.get(ticker, '')
    last[ticker] = r['date_resolved']
    assert r['status'] == lab[key]['base_status']
    assert float(r['pnl_pct']) == float(lab[key]['base_pnl'])
for key in keys:
    s, l = stops[key], lab[key]
    assert l['turn_eligible'] == 'True' and s['direction'] == l['direction']
    assert s['base_status'] == l['base_status']
    assert abs(float(s['base_pnl']) + .1 - float(l['base_pnl'])) < .00501
    for rule in ['base','fixed','signal','three','atr15','retest']:
        if s[rule+'_status'] == 'skipped':
            continue
        entry, exit_ = s[rule+'_entry_date'], s[rule+'_exit_date']
        assert key[1] <= entry <= exit_ and (key[1] >= cut or exit_ < cut)
        sign = 1 if s['direction'] == 'LONG' else -1
        pnl = sign * (float(s[rule+'_exit']) / float(s[rule+'_entry']) - 1) * 100 - .1
        assert abs(pnl - float(s[rule+'_pnl'])) < .002

rules = 'base atr conf confatr turn turn_break turn_rsi turn_market turn_all fixed signal three atr15 retest'.split()
rng = random.Random(712)
def interval(nums):
    a = sorted(nums)
    return f'{a[int(.025*len(a))]:.2f} to {a[int(.975*len(a))]:.2f}' if a else 'NA'

def report(group, rule, months, draws):
    counts = defaultdict(int)
    returns = defaultdict(list)
    blocks = {m:[0,0,0,0.] for m in months}
    daily = defaultdict(float)
    last_exit = {}
    overlaps = 0
    detailed = rule+'_entry_date' in stops[group[0]]
    for key in group:
        ticker, date = key
        row = stops[key] if detailed else lab[key]
        status = row[rule+'_status']
        if status == 'skipped':
            continue
        assert status in ('win','loss','expired')
        pnl = float(row[rule+'_pnl']) - (0 if detailed else .10)
        counts[status] += 1
        returns[status].append(pnl)
        daily[date] += pnl
        b = blocks[date[:7]]
        b[0] += status == 'win'
        b[1] += status != 'expired'
        b[2] += 1
        b[3] += pnl
        if detailed:
            overlaps += row[rule+'_entry_date'] <= last_exit.get(ticker,'')
            last_exit[ticker] = max(last_exit.get(ticker,''),row[rule+'_exit_date'])
    w, l, e = [counts[t] for t in ('win','loss','expired')]
    n = w + l + e
    rates, avgs = [], []
    for sample in draws:
        wins, decided, fills, total = map(sum, zip(*(blocks[m] for m in sample)))
        if decided:
            rates.append(100*wins/decided)
        if fills:
            avgs.append(total/fills)
    peak = level = dd = 0
    for date in sorted(daily):
        level += daily[date]/100
        peak = max(peak,level)
        dd = max(dd,peak-level)
    def avg(k):
        return f'{mean(returns[k]):+.2f}' if returns[k] else 'NA'
    rate = f'{100*w/(w+l):.2f}' if w+l else 'NA'
    return (f'|{rule}|{len(group)}|{n}|{100*n/len(group):.1f}|{w}/{l}/{e}|{rate} [{interval(rates)}]|'
            f'{100*w/n:.2f}|{avg("win")}|{avg("loss")}|{sum(daily.values())/n:+.3f} [{interval(avgs)}]|'
            f'{dd:.3f}|{n/len(months):.1f}|{overlaps if detailed else "NA"}|')

print('# R-000 matched results')
print('Units are percentages except counts and fills per active month. See README.md for definitions.')
print('Raw / confirmation eligible / matched:',len(lab),sum(r['turn_eligible']=='True' for r in lab.values()),len(keys))
for val in (False,True):
    for side in ('All','LONG','SHORT'):
        group = [k for k in keys if (k[1]>=cut)==val and (side=='All' or stops[k]['direction']==side)]
        months = sorted({k[1][:7] for k in group})
        draws = [rng.choices(months,k=len(months)) for _ in range(2000)]
        print('\n##', 'Validation' if val else 'Development',side,group[0][1], 'to',group[-1][1],len(months),'active months\n')
        print('|Rule|Eligible|Filled|Fill %|W/L/E|Decided win [95%]|Targets/fills|Avg win|Avg loss|Net expectancy [95%]|DD proxy|Fills/mo|Overlap|')
        print('|---|'+'---:|'*12)
        for rule in rules:
            print(report(group,rule,months,draws))
