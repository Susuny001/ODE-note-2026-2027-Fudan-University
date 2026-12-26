## recurrence|jordan,logistic,exponential,floquet|二阶线性差分方程|补充讲解

<!-- proposition 二阶递推的矩阵表示 -->
考虑二阶常系数齐次差分方程 $x_{n+2}=ax_{n+1}+bx_n$（$n=0,1,\ldots$）。给定 $x_0,x_1$，由差分方程唯一确定各项。记

$$u_n=\begin{pmatrix}x_{n+1}\\x_n\end{pmatrix},\qquad u_{n+1}=Au_n,\qquad A=\begin{pmatrix}a&b\\1&0\end{pmatrix}.$$

由递推得 $u_n=A^nu_0$，故求原差分方程的通解可转化为求矩阵 $A$ 的幂。其特征方程为

$$\det(rI-A)=\begin{vmatrix}r-a&-b\\-1&r\end{vmatrix}=r^2-ar-b=0.$$

这与直接取 $x_n=r^n$ 所得的特征方程一致。
<!-- end -->

以下按实系数、实初值讨论。设 $b\ne0$，则两根均非零。令 $x_n=r^n$，代入得

$$r^{n+2}-ar^{n+1}-br^n=r^n(r^2-ar-b)=0.$$

（1）若有两个相异实根 $r_1,r_2$，则利用线性性得 $x_n=C_1r_1^n+C_2r_2^n$，由初值 $C_1+C_2=x_0,r_1C_1+r_2C_2=x_1$ 得

$$C_1=\frac{x_1-r_2x_0}{r_1-r_2},\qquad C_2=\frac{r_1x_0-x_1}{r_1-r_2}.$$

由于 $r_1\ne r_2$，任何初值均能唯一确定 $C_1,C_2$，所以这是通解。

（2）若有非零重根 $r$，则 $a=2r,b=-r^2$。令 $x_n=r^ny_n$，原式化为

$$r^{n+2}(y_{n+2}-2y_{n+1}+y_n)=0.$$

所以 $y_{n+2}-y_{n+1}=y_{n+1}-y_n$，即一阶差分为常数。故 $y_n=C_1+C_2n$，从而 $x_n=(C_1+C_2n)r^n$，其中 $C_1=x_0,C_2=x_1/r-x_0$。这也解释了[[jordan|二阶 Jordan 块]]为何产生因子 $n$。

（3）若有共轭非实根 $r_{1,2}=\rho e^{\pm i\theta}$（$\rho>0,0<\theta<\pi$），由 Euler 公式得两个实解 $\rho^n\cos n\theta,\rho^n\sin n\theta$。故

$$x_n=\rho^n(C_1\cos n\theta+C_2\sin n\theta),\qquad C_1=x_0,\quad C_2=\frac{x_1/\rho-x_0\cos\theta}{\sin\theta}.$$

（4）若 $b=0$，则 $x_{n+2}=ax_{n+1}$。当 $a\ne0$，$x_0$ 任意而 $x_n=a^{n-1}x_1$（$n\ge1$）；当 $a=0$，$x_0,x_1$ 任意且 $x_n=0$（$n\ge2$）。此时应直接从差分方程求解，不应在重根通式中除以零。

### 补充例题 非零重根与零重根
求 $x_{n+2}-6x_{n+1}+9x_n=0$、$x_{n+2}=0$ 的通项。
<!-- proof -->
第一式特征方程为 $r^2-6r+9=(r-3)^2=0$。令 $x_n=3^ny_n$，则

$$\begin{aligned}0&=3^{n+2}y_{n+2}-6\cdot3^{n+1}y_{n+1}+9\cdot3^ny_n\\ &=3^{n+2}(y_{n+2}-2y_{n+1}+y_n).\end{aligned}$$

于是 $y_{n+1}-y_n=C_2$，逐项相加得 $y_n=y_0+\sum_{k=0}^{n-1}(y_{k+1}-y_k)=C_1+nC_2$。所以 $x_n=(C_1+nC_2)3^n$，且 $C_1=x_0,C_2=x_1/3-x_0$。

第二式 $x_{n+2}=0$ 对所有 $n\ge0$ 成立。因此

$$x_0=C_1,\quad x_1=C_2,\quad x_n=0\quad(n\ge2).$$

两个自由初值仍然存在；若将非零重根公式中的 $r$ 换成零，会丢失 $x_1$。
<!-- end -->

## logistic|recurrence,stability,hopf|Logistic 映射与不动点|补充讲解

<!-- proposition 不动点的局部判据 -->
考虑 $x_{n+1}=f(x_n)$，设 $f$ 在不动点 $p$ 邻域内为 $C^1$，且 $f(p)=p$。记 $e_n=x_n-p$，则

$$e_{n+1}=f(p+e_n)-f(p)=f'(p)e_n+o(|e_n|).$$

若 $|f'(p)|<1$，可取常数 $q$ 使 $|f'(p)|<q<1$。由 $f'$ 连续，存在 $\delta>0$，使 $|x-p|<\delta$ 时 $|f'(x)|\le q$。应用 [[N16|中值定理估计]]，

$$|e_{n+1}|=|f'(\xi_n)||e_n|\le q|e_n|\le q^{n+1}|e_0|,$$

其中 $\xi_n$ 位于 $p$ 与 $x_n$ 之间。若 $|e_0|<\delta$，以上估计保证各项始终在该邻域内，且 $e_n\to0$，故不动点局部渐近稳定。

若 $|f'(p)|>1$，可在充分小邻域内取 $|f'(x)|\ge q>1$，得到 $|e_{n+1}|\ge q|e_n|$。任意非零小误差只要尚未离开该邻域就至少按 $q$ 倍增长，故从任意小的非零初值最终会离开该邻域，不动点不稳定。

若 $f'(p)<0$，充分小的非零误差在仍处于此邻域时逐次换号。若 $|f'(p)|=1$，仅由一阶导数无法判定稳定性。
<!-- end -->

对于 Logistic 映射 $f(x)=\lambda x(1-x)$（通常取 $0<\lambda\le4$、$0\le x_0\le1$），解 $f(p)=p$，得

$$p[\lambda(1-p)-1]=0,\qquad p_0=0,\quad p_1=1-1/\lambda.$$

又 $f'(x)=\lambda(1-2x)$，故 $f'(p_0)=\lambda,f'(p_1)=2-\lambda$。所以 $0<\lambda<1$ 时 $p_0$ 局部渐近稳定；$1<\lambda<3$ 时 $p_1$ 局部渐近稳定。$\lambda=1,3$ 的相应不动点均需要进一步讨论。

若 $f$ 在不变区间 $J$ 上递减且 $f(J)\subset J$，则 $g=f\circ f$ 在 $J$ 上递增。对 $x_{n+2}=g(x_n)$，若 $g(x)>x$，则 $g^2(x)\ge g(x)$；若 $g(x)<x$，则 $g^2(x)\le g(x)$。因此从该点出发的隔步子列单调。在有界区间内极限 $L$ 必满足 $g(L)=L$。如果 $g$ 在 $J$ 内只有一个不动点 $p$，两子列分别趋向 $p$ 和 $f(p)=p$；若 $g$ 另有非平凡不动点，则需判断它们是否组成二周期。具体在 $2<\lambda\le3$ 的推导见[[e20-7|2020年第7题]]。

### 补充例题 导数为负一的临界不动点
设 $x_{n+1}=-x_n+x_n^3$，$0<|x_0|<1$，证明 $x_n\to0$。
<!-- proof -->
原差分方程可写为 $x_{n+1}=-x_n(1-x_n^2)$。当 $0<|x_n|<1$ 时，$0<1-x_n^2<1$。因此 $x_{n+1}$ 与 $x_n$ 异号，且

$$0<|x_{n+1}|=|x_n|(1-x_n^2)<|x_n|<1.$$

归纳得上述关系对全部 $n\ge0$ 成立。故 $\{|x_n|\}$ 单调递减而有下界 0，设其极限为 $L\ge0$，对等式 $|x_{n+1}|=|x_n|(1-|x_n|^2)$ 两边取极限：

$$L=L(1-L^2)\quad\Longrightarrow\quad L^3=0\quad\Longrightarrow\quad L=0.$$

因而 $x_n\to0$。又对任意 $\varepsilon>0$，取 $\delta=\min\{1,\varepsilon\}$，若 $|x_0|<\delta$，以后每项均有 $|x_n|\le|x_0|<\varepsilon$。故原点不仅吸引而且稳定，且 $f'(0)=-1$；这说明临界值必须另证。
<!-- end -->

## hopf|polar,cycle,linearize,logistic|超临界与亚临界 Hopf 分叉|N27 N30

<!-- definition 超临界 Hopf 分叉的标准形 -->
当一对共轭特征值随参数变化穿过虚轴且产生小振幅周期轨道时，称发生 Hopf 分叉。取 $z=x+iy$，超临界情形的一种标准型为

$$\dot z=(\mu+i\omega)z-c|z|^2z,\qquad c>0,\quad\omega\ne0.$$

在 $z=0$ 处的线性化矩阵为 $\begin{pmatrix}\mu&-\omega\\\omega&\mu\end{pmatrix}$，特征根为 $\mu\pm i\omega$，其实部在 $\mu=0$ 时变号。非线性三次项决定了极限圈的存在一侧与稳定性。
<!-- end -->

令 $r^2=x^2+y^2$，把标准型写成实方程组：

$$\dot x=\mu x-\omega y-cr^2x,\qquad \dot y=\omega x+\mu y-cr^2y.$$

由[[polar|极坐标变换公式]]，在 $r>0$ 时，

$$\begin{aligned}r\dot r&=x\dot x+y\dot y=\mu(x^2+y^2)-c(x^2+y^2)^2=\mu r^2-cr^4,\\r^2\dot\theta&=x\dot y-y\dot x=\omega(x^2+y^2)=\omega r^2.\end{aligned}$$

于是 $\dot r=r(\mu-cr^2),\dot\theta=\omega$。若 $r(0)=0$，由唯一性得零解。若 $r(0)=r_0>0$、初角 $\theta_0$，令 $u=r^{-2}$，得

$$\dot u=-2r^{-3}\dot r=-2\mu u+2c,\qquad(e^{2\mu t}u)'=2ce^{2\mu t}.$$

从 $0$ 到 $t$ 积分，利用初值 $u(0)=r_0^{-2}$，得到

$$u(t)=\begin{cases}r_0^{-2}e^{-2\mu t}+(c/\mu)(1-e^{-2\mu t}),&\mu\ne0,\\r_0^{-2}+2ct,&\mu=0.\end{cases}$$

因此 $x(t)=u(t)^{-1/2}\cos(\theta_0+\omega t),y(t)=u(t)^{-1/2}\sin(\theta_0+\omega t)$，取包含初时刻且 $u(t)>0$ 的区间。

当 $\mu\le0$ 时，$r>0$ 有 $\dot r<0$，由上式 $r(t)\to0$，原点为稳定焦点。当 $\mu>0$ 时，除原点外 $r_*=\sqrt{\mu/c}$ 是唯一正的径向平衡点。$0<r<r_*$ 时 $\dot r>0$，$r>r_*$ 时 $\dot r<0$，故内外轨线均趋于 $r=r_*$。又 $\dot\theta=\omega\ne0$，该圆为周期 $2\pi/|\omega|$ 的孤立闭轨；由 $\partial_r[r(\mu-cr^2)]_{r=r_*}=-2\mu<0$ 知它是稳定极限圈。原点失稳而稳定周期轨道在参数正侧出现，称超临界分叉。

将三次项改为正，即 $\dot r=r(\mu+cr^2)$。在 $\mu<0$ 时，$r_*=\sqrt{-\mu/c}$ 是正平衡点。此时 $0<r<r_*$ 则 $\dot r<0$，$r>r_*$ 则 $\dot r>0$，内外轨线均远离该圆。其径向导数 $\mu+3cr_*^2=-2\mu>0$，故为不稳定极限圈；原点仍局部渐近稳定。随着 $\mu$ 从负侧趋近零，此不稳定圈缩到原点，称亚临界分叉。$\mu\ge0$ 时原点附近的非零半径向外增长。

### 补充例题 求径向显式解
取 $\mu=2,c=1,\omega=-2$，初值 $(x,y)=(1,0)$。
<!-- proof -->
初值对应 $r_0=1,\theta_0=0$。由上述径向方程得 $\dot r=2r-r^3$、$\dot\theta=-2$。令 $u=r^{-2}$，则

$$\dot u+4u=2,\quad u(0)=1,\qquad(e^{4t}u)'=2e^{4t}.$$

积分得到

$$e^{4t}u(t)-1=\frac12(e^{4t}-1),\qquad u(t)=\frac{1+e^{-4t}}2.$$

因此

$$x(t)=\sqrt{\frac{2}{1+e^{-4t}}}\cos(2t),\qquad y(t)=-\sqrt{\frac{2}{1+e^{-4t}}}\sin(2t).$$

$t\ge0$ 时 $r(t)$ 由 1 增至极限 $\sqrt2$，始终在该圆内部；因 $\omega=-2<0$，轨线顺时针由内向外趋于半径 $\sqrt2$ 的稳定极限圈。
<!-- end -->

## sir|predator,energy,cycle,stability,dulac|SIR 模型与基本再生数|补充讲解

<!-- definition SIR 模型 -->
设 $S(t),I(t),R(t)$ 分别表示易感者、感染者、移出者的数量，设总人数为 $K$，接触传染系数 $\beta>0$、移出率 $\gamma>0$。封闭人群中，从 $S$ 到 $I$ 的单位时间流量为 $\beta SI$，从 $I$ 到 $R$ 的流量为 $\gamma I$，所以

$$\dot S=-\beta SI,\qquad \dot I=\beta SI-\gamma I,\qquad \dot R=\gamma I.$$

三式相加得 $(S+I+R)'=0$，因而在初始总量为 $K$ 时始终有 $S+I+R=K$。
<!-- end -->

设初值 $S(0)=S_0>0,I(0)=I_0>0,R(0)=0$。先对前两方程分离变量，

$$S(t)=S_0e^{-\beta\int_0^t I(s)ds},\qquad I(t)=I_0e^{\int_0^t(\beta S(s)-\gamma)ds}.$$

故在有限时间内 $S,I>0$，且由 $\dot R=\gamma I>0$、总量守恒，三组数量有界。于是 $S$ 严格递减，$R$ 严格递增，二者都有极限；$I=K-S-R$ 也有极限。因为 $\int_0^\infty I(s)ds=R_\infty/\gamma\le K/\gamma$，所以 $I_\infty=0$。

定义 $R_0=\beta S_0/\gamma$、$s_*=\gamma/\beta$。由 $\dot I=\beta I(S-s_*)$，当 $R_0<1$ 时 $S(t)\le S_0<s_*$，故感染者的数量单调下降；$R_0>1$ 时，初期增加，且因为最后 $I(t)\to0$，严格递减的 $S(t)$ 必且仅能一次跨过 $s_*$，此处 $I$ 达到峰值。

要在 $(S,I)$ 相平面画轨线，因 $S,I>0$，

$$\frac{dI}{dS}=\frac{\dot I}{\dot S}=\frac{\beta SI-\gamma I}{-\beta SI}=-1+\frac{\gamma}{\beta S}.$$

积分并代入初值：

$$\begin{aligned}I-I_0&=-\int_{S_0}^Sdu+s_*\int_{S_0}^S\frac{du}{u}=-(S-S_0)+s_*\ln\frac S{S_0},\\I(S)&=K-S+s_*\ln\frac S{S_0}.\end{aligned}$$

所以当 $R_0>1$ 时，峰值是 $I(s_*)=K-s_*-s_*\ln R_0$。令 $I\to0,S\to S_\infty$，还可得 $K-S_\infty=s_*\ln(S_0/S_\infty)$。这也是[[e22-6a|2022年第6题前两问]]的相轨与终值公式。

若人口出生率与自然死亡率均为 $b>0$，并假定全部出生者进入易感组，模型变为

$$\dot S=b(K-S)-\beta SI,\qquad \dot I=\beta SI-(b+\gamma)I,\qquad \dot R=\gamma I-bR.$$

令 $\delta=b+\gamma,R_1=\beta K/\delta$。从 $I(\beta S-\delta)=0$ 出发：若 $I=0$，则 $S=K$；若 $I\ne0$，则 $S=\delta/\beta$，再代入 $\dot S=0$ 得 $I=b(R_1-1)/\beta$。故无病平衡为 $(K,0)$，当 $R_1>1$ 时存在内部正平衡 $(\delta/\beta,b(R_1-1)/\beta)$。其稳定性与闭轨判别见[[e22-6b|2022年第6题第3、4问]]。

### 补充例题 峰值及阈值
取 $S_0=90,I_0=10,K=100,\beta=0.02,\gamma=1$。求感染峰值。
<!-- proof -->
初始再生数 $R_0=\beta S_0/\gamma=0.02\cdot90/1=1.8>1$，故感染人数先增后减。令 $s_*=\gamma/\beta=1/0.02=50$。由相轨方程得

$$I=100-S+50\ln(S/90).$$

对 $S$ 求导，$dI/dS=-1+50/S$，$d^2I/dS^2=-50/S^2<0$。故 $S=50$ 时取得峰值

$$I_{\max}=100-50+50\ln(50/90)=50+50\ln(5/9)\approx20.61.$$

这是连续数量模型给出的峰值。相轨从 $(90,10)$ 向左上行，在 $S=50$ 处斜率零，随后向左下行。
<!-- end -->

## laurent|residue|解析域与 Laurent 级数|补充讲解

<!-- theorem Laurent 展开 -->
函数 $f$ 在以 $z_0$ 为中心的解析圆环 $r<|z-z_0|<R$ 内存在唯一 Laurent 展开

$$f(z)=\sum_{n=-\infty}^{\infty}c_n(z-z_0)^n,\qquad c_n=\frac{1}{2\pi i}\oint_{|\zeta-z_0|=\rho}\frac{f(\zeta)}{(\zeta-z_0)^{n+1}}d\zeta\quad(r<\rho<R).$$

负次幂部分称为主部。若 $r=0$，主部全为零则中心是可去奇点（或本已解析）；若仅含有限个非零项且最低指数为 $-m$（$m\ge1,c_{-m}\ne0$），则中心为 $m$ 阶极点；若有无穷多个非零负次幂，则为本性奇点。
<!-- end -->

实际展开常用几何级数。不论展开中心为何，先设 $w=z-z_0$。对于因子 $1/(w-a)$（$a\ne0$），在 $|w|<|a|$ 时，

$$\frac1{w-a}=-\frac1a\frac1{1-w/a}=-\sum_{n=0}^{\infty}\frac{w^n}{a^{n+1}}.$$

而在 $|w|>|a|$ 时，

$$\frac1{w-a}=\frac1w\frac1{1-a/w}=\sum_{n=0}^{\infty}a^nw^{-n-1}.$$

若出现 $(1-u)^{-2}$，可由 $(1-u)^{-1}=\sum_{n=0}^{\infty}u^n$（$|u|<1$）逐项求导：

$$\frac1{(1-u)^2}=\sum_{n=1}^{\infty}nu^{n-1}=\sum_{n=0}^{\infty}(n+1)u^n.$$

因此对所求有理函数，先确定奇点和圆环、再做部分分式，各项按照圆环决定用正幂或负幂来展开，最后取各项收敛条件的交集。不同圆环的展开一般不同。

### 补充例题 混合正幂与负幂
在 $1<|z|<3$ 展开 $1/[(z+1)(z-3)]$。
<!-- proof -->
先设

$$\frac1{(z+1)(z-3)}=\frac A{z+1}+\frac B{z-3}.$$

同乘分母后有 $1=A(z-3)+B(z+1)$，比较系数得 $A+B=0,-3A+B=1$，故 $A=-1/4,B=1/4$。

由于 $|z|>1$，$|1/z|<1$；又因 $|z|<3$，$|z/3|<1$，所以

$$\begin{aligned}f(z)&=-\frac1{4(z+1)}+\frac1{4(z-3)}\\&=-\frac1{4z}\frac1{1+1/z}-\frac1{12}\frac1{1-z/3}\\&=-\frac1{4z}\sum_{n=0}^{\infty}(-1/z)^n-\frac1{12}\sum_{n=0}^{\infty}(z/3)^n\\&=-\frac14\sum_{n=0}^{\infty}(-1)^nz^{-n-1}-\frac14\sum_{n=0}^{\infty}\frac{z^n}{3^{n+1}}.\end{aligned}$$

两级数共同的收敛条件为 $1<|z|<3$，恰是题设圆环。
<!-- end -->

## residue|laurent|留数定理与定积分|补充讲解

<!-- theorem 留数定理 -->
在孤立奇点 $a$ 的去心邻域作 Laurent 展开，$(z-a)^{-1}$ 的系数称为函数在 $a$ 处的留数，记作 $\operatorname{Res}_{z=a}f(z)$。沿正向简单闭曲线 $\Gamma$ 积分，若曲线上无奇点，内部除有限个孤立奇点外处处解析，则

$$\oint_\Gamma f(z)\,dz=2\pi i\sum_{a\ \mathrm{inside}\ \Gamma}\operatorname{Res}_{z=a}f.$$
<!-- end -->

若 $a$ 是 $m$ 阶极点，令 $G(z)=(z-a)^mf(z)$，则 $G$ 在 $a$ 处可解析延拓，且 $G(a)\ne0$。Taylor 展开后除以 $(z-a)^m$，有

$$f(z)=\frac{G(a)}{(z-a)^m}+\frac{G'(a)}{(z-a)^{m-1}}+\cdots+\frac{G^{(m-1)}(a)}{(m-1)!(z-a)}+\cdots.$$

故 $\operatorname{Res}_{z=a}f=G^{(m-1)}(a)/(m-1)!$。特别地，$m=1$ 时 $\operatorname{Res}_{z=a}f=\lim_{z\to a}(z-a)f(z)$。若 $f=P/Q$，$P,Q$ 在 $a$ 附近解析，$Q(a)=0,Q'(a)\ne0,P(a)\ne0$，则 $a$ 为简单极点，留数为 $P(a)/Q'(a)$。

求实轴积分时，取包含实轴段 $[-R,R]$ 与上半圆弧 $C_R$ 的闭合路线，先查明哪些极点在内部。假设实轴上无奇点，若 $\max_{C_R}|f(z)|\cdot\pi R\to0$，就有

$$\left|\int_{C_R} f(z)dz\right|\le \pi R\max_{z\in C_R}|f(z)|\longrightarrow0.$$

于是实轴积分等于所选上半平面极点的留数和乘 $2\pi i$。若实轴存在奇点，应先判断普通积分是否存在，需要时用小半圆绕开并另算小弧贡献，见[[e20-4|2020年第4题]]。对 $0\le\theta\le2\pi$ 的三角积分，可令 $z=e^{i\theta}$，利用 $\cos\theta=(z+z^{-1})/2,\sin\theta=(z-z^{-1})/(2i),d\theta=dz/(iz)$ 将问题转化为单位圆上的闭合积分，见[[e22-1b|2022年第1题第2问]]。

### 补充例题 实轴积分
计算 $\int_{-\infty}^{\infty}dx/(x^2+4)$。
<!-- proof -->
原积分在有限区间内连续；当 $|x|>1$ 时，$0<1/(x^2+4)<1/x^2$，所以绝对收敛。

取 $F(z)=1/(z^2+4)=1/[(z-2i)(z+2i)]$。在上半平面取正向闭合曲线 $[-R,R]\cup C_R$，其中 $R>2$，$C_R$ 为由 $R$ 到 $-R$ 的逆时针上半圆。内部唯一极点为 $2i$，所以

$$\operatorname{Res}_{z=2i}F=\lim_{z\to2i}\frac{z-2i}{(z-2i)(z+2i)}=\frac1{4i}.$$

由留数定理

$$\int_{-R}^R\frac{dx}{x^2+4}+\int_{C_R}\frac{dz}{z^2+4}=2\pi i\cdot\frac1{4i}.$$

在大圆弧上 $|z^2+4|\ge\big||z|^2-4\big|=R^2-4$，故

$$\left|\int_{C_R}\frac{dz}{z^2+4}\right|\le\frac{\pi R}{R^2-4}\to0\qquad(R\to\infty).$$

令 $R\to\infty$，得到所求积分 $\int_{-\infty}^{\infty}dx/(x^2+4)=\pi/2$。
<!-- end -->
