"""Source-first notebook edition."""
from pathlib import Path
from html import escape as esc
from PIL import Image,ImageOps
from io import BytesIO
import base64,re,json,hashlib

def load_notes():
    files=sorted(Path('数学复习/笔记').glob('*.jpg'))
    assert len(files)==47, len(files)
    notes={}
    for i in range(4,48):
        key=f'N{i:02}'
        f=files[i-1]
        p=Path('transcripts',key+'.md')
        body=p.read_text().strip() if p.exists() else ''
        title=re.search(r'^#+\s+(.+)$',body,re.M)
        notes[key]=dict(id=key,title=title[1].strip() if title else key,body=body,source=f.name,file=f,figure=None)
    return notes

def image_cache(file):
    stat=file.stat()
    sig=f'{file}:{stat.st_size}:{stat.st_mtime_ns}:avif-2000-145k-444-v1'
    key=hashlib.sha256(sig.encode()).hexdigest()
    return Path('.cache','reader-images',key+'.json')

def source_image(file):
    cache=image_cache(file)
    if cache.exists():
        saved=json.loads(cache.read_text())
        return saved['src'],tuple(saved['size'])
    with Image.open(file) as im:
        im=ImageOps.exif_transpose(im).convert('RGB')
        im.thumbnail((1700,2000),Image.Resampling.LANCZOS)
        # Budget per page prevents a handful of noisy images from exceeding
        # the upload ceiling. Choose the highest quality at the chosen size.
        cap=145000
        for quality in [72,66,61,57,53,49]:
            buf=BytesIO(); im.save(buf,format='AVIF',quality=quality,speed=8,subsampling='4:4:4')
            if buf.tell()<=cap: break
        src='data:image/avif;base64,'+base64.b64encode(buf.getvalue()).decode()
        cache.parent.mkdir(parents=True,exist_ok=True)
        cache.write_text(json.dumps({'src':src,'size':im.size},separators=(',',':')))
        return src, im.size

def source_ids(s):
    out=[]
    for m in re.finditer(r'N(\d\d)(?:\s*[-–—]\s*N?(\d\d))?',s):
        out.extend(f'N{i:02}' for i in range(int(m[1]),int(m[2] or m[1])+1))
    return list(dict.fromkeys('N34' if k=='N02' else 'N35' if k=='N03' else k for k in out if k!='N01'))

REF_PATTERN=re.compile(r'\[\[([A-Za-z][A-Za-z0-9-]*)\|([^\]\n]+)\]\]')

def explicit_refs(body):
    """Return explicit (anchor, display label) pairs, target-deduplicated in source order."""
    found={}
    for m in REF_PATTERN.finditer(body):found.setdefault(m[1],m[2])
    return list(found.items())

def inline_guides(raw):
    """A guide comment immediately after a derivation is attached to that line, not printed."""
    rows=[]
    marker=re.compile(r'^\s*<!-- guide (.+?) -->\s*$')
    for line in raw.splitlines():
        m=marker.fullmatch(line)
        if m:
            idx=next((i for i in range(len(rows)-1,-1,-1) if rows[i][0].strip()),None)
            if idx is None:raise ValueError('Guide before a derivation')
            old,tag=rows[idx];rows[idx]=(old,(tag+'；' if tag else '')+m[1])
        else:rows.append((line,''))
    return '\n'.join(line for line,_ in rows),rows

def source_prose(body,math,pattern,annotated=None):
    guides=[]
    block_tags=[]
    if annotated:
        original_lines=body.splitlines()
        rows=list(annotated)
        if [row[0] for row in rows]!=original_lines:
            raise ValueError('Proof guide changed original physical lines')
        tags={i:tag for i,(_,tag) in enumerate(rows) if tag}
        covered=set()
        for m in re.finditer(r'\$\$[\s\S]*?\$\$',body):
            lo=body.count('\n',0,m.start());hi=body.count('\n',0,m.end())
            hit=[i for i in range(lo,hi+1) if i in tags]
            block_tags.append([tags[i] for i in hit]);covered.update(hit)
        for i,tag in tags.items():
            if i not in covered:
                original_lines[i]+=' @@GUIDE'+str(len(guides))+'@@'
                guides.append(tag)
        body='\n'.join(original_lines)
    def guide_html(tag):
        return '<span class="step-guide">'+esc(tag)+'</span>'
    def inline(s):
        custom=[]
        def save_link(m):
            target,label=m[1],m[2]
            parts=pattern.split(label)
            assert not any(re.search(r'(?<!\\)\$',v) for v in parts[::2]),('Unpaired math delimiter in reference label',label)
            rendered=''.join(math[v] if i%2 else esc(v) for i,v in enumerate(parts))
            custom.append(f'<a class="page-ref" href="#{esc(target)}">{rendered}</a>')
            return '@@CUSTOMLINK'+str(len(custom)-1)+'@@'
        # Protect the whole citation before splitting formulas: its label may
        # itself include inline mathematics.
        s=REF_PATTERN.sub(save_link,s)
        spans=pattern.split(s)
        assert not any(re.search(r'(?<!\\)\$',v) for v in spans[::2]),('Unpaired math delimiter',s)
        def plain(t):
            t=esc(t)
            t=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t)
            t=re.sub(r'`([^`]+)`',r'<code>\1</code>',t)
            t=re.sub(r'(?<![A-Za-z0-9])N(?:0[2-9]|[1-3][0-9]|4[0-7])(?![A-Za-z0-9])',lambda m:f'<a class="page-ref" href="#{m[0]}">{m[0]}</a>',t)
            t=re.sub(r'@@GUIDE(\d+)@@',lambda m:guide_html(guides[int(m[1])]),t)
            return re.sub(r'@@CUSTOMLINK(\d+)@@',lambda m:custom[int(m[1])],t)
        return ''.join(math[v] if i%2 else plain(v) for i,v in enumerate(spans))
    out=[]; para=[]; table=[]
    def flush():
        if para: out.append('<p>'+'<br>'.join(map(inline,para))+'</p>'); para.clear()
        if table:
            rows=[]
            for row in table:
                cells=[v.strip() for v in row.strip('|').split('|')]
                if all(re.fullmatch(r'[: -]+',c) for c in cells): continue
                tag='th' if not rows else 'td'
                rows.append('<tr>'+''.join(f'<{tag}>{inline(c)}</{tag}>' for c in cells)+'</tr>')
            out.append('<div class="table-wrap"><table>'+''.join(rows)+'</table></div>');table.clear()
    blocks=[]
    def protect(m):
        blocks.append(m[0]);return '\n@@DISPLAY'+str(len(blocks)-1)+'@@\n'
    body=re.sub(r'\$\$[\s\S]*?\$\$',protect,body)
    for line in body.splitlines():
        line=line.strip()
        if not line: flush(); continue
        m=re.fullmatch(r'@@DISPLAY(\d+)@@',line)
        if m:
            flush();i=int(m[1]);v=blocks[i]
            tags=block_tags[i] if i<len(block_tags) else []
            out.append('<div class="equation'+(' guide-equation' if tags else '')+'">'+math[v]+('<span class="equation-guides">'+''.join(map(guide_html,tags))+'</span>' if tags else '')+'</div>')
            continue
        if line.startswith('|'):
            if para: flush()
            table.append(line);continue
        m=re.match(r'^(#{1,6})\s+(.+)',line)
        if m:
            flush();out.append(f'<h4>{inline(m[2])}</h4>');continue
        if re.match(r'^[-*+]\s+|^\d+\.\s+',line):
            flush();out.append('<p class="note-list">'+inline(line)+'</p>');continue
        if line.startswith('>'):
            flush();out.append('<blockquote>'+inline(line[1:].strip())+'</blockquote>');continue
        if table: flush()
        para.append(line)
    flush()
    return '\n'.join(out)

# Neutral titles: the index and closed problem statement must not disclose the conclusion.
QUESTION_TITLES={
'h01':'初值问题的全时间区间存在性与唯一性',
'h02':'基本解矩阵与解矩阵',
'h03':'伴随微分方程组',
'h04':'单摆系统的奇点与相图',
'h05':'平面系统相图（1）','h06':'平面系统相图（2）',
'h07':'平面系统相图（3）','h08':'平面系统相图（5-3）',
'h09':'常系数方程组通解（2）','h10':'常系数方程组通解（4）',
'h11':'常系数方程组通解（7）','h12':'常系数方程组通解（8）',
'h13':'常系数方程组通解（9）','h14':'矩阵系数微分方程组',
'h15':'线性差分方程组','h16':'二阶变系数方程与初值问题',
'h17':'周期系数线性系统','h18':'二阶方程的变量代换','h19':'二阶方程通解',
'h20':'平面非线性周期轨道','h21':'极限环存在性（1）','h22':'极限环存在性（2）',
'h23':'平面线性自治系统与极限环','h24':'二至四阶 Hurwitz 条件',
'e20-1':'二阶递推式','e20-2':'含参数线性系统的稳定性',
'e20-3':'Laurent 展开','e20-4':'实积分计算','e20-5':'阻尼单摆的相图',
'e20-6':'平面分叉问题','e20-7':'Logistic 映射的稳定性',
'e20-8':'捕食系统的周期解与干预','e20-9':'非线性系统的稳定性',
'e20-10':'线性神经动力系统的参数辨识',
'e22-1a':'Laurent 展开','e22-1b':'复变积分计算','e22-2':'非线性系统的稳定性',
'e22-3':'原系统和一次近似系统的奇点类型','e22-4':'平面含参动力系统',
'e22-5':'环域内的极限环存在性与稳定性','e22-6a':'SIR 模型（无人口更新）',
'e22-6b':'SIR 模型（有人口更新）','e22-6c':'SIR 模型（新生儿接种）',
}


ENV_LABEL={
 'definition':'定义','theorem':'定理','proposition':'命题','corollary':'推论',
 'lemma':'引理','example':'例题','proof':'证明','remark':'注',
 'note':'注','property':'性质','exercise':'练习','problem':'题目','solution':'解答',
 'assumption':'假设','conclusion':'结论'
}
def wrap_semantic(env,raw,math,pattern,title=None,annotated=None,suppress_label=False,show_title=False):
    content=source_prose(raw,math,pattern,annotated)
    if not env:return content
    label=ENV_LABEL[env]
    first=next((line.strip() for line in raw.splitlines() if line.strip()),'')
    first=re.sub(r'^[#*\d.、：:()（）\s]+','',first)
    already=first.startswith(label) or (env=='example' and first.startswith('例'))
    subtitle=' · '+title if show_title and title and title not in first and title!=label else ''
    label_html='' if suppress_label or (already and not subtitle) else f'<span class="env-label">{esc(label+subtitle)}</span>'
    return f'<section class="math-env env-{env}" data-env="{env}" aria-label="{label}">{label_html}{content}</section>'

def semantic_prose(key,body,math,pattern):
    from semantics import source_segments
    from proof_guides import annotated_steps
    return '\n'.join(wrap_semantic(env,chunk,math,pattern,
        annotated=list(annotated_steps(key,chunk)) if env=='proof' else None,
        suppress_label=(env=='proof' and key in ('N06','N07') and i==0))
        for i,(env,chunk) in enumerate(source_segments(key,body)))

def method_prose(body, math, pattern, inserts=None, anchors=None, default_env=None, show_titles=False):
    # Supplemental method annotations already present in source content.
    # Dedicated figure markers are markup hooks, not prose or search text.
    marker=re.compile(r'^<!-- ('+'|'.join(ENV_LABEL)+'|end)(?: ([^\n]*?))? -->[ \t]*$',re.M)
    pos=0; env=default_env; parts=[]; used=set()
    title=''
    def render(raw):
        nonlocal title
        if not raw.strip(): return
        raw=raw.strip()
        anchor=''
        for name,keywords in (anchors or {}).items():
            if name not in used and any(k in title for k in keywords):
                anchor=f'<h4 id="{name}" class="section-anchor-title">{esc(title)}</h4>'
                used.add(name)
        chunks=re.split(r'(?m)^(@@(?:ANNULUS|CUBIC)_FIG@@)[ \t]*$',raw)
        rendered=[]
        for piece in chunks:
            if not piece.strip():continue
            if piece in (inserts or {}):
                name,html=inserts[piece]
                if name not in used:
                    html=f'<span id="{name}" class="section-anchor"></span>'+html
                    used.add(name)
                rendered.append(html)
            else:
                body,ann=inline_guides(piece.strip())
                has_guides=any(tag for _,tag in ann)
                if has_guides and env!='proof':raise ValueError('A guide comment must be in a proof environment')
                rendered.append(wrap_semantic(env,body,math,pattern,title=title,annotated=ann if has_guides else None,show_title=show_titles))
        parts.append(anchor+'\n'.join(rendered))
    for m in marker.finditer(body):
        render(body[pos:m.start()])
        env=None if m[1]=='end' else m[1] if m[1] in ENV_LABEL else None
        title=m[2] or ''
        pos=m.end()
    render(body[pos:])
    return '\n'.join(parts)
