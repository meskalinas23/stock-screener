"""Extract only the six R-056 payload streams from an existing GitHub job log."""
import base64, hashlib, json, re, sys, zlib
from pathlib import Path

out=Path(__file__).resolve().parent
if not __debug__ or list(out.glob('snapshot-*.txt')):
    raise RuntimeError('Require assertions and a fresh evidence directory')
names=['versions','sessions','coverage','counts','rows','windows']
def unpack(lines):
    payload=[]
    for name in names:
        header,=[x for x in lines if x.startswith('DIGEST '+name+' ')]
        _,_,n,h,length=header.split()
        chunks=[x for x in lines if x.startswith('DATA '+name+' ')]
        offset=0
        parts=[]
        for line in chunks:
            _,_,pos,chunk=line.split()
            assert int(pos)==offset
            offset+=len(chunk)
            parts.append(chunk)
        assert int(length)==offset
        raw=zlib.decompress(base64.b64decode(''.join(parts),validate=True))
        assert hashlib.sha256(raw).hexdigest()==h and len(json.loads(raw))==int(n)
        payload.extend([header,*chunks])
    return '\n'.join(payload)+'\n'

if __name__=='__main__':
    lines=[re.sub(r'^\d{4}-\d\d-\d\dT\S+Z\s+','',l) for l in Path(sys.argv[1]).read_text(encoding='utf-8-sig').splitlines()]
    assert any(l.startswith('END056 503 ') for l in lines)
    payload=unpack(lines)
    for i in range(0,len(payload),700000):
        (out/f'snapshot-{i//700000:03}.txt').write_text(payload[i:i+700000])
