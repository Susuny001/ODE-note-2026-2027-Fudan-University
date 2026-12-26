## e20-1|recurrence|2020 第1题|2020 第1题

（9 分）实数 $p$ 为参数，求 $x_{n+1}-p x_n+p x_{n-1}=0$，$n=1,2,\ldots$ 的通项。

### 解答

特征方程 $r^2-pr+p=0$ 的判别式为 $\Delta=p(p-4)$。以下 $A,B$ 为任意实常数，由前两项确定。

当 $p<0$ 或 $p>4$ 时有两相异实根，故

$$x_n=A\left(\frac{p+\sqrt\Delta}{2}\right)^n+B\left(\frac{p-\sqrt\Delta}{2}\right)^n.$$

当 $0<p<4$ 时，根的模为 $\sqrt p$，实部为 $p/2$。令 $\theta=\arccos(\sqrt p/2)$，得

$$x_n=p^{n/2}(A\cos n\theta+B\sin n\theta).$$

当 $p=4$ 时有二重根 $2$，故 $x_n=(A+Bn)2^n$。

当 $p=0$ 时方程只剩 $x_{n+1}=0$。于是 $x_0=A$，$x_1=B$，$n\ge2$ 时 $x_n=0$。若直接套用非零重根公式，会丢掉自由的 $x_1$。

## e20-2|stability,jordan|2020 第2题|2020 第2题

（9 分）对 $\dot x+Ax=0$，其中

$$A=\begin{pmatrix}\alpha&0&0\\0&\alpha&\alpha\\0&0&\alpha\end{pmatrix},\qquad \alpha\in\mathbb R,$$

分别求零解在 Lyapunov 意义下稳定、渐近稳定和不稳定的条件。

### 解答

实际的生成矩阵是 $-A$。写 $A=\alpha(I+N)$，其中 $N$ 只有第 $2$ 行第 $3$ 列为 $1$，其余为零。利用 $N^2=0$ 得

$$x(t)=e^{-\alpha t}(I-\alpha t N)x(0).$$

若 $\alpha>0$，则 $(1+\alpha t)e^{-\alpha t}$ 在 $t\ge0$ 上有界且趋于零，故零解渐近稳定。若 $\alpha=0$，整个矩阵都为零，所有解恒定，零解稳定但不渐近稳定。若 $\alpha<0$，沿第一坐标轴的非零初值按 $e^{|\alpha|t}$ 放大，零解不稳定。

综上，稳定的范围是 $\alpha\ge0$，其中渐近稳定的范围是 $\alpha>0$。不能在 $\alpha=0$ 时保留一个非零的 Jordan 非对角元。

## e20-3|laurent|2020 第3题|2020 第3题

（15 分）说明 $f(z)=1/[(1-z)(2-z)]$ 的解析区域，分别在 $0<|1-z|<1$ 和 $1<|2-z|<+\infty$ 上写出 Laurent 展开。

### 解答

分子分母均为整函数，分母在 $1,2$ 各有一个一阶零点，分子不为零。两点都是简单极点，故解析区域为 $\mathbb C\setminus\{1,2\}$。

在第一个圆环取 $w=z-1$。这时 $2-z=1-w$，$|w|<1$，有

$$f(z)=-\frac1{w(1-w)}=-\sum_{n=0}^{\infty}w^{n-1}.$$

在第二个圆环取 $v=z-2$。这时 $|1/v|<1$，所以

$$f(z)=\frac1{v^2(1+1/v)}=\sum_{n=0}^{\infty}(-1)^n v^{-n-2}.$$

第二式从 $v^{-2}$ 开始，符合函数在无穷远处按 $1/z^2$ 衰减的性质。

## e20-4|residue,laurent|2020 第4题|2020 第4题

（10 分）用留数定理求 $\displaystyle I=\int_0^\infty\frac{\sin^2 x}{x^2}\,dx$。

### 解答

先看实轴上的 $1-\cos(2x)=2\sin^2x$。为使上半圆上指数有界，取 $F(z)=(1-e^{2iz})/z^2$。它在零点的展开是

$$F(z)=-\frac{2i}{z}+2+O(z),\qquad \operatorname{Res}_{0}F=-2i.$$

沿实轴由 $-R$ 走到 $R$，在零点上方顺时针绕半径 $\varepsilon$ 的小半圆，再沿上方大半圆回到 $-R$。闭合区域内部无极点，留数定理给出各段积分之和为零。大弧积分模不超过 $2\pi/R$。小弧积分趋于 $-i\pi(-2i)=-2\pi$。

故实轴两段之和的对称极限为 $2\pi$。取实部时，原点的奇性已消去，普通积分收敛。利用偶性，

$$2\pi=\int_{-\infty}^{\infty}\frac{1-\cos(2x)}{x^2}\,dx=4I,\qquad I=\frac{\pi}{2}.$$

## e20-5|pendulum,energy,portrait|2020 第5题|2020 第5题

（10 分）写出有阻尼单摆的运动方程，确定相应二维系统的奇点类型，并画出相平面上的大致轨线。

### 解答

取相对竖直向下方向的摆角 $q$，角速度 $v$，线性阻尼系数 $a>0$，记 $b=g/\ell>0$。转动方程与一阶系统为

$$\ddot q+a\dot q+b\sin q=0,\qquad \dot q=v,\quad\dot v=-b\sin q-av.$$

平衡点为 $(k\pi,0)$，$k\in\mathbb Z$。在此线性化，特征方程为 $\lambda^2+a\lambda+(-1)^kb=0$。

奇数 $k$ 对应倒立位置，根一正一负，为鞍点。偶数 $k$ 对应下垂位置。当 $a^2<4b$ 时为稳定焦点，当 $a^2>4b$ 时为稳定结点，等号时为临界阻尼的稳定退化结点，重根只有一个独立特征向量。

作图时把横轴上的鞍点和吸引点交错排开。上半平面向右，下半平面向左，在 $0<q<\pi$ 的横轴上向下穿过。能量满足

$$E=\tfrac12 v^2+b(1-\cos q),\qquad \dot E=-av^2.$$

从每个鞍点向左右下落的两支不稳定流形立即损失能量，低于下一个势垒 $2b$，各自进入相邻势阱，最终趋于其中的下垂位置。鞍点的稳定流形分隔不同归宿。欠阻尼时画顺时针内旋，过阻尼与临界阻尼时画无无限绕转的汇入曲线。能量耗散排除了非平凡闭轨。

## e20-6|hopf,polar|2020 第6题|2020 第6题

（10 分）写出随参数变化发生超临界 Hopf 分叉的标准型，求解并画出不同参数下的相轨。

### 解答

取角速度 $1$，参数 $\mu$，记 $r^2=x^2+y^2$，选用

$$\dot x=\mu x-y-xr^2,\qquad\dot y=x+\mu y-yr^2.$$

零初值给零解。其余情况用 $r(0)=r_0>0$，$\theta(0)=\theta_0$。由 $r\dot r=x\dot x+y\dot y$ 和 $r^2\dot\theta=x\dot y-y\dot x$ 得 $\dot r=\mu r-r^3$，$\dot\theta=1$。令 $u=r^{-2}$，解 $\dot u+2\mu u=2$ 得

$$u(t)=\begin{cases}r_0^{-2}e^{-2\mu t}+(1-e^{-2\mu t})/\mu,&\mu\ne0,\\r_0^{-2}+2t,&\mu=0.\end{cases}$$

所以 $(x,y)=u(t)^{-1/2}(\cos(\theta_0+t),\sin(\theta_0+t))$，取包含初时刻且 $u(t)>0$ 的区间。

作图时所有箭头逆时针。$\mu<0$ 时轨道指数内旋到原点。$\mu=0$ 时仍内旋，但 $r(t)$ 只按 $1/\sqrt{2t}$ 的速度衰减。$\mu>0$ 时原点不稳定，从圆内出发的轨道外旋，从圆外出发的轨道内旋，均趋向半径 $\sqrt\mu$、周期 $2\pi$ 的稳定圆。稳定圆在参数正侧出现，故为超临界分叉。

## e20-7|logistic|2020 第7题|2020 第7题

（10 分）一维离散系统 $x_{n+1}=\lambda x_n(1-x_n)$，$n=0,1,\ldots$，$0<\lambda\le3$。讨论参数变化时解趋向何种轨道并证明。原卷问句中的 $a$ 按前文记作 $\lambda$。

### 解答

先取 $0<x_0<1$。令 $f(x)=\lambda x(1-x)$，则 $0<x_n\le\lambda/4<1$ 对 $n\ge1$ 成立。记 $p=1-1/\lambda$，有 $f(x)-x=\lambda x(p-x)$。

当 $0<\lambda\le1$ 时，$p\le0$，故轨道严格递减且有下界。其极限必须是不动点，只能是 $0$。

当 $1<\lambda\le2$ 时，一步后轨道在 $(0,1/2]$，$f$ 在该区间递增，且 $p$ 在其中。小于 $p$ 的点向上迭代而不越过 $p$，大于 $p$ 的点向下迭代而不越过 $p$，故都趋向 $p$。

当 $2<\lambda\le3$ 时，$p>1/2$。轨道若一直低于 $1/2$，就会递增到一个不超过 $1/2$ 的正不动点，矛盾。因此从某步起进入 $J=[1/2,\lambda/4]$。其上 $f$ 递减，且

$$f(\lambda/4)-1/2=\frac{(\lambda-2)(-\lambda^2+2\lambda+4)}{16}\ge0,$$

因此 $f(J)\subset J$。在 $J$ 上，$g=f\circ f$ 递增，直接因式分解得

$$g(x)-x=-\lambda x(x-p)\left[\lambda^2 x^2-\lambda(\lambda+1)x+\lambda+1\right].$$

方括号内二次式的判别式是 $\lambda^2(\lambda+1)(\lambda-3)$。当 $\lambda<3$ 时无实根。当 $\lambda=3$ 时唯一的根为 $2/3=p$。于是 $g$ 在 $J$ 上只有一个不动点 $p$。隔步取项得到有界单调序列，极限必为 $p$，另一子列也趋于 $f(p)=p$。这解释了为何临界值 $3$ 处仍无非平凡二周期。

原题未限定初值。若 $x_0=0$ 或 $1$，一步后恒为零。若 $x_0$ 在 $[0,1]$ 外，令 $u=x_1<0$。负半轴在 $f$ 下不变。由 $f(x)-x$ 的符号，$u<p$ 时单调趋于 $-\infty$，$u=p$ 时恒为 $p$，$p<u<0$ 时单调趋于零。

## e20-8|predator,energy|2020 第8题|2020 第8题

（10 分）蝗虫数量 $x$、益鸟数量 $y$ 满足

$$\dot x=x(a-by),\qquad \dot y=y(-c+dx),\qquad a,b,c,d>0.$$

（a）求符合生态学意义的奇点及类型，求一个周期内两种群的平均数量。（b）若杀虫剂对两个种群有同样的抑制作用，用平均值说明变化。

### 解答

非负象限内有原点和 $P=(c/d,a/b)$。原点处特征值 $a,-c$ 异号，是鞍点。在 $P$ 处迹为零，行列式为 $ac$，特征值为 $\pm i\sqrt{ac}$。要判定中心还需非线性信息。

在正象限内取 $H=dx-c\ln x+by-a\ln y$，沿解有

$$\dot H=(dx-c)(a-by)+(by-a)(-c+dx)=0.$$

$H$ 严格凸，在 $P$ 处取得唯一最小值，在趋近坐标轴或无穷远时趋于正无穷。因此高于最小值的等值线都是围住 $P$ 的光滑闭曲线，线上无平衡点，构成周期轨道，$P$ 是中心。

对周期 $T$ 上的 $\dot x/x$ 和 $\dot y/y$ 积分。由于 $\ln x,\ln y$ 在两端取值相同，得

$$0=a-b\bar y,\qquad 0=-c+d\bar x,\qquad\bar x=c/d,\quad\bar y=a/b.$$

把同样的抑制作用建模为每个个体都额外承受速率 $h>0$ 的损失。若 $h<a$，用 $a-h$ 和 $c+h$ 替换 $a,c$，新周期平均为 $(c+h)/d$ 和 $(a-h)/b$。益鸟平均数下降，蝗虫平均数反而增加。这是对周期平均的判断，并不意味着施药后蝗虫立即增加。若 $h\ge a$，正象限中 $x$ 严格下降，不再有此类周期。

## e20-9|energy,lyapunov|2020 第9题|2020 第9题

（11 分）设 $\Phi(p,q)=p^4+\lambda q^2$，$\lambda\ne0$，考虑参数为 $\lambda,\xi$ 的系统

$$\dot x=-\lambda y+xy^2,\qquad \dot y=2x^3+\frac{\xi}{\lambda}x^4y.$$

（a）若 $\Phi(x,y)=C$（$C$ 为任意正常数）是 $\xi=\xi_0$ 时的首次积分，求 $\xi_0$。（b）证明 $\xi\ne\xi_0$ 时无闭轨。（c）当 $\lambda>0,\xi<\xi_0$ 时用 Lyapunov 直接法判断零解稳定性。

### 解答

（a）把系统代入 $\dot\Phi=4x^3\dot x+2\lambda y\dot y$，两项中的 $x^3y$ 抵消，剩下

$$\dot\Phi=2(2+\xi)x^4y^2.$$

要使它在每条正水平线上恒为零，取其中任一 $xy\ne0$ 的点即知必须有 $\xi_0=-2$。此值也使上式处处为零。

（b）其余参数下，若存在周期 $T$ 的非平凡闭轨，则一周期内 $\Phi$ 的增量为零，故 $\int_0^T x^4y^2\,dt=0$。连续性与非负性迫使轨道始终在两坐标轴的并集中。然而 $x=0,y\ne0$ 时 $\dot x=-\lambda y\ne0$，$y=0,x\ne0$ 时 $\dot y=2x^3\ne0$。只有原点能一直留在该集合，矛盾。

（c）此时 $V=\Phi$ 正定且随范数趋于无穷而趋于无穷，$\dot V\le0$。直接法给出稳定性。任一解留在初值所定的紧子水平集内，由（b）可知 $\dot V=0$ 内的最大不变集只有原点。由课堂的 Krasovskii–Barbashin 判别法，进一步得到渐近稳定；由于每个初值的解均留在紧子水平集内，而且该集合中 $\dot V=0$ 的最大不变集仍只有原点，应用不变性原理可得全局渐近稳定。

## e20-10|neural,exponential,fundamental|2020 第10题|2020 第10题

（6 分）连续型神经网络以 $x_0$ 为输入、$x(t_1)$ 为输出，给定 $t_1>0$，

$$x(t_1)=x_0+\int_0^{t_1} f(x(s))\,ds,\qquad f(x)=Ax.$$

已有 $N$ 对训练数据，记为 $(a_j,b_j)$，分别为输入和输出。设计框架尽可能精确地确定架构函数。

### 解答

按连续模型，状态在整个区间满足 $\dot x=Ax$。给定矩阵 $A$，样本 $j$ 的预测终点为 $e^{t_1 A}a_j$。把输入列向量排成 $X$，输出排成 $Y$，拟合的是矩阵指数作用后的误差。可选用

$$L(A)=\frac1{2N}\|e^{t_1 A}X-Y\|_F^2+\frac{\eta}{2}\|A\|_F^2,\qquad \eta\ge0.$$

另一种直接框架是先拟合终点映射 $M=e^{t_1A}$。若 $X$ 满行秩，则最小二乘解为 $\hat M=YX^T(XX^T)^{-1}$；秩不足时，可用伪逆求一个最小范数估计。若 $\hat M$ 存在实矩阵对数，可取 $\hat A=t_1^{-1}\log\hat M$，再用样本残差检验。含噪声时拟合的 $\hat M$ 可能不存在实矩阵对数，这时使用直接关于 $A$ 的目标函数。

从小矩阵初值出发，前向计算预测与误差。可直接对矩阵指数自动微分，也可对每个样本正向解状态方程，再由终点误差反向解伴随方程

$$\dot q_j=-A^{\mathsf T}q_j,\qquad q_j(t_1)=x_j(t_1)-b_j.$$

对状态扰动 $\delta\dot x_j=A\delta x_j+\delta A\,x_j$，有 $\delta x_j(0)=0$。积分 $(q_j^{\mathsf T}\delta x_j)'=q_j^{\mathsf T}\delta A\,x_j$，得到

$$\nabla_A L=\frac1N\sum_{j=1}^N\int_0^{t_1}q_j(s)x_j(s)^{\mathsf T}\,ds+\eta A.$$

沿负梯度迭代，用验证集选步长、正则化强度与停止时刻，输出 $\hat f(x)=\hat A x$。单一时刻的精确数据也未必能唯一确定 $A$。例如二维零矩阵与角速度 $2\pi/t_1$ 的旋转生成矩阵均给出恒等终点映射。若可追加观测，可选多个时间点来减少歧义。

## e22-1a|laurent|2022 A 第1题（1-1）|2022 A 第1题（1-1）

（10 分）给出 $f(z)=1/(z^2+z^3)$ 在复平面上的解析区域并论证。分别在 $1<|z|<+\infty$ 和 $1<|z-1|<2$ 上写出 Laurent 展开。

### 解答

分母为 $z^2(1+z)$，分子无零点，因此 $0$ 是二阶极点，$-1$ 是简单极点，其余点构成解析区域 $\mathbb C\setminus\{0,-1\}$。

在 $|z|>1$ 上，以 $1/z$ 为展开变量，

$$f(z)=\frac{z^{-3}}{1+1/z}=\sum_{n=0}^{\infty}(-1)^n z^{-n-3}.$$

在第二个圆环令 $w=z-1$，做部分分式分解，

$$f(z)=\frac1{(1+w)^2}-\frac1{1+w}+\frac1{2+w}.$$

前两项合为 $-w^{-1}(1+1/w)^{-2}$，可按 $1/w$ 展开。最后一项按 $w/2$ 展开。对几何级数逐项求导可得

$$(1+u)^{-2}=\sum_{n=0}^{\infty}(-1)^n(n+1)u^n,\qquad |u|<1.$$

用这个公式处理二阶项，再合并各项，得到

$$f(z)=\sum_{n=0}^{\infty}\frac{(-1)^{n+1}(n+1)}{w^{n+1}}+\sum_{n=0}^{\infty}\frac{(-1)^n w^n}{2^{n+1}}.$$

两部分共同的收敛条件恰是 $1<|w|<2$。

## e22-1b|residue|2022 A 第1题（1-2）|2022 A 第1题（1-2）

（10 分）设 $a>1$，利用留数定理计算 $\displaystyle I=\int_0^{2\pi}\frac{d\theta}{a+\cos\theta}$。

### 解答

令 $z=e^{i\theta}$，则 $\cos\theta=(z+z^{-1})/2$，$d\theta=dz/(iz)$，从而

$$I=\frac2i\oint_{|z|=1}\frac{dz}{z^2+2az+1}.$$

分母的根为 $z_\pm=-a\pm\sqrt{a^2-1}$。将 $z_+$ 有理化后得到 $-1/(a+\sqrt{a^2-1})$，其模小于 $1$。另一根与它的乘积为 $1$，在单位圆外。

单位圆内被积函数 $1/(z^2+2az+1)$ 只有一个简单极点 $z_+$，留数为 $1/(2z_++2a)$。故

$$I=\frac2i\cdot 2\pi i\cdot\frac1{2\sqrt{a^2-1}}=\frac{2\pi}{\sqrt{a^2-1}}.$$

## e22-2|lyapunov|2022 A 第2题|2022 A 第2题

设 $\Phi(p,q)=p^4+q^2+(p+q)^2$，平面系统为 $\dot x=y$，$\dot y=-x^3-y$。

（2-1，5 分）$\Phi(x,y)=C$，$C\ge0$，是否为首次积分？证明结论。（2-2，6 分）证明 $\lim_{t\to+\infty}[x^2(t)+y^2(t)]=0$。

### 解答

（2-1）注意 $(x+y)'=-x^3$。沿任一解，

$$\begin{aligned}\dot\Phi&=4x^3y+2y(-x^3-y)-2(x+y)x^3\\&=-2(x^4+y^2).\end{aligned}$$

除原点外处处严格下降，故 $C>0$ 的等值线不是轨线族，$\Phi$ 不是首次积分。$C=0$ 这一条等值集只含平衡点，本身不变，但不足以判断整个函数守恒。

（2-2）$\Phi$ 正定，且 $\Phi\ge x^4+y^2$。解留在紧集 $\{\Phi\le\Phi(x_0,y_0)\}$，因此可延拓到所有正时间。由 $\dot\Phi$ 负定，原点全局渐近稳定。

也可直接估计极限。设 $\Phi(t)\downarrow L>0$，则在紧集 $L\le\Phi\le\Phi(0)$ 上，$x^4+y^2$ 取到正下界 $m$。于是 $\Phi(t)\le\Phi(0)-2mt$，矛盾。故 $L=0$，由 $0\le x^4+y^2\le\Phi$ 知 $x,y$ 同时趋零。

## e22-3|linearize,polar,portrait|2022 A 第3题|2022 A 第3题

（12 分）记 $r^2=x^2+y^2$。原卷写 $x^2+y^2>0$，但分母在 $r=1$ 时也为零；因此在 $r>0$ 且 $r\ne1$ 时，

$$\dot x=-x+\frac{2y}{\ln r^2},\qquad \dot y=-y-\frac{2x}{\ln r^2}.$$

原点处两个分式都按 $0$ 定义。判断原系统和一次近似系统在原点的奇点类型，若不一致，说明违反了 Perron 定理的什么条件。

### 解答

只需考察 $0<r<1$。非线性余项 $g$ 的模为 $r/|\ln r|=o(r)$，所以一次近似为 $\dot x=-x$，$\dot y=-y$。所有非零解都沿射线收缩，原点是稳定星形结点。

原系统换用极坐标，得

$$\dot r=-r,\qquad\dot\theta=-\frac1{\ln r}.$$

从 $0<r_0<1$ 出发，$r(t)=r_0e^{-t}$，所以 $\dot\theta=1/(t-\ln r_0)$，积分可得

$$\theta(t)=\theta_0+\ln\frac{t-\ln r_0}{-\ln r_0}.$$

当 $t\to+\infty$，半径趋零，角度却趋于正无穷。轨道逆时针绕转无限多圈，原点为稳定焦点。

课堂中保持结点、焦点类型的 Perron 判据要求余项有额外幂次的衰减。然而任意 $\varepsilon>0$ 都有

$$\frac{\|g\|}{r^{1+\varepsilon}}=\frac1{r^\varepsilon|\ln r|}\longrightarrow+\infty\qquad(r\downarrow0).$$

因此连 $O(r^{1+\varepsilon})$ 都不成立。两系统的渐近稳定性仍一致，失去的是轨道入射方向的保证。

## e22-4|hopf,polar,cycle|2022 A 第4题|2022 A 第4题

（10 分）设 $\omega\ne0$，求解平面自治系统

$$\begin{aligned}\dot x&=\mu x-\omega y-x(x^2+y^2),\\\dot y&=\omega x+\mu y-y(x^2+y^2).\end{aligned}$$

画出参数 $\mu$ 依次为负、为零、为正时相轨变化的超临界 Hopf 分叉图形。

### 解答

取 $z=x+iy$，则 $\dot z=(\mu+i\omega-|z|^2)z$。零初值给恒零解。若 $z_0=r_0e^{i\theta_0}\ne0$，令 $s=|z|^2$，得到 $\dot s=2s(\mu-s)$ 和 $\dot\theta=\omega$。

解 $(1/s)'=2-2\mu/s$，取正平方根得

$$r(t)=\begin{cases}\displaystyle\frac{r_0 e^{\mu t}}{\sqrt{1+(r_0^2/\mu)(e^{2\mu t}-1)}},&\mu\ne0,\\[4pt]\displaystyle\frac{r_0}{\sqrt{1+2r_0^2t}},&\mu=0.\end{cases}$$

解为 $z(t)=r(t)e^{i(\theta_0+\omega t)}$，在包含 $0$ 且根式内为正的时间区间成立。$\omega>0$ 时逆时针，$\omega<0$ 时顺时针。

$\mu<0$ 时画向内螺旋的稳定焦点。$\mu=0$ 时仍画内旋，每转一周前后半径之比 $r(t+T)/r(t)$ 趋于 $1$。对比之下，$\mu<0$ 时该比值趋于 $\exp(2\pi\mu/|\omega|)$，其中 $T=2\pi/|\omega|$。因此临界时衰减更慢，在同一小半径附近绕得更密。$\mu>0$ 时原点变为不稳定焦点，画出 $r=\sqrt\mu$ 的圆，内侧外旋，外侧内旋。由 $d(\mu r-r^3)/dr|_{r=\sqrt\mu}=-2\mu<0$，该圆稳定，周期为 $2\pi/|\omega|$。

在 $(\mu,r)$ 图上，$r=0$ 支在 $\mu\le0$ 稳定，在 $\mu>0$ 不稳定。稳定的非零振幅支 $r=\sqrt\mu$ 位于右侧，并在 $\mu\downarrow0$ 时缩至原点。

## e22-5|cycle,floquet,dulac|2022 A 第5题|2022 A 第5题

（7 分）证明系统

$$\begin{aligned}\dot x&=x-y-x(x^2+\tfrac32 y^2),\\\dot y&=x+y-y(x^2+\tfrac12 y^2)\end{aligned}$$

在 $D=\{(x,y)\in\mathbb R^2\mid1/4\le x^2+y^2\le4\}$ 中存在极限环，并判断稳定性。

### 解答

令 $s=x^2+y^2$，$u=y^2/s\in[0,1]$。由 $s'=2(x\dot x+y\dot y)$，得

$$\begin{aligned}\dot s&=2s(1-sA(u)),\\A(u)&=1+\tfrac12u-u^2=\tfrac{17}{16}-(u-\tfrac14)^2.\end{aligned}$$

于是 $1/2\le A\le17/16$。原环域内圈有 $\dot s>0$，外圈有 $\dot s<0$，两边都指向内部。更重要的是，$s<16/17$ 时 $\dot s>0$，$s>2$ 时 $\dot s<0$。故 $D$ 内的任一平衡点或完全落在 $D$ 内的周期轨道都必须落在 $16/17\le s\le2$ 内，后者可在 $s$ 的最大、最小值处看出。

排除平衡点。在缩小后的环域，极角满足

$$\dot\theta=1+\frac{xy^3}{s}\ge 1-\frac{3\sqrt3}{16}s>0.$$

这里用到了 $|\cos\theta\sin^3\theta|=\sqrt{(1-u)u^3}$ 在 $u=3/4$ 取得最大值。因此 $D$ 为不含奇点的紧正不变环域，由 Poincaré–Bendixson 定理存在周期轨道。

设右端为 $F$。在缩小后的环域，

$$\operatorname{div}F=2-4x^2-3y^2\le2-3\cdot\frac{16}{17}<0.$$

若有两条周期轨道，因极角严格增加，它们都围住原点，且由唯一性互不相交。夹在两轨之间的区域也在缩小后的环域内。向量场沿边界相切，外向通量为零，与散度的面积积分严格为负矛盾。因此周期轨道唯一且孤立。

再沿该轨道 $\Gamma$ 积分，横向返回映射在不动点处的导数为 $\exp(\int_0^T\operatorname{div}F(\Gamma(t))\,dt)$，严格介于 $0$ 与 $1$ 之间，故为稳定的吸引极限环。注意散度在原环域内并非处处为负，而且环域有孔，不能直接用单连通域上的无闭轨判据。

## e22-6a|sir,energy|2022 A 第6题（6-1、6-2）|2022 A 第6题（6-1、6-2）

易感者、感染者、移出者数量分别为 $S,I,R$，总量 $K=S+I+R$ 固定。初值为 $(S_0,I_0,0)$，传播与移出系数 $\beta,\gamma>0$。基本 SIR 模型为

$$\dot S=-\beta SI,\qquad \dot I=\beta SI-\gamma I,\qquad R_0=\beta S_0/\gamma.$$

（6-1，12 分）讨论基本再生数 $R_0>1$ 和 $R_0<1$ 时的流行情况，画出 $R_0>1$ 时的 $(S,I)$ 相轨。（6-2，5 分）令 $S_\infty=\lim_{t\to\infty}S(t)$，用 $S_0,I_0,K,S_\infty$ 表示 $R_0$。

### 解答

设 $S_0,I_0>0$，记 $s_*=\gamma/\beta$，则 $R_0=S_0/s_*$。正性由 $\dot S/S=-\beta I$ 和 $\dot I/I=\beta S-\gamma$ 保持。$S$ 递减有极限，且 $\dot R=\gamma I$，$0\le R\le K$。因而 $I$ 在正半轴可积，$S_\infty=S_0\exp(-\beta\int_0^\infty I\,dt)>0$。又 $I=K-S-R$ 有极限，可积性迫使其极限为零。

（6-1）当 $R_0<1$ 时，$\dot I\le(\beta S_0-\gamma)I<0$，感染量从一开始就下降并趋零。当 $R_0>1$ 时，起初 $I$ 增加。因 $I$ 最后趋零且 $S$ 严格下降，必恰好一次跨过 $S=s_*$，此时 $I$ 达到唯一峰值，随后下降。

相图横轴为 $S$，纵轴为 $I$。从右端 $(S_0,I_0)$ 向左上行，在 $S=s_*$ 处水平，再向左下趋近 $(S_\infty,0)$。用 $\dot I/\dot S$ 积分得到整条轨线和峰值：

$$\begin{aligned}I&=K-S+s_*\ln(S/S_0),\\I_{\max}&=K-s_*-s_*\ln R_0\qquad(R_0>1).\end{aligned}$$

（6-2）令 $I\to0$，则 $K-S_\infty=s_*\ln(S_0/S_\infty)$。因 $K=S_0+I_0$，得到

$$R_0=\frac{S_0\ln(S_0/S_\infty)}{K-S_\infty}=\frac{S_0\ln(S_0/S_\infty)}{S_0+I_0-S_\infty}.$$

若 $I_0=0$，轨道恒定，不发生流行，也不能由终值反推出再生数。

## e22-6b|sir,linearize,dulac|2022 A 第6题（6-3、6-4）|2022 A 第6题（6-3、6-4）

加入相同的出生率与自然死亡率 $b>0$，总量 $K$ 不变，初值为 $(S_0,I_0,0)$，无垂直感染。设 $\beta,\gamma>0$，

$$\begin{aligned}\dot S&=b(K-S)-\beta SI,\\\dot I&=\beta SI-(b+\gamma)I,\qquad R_1=\frac{\beta K}{b+\gamma}.\end{aligned}$$

（6-3，5 分）$R_1<1$ 时求奇点并判断稳定性。（6-4，11 分）$R_1>1$ 时求奇点并判断稳定性，说明有流行病学意义的区域内是否有闭轨。

### 解答

记 $\delta=b+\gamma$。可行域为 $S,I\ge0$，$S+I\le K$。在 $S=0$ 时 $\dot S=bK>0$，在 $I=0$ 时 $\dot I=0$，在 $S+I=K$ 时 $\dot S+\dot I=-\gamma I\le0$，故该三角形正不变。

由 $I(\beta S-\delta)=0$ 分两支代回 $\dot S=0$，得

$$E_0=(K,0),\qquad E_*=\left(\frac{\delta}{\beta},\frac b\beta(R_1-1)\right).$$

雅可比矩阵为

$$J=\begin{pmatrix}-b-\beta I&-\beta S\\\beta I&\beta S-\delta\end{pmatrix}.$$

（6-3）当 $R_1<1$ 时，$E_*$ 的感染量为负，不在可行域内。若只看整个平面，它的行列式 $b\delta(R_1-1)<0$，是鞍点。可行域内只有 $E_0$，特征值 $-b$ 和 $\delta(R_1-1)$ 均为负，故渐近稳定。实际上 $I(t)\le I_0 e^{\delta(R_1-1)t}\to0$，再由 $\dot R=\gamma I-bR$ 知 $R\to0$，从而 $S\to K$。

（6-4）当 $R_1>1$ 时 $E_0$ 为鞍点。此时 $E_*$ 位于内部，$J(E_*)$ 的迹为 $-bR_1<0$，行列式为 $b\delta(R_1-1)>0$，故局部渐近稳定。若 $b^2R_1^2-4b\delta(R_1-1)<0$ 则为稳定焦点；大于零时为稳定结点；等于零时重根，因非对角元非零而只有一个特征方向，为退化稳定结点。

任何非平凡闭轨都不能接触不变边 $I=0$ 或严格向内的边界。在单连通的内部取 Dulac 函数 $B=1/I$，令 $F=(\dot S,\dot I)$，则

$$\operatorname{div}(BF)=\partial_S\!\left(\frac{b(K-S)}{I}-\beta S\right)+\partial_I(\beta S-\delta)=-\frac bI-\beta<0.$$

由 Bendixson–Dulac 判据，内部也无闭轨。即使正平衡是焦点，观察到的振荡也不代表有周期解。

## e22-6c|sir,stability|2022 A 第6题（6-5、6-6）|2022 A 第6题（6-5、6-6）

（6-5，4 分）在人口更新的 SIR 模型中，出生率和自然死亡率均为 $b>0$，总量 $K$ 固定。每单位时间出生 $bK$ 人，其中比例 $p$ 得到有效接种。写出修正后的模型。（6-6，3 分）若天花在无控制时的基本再生数 $R_1=\beta K/(b+\gamma)=5$，接种率要达到多高才有可能阻止流行？

### 解答

（6-5）设有效接种者直接进入免疫的移出组，只有未接种的比例 $1-p$ 进入易感组。取 $0\le p\le1$，三组满足

$$\begin{aligned}\dot S&=(1-p)bK-bS-\beta SI,\\\dot I&=\beta SI-(b+\gamma)I,\\\dot R&=pbK+\gamma I-bR.\end{aligned}$$

三式相加得 $\dot S+\dot I+\dot R=b(K-S-I-R)$，与固定总量一致。

（6-6）无病平衡变为 $((1-p)K,0,pK)$。在该点，感染方向的增长率为 $(b+\gamma)[(1-p)R_1-1]$。令其不为正，得

$$p\ge 1-\frac1{R_1}=\frac45=80\%.$$

因此模型中的临界有效接种率为 $80\%$。取严格大于 $80\%$ 时，线性增长率严格为负。等号处为临界情形。这个阈值衡量长期无病平衡附近的入侵条件，已有大量易感者时仍可能出现初期上升。
