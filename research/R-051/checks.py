"""Offline boundary and coverage checks for the SPX classifier."""
import datetime,contextlib,io
from spx import classify
dates=[str(datetime.date(2022,3,1)+datetime.timedelta(days=i)) for i in range(1207)]
def test(xs):
    data='DATE,SP500\n'+''.join(f'{d},{x}\n' for d,x in zip(dates,xs))
    with contextlib.redirect_stdout(io.StringIO()):
        return classify(data.encode(),dates)
assert test(range(1,1208))=='B'*1008
assert test(range(1207,0,-1))=='R'*1008
assert test([1]*1207)=='N'*1008
for bad in ['.',0,-1,'NaN']:
    x=[1]*1207
    x[199]=bad
    assert test(x)=='U'*200+'N'*808
print('Boundary and invalid-window checks passed')
