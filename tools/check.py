"""Regression gates for the source-first, seven-chapter print and web editions.

Run at the repository root after building. A successful run requires the actual
PDF, TeX, raw transcriptions, authoritative sources and offline reader test.
Use --skip-reader only when running the independent print/data/geometry gates.
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

import fitz
from book import check_pdf, generate, source_paragraphs, text as tex_text
from semantics import ENVS, edited_lines, source_segments
from bisect import bisect_right
from course_outline import TOPIC_STARTS, reading_title
from build import assemble, prepare, GRAPH_JS
from source_reader import load_notes, source_ids, QUESTION_TITLES
from web import typeset, MATH

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument("--skip-reader",action="store_true")
args=parser.parse_args()

chapters,data,graph_ids=assemble()
prepare(chapters,data,graph_ids)
notes=load_notes()
topics=[b for c in chapters for b in c['topics']]
questions=[q for t in topics for q in t['examples']]
exercises=[q for c in chapters for q in c['homework']]
problem_ids={q['id'] for q in questions+exercises}
topic_ids={t['id'] for t in topics}
note_ids={f'N{i:02}' for i in range(4,48)}
expected_exams={f'e20-{i}' for i in range(1,11)} | {
    'e22-'+s for s in ['1a','1b','2','3','4','5','6a','6b','6c']}
expected_homework={f'h{i:02}' for i in range(1,25)}
assert len(chapters)==7 and len(topics)==26 and len(topic_ids)==26
assert len(exercises)==24 and len(questions)==19
assert {q['id'] for q in questions}==expected_exams
assert {q['id'] for q in exercises}==expected_homework
assert set(data)==topic_ids|problem_ids
assert set(notes)==note_ids
assert set(graph_ids)=={b['id'] for b in data.values() if b['figure']}
assert len(graph_ids)==len(set(graph_ids))
assert all(t['figure'] for t in topics)
assert problem_ids==set(QUESTION_TITLES), 'neutral titles must cover all problems'

# Fixed assignment map, independent of the build's first-related-ID convention.
chapter_spec=[
    ('初值问题与线性微分方程',4,17,'picard gronwall fundamental scalar floquet','h01 h02 h03 h16 h17 h18 h19'),
    ('自治系统与相平面',18,25,'flow polar portrait pendulum','h04 h05 h06 h07 h08'),
    ('闭轨线、极限环与零解稳定性',26,37,'predator sir cycle dulac hopf stability energy lyapunov','h20 h21 h22 h23 h24'),
    ('神经网络、一次近似与同步',38,40,'neural linearize sync',''),
    ('补记：Jordan 标准型与矩阵指数',41,47,'jordan exponential','h09 h10 h11 h12 h13 h14'),
    ('期末补充：差分方程与迭代',0,-1,'recurrence logistic','h15'),
    ('期末补充：复变函数与留数',0,-1,'laurent residue',''),
]
exam_owner=dict(
    zip(['e20-'+str(i) for i in range(1,11)],
        'recurrence stability laurent residue pendulum hopf logistic predator energy neural'.split(),strict=True))
exam_owner.update(zip(['e22-'+s for s in ['1a','1b','2','3','4','5','6a','6b','6c']],
                      'laurent residue lyapunov linearize hopf cycle sir sir sir'.split(),strict=True))
hw_owner=dict(zip([f'h{i:02}' for i in range(1,25)],
                  'picard fundamental fundamental pendulum portrait portrait portrait portrait exponential exponential jordan jordan exponential exponential recurrence scalar floquet scalar scalar cycle dulac dulac cycle stability'.split(),strict=True))
for i,(ch,spec) in enumerate(zip(chapters,chapter_spec,strict=True),1):
    title,a,z,ts,hs=spec
    assert ch['id']==f'ch{i}' and ch['title']==title,(ch['id'],title)
    assert ch['pages']==[f'N{k:02}' for k in range(a,z+1)],ch['id']
    assert [t['id'] for t in ch['topics']]==ts.split(),ch['id']
    assert [q['id'] for q in ch['homework']]==hs.split(),ch['id']
    for t in ch['topics']:
        for q in t['examples']:
            assert exam_owner[q['id']]==t['id']==q['related'][0],q['id']
    for q in ch['homework']:
        assert hw_owner[q['id']]==q['related'][0],q['id']
    for t in ch['topics']:
        assert len(t.get('notes',[]))==len(set(t.get('notes',[]))),t['id']
        assert set(t.get('notes',[]))<=note_ids,t['id']
        expected_apps={q['id'] for q in questions+exercises if t['id'] in q['related'][1:]}
        assert set(t['applications'])==expected_apps,t['id']
        assert not t['related'], 'avoid vague chapter-wide recommendations: '+t['id']
for q in questions+exercises:
    key=q['id']
    assert q['related'] and set(q['related'])<=topic_ids and len(set(q['related']))==len(q['related']),key
    assert q['body'].count('### 解答')==1,key
    statement,solution=q['body'].split('### 解答')
    assert len(statement.strip())>=12 and len(solution.strip())>=32,key
    if key.startswith('e'):
        year='20'+key[1:3]
        n=re.match(r'e\d+-(\d+)',key)[1]
        assert year in q['source'] and re.search(r'第\s*'+n+r'\s*题',q['source']),key

# Source corpus is immutable, original pages are not substituted with summaries.
raw_notes=sorted(Path('数学复习/笔记').glob('*.jpg'))
raw_hw=sorted(Path('数学复习/作业').glob('*.jpg'))
assert len(raw_notes)==47 and len(raw_hw)==15
assert not Path('transcripts/N01.md').exists(),'campus notice must not enter course book'
for earlier,canonical in [('N02','N34'),('N03','N35')]:
    a=Path('transcripts',earlier+'.md')
    b=Path('transcripts',canonical+'.md')
    assert a.exists() and b.exists()
    assert a.read_text().strip()==b.read_text().strip() or canonical in a.read_text(),(earlier,canonical)
hw_pages=set()
for q in exercises:
    for a,z in re.findall(r'H(\d\d)(?:\s*[-–—]\s*H?(\d\d))?',q['source']):
        hw_pages.update(range(int(a),int(z or a)+1))
assert hw_pages==set(range(1,16)),hw_pages

for n in sorted(note_ids):
    p=Path('transcripts',n+'.md')
    raw=p.read_text().strip()
    assert len(raw)>100,(n,'empty/fragmentary transcription')
    assert notes[n]['file']==raw_notes[int(n[1:])-1],n
    assert notes[n]['body'].strip()==raw,n
    assert '本页暂未完成转录' not in raw and '待转录' not in raw,n
    masked=MATH.sub('',raw)
    assert '$' not in masked,(n,'unpaired math delimiter')
    assert re.search(r'[\u4e00-\u9fff]{2}',raw),n

# Verify the actual formula renderer, not a count of literal dollar signs.
# All note and method expressions must render; a fallback to raw math is failure.
clean_notes={n:dict(note,body='\n'.join(edited_lines(n,note['body']))) for n,note in notes.items()}
rendered=typeset(data,clean_notes)
math=rendered[0] if isinstance(rendered,tuple) else rendered
for n,note in clean_notes.items():
    assert not re.search(r'【(?:补证|补注|原图|原稿|疑读)|（(?:红注|蓝注)|^---$',note['body'],re.M),(n,'editorial transcription label remains in normal reading body')
all_math={f for b in list(data.values())+list(clean_notes.values()) for f in MATH.findall(b['body'])}
assert not (all_math-set(math)),('unrendered formulas',list(all_math-set(math))[:10])

template={
    'elegantbook.cls':'d2cdb802b3de46b1d659d1a8eb36979aecd761402d3e95296936f433f97549eb',
    'figure/cover.jpg':'0748354f5d61633f9032dab0a4a6774cb91cf1a0fc5892cc52d73a47a4552a0b',
    'figure/logo-blue.png':'9242497daa6f51011bb80b0cdde13d85d88539a4b5878218b439062ae195142d',
    '数学复习/2020FinalExam.pdf':'c1579971b7fad125f9d3dd4d25b8259a85875fa5a0d8ef71c9b7d7e956334dfd',
    '数学复习/2022FinalExamA.pdf':'a4074b2f710a754c7b9ad66179445dcab30f83b7d719512d8533b7b9f4fd837d',
}
for filename,digest in template.items():
    assert hashlib.sha256(Path(filename).read_bytes()).hexdigest()==digest,filename

tex=Path('book.tex').read_text()
assert '\n'.join(generate(chapters))+'\n'==tex,'book.tex is not the current generated source'
assert re.search(r'\\documentclass\[.*?\]\{elegantbook\}',tex)
for command,expected in {
    r'\maketitle':1,r'\tableofcontents':1,r'\chapter{':7,
    r'\begin{problemset}':sum(bool(c['homework']) for c in chapters),
}.items():
    assert tex.count(command)==expected,(command,tex.count(command),expected)
# The print edition must actually show course examples and proofs, not only
# reference them in a table of contents or quote the literal word "证明".
assert tex.count(r'\begin{example}')>=19+sum(
    len(re.findall(r'^### (?:课堂|补充)?例题[\s·]+',t['tex_body'],flags=re.M)) for t in topics
), 'method examples missing'
proofs=re.findall(r'\\begin\{proof\}(?:\[[^\]]*\])?(.*?)\\end\{proof\}',tex,re.S)
assert len(proofs)>43 and len(proofs)==tex.count(r'\begin{proof}')==tex.count(r'\end{proof}')
assert all(p.strip() for p in proofs), 'empty proof environment'

# Split on primary body destinations (aliases and unrelated commands ignored).
primary=note_ids|topic_ids|problem_ids|{c['id'] for c in chapters}
pattern=r'\\(?:hypertarget\{|hypersetup\{next-anchor=)([A-Za-z0-9-]+)\}'
found=[m for m in re.finditer(pattern,tex) if m[1] in primary]
keys=[m[1] for m in found]
assert set(keys)==primary,(primary-set(keys),set(keys)-primary)
assert len(keys)==len(set(keys)),'duplicate body destinations'
positions={m[1]:m.start() for m in found}
segments={m[1]:tex[m.start():next_m.start() if next_m else len(tex)] for m,next_m in
          zip(found,found[1:]+[None],strict=True)}

def link_exists(segment,dest):
    return bool(re.search(r'\\(?:hyperlink|hyperref)\{'+re.escape(dest)+r'\}',segment))
from xrefs import reference_graph, explicit_refs, SPECIAL
xgraph=reference_graph(chapters)
for target,origins in xgraph.items():
    if target in SPECIAL:continue
    for origin in origins:
        if target not in segments or origin not in segments:continue
        assert link_exists(segments[target],origin),(target,origin,'missing exact backlink')
for q in questions+exercises:
    raw=q['tex_body']
    refs=explicit_refs(raw)
    assert refs,(q['id'],'no precise reference in expanded answer')
    for target in refs:assert link_exists(segments[q['id']],target),(q['id'],target,'missing inline citation')
    assert len(q['body'].split('### 解答')[1].strip())>=150,(q['id'],'solution still abbreviated')
    for tag in re.findall(r'^<!-- guide (.+?) -->$',raw,re.M):
        assert r'\ProofGuide{'+tex_text(tag)+'}' in segments[q['id']] or '['+tex_text(tag)+']' in segments[q['id']],(q['id'],tag,'missing proof step label')
print(f'Precise citations: {sum(map(len,xgraph.values()))} checked.')
for i,ch in enumerate(chapters):
    start=positions[ch['id']]
    stop=positions[chapters[i+1]['id']] if i+1<len(chapters) else len(tex)
    ordered=[positions[n] for n in ch['pages']]
    assert ordered==sorted(ordered) and all(start<p<stop for p in ordered),ch['id']
    methods={t['id'] for t in ch['topics']}
    for t in ch['topics']:
        tid=t['id']
        assert start<positions[tid]<stop,tid
        for n in t['notes']:
            assert link_exists(segments[tid],n),(tid,n,'method to source')
            assert link_exists(segments[n],tid),(n,tid,'source to method')
        local_notes=[positions[n] for n in t['notes'] if n in ch['pages']]
        if t.get('placement'):
            assert tid=='cycle' and t['placement']=='N28'
            assert positions['N28']<positions[tid]<positions['N29'],(tid,'annulus supplement outside annulus section')
        elif local_notes:
            assert max(local_notes)<positions[tid],(tid,'method is before the source it teaches')
        for q in t['examples']:
            k=q['id']
            assert positions[tid]<positions[k]<stop,k
            between=[positions[m] for m in methods if positions[m]>positions[tid]]
            assert not between or positions[k]<min(between),(k,'exam separated from its method')
    nonhw=[positions[k] for k in ch['pages']+[t['id'] for t in ch['topics']]
           +[q['id'] for t in ch['topics'] for q in t['examples']]]
    for q in ch['homework']:
        assert max(nonhw)<positions[q['id']]<stop,(q['id'],'not chapter-end')
for q in questions+exercises:
    outer='exercise' if q['id'].startswith('h') else 'example'
    assert segments[q['id']].count(r'\begin{'+outer+'}')==1,(q['id'],'missing/wrong question environment')
    assert r'\begin{proof}' in segments[q['id']] and r'\end{proof}' in segments[q['id']],(q['id'],'missing real proof/solution environment')
    for tid in q['related']:
        assert link_exists(segments[q['id']],tid),(q['id'],tid,'question to method')
        assert link_exists(segments[tid],q['id']),(tid,q['id'],'method to question')


# Source documents must be organized by their mathematics, not by the camera's image breaks.
expected_sections=[]
for ch in chapters:
    if ch['pages']:
        expected_sections.extend(TOPIC_STARTS[n] for n in ch['pages'] if n in TOPIC_STARTS)
    else:
        expected_sections.extend(t['title'] for t in ch['topics'])
actual_sections=re.findall(r'^\\section\{([^\n]+)\}$',tex,re.M)
assert actual_sections==[tex_text(t) for t in expected_sections],('reading sections',actual_sections,expected_sections)
headings=re.findall(r'^\\(?:chapter|section|subsection)\*?\{([^\n]+)\}$',tex,re.M)
bad_heading=re.compile(r'(?:课堂)?原稿\s*(?:\\,\s*)?N\d\d|^N\d\d(?:\b|\s)|^手稿\s*N\d\d')
assert not any(bad_heading.search(h) for h in headings), 'raw source IDs masquerade as mathematical headings'
for n in sorted(note_ids):
    section_heading=re.findall(r'^\\section\{([^\n]+)\}$',segments[n],re.M)
    expected=[tex_text(TOPIC_STARTS[n])] if n in TOPIC_STARTS else []
    assert section_heading==expected,(n,section_heading,expected)
    assert r'手稿 '+n in segments[n],(n,'not identified as source')
assert reading_title('N05')==reading_title('N06')==reading_title('N07')
assert not any(r'\section{' in segments[n] for n in ('N06','N07')), 'cross-page proof fractured'

# Verify each independently annotated interval from its original physical lines.
# No reliance on semantic_source's own begin/end generator: inspect the actual
# book.tex anchor segment, require exact content and env sequence for all ranges.
semantic_files=sorted(Path('semantics').glob('*.json'))
assert semantic_files,'missing manual source annotations'
semantic_rows={}
for f in semantic_files:
    for n,rows in json.loads(f.read_text()).items():
        assert n in note_ids and n not in semantic_rows,(f,n,'duplicate/out-of-scope annotations')
        assert isinstance(rows,list),(f,n)
        semantic_rows[n]=rows
assert set(semantic_rows)==note_ids,('missing semantic pages',note_ids-set(semantic_rows))
env_tag=re.compile(r'\\(begin|end)\{('+'|'.join(map(re.escape,sorted(ENVS)))+r')\}')
# Get real TeX environment extents globally. A continued proof may cross a source
# anchor without printing a second proof heading; the correct environment is
# then open before the later page and closes after it.
env_stack=[]
env_extents=[]
for m in env_tag.finditer(tex):
    op,kind=m.groups()
    if op=='begin':
        env_stack.append((kind,m.start(),m.end()))
    else:
        assert env_stack and env_stack[-1][0]==kind,('unbalanced real TeX env',m.group(),env_stack[-3:])
        kind,start,body_start=env_stack.pop()
        assert tex[body_start:m.start()].strip(),('empty environment',kind,start)
        env_extents.append((kind,start,body_start,m.start(),m.end()))
assert not env_stack,('unclosed real TeX env',env_stack)
checked_rows=0
skipped_clean_rows=0
seen_extents=set()
for n in sorted(note_ids):
    rows=semantic_rows[n]
    original=Path('transcripts',n+'.md').read_text()
    lines=original.splitlines()
    edited=edited_lines(n,original)
    assert rows==sorted(rows,key=lambda r:r['start']),n
    prev=0
    matchpos=0
    for r in rows:
        a,b,e=r['start'],r['end'],r['env']
        assert 1<=a<=b<=len(lines) and a>prev and e in ENVS,(n,r,prev)
        assert set(r)<={'start','end','env','label'},(n,r)
        raw='\n'.join(lines[a-1:b])
        assert (raw.strip() or '\n'.join(edited[a-1:b]).strip()) and raw.count('$$')%2==0,(n,r,'empty or split display; blank original line must hold a completed proof')
        assert '\n'.join(lines[:a-1]).count('$$')%2==0,(n,r,'starts within original display')
        assert '\n'.join(lines[:b]).count('$$')%2==0,(n,r,'ends within original display')
        prev=b
        # Edits directly replace the original physical line, keeping its mapping.
        # An entire redundant interval may intentionally disappear (e.g. second
        # recital of Gronwall), but must never produce an empty theorem or proof.
        cleaned='\n'.join(edited[a-1:b])
        assert cleaned.count('$$')%2==0,(n,r,'edited lines split display')
        if not cleaned.strip():
            skipped_clean_rows+=1
            continue
    for e,cleaned in source_segments(n,original):
        if e is None:continue
        printable=list(source_paragraphs(cleaned,n if e=='proof' else None))
        assert printable and all(line.strip() for line in printable),(n,e)
        # Match every actual body line in order in its own source anchor, not
        # only the first phrase, and insist that it lies inside the right env.
        # A visual annotation may attach after a line without altering its text.
        extent=None
        for line in printable:
            segment=segments[n]
            at=segment.find(line,matchpos)
            if at<0 and line.startswith(r'\NoteFormula{') and line.endswith('}'):
                # Annotated displayed formulas may be wrapped by a different
                # helper, but the exact formula payload must remain.
                payload=line[len(r'\NoteFormula{'):-1]
                at=segment.find(payload,matchpos)
                width=len(payload)
            else:
                width=len(line)
            assert at>=0,(n,e,'edited source line missing in anchor',line[:120])
            absolute=positions[n]+at
            valid=[x for x in env_extents if x[0]==e and x[2]<=absolute and absolute+width<=x[3]]
            assert valid,(n,e,'content outside its typed semantic environment',line[:120])
            if extent is None:
                extent=min(valid,key=lambda x:x[4]-x[1])
            assert extent in valid,(n,e,'one typed segment split into unrelated environments')
            matchpos=at+width
        checked_rows+=1
        seen_extents.add(extent)
# Every real note-origin environment must correspond to at least one retained
# semantic interval, not a surplus blank/decorative box.
for extent in env_extents:
    kind,begin,_,_,_=extent
    body_owner=keys[bisect_right([positions[k] for k in keys],begin)-1] if begin>=positions[keys[0]] else None
    if body_owner in note_ids:
        assert extent in seen_extents,(body_owner,kind,'unmapped or superfluous semantic environment')
# Critical assessed content must have substantive typed environments on the
# correct original page. These checks guard a vacuous or mislabelled JSON.
def source_contains(n,kind,words):
    lines=Path('transcripts',n+'.md').read_text().splitlines()
    return any(r['env']==kind and all(w in '\n'.join(lines[r['start']-1:r['end']]) for w in words)
               for r in semantic_rows[n])
checkpoints=[
 ('N05','theorem',('存在唯一',)),
 ('N05','proof',('第一步','第二步','第三步')),
 ('N06','proof',('第四步',)),
 ('N07','proof',('第五步','唯一性')),
 ('N09','definition',('线性相关',)),
 ('N09','proposition',('基本解方阵存在',)),
 ('N09','proof',('存在唯一性',)),
 ('N34','definition',('沿着系统','导数')),
 ('N34','theorem',('定理一','稳定')),
 ('N34','theorem',('定理二','渐近稳定')),
 ('N34','theorem',('定理三','不稳定')),
 ('N37','example',('阻尼单摆',)),
 ('N37','theorem',('轨线','渐近稳定')),
 ('N37','proof',('K–B','渐近稳定')),
 ('N39','theorem',('渐近稳定','正实部')),
 ('N39','example',('零解','稳定性')),
 ('N39','proof',('一次近似系统','渐近稳定')),
]
for n,e,words in checkpoints:
    assert source_contains(n,e,words),(n,e,words,'missing critical semantic classification')


assert all(not edited_lines('N07',Path('transcripts/N07.md').read_text())[i-1].strip()
           for i in range(15,21)), 'repeated Gronwall statement still printed on N07'
n08rows=semantic_rows['N08']
assert [(r['start'],r['end'],r['env']) for r in n08rows]==[(2,3,'theorem'),(5,9,'proof'),(11,12,'proposition'),(13,17,'proof')], 'Gronwall and same-page initial-value isomorphism not grouped correctly'
assert '连续函数' in clean_notes['N08']['body'] and r'\psi(t)\ge0' in clean_notes['N08']['body']
assert '结论成立' in clean_notes['N08']['body']

# Every formal statement already present in the previous edition must remain
# a genuine definition/theorem/etc. under its own method, not disappear or
# become a generic prose paragraph. A renamed topic does not exempt its content.
FORMAL_BASELINE={'cycle': [('definition', '闭轨与极限环'), ('corollary', '无奇点环域内的周期轨')],
 'dulac': [('theorem', 'Bendixson 判据')],
 'energy': [('definition', '首次积分')],
 'exponential': [('definition', '矩阵指数')],
 'floquet': [('definition', '单周期转移矩阵与 Floquet 乘子')],
 'flow': [('definition', '积分曲线与相轨线')],
 'fundamental': [('definition', '基本解矩阵'), ('theorem', 'Liouville 公式')],
 'gronwall': [('theorem', 'Gronwall 积分不等式')],
 'hopf': [('definition', '超临界 Hopf 分叉的标准形')],
 'jordan': [('definition', 'Jordan 链')],
 'laurent': [('theorem', 'Laurent 展开')],
 'linearize': [('theorem', '一次近似稳定性判据')],
 'logistic': [('proposition', '不动点的局部判据')],
 'lyapunov': [('theorem', 'Lyapunov 直接法')],
 'neural': [('definition', '连续时间神经网络')],
 'pendulum': [('definition', '阻尼单摆的状态方程')],
 'picard': [('definition', '初值问题的积分形式'), ('theorem', '线性系统的存在唯一性')],
 'polar': [('proposition', '径向速度与角速度')],
 'portrait': [('definition', '迹、行列式与判别式')],
 'predator': [('definition', 'Lotka–Volterra 捕食系统')],
 'recurrence': [('proposition', '二阶递推的矩阵表示')],
 'residue': [('theorem', '留数定理')],
 'scalar': [('proposition', '二阶线性方程的降阶表示')],
 'sir': [('definition', 'SIR 模型')],
 'stability': [('definition', '稳定、吸引与渐近稳定')],
 'sync': [('proposition', '单向耦合的同步条件')]}

from book import paragraphs
for tid,required in FORMAL_BASELINE.items():
    marks=[]
    for env,label,body in re.findall(
            r'^<!-- (definition|theorem|proposition|corollary|lemma|remark)(?: (.*?))? -->\n(.*?)\n<!-- end -->',
            data[tid]['tex_body'],re.M|re.S):
        marks.append((env,label))
        assert len(body.strip())>15,(tid,env,label,'empty formal statement')
        material='\n'.join(paragraphs('<!-- '+env+(' '+label if label else '')+' -->\n'+body+'\n<!-- end -->'))
        assert material in segments[tid],(tid,env,label,'formal environment not printed')
    for env,label in required:
        assert (env,label) in marks,(tid,env,label,'previously established formal statement missing')
print(f'Semantics: {checked_rows} printed source intervals ({skipped_clean_rows} redundant intervals removed), '
      f'{sum(map(len,FORMAL_BASELINE.values()))} retained method formal statements, '
      f'{len(expected_sections)} mathematics-led sections.')

# Actual PDF: named destinations/edition URLs, text snippets from every original
# page, order, and real text instead of screenshots-only output.
check_pdf(chapters,'book.pdf')
with fitz.open('book.pdf') as book:
    destinations=book.resolve_names()
    assert primary<=set(destinations),primary-set(destinations)
    toc=book.get_toc()
    assert not any(bad_heading.search(label) for _,label,_ in toc),'source-page title leaked into PDF outline'
    def norm_title(label):
        return re.sub(r'\s+','',re.sub(r'^\s*\d+(?:\.\d+)*\s*','',label))
    toc_titles={norm_title(label) for _,label,_ in toc}
    assert all(norm_title(title) in toc_titles for title in expected_sections),('missing mathematical PDF bookmarks', [title for title in expected_sections if norm_title(title) not in toc_titles])
    assert not any('\ufffd' in p.get_text() for p in book)
    assert all(len(p.get_text().strip())>30 for p in book),'blank/unreadable PDF page'
    # Use only long Chinese phrases from raw prose, excluding math and layout
    # markers. Normalize whitespace/punctuation across PDF line breaks.
    def compact(s):return re.sub(r'[^\u4e00-\u9fff]','',s)
    def ordered_dest(k):
        dest=destinations[k]
        # PDF coordinate y is bottom-origin in resolve_names.
        return (dest['page'],-(dest.get('to') or (0,0))[1])
    order=[ordered_dest(k) for k in keys]
    assert order==sorted(order),'PDF body destinations out of order'
    for j,n in enumerate(sorted(note_ids)):
        begin=destinations[n]['page']
        end=destinations[sorted(note_ids)[j+1]]['page'] if j+1<len(note_ids) else min(begin+4,len(book)-1)
        text=compact(''.join(book[p].get_text() for p in range(begin,end+1)))
        phrases=list(dict.fromkeys(re.findall(r'[\u4e00-\u9fff]{8,}',MATH.sub('',clean_notes[n]['body']))))
        # Check the longest spans, not the generic title or constant '原稿'.
        phrases=sorted(phrases,key=len,reverse=True)[:6]
        if phrases:
            matches=[p for p in phrases if p in text]
            assert len(matches)>=min(2,len(phrases)),(n,'PDF transcript excerpts missing',phrases)
    assert {im[2:4] for im in book[0].get_images()}=={(1281,1024),(1942,1934)}
    # The new material is not just an iframe/illustration and precedes the exam
    # problem testing the same annulus theorem.
    for dest,words in [('annulus-counterexample',('环域反例','非孤立闭轨线带')),
                       ('research-cubic',('三次系统','任意偶数次'))]:
        assert dest in destinations
        page=destinations[dest]['page']
        actual=''.join(book[j].get_text() for j in range(page,min(page+3,len(book))))
        assert all(w in actual for w in words),(dest,page,words)
    assert destinations['annulus-counterexample']['page'] <= destinations['research-cubic']['page'] <= destinations['e22-5']['page']
    assert all(marker not in tex for marker in ('@@ANNULUS_FIG@@','@@CUBIC_FIG@@','[[annulus-counterexample|','[[research-cubic|'))
    for dst,src in [('annulus-counterexample','N28'),('research-cubic','N27')]:
        assert link_exists(segments[src],dst) and link_exists(segments['cycle'],src),(dst,src)

print(f'Corpus: {len(notes)} original note pages, two duplicate aliases, {len(raw_hw)} homework photos, '
      f'{len(questions)} exam problems, {len(exercises)} homework problems, {len(proofs)} proof environments.')

# Exact radial checks at the boundaries and throughout the interval.
from fractions import Fraction as F
a,b=F(9,10),F(11,10)
def f_a(r): return r*(1-r*r)
def f_b(r): return 4*r*(max(0,a*a-r*r)**2-max(0,r*r-b*b)**2)
assert (f_a(F(7,10)), f_a(F(13,10)))==(F(357,1000),F(-897,1000))
assert (f_b(F(7,10)), f_b(F(13,10)))==(F(28672,100000),F(-119808,100000))
for i in range(1,161):
    r=F(i,100);g=f_b(r)
    assert (g>0 if r<a else g<0 if r>b else g==0)
    assert (f_a(r)>0 if r<1 else f_a(r)<0 if r>1 else f_a(r)==0)

# Exact rational coefficient check of (d/dtheta+2)H=2E^(N-1)
# for all three published curves, with D=-y*d/dx+x*d/dy.
from math import comb
Hs=[
    {(0,0):F(1)},
    {(2,0):F(5,4),(1,1):F(-2,4),(0,2):F(7,4)},
    {(4,0):F(33,20),(3,1):F(-26,20),(2,2):F(92,20),(1,3):F(-34,20),(0,4):F(63,20)}]
for n,H in enumerate(Hs):
    coeff={}
    def add(x,y,value): coeff[x,y]=coeff.get((x,y),F(0))+value
    for (x,y),c in H.items():
        add(x,y,2*c)
        if x:add(x-1,y+1,-x*c)
        if y:add(x+1,y-1,y*c)
    assert {k:v for k,v in coeff.items() if v}=={(2*(n-j),2*j):F(2*comb(n,j)*2**j) for j in range(n+1)},n
print('Annulus signs/periodic band and degree-2/4/6 curve identities verified.')

test_js = r"""
const assert = require('node:assert/strict');
let n=0;
for(const id of ids){
  const [name,lo,hi,h,p]=geometry(id).control;
  assert(lo<=p && p<=hi && h>0,id);
  for(let i=0;i<=Math.round((hi-lo)/h);i++){
    const val=+(lo+i*h).toFixed(5);
    const g=geometry(id,val);
    assert(g.title && g.caption && g.curves.length>0,id);
    assert(g.bounds.every(Number.isFinite),id);
    for(const curve of g.curves){
      assert(curve.points.length>=2 && curve.points.every(([x,y])=>Number.isFinite(x)&&Number.isFinite(y)),id);
    }
    assert(!/NaN|Infinity|undefined/.test(diagram(id,g)),id+' '+val);
    if(id==='predator'){
      const H=(x,y)=>x-(1+val)*Math.log(x)+y-(1-val)*Math.log(y);
      for(const {points} of g.curves){
        const h0=H(...points[0]);
        assert.deepEqual(points[0],points.at(-1));
        assert(points.every(pt=>Math.abs(H(...pt)-h0)<1e-5));
      }
    }
    n++;
  }
}
for(const mu of [-.5,0,.5]){
  const g=geometry('hopf',mu);
  const loops=g.curves.filter(c=>c.color===1);
  assert.equal(loops.length, mu>0?1:0);
  if(mu>0)assert(loops[0].points.every(([x,y])=>Math.abs(x*x+y*y-mu)<1e-9));
}
for(const {points} of geometry('h04',0).curves){
  const E=([x,v])=>v*v/2+1-Math.cos(x);
  assert(points.every(pt=>Math.abs(E(pt)-E(points[0]))<1e-8));
}
console.log(n+' parameter settings, Hopf radii, predator–prey and pendulum first integrals verified.');
"""
subprocess.run(['node'],input=GRAPH_JS+'\nconst ids='+json.dumps(['cover']+graph_ids)+';\n'+test_js,
               text=True,check=True)


# The independently implemented browser test checks offline formulas,
# original-photo display, navigation and interactive diagrams.
if not args.skip_reader:
    reader=Path('tools/check_reader.py')
    assert reader.is_file(),'missing independent reader regression script'
    subprocess.run([sys.executable,str(reader)],check=True)
else:
    print('Reader regression deliberately skipped; this is not a full pass.')
