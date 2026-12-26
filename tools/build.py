"""Assemble the chapter graph once for both editions. Run at the project root."""
import argparse
import concurrent.futures as futures
import json
import os
from pathlib import Path
import re
import subprocess

CACHE = Path('.cache')
FIG = CACHE / 'figures'
CHAPTERS = [
    ('初值问题与线性微分方程', 'picard gronwall fundamental scalar floquet'),
    ('自治系统与相平面', 'flow polar portrait pendulum'),
    ('闭轨线、极限环与零解稳定性', 'predator sir cycle dulac hopf stability energy lyapunov'),
    ('神经网络、一次近似与同步', 'neural linearize sync'),
    ('补记：Jordan 标准型与矩阵指数', 'jordan exponential'),
    ('期末补充：差分方程与迭代', 'recurrence logistic'),
    ('期末补充：复变函数与留数', 'laurent residue'),
]
PAGE_RANGES=[(4,17),(18,25),(26,37),(38,40),(41,47),(0,-1),(0,-1)]
# Each entry links a concrete application or illustration to the actual notes,
# not to pages sharing a word or simply belonging to the same chapter.
NOTE_METHODS = {
 'picard':[5,6,7,16,17], 'gronwall':[7,8,17], 'fundamental':[9,10,11,12,13],
 'scalar':[14,15], 'floquet':[], 'flow':[18,19,20], 'polar':[21,27],
 'portrait':[21,22,23,24], 'pendulum':[25,37], 'predator':[26], 'sir':[],
 'cycle':[27,28,30], 'dulac':[28,29], 'hopf':[27,30,35],
 'stability':[29,31,32,33,36,44], 'energy':[25,26,37], 'lyapunov':[33,34,35,36,37,39],
 'neural':[38], 'linearize':[24,25,39], 'sync':[39,40],
 'jordan':[41,42,45,46,47], 'exponential':[13,43,44], 'recurrence':[],
 'logistic':[], 'laurent':[], 'residue':[]}
EXTRA_FIGURES = 'h04 h05 h06 h07 h08 h20 e20-5 e20-6 e22-3 e22-4 e22-5'.split()
GRAPH_JS = '\n'.join(Path('tools', f'{f}.js').read_text()
                     for f in ('linear','extra','phase','diagram'))


def read_blocks():
    data = {}
    for file in sorted(Path('content').glob('*.md')):
        for part in re.split(r'^## ', file.read_text(), flags=re.M):
            if not part.strip():
                continue
            head, body = part.strip().split('\n', 1)
            key, refs, title, src = head.split('|')
            assert key not in data and re.fullmatch('[a-z][a-z0-9-]+',key), key
            data[key] = dict(id=key,title=title,source=src,
                             tex_body=body.strip(),
                             body=re.sub(r'^<!-- .* -->\n?', '', body, flags=re.M).strip(),
                             related=refs.split(','),examples=[],applications=[],figure=None)
    return data


def assemble():
    data = read_blocks()
    chapters, parents = [], {}
    for i,(title,ids) in enumerate(CHAPTERS,1):
        chapter = dict(title=title,id=f'ch{i}',topics=[],homework=[])
        chapter['pages'] = [f'N{n:02}' for n in range(PAGE_RANGES[i-1][0],PAGE_RANGES[i-1][1]+1)]
        chapters.append(chapter)
        for key in ids.split():
            assert key not in parents
            parents[key] = chapter
            block = data[key]
            chapter['topics'].append(block)
            block['notes']=[f'N{n:02}' for n in NOTE_METHODS[key]]
            # The annulus supplement teaches the theorem on N28. A later N30
            # application is a cross-reference, not the place to teach it.
            if key=='cycle':block['placement']='N28'
            block['related']=[]  # no chapter-wide 'possibly related' recommendations
    for key, block in data.items():
        if key in parents:
            continue
        assert re.fullmatch(r'h\d\d|e(20|22)-\d+[abc]?',key), key
        assert block['body'].count('### 解答')==1, key
        topic,*others = block['related']
        for k in others:
            assert k in parents, k
            data[k]['applications'].append(key)
        if key.startswith('h'):
            parents[topic]['homework'].append(block)
        else:
            data[topic]['examples'].append(block)
    for ch in chapters:
        ch['homework'].sort(key=lambda h:h['id'])
    return chapters, data, list(parents)+EXTRA_FIGURES


def prepare(chapters, data, ids):
    FIG.mkdir(parents=True,exist_ok=True)
    # Same geometry and same defaults for SVG, print, and browser.
    js = GRAPH_JS + """
    const fs=require('fs'), figures={};
    for (const id of """ + json.dumps(['cover']+ids) + """){
      const g=geometry(id);
      const svg=diagram(id,g,true);
      if(/NaN|Infinity/.test(svg)) throw Error(id);
      fs.writeFileSync('.cache/figures/'+id+'.svg',svg);
      const [name,,,,val]=g.control;
      figures[id]={title:g.title+'（'+name+' = '+val+'）',caption:g.caption};
    }
    console.log(JSON.stringify(figures));"""
    figs = json.loads(subprocess.check_output(['node'],input=js,text=True))
    for key in ids:
        data[key]['figure']=figs[key]
    (CACHE/'book.json').write_text(json.dumps(chapters,ensure_ascii=False,indent=2))


def convert(id):
    import hashlib
    svg=FIG/f'{id}.svg'
    pdf=Path('figures',id+'.pdf')
    pdf.parent.mkdir(exist_ok=True)
    stamp=svg.with_suffix('.stamp')
    digest=hashlib.sha256(svg.read_bytes()).hexdigest()
    if not (pdf.exists() and stamp.exists() and stamp.read_text()==digest):
        subprocess.run(['inkscape', str(svg),'--export-text-to-path',
                        '--export-filename='+str(pdf)],check=True,capture_output=True)
        stamp.write_text(digest)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--only',choices=['web','figures','pdf'])
    task = parser.parse_args().only
    chapters, data, ids=assemble()
    prepare(chapters,data,ids)
    if task!='web':
        os.environ.setdefault('XDG_CACHE_HOME',str(CACHE.resolve()/'xdg'))
        os.environ.setdefault('INKSCAPE_PROFILE_DIR',str(CACHE.resolve()/'inkscape'))
        with futures.ThreadPoolExecutor(max_workers=3) as pool:
            list(pool.map(convert,['cover']+ids))
    if task in (None,'web'):
        from web import render
        render(chapters,data,GRAPH_JS)
    if task in (None,'pdf'):
        subprocess.run(['python3','tools/book.py'],check=True)

