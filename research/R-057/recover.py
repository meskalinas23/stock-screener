"""R-057. One anonymous read of the existing R-056 job. Never print raw log lines."""
import base64,hashlib,json,re,sys,urllib.error,urllib.request,zlib

url='https://api.github.com/repos/meskalinas23/stock-screener/actions/jobs/163408591968/logs'
names='versions sessions coverage counts rows windows'.split()
def verify(raw):
    lines=[re.sub(r'^\d{4}-\d\d-\d\dT\S+Z\s+','',l) for l in raw.decode('utf-8-sig').splitlines()]
    end,=[l for l in lines if l.startswith('END056 ')]
    result=[]
    sizes={}
    for name in names:
        header,=[l for l in lines if l.startswith('DIGEST '+name+' ')]
        _,_,n,h,length=header.split()
        parts=[]
        offset=0
        for l in lines:
            if l.startswith('DATA '+name+' '):
                _,_,position,chunk=l.split()
                assert int(position)==offset
                parts.append(chunk)
                offset+=len(chunk)
        assert offset==int(length)
        encoded=''.join(parts)
        data=zlib.decompress(base64.b64decode(encoded,validate=True))
        assert hashlib.sha256(data).hexdigest()==h
        sizes[name]=len(json.loads(data))
        assert sizes[name]==int(n)
        result.append(f'DIGEST {name} {int(n)} {h} {offset}')
        for i in range(0,offset,3000):
            result.append(f'DATA {name} {i} '+encoded[i:i+3000])
    assert sizes['coverage']==503 and sizes['counts']==3 and sizes['versions']==5
    assert end==f"END056 503 {sizes['rows']}"
    return '\n'.join(result+[end])+'\n'

if __name__=='__main__':
    if not __debug__: sys.exit(1)
    try:
        with urllib.request.urlopen(url,timeout=90) as response:
            raw=response.read(64000001)
        assert len(raw)<=64000000
        payload=verify(raw)
    except urllib.error.HTTPError as exc:
        sys.exit('R057_HTTP_'+str(exc.code))
    except Exception as exc:
        sys.exit('R057_INCOMPLETE_'+type(exc).__name__)
    print('R057_VERIFIED',len(payload),hashlib.sha256(payload.encode()).hexdigest())
    for l in payload.splitlines():
        if l.startswith(('DIGEST ','END056 ')): print(l)
    # Small payloads fit a single log. Larger verified streams require separate chunks.
    if len(payload)<600000:
        for l in payload.splitlines():
            if l.startswith('DATA '): print(l)
