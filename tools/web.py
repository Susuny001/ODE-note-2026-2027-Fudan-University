"""Make a standalone Chinese reading edition with offline mathematical typesetting."""
import base64
from html import escape as esc
import json
from pathlib import Path
import re
import subprocess
from io import BytesIO
from PIL import Image, ImageChops
from source_reader import load_notes, source_image, source_ids, source_prose, QUESTION_TITLES, semantic_prose, method_prose, explicit_refs

SITE = 'https://ode-fudan.traesite.cn/'
TOOLS = Path('tools')
KATEX = Path('node_modules/katex')
MATH = re.compile(r'(\$\$[\s\S]+?\$\$|\$[^$\n]+\$)')
ICONS = {
    'arrow':'M4 12h16m-6-6 6 6-6 6',
    'go':'M7 17 17 7M6 7h11v11',
    'search':'M18 10a7 7 0 1 1-14 0 7 7 0 0 1 14 0ZM15 15l6 6',
    'down':'m6 9 6 6 6-6',
    'close':'M6 6l12 12M18 6 6 18',
    'back':'M20 12H4m6-6-6 6 6 6',
    'reset':'M4 3v6h6M4 9a8 8 0 1 1 0 6',
    'dir':'M4 5h16M4 12h16M4 19h16',
    'full':'M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5',
    'source':'M12 7c-3-2-6-2-10-2v14c4 0 7 0 10 2 3-2 6-2 10-2V5c-4 0-7 0-10 2Zm0 0v14',
}


def icon(name):
    return f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="{ICONS[name]}"/></svg>'


def offline_css():
    css = (KATEX/'dist/katex.min.css').read_text()
    def embed(m):
        font = (KATEX/'dist'/m[1]).read_bytes()
        return 'src:url(data:font/woff2;base64,' + base64.b64encode(font).decode() + ') format("woff2")'
    css = re.sub(r'src:url\((fonts/.*?\.woff2)\)[^}]+', embed, css)
    assert 'url(fonts/' not in css
    return css + '\n' + (TOOLS/'reader.css').read_text()


def typeset(data,optional=None):
    # Validate every formula at build time; ship one TeX string per distinct
    # formula instead of duplicating KaTeX's verbose HTML/MathML in the file.
    formulas=list(dict.fromkeys(m for item in [*data.values(),*(optional or {}).values()] for m in MATH.findall(item['body'])))
    js = r"""
const katex=require("katex"),fs=require("fs");
for(const raw of JSON.parse(fs.readFileSync(0,"utf8"))){
  const displayMode=raw.startsWith("$$"),n=displayMode?2:1;
  try{katex.renderToString(raw.slice(n,-n),{displayMode,throwOnError:true,strict:"error"});}
  catch(err){console.error(raw);throw err;}
}
"""
    subprocess.run(['node','-e',js],input=json.dumps(formulas),text=True,check=True)
    print(f'{len(formulas)} validated distinct math expressions')
    return {v:f'<span class="math-token" data-math="{i}"></span>' for i,v in enumerate(formulas)}, formulas


def prose(body,math,solution=False):
    # Question text and worked answers share the same semantic, multiline
    # Markdown, formula, inline reference and proof-guide renderer as lectures.
    marked=bool(re.search(r'(?m)^<!-- (?:proof|theorem|definition|proposition|corollary|lemma|example|remark|note|property|exercise|problem|solution|assumption|conclusion)(?: | -->)',body))
    return method_prose(body,math,MATH,default_env=('proof' if solution and not marked else None),show_titles=True)


def link(key,title,cls=''):
    return f'<a href="#{key}" class="{cls}">{title}</a>'


def jump(key):
    return (f'<span class="jump">{link("index","本地目录")}<a href="{SITE}#{key}" '
            f'target="_blank" rel="noopener">网页版{icon("go")}</a></span>')


def graph(block):
    key=block['id']
    if not block['figure']:
        return ''
    return f'''<figure data-diagram="{key}" id="fig-{key}">
      <div class="bar"><b>{esc(block["figure"]["title"].split("（")[0])}</b>
      <span><button data-act="reset" title="重置参数和初值" aria-label="重置">{icon("reset")}</button>
      <button data-act="full" aria-label="放大图形" title="放大图形">{icon("full")}</button></span></div>
      <div class="canvas"></div>
      <label class="slider"><span></span><input type="range"><output></output></label>
      <figcaption></figcaption><div class="tip"></div></figure>'''


def render(chapters,data,graph_js):
    notes=load_notes()
    from course_outline import TOPIC_STARTS
    from semantics import source_segments
    clean_notes={n:{**t,'body':'\n'.join(chunk for _,chunk in source_segments(n,t['body']))} for n,t in notes.items()}
    math,formulas=typeset(data,clean_notes)
    toc,side,pages,records=[],[],[],[]
    topic_nos={t['id']:f'{i}.{j}' for i,c in enumerate(chapters,1) for j,t in enumerate(c['topics'],1)}
    topic_notes={k:[n for n in data[k].get('notes',source_ids(data[k]['source'])) if n in notes] for k in topic_nos}
    placements={}
    for ch in chapters:
        for t in ch['topics']:
            candidates=[n for n in topic_notes[t['id']] if n in ch.get('pages',[])]
            placement=t.get('placement')
            if placement is not None: assert placement in candidates,(t['id'],placement,candidates)
            placements[t['id']]=placement or (candidates[-1] if candidates else None)
    exercises={k:b for k,b in data.items() if k not in topic_nos}
    def canonical(k):return {'N02':'N34','N03':'N35'}.get(k,k)
    specials={'annulus-counterexample':'环域反例','research-cubic':'三次系统的代数极限圈','stability-lab':'稳定性图解'}
    valid_refs=set(topic_nos)|set(notes)|set(exercises)|set(specials)
    question_refs={}
    for k,b in exercises.items():
        refs=[(canonical(target),label) for target,label in explicit_refs(b.get('tex_body',b['body']))]
        for target,_ in refs:assert target in valid_refs,(k,target)
        question_refs[k]=list(dict.fromkeys([*b['related'],*(target for target,_ in refs)]))
    from xrefs import reference_graph, label_for
    xgraph=reference_graph(chapters)
    def question_links(target,heading='用此方法的题目'):
        # Related is an existing hand-authored relation for methods; the shared
        # reference graph adds actual inline citations, with no inferred links.
        ids=[k for k,b in exercises.items() if target in b['related']]
        ids.extend(k for k in xgraph.get(target,[]) if k in exercises)
        if target in specials:
            ids.extend(k for k,refs in question_refs.items() if target in refs)
        ids=[k for k in dict.fromkeys(ids) if k!=target]
        if not ids:return ''
        links=''.join(link(k,(('作业 '+k[1:]) if k.startswith('h') else esc(exercises[k]['source']))+' · '+esc(QUESTION_TITLES.get(k,exercises[k]['title']))) for k in ids)
        return f'<div class="related question-backlinks" data-questions-for="{target}"><b>{heading}</b><div>{links}</div></div>'
    def extra_backlinks(target,exclude=(),label='引用此处的笔记与方法'):
        omitted=set(exclude)|set(exercises)|{target}
        ids=[k for k in xgraph.get(target,[]) if k not in omitted]
        links=''.join(link(k,esc(label_for(chapters,k))) for k in ids)
        return f'<div class="related actual-backlinks" data-backlinks-for="{target}"><b>{label}</b><div>{links}</div></div>' if links else ''
    def ref_name(k):
        if k in topic_nos:return data[k]['title']
        if k in notes:return k+' 课堂笔记'
        if k in specials:return specials[k]
        return QUESTION_TITLES.get(k,data[k]['title'])
    hwfiles=sorted(Path('数学复习/作业').glob('*.jpg'))
    assert len(hwfiles)==15,len(hwfiles)
    def research_figure(name,title,iframe_path,pdf_path,caption):
        iframe=Path(iframe_path)
        if not iframe.exists():return ''
        src='data:text/html;base64,'+base64.b64encode(iframe.read_bytes()).decode()
        pdf=Path(pdf_path);static=''
        if pdf.exists():
            png=subprocess.check_output(['pdftoppm','-png','-singlefile','-r','125',str(pdf)])
            assert png.startswith(b'\x89PNG')
            # Pixel-exact lossless WebP is much smaller than the same PNG.
            image=Image.open(BytesIO(png)).convert('RGB')
            buffer=BytesIO();image.save(buffer,'WEBP',lossless=True,method=6)
            assert ImageChops.difference(image,Image.open(BytesIO(buffer.getvalue())).convert('RGB')).getbbox() is None
            preview='data:image/webp;base64,'+base64.b64encode(buffer.getvalue()).decode()
            static=f'<figure class="inline-comparison"><img src="{preview}" alt="{esc(title)}"><figcaption>{esc(caption)}</figcaption></figure>'
        origin='N27' if name=='research-cubic' else 'N28'
        citations=f'<p class="related">{link(origin,"返回对应课堂笔记 "+origin)}　{link("cycle","返回极限圈方法")}'
        if name=='research-cubic':
            citations+='　<a href="https://arxiv.org/html/2612.40505v1" target="_blank" rel="noopener">论文原文（arXiv:2612.40505v1）</a>'
        citations+='</p>'+question_links(name)
        return f'<section class="extension inline-extension" data-research="{name}"><h4>{esc(title)}</h4>{citations}{static}<details{"" if static else " open"}><summary>查看交互相图</summary><iframe title="{esc(title)}" loading="lazy" sandbox="allow-scripts" src="{src}"></iframe></details></section>'
    annulus=research_figure('annulus-counterexample','环域反例：吸引极限环与一簇闭轨的连续相图','research/annulus-counterexample.html','figures/annulus-counterexample.pdf','对比孤立的极限环与不孤立的周期轨。')
    cubic=research_figure('research-cubic','三次系统的偶数次代数极限环 · 2、4、6 次连续相图','research/ap-extension.html','figures/cubic-cycles.pdf','N=1、2、3 对应代数次数 2、4、6；这里比较次数而不是曲线条数。')
    inserts={'@@ANNULUS_FIG@@':('annulus-counterexample',annulus),'@@CUBIC_FIG@@':('research-cubic',cubic)}
    section_anchors={'annulus-counterexample':('环域反例','反例','孤立性'),'research-cubic':('三次系统','任意偶数次','代数极限环')}

    lab=Path('research/stability-lab.html')
    lab_src='data:text/html;base64,'+base64.b64encode(lab.read_bytes()).decode() if lab.exists() else ''
    lab_titles={'N35':'梯度与速度的点积','N36':'变号函数与 ε–δ','N37':'有阻尼单摆','N39':'双零特征值线性与非线性相轨'}
    def source_links_lab(titles):
        return '　'.join(link(n,n,'page-ref') for n in titles)
    def record(b,kind,number):
        body=re.sub(r'(?m)^@@(?:ANNULUS|CUBIC)_FIG@@[ \t]*$','',b['body'])
        body=re.sub(r'\[\[([A-Za-z][A-Za-z0-9-]*)\|([^\]\n]+)\]\]',r'\2',body)
        records.append([b['id'],kind,number,QUESTION_TITLES.get(b['id'],b['title']),b['source'],body,bool(b['figure'])])
    def exercise(b,kind):
        key=b['id'];hw=kind=='作业';tag='作业 '+key[1:] if hw else b['source']
        record(b,kind,tag)
        statement,solution=b.get('tex_body',b['body']).split('### 解答')
        back=''.join(link(k,esc(ref_name(k))) for k in question_refs[key] if k!=key)
        hwrefs=[]
        for m in re.finditer(r'H(\d\d)(?:\s*[-–—]\s*H?(\d\d))?', b['source']):
            hwrefs.extend(f'H{i:02}' for i in range(int(m[1]),int(m[2] or m[1])+1))
        originals=' '.join(f'<button class="hw-photo-link" data-hwphoto="{h}">核对作业原稿 {h}</button>' for h in dict.fromkeys(hwrefs))

        return f"""<section class="problem {'hw' if hw else 'exam'}" id="{key}">
          <div class="meta"><b>{esc(tag)}</b>{esc(b['source']) if hw else ''}{jump(key)}</div>
          <h3>{esc(QUESTION_TITLES.get(key,b['title']))}</h3>{prose(statement,math)}
          <div class="return"><b>所用方法</b>{back}</div>
          <details class="solution"><summary>查看解答{icon('down')}</summary>
          <div>{prose(solution,math,solution=True)}{graph(b)}{('<p class="hw-photo-links">'+originals+'</p>') if originals else ''}</div></details>{question_links(key,'引用此题的题目')}{extra_backlinks(key,question_refs[key])}</section>"""
    def method(t):
        tid=t['id']; number=topic_nos[tid]
        record(t,'图解讲义',number)
        questions=question_links(tid,'用此方法的题目')
        refs=''.join(link(k,k) for k in topic_notes[tid])
        content=method_prose(t.get('tex_body',t['body']),math,MATH,inserts if tid=='cycle' else None,section_anchors if tid=='cycle' else None)
        if tid=='cycle':
            assert '@@ANNULUS_FIG@@' not in content and '@@CUBIC_FIG@@' not in content
            if '@@ANNULUS_FIG@@' in t.get('tex_body',''): assert annulus,'Missing annulus figure'
            if '@@CUBIC_FIG@@' in t.get('tex_body',''): assert cubic,'Missing cubic figure'
            content=f'<div class="method-text direct-method">{content}</div>'
        else:
            content=f'<details class="method-text"><summary>展开补充讲义{icon("down")}</summary>{content}</details>'
        return f"""<section id="{tid}" class="topic supplement">
          <div class="meta"><b>补充讲解 · {number}</b>{jump(tid)}</div>
          <h3>{esc(t["title"])}</h3>
          {('<div class="related"><b>对应原稿</b><div>'+refs+'</div></div>') if refs else ''}
          {graph(t)}{content}
          {questions}{extra_backlinks(tid,topic_notes[tid])}
          </section>"""
    for i,ch in enumerate(chapters,1):
        key=ch['id'];title=esc(ch['title']);hw=ch['homework'];topics=ch['topics'];cp=ch.get('pages',[])
        exams=[b for t in topics for b in t['examples']]
        counts='　·　'.join(s for s in [f'{sum(n in TOPIC_STARTS for n in cp)} 节课堂笔记' if cp else '期末补充',f'{len(exams)} 道期末题' if exams else '',f'{len(hw)} 道作业' if hw else ''] if s)
        toc.append(link(key,f'<span class="num">{i:02}</span><span><b>{title}</b><small>{counts}</small></span>'+icon("arrow"),'row'))
        menu=''.join(link(n,esc(TOPIC_STARTS[n])) for n in cp if n in TOPIC_STARTS)
        menu+=''.join(link(t['id'],'图解　'+esc(t['title'])) for t in topics)
        if any(t['id']=='cycle' for t in topics):
            menu+=link('annulus-counterexample','环域反例')+link('research-cubic','三次系统的代数极限环')
        if hw: menu+=link(key+'-hw','章末作业 · '+str(len(hw)))
        if exams: menu+=''.join(link(b['id'],esc(b['source'])) for b in exams)
        side.append(f'<details><summary><strong>{i:02}</strong>{title}{icon("down")}</summary>{menu}</details>')
        pages.append(f'<article id="{key}"><div class="chapter"><small>第 {i} 章</small><h2>{title}</h2></div>')
        current_topic=ch['title']
        for n in cp:
            if n in TOPIC_STARTS: current_topic=TOPIC_STARTS[n]
            note=notes[n];note['title']=current_topic;record({**clean_notes[n],'title':current_topic},'课堂笔记',n)
            src,size=source_image(note['file'])
            alias='<span id="N02" class="alias"></span>' if n=='N34' else '<span id="N03" class="alias"></span>' if n=='N35' else ''
            related=''.join(link(k,esc(data[k]['title'])) for k in topic_notes if n in topic_notes[k])
            lab_link=f'<p><a class="lab-link" href="#stability-lab" data-lab-target="{n}">交互图解 · {lab_titles[n]}</a></p>' if n in lab_titles and lab_src else ''
            reverse=extra_backlinks(n,[k for k in topic_notes if n in topic_notes[k]])
            transcription=semantic_prose(n,note['body'],math,MATH) if note['body'] else '<p class="unread">本页暂未完成转录，请直接查看原稿照片。</p>'
            header=('<h3>'+esc(TOPIC_STARTS[n])+'</h3>') if n in TOPIC_STARTS else ''
            pages.append(f"""{alias}<section class="source-page" id="{n}"{(' data-topic' if n in TOPIC_STARTS else '')}>
              {header}
              <div class="transcript">{transcription}</div>
              <div class="source-tools"><span class="source-tag">{n}</span>
                <details class="source-evidence"><summary>核对手稿 {n}</summary>
                  <figure class="original-photo"><button class="photo-view" data-photo aria-label="放大 {n} 手稿"><img loading="lazy" src="{src}" width="{size[0]}" height="{size[1]}" alt="{n} 课堂手写原稿"></button>
                  <figcaption>点击放大，或在放大图上右键保存。</figcaption></figure></details>
                {jump(n)}</div>
              {('<div class="related"><b>对应图解 / 方法</b><div>'+related+'</div></div>') if related else ''}
              {reverse}
              {lab_link}{question_links(n)}
              </section>""")
            if n=='N39' and lab_src:
                pages.append(f'<section id="stability-lab" class="extension"><h3>原稿 N35–N39 · 稳定性图解</h3><p>依据原稿的系统与例题，分别查看真实相轨、向量点积与能量。返回原稿： {source_links_lab(lab_titles)}</p><details><summary>展开稳定性交互实验</summary><iframe data-lab title="稳定性交互实验" loading="lazy" sandbox="allow-scripts" src="{lab_src}#N39"></iframe></details>{question_links("stability-lab")}</section>')
            for t in topics:
                if placements[t['id']]==n:
                    pages.append(method(t))
                    pages.extend(exercise(b,'期末') for b in t['examples'])
        for t in topics:
            if placements[t['id']] is None:
                pages.append(method(t))
                pages.extend(exercise(b,'期末') for b in t['examples'])
        if hw:
            pages.append(f'<div id="{key}-hw" class="hwtitle"><h3>第 {i} 章 · 章末作业</h3><button data-solutions>展开本章解答</button></div>')
            pages.extend(exercise(b,'作业') for b in hw)

        pages.append(f'<div class="end">{link("index","↑ 课程目录")}')
        if i<len(chapters):
            pages.append(link(chapters[i]['id'],'下一章　'+esc(chapters[i]['title'])+' '+icon('arrow')))
        pages.append('</div></article>')
    # Each H photo occurs once in the document. All problem-specific controls refer
    # to these inert templates, so opening an image doesn't navigate away.
    for i,f in enumerate(hwfiles,1):
        h=f'H{i:02}';src,size=source_image(f)
        pages.append(f'<template id="raw-{h}"><img src="{src}" width="{size[0]}" height="{size[1]}" alt="{h} 作业原手迹"></template>')
    meta=json.dumps(records,ensure_ascii=False).replace('</','<\\/')
    license_txt=(KATEX/'LICENSE').read_text()
    template=(TOOLS/'reader.html').read_text()
    template=re.sub(r'@icon\((\w+)\)',lambda m:icon(m[1]),template)
    context={'license':license_txt,'css':offline_css(),'toc':'\n'.join(toc),'side':'\n'.join(side),
             'pages':'\n'.join(pages),'records':meta,'graphs':graph_js,'js':(TOOLS/'reader.js').read_text(),
             'count':f'{len(chapters)} 章 / {len(TOPIC_STARTS)} 节课堂笔记','extension':'','formulas':json.dumps(formulas,ensure_ascii=False).replace('</','<\\/'),
             'katex_js':(KATEX/'dist/katex.min.js').read_text().replace('</script','<\\/script')}
    result=re.sub(r'@@(\w+)@@',lambda m:context[m[1]],template)
    Path('index.html').write_text('\n'.join(line.rstrip() for line in result.split('\n')))
