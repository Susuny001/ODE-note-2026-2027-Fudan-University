"""Check topic coverage, the two published formats and the offline reader."""
import hashlib
import json
import re
import shutil
import subprocess
from pathlib import Path

import fitz
from playwright.sync_api import sync_playwright
from book import check_pdf, generate
from build import assemble, prepare, GRAPH_JS

chapters, data, graph_ids = assemble()
prepare(chapters, data, graph_ids)
topics = [b for ch in chapters for b in ch['topics']]
questions = [b for t in topics for b in t['examples']]
exercises = [b for ch in chapters for b in ch['homework']]
assert len(chapters)==8 and len(topics)==26 and all(t['figure'] for t in topics)
assert {h['id'] for h in exercises}=={f'h{i:02}' for i in range(1,25)}
assert {q['id'] for q in questions}==(
    {f'e20-{i}' for i in range(1,11)} |
    {'e22-'+s for s in ['1a','1b','2','3','4','5','6a','6b','6c']})
for key, item in data.items():
    assert key not in item['related']
    assert len(item['related']) == len(set(item['related']))
    for ref in item['related']:
        if item in topics:
            assert key in data[ref]['related']
        else:
            assert item['body'].split('### 解答')[1].strip()

for prefix, folder, expected in [('N','笔记',47),('H','作业',15)]:
    sources=sorted((Path('数学复习')/folder).glob('*.jpg'))
    assert len(sources)==expected
    covered=set()
    for b in data.values():
        for a,z in re.findall(prefix+r'(\d+)(?:–'+prefix+r'(\d+))?', b['source']):
            covered.update(range(int(a),int(z or a)+1))
    assert covered==set(range(2 if prefix=='N' else 1,expected+1)), (folder,covered)

# Guard against reverting to handcrafted chapters while still loading the class.
template = {
    'elegantbook.cls':'d2cdb802b3de46b1d659d1a8eb36979aecd761402d3e95296936f433f97549eb',
    'figure/cover.jpg':'0748354f5d61633f9032dab0a4a6774cb91cf1a0fc5892cc52d73a47a4552a0b',
    'figure/logo-blue.png':'9242497daa6f51011bb80b0cdde13d85d88539a4b5878218b439062ae195142d',
}
for filename, digest in template.items():
    assert hashlib.sha256(Path(filename).read_bytes()).hexdigest() == digest, filename
tex = Path('book.tex').read_text()
assert '\n'.join(generate(chapters))+'\n' == tex, 'rebuild book.tex'
assert re.search(r'\\documentclass\[.*?\]\{elegantbook\}',tex)
for command, expected in {
    r'\maketitle':1, r'\tableofcontents':1, r'\chapter{':len(chapters),
    r'\section{':len(topics), r'\begin{introduction}':len(chapters),
    r'\begin{problemset}':sum(bool(c['homework']) for c in chapters),
    r'\begin{exercise}':len(exercises), r'\begin{example}[（期末例题':len(questions),
    r'\begin{solution}':len(questions)+len(exercises), r'\begin{figure}':len(graph_ids),
}.items():
    assert tex.count(command) == expected, command
for section in tex.split(r'\section{')[1:]:
    assert re.search(r'\\begin\{(definition|theorem|proposition|corollary)\}',section)
check_pdf(chapters,'book.pdf')
with fitz.open('book.pdf') as book:
    assert all(len(p.get_text().strip())>45 for p in book), 'Unexpected blank page'
    roots = [x for x in book.get_toc() if x[0]==1]
    assert len(roots)==len(chapters)+2
    assert {im[2:4] for im in book[0].get_images()} == {(1281,1024),(1942,1934)}
    for (_,_,page), ch in zip(roots[2:],chapters,strict=True):
        opening = book[page-1].get_text()
        assert '内容提要' in opening and ch['title'] in opening
    assert sum(x[0] == 3 for x in book.get_toc())==len(questions)+len(exercises)
    assert not any('\ufffd' in p.get_text() for p in book)
print('Sources: 46 note photos, 15 homework photos and both exam papers')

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

with sync_playwright() as driver:
    browser=driver.chromium.launch(executable_path=shutil.which('chromium'))
    page=browser.new_page(offline=True,viewport={'width':1280,'height':850})
    errors=[]
    page.on('pageerror',lambda exc:errors.append(str(exc)))
    page.on('request',lambda r: errors.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path('index.html').read_text(),timeout=90000)
    page.evaluate('document.fonts.ready')
    assert not errors,errors
    assert page.locator('figure[data-diagram] svg[role="img"]').count()==len(graph_ids)
    assert page.locator('.katex-error').count()==0
    assert page.locator('.topic').count()==len(topics)
    assert page.locator('.exam').count()==len(questions)
    assert page.locator('.hw').count()==len(exercises)
    page.evaluate("""expected=>{
        const check=(test,msg)=>{if(!test) throw Error(msg)};
        const keys=Array.from(document.querySelectorAll('[id]'),el=>el.id);
        check(keys.length===new Set(keys).size,'duplicate id');
        for(const a of document.querySelectorAll('a[href^="#"]'))
            check(document.getElementById(a.hash.slice(1)),a.hash);
        for(const [key,refs,title] of expected){
            const item=document.getElementById(key);
            check(item.querySelector('h3').textContent===title,key);
            for(const ref of refs){
                check(item.querySelector('a[href="#'+ref+'"]'),key+'->'+ref);
                check(document.querySelector('#'+ref+' a[href="#'+key+'"]'),ref+'->'+key);
            }
        }
        for(const a of document.querySelectorAll('a[href^="https:"]')){
            check(a.origin==='https://ode-fudan.traesite.cn' && document.getElementById(a.hash.slice(1)),a.href);
        }
        for(const article of document.querySelectorAll('article')){
            const sections=Array.from(article.querySelectorAll('section'));
            const index=sections.findIndex(s=>s.classList.contains('hw'));
            if(index>=0)check(sections.slice(index).every(s=>s.classList.contains('hw')),article.id);
        }
    }""",[[k,b['related'],b['title']] for k,b in data.items()])
    page.locator('nav [data-mode=期末]').click()
    assert page.locator('.results a').count()==19
    page.locator('.query input').fill('2022 Hopf')
    page.locator('.results a[href="#e22-4"]').click()
    page.wait_for_function("location.hash==='#e22-4'")
    page.locator('#e22-4 .return a').first.click()
    page.wait_for_function("location.hash==='#hopf'")
    page.locator('nav [data-mode=图解]').click()
    assert page.locator('.results a').count()==len(graph_ids)
    page.locator('.results a[href="#fig-h04"]').click()
    page.wait_for_function("document.querySelector('#h04 details').open")
    plate=page.locator('#fig-h04')
    plate.locator('.canvas').click(position={'x':200,'y':120})
    assert '金色轨线经过' in plate.locator('.tip').text_content()
    plate.locator('[data-act=full]').click()
    assert page.locator('#large[open] #fig-h04').count()==1
    plate.locator('input').fill('2')
    assert '临界阻尼' in plate.locator('figcaption').text_content()
    plate.locator('[data-act=reset]').click()
    assert plate.locator('input').input_value()=='0'
    page.keyboard.press('Escape')
    page.wait_for_selector('#h04 #fig-h04')
    page.set_viewport_size({'width':390,'height':844})
    page.locator('.hamb').click()
    page.locator('.filters button',has_text='作业').click()
    assert page.locator('.results a').count()==24
    page.locator('.results a[href="#h16"]').click()
    page.locator('#h16 summary').click()
    assert page.locator('#h16 details[open]').count()==1
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors,errors
    print('Offline reader: anchors, navigation, formulas, graph picker, enlarged plot and mobile solutions verified.')
    browser.close()
