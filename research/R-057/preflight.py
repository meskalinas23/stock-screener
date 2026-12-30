"""R-057 offline preflight. Supply unchanged R-013 and R-054 directories."""
import csv,hashlib,sys,subprocess,tempfile,shutil
from pathlib import Path

archive,study=map(Path,sys.argv[1:])
out=Path(__file__).resolve().parent
assert __debug__
assert hashlib.sha256((study/'outputs.sha256').read_bytes()).hexdigest()=='bbdea95d0ae4c07c97d0dd19f9bb299bc3b18deb217e4b247bd5da465779e825'
with tempfile.TemporaryDirectory() as directory:
    root=Path(directory)
    for f in ('audit.py','inputs.sha256'):
        shutil.copyfile(study/f,root/f)
    hashes={f:h for h,f in (line.split() for line in (study/'outputs.sha256').read_text().splitlines())}
    for f in ('audit.py','inputs.sha256'):
        assert hashlib.sha256((root/f).read_bytes()).hexdigest()==hashes[f]
    subprocess.run([sys.executable,str(root/'audit.py'),str(archive)],check=True)
    for f,h in hashes.items():
        assert hashlib.sha256((root/f).read_bytes()).hexdigest()==h
    rows=[]
    for label,count in [('full',21),('reset',10)]:
        sub=[]
        for f in sorted(root.glob(label+'-*.csv')):
            with f.open() as fp:
                sub.extend(dict(schedule=label,**r) for r in csv.DictReader(fp)
                           if r['cohort']=='retained' and r['base_status']!='S')
        assert len(sub)==count
        if label=='reset': assert sum(r['signal']>='2026' for r in sub)==8
        rows.extend(sub)
    with (out/'archived-keys.csv').open('w',newline='') as fp:
        w=csv.DictWriter(fp,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    for f in ('tables.md','metrics.csv','intervals.csv','monthly.csv'):
        shutil.copyfile(root/f,out/('archived-'+f))
print('R-054 matched all hashes including retained 21 full and 8 reused validation')
