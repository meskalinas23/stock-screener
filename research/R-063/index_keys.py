"""Generate the public decision index from the local audit ledgers."""
import csv,hashlib
from pathlib import Path
root=Path(__file__).resolve().parent
with (root/'keys.csv').open('w',newline='') as fp, (root/'local.sha256').open('w') as hashes:
    writer=csv.writer(fp,lineterminator='\n')
    writer.writerow(['schedule','archive_part','row_in_part','older','older_confirm','newer','newer_confirm','overlap_windows','reason','cohort'])
    for label,parts,expected in [('full',4,3704),('reset',3,2447)]:
        index=0
        for part in range(parts):
            f=root/f'{label}-{part}.csv'
            hashes.write(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+f.name+'\n')
            with f.open() as stream:
                for r in csv.DictReader(stream):
                    writer.writerow([label,index//1850,index%1850+1,r['older'],r['older_confirm'],r['newer'],r['newer_confirm'],r['overlap_windows'],r['reason'],r['cohort']])
                    index+=1
        assert index==expected
