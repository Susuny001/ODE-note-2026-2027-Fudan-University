## cycle|flow,polar,energy,hopf,dulac,lyapunov|极限圈与 Poincaré–Bendixson 环域定理|N26–N28 N30 N32–N33

<!-- definition 闭轨与极限环 -->
非平凡周期解在相平面上描出闭轨。极限环是孤立的闭轨，意味着足够窄的环形邻域内没有另一条闭轨。两侧轨线都向它靠近时为吸引环，两侧远离时为排斥环，仅一侧吸引时为半稳定环。画图先定角速度的符号，再按半径的增减从内外两侧接近或离开，旋向应和环上的一致。
<!-- end -->

<!-- corollary 无奇点环域内的周期轨 -->
平面连续可微向量场若有紧的正向不变环域，且环域内无奇点，则由 Poincaré–Bendixson 定理，里面至少有一条周期轨。要称为极限环还须证明孤立性。反向不变的情形可倒转时间。对圆环只需检查内边界 $xP+yQ>0$，外边界 $xP+yQ<0$。
<!-- end -->

<!-- proposition 周期轨道的横向乘子 -->
沿周期轨 $\gamma$ 的横向乘子为 $\exp(\int_0^T(P_x+Q_y)(\gamma(t))dt)$，小于 $1$ 时为吸引极限圈。
<!-- end -->

### 补充例题 环域与稳定极限圈
考察 $\dot x=y+(2-x^2-y^2)x,\dot y=-x+(2-x^2-y^2)y$。
<!-- proof -->
记 $\dot x=P,\dot y=Q$，$r^2=x^2+y^2$。由 [[polar|极坐标公式]]，
$$\begin{aligned}xP+yQ&=xy-yx+(2-r^2)(x^2+y^2)=r^2(2-r^2),\\xQ-yP&=-x^2-y^2+(2-r^2)xy-(2-r^2)xy=-r^2.\end{aligned}$$
所以 $r>0$ 时 $\dot r=r(2-r^2),\dot\theta=-1$，且原点以外无奇点。取 $D=\{(x,y):1\le r\le2\}$，则 $\dot r|_{r=1}=1>0$，$\dot r|_{r=2}=-4<0$，由 [[N28|环域定理]]，$D$ 中至少存在一条闭轨线。
分析 $\dot r$ 的符号：$0<r<\sqrt2$ 时 $\dot r>0$；$r>\sqrt2$ 时 $\dot r<0$，$r=\sqrt2$ 是唯一正的平衡半径。非恒定半径单调且有界，必趋于 $\sqrt2$；在 $r=\sqrt2$ 时 $\theta(t)=\theta_0-t$，轨线闭合，周期为 $2\pi$。其余半径随时间严格单调，不可能闭合。故此闭轨为唯一、两侧吸引的极限圈。
<!-- end -->


<!-- example 环域反例：非孤立闭轨线带 -->
设 $r=\sqrt{x^2+y^2}$，$[s]_+=\max\{s,0\}$，比较图 A、图 B 所对应的两个系统：
$$\begin{aligned}(A)\quad&\dot r=r(1-r^2),&\dot\theta&=-1;\\(B)\quad&\dot r=4r\bigl([0.9^2-r^2]_+^2-[r^2-1.1^2]_+^2\bigr),&\dot\theta&=-1.\end{aligned}$$
证明二者均满足 [[N28|环域定理]] 的条件，并分别确定闭轨线与极限圈。
<!-- end -->
<!-- proof -->
先把极坐标系统还原成平面自治系统。设 $\dot r=rg(r^2)$、$\dot\theta=-1$，则
$$\begin{aligned}\dot x&=\frac{d}{dt}(r\cos\theta)=\dot r\cos\theta-r\sin\theta\dot\theta=g(r^2)x+y,\\\dot y&=\frac{d}{dt}(r\sin\theta)=\dot r\sin\theta+r\cos\theta\dot\theta=g(r^2)y-x.\end{aligned}$$
两式分别对应
$$g_A(s)=1-s,\qquad g_B(s)=4([0.9^2-s]_+^2-[s-1.1^2]_+^2).$$
$[s]_+^2=0\ (s\le0)$，$[s]_+^2=s^2\ (s>0)$；左右导数在 $s=0$ 处均为零，故它连续可微，两系统都是 $C^1$ 平面自治系统。
取同一个环域 $D=\{(x,y):0.7\le r\le1.3\}$。在 $D$ 中 $\dot\theta=-1\ne0$，故无奇点。沿 [[N28|环域定理]] 的径向速度判别计算：
$$\begin{aligned}\left.\dot r_A\right|_{r=0.7}&=0.7(1-0.49)=0.357,\\\left.\dot r_A\right|_{r=1.3}&=1.3(1-1.69)=-0.897,\\\left.\dot r_B\right|_{r=0.7}&=4\cdot0.7(0.81-0.49)^2=0.28672,\\\left.\dot r_B\right|_{r=1.3}&=-4\cdot1.3(1.69-1.21)^2=-1.19808.\end{aligned}$$
整理两边界的符号：
$$\begin{array}{c|cc}& r=0.7&r=1.3\\\hline A&0.357>0&-0.897<0\\ B&0.28672>0&-1.19808<0\end{array}$$
内圆周的轨线向外，外圆周的轨线向内，两边界均严格进入环域。因此，两个系统在 $D$ 中均至少存在一条闭轨线。
对 (A)，用 [[N27|闭轨线例题]] 中的方法，$r>0$ 时令 $v=r^{-2}$：
$$\dot v=-2r^{-3}\dot r=-2r^{-2}(1-r^2)=-2v+2.$$
按 [[N11|常数变易公式]]，取积分因子 $e^{2(t-t_0)}$：
$$[e^{2(t-t_0)}v(t)]'=2e^{2(t-t_0)},\quad v(t_0)=r_0^{-2}.$$
在 $[t_0,t]$ 上积分，得 $e^{2(t-t_0)}v(t)-r_0^{-2}=e^{2(t-t_0)}-1$，即 $v(t)=1+(r_0^{-2}-1)e^{-2(t-t_0)}$。于是
$$r(t)=\frac{1}{\sqrt{1+(r_0^{-2}-1)e^{-2(t-t_0)}}},\quad \theta(t)=\theta_0-(t-t_0).$$
$0<r_0<1$ 时 $r(t)$ 严格递增趋于 1，$r_0>1$ 时严格递减趋于 1。$r_0=1$ 时 $r(t)\equiv1$，$\theta(t)$ 每 $2\pi$ 转一圈。非恒定的 $r(t)$ 不可能周期变化；故 $r=1$ 是唯一闭轨线、两侧吸引的稳定极限圈。
对 (B)，
$$\dot r\begin{cases}>0,&0<r<0.9,\\=0,&0.9\le r\le1.1,\\<0,&r>1.1.\end{cases}$$
任取 $r_0\in[0.9,1.1]$ 和 $\theta_0\in\mathbb R$，有 $r(t)\equiv r_0$、$\theta(t)=\theta_0-(t-t_0)$，相应的解为
$$x(t)=r_0\cos(\theta_0-t+t_0),\qquad y(t)=r_0\sin(\theta_0-t+t_0).$$
故每一个 $r_0$ 对应一条周期为 $2\pi$ 的闭轨线。它的任意小邻域内还含有其他这样的闭轨线；即使 $r_0=0.9$ 或 $1.1$，也能从闭轨线带的一侧取到任意靠近的新闭轨线。其余正半径处 $r(t)$ 严格单调，不能产生闭轨线。因此 (B) 恰有一整个闭轨线带，没有极限圈。
<!-- end -->
<!-- remark -->
图 B 中从 $r<0.9$ 出发的非平衡轨线趋于 $r=0.9$，从 $r>1.1$ 出发的轨线趋于 $r=1.1$；两条边界仍然不是孤立闭轨。环域定理只判定闭轨线的存在。若要断定极限圈，还需另证该闭轨线具有孤立性，不能把环域的两个向内边界条件当作孤立性条件。
<!-- end -->
@@ANNULUS_FIG@@

### 三次系统中的高次代数极限圈

<!-- definition 代数闭轨线的次数 -->
若一条闭轨线包含在某个非零实系数多项式 $G(x,y)$ 的零点集中，称它为代数闭轨线。定义其代数次数为满足此条件的所有非零多项式的最低总次数：这和微分方程右端多项式的次数、闭轨线的条数是三个不同的量。
<!-- end -->
<!-- theorem 三次系统中任意偶数次的代数极限圈 -->
Changjian Liu 与 Ziwei Zhuang 在 2026 年 12 月 24 日的预印本中构造如下系统族（arXiv:2612.40505v1，尚未同行评审）：
$$E=x^2+2y^2,\quad F=1-E-Nxy,\quad N\in\mathbb Z_{>0},$$
$$(*)\quad\dot x=xF-yE,\qquad\dot y=yF+xE.$$
系统右端的最高总次数均为三次。对每个正整数 $N$，系统存在唯一的双侧吸引极限圈，其代数次数为 $2N$。
<!-- end -->
<!-- proof -->
以下用 [[polar|极坐标公式]] 与截面回归证明唯一性及吸引性，并说明闭轨方程怎样得到。最低次数的不可约性部分引用预印本的证明（第 3 节）。
令 $a(\theta)=1+\sin^2\theta$、$b(\theta)=\sin\theta\cos\theta$。当 $r>0$ 时，$E=a(\theta)r^2$，$xy=b(\theta)r^2$，从而
$$\frac{x\dot x+y\dot y}{r}=rF,\qquad\frac{x\dot y-y\dot x}{r^2}=E>0.$$
即 $\dot r=r[1-(a+Nb)r^2]$，$\dot\theta=ar^2$。全部非平衡轨线逆时针运动；因此可以用 $\theta$ 代替 $t$ 作自变量。令 $u=r^2$，则
$$\frac{du}{d\theta}=2r\frac{\dot r}{\dot\theta}=\frac{2}{a}-\left(2+\frac{2Nb}{a}\right)u.$$
注意 $a'=2b$，以 $a^N$ 乘上式（其中 $'$ 表示对 $\theta$ 求导），得到
$$(a^Nu)'+2a^Nu=2a^{N-1}.$$
取此方程的唯一 $2\pi$ 周期特解为 $h(\theta)$，则
$$h(\theta)=2\int_{-\infty}^{\theta}e^{-2(\theta-s)}a(s)^{N-1}\,ds>0.$$
由于 $a^{N-1}$ 是最高频率为 $2N-2$ 的偶次三角多项式，而算子 $d/d\theta+2$ 在这些谐波上可逆，$h(\theta)$ 也可写成一个 $2N-2$ 次齐次多项式 $H_{N-1}(\cos\theta,\sin\theta)$，这正是原文第 2 节的构造。
令 $Z=a^Nu-h$，则 $Z'=-2Z$，$Z(\theta)=Z(0)e^{-2\theta}$。在正 $x$ 轴截面上 $a(0)=1$。记 $c=h(0)=H_{N-1}(1,0)>0$，绕原点一圈后的回归映射即
$$\mathcal P(u)=c+e^{-4\pi}(u-c).$$
对任意正整数 $k$，$\mathcal P^k(u)=c+e^{-4k\pi}(u-c)$ 也只有唯一不动点 $c$。所以所有非平凡周期轨只能对应这个初值。$u=h/a^N$ 严格正且周期，$\dot\theta=ar^2$ 在该曲线上有正下界，确实对应一条周期轨。回归乘子 $e^{-4\pi}\in(0,1)$，故该闭轨孤立且两侧吸引。
再由 $Z=0$，利用齐次性，
$$a^Nr^2=h,\qquad E^N=H_{N-1}(x,y)\quad(r>0).$$
这给出代数次数不超过 $2N$ 的极限圈方程。预印本第 3 节用 Eisenstein 判别法与 Bézout 定理进一步证明该曲线方程不可约、没有更低次数多项式能在整条极限圈上消失，从而最低代数次数恰好为 $2N$。
<!-- end -->
<!-- example 第 7.1 节：二、四、六次代数极限圈 -->
分别取 $N=1,2,3$。原文给出下列三条代数极限圈：
$$\begin{aligned}N=1:\quad&E=1,\\N=2:\quad&4E^2=5x^2-2xy+7y^2,\\N=3:\quad&20E^3=33x^4-26x^3y+92x^2y^2-34xy^3+63y^4.\end{aligned}$$
<!-- end -->
<!-- proof -->
由上一证明，令 $D_\theta=-y\partial_x+x\partial_y$，则 $H_{N-1}$ 应满足
$$(D_\theta+2)H_{N-1}=2(x^2+2y^2)^{N-1}.$$
以下逐一求 $H_{N-1}$，而不是仅把原文的方程写出来。
1° $N=1$：$H_0$ 是常数，$2H_0=2$，所以 $H_0=1$，闭轨方程 $E=1$。
2° $N=2$：设 $H_1=Ax^2+Bxy+Cy^2$。逐项求导，
$$\begin{aligned}D_\theta H_1&=-y(2Ax+By)+x(Bx+2Cy)\\&=Bx^2+(-2A+2C)xy-By^2,\\(D_\theta+2)H_1&=(B+2A)x^2+(-2A+2B+2C)xy+(-B+2C)y^2.\end{aligned}$$
与 $2E=2x^2+4y^2$ 比较系数，得
$$\begin{cases}2A+B=2,\\-2A+2B+2C=0,\\-B+2C=4.\end{cases}$$
由第一、三式得 $A=1-B/2,C=2+B/2$，代入第二式得 $4B+2=0$，即 $B=-1/2$，$A=5/4,C=7/4$。因此 $4E^2=5x^2-2xy+7y^2$。
3° $N=3$：设 $H_2=Ax^4+Bx^3y+Cx^2y^2+Dxy^3+Gy^4$。则
$$\begin{aligned}(D_\theta+2)H_2={}&(2A+B)x^4+(-4A+2B+2C)x^3y\\&+(-3B+2C+3D)x^2y^2+(-2C+2D+4G)xy^3\\&+(-D+2G)y^4.\end{aligned}$$
右端为 $2E^2=2x^4+8x^2y^2+8y^4$，故待定系数：
$$\begin{cases}2A+B=2,\\-4A+2B+2C=0,\\-3B+2C+3D=8,\\-2C+2D+4G=0,\\-D+2G=8.\end{cases}$$
由第一、二式得 $B=2-2A,C=4A-2$；由第四、五式得 $D=C/2-4=2A-5,G=(8+D)/2=A+3/2$。代入第三式得
$$-3(2-2A)+2(4A-2)+3(2A-5)=8\Rightarrow20A=33.$$
所以 $A=33/20$，$B=-26/20$，$C=92/20$，$D=-34/20$，$G=63/20$，即
$$20E^3=33x^4-26x^3y+92x^2y^2-34xy^3+63y^4.$$
<!-- guide 待定系数，得到六次曲线方程 -->
令 $y=0,x>0$，三式分别给 $x^2=1,4x^4=5x^2,20x^6=33x^4$，因此与正 $x$ 轴交于 $1,\sqrt5/2,\sqrt{33/20}$。后两式还包含原点这一孤立实点，原点为奇点，不属于闭轨线。截面回归映射的证明已经表明，每一个系统只有一条极限圈。
<!-- end -->
<!-- remark -->
这个构造是 [[cycle|极限圈]] 中孤立性与吸引性的进一步例子。三次向量场可具有任意高偶数次数的代数极限圈，但此处每个系统始终只有一条极限圈。论文最低次数的结论来自原文不可约性证明，而不是从曲线形状数出的。
<!-- end -->
@@CUBIC_FIG@@

## dulac|cycle,energy,predator|Bendixson–Dulac 判据|N28–N29

<!-- theorem Bendixson 判据 -->
第二条路线用散度。设 $P,Q$ 在单连通开集 $D$ 上连续可微。若 $P_x+Q_y$ 不变号且不在任何非空开子集恒为零，就不存在完全落在 $D$ 里的非常值周期轨。
<!-- end -->
<!-- proof -->
否则设该轨围成 $G$，由 [[N29|Bendixson 判别法的格林公式推导]]，
$$0=\oint_{\partial G}(P\,dy-Q\,dx)=\iint_G(P_x+Q_y)\,dx\,dy,$$
与定号矛盾。左边为零是因为 $dx=P\,dt,\ dy=Q\,dt$。环形区域有洞，闭曲线内部未必都在定义域内，不能照搬。
<!-- end -->

<!-- theorem Bendixson–Dulac 判据 -->
若在单连通域上存在连续可微乘子 $B$，使 $(BP)_x+(BQ)_y$ 不变号且在任一非空开子集上不恒为零，则原系统不存在完全落在该域的闭轨。
<!-- end -->

### 补充例题 Dulac 乘子
判断 $\dot x=x(2-x-y),\dot y=y(1+x-y)$ 的正象限内是否有闭轨。
<!-- proof -->
正象限 $x>0,y>0$，取 $B=1/(xy)$。计算
$$BP=\frac{2-x-y}{y},\qquad BQ=\frac{1+x-y}{x},\qquad \frac{\partial(BP)}{\partial x}=-\frac1y,\qquad \frac{\partial(BQ)}{\partial y}=-\frac1x.$$
所以 $\frac{\partial(BP)}{\partial x}+\frac{\partial(BQ)}{\partial y}=-\frac1y-\frac1x<0$。$B$ 在正象限内连续可微，正象限为单连通区域，满足 [[N29|Bendixson–Dulac 判据]] 的条件，故没有闭轨线。
<!-- end -->

## predator|energy,linearize,sir,dulac|Lotka–Volterra 捕食模型|N26

<!-- definition Lotka–Volterra 捕食系统 -->
取猎物 $x$、捕食者 $y$，参数都正，
$$\dot x=x(a-by),\qquad\dot y=y(-c+dx).$$
<!-- end -->

<!-- proposition 捕食系统的首次积分与周期平均 -->
系统 在正象限的首次积分为 $dx-c\ln x+by-a\ln y=C$。对正周期解的 $\dot x/x$、$\dot y/y$ 积分可得平均数量；不能用初值代替周期平均值。
<!-- end -->

### 补充例题 正平衡与周期平均值
考察 $\dot x=x(4-y),\dot y=y(-2+x)$。
<!-- proof -->
在正象限内，奇点条件 $x(4-y)=0,y(-2+x)=0$ 给 $y=4,x=2$。其 Jacobi 矩阵
$$A=\left.\begin{pmatrix}4-y&-x\\y&-2+x\end{pmatrix}\right|_{(2,4)}=\begin{pmatrix}0&-2\\4&0\end{pmatrix},\quad |\lambda I-A|=\lambda^2+8,$$
$\lambda=\pm2\sqrt2i$。由 [[N24|一次近似为中心的情形]] 尚不能判定原系统。按 [[N26|捕食系统的通积分方法]]：
$$\frac{dy}{dx}=\frac{y(-2+x)}{x(4-y)}\Rightarrow\frac{4-y}{y}dy=\frac{x-2}{x}dx,$$
积分得 $4\ln y-y=x-2\ln x+C_1$，故 $U=x-2\ln x+y-4\ln y=C$。$\nabla U=(1-2/x,1-4/y)$，$D^2U=\operatorname{diag}(2/x^2,4/y^2)$ 定正，$U$ 在 $(2,4)$ 严格极小。附近的等值线为一族不含奇点的闭轨线，故 $(2,4)$ 是中心。
若正周期解周期为 $T$，由 $x(T)=x(0)$、$y(T)=y(0)$，
$$\begin{aligned}0&=\int_0^T\frac{\dot x}xdt=4T-\int_0^T y(t)dt,\\0&=\int_0^T\frac{\dot y}ydt=-2T+\int_0^T x(t)dt.\end{aligned}$$
两边除以 $T$，得 $\bar x=2,\bar y=4$。
<!-- end -->

## neural|linearize,lyapunov,exponential|连续型神经网络与参数辨识|N38

<!-- definition 连续时间神经网络 -->
令 $x_i$ 是第 $i$ 个神经元的内部状态，$F_i(x)=f(x_i)$ 是激活后的输出，$W$ 是连接权，$\Gamma$ 是由各个 $1/\tau_i>0$ 构成的对角矩阵，$I$ 是常输入。
$$\dot x=-\Gamma x+WF(x)+I,\qquad \Gamma x_*-WF(x_*)=I.$$
<!-- end -->

补充方法：连续网络 $x(T)=x_0+\int_0^T f(x(s))ds$ 在 $f(x)=Ax$ 时给出终点映射 $x(T)=e^{AT}x_0$。给定输入矩阵 $X$、输出矩阵 $Y$，可最小化 $\|e^{AT}X-Y\|_F^2$；先拟合终点线性映射再取矩阵对数也是一种方法，但实对数不一定存在或唯一。

### 补充例题 标量连续网络辨识
设 $T=1$，训练数据为 $(1,3),(2,6),(3,9)$，且 $f(x)=ax$。求 $a$。
<!-- proof -->
方程 $\dot x=ax$ 的解为 $x(t)=e^{at}x(0)$。令 $m=e^a>0$，则 $T=1$ 时输出为 $mx(0)$。取最小二乘目标
$$J(m)=(m-3)^2+(2m-6)^2+(3m-9)^2=14(m-3)^2.$$
$J'(m)=28(m-3)$，$J''(m)=28>0$，故 $m=3$ 为唯一最小点，且 $m>0$。从 $e^a=3$ 得 $a=\ln 3$，三个数据均完全拟合。
<!-- end -->

## sync|neural,linearize,gronwall|线性反馈控制与同步误差|N39–N40

<!-- proposition 单向耦合的同步条件 -->
设主系统 $\dot x=f(x)$，从系统 $\dot y=f(y)+k(y-x)$，则误差 $e=y-x$ 满足 $\dot e=f(y)-f(x)+ke$。沿时变轨道，只看每个瞬间雅可比的特征值并不充分。若共同区域上有 Lipschitz 常数 $L$，则
$$\tfrac12(\|e\|^2)'\le(L+k)\|e\|^2,\qquad \|e(t)\|\le e^{(L+k)t}\|e(0)\|.$$
所以 $k<-L$ 足以保证同步。若 $f$ 是匀速旋转场，$e^T(f(y)-f(x))=0$，实际只需 $k<0$。若主系统也加 $p(x-y)$，误差中反馈系数改为 $k+p$。
<!-- end -->

补充方法：若被控系统的平衡点已知，加入 $K(x-x_*)$ 后不改变原平衡点，线性化矩阵变为 $Df(x_*)+K$。同步问题则先写两个状态之差的方程，再判误差零解的稳定性。

### 补充例题 双向耦合同步
设 $\dot x=2x+k(y-x),\dot y=2y+k(x-y)$，求达到渐近同步的参数范围。
<!-- proof -->
记 $e=x-y$。将从系统的方程从主系统的方程中扣除（见 [[N40|同步误差方程]]），
$$\dot e=2x+k(y-x)-2y-k(x-y)=(2-2k)(x-y)=(2-2k)e.$$
故 $e(t)=e(t_0)e^{(2-2k)(t-t_0)}$。若 $k>1$，对于任意初值均有 $|e(t)|\to0$；若 $k=1$ 且 $e(t_0)\ne0$，则误差恒为非零常数；若 $k<1$，则该误差无界。故渐近同步的充要条件为 $k>1$，不要求 $x(t),y(t)$ 本身趋于零。
<!-- end -->
