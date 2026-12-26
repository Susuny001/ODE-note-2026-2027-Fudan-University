"""Short justifications beside a specific proof step, as in calculus-notes."""
import json
from functools import lru_cache
from pathlib import Path
from semantics import edited_lines, mappings

@lru_cache(None)
def guides():
    ret={}
    for path in sorted(Path('guides').glob('*.json')):
        for key,data in json.loads(path.read_text()).items():
            assert key not in ret,key
            rows=edited_lines(key,Path('transcripts',key+'.md').read_text())
            out=ret[key]={}
            for i,tag in data.items():
                n=int(i)
                assert any(r['env']=='proof' and r['start']<=n<=r['end'] for r in mappings()[key]),(key,n)
                text=rows[n-1].strip()
                assert text and tag and text.splitlines()[-1] not in out,(key,n)
                needle=text.splitlines()[-1].strip()
                assert sum(line.strip()==needle for raw in rows for line in raw.splitlines())==1,(key,n,'nonunique step')
                out[needle]=tag
    return ret

def annotated_steps(key,chunk):
    labels=guides().get(key,{})
    for line in chunk.splitlines(): yield line,labels.get(line.strip(),'')
