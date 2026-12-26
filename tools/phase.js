// Every orbit is one ordered polyline. Negative steps are reversed before joining.
function phaseGraph(id, p, seed) {
  const {sin, cos, sqrt, exp, PI, hypot, abs, tanh} = Math;
  const sample = (n,f)=>Array.from({length:n+1},(_,i)=>f(i/n));
  const g={axes:['x','y'],bounds:[-3.7,3.7,-2,2],curves:[],dots:[],labels:[]};
  const set=(title,name,lo,hi,step,value,bounds,axes)=>{
    p ??= value;
    Object.assign(g,{title,control:[name,lo,hi,step,value]});
    if(bounds) g.bounds=bounds;
    if(axes) g.axes=axes;
  };
  const line=(points,color=0,arrow=true,dash=false)=>g.curves.push({points,color,arrow,dash});
  const dot=(x=0,y=0,color=1)=>g.dots.push([x,y,color]);
  const circle=(r,color=1,dir=1,dash=false)=>line(sample(240,t=>
    [r*cos(2*PI*t),dir*r*sin(2*PI*t)]),color,!dash,dash);
  const spread=(n,f)=>Array.from({length:n},(_,i)=>f(i*2*PI/n));
  const ring=(r,n)=>spread(n,t=>[r*cos(t),r*sin(t)]);
  // RK4 with a displacement cap in addition to a time step cap.
  const trace=(f, start, duration, turn=false)=>{
    const [a,b,c,d]=g.bounds, pts=[start];
    let [x,y]=start, angle=0, t=0;
    for(let i=0;i<3600 && t<abs(duration);i++){
      const k=f(x,y), speed=hypot(...k);
      if(speed<1e-5) break;
      const h=Math.sign(duration)*Math.min(abs(duration)-t,.044,(b-a)/230/speed);
      const m=f(x+h*k[0]/2,y+h*k[1]/2), n=f(x+h*m[0]/2,y+h*m[1]/2), l=f(x+h*n[0],y+h*n[1]);
      const u=x+h*(k[0]+2*m[0]+2*n[0]+l[0])/6;
      const v=y+h*(k[1]+2*m[1]+2*n[1]+l[1])/6;
      if(turn){
        angle+=Math.atan2((x-1)*(v-1)-(y-1)*(u-1),(x-1)*(u-1)+(y-1)*(v-1));
        if(angle>=2*PI){pts.push(start);break}
      }
      pts.push([u,v]); t+=abs(h); x=u;y=v;
      if(!turn && (x<a||x>b||y<c||y>d)) break;
    }
    return pts;
  };
  function field(f,starts,T=20,back=T,turn=false){
    const draw=(start,col)=>line([...trace(f,start,-back).slice(1).reverse(),...trace(f,start,T,turn)],col);
    starts.forEach((s,i)=>draw(s,i%3===0?2:0));
    g.pick=true;
    if(seed){draw(seed,3);dot(...seed,3)}
  }
  if(id==='e22-3'){
    set('放大原点附近的螺线','放大倍数',1,100,1,1,[-1.85,1.85,-1,1]);
    const r=.92,l=-Math.log(r);
    for(const [x,y] of ring(r,6)){
      const theta=Math.atan2(y,x);
      line([[x*p,y*p],[0,0]],4,false,true);
      line(sample(550,u=>{
        const t=12*u, a=theta+Math.log(1+t/l);
        return [p*r*exp(-t)*cos(a),p*r*exp(-t)*sin(a)];
      }));
    }
    dot();
    g.caption='灰虚线是线性化轨道，青线是原系统。坐标表示放大后的值。半径衰减太快，有限的屏幕无法展示所有圈数。';
  } else if(['polar','hopf','cover','e20-6','e22-4'].includes(id)){
    const hop=id!=='polar', hero=id==='cover';
    set(hop?'超临界 Hopf 分叉':'复根的实部与旋向',hop?'参数 μ':'实部 α',-1,1,.05,id==='e20-6'?-.4:id==='e22-4'?0:hop?.5:-.16,
        hero?[-2.35,2.35,-1.43,1.43]:[-3.1,3.1,-1.67,1.67]);
    const w=hop?1:-1;
    const f=(x,y)=>{const a=p-(hop?x*x+y*y:0);return [a*x-w*y,w*x+a*y]};
    if(!hop && !p) { [.32,.7,1.1,1.48].forEach(r=>circle(r,0,-1));field(f,[],2*PI,0); }
    else {
      const starts=hop?ring(1.36,hero?10:7):ring(1.2,4);
      if(hop&&p>0) starts.push(...ring(.35*sqrt(p),hero?4:3));
      field(f,starts,p===0?21:Math.min(45,6/abs(p)),hop&&p<=0?2:25);
    }
    if(hop&&p>0) circle(sqrt(p));
    dot(0,0,1);
    g.caption=hop?('角速度为 1，轨线逆时针。'+(p>0?'橙色圆的半径为 √μ ≈ '+sqrt(p).toFixed(3)+'。从两侧出发都趋向这条闭轨。':p<0?'原点是吸引焦点，半径最终指数衰减。':'此时没有非零极限环，半径按时间的负二分之一次方衰减。')):
      '取 β = 1，角速度为 −1。'+(p===0?'半径不变，每条圆周都是闭轨。':p>0?'实部为正，螺线顺时针向外。':'实部为负，螺线顺时针向内。');
  } else if(id==='portrait'){
    set('实根与特征直线','第二个根',-2,2,.25,1);
    field((x,y)=>[-x,p*y],ring(1.48,18),28,28);
    if(p!==0) dot();
    g.caption='取 x′ = −x，y′ = '+p+' y。'+(p>0?'沿横轴进入，沿纵轴离开，这是鞍点。':p===0?'纵轴上的每一点都保持静止。':p===-1?'两方向等速衰减，轨道是射线。':'两个方向均收缩，靠近原点时慢方向占优。');
  } else if(id==='linearize'){
    set('一次近似与三次项','高阶项系数',0,1,.1,1,[-2.6,2.6,-1.4,1.4]);
    field((x,y)=>[-2*p*(x**3+y**3),x-p*y**3],ring(1.1,10),35,20);
    if(p)dot();
    g.caption='用滑块同时缩放两个方程的三次项。'+(p?'轨线靠向原点。设系数为 p，取 V = (x² + p y⁴)/2，交叉项仍可消去。':'只留一次项时是竖直剪切，纵轴全是平衡点。');
  } else if(id==='pendulum'||id==='h04'||id==='e20-5'){
    set('单摆的相平面','阻尼 a',0,3,.1,id==='h04'?0:id==='e20-5'?1.2:.4,[-5.55,5.55,-3,3],id==='h04'?['y','x']:['q','v']);
    const f=(x,y)=>[y,-sin(x)-p*y];
    if(p===0){
      for(const E of [.15,.58,1.27,1.88,2,2.36,3.35,4.32]){
        const a=E<=2?Math.acos(1-E):5.55;
        for(const center of E<=2?[-2*PI,0,2*PI]:[0]){
          const upper=sample(360,t=>{const x=-a*cos(PI*t);return [center+x,sqrt(Math.max(0,2*(E-1+cos(x))))]});
          const lower=upper.map(([x,y])=>[x,-y]).reverse();
          if(E<2)line(upper.concat(lower));
          else [upper,lower].forEach(pts=>line(pts,E===2?1:2));
        }
      }
    }
    const starts=[];
    if(p) for(const s of [-1,1]){
      for(const v of [.5,1.15,1.9,2.75])starts.push([0,v*s]);
      for(const v of [-1.6,-.65,.28,1.15,2.65])starts.push([s*PI,v*s]);
      starts.push([s*(PI-.005),-s*.005*(sqrt(p*p+4)-p)/2]);
    }
    field(f,starts,p?Math.min(100,16/p+8):22,p?20:0);
    [-PI,0,PI].forEach(x=>dot(x));
    g.caption='取重力系数为 1，横轴为摆角。'+(p===0?'橙色分界线穿过相邻摆井之间的鞍点，内部振动，外部转圈。':(p<2?'螺旋进入最低点，角速度会反复变号。':p===2?'临界阻尼下最低点是退化结点。':'过阻尼下最低点是稳定结点，慢方向控制最终回落。')+' 两侧鞍点位于 ±π。');
  } else if(/^h0[5-8]$/.test(id)){
    const [cx,cy,f,desc]={
      h05:[0,0,(x,y)=>[-4*x+y,-3*x],'稳定结点，慢方向的斜率为 3。'],
      h06:[0,0,(x,y)=>[4*x+y,-3*x],'不稳定结点，箭头沿两条特征直线向外。'],
      h07:[0,5,(x,y)=>[-x-5+y,-3*x],'先把纵坐标减 5，再绕新原点顺时针旋入。'],
      h08:[-2.5,0,(x,y)=>[y,-2*x-2*y-5],'平移到负半轴，沿顺时针旋入。']
    }[id];
    set('作业相图 · '+desc.split('，')[0],'初值半径',.5,2,.1,1.65,[cx-4.25,cx+4.25,cy-2.3,cy+2.3]);
    const starts=ring(p,12).map(([x,y])=>[x+cx,y+cy]);
    field(f,starts);dot(cx,cy);
    if(id==='h05'||id==='h06'){
      const s=id==='h05'?1:-1;
      for(const k of [1,3])for(const d of [-1,1]){
        const pts=[[d*2.3/k,s*d*2.3],[0,0]];line(s===1?pts:pts.reverse(),1);
      }
    }
    g.caption='平衡点 ('+cx+', '+cy+')。'+desc;
  } else if(id==='stability'){
    set('连续 Logistic 方程的解族','初值',-.5,2,.05,.2,[-.2,6,-1.2,2.2],['t','x']);
    for(const a of [-.25,0,.1,.4,1,1.8,p]){
      const pts=[];
      for(let i=0;i<=300;i++){const t=i/50,x=a/(a+(1-a)*exp(-t));if(x< -1.3 || (a<0&&x>=0))break;pts.push([t,x])}
      line(pts,a===p?1:0,false);
    }
    dot(0,p);
    g.caption='橙线是所选初值对应的解。'+(p===0?'零解静止，但微小扰动会被放大。':p<0?'负初值向下逃逸，在 t ≈ '+Math.log(1-1/p).toFixed(2)+' 时发散。':'所有正初值趋向 1，且不越过平衡解。');
  } else if(id==='energy'){
    set('守恒与单调的分界','参数 η',-1,0,.05,-.5);
    field((x,y)=>[-2*y+x*y*y,x+p*x*x*y],[[.5,0],[1,0],[1.65,0],[1.88,0],[2.6,0]],p===-.5?25:30,p===-.5?30:18);
    if(p<0)for(const s of [-1,1])for(const t of [-1,1]) dot(s*sqrt(-1/p),t*sqrt(2));
    dot();g.caption='取改后的系统，F = x² + 2y²。'+(p===-.5?'导数为零，轨线沿等值线运动，部分等值线上还有平衡点。':p<-.5?'能量沿轨线不增。':'能量沿轨线不减。');
  } else if(id==='lyapunov'){
    set('半负定导数的零集','能量层 V',.05,.8,.05,.25,[-2.6,2.6,-1.4,1.4]);
    field((x,y)=>[-x-y+y*(x+y),x-x*(x+y)],ring(sqrt(2*p),6),28,0);
    circle(sqrt(2*p),3,1,true);dot();dot(0,1);
    g.caption='从虚线等值圆出发，能量导数为 −x²。'+(p<.5?'圆盘不包含 (0, 1)，原点是其中唯一的不变点。':'圆盘已经包含另一个平衡点 (0, 1)，不能断言整个圆盘都被原点吸引。');
  } else if(id==='cycle'||id==='h20'||id==='e22-5'){
    const exam=id==='e22-5', hw=id==='h20';
    set(exam?'非圆形极限环':'从两侧趋近周期轨','内侧初始半径',.1,.9,.05,.35);
    const f=exam?(x,y)=>[x-y-x*(x*x+1.5*y*y),x+y-y*(x*x+.5*y*y)]:
      hw?(x,y)=>[y,-x+y*(1-x*x-y*y)]:(x,y)=>[x+y-x*(x*x+y*y),-x+y-y*(x*x+y*y)];
    field(f,ring(p,3).concat(ring(1.87,6)),17,12);
    if(exam){
      const pts=trace(f,[.8,0],30);
      line(pts.slice(-180),1);
      [sqrt(16/17),sqrt(2)].forEach(r=>circle(r,4,1,true));
    } else circle(1,1,-1);
    dot();
    g.caption=exam?'灰色虚线是缩小后的环域边界。橙线取长时间积分后的末段，逼近吸引环，并非正圆。':'橙色圆是稳定极限环。半径小于 1 的轨道向外，外部轨道向内，均顺时针绕行。';
  } else if(id==='dulac'){
    set('乘上 1/(xy) 后散度为负','猎物增长率',1.2,3,.1,2,[-.2,5.35,-.2,2.8]);
    field((x,y)=>[x*(p-x-y),y*(x-1)],[[.08,.3],[.05,1.65],[.7,2.76],[2,.05],[4,.9]],30,12);
    dot(1,p-1);g.caption='把例题中的 2 换成增长率参数，乘子不变。正象限中的轨道可以旋转，但不能闭合。';
  } else if(id==='predator'){
    set('捕食者与猎物','共同死亡增量',0,.65,.05,0,[-.4,4.595,-.18,2.52]);
    // U = x/(1+p), V = y/(1-p). Integrate a single circuit in scaled coordinates.
    const a=1+p,b=1-p;
    const f=(u,v)=>[b*u*(1-v),a*v*(u-1)];
    for(const r of [.26,.56,1,1.5]){
      const pts=trace(f,[1+r/a,1],25,true);
      line(pts.map(([x,y])=>[a*x,b*y]));
    }
    dot(a,b);
    g.caption='原参数均为 1，干预后共存点为 ('+a.toFixed(2)+', '+b.toFixed(2)+')。向右下方移动意味着猎物的周期均值上升，捕食者的周期均值下降。';
  } else if(id==='neural'){
    set('激活函数与泄漏项的交点','权重 w',0,3,.1,1.8,[-4.8,4.8,-2.6,2.6],['x','输出']);
    line([[-4,-4],[4,4]],2,false);
    line(sample(260,t=>{const x=9.6*t-4.8;return [x,p*tanh(x)]}),0,false);
    dot();
    if(p>1){
      let x=p;for(let i=0;i<100;i++)x=p*tanh(x);
      dot(x,x);dot(-x,-x);
    }
    g.caption='青线 w tanh x 与蓝线 y = x 的交点是平衡状态。'+(p>1?'两侧两个交点吸引，原点排斥。':'只有原点。');
  } else if(id==='sync'){
    set('相位差与同步','反馈 k',-1,.2,.05,-.35,[0,12,-2.4,2.4],['t','状态']);
    line(sample(320,t=>[12*t,cos(12*t)]),0,false);
    line(sample(320,t=>[12*t,cos(12*t)-1.65*exp(p*12*t)*cos(12*t)]),2,false);
    line(sample(160,t=>[12*t,1.65*exp(p*12*t)]),1,false,true);
    g.caption='青线和蓝线分别是两个旋转系统的第一分量。橙色虚线是误差范数，负反馈时它指数趋零。';
  } else return null;
  return g;
}
