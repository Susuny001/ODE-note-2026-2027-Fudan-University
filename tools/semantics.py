"""Semantic boundaries checked against individual manuscript photographs (1-based lines)."""
import json
import re
from pathlib import Path
from functools import lru_cache
ENVS={'definition','theorem','proposition','corollary','lemma','example','proof','remark','note','property','assumption','conclusion','problem','exercise'}
@lru_cache(None)
def mappings():
    result={}
    for p in sorted(Path('semantics').glob('*.json')):
        for page, rows in json.loads(p.read_text()).items():
            if page in result: raise ValueError(f'{p}: repeated {page}')
            result[page]=rows
    return result

@lru_cache(None)
def edits():
    ret={}
    for p in sorted(Path('overrides').glob('*.json')):
        for key,v in json.loads(p.read_text()).items():
            if key in ret:raise ValueError(f'{p}: repeated {key}')
            ret[key]={int(i):line for i,line in v.items()}
    return ret

def edited_lines(key,body):
    lines=body.splitlines()
    for i,replacement in edits().get(key,{}).items():
        if not 1<=i<=len(lines) or not isinstance(replacement,str):raise ValueError((key,i))
        lines[i-1]=replacement
    return lines

def reading_text(key,body):return '\n'.join(edited_lines(key,body))

def split_typed(env,chunk):
    # A single original line can contain both the question and its written
    # solution. Use the same environment comments as content/, rather than
    # placing the entire answer inside an example box.
    pat=re.compile(r'^<!-- (\w+) -->[ \t]*$',re.M)
    pos=0
    for m in pat.finditer(chunk):
        part=chunk[pos:m.start()]
        if part.strip():
            if part.count('$$')%2:raise ValueError('in-line environment splits formula')
            yield env,part
        env=None if m[1]=='end' else m[1]
        if env is not None and env not in ENVS:raise ValueError('unknown environment '+env)
        pos=m.end()
    part=chunk[pos:]
    if part.strip():
        if part.count('$$')%2:raise ValueError('in-line environment splits formula')
        yield env,part

def source_segments(key,body):
    lines=edited_lines(key,body)
    rows=sorted(mappings().get(key,[]),key=lambda r:r['start']);pos=0
    for r in rows:
        a,b=r['start']-1,r['end'];env=r['env']
        if not (env in ENVS and pos<=a<b<=len(lines)): raise ValueError((key,r,pos,len(lines)))
        for env0,part in ((None,lines[pos:a]),(env,lines[a:b])):
            chunk='\n'.join(part)
            if chunk.count('$$')%2:raise ValueError((key,r,'split equation'))
            if chunk.strip():yield from split_typed(env0,chunk)
        pos=b
    chunk='\n'.join(lines[pos:])
    if chunk.count('$$')%2:raise ValueError((key,'split final equation'))
    if chunk.strip():yield from split_typed(None,chunk)
