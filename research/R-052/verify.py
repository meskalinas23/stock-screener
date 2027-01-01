"""Independent decimal reconciliation of daily exports, after audit.py."""
from pathlib import Path
from decimal import Decimal as D
import csv
root=Path(__file__).resolve().parent
def read(p):
    with p.open() as f:
        return list(csv.DictReader(f))
for schedule,count in [('Full',1008),('Reset',504)]:
    rows=[r for f in root.glob(schedule.lower()+'-*.csv') for r in read(f) if r['base_status']!='S']
    for arm in ('equal','sized'):
        days=[d for d in read(root/'daily.csv') if d['schedule']==schedule and d['arm']==arm]
        assert len(days)==count
        def size(r):
            return D(1) if arm=='equal' else D({'neutral':'0.5','bullish':'1','bearish':'0.1'}[r['regime']])
        for r in rows:
            assert abs(D(r[arm+'_pp'])-D(r['base_net'])*size(r)/100)<D('1e-12')
        for d in days:
            active=[r for r in rows if r['auction']<=d['date']<=r['base_exit']]
            assert len(active)==int(d['slots']) and sum(map(size,active))==D(d['gross_pct'])
        for key,prefix in [('signal','signal'),('base_exit','exit')]:
            level=peak=D(0)
            for d in days:
                value=sum(D(r['base_net'])*size(r)/100 for r in rows if r[key]==d['date'])
                level+=value
                peak=max(peak,level)
                assert abs(value-D(d[prefix+'_pp']))<D('1e-10')
                assert abs(peak-level-D(d[prefix+'_dd_pp']))<D('1e-10')
        print(schedule,arm,len(days),'verified')
