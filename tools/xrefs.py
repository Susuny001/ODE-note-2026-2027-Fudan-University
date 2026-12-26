"""Exact author-selected cross-references, shared by the print and web editions."""
from pathlib import Path
import re
from semantics import reading_text
from course_outline import reading_title

REF=re.compile(r'\[\[([A-Za-z][A-Za-z0-9-]*)\|([^\]\n]+)\]\]')
NOTE_RANGE=re.compile(r'(?<![A-Za-z0-9])N(\d\d)(?:\s*[-–—]\s*N?(\d\d))?(?!\d)')
SPECIAL={'annulus-counterexample':'环域反例','research-cubic':'三次系统的代数极限圈','stability-lab':'稳定性图解'}
def canonical(k):return {'N02':'N34','N03':'N35'}.get(k,k)
def explicit_refs(s):return list(dict.fromkeys(canonical(m[1]) for m in REF.finditer(s)))
def all_blocks(chapters):
    return {b['id']:b for c in chapters for b in c['topics']+c['homework']+[q for t in c['topics'] for q in t['examples']]}
def reference_graph(chapters):
    blocks=all_blocks(chapters)
    pages=[n for c in chapters for n in c['pages']]
    legal=set(blocks)|set(pages)|set(SPECIAL)
    graph={k:[] for k in legal}
    def add(origin,dest):
        if dest not in legal:raise ValueError(('unresolved exact cross-reference',origin,dest))
        if origin!=dest and origin not in graph[dest]:graph[dest].append(origin)
    for n in pages:
        raw=reading_text(n,Path('transcripts',n+'.md').read_text())
        for dest in explicit_refs(raw):add(n,dest)
        for m in NOTE_RANGE.finditer(REF.sub('',raw)):
            for i in range(int(m[1]),int(m[2] or m[1])+1):
                dest=canonical(f'N{i:02}')
                if dest in legal:add(n,dest)
    for k,b in blocks.items():
        for dest in explicit_refs(b['tex_body']):add(k,dest)
    return graph
def label_for(chapters,k):
    if k in SPECIAL:return SPECIAL[k]
    if re.fullmatch('N[0-9]{2}',k):return reading_title(k)+'（'+k+'）'
    b=all_blocks(chapters)[k]
    if re.fullmatch(r'h\d{2}',k):return '作业 '+k[1:]+' '+b['title']
    if k.startswith('e') and k[1:3].isdigit():return b['source']+' '+b['title']
    return b['title']
