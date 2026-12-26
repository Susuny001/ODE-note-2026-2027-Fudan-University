"""Make a standalone Chinese reading edition with offline mathematical typesetting."""
import base64
from html import escape as esc
import json
from pathlib import Path
import re
import subprocess

SITE = 'https://ode-fudan.traesite.cn/'
TOOLS = Path('tools')
KATEX = Path('node_modules/katex')
MATH = re.compile(r'(\$\$[^$]+\$\$|\$[^$\n]+\$)')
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


def typeset(data):
    formulas = list(dict.fromkeys(m for item in data.values() for m in MATH.findall(item['body'])))
    js = r"""
const katex=require("katex"),fs=require("fs");
const results=JSON.parse(fs.readFileSync(0,"utf8")).map(raw=>{
  const displayMode=raw.startsWith("$$");
  const n=displayMode?2:1;
  try{return katex.renderToString(raw.slice(n,-n),{displayMode,throwOnError:true,strict:'error'});}
  catch(err){console.error(raw);throw err;}
});
process.stdout.write(JSON.stringify(results));
"""
    response = subprocess.check_output(['node','-e',js],input=json.dumps(formulas),text=True)
    print(f'{len(formulas)} distinct math expressions')
    return dict(zip(formulas,json.loads(response),strict=True))


def prose(body,math):
    out=[]
    for line in body.strip().splitlines():
        line=line.strip()
        if not line:
            continue
        tag='p'
        if line.startswith('### '):
            line,tag=line[4:],'h4'
        if line.startswith('$$'):
            tag='div'
        spans=MATH.split(line)
        assert not any('$' in s for s in spans[::2]),line
        html=''.join(math[s] if i%2 else esc(s) for i,s in enumerate(spans))
        out.append(f'<{tag}>{html}</{tag}>')
    return '\n'.join(out)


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
    math=typeset(data)
    toc,side,pages,records=[],[],[],[]
    topic_nos = {t['id']:f'{i}.{j}' for i,c in enumerate(chapters,1) for j,t in enumerate(c['topics'],1)}
    def record(b,kind,number):
        # Keep the original text for full-text search, including the TeX source.
        records.append([b['id'],kind,number,b['title'],b['source'],b['body'],bool(b['figure'])])

    def exercise(b,kind):
        key=b['id']
        hw=kind=='作业'
        tag='作业 '+key[1:] if hw else b['source']
        record(b,kind,tag)
        statement,solution=b['body'].split('### 解答')
        back=''.join(link(k,icon('back')+' '+('回到 ' if not i else '另见 ')+topic_nos[k]+' '+esc(data[k]['title']))
                     for i,k in enumerate(b['related']))
        return f'''<section class="problem {'hw' if hw else 'exam'}" id="{key}">
          <div class="meta"><b>{'期末例题 · ' if not hw else ''}{tag}</b>
          {esc(b['source']) if hw else ''}{jump(key)}</div>
          <h3>{esc(b['title'])}</h3>{prose(statement,math)}
          <details class="solution"{'' if hw else ' open'}><summary>查看解答{icon("down")}</summary>
          <div>{prose(solution,math)}{graph(b)}</div></details>
          <div class="return">{back}</div></section>'''

    for i,ch in enumerate(chapters,1):
        key=ch['id']
        title=esc(ch['title'])
        hw=ch['homework']
        topics=ch['topics']
        exams=sum(len(t['examples']) for t in topics)
        counts='　·　'.join(s for s in [f'{len(topics)} 节',f'{exams} 例期末题' if exams else '',f'{len(hw)} 道作业' if hw else ''] if s)
        toc.append(link(key,f'<span class="num">{i:02}</span><span><b>{title}</b><small>{counts}</small></span><span class="mini" data-ch="{i}"></span>'+icon("arrow"),'row'))
        menu=''.join(link(t['id'],topic_nos[t['id']]+'　'+esc(t['title'])) for t in topics)
        if hw:
            menu+=link(key+'-hw','章末作业 · '+str(len(hw)))
        side.append(f'<details><summary><strong>{i:02}</strong>{title}{icon("down")}</summary>{menu}</details>')
        pages.append(f'<article id="{key}"><div class="chapter"><small>第 {i} 章</small><h2>{title}</h2></div>')
        for t in topics:
            tid=t['id']
            number=topic_nos[tid]
            record(t,'讲义',number)
            related=''.join(link(k,topic_nos[k]+' '+esc(data[k]['title'])) for k in t['related'])
            practice=[b for b in hw if tid==b['related'][0]]
            questions=''.join(link(b['id'],'作业 '+b['id'][1:]+' · '+esc(b['title'])) for b in practice)
            exams=''.join(link(b['id'],esc(b['source'])+' · '+esc(b['title'])) for b in t['examples'])
            source=esc(t['source'])
            pages.append(f'''<section id="{tid}" class="topic">
              <div class="meta"><b>§ {number}</b><span>{source}</span>{jump(tid)}</div>
              <h3>{esc(t["title"])}</h3>{prose(t["body"],math)}
              {graph(t)}<div class="related"><b>关联阅读</b><div>{related}</div></div>''')
            if questions or exams:
                pages.append(f'<div class="related"><b>对应题目</b><div>{exams}{questions}</div></div>')
            if t['applications']:
                apps=''.join(link(k,('作业 '+k[1:] if k.startswith('h') else esc(data[k]['source']))+' · '+esc(data[k]['title'])) for k in t['applications'])
                pages.append(f'<div class="related"><b>跨节应用</b><div>{apps}</div></div>')
            pages.append('</section>')
            pages.extend(exercise(b,'期末') for b in t['examples'])
        if hw:
            pages.append(f'<div id="{key}-hw" class="hwtitle"><h3>第 {i} 章 · 章末作业</h3><button data-solutions>展开本章解答</button></div>')
            pages.extend(exercise(b,'作业') for b in hw)
        pages.append(f'<div class="end">{link("index","↑ 章节目录")}')
        if i<len(chapters):
            pages.append(link(f'ch{i+1}','下一章　'+esc(chapters[i]['title'])+' '+icon('arrow')))
        pages.append('</div></article>')
    meta=json.dumps(records,ensure_ascii=False).replace('</','<\\/')
    license_txt=(KATEX/'LICENSE').read_text()
    template=(TOOLS/'reader.html').read_text()
    template=re.sub(r'@icon\((\w+)\)',lambda m:icon(m[1]),template)
    context={'license':license_txt,'css':offline_css(),'toc':'\n'.join(toc),'side':'\n'.join(side),
             'pages':'\n'.join(pages),'records':meta,'graphs':graph_js,'js':(TOOLS/'reader.js').read_text()}
    result=re.sub(r'@@(\w+)@@',lambda m:context[m[1]],template)
    Path('index.html').write_text(result)

