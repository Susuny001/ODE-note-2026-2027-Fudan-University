## e20-1|recurrence|2020 第1题|2020 第1题

（9 分）实数 $p$ 为参数，求 $x_{n+1}-p x_n+p x_{n-1}=0$，$n=1,2,\ldots$ 的通项。

### 解答

设 $x_n=r^n$，代入原差分方程。当 $r\ne0$ 时，
$$r^{n-1}(r^2-pr+p)=0,\qquad r^2-pr+p=0.$$
这是[[recurrence|二阶常系数齐次差分方程的特征方程]]。判别式 $\Delta=p^2-4p=p(p-4)$。分别讨论：

（1）$p<0$ 或 $p>4$。两根 $r_1=(p+\sqrt\Delta)/2,r_2=(p-\sqrt\Delta)/2$ 相异，且 $r_1r_2=p\ne0$。因此
$$x_n=Ar_1^n+Br_2^n.$$
若给定 $x_0,x_1$，则 $A+B=x_0,r_1A+r_2B=x_1$，解得
$$A=\frac{x_1-r_2x_0}{r_1-r_2},\qquad B=\frac{r_1x_0-x_1}{r_1-r_2}.$$
原方程由前两项递推决定，故这已经包含全部解。

（2）$0<p<4$。两根为
$$r_{1,2}=\frac p2\pm\frac i2\sqrt{4p-p^2}=\sqrt p(\cos\theta\pm i\sin\theta),\quad \cos\theta=\frac{\sqrt p}{2},\quad0<\theta<\frac\pi2.$$
由 Euler 公式取实、虚部，
$$x_n=p^{n/2}(A\cos n\theta+B\sin n\theta),\quad A=x_0,\quad B=\frac{x_1/\sqrt p-x_0\cos\theta}{\sin\theta}.$$

（3）$p=4$。特征方程为 $(r-2)^2=0$。令 $x_n=2^nu_n$，则
$$2^{n+1}u_{n+1}-4\cdot2^nu_n+4\cdot2^{n-1}u_{n-1}=0,$$
$$u_{n+1}-2u_n+u_{n-1}=0,\quad u_{n+1}-u_n=u_n-u_{n-1}.$$
于是 $u_n=A+Bn$，$x_n=(A+Bn)2^n$，其中 $A=x_0,B=x_1/2-x_0$。

（4）$p=0$。原方程退化为 $x_{n+1}=0$（$n\ge1$），因此
$$x_0=A,\quad x_1=B,\quad x_n=0\quad(n\ge2).$$
注意：此时不能套用非零重根公式，否则会丢掉独立的初值 $x_1$。

## e20-2|stability,jordan|2020 第2题|2020 第2题

（9 分）对 $\dot x+Ax=0$，其中

$$A=\begin{pmatrix}\alpha&0&0\\0&\alpha&\alpha\\0&0&\alpha\end{pmatrix},\qquad \alpha\in\mathbb R,$$

分别求零解在 Lyapunov 意义下稳定、渐近稳定和不稳定的条件。

### 解答

先写成 $\dot x=-Ax$。设初时刻为 $t=0$（任意 $t_0$ 时将 $t$ 换成 $t-t_0$）。令
$$N=\begin{pmatrix}0&0&0\\0&0&1\\0&0&0\end{pmatrix},\qquad A=\alpha(I+N),\quad N^2=0.$$
由[[exponential|矩阵指数的幂级数与可交换矩阵指数乘法公式]]，
$$e^{-At}=e^{-\alpha t}e^{-\alpha tN}=e^{-\alpha t}(I-\alpha tN).$$
所以设 $x(0)=(a,b,c)^T$，得
$$x(t)=e^{-\alpha t}\begin{pmatrix}a\\b-\alpha tc\\c\end{pmatrix}.$$

（1）$\alpha>0$。对欧氏范数，由 $\|Nx(0)\|\le\|x(0)\|$，
$$\|x(t)\|\le (1+\alpha t)e^{-\alpha t}\|x(0)\|\le\|x(0)\|\quad(t\ge0).$$
最后一个不等式由 $(1+u)e^{-u}$ 在 $u\ge0$ 递减、初值为 1 得到。任给 $\varepsilon>0$，取 $\delta=\varepsilon$，即可满足[[stability|Lyapunov 稳定的定义]]。又因 $e^{-\alpha t},te^{-\alpha t}\to0$，有 $x(t)\to0$，故零解渐近稳定。

（2）$\alpha=0$。这时 $A=0$，每一解 $x(t)=x(0)$，仍取 $\delta=\varepsilon$ 即得稳定。但是对任意非零初值，$x(t)$ 都不趋于 0，因此不渐近稳定。

（3）$\alpha<0$。令 $x(0)=(a,0,0)^T$，$a\ne0$，则 $\|x(t)\|=|a|e^{|\alpha|t}\to\infty$。例如固定 $\varepsilon=1$，任取 $\delta>0$，取 $0<|a|<\min\{\delta,1\}$，当 $t=\ln(1/|a|)/|\alpha|$ 时解已达到距离 1，故零解不稳定。

综上：稳定当且仅当 $\alpha\ge0$；渐近稳定当且仅当 $\alpha>0$；不稳定当且仅当 $\alpha<0$。特别注意，$\alpha=0$ 时矩阵的非对角元也为零。

## e20-3|laurent|2020 第3题|2020 第3题

（15 分）说明 $f(z)=1/[(1-z)(2-z)]$ 的解析区域，分别在 $0<|1-z|<1$ 和 $1<|2-z|<+\infty$ 上写出 Laurent 展开。

### 解答

因为 $(1-z)(2-z)$ 是整函数，仅在 $z=1,2$ 有零点，且
$$\lim_{z\to1}(z-1)f(z)=-1,\qquad\lim_{z\to2}(z-2)f(z)=1,$$
这两个极限均有限且不为零，因此 $1,2$ 均为一阶极点。由[[laurent|解析域、孤立奇点及 Laurent 展开]]，$f$ 的解析区域为 $\mathbb C\setminus\{1,2\}$。

（1）令 $w=z-1$。$0<|w|<1$，于是 $1-z=-w,2-z=1-w$。
$$\begin{aligned} f(z)&=-\frac{1}{w(1-w)}=-\frac1w\sum_{n=0}^{\infty}w^n\\ &=-\frac1{z-1}-1-(z-1)-(z-1)^2-\cdots=-\sum_{n=0}^{\infty}(z-1)^{n-1}. \end{aligned}$$
（2）令 $v=z-2$。$|v|>1$，此时 $|v^{-1}|<1$，
$$\begin{aligned} f(z)&=\frac1{v(v+1)}=v^{-2}\frac1{1+v^{-1}}\\ &=v^{-2}\sum_{n=0}^{\infty}(-v^{-1})^n=\sum_{n=0}^{\infty}(-1)^n(z-2)^{-n-2}. \end{aligned}$$
这里两次均使用几何级数 $(1-q)^{-1}=\sum_{n\ge0}q^n$，分别有 $q=w$ 与 $q=-v^{-1}$。

## e20-4|residue,laurent|2020 第4题|2020 第4题

（10 分）用留数定理求 $\displaystyle I=\int_0^\infty\frac{\sin^2 x}{x^2}\,dx$。

### 解答

原积分收敛：$x\to0$ 时 $\sin^2x/x^2\to1$，$x\ge1$ 时 $0\le\sin^2x/x^2\le x^{-2}$。令
$$F(z)=\frac{1-e^{2iz}}{z^2}.$$
展开 $e^{2iz}=1+2iz-2z^2+O(z^3)$，故
$$F(z)=-\frac{2i}{z}+2+O(z),\qquad\operatorname{Res}_{z=0}F(z)=-2i.$$

取 $R>\varepsilon>0$。积分路线为 $[-R,-\varepsilon]$、上方小半圆（顺时针）、$[\varepsilon,R]$、上方大半圆（逆时针），闭合区域中无极点。用[[residue|留数定理]] $\oint F(z)dz=2\pi i\sum\operatorname{Res}F$，
$$\int_{-R}^{-\varepsilon}F(x)dx+\int_{\varepsilon}^{R}F(x)dx+\int_{C_\varepsilon}F(z)dz+\int_{C_R}F(z)dz=0.$$
大弧上 $|e^{2iz}|=e^{-2\operatorname{Im}z}\le1$，于是
$$\left|\int_{C_R}F(z)dz\right|\le\pi R\frac{2}{R^2}=\frac{2\pi}{R}\to0.$$
小弧取 $z=\varepsilon e^{i\theta}$，$\theta$ 从 $\pi$ 到 0，$dz=iz\,d\theta$，
$$\int_{C_\varepsilon}F(z)dz=\int_\pi^0(-2i+O(\varepsilon))i\,d\theta=-2\pi+O(\varepsilon).$$
令 $\varepsilon\downarrow0,R\to\infty$，取实部（实部为普通收敛积分），
$$\begin{aligned}2\pi&=\int_{-\infty}^{\infty}\frac{1-\cos2x}{x^2}dx\\ &=2\int_0^\infty\frac{2\sin^2x}{x^2}dx=4I.\end{aligned}$$
故 $I=\pi/2$。

## e20-5|pendulum,energy,portrait|2020 第5题|2020 第5题

（10 分）写出有阻尼单摆的运动方程，确定相应二维系统的奇点类型，并画出相平面上的大致轨线。

### 解答

设摆长 $\ell$，质点质量 $m$，相对竖直向下方向的摆角为 $q$，阻力矩为 $-c\dot q$（$c>0$）。由转动方程
$$m\ell^2\ddot q=-mg\ell\sin q-c\dot q,$$
令 $a=c/(m\ell^2)>0,b=g/\ell>0,v=\dot q$，得到
$$\ddot q+a\dot q+b\sin q=0,\qquad\dot q=v,\quad\dot v=-b\sin q-av.$$

求平衡点：$v=0$，$b\sin q=0$，所以为 $(k\pi,0)$，$k\in\mathbb Z$。在平衡点令 $q=k\pi+u$，由 $\sin(k\pi+u)=(-1)^ku+O(u^3)$ 得一次近似矩阵及特征方程
$$J_k=\begin{pmatrix}0&1\\-(-1)^kb&-a\end{pmatrix},\qquad\det(\lambda I-J_k)=\lambda^2+a\lambda+(-1)^kb=0.$$
按[[portrait|平面系统的特征根分类]]及[[linearize|Perron 一次近似判据]]：

（1）$k$ 奇数时，$\lambda_{1,2}=(-a\pm\sqrt{a^2+4b})/2$ 一正一负，为鞍点。

（2）$k$ 偶数时，$\lambda_{1,2}=(-a\pm\sqrt{a^2-4b})/2$。若 $a^2<4b$，实部为 $-a/2<0$，为稳定焦点；若 $a^2>4b$，两根均负且相异，为稳定结点；若 $a^2=4b$，均为 $-a/2$，且 $J_k+(a/2)I$ 的秩为 1，故只有一个独立特征方向，为稳定退化结点。

画相轨使用[[pendulum|有阻尼单摆的相图]]。上半平面 $\dot q=v>0$（向右），下半平面向左。在偶数平衡点右侧横轴 $\dot v=-b\sin q<0$，左侧 $\dot v>0$，故欠阻尼振荡为顺时针。
$$E(q,v)=\frac12v^2+b(1-\cos q),\quad\dot E=v(-b\sin q-av)+b\sin q\,v=-av^2\le0.$$
鞍点能量为 $2b$，其两条出发支在非平衡段严格损失能量。若从鞍点向未来进入相邻势阱，则对任意有限时刻 $t_1$ 已有 $E(t_1)<2b$，此后不能到达势阱两端的鞍点，且 $q,v$ 留在该势阱的紧子水平集。$\dot E=0$ 时 $v=0$，要始终留在这集合还需 $\dot v=-b\sin q=0$，势阱内只有下垂平衡点。由[[lyapunov|不变集判别法]]，出发支趋向相邻下垂位置。鞍点的稳定支是不同归宿的分界线。欠阻尼画内旋轨线；临界、过阻尼沿实特征方向汇入。

若有周期解，则 $0=E(T)-E(0)=-a\int_0^Tv^2dt$，故 $v\equiv0$，从而 $\sin q=0$，只能是平衡解，不存在非平凡闭轨。

## e20-6|hopf,polar|2020 第6题|2020 第6题

（10 分）写出随参数变化发生超临界 Hopf 分叉的标准型，求解并画出不同参数下的相轨。

### 解答

标准型取角速度 1：
$$\dot x=\mu x-y-x(x^2+y^2),\qquad\dot y=x+\mu y-y(x^2+y^2).$$
设 $x(0)=r_0\cos\theta_0,y(0)=r_0\sin\theta_0$。若 $r_0=0$，由解的唯一性 $x=y=0$。若 $r_0>0$，由[[polar|极坐标变换公式]]，
$$\begin{aligned}r\dot r&=x\dot x+y\dot y=\mu r^2-r^4,\\ r^2\dot\theta&=x\dot y-y\dot x=r^2, \end{aligned}$$
即 $\dot r=\mu r-r^3,\dot\theta=1$。角方程解得 $\theta(t)=\theta_0+t$。令 $u=r^{-2}$，则
$$\dot u=-2r^{-3}\dot r=-2\mu u+2,\qquad (e^{2\mu t}u)'=2e^{2\mu t}.$$
在 $[0,t]$ 上积分得
$$u(t)=\begin{cases} r_0^{-2}e^{-2\mu t}+(1-e^{-2\mu t})/\mu,&\mu\ne0,\\ r_0^{-2}+2t,&\mu=0. \end{cases}$$
故
$$x(t)=u(t)^{-1/2}\cos(\theta_0+t),\quad y(t)=u(t)^{-1/2}\sin(\theta_0+t),$$
在包含初时刻且 $u>0$ 的区间成立。对 $t\ge0$ 上式始终有定义。

讨论 $\dot r=r(\mu-r^2)$ 的符号：

（1）$\mu<0$：任意 $r>0$ 均有 $\dot r<0$，且由解式知 $r(t)\to0$，原点稳定焦点。

（2）$\mu=0$：$\dot r=-r^3<0$，$r(t)=(r_0^{-2}+2t)^{-1/2}\to0$，仍是稳定焦点，衰减为代数速度。

（3）$\mu>0$：原点附近 $\dot r>0$，原点不稳定焦点；$0<r<\sqrt\mu$ 时 $\dot r>0$，$r>\sqrt\mu$ 时 $\dot r<0$。非零径向平衡是 $r=\sqrt\mu$，且径向导数 $\mu-3r^2=-2\mu<0$，故对应双侧吸引的孤立闭轨，周期 $2\pi$。

相图按[[hopf|超临界 Hopf 分叉相图]]绘制，三图均逆时针；第三图圆内外分别外旋和内旋，吸引圆在 $\mu>0$ 一侧产生并随 $\mu\downarrow0$ 缩到原点，故为超临界分叉。

## e20-7|logistic|2020 第7题|2020 第7题

（10 分）一维离散系统 $x_{n+1}=\lambda x_n(1-x_n)$，$n=0,1,\ldots$，$0<\lambda\le3$。讨论参数变化时解趋向何种轨道并证明。原卷问句中的 $a$ 按前文记作 $\lambda$。

### 解答

记 $f(x)=\lambda x(1-x)$。先讨论通常的种群初值 $0<x_0<1$。对 $0<\lambda\le3$，有
$$0<f(x)\le\lambda/4\le3/4<1\quad(0<x<1).$$
故以后各项仍在 $(0,1)$ 中。解 $f(x)=x$，得不动点 $0$ 和 $p=1-1/\lambda$，且
$$f(x)-x=\lambda x(p-x).$$

（1）$0<\lambda\le1$。此时 $p\le0$，故 $0<x_{n+1}<x_n$。由单调有界定理，$x_n\to L\ge0$；由 $f$ 连续得 $L=f(L)$，只有 $L=0$。

（2）$1<\lambda\le2$。一步以后 $0<x_n\le\lambda/4\le1/2$。在 $[0,1/2]$ 上 $f'(x)=\lambda(1-2x)\ge0$，且 $p\in(0,1/2]$。若 $x_n<p$，则
$$x_n<x_{n+1}=f(x_n)\le f(p)=p;$$
若 $x_n>p$，则 $p=f(p)\le x_{n+1}<x_n$。两种情况均单调有界，极限为正不动点 $p$。

（3）$2<\lambda\le3$。此时 $p>1/2$。若轨道一直低于 $1/2$，则它严格递增且有界，必趋于一个正且不超过 $1/2$ 的不动点，与 $p>1/2$ 矛盾。因此从某步起进入 $J=[1/2,\lambda/4]$。在 $J$ 上 $f$ 递减，
$$\begin{aligned}f(1/2)&=\lambda/4,\\ f(\lambda/4)-1/2&=\lambda^2(4-\lambda)/16-1/2\\ &=(\lambda-2)(-\lambda^2+2\lambda+4)/16\ge0. \end{aligned}$$
故 $f(J)\subset J$，$g=f\circ f$ 在 $J$ 递增。计算
$$\begin{aligned} g(x)-x &=\lambda^2x(1-x)[1-\lambda x(1-x)]-x\\ &=-\lambda^3x^4+2\lambda^3x^3-(\lambda^3+\lambda^2)x^2+(\lambda^2-1)x\\ &=-\lambda x(x-p)\big[\lambda^2x^2-\lambda(\lambda+1)x+\lambda+1\big]. \end{aligned}$$
括号内二次式的判别式为 $\lambda^2(\lambda+1)(\lambda-3)$。$\lambda<3$ 时二次式恒正；$\lambda=3$ 时为 $9(x-2/3)^2$，唯一零点恰为 $p$。因此 $g$ 在 $J$ 内仅有一个不动点 $p$；在 $p$ 左侧 $g(x)>x$，右侧 $g(x)<x$。又因 $g$ 递增，$g(x)$ 不越过 $g(p)=p$，故偶数间隔子列单调有界，极限为 $p$；另一子列由 $f$ 连续也趋于 $p$。临界值 3 仍无非平凡二周期（不能只由 $f'(p)=-1$ 作结论）。

补充原题初值未限定。若 $x_0=0,1$，以后恒为 0；若 $x_0\notin[0,1]$，则 $x_1=u<0$，负半轴不变。若 $u<p$，由 $f(u)-u<0$ 严格递减，无负的不动点可作为低于 $u$ 的有限极限，故趋于 $-\infty$；若 $u=p$，以后恒为 $p$；若 $p<u<0$，严格递增且上界为 0，极限只能为 0。正常种群区间的结论见[[logistic|Logistic 映射的参数与不动点]]。

## e20-8|predator,energy|2020 第8题|2020 第8题

（10 分）蝗虫数量 $x$、益鸟数量 $y$ 满足

$$\dot x=x(a-by),\qquad \dot y=y(-c+dx),\qquad a,b,c,d>0.$$

（a）求符合生态学意义的奇点及类型，求一个周期内两种群的平均数量。（b）若杀虫剂对两个种群有同样的抑制作用，用平均值说明变化。

### 解答

（a）令 $\dot x=\dot y=0$。由 $x(a-by)=0,y(-c+dx)=0$ 在非负象限得
$$O=(0,0),\qquad P=(c/d,a/b).$$
雅可比矩阵为
$$J(x,y)=\begin{pmatrix}a-by&-bx\\dy&-c+dx\end{pmatrix}.$$
在 $O$ 处为 $\operatorname{diag}(a,-c)$，特征值异号，故鞍点；在 $P$ 处
$$J(P)=\begin{pmatrix}0&-bc/d\\da/b&0\end{pmatrix},\quad\det(\lambda I-J(P))=\lambda^2+ac,$$
特征值为 $\pm i\sqrt{ac}$。由[[linearize|一次近似的判别条件]]，纯虚根不能直接断言原非线性系统为中心。

在正象限取
$$H=dx-c\ln x+by-a\ln y.$$
沿着解，
$$\begin{aligned}\dot H&=(d-c/x)x(a-by)+(b-a/y)y(-c+dx)\\ &=(dx-c)(a-by)+(by-a)(dx-c)=0.\end{aligned}$$
又 $\nabla H(P)=0$，$D^2H=\operatorname{diag}(c/x^2,a/y^2)$ 正定，故 $P$ 是唯一最小点。$x,y$ 趋向坐标轴或任一分量趋于无穷时 $H\to+\infty$。因此 $H>H(P)$ 的每条水平集为紧严格凸子水平集的光滑边界，且不含平衡点。原系统沿其切线且速度不为零，故这些闭曲线是周期轨道，$P$ 为中心。

设某周期轨道的周期为 $T$，平均数 $\bar x=T^{-1}\int_0^Tx(t)dt$，$\bar y=T^{-1}\int_0^Ty(t)dt$，利用[[predator|捕食模型的周期积分公式]]：
$$\begin{aligned}0&=\ln x(T)-\ln x(0)=\int_0^T(a-by)dt=aT-bT\bar y,\\ 0&=\ln y(T)-\ln y(0)=\int_0^T(-c+dx)dt=-cT+dT\bar x. \end{aligned}$$
于是 $\bar x=c/d,\bar y=a/b$。

（b）把「同样抑制作用」理解为两个种群的单位个体损失率均增加 $h>0$。新模型为 $\dot x=x(a-h-by),\dot y=y[-(c+h)+dx]$。当 $h<a$，两新参数仍为正，重复（a）的周期积分，
$$\bar x_{\mathrm{new}}=(c+h)/d>c/d,\qquad\bar y_{\mathrm{new}}=(a-h)/b<a/b.$$
因此益鸟平均数量下降，蝗虫平均数量反而上升。如果 $h\ge a$，在正象限 $\dot x<0$，不会再有周期解，不能继续使用上述周期平均公式。这里的结论是模型对长期周期平均的比较，并非施药瞬间的种群变化。

## e20-9|energy,lyapunov|2020 第9题|2020 第9题

（11 分）设 $\Phi(p,q)=p^4+\lambda q^2$，$\lambda\ne0$，考虑参数为 $\lambda,\xi$ 的系统

$$\dot x=-\lambda y+xy^2,\qquad \dot y=2x^3+\frac{\xi}{\lambda}x^4y.$$

（a）若 $\Phi(x,y)=C$（$C$ 为任意正常数）是 $\xi=\xi_0$ 时的首次积分，求 $\xi_0$。（b）证明 $\xi\ne\xi_0$ 时无闭轨。（c）当 $\lambda>0,\xi<\xi_0$ 时用 Lyapunov 直接法判断零解稳定性。

### 解答

（a）沿任意解，按[[energy|首次积分的微分条件]] $d\Phi/dt=\nabla\Phi\cdot f=0$，
$$\begin{aligned}\frac{d\Phi}{dt} &=4x^3(-\lambda y+xy^2)+2\lambda y\left(2x^3+\frac\xi\lambda x^4y\right)\\ &=-4\lambda x^3y+4x^4y^2+4\lambda x^3y+2\xi x^4y^2\\ &=2(2+\xi)x^4y^2. \end{aligned}$$
对任意 $C>0$，可取 $y\ne0$ 充分小使 $C-\lambda y^2>0$，再令 $x=(C-\lambda y^2)^{1/4}\ne0$。要使该等值线不变，须 $2+\xi=0$；反过来 $\xi=-2$ 时导数对任意点均为零，故 $\xi_0=-2$。

（b）设 $\xi\ne-2$，若周期为 $T>0$ 的非平凡闭轨存在，则
$$0=\Phi(x(T),y(T))-\Phi(x(0),y(0))=2(2+\xi)\int_0^T x^4(t)y^2(t)dt.$$
由于因子 $2(2+\xi)\ne0$，且被积函数非负、连续，必有 $x^4(t)y^2(t)\equiv0$。即全轨都在两坐标轴并集上。若某点 $x=0,y\ne0$，则 $\dot x=-\lambda y\ne0$，短时间后离开轴（此时 $y$ 连续仍非零）；若 $y=0,x\ne0$，则 $\dot y=2x^3\ne0$，同理离开轴。仅原点能始终留在其中，矛盾。故无非平凡闭轨。

（c）$\lambda>0,\xi<-2$。取 $V=x^4+\lambda y^2$，$V(0,0)=0$ 且非原点处 $V>0$，并且 $\dot V=2(2+\xi)x^4y^2\le0$。任给 $\varepsilon>0$，在圆周 $x^2+y^2=\varepsilon^2$ 上 $V$ 的最小值为 $m_\varepsilon>0$。由连续性取 $\delta>0$，使初值范数 $<\delta$ 则 $V(x_0,y_0)<m_\varepsilon$，于是解不可能首次到达该圆周，否则 $V(t)\ge m_\varepsilon$ 与 $V(t)\le V(0)$ 矛盾，故零解稳定。
又 $V\to+\infty$ 当范数趋于无穷，初值所定闭子水平集为紧集且正不变，故解可延拓到所有正时间。由（b）中对坐标轴的讨论，$\dot V=0$ 内最大不变集仅为原点。应用[[lyapunov|Krasovskii–Barbashin 判别法（或不变性原理）]]，每条轨道均趋向原点，故零解全局渐近稳定。注意 $\dot V$ 只是半负定，不能直接套负定判据。

## e20-10|neural,exponential,fundamental|2020 第10题|2020 第10题

（6 分）连续型神经网络以 $x_0$ 为输入、$x(t_1)$ 为输出，给定 $t_1>0$，

$$x(t_1)=x_0+\int_0^{t_1} f(x(s))\,ds,\qquad f(x)=Ax.$$

已有 $N$ 对训练数据，记为 $(a_j,b_j)$，分别为输入和输出。设计框架尽可能精确地确定架构函数。

### 解答

对题中积分方程求导，即得 $\dot x=Ax,x(0)=x_0$。根据[[exponential|常系数线性系统的矩阵指数解]]，各训练样本 $(a_j,b_j)$ 的预测输出为 $\hat b_j=e^{t_1 A}a_j$。令
$$X=(a_1,\ldots,a_N),\quad Y=(b_1,\ldots,b_N),\quad L(A)=\frac1{2N}\|e^{t_1A}X-Y\|_F^2+\frac\eta2\|A\|_F^2.$$
$\eta\ge0$ 表示可选的正则化系数。也可以先拟合终点矩阵 $M=e^{t_1A}$；对 $\frac12\|MX-Y\|_F^2$ 求微分，
$$dL_M=\operatorname{tr}[(MX-Y)^TdM X],\qquad\nabla_M L_M=(MX-Y)X^T.$$
令其为零，若 $XX^T$ 可逆，则 $\hat M=YX^T(XX^T)^{-1}$；否则使用 Moore–Penrose 伪逆得最小范数估计 $\hat M=YX^+$。若 $\hat M$ 有实矩阵对数，可取 $\hat A=t_1^{-1}\log\hat M$。噪声可能使 $\hat M$ 无实矩阵对数，故下面给出直接关于 $A$ 的迭代方法。

设样本轨道 $x_j(s)=e^{sA}a_j$，从 $s=0$ 正向计算至 $t_1$。定义伴随向量
$$\dot q_j=-A^Tq_j,\qquad q_j(t_1)=x_j(t_1)-b_j.$$
从终时刻反向求解。给参数一个扰动 $\delta A$，状态扰动满足
$$\delta\dot x_j=A\delta x_j+\delta A\,x_j,\quad\delta x_j(0)=0.$$
因此
$$\begin{aligned} \frac d{ds}(q_j^T\delta x_j)&=(-A^Tq_j)^T\delta x_j+q_j^T(A\delta x_j+\delta A\,x_j)\\ &=q_j^T\delta A\,x_j,\\ (x_j(t_1)-b_j)^T\delta x_j(t_1)&=\int_0^{t_1}q_j^T\delta A\,x_jds. \end{aligned}$$
利用 $q_j^T\delta A\,x_j=\operatorname{tr}[(q_jx_j^T)^T\delta A]$，得
$$\nabla_A L=\frac1N\sum_{j=1}^N\int_0^{t_1}q_j(s)x_j(s)^Tds+\eta A.$$
于是选初始矩阵 $A^{(0)}$、步长 $\rho_k>0$，进行迭代 $A^{(k+1)}=A^{(k)}-\rho_k\nabla_A L(A^{(k)})$，用验证集评估残差，选定停止时刻与正则化强度，最终输出 $\hat f(x)=\hat A x$（见[[neural|连续型神经网络参数辨识]]）。

补充：单一时刻输入输出关系即使精确也不必唯一确定 $A$。例如 $A=0$ 与 $A=(2\pi/t_1)\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ 均有 $e^{t_1 A}=I$。若有多个时刻数据，可以共同拟合相应终点映射，减少此类歧义。

## e22-1a|laurent|2022 A 第1题（1-1）|2022 A 第1题（1-1）

（10 分）给出 $f(z)=1/(z^2+z^3)$ 在复平面上的解析区域并论证。分别在 $1<|z|<+\infty$ 和 $1<|z-1|<2$ 上写出 Laurent 展开。

### 解答

分母可写为 $z^2(1+z)$，仅在 $0,-1$ 处为零。又
$$\lim_{z\to0}z^2f(z)=1,\qquad\lim_{z\to-1}(z+1)f(z)=1,$$
故 $0$ 是二阶极点，$-1$ 是一阶极点，除此二点外分母均不为零，所以解析区域为 $\mathbb C\setminus\{0,-1\}$。

（1）$|z|>1$，有 $|z^{-1}|<1$，按[[laurent|几何级数形式的 Laurent 展开]]，
$$f(z)=\frac1{z^3(1+z^{-1})}=z^{-3}\sum_{n=0}^{\infty}(-z^{-1})^n=\sum_{n=0}^{\infty}(-1)^nz^{-n-3}.$$

（2）$1<|z-1|<2$。令 $w=z-1$。先做部分分式分解，设
$$\frac1{z^2(z+1)}=\frac A z+\frac B{z^2}+\frac C{z+1}.$$
同乘以 $z^2(z+1)$，比较系数：
$$1=A z(z+1)+B(z+1)+Cz^2=(A+C)z^2+(A+B)z+B,$$
故 $B=1,A=-1,C=1$。于是
$$f(z)=\frac1{(1+w)^2}-\frac1{1+w}+\frac1{2+w}=-\frac1{w(1+1/w)^2}+\frac1{2(1+w/2)}.$$
由 $1/(1+u)=\sum_{n=0}^\infty(-1)^nu^n$（$|u|<1$）逐项求导，
$$-\frac1{(1+u)^2}=\sum_{n=1}^{\infty}(-1)^nnu^{n-1},\quad\frac1{(1+u)^2}=\sum_{n=0}^{\infty}(-1)^n(n+1)u^n.$$
代入 $u=1/w$ 及另一几何级数 $q=-w/2$，
$$\begin{aligned}f(z)&=-\frac1w\sum_{n=0}^{\infty}(-1)^n(n+1)w^{-n}+\frac12\sum_{n=0}^{\infty}(-w/2)^n\\ &=\sum_{n=0}^{\infty}(-1)^{n+1}(n+1)(z-1)^{-n-1}+\sum_{n=0}^{\infty}\frac{(-1)^n(z-1)^n}{2^{n+1}}. \end{aligned}$$
两个级数分别要求 $|w|>1$ 与 $|w|<2$，交集恰为题中圆环。

## e22-1b|residue|2022 A 第1题（1-2）|2022 A 第1题（1-2）

（10 分）设 $a>1$，利用留数定理计算 $\displaystyle I=\int_0^{2\pi}\frac{d\theta}{a+\cos\theta}$。

### 解答

因为 $a>1$，原积分被积函数连续且正。取 $z=e^{i\theta}$，当 $\theta$ 从 0 变到 $2\pi$ 时，$z$ 沿单位圆逆时针绕一周。利用 $\cos\theta=(z+z^{-1})/2,d\theta=dz/(iz)$，
$$\begin{aligned}I&=\oint_{|z|=1}\frac{1}{a+(z+z^{-1})/2}\frac{dz}{iz}\\ &=\frac2i\oint_{|z|=1}\frac{dz}{z^2+2az+1}. \end{aligned}$$
令 $F(z)=1/(z^2+2az+1)$。分母两根 $z_\pm=-a\pm\sqrt{a^2-1}$。由
$$z_+=-\frac1{a+\sqrt{a^2-1}},\qquad z_+z_-=1,$$
得 $|z_+|<1,|z_-|>1$，故圆内仅有简单极点 $z_+$，且圆周不经过极点。其留数为
$$\operatorname{Res}_{z=z_+}F=\lim_{z\to z_+}\frac{z-z_+}{(z-z_+)(z-z_-)}=\frac1{z_+-z_-}=\frac1{2\sqrt{a^2-1}}.$$
应用[[residue|留数定理]]，
$$I=\frac2i\cdot2\pi i\cdot\frac1{2\sqrt{a^2-1}}=\frac{2\pi}{\sqrt{a^2-1}}.$$

## e22-2|lyapunov|2022 A 第2题|2022 A 第2题

设 $\Phi(p,q)=p^4+q^2+(p+q)^2$，平面系统为 $\dot x=y$，$\dot y=-x^3-y$。

（2-1，5 分）$\Phi(x,y)=C$，$C\ge0$，是否为首次积分？证明结论。（2-2，6 分）证明 $\lim_{t\to+\infty}[x^2(t)+y^2(t)]=0$。

### 解答

（2-1）若 $\Phi$ 为首次积分，则沿任意轨线恒定，须满足[[energy|首次积分的微分判据]]。这里沿解计算：
$$\begin{aligned} \frac{d\Phi}{dt} &=4x^3\dot x+2y\dot y+2(x+y)(\dot x+\dot y)\\ &=4x^3y+2y(-x^3-y)+2(x+y)(-x^3)\\ &=4x^3y-2x^3y-2y^2-2x^4-2x^3y\\ &=-2(x^4+y^2). \end{aligned}$$
除原点外导数严格小于 0。$\Phi(x,y)=C>0$ 的点都不是原点，沿经过这些点的轨线 $\Phi$ 不恒定，故 $\Phi$ 不是首次积分。$C=0$ 时等值集只含原点，单独一条平衡解不等于整个函数守恒。

（2-2）设任意初值 $(x_0,y_0)$，$V=\Phi=x^4+y^2+(x+y)^2$，正定且 $V\ge x^4+y^2$，$\dot V=-2(x^4+y^2)$ 负定。由 $V(t)\le V(0)$ 知解留在紧集 $\{V\le V(0)\}$，向量场为多项式，故解可以延拓到全部正时间。

由单调有界性 $V(t)\downarrow L\ge0$。若 $L>0$，集合 $K=\{(x,y):L\le V\le V(0)\}$ 非空紧致且不含原点。连续函数 $x^4+y^2$ 在 $K$ 上有正最小值 $m$。故对全部 $t\ge0$，
$$\begin{aligned}\dot V(t)&\le-2m,\\ V(t)&=V(0)+\int_0^t\dot V(s)ds\le V(0)-2mt\longrightarrow-\infty, \end{aligned}$$
与 $V(t)\ge0$ 矛盾。因此 $L=0$，有
$$0\le y^2(t)\le V(t)\to0,\qquad0\le x^2(t)\le\sqrt{V(t)}\to0,$$
从而 $\lim_{t\to+\infty}[x^2(t)+y^2(t)]=0$。

亦可由[[lyapunov|Lyapunov 直接法的渐近稳定判据]]（$V$ 正定，$\dot V$ 负定）结合紧子水平集直接得到全局渐近稳定。

## e22-3|linearize,polar,portrait|2022 A 第3题|2022 A 第3题

（12 分）记 $r^2=x^2+y^2$。原卷写 $x^2+y^2>0$，但分母在 $r=1$ 时也为零；因此在 $r>0$ 且 $r\ne1$ 时，

$$\dot x=-x+\frac{2y}{\ln r^2},\qquad \dot y=-y-\frac{2x}{\ln r^2}.$$

原点处两个分式都按 $0$ 定义。判断原系统和一次近似系统在原点的奇点类型，若不一致，说明违反了 Perron 定理的什么条件。

### 解答

原点附近只考虑 $0<r<1$。写 $\dot X=-IX+g(X)$，$X=(x,y)^T$，有
$$g(X)=\frac2{\ln r^2}\begin{pmatrix}y\\-x\end{pmatrix},\qquad\|g(X)\|=\frac{2r}{|\ln r^2|}=\frac r{|\ln r|}.$$
因此 $\lim_{r\downarrow0}\|g(X)\|/r=0$，一次近似为 $\dot X=-IX$。其特征根均为 $-1$、有两个独立特征向量，解为 $X=e^{-t}X(0)$，即非零相轨均沿指向原点的直线，原点是稳定星形结点。

原系统用[[polar|极坐标的径向、角向速度公式]] $\dot r=(x\dot x+y\dot y)/r$，$\dot\theta=(x\dot y-y\dot x)/r^2$：
$$\begin{aligned} r\dot r&=x(-x+2y/\ln r^2)+y(-y-2x/\ln r^2)=-r^2,\\ r^2\dot\theta&=x(-y-2x/\ln r^2)-y(-x+2y/\ln r^2)=-2r^2/\ln r^2. \end{aligned}$$
故 $\dot r=-r$、$\dot\theta=-1/\ln r$。若初值 $0<r_0<1$，$r(t)=r_0e^{-t}$，于是
$$\begin{aligned}\theta(t)-\theta_0&=\int_0^t\frac{-ds}{\ln r_0-s}=\int_0^t\frac{ds}{s-\ln r_0}\\ &=\ln\frac{t-\ln r_0}{-\ln r_0}. \end{aligned}$$
当 $t\to+\infty$ 时，$r\to0$、$\theta\to+\infty$。同时 $\dot\theta>0$，故非零解绕原点逆时针旋转无穷多圈并趋于原点，原点为稳定焦点。原系统和一次近似的奇点类型不同。

由[[linearize|Perron 判别的高阶余项条件]]，若要保证结点与焦点等相轨形状的对应，余项要有额外幂次衰减，即存在 $\varepsilon>0$ 使 $g=O(r^{1+\varepsilon})$。本系统对任意 $\varepsilon>0$，
$$\frac{\|g(X)\|}{r^{1+\varepsilon}}=\frac1{r^\varepsilon|\ln r|}\to+\infty,$$
因为令 $s=-\ln r\to+\infty$，$r^\varepsilon|\ln r|=se^{-\varepsilon s}\to0$，故该条件不满足。注意两系统都渐近稳定，不能保持的是相轨形状。

## e22-4|hopf,polar,cycle|2022 A 第4题|2022 A 第4题

（10 分）设 $\omega\ne0$，求解平面自治系统

$$\begin{aligned}\dot x&=\mu x-\omega y-x(x^2+y^2),\\\dot y&=\omega x+\mu y-y(x^2+y^2).\end{aligned}$$

画出参数 $\mu$ 依次为负、为零、为正时相轨变化的超临界 Hopf 分叉图形。

### 解答

初值为 $(x_0,y_0)$。零初值时有恒零解，非零初值记 $r_0=\sqrt{x_0^2+y_0^2}>0,\theta_0$ 为初始极角。由[[polar|极坐标变换]]，
$$\begin{aligned} r\dot r&=x(\mu x-\omega y-xr^2)+y(\omega x+\mu y-yr^2)=\mu r^2-r^4,\\ r^2\dot\theta&=x(\omega x+\mu y-yr^2)-y(\mu x-\omega y-xr^2)=\omega r^2. \end{aligned}$$
即 $\dot r=\mu r-r^3$，$\theta(t)=\theta_0+\omega t$。令 $u=r^{-2}$，则 $\dot u+2\mu u=2$，$u(0)=r_0^{-2}$。
$$e^{2\mu t}u(t)-r_0^{-2}=2\int_0^t e^{2\mu s}\,ds=\begin{cases}(e^{2\mu t}-1)/\mu,&\mu\ne0,\\2t,&\mu=0.\end{cases}$$
故
$$r(t)=\begin{cases}\dfrac{r_0e^{\mu t}}{\sqrt{1+(r_0^2/\mu)(e^{2\mu t}-1)}},&\mu\ne0,\\[4pt]\dfrac{r_0}{\sqrt{1+2r_0^2t}},&\mu=0.\end{cases}$$
原方程的解为 $x(t)=r(t)\cos(\theta_0+\omega t),y(t)=r(t)\sin(\theta_0+\omega t)$，取包含 0 且根式为正的区间；对所有 $t\ge0$ 都有定义。

讨论径向方程 $\dot r=r(\mu-r^2)$。

（1）$\mu<0$ 时，$r>0$ 总有 $\dot r<0$，并且由解式 $r(t)\to0$，原点稳定焦点。

（2）$\mu=0$ 时，$\dot r=-r^3<0$，$r(t)=r_0/\sqrt{1+2r_0^2t}\to0$，仍为稳定焦点；但相比指数衰减，近原点绕得更密。例如每转一周的时长 $T=2\pi/|\omega|$，此时 $r(t+T)/r(t)\to1$，而 $\mu<0$ 时该比值趋于 $e^{\mu T}<1$。

（3）$\mu>0$ 时，$0<r<\sqrt\mu$ 则 $\dot r>0$，$r>\sqrt\mu$ 则 $\dot r<0$。因此原点不稳定，非零径向平衡 $r=\sqrt\mu$ 两侧都趋向此半径。又 $\dot\theta=\omega\ne0$，这个圆是孤立的周期轨道，周期 $2\pi/|\omega|$。径向扰动的一阶方程系数为 $\partial_r(\mu r-r^3)|_{\sqrt\mu}=-2\mu<0$，故为双侧吸引的稳定极限环。

参见[[hopf|超临界 Hopf 分叉图]]。$\omega>0$ 时轨线逆时针，$\omega<0$ 时顺时针。三张相图分别是内旋、较慢内旋、圆内外分别外旋和内旋。参数振幅图中 $r=0$ 支在 $\mu\le0$ 稳定、$\mu>0$ 不稳定；正侧产生稳定的 $r=\sqrt\mu$ 支且趋近零。

## e22-5|cycle,floquet,dulac|2022 A 第5题|2022 A 第5题

（7 分）证明系统

$$\begin{aligned}\dot x&=x-y-x(x^2+\tfrac32 y^2),\\\dot y&=x+y-y(x^2+\tfrac12 y^2)\end{aligned}$$

在 $D=\{(x,y)\in\mathbb R^2\mid1/4\le x^2+y^2\le4\}$ 中存在极限环，并判断稳定性。

### 解答

记 $s=x^2+y^2>0,u=y^2/s\in[0,1]$。由原方程
$$\begin{aligned} \dot s&=2x[x-y-x(x^2+3y^2/2)]+2y[x+y-y(x^2+y^2/2)]\\ &=2s-2x^4-5x^2y^2-y^4=2s[1-sA(u)],\\ A(u)&=(1-u)^2+\tfrac52u(1-u)+\tfrac12u^2=1+\tfrac12u-u^2=\tfrac{17}{16}-(u-\tfrac14)^2. \end{aligned}$$
所以 $1/2\le A\le17/16$。在内圈 $s=1/4$ 时 $\dot s\ge2s(1-17/64)>0$；在外圈 $s=4$ 时 $\dot s\le2s(1-4/2)<0$。因此轨线从两边界都进入环域，$D$ 为紧正不变集。

再缩小可能包含平衡点或周期轨道的范围。若 $s<16/17$，则 $\dot s>0$；若 $s>2$，则 $\dot s<0$。平衡点必须位于
$$D_1=\{(x,y):16/17\le s\le2\}.$$
任一完全落在 $D$ 中的周期轨道也必须如此，因为 $s(t)$ 在一周期内取得最大、最小值，这两个点上 $\dot s=0$，故 $s_{\min}\ge16/17,s_{\max}\le2$。

排除平衡点。由[[polar|极角公式]]，
$$\begin{aligned}\dot\theta&=\frac{x\dot y-y\dot x}{s}=\frac{s+xy^3}{s}\\ &=1+s\cos\theta\sin^3\theta. \end{aligned}$$
令 $u=\sin^2\theta$。$|\cos\theta\sin^3\theta|^2=(1-u)u^3$，求导为 $u^2(3-4u)$，最大值在 $u=3/4$ 处等于 $27/256$，故
$$\dot\theta\ge1-\frac{3\sqrt3}{16}s\ge1-\frac{3\sqrt3}{8}>0\qquad((x,y)\in D_1).$$
因此 $D_1$ 中没有平衡点，结合前述范围知整个 $D$ 都无平衡点。应用[[cycle|Poincaré–Bendixson 环域定理]]，$D$ 内存在周期轨道。

证明该轨道孤立且唯一。设右端为 $F=(P,Q)$，其散度为
$$\operatorname{div}F=\frac{\partial P}{\partial x}+\frac{\partial Q}{\partial y}=1-3x^2-\frac32y^2+1-x^2-\frac32y^2=2-4x^2-3y^2.$$
在 $D_1$ 上 $\operatorname{div}F\le2-3s\le-14/17<0$。若有两条不同周期轨，由 [[N20|自治系统轨线不相交性质]]，它们互不相交，而且由 $\dot\theta>0$ 都围住原点。周期轨是简单闭曲线，由 Jordan 曲线定理，它绕内部原点的绕数为 1；每条射线与每条周期轨恰交一次。因此两轨围成的夹层仍位于 $D_1$ 内（每条射线上的内外半径都在该区间）。设为 $G$；沿边界轨道向量场切向，故外向通量为零。但由 Green 公式
$$0=\int_{\partial G}F\cdot n\,dl=\iint_G\operatorname{div}F\,dxdy<0,$$
矛盾。因而周期轨唯一，且位于 $D$ 内部（原环域边界均严格横截），故为孤立极限环。

最后设该闭轨为 $\Gamma(t)$、周期 $T>0$。沿闭轨的变分方程为 $\dot\eta=DF(\Gamma(t))\eta$。由[[floquet|Liouville 行列式公式]]，一周期基本解矩阵的行列式是 $\exp(\int_0^T\operatorname{div}F(\Gamma(t))dt)$。自治方程的切向解 $\dot\Gamma(t)$ 为周期解，故有一个乘子为 1；另一横向乘子为
$$\rho=\exp\left(\int_0^T\operatorname{div}F(\Gamma(t))dt\right)\le e^{-14T/17}<1,$$
且 $\rho>0$。所以极限环双侧吸引。注意不能在原环域中直接应用单连通域无闭轨判据：环域有孔，且原环域散度不处处为负。

## e22-6a|sir,energy|2022 A 第6题（6-1、6-2）|2022 A 第6题（6-1、6-2）

易感者、感染者、移出者数量分别为 $S,I,R$，总量 $K=S+I+R$ 固定。初值为 $(S_0,I_0,0)$，传播与移出系数 $\beta,\gamma>0$。基本 SIR 模型为

$$\dot S=-\beta SI,\qquad \dot I=\beta SI-\gamma I,\qquad R_0=\beta S_0/\gamma.$$

（6-1，12 分）讨论基本再生数 $R_0>1$ 和 $R_0<1$ 时的流行情况，画出 $R_0>1$ 时的 $(S,I)$ 相轨。（6-2，5 分）令 $S_\infty=\lim_{t\to\infty}S(t)$，用 $S_0,I_0,K,S_\infty$ 表示 $R_0$。

### 解答

设 $S_0,I_0>0$，$K=S_0+I_0$。记 $s_*=\gamma/\beta$，则 $R_0=S_0/s_*$。由基本方程和 $\dot R=\gamma I$，有
$$\begin{aligned} S(t)&=S_0\exp\left(-\beta\int_0^t I(s)ds\right)>0,\\ I(t)&=I_0\exp\left(\int_0^t[\beta S(s)-\gamma]ds\right)>0. \end{aligned}$$
$\dot S<0$、$\dot R>0$，再由 $S+I+R=K$ 知三者有界，解可以延拓到全部正时间。$S$ 递减、$R$ 递增，各有极限，$I=K-S-R$ 也有极限。由
$$\int_0^\infty I(s)ds=\frac{R_\infty-R(0)}\gamma\le\frac K\gamma,$$
和 $I\ge0$ 且有极限，必有 $I_\infty=0$。同时 $S_\infty=S_0e^{-\beta\int_0^\infty I(s)ds}>0$。

（6-1）因 $\dot I=\beta I(S-s_*)$：

① $R_0<1$ 时 $S_0<s_*$，且 $S(t)\le S_0$，故 $\dot I/I\le \beta S_0-\gamma<0$，积分得 $I(t)\le I_0e^{(\beta S_0-\gamma)t}\to0$，感染量从开始即下降。

② $R_0>1$ 时 $S_0>s_*$，初期 $\dot I>0$。若始终 $S\ge s_*$，则 $I$ 不减，与 $I_\infty=0$ 矛盾。因此连续严格递减的 $S$ 恰好一次跨过 $s_*$；此刻 $I$ 达到唯一最大值，此后下降。

根据[[sir|SIR 相轨的变量分离积分]]，在 $S,I>0$ 时，
$$\frac{dI}{dS}=\frac{\beta SI-\gamma I}{-\beta SI}=-1+\frac{s_*}{S}.$$
从初值积分至 $(S,I)$，
$$\begin{aligned}I-I_0&=\int_{S_0}^S(-1+s_*/u)du=-(S-S_0)+s_*\ln(S/S_0),\\ I(S)&=K-S+s_*\ln(S/S_0). \end{aligned}$$

② $R_0>1$ 时最大值为 $I_{\max}=K-s_*-s_*\ln R_0$。图中横轴为 $S$、纵轴为 $I$，箭头始终向左；从 $(S_0,I_0)$ 左上行，至 $S=s_*$ 水平通过峰值，再向左下行，最终趋于 $(S_\infty,0)$。

（6-2）在轨线方程中令 $t\to\infty$，用 $I_\infty=0$ 得
$$0=K-S_\infty+s_*\ln(S_\infty/S_0),\qquad s_*=\frac{K-S_\infty}{\ln(S_0/S_\infty)}.$$
由于 $S_\infty<S_0$，对数为正。因此
$$R_0=\frac{S_0}{s_*}=\frac{S_0\ln(S_0/S_\infty)}{K-S_\infty}=\frac{S_0\ln(S_0/S_\infty)}{S_0+I_0-S_\infty}.$$
若 $I_0=0$，原轨道为无病平衡值，不能由终值资料反推出传播系数与再生数；若 $S_0=0$，不存在新的感染者，$R_0=0$，对数公式不适用。

## e22-6b|sir,linearize,dulac|2022 A 第6题（6-3、6-4）|2022 A 第6题（6-3、6-4）

加入相同的出生率与自然死亡率 $b>0$，总量 $K$ 不变，初值为 $(S_0,I_0,0)$，无垂直感染。设 $\beta,\gamma>0$，

$$\begin{aligned}\dot S&=b(K-S)-\beta SI,\\\dot I&=\beta SI-(b+\gamma)I,\qquad R_1=\frac{\beta K}{b+\gamma}.\end{aligned}$$

（6-3，5 分）$R_1<1$ 时求奇点并判断稳定性。（6-4，11 分）$R_1>1$ 时求奇点并判断稳定性，说明有流行病学意义的区域内是否有闭轨。

### 解答

记 $\delta=b+\gamma$。可行三角形 $D=\{S,I\ge0,S+I\le K\}$。$S=0$ 时 $\dot S=bK>0$；$I=0$ 时 $\dot I=0$；$S+I=K$ 时 $\dot S+\dot I=b(K-S)-\delta I=-\gamma I\le0$，故 $D$ 正不变。

求奇点，联立
$$\begin{cases}b(K-S)-\beta SI=0,\\I(\beta S-\delta)=0.\end{cases}$$
若 $I=0$，则 $S=K$；若 $\beta S=\delta$，则 $b(K-\delta/\beta)=\delta I$，故
$$E_0=(K,0),\qquad E_*=\left(\frac\delta\beta,\frac b\beta(R_1-1)\right).$$
雅可比矩阵
$$J(S,I)=\begin{pmatrix}-b-\beta I&-\beta S\\\beta I&\beta S-\delta\end{pmatrix}.$$
在两点分别是
$$J(E_0)=\begin{pmatrix}-b&-\beta K\\0&\delta(R_1-1)\end{pmatrix},\quad J(E_*)=\begin{pmatrix}-bR_1&-\delta\\ b(R_1-1)&0\end{pmatrix}.$$

（6-3）$R_1<1$。$E_*$ 的感染量为负，故不在可行域（整个平面中其行列式 $b\delta(R_1-1)<0$，为鞍点）。$E_0$ 的两个特征值 $-b$ 与 $\delta(R_1-1)$ 均负，由[[stability|特征值实部为负的稳定性判据]]知渐近稳定。
此外在可行域 $S\le K$，$\dot I/I=\beta S-\delta\le\delta(R_1-1)<0$，所以 $I\to0$。从总量关系 $R=K-S-I$，$\dot R=\gamma I-bR$，积分因子给
$$R(t)=R(0)e^{-bt}+\gamma\int_0^t e^{-b(t-s)}I(s)ds\to0.$$
例如将积分从任意足够大的 $s_0$ 拆开，前段指数衰减，后段用 $I(s)<\varepsilon$ 估计为 $\varepsilon/b$。故 $S=K-I-R\to K$。

（6-4）$R_1>1$。$E_0$ 特征值一正一负，为鞍点。$E_*$ 的两分量为正，同时
$$K-S_*-I_*=(K-\delta/\beta)(1-b/\delta)>0,$$
故在可行域内部。其特征方程为
$$\lambda^2+bR_1\lambda+b\delta(R_1-1)=0.$$
因两系数均正，特征根的实部均负，故局部渐近稳定。判别式 $\Delta=b^2R_1^2-4b\delta(R_1-1)$：$\Delta<0$ 为稳定焦点；$\Delta>0$ 为稳定结点；$\Delta=0$ 时为负重根 $-bR_1/2$，矩阵非对角元 $-\delta\ne0$，只有一条特征方向，故稳定退化结点。

判断闭轨。在边 $I=0$ 系统退化为 $\dot S=b(K-S)$，只有单调解和常值解，不可能形成非平凡闭轨。其它边界上向量场严格向内（除顶点外），非平凡闭轨若接触这些边界，倒向时间即离开可行域。因此可行闭轨必须在内部。取 Dulac 函数 $B(S,I)=1/I$，则
$$\begin{aligned}\operatorname{div}(BF) &=\frac{\partial}{\partial S}\left[\frac{b(K-S)}I-\beta S\right]+\frac{\partial}{\partial I}(\beta S-\delta)\\ &=-\frac bI-\beta<0. \end{aligned}$$
可行域内部为单连通区域，$B$ 为 $C^1$ 函数，故由[[dulac|Bendixson–Dulac 判据]]，该区域不存在非平凡闭轨。

## e22-6c|sir,stability|2022 A 第6题（6-5、6-6）|2022 A 第6题（6-5、6-6）

（6-5，4 分）在人口更新的 SIR 模型中，出生率和自然死亡率均为 $b>0$，总量 $K$ 固定。每单位时间出生 $bK$ 人，其中比例 $p$ 得到有效接种。写出修正后的模型。（6-6，3 分）若天花在无控制时的基本再生数 $R_1=\beta K/(b+\gamma)=5$，接种率要达到多高才有可能阻止流行？

### 解答

（6-5）出生总流量为 $bK$，其中未有效接种者 $(1-p)bK$ 进入 $S$，有效接种者 $pbK$ 直接进入免疫组 $R$；感染由 $S$ 流向 $I$，流量 $\beta SI$，移出由 $I$ 流向 $R$，流量 $\gamma I$。每组自然死亡流量分别为 $bS,bI,bR$。故
$$\begin{aligned} \dot S&=(1-p)bK-bS-\beta SI,\\ \dot I&=\beta SI-(b+\gamma)I,\\ \dot R&=pbK+\gamma I-bR. \end{aligned}$$
三方程相加，记 $U=S+I+R$，得 $\dot U=b(K-U)$，$U(0)=K$。所以 $U(t)=K$，与固定总人口假设相符。

（6-6）在无病平衡处 $I=0$，由 $\dot S=0,\dot R=0$ 得 $S_*=(1-p)K,R_*=pK$。此时少量感染者的线性增长率为
$$\beta S_*-(b+\gamma)=(b+\gamma)\big[(1-p)R_1-1\big].$$
若要感染不能在无病平衡附近指数增长，则需
$$\begin{aligned}(1-p)R_1&\le1,\\p&\ge1-1/R_1=1-1/5=4/5.\end{aligned}$$
所以有效接种比例的临界值为 $80\%$，这就是[[sir|再生数阈值与有效接种条件]]。严格超过 $80\%$ 时感染方向的特征值严格为负；等号时初始线性增长率为零，需要用非线性方程进一步判断。若初始易感者数量远高于接种后的无病平衡值，仍可能出现短期感染上升，故不能将此阈值误解为任意初始条件下均立即无流行。
