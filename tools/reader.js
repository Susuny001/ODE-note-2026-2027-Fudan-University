const $=(s,parent=document)=>parent.querySelector(s);
const $$=(s,parent=document)=>Array.from(parent.querySelectorAll(s));
for(const el of $$('.math-token')){
  const raw=formulas[Number(el.dataset.math)], displayMode=raw.startsWith('$$'), n=displayMode?2:1;
  try{katex.render(raw.slice(n,-n),el,{displayMode,throwOnError:true,strict:'error'});}
  catch(err){el.classList.add('math-error');el.textContent=raw;console.error('数学排版错误',raw,err);}
}
const large=$('#large'), search=$('#search');
const ids=new Map(records.map(b=>[b[0],b]));
const chapterMenus=$$('aside details');
const anchors=$$('.chapter,.source-page[data-topic],.topic,.hwtitle');
const query=$('.query input'),results=$('.results');
let mode='全部';

function bindGraph(box){
  const id=box.dataset.diagram, hero=id==='cover';
  const canvas=$('.canvas',box), slider=$('input',box);
  const g=geometry(id);
  const [name,min,max,step,init]=g.control;
  Object.assign(slider,{min,max,step,value:init});
  if(!hero) $('.slider span',box).textContent=name;
  slider.setAttribute('aria-label',g.title+' · '+name);
  let seed;
  function update(){
    const p=Number(slider.value);
    const graph=geometry(id,p,seed);
    $('output',box).textContent=hero?p.toFixed(2):p;
    canvas.innerHTML=diagram(id,graph);
    if(hero){
      $('.status',box).textContent=p>0?'稳定极限环　·　半径 '+Math.sqrt(p).toFixed(2):
        p===0?'临界状态　·　半径缓慢衰减':'稳定焦点　·　轨迹向内收缩';
    }else{
      $('figcaption',box).textContent=graph.caption;
      canvas.classList.toggle('canpick',!!graph.pick);
      $('.tip',box).textContent=graph.pick?(seed?
        '金色轨线经过 ('+seed.map(v=>v.toFixed(2)).join(', ')+')，可重新选点。':
        '点击图中任一点，跟踪从该初值出发的轨线。'):'';
    }
  }
  canvas.addEventListener('click',e=>{
    if(hero||!g.pick)return;
    const svg=$('svg',canvas);
    const {x,y}=new DOMPoint(e.clientX,e.clientY).matrixTransform(svg.getScreenCTM().inverse());
    const u=(x-34)/672,v=(y/400-34/740)*740/672;
    if(u<0||u>1||v<0||v>1)return;
    const [a,b,c,d]=geometry(id,+slider.value).bounds;
    seed=[a+u*(b-a),d-v*(d-c)];update();
  });
  slider.addEventListener('input',update);
  $('[data-act=reset]',box).addEventListener('click',()=>{seed=null;slider.value=init;update()});
  if(!hero) $('[data-act=full]',box).addEventListener('click',()=>{
    const slot=document.createElement('div');
    slot.style.height=box.offsetHeight+'px';
    box.replaceWith(slot);
    large.append(box);
    large.addEventListener('close',()=>slot.replaceWith(box),{once:true});
    large.showModal();
  });
  update();
}
$$('[data-diagram]').forEach(bindGraph);

// Small chapter motifs use scaled samples of the same mathematical curves.
const motifs=['picard','floquet','portrait','energy','cycle','predator','logistic','laurent'];
for(const el of $$('.mini')){
  const idx=Number(el.dataset.ch)-1;
  const g=geometry(motifs[idx]);
  const [a,b,c,d]=idx===5?[-1.4,3.8,-.3,2.52]:g.bounds;
  let svg='<svg viewBox="0 0 112 62" aria-hidden="true">';
  for(const {points,color,dash} of g.curves){
    const xy=points.map(([x,y])=>[(112*(x-a)/(b-a)).toFixed(1),(60*(d-y)/(d-c)+1).toFixed(1)].join(','));
    const ink= ['#0b7c70','#c95532','#587a9a','#b37a06','#90a4a3'][color];
    svg+='<path fill="none" stroke="'+ink+'" stroke-width="1.25" d="M'+xy.join(' ')+'" '+(dash?'stroke-dasharray="3 3"':'')+'/>';
  }
  el.innerHTML=svg+'</svg>';
}

function renderList(){
  const words=query.value.trim().toLowerCase().split(/\s+/);
  const matches=t=>words.every(w=>t.toLowerCase().includes(w));
  results.replaceChildren();
  function entry(id,title,description,chapter=false){
    const a=document.createElement('a');
    a.href='#'+id;
    if(chapter) a.className='chapter-link';
    if(description){
      const s=document.createElement('small');
      s.textContent=description;
      a.append(s);
    }
    a.append(title);
    results.append(a);
  }
  if(mode==='目录'){
    for(const article of $$('article')){
      const title=$('.chapter small',article).textContent+'　'+$('h2',article).textContent;
      const items=$$('.source-page[data-topic],.topic,.hwtitle',article).map(t=>[t.id,ids.get(t.id)]);
      const all=matches(title);
      const filtered=items.filter(([id,b])=>all||matches(b?b[2]+b[3]:'章末作业'));
      if(filtered.length)entry(article.id,title,'',true);
      for(const [id,b] of filtered)entry(id,b?(b[1]==='课堂笔记'?b[3]:b[2]+'　'+b[3]):'章末作业');
    }
  }else{
    const rows=records.slice();
    if(mode==='期末'||mode==='作业')rows.sort((a,b)=>a[0].localeCompare(b[0],'en',{numeric:true}));
    for(const [id,type,no,title,src,body,fig] of rows){
      if(mode==='图解'?!fig:mode!=='全部'&&mode!==type&&!(mode==='原稿'&&type==='课堂笔记'))continue;
      if(!matches([id,type,no,title,src,body].join(' ')))continue;
      const descriptor=(type==='作业'?no+'　'+src:type+'　'+no);
      entry(mode==='图解'?'fig-'+id:id,title,descriptor);
    }
  }
  if(!results.children.length){
    const p=document.createElement('p');
    p.textContent='未找到匹配项，请尝试更短的关键词。';
    results.append(p);
  }
  results.scrollTop=0;
}
function setMode(next){
  mode=next;
  for(const b of $$('.filters button'))b.classList.toggle('on',b.textContent===mode);
  renderList();
}
function openIndex(next){
  query.value='';
  setMode(next);
  search.showModal();
  if(next==='全部')query.focus();
}
for(const b of $$('[data-mode]'))b.onclick=()=>openIndex(b.dataset.mode);
for(const b of $$('.filters button'))b.onclick=()=>setMode(b.textContent);
for(const b of $$('[data-close]'))b.onclick=()=>b.closest('dialog').close();
for(const d of $$('dialog'))d.addEventListener('click',e=>{
  if(e.target===d){
    const r=d.getBoundingClientRect();
    if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)d.close();
  }
});
query.oninput=renderList;
query.onkeydown=e=>{if(e.key==='Enter')$('a',results)?.click()};
document.addEventListener('keydown',e=>{
  if(e.target.matches('input')||large.open||search.open||$('#photo').open)return;
  if(e.key==='/'||((e.metaKey||e.ctrlKey)&&e.key==='k')){
    e.preventDefault();openIndex('全部');
  }
});
function reveal(id){
  const target=document.getElementById(({N02:'N34',N03:'N35'})[id]||id);
  if(!target)return;
  const details=target.closest('details');
  if(details)details.open=true;
  target.scrollIntoView({block:'start'});
}
document.addEventListener('click',e=>{
  const a=e.target.closest('a[href^="#"]');
  if(!a||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
  if(search.open) search.close();
  if(a.dataset.labTarget){
    const frame=$('#stability-lab iframe');
    frame.closest('details').open=true;
    frame.src=frame.src.split('#')[0]+'#'+a.dataset.labTarget;
  }
  const id=a.hash.slice(1);
  if(id.startsWith('fig-'))document.getElementById(id)?.closest('details')?.setAttribute('open','');
  if(a.hash===location.hash){e.preventDefault();reveal(id)}
});
window.addEventListener('hashchange',()=>reveal(location.hash.slice(1)));
if(location.hash)document.fonts.ready.then(()=>reveal(location.hash.slice(1)));
for(const btn of $$('[data-solutions]')){
  const sols=$$('.hw .solution',btn.closest('article'));
  const opened=()=>sols.every(s=>s.open);
  const label=()=>btn.textContent=opened()?'收起本章解答':'展开本章解答';
  for(const s of sols)s.addEventListener('toggle',label);
  btn.onclick=()=>{const state=!opened();for(const s of sols)s.open=state};
}
let prev,queued=false;
function updateReading(){
  queued=false;
  $('#progress').style.width=100*scrollY/Math.max(1,document.documentElement.scrollHeight-innerHeight)+'%';
  const here=anchors.findLast(el=>el.getBoundingClientRect().top<=124);
  if(prev===here)return;
  prev=here;
  $('#mobile-toc').classList.toggle('show',!!here);
  if(!here)return;
  const i=Number(here.closest('article').id.slice(2))-1;
  const section=here.id||here.closest('article').id;
  chapterMenus.forEach((d,j)=>{d.open=i===j});
  for(const a of $$('aside details a'))a.classList.toggle('active',a.hash==='#'+section);
  const active=$('aside .active'),menu=$('aside');
  if(active && menu.offsetHeight){
    const y=active.getBoundingClientRect().top-menu.getBoundingClientRect().top;
    if(y<0||y+active.offsetHeight>menu.offsetHeight)menu.scrollTop+=y-menu.offsetHeight/2;
  }
}
window.addEventListener('scroll',()=>{if(!queued){queued=true;requestAnimationFrame(updateReading)}},{passive:true});
updateReading();
const photo=$('#photo');
for(const btn of $$('[data-hwphoto]'))btn.onclick=()=>{const template=document.getElementById('raw-'+btn.dataset.hwphoto);const img=template.content.querySelector('img').cloneNode();$('.photo-content',photo).replaceChildren(img);$('.dialog-head b',photo).textContent='作业原稿 '+btn.dataset.hwphoto;photo.showModal();};
for(const btn of $$('[data-photo]'))btn.onclick=()=>{$('.dialog-head b',photo).textContent='课堂原稿高清图';const img=$('img',btn).cloneNode();img.loading='eager';$('.photo-content',photo).replaceChildren(img);photo.showModal();};
photo.addEventListener('close',()=>$('.photo-content',photo).replaceChildren());
let beforePrint;
window.addEventListener('beforeprint',()=>{beforePrint=$$('.solution:not([open])');beforePrint.forEach(s=>s.open=true)});
window.addEventListener('afterprint',()=>beforePrint?.forEach(s=>s.open=false));
