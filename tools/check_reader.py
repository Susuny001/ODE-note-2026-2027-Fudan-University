"""Run an offline browser acceptance test. Set ODE_CHROMIUM if system Chromium is absent."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    chromium=p.chromium.launch(executable_path=os.getenv('ODE_CHROMIUM') or None,
                               args=['--no-sandbox','--disable-gpu','--disable-dev-shm-usage'],
                               headless=True)
    page=chromium.new_page(viewport={'width':1440,'height':900},offline=True)
    errors=[]; network=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda req:network.append(req.url) if req.url.startswith(('http:','https:')) else None)
    page.goto(Path('index.html').resolve().as_uri(),wait_until='domcontentloaded',timeout=120000)
    page.wait_for_function("document.querySelector('[data-diagram] .canvas svg') !== null",timeout=120000)
    assert page.locator('.source-page').count()==44
    from semantics import source_segments
    from course_outline import TOPIC_STARTS
    for i in range(4,48):
        n=f'N{i:02}';body=Path('transcripts',n+'.md').read_text().strip()
        expected=[env for env,chunk in source_segments(n,body) if env]
        actual=page.locator('#'+n+' .math-env').evaluate_all('(nodes)=>nodes.map(n=>n.dataset.env)')
        assert actual==expected,(n,actual,expected)
    from proof_guides import annotated_steps
    for i in range(4,48):
        n=f'N{i:02}';body=Path('transcripts',n+'.md').read_text().strip()
        expected=[tag for env,chunk in source_segments(n,body) if env=='proof' for _,tag in annotated_steps(n,chunk) if tag]
        actual=page.locator('#'+n+' .env-proof .step-guide').all_text_contents()
        assert actual==expected,(n,actual,expected)
    assert page.locator('#N08 .env-proof .guide-equation .step-guide').count()>=2
    assert page.locator('.source-page[data-topic]').count()==len(TOPIC_STARTS)
    assert page.locator('#N08 .env-theorem').count()>0
    assert page.locator('#N08 .env-proof').count()>0
    assert not any(w in page.locator('#N07 .transcript').inner_text()+page.locator('#N08 .transcript').inner_text() for w in ('【补注】','【补证】'))
    assert page.locator('.source-page:not([data-topic]) > h3').count()==0
    assert len(set(page.locator('.source-page .math-env').evaluate_all('(nodes)=>nodes.map(n=>n.dataset.env)')))>=6
    assert page.locator('.unread').count()==0
    assert page.locator('.math-error').count()==0
    assert page.locator('.math-token').count()==page.locator('.math-token .katex-mathml').count()
    assert page.locator('.source-page').evaluate_all("(p)=>p.map(x=>x.id)")==[f'N{i:02}' for i in range(4,48)]
    assert page.locator('.problem.exam').count()==19
    assert page.locator('.problem.hw').count()>=24
    assert page.evaluate("() => [...document.querySelectorAll('a[href^=\"#\"]')].every(a=>document.getElementById(a.hash.slice(1)))")
    assert page.evaluate("() => {let ids=[...document.querySelectorAll('[id]')].map(x=>x.id); return ids.length===new Set(ids).size}")
    assert page.evaluate("() => [...document.querySelectorAll('.source-page img')].every(img=>img.src.startsWith('data:image/'))")
    assert page.evaluate("""async()=>{let sources=[...document.querySelectorAll('.source-page img')].map(i=>i.src);sources.push(...[...document.querySelectorAll('template[id^=raw-H]')].map(t=>t.content.querySelector('img').src));for(let src of sources){let img=new Image();img.src=src;await img.decode();if(img.naturalWidth<1000||img.naturalHeight<1700)return false;}return sources.length===59}""")
    # Exact cited methods/notes are rendered within the worked text, and every
    # explicit question citation has one reciprocal link (not a duplicate of related).
    from build import assemble
    from source_reader import explicit_refs
    chapters,content,_=assemble()
    questions={q['id']:q for c in chapters for q in c['homework']}
    questions.update({q['id']:q for c in chapters for t in c['topics'] for q in t['examples']})
    pairs=[];guides=[]
    for qid,q in questions.items():
        raw=q.get('tex_body',q['body']);statement,solution=raw.split('### 解答')
        for target,label in explicit_refs(raw):
            pairs.append([qid,target,{'N02':'N34','N03':'N35'}.get(target,target),label])
        for tag in __import__('re').findall(r'(?m)^\s*<!-- guide (.+?) -->\s*$',solution):
            guides.append([qid,tag])
    results=page.evaluate(r"""({pairs,guides})=>{
       const failures=[];
       for(const [q,raw,target,label] of pairs){
          const section=document.getElementById(q);
          const links=[...section.querySelectorAll('a.page-ref')].filter(a=>a.getAttribute('href')==='#'+raw && (label.includes('$')?(a.textContent.includes(label.split('$')[0])&&!!a.querySelector('.math-token')):a.textContent===label));
          if(!links.length)failures.push(['missing inline reference',q,raw,label]);
          const reverse=[...document.querySelectorAll('[data-questions-for="'+target+'"] a[href="#'+q+'"]')];
          if(reverse.length!==1)failures.push(['reverse count',target,q,reverse.length]);
       }
       for(const [q,tag] of guides){
          const labels=[...document.querySelectorAll('#'+q+' .solution .env-proof .step-guide')];
          if(!labels.some(a=>a.textContent.includes(tag)))failures.push(['guide absent from proof',q,tag]);
       }
       return failures;
    }""",{'pairs':pairs,'guides':guides})
    assert not results,results
    # In addition to exercise links, verify every author-written exact
    # reference in notes and methods, including the two special figure sections.
    from semantics import reading_text
    from source_reader import REF_PATTERN
    corpus={f'N{i:02}':reading_text(f'N{i:02}',Path('transcripts',f'N{i:02}.md').read_text()) for i in range(4,48)}
    corpus.update({key:b.get('tex_body',b['body']) for key,b in content.items()})
    all_pairs=[]
    for origin,raw in corpus.items():
        for m in REF_PATTERN.finditer(raw):
            target,label=m[1],m[2]
            all_pairs.append([origin,target,{'N02':'N34','N03':'N35'}.get(target,target),label])
    all_pairs=list({tuple(pair):pair for pair in all_pairs}.values())
    method_guides=[]
    for key,b in content.items():
        if key in questions:continue
        for tag in __import__('re').findall(r'(?m)^\s*<!-- guide (.+?) -->\s*$',b.get('tex_body',b['body'])):
            method_guides.append([key,tag])
    failures=page.evaluate(r"""({pairs,methodGuides})=>{
       const failures=[];
       const supplemental=new Set(['annulus-counterexample','research-cubic','stability-lab']);
       for(const [origin,raw,target,label] of pairs){
          const section=document.getElementById(origin);
          if(!section){failures.push(['origin missing',origin]);continue}
          const links=[...section.querySelectorAll('a.page-ref')].filter(a=>a.getAttribute('href')==='#'+raw && (label.includes('$')?(a.textContent.includes(label.split('$')[0])&&!!a.querySelector('.math-token')):a.textContent===label));
          if(!links.length)failures.push(['missing exact citation',origin,raw,label]);
          if(origin===target)continue;
          let containers=(supplemental.has(target)&&target!=='stability-lab')?[document.querySelector('[data-research="'+target+'"]')]:[document.getElementById(target)];
          let reverse=containers.filter(Boolean).flatMap(el=>[...el.querySelectorAll('.related a,.return a')]).filter(a=>a.getAttribute('href')==='#'+origin);
          // Several distinct explicit labels for one target should still
          // share a single reciprocal target link.
          if(reverse.length!==1)failures.push(['reciprocal count',target,origin,reverse.length]);
       }
       for(const [key,tag] of methodGuides){
          const labels=[...document.querySelectorAll('#'+key+' .env-proof .step-guide')];
          if(!labels.some(a=>a.textContent.includes(tag)))failures.push(['method guide absent from proof',key,tag]);
       }
       for(const label of document.querySelectorAll('.step-guide')){
          const rgb=getComputedStyle(label).color.match(/\d+/g).map(Number);
          if(!label.closest('.env-proof')||rgb[0]<=rgb[1]||rgb[0]<=rgb[2])failures.push(['guide not red/proof',label.textContent]);
       }
       return failures;
    }""",{'pairs':all_pairs,'methodGuides':method_guides})
    assert not failures,failures
    print(f'{len(all_pairs)} distinct explicit citation labels across notes/methods/questions and {len(method_guides)} additional method proof annotations passed')
    assert page.locator('.problem .solution .env-proof').count()>=len(questions)
    assert '<!-- guide ' not in Path('index.html').read_text()
    print(f'{len(pairs)} exact worked-solution citations with unique reverse links; {len(guides)} proof labels checked')
    print('59 embedded original photographs decoded; all formula placeholders contain MathML')
    boxes=page.locator('[data-diagram]')
    for box in boxes.all():
        box.evaluate("""(box)=>{let s=box.querySelector('input[type=range]');for(let v of [s.min,s.max]){s.value=v;s.dispatchEvent(new Event('input',{bubbles:true}));if(!box.querySelector('svg path')||/NaN|Infinity/.test(box.querySelector('svg').innerHTML))throw Error(box.dataset.diagram);}box.querySelector('[data-act=reset]').click()}""")
    print(f'{boxes.count()} interactive diagrams: slider extremes and reset passed')
    page.locator('#N04 .source-evidence summary').click()
    page.locator('#N04 [data-photo]').click()
    assert page.locator('#photo').is_visible()
    page.locator('#photo img').wait_for()
    page.locator('#photo [data-close]').click()
    page.locator('header [data-mode="全部"]').click()
    page.locator('.query input').fill('N21')
    assert page.locator('.results a[href="#N21"]').is_visible()
    page.locator('.results a[href="#N21"]').click()
    assert page.evaluate('location.hash')=='#N21'
    page.locator('header [data-mode="期末"]').click()
    assert page.locator('.results a').count()==19
    page.locator('.results a[href="#e22-5"]').click()
    page.locator('#e22-5 summary').click()
    assert page.locator('#e22-5 .solution').get_attribute('open') is not None
    page.locator('#fig-e22-5 button[data-act=full]').click()
    assert page.locator('#large #fig-e22-5').is_visible()
    page.locator('#large [data-close]').click()
    assert page.locator('#e22-5 #fig-e22-5').count()==1
    page.locator('#fig-cycle .canvas svg').scroll_into_view_if_needed()
    page.locator('#fig-cycle .canvas svg').click(position={'x':150,'y':150})
    assert '金色轨线经过' in page.locator('#fig-cycle .tip').inner_text()
    page.evaluate("location.hash='#N02'")
    page.wait_for_timeout(200)
    assert abs(page.locator('#N34').bounding_box()['y']-90)<120
    assert page.locator('#cycle .direct-method').is_visible()
    assert page.evaluate("() => {let a=document.getElementById('N28'),b=document.getElementById('cycle'),c=document.getElementById('N29');return !!(a.compareDocumentPosition(b)&Node.DOCUMENT_POSITION_FOLLOWING)&&!!(b.compareDocumentPosition(c)&Node.DOCUMENT_POSITION_FOLLOWING)}")
    html_text=Path('index.html').read_text()
    assert '@@ANNULUS_FIG@@' not in html_text and '@@CUBIC_FIG@@' not in html_text
    assert not __import__('re').search(r'\[\[[A-Za-z][A-Za-z0-9-]*\|',html_text)
    assert page.locator('#cycle .direct-method .env-theorem').count()>=1
    assert page.locator('#cycle .direct-method .env-example').count()>=1
    pairs=page.locator('.source-page .transcript a.page-ref[href^="#N"]').evaluate_all("(links)=>links.map(a=>[a.closest('.source-page').id,a.getAttribute('href').slice(1)])")
    assert len(pairs)>=9
    for origin,dest in pairs:
        if origin==dest:continue  # same-page theorem jump has no separate reciprocal destination
        assert page.locator('#'+dest+' .related a[href="#'+origin+'"]').count()==1,(origin,dest)
    page.locator('#N28 .transcript a[href="#annulus-counterexample"]').click()
    assert page.evaluate('location.hash')=='#annulus-counterexample'
    assert page.locator('#annulus-counterexample').is_visible()
    assert abs(page.locator('#annulus-counterexample').bounding_box()['y']-90)<160
    annex=page.locator('[data-research="annulus-counterexample"]')
    assert annex.locator('.inline-comparison img').is_visible()
    assert annex.locator('.inline-comparison img').evaluate('(img)=>img.decode().then(()=>img.naturalWidth>500)')
    if annex.locator('details').get_attribute('open') is None: annex.locator('summary').click()
    rings=page.frame_locator('[data-research="annulus-counterexample"] iframe')
    rings.locator('#r0').evaluate("(input)=>{input.value='.95';input.dispatchEvent(new Event('input',{bubbles:true}))}")
    rings.locator('#time').evaluate("(input)=>{input.value='10';input.dispatchEvent(new Event('input',{bubbles:true}))}")
    assert 'r(t)=0.95000' in rings.locator('#br').inner_text() and 'r′(t)=0.00000' in rings.locator('#br').inner_text()
    assert 'r(t)=1.00000' in rings.locator('#ar').inner_text()
    assert rings.locator('#a path').count()>2 and rings.locator('#b circle').count()>8
    assert page.locator('#research-cubic').count()==1
    assert page.locator('#research-cubic').inner_text()=='三次系统中任意偶数次的代数极限圈'
    assert page.locator('#annulus-counterexample').inner_text()=='环域反例：非孤立闭轨线带'
    assert page.locator('#N27 .transcript a[href="#research-cubic"]').count()==1
    assert page.locator('[data-research="research-cubic"] a[href="#N27"]').count()==1
    assert page.locator('[data-research="annulus-counterexample"] a[href="#N28"]').count()==1
    assert page.locator('[data-research="research-cubic"] a[href="https://arxiv.org/html/2612.40505v1"]').count()==1
    assert page.locator('#annulus-counterexample').count()==1
    assert page.locator('[data-research="research-cubic"] .inline-comparison img').is_visible()
    box=page.locator('[data-research="research-cubic"] details')
    if box.get_attribute('open') is None:box.locator('summary').click()
    frame=page.frame_locator('[data-research="research-cubic"] iframe')
    frame.locator('[data-n="3"]').click()
    assert '6' in frame.locator('#label').inner_text()
    assert frame.locator('#phase path').count()>2
    page.locator('#N35 [data-lab-target]').click()
    lab=page.frame_locator('#stability-lab iframe')
    lab.locator('#gzero').click()
    assert 'V̇=0' in lab.locator('#gread').inner_text(),lab.locator('#gread').inner_text()
    page.locator('#N37 [data-lab-target]').click()
    lab.locator('#preset').click()
    assert 'V̇=0' in lab.locator('#pread').inner_text(),lab.locator('#pread').inner_text()
    page.locator('#N39 [data-lab-target]').click()
    lab.locator('#nt').evaluate("(el)=>{el.value='10';el.dispatchEvent(new Event('input',{bubbles:true}))}")
    assert '4.1' in lab.locator('#lread').inner_text() and '已出视窗' in lab.locator('#lread').inner_text(),lab.locator('#lread').inner_text()
    assert lab.locator('#nonlin path').count()>2
    if page.locator('#h01 .solution a.page-ref[href="#N05"]').count():
        page.locator('#h01 .solution summary').click()
        page.locator('#h01 .solution a.page-ref[href="#N05"]').first.click()
        assert page.evaluate('location.hash')=='#N05'
        page.locator('[data-questions-for="N05"] a[href="#h01"]').click()
        assert page.evaluate('location.hash')=='#h01'
        assert page.locator('#h01 .solution').get_attribute('open') is not None
    assert page.locator('template[id^="raw-H"]').count()==15
    page.locator('#h04 summary').click()
    for h in ('H03','H04'):
        page.locator('#h04 [data-hwphoto="'+h+'"]').click()
        assert page.locator('#photo').is_visible() and h in page.locator('#photo img').get_attribute('alt')
        page.locator('#photo img').evaluate('(i)=>i.decode()')
        assert page.locator('#photo img').evaluate('(i)=>i.naturalWidth>1000')
        page.locator('#photo [data-close]').click()
        assert page.locator('#h04 .solution').get_attribute('open') is not None
    assert not errors,errors
    assert not network,network
    print('source/photo/search/solution/large graph/pick/legacy anchor/embedded research passed; 0 runtime errors and 0 HTTP requests')
    chromium.close()
