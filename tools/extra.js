// Piecewise-linear cobweb paths are exact. The SIR curve uses its first integral.
function extraGraph(id, p) {
  const curves = [], dots = [], labels = [];
  const {cos, sin, PI, abs, sqrt, log} = Math;
  const sample = (N, fn) => Array.from({length: N + 1}, (_, i) => fn(i / N));
  function plot(points, color, arrow = false, dash = false) {
    curves.push({points, color, arrow, dash});
  }
  function circle(c, r, color, arrow = false, dash = false) {
    plot(sample(240, u => [c + r * cos(2 * PI * u), r * sin(2 * PI * u)]),
         color, arrow, dash);
  }
  function figure(title, caption, control, bounds, axes) {
    return {title, caption, control, bounds, axes, curves, dots, labels};
  }

  if (id === 'recurrence') {
    const control = ['递推系数 p', 0, 1.4, 0.05, 0.9];
    const a = p ?? control[4];
    const xs = [0, 1];
    for (let i = 2; i <= 18; i++) xs.push(a * (xs[i - 1] - xs[i - 2]));
    const ymax = 1.23 * Math.max(...xs.map(abs));
    plot(xs.map((x, n) => [n, x]), 0);
    xs.forEach((x, n) => dots.push([n, x, n < 2 ? 1 : 0]));
    const trend = a === 0 ? '第二步起恒为零。'
      : a < 1 ? '共轭根的模小于 1，振幅逐渐衰减。'
      : a === 1 ? '根在单位圆上，每六步回到原值。'
      : '共轭根的模大于 1，振幅逐渐放大。';
    return figure('递推中的振幅变化',
      '橙点给出初值 0 和 1，每步用 p 乘以最近两项的差（后一项减前一项）。青点是整数时刻的值，连线仅引导视线。' + trend,
      control, [-0.6, 18.8, -ymax, ymax], ['n', 'x']);
  }

  if (id === 'logistic') {
    const control = ['增长参数 λ', 0.2, 4, 0.05, 2.9];
    const a = p ?? control[4];
    const f = x => a * x * (1 - x);
    plot([[0, 0], [1, 1]], 4, false, true);
    plot(sample(160, x => [x, f(x)]), 0);
    let x = 0.12;
    const web = [[x, 0]];
    dots.push([x, 0, 1]);
    for (let n = 1; n <= 25; n++) {
      const y = f(x);
      web.push([x, y], [y, y]);
      x = y;
    }
    plot(web, 1);
    const fixed = a > 1 ? 1 - 1 / a : 0;
    dots.push([fixed, fixed, 2]);
    const trend = a <= 1 ? '轨道趋向零。'
      : a <= 3 ? '蓝点为吸引不动点，横坐标约为 ' + fixed.toFixed(3) + '。'
      : '蓝色正不动点已失稳，可观察轨道是否在多个值间往返。';
    return figure('沿蛛网读出迭代',
      '增长参数控制抛物线的高度。从 0.12 出发，沿橙线竖直到青色曲线，再水平到灰色对角线，重复 25 步。' + trend,
      control, [-0.06, 1.08, -0.09, 1.12], ['x', 'y']);
  }

  if (id === 'sir') {
    // Fractional units with K = 1, S(0) = 0.9, I(0) = 0.1, gamma = 1.
    const control = ['传播系数 β', 0.6, 4, 0.1, 2];
    const beta = p ?? control[4], critical = 1 / beta;
    const I = s => 1 - s + critical * log(s / 0.9);
    // Solve for the left intercept on the increasing branch using bisection.
    let lo = 0, hi = Math.min(critical, 0.9);
    for (let i = 0; i < 60; i++) {
      const mid = (hi + lo) / 2;
      if (I(mid) > 0) hi = mid;
      else lo = mid;
    }
    const end = hi;
    const sPeak = Math.min(critical, 0.9);
    if (critical <= 1) plot([[critical, 0], [critical, 0.50]], 2, false, true);
    plot(sample(400, u => {
      const s = 0.9 * (1 - u) + end * u;
      return [s, I(s)];
    }), 0, true);
    dots.push([0.9, 0.1, 0], [end, 0, 0], [sPeak, I(sPeak), 1]);
    labels.push([sPeak, I(sPeak) + 0.055, '峰值', 1]);
    const trend = critical < 0.9
      ? '青线自右向左，穿过蓝色阈值线时达到橙色峰值 ' + I(sPeak).toFixed(3) + '。'
      : '青线自右向左下降，橙色峰值就在起点。';
    return figure('沿相轨寻找感染峰值',
      '总量与移出系数均取 1，初值为 (0.9, 0.1)。' + trend + '传播系数为 ' +
      beta.toFixed(1) + ' 时，最终易感比例约为 ' + end.toFixed(3) + '。',
      control, [-0.06, 1.06, -0.06, 0.55], ['S', 'I']);
  }

  if (id === 'laurent') {
    const control = ['圆周半径 r', 0.4, 2.6, 0.1, 1.5];
    const r = Math.round((p ?? control[4]) * 10) / 10;
    circle(1, 1, 2, false, true);
    circle(1, 2, 2, false, true);
    circle(1, r, 0);
    plot([[1, 0], [1 + r / sqrt(2), r / sqrt(2)]], 0);
    dots.push([1, 0, 0], [0, 0, 1], [-1, 0, 1]);
    labels.push([1, -0.35, '中心', 0], [-1, 0.4, '−1', 1], [0, 0.4, '0', 1]);
    const expansion = r === 1 || r === 2 ? '青圆经过极点，不能在该圆周上使用同一 Laurent 展开。'
      : r < 1 ? '青圆内无极点，在中心展开时只需非负幂。'
      : r < 2 ? '青圆只包住 0，来自 0 的项用负幂，来自 −1 的项用非负幂。'
      : '青圆包住两个极点，两个极点的贡献都用负幂。';
    return figure('由极点距离划分圆环',
      '以 1 为中心，经过橙色极点的两道蓝色虚线划分出三个区域。改变半径可移动青圆。' + expansion,
      control, [-4.18, 6.18, -2.8, 2.8], ['Re', 'Im']);
  }

  if (id === 'residue') {
    const control = ['分母参数 a', 1.1, 2.3, 0.05, 2];
    const a = p ?? control[4];
    const outside = -a - sqrt(a * a - 1), inside = 1 / outside;
    circle(0, 1, 0, true);
    dots.push([outside, 0, 2], [inside, 0, 1]);
    labels.push([outside, 0.33, '外极点', 2], [inside, -0.34, '内极点', 1]);
    return figure('单位圆只包住一个极点',
      '分母 a + cos θ 经代换得到一对互为倒数的根。青色积分路径逆时针，只计入橙点 ' +
      inside.toFixed(3) + ' 的留数。蓝点 ' + outside.toFixed(3) + ' 始终在圆外。',
      control, [-5, 1.66, -1.8, 1.8], ['Re', 'Im']);
  }
}
