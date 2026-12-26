// Shared numerical geometry for the interactive diagrams and the printed figures.
function linearGraph(id, p) {
  const {PI, sin, cos, exp, abs, log} = Math;
  const curves = [], dots = [], labels = [];
  function plot(points, color, arrow = false, dash = false) {
    curves.push({points, color, arrow, dash});
    return points;
  }
  function sample(a, b, n, f) {
    return Array.from({length:n+1}, (_,i) => f(a + (b-a)*i/n));
  }
  function line(a, b, color, dash = false) {
    plot([a, b], color, false, dash);
  }
  function figure(title, caption, control, bounds, axes) {
    return {title, caption, control, bounds, axes, curves, dots, labels};
  }

  if (id === 'picard') {
    const control = ['迭代次数',1,7,1,2];
    const k = Math.round(p ?? control[4]);
    function approx(t, degree) {
      let s = 1;
      for (let i = degree; i > 0; --i) s = 1 + t*s/i;
      return s;
    }
    const ts = sample(-2.1, 2.1, 200, t => t);
    plot(ts.map(t => [t, approx(t,k-1)]), 4, false, true);
    plot(ts.map(t => [t, exp(t)]), 0);
    plot(ts.map(t => [t, approx(t,k)]), 1);
    line([2,approx(2,k)], [2,exp(2)], 2, true);
    dots.push([0,1,2], [2,exp(2),0], [2,approx(2,k),1]);
    const gap = (exp(2) - approx(2,k)).toFixed(4);
    return figure('逐次逼近指数曲线',
      '从水平线 1 出发，灰虚线是前一次迭代，橙线是第' + k + '次迭代，青线是真解。读 t = 2 处的高度差，本次误差约为 ' + gap + '。',
      control, [-2.25,2.35,-1.5,8.8], ['t','x']);
  }

  if (id === 'gronwall') {
    const control = ['终点（π 的倍数）',0.1,2,0.05,1.5];
    const s = p ?? control[4];
    // The logarithm keeps actual amplification and its upper bound legible together.
    const upper = u => u <= 0.5 ? sin(PI*u) : u <= 1.5 ? 2-sin(PI*u) : 4+sin(PI*u);
    const actual = u => sin(PI*u);
    plot(sample(0, 2, 240, u => [u,upper(u)]), 1);
    plot(sample(0, 2, 240, u => [u,actual(u)]), 0);
    line([s, -1.2], [s,4.2], 4, true);
    dots.push([s,upper(s),1], [s,actual(s),0]);
    return figure('实际偏差与 Gronwall 上界',
      '纵坐标是初值偏差放大倍数的自然对数。移动终点，青线对应实际的 ' + exp(actual(s)).toFixed(2) +
      ' 倍，橙线给出 ' + exp(upper(s)).toFixed(2) + ' 倍的上界。速度系数变负后，取绝对值会高估偏差。',
      control, [-0.12,2.12,-1.35,4.45], ['t/π','ln']);
  }

  if (id === 'fundamental') {
    const control = ['时刻 t',-0.8,1.2,0.05,0.8];
    const t = p ?? control[4], a = exp(t), b = sin(t);
    plot([[0,0],[1,0],[1,1],[0,1],[0,0]], 4, false, true);
    plot([[a,0],[a+b,1],[b,1]], 0);
    line([0,0],[a,0],2);
    line([0,0],[b,1],1);
    dots.push([a,0,2], [b,1,1], [a+b,1,0]);
    labels.push([b,1.15,'v₂',1], [a,-0.16,'v₁',2]);
    return figure('单位正方形的像',
      '灰虚线是起始正方形。蓝边与橙边分别是基本解矩阵的两列，随时间拉伸和倾斜。高度保持为 1，面积等于底边长，即 exp(t) ≈ ' + a.toFixed(3) + '。',
      control, [-1,4.6,-0.43,1.48], ['x₁','x₂']);
  }

  if (id === 'scalar') {
    const control = ['初速度',-1.5,1.5,0.1,0.5];
    const v = p ?? control[4];
    // Every solution has x(1)=0. The homogeneous kernel K(t,1) changes x'(1).
    const curve = w => sample(0.14, 3, 320, t => [t, (1+w)*t*t/3 + (1-2*w)/(6*t) - t/2]);
    for (const w of [-1.5,-0.75,0,0.75,1.5]) plot(curve(w),4,false,true);
    plot(curve(v),0);
    line([0.32,-0.68*v],[1.68,0.68*v],1);
    dots.push([1,0,1]);
    return figure('同一位置，不同初速度',
      '所有位移曲线都经过 (1, 0)。调节初速度可改变青线在这里的斜率，橙线是切线。灰虚线显示其他初速度的解，曲线之差只含齐次项。',
      control, [-0.09,3.15,-3,6.3], ['t','x']);
  }

  if (id === 'jordan') {
    const control = ['时刻 t',0,3,0.1,2];
    const t = p ?? control[4];
    for (const v of [-1,-0.5,0.5,1]) {
      const path = sample(-3.9,3.9,40, u => [u,v]);
      plot(v > 0 ? path : path.reverse(),0,true);
      dots.push([t*v,v,1]);
    }
    line([0,-1],[0,1],4,true);
    line([-t,-1],[t,1],1);
    dots.push([0,0,2]);
    return figure('二阶零特征值块的剪切',
      '青色轨线沿水平方向运动，初始竖直线段在时刻 t 变为橙线。上端点的横坐标是 ' + t.toFixed(1) +
      '。若把超对角元也置零，整个线段就始终留在原处。',
      control, [-4.2,4.2,-1.45,1.45], ['u','v']);
  }

  if (id === 'exponential') {
    const control = ['实部 α',-0.4,0.4,0.05,-0.2];
    const a = Math.round(100*(p ?? control[4])) / 100;
    const polar = (r,theta) => [r*cos(theta),r*sin(theta)];
    if (a === 0) {
      [0.7,1.5,2.4].forEach((r,i) =>
        plot(sample(0,2*PI,260,theta => polar(r,theta)),i,true));
    } else {
      // One continuous trace per solution, from the outer radius to within
      // 0.015 of the fixed point, or the reverse when the flow is outward.
      const T = log(2.4/0.015) / abs(a);
      const count = abs(a) <= 0.1 ? 1 : 2;
      for (let i=0; i<count; ++i) {
        const start = a < 0 ? 0 : -T;
        plot(sample(start, start+T, Math.ceil(45*T), t =>
          polar(2.4*exp(a*t), t+i*PI)),i,true);
      }
    }
    dots.push([0,0,4]);
    const behavior = a === 0 ? '半径不变，三条圆轨线都闭合' :
      a < 0 ? '半径衰减，轨线螺旋趋近原点' : '半径增加，轨线螺旋远离原点';
    return figure('实部控制半径，虚部控制转向',
      '固定角速度为 1，沿箭头逆时针走一周，半径乘以 ' + exp(2*PI*a).toFixed(3) +
      '。此时' + behavior + '。每条彩线跟踪一个解。',
      control, [-4.81,4.81,-2.6,2.6], ['x','y']);
  }

  if (id === 'floquet') {
    const control = ['平均增长率 a',-0.08,0.08,0.01,-0.04];
    const a = p ?? control[4];
    const period = 2*PI;
    const curve = plot(sample(0, 3*period, 450, t => [t,exp(a*t+sin(t))]),0);
    plot(sample(0, 3*period, 200, t => [t,exp(a*t)]),1,false,true);
    for (let j=0;j<=3;j++) dots.push([j*period,exp(a*j*period),1]);
    const height = 1.12*Math.max(...curve.map(pt => pt[1]));
    return figure('隔一个周期观察一次',
      '青线是从 1 出发的解，橙点每隔 2π 采样一次，橙虚线表示平均增长趋势。改变 a，相邻橙点的高度比为 exp(2πa) ≈ ' +
      exp(period*a).toFixed(3) + '。',
      control, [-0.8,3*period+0.8,-0.08*height,height], ['t','x']);
  }

  if (id === 'flow') {
    const control = ['时刻（π 的倍数）',0,2,0.025,0.3];
    const t = PI*(p ?? control[4]), x = sin(t), y = cos(t);
    plot(sample(0,2*PI,280,s => [sin(s),cos(s)]),0,true);
    line([0,0],[x,y],4,true);
    line([x,0],[x,y],2,true);
    line([0,y],[x,y],2,true);
    plot([[x,y],[x+0.48*y,y-0.48*x]],1,true);
    dots.push([0,0,4],[x,y,1],[0,1,2]);
    return figure('沿单位圆顺时针走一周',
      '蓝点是起点，橙点随时间沿青色圆周运动，橙色切向箭头给出速度方向。此刻横纵坐标约为 (' +
      x.toFixed(2) + ', ' + y.toFixed(2) + ')，半径恒为 1。',
      control, [-2.55,2.55,-1.38,1.38], ['x','y']);
  }

  throw new Error('Unknown linear diagram ' + id);
}
