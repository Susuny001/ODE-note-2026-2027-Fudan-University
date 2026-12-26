function geometry(id,p,seed){
  if (['flow','picard','gronwall','exponential','jordan','scalar','floquet','fundamental'].includes(id))
    return linearGraph(id,p);
  if (['laurent','residue','logistic','recurrence','sir'].includes(id))
    return extraGraph(id,p);
  const data=phaseGraph(id,p,seed);
  if(!data) throw Error("Missing diagram "+id);
  return data;
}
// Shared by the printed vector plates and the inline interactive graphs.
function diagram(id,g,print=false){
  const hero=id==='cover';
  const [a,b,c,d]=g.bounds, W=740, H=hero?450:400;
  const pad=hero?0:34, scale=1-2*pad/W;
  const X=x=>pad+W*scale*(x-a)/(b-a), Y=y=>(1-scale)*H/2+H*scale*(d-y)/(d-c);
  const color=['#00796f','#d4532f','#3262a4','#b37a06','#849696'];
  const round=x=>Number(x.toFixed(2));
  const svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+W+' '+H+'" width="'+W+'" height="'+H+'" role="img" aria-label="'+g.title+'">'];
  const add=s=>svg.push(s);
  const clip='clip-'+id;
  add('<defs><clipPath id="'+clip+'"><rect x="'+X(a)+'" y="'+Y(d)+'" width="'+W*scale+'" height="'+H*scale+'"/></clipPath></defs>');
  const path=(pts,stroke,w,dash)=>add('<path d="M'+pts.map(t=>t.map(round).join(',')).join(' ')+'" fill="none" stroke="'+stroke+'" stroke-width="'+w+'" stroke-linejoin="round" stroke-linecap="round" '+(dash?'stroke-dasharray="6 6"':'')+'/>');
  const label=(x,y,s,fill='#506962',size=16)=>add('<text x="'+round(x)+'" y="'+round(y)+'" text-anchor="middle" font-family="DejaVu Sans, Noto Sans CJK SC, sans-serif" font-size="'+size+'" fill="'+fill+'">'+s+'</text>');
  function ticks(lo,hi,n){
    const step0=(hi-lo)/n, dec=10**Math.floor(Math.log10(step0));
    const step=[1,2,2.5,5,10].find(v=>v*dec>=step0)*dec;
    const ts=[];
    for(let i=Math.ceil(lo/step);i<=Math.floor(hi/step);i++)ts.push(round(i*step));
    return ts;
  }
  const grid=hero?'#c6dcd4':'#dfe9e6', gray=hero?'#a3b9b3':'#90a7a3';
  for(const x of ticks(a,b,hero?19:11)){
    path([[X(x),Y(c)],[X(x),Y(d)]],grid,1);
    if(!hero)label(X(x),H-1,x);
  }
  for(const y of ticks(c,d,hero?12:6)){
    path([[X(a),Y(y)],[X(b),Y(y)]],grid,1);
    if(!hero)label(16,Y(y)+5,y);
  }
  const y0=Y(Math.max(c,Math.min(d,0))),x0=X(Math.max(a,Math.min(b,0)));
  path([[X(a),y0],[X(b),y0]],gray,1.5);
  path([[x0,Y(c)],[x0,Y(d)]],gray,1.5);
  if(!hero){
    label(W-16,y0+5,g.axes[0],'#163e36',17);
    label(x0,14,g.axes[1],'#163e36',17);
  }
  add('<g clip-path="url(#'+clip+')">');
  for(const {points,color:i=0,arrow,dash} of g.curves){
    const pts=[], lengths=[];
    let sum=0,last;
    for(const [x,y] of points){
      const now=[X(x),Y(y)];
      if(last){
        const dist=Math.hypot(now[0]-last[0],now[1]-last[1]);
        if(dist<.32 && points.length>50) continue;
        if(x>=a && x<=b && y>=c && y<=d) sum+=dist;
      }
      pts.push(now);lengths.push(sum);last=now;
    }
    if(pts.length<2)continue;
    const ink=hero&&i===2?color[0]:color[i];
    path(pts,ink,dash?1.7:hero?i===1?4:2.6:i===1?3:2.35,dash);
    if(arrow && sum>20){
      for(const frac of sum>550?[.13,.57]:[.56]){
        const j=Math.max(1,lengths.findIndex(u=>u>=sum*frac));
        const [u,v]=pts[j-1], [x,y]=pts[j], angle=Math.atan2(y-v,x-u)*180/Math.PI;
        const t=(frac*sum-lengths[j-1])/(lengths[j]-lengths[j-1]);
        add('<path d="M-6 -5 L7 0 L-6 5 L-3 0 Z" fill="'+ink+'" transform="translate('+round(u+(x-u)*t)+' '+round(v+(y-v)*t)+') rotate('+round(angle)+') scale('+(hero?1.5:1.1)+')"/>');
      }
    }
  }
  for(const [x,y,i=0] of g.dots)
    add('<circle cx="'+round(X(x))+'" cy="'+round(Y(y))+'" r="'+(hero?7:5)+'" fill="'+color[i]+'" stroke="#fff" stroke-width="1.5"/>');
  add('</g>');
  for (const [x,y,s,i=0] of g.labels) label(X(x),Y(y)+5,s,color[i],17);
  return svg.join('')+'</svg>';
}
