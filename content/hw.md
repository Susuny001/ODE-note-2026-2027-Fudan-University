## h01|picard|P145 第3题|H01

期中考后第2次作业，第 145 页第 3 题。设 $f(t,x)$ 在 $\alpha<t<\beta$、$x\in\mathbb R$ 上连续，且处处有 $|\partial f/\partial x|\le M$。证明对任意 $t_0\in(\alpha,\beta)$ 和 $x_0\in\mathbb R$，初值问题 $x'=f(t,x)$、$x(t_0)=x_0$ 在整个 $(\alpha,\beta)$ 上有唯一解。

### 解答

依据 [[N05|逐次逼近法]] 与 [[N07|唯一性证明]]，先在包含 $t_0$ 的任意紧子区间构造解，再拼接。固定 $t$，对 $x$ 用中值定理：设 $\zeta$ 介于 $u,v$ 之间，则 $f(t,u)-f(t,v)=f_x(t,\zeta)(u-v)$，从而得到 $|f(t,u)-f(t,v)|\le M|u-v|$，其中 $u,v$ 可取任意实数。任取 $\alpha<a<t_0<b<\beta$，在 $[a,b]$ 上将初值问题写成积分方程
$$x(t)=x_0+\int_{t_0}^t f(s,x(s))\,ds.$$
取
$$x_0(t)\equiv x_0,\qquad x_{k+1}(t)=x_0+\int_{t_0}^t f(s,x_k(s))\,ds,\quad k=0,1,2,\ldots.$$
$f$ 连续且对所有实数 $x$ 有定义，所以各 $x_k$ 在 $[a,b]$ 上连续。由 Lipschitz 不等式，
$$\begin{aligned}|x_1(t)-x_0(t)|&=\left|\int_{t_0}^t f(s,x_0)\,ds\right|\\&\le\int_{I_t}|f(s,x_0)-f(s,0)|\,ds+\int_{I_t}|f(s,0)|\,ds\\&\le M|x_0|(b-a)+\int_a^b|f(s,0)|\,ds=:N.\end{aligned}$$
其中 $I_t=[\min(t,t_0),\max(t,t_0)]$；$t<t_0$ 时取绝对值后仍在此区间作积分估计。
假设 $|x_k(t)-x_{k-1}(t)|\le M^{k-1}N|t-t_0|^{k-1}/(k-1)!$，当 $k=1$ 时成立。记 $I_t=[\min(t,t_0),\max(t,t_0)]$，则
$$\begin{aligned}|x_{k+1}(t)-x_k(t)|&\le\int_{I_t}|f(s,x_k(s))-f(s,x_{k-1}(s))|\,ds\\&\le\frac{M^kN}{(k-1)!}\int_{I_t}|s-t_0|^{k-1}\,ds\\&=\frac{M^kN|t-t_0|^k}{k!}.\end{aligned}$$
<!-- guide 保留积分变量，得到阶乘估计 -->
归纳得上述估计。望远镜求和：
$$x_m(t)=x_0(t)+\sum_{k=1}^m(x_k(t)-x_{k-1}(t)).$$
各差的绝对值由可求和级数 $N\sum_{k=1}^\infty M^{k-1}(b-a)^{k-1}/(k-1)!=Ne^{M(b-a)}$ 控制，故 $x_m$ 一致收敛于连续函数 $x$。又
$$\left|\int_{t_0}^t[f(s,x_k(s))-f(s,x(s))]ds\right|\le M(b-a)\max_{a\le s\le b}|x_k(s)-x(s)|\to0.$$
在迭代式两边令 $k\to\infty$，即得积分方程，求导即证解存在。
唯一性：设 $x(t),y(t)$ 都满足原初值问题，记 $D=\max_{a\le t\le b}|x(t)-y(t)|$。则
$$|x(t)-y(t)|\le M\int_{I_t}|x(s)-y(s)|ds\le MD|t-t_0|.$$
再代回一次，$|x(t)-y(t)|\le M\int_{I_t}MD|s-t_0|ds=M^2D|t-t_0|^2/2!$。归纳反复代回得 $|x(t)-y(t)|\le M^kD|t-t_0|^k/k!\to0$。所以 $x=y$。任取上述闭区间，两解在交叠处相同，遂拼成整个 $(\alpha,\beta)$ 上的唯一解。

## h02|fundamental|P157 第2题|H02

期中考后第2次作业，第 157 页第 2 题。设 $\Phi$ 是 $x'=A(t)x$ 的基本解矩阵。证明 $n$ 阶矩阵函数 $X$ 是解矩阵当且仅当 $X(t)=\Phi(t)C$，其中 $C$ 为常矩阵。再给出 $X$ 成为基本解矩阵的条件。

### 解答

由 [[N09|基本解矩阵与命题]]，$\Phi'=A\Phi$，且在整个定义区间内可逆（[[N10|刘维尔公式]]）。若 $X=\Phi C$，则 $X'=\Phi'C=A\Phi C=AX$。反过来，若 $X'=AX$，因 $\Phi$ 可逆，可令 $C(t)=\Phi(t)^{-1}X(t)$。对 $X=\Phi C(t)$ 求导，得

$$AX=A\Phi C+\Phi C'=AX+\Phi C'.$$

左乘 $\Phi^{-1}$ 即得 $C'=0$，故 $C$ 为常矩阵。在这一步不需要假设 $X$ 或 $C$ 可逆。最后，$\det X(t)=(\det\Phi(t))(\det C)$。若 $\det C\ne0$，则 $\det X(t)\ne0$，且 $X$ 已是解矩阵，所以是基本解矩阵；若 $\det C=0$，则每个 $t$ 都有 $\det X(t)=0$，列解线性相关，不可能为基本解矩阵。故充要条件是 $\det C\ne0$。

## h03|fundamental|P157 第5题|H02

期中考后第2次作业，第 157 页第 5 题。设 $\varphi' =A(t)\varphi$，$\psi'=-A^*(t)\psi$，其中星号表示共轭转置。证明两解的内积与时间无关。

### 解答

手稿采用转置计算；对于实矩阵，直接写成 $\varphi^T\psi$，其中 $A^*=A^T$。一般复数情形，内积应写成 $\varphi^*\psi$。从原系统和共轭系统的方程出发（[[fundamental|线性系统的解矩阵]]），由于 $t$ 为实数，共轭转置和求导可交换，乘积法则给出

$$\begin{aligned}(\varphi^*\psi)'&=(A\varphi)^*\psi-\varphi^*A^*\psi\\&=\varphi^*A^*\psi-\varphi^*A^*\psi=0.\end{aligned}$$

积分得 $\varphi(t)^*\psi(t)-\varphi(t_0)^*\psi(t_0)=\int_{t_0}^t0\,ds=0$；所以内积恒等于它在初始时刻的值。这里 $A^*=\overline A^{\,T}$，实矩阵时就是 $A^T$。手稿旁注的 $(\det A)A^{-1}$ 在 $A$ 可逆时表示代数余子式组成的伴随矩阵，与本题的共轭转置含义不同。

## h04|pendulum,energy,portrait|P255 第2题|H03 H04

期中考后第4次作业，第 255 页第 2 题。对 $\dot x=-ax-b\sin y$、$\dot y=x$，其中 $a\ge0$、$b>0$，求奇点类型并画相图。沿用手稿的摆角 $y$ 和角速度 $x$。

### 解答

用 [[N25|单摆奇点分类]]，注意本题与原课堂例摆角、角速度记号互换。令两导数为零：$x=0$，$-ax-b\sin y=0$，因 $b>0$ 得 $\sin y=0$，解得 $(x,y)=(0,k\pi)$，$k\in\mathbb Z$。
$$Df(x,y)=\begin{pmatrix}-a&-b\cos y\\1&0\end{pmatrix}.$$
在任一奇点 $(0,k\pi)$ 附近令 $Y=y-k\pi$，则 $\sin y=(-1)^k\sin Y=(-1)^k(Y+O(Y^3))$。非线性余项为 $O(|Y|^3)=o(\|(x,Y)\|^2)$，符合 [[N24|Perron 定理的高阶余项条件]]。
（1）考虑 $(0,(2n+1)\pi)$。此处 $Df=\begin{pmatrix}-a&b\\1&0\end{pmatrix}$，特征方程为 $\begin{vmatrix}\lambda+a&-b\\-1&\lambda\end{vmatrix}=\lambda(\lambda+a)-b=0$。两根 $(-a\pm\sqrt{a^2+4b})/2$ 异号，由 [[N24|Perron 定理]] 均为鞍点。

（2）考虑 $(0,2m\pi)$。此处 $Df=\begin{pmatrix}-a&-b\\1&0\end{pmatrix}$，特征方程 $\begin{vmatrix}\lambda+a&b\\-1&\lambda\end{vmatrix}=\lambda^2+a\lambda+b=0$，特征根 $\lambda_{1,2}=(-a\pm\sqrt{a^2-4b})/2$。

① $a^2<4b$。若 $a>0$，共轭复根的实部为 $-a/2<0$，由 [[N24|Perron 定理]] 为稳定焦点。若 $a=0$，有纯虚根；由相轨线方程
$$\frac{dx}{dy}=-a-\frac{b\sin y}{x}$$
在 $a=0$、$x\ne0$ 时，$x\,dx=-b\sin y\,dy$；积分 $\int x\,dx=\int-b\sin y\,dy=b\cos y+C$，得
$$\frac12x^2-b\cos y=C.$$
若奇点 $(0,0)$ 是焦点，附近轨线 $(x(t),y(t))\to(0,0)$（$t\to+\infty$ 或 $-\infty$），代入首积分取极限应有 $C=-b$，但任取附近不同的初值 $(x_0,y_0)$，其常数 $\frac12x_0^2-b\cos y_0>-b$，矛盾。$-b<C<b$ 的等值线是围绕偶数倍 $\pi$ 的闭曲线，故为中心。

② $a^2>4b$ 时，$0<\sqrt{a^2-4b}<a$，所以两不同实根均小于零，由 [[N22|平面结点分类]] 与 [[N24|Perron 定理]] 为稳定结点。对局部平移 $Y=y-2m\pi$，两特征方向由 $x=\lambda_iY$ 给出。

③ $a^2=4b$ 时，$\lambda=-a/2<0$，且
$$Df-\lambda I=\begin{pmatrix}-a/2&-b\\1&a/2\end{pmatrix}.$$
由第二行 $x+(a/2)Y=0$，又 $b=a^2/4$，第一行自动满足。只有一个独立特征方向 $x=-(a/2)Y$，由 [[N23|重根不可对角化的结点]] 与 Perron 定理为退化稳定结点。

作相图沿用手稿：横轴 $y$、纵轴 $x$。由 $\dot y=x$，上半平面箭头向右，下半平面向左。$a=0$ 时 $C=b$ 为连接鞍点的分界轨线，$C>b$ 为连续转动轨线。有阻尼时，取 [[energy|首次积分与单调量]] 中的能量函数 $E=x^2/2-b\cos y$，沿原系统
$$\begin{aligned}\dot E&=x\dot x+b\sin y\,\dot y\\&=x(-ax-b\sin y)+b\sin y\,x=-ax^2.\end{aligned}$$
故非平凡闭轨上不可能保持能量不变（若 $x\equiv0$，由 $\dot x=0$ 得 $\sin y=0$，只剩奇点）。在 $y=k\pi$ 附近，特征方向为 $x=\lambda_i(y-k\pi)$，鞍点的一支入、一支出；偶数奇点欠阻尼时顺时针旋入，临界及过阻尼时不再无限盘旋。横轴上的非奇点满足 $\dot y=0,\dot x=-b\sin y$，据此核对穿越横轴的方向。

## h05|portrait|P255 第3题（1）|H04

期中考后第4次作业，第 255 页第 3 题（1）。求 $\dot x=-4x+y$、$\dot y=-3x$ 的奇点类型并画相图。

### 解答

令 $X=(x,y)^T$，$\dot X=AX$，$A=\begin{pmatrix}-4&1\\-3&0\end{pmatrix}$。
$$|\lambda I-A|=\begin{vmatrix}\lambda+4&-1\\3&\lambda\end{vmatrix}=\lambda^2+4\lambda+3=0.$$
因 $\det A=3\ne0$，唯一平衡点是原点。因式分解 $(\lambda+1)(\lambda+3)=0$，解得 $\lambda_1=-1,\lambda_2=-3$，由 [[N22|两负根的结点分类]] 原点为稳定结点。
对于 $\lambda_1=-1$，
$$A+I=\begin{pmatrix}-3&1\\-3&1\end{pmatrix},\quad \xi_1=\binom{1}{3},\quad y/x=3.$$
对于 $\lambda_2=-3$，
$$A+3I=\begin{pmatrix}-1&1\\-3&3\end{pmatrix},\quad \xi_2=\binom{1}{1},\quad y/x=1.$$
两条特征直线 $y=3x,y=x$ 上均向原点运动。一般轨线以较慢衰减的方向 $y=3x$ 为切线进入原点；由 $dy/dt=-3x$ 判断相图中箭头方向。

用 [[portrait|特征方向与通解]]，
$$\binom{x(t)}{y(t)}=C_1e^{-t}\binom13+C_2e^{-3t}\binom11.$$
若 $C_1\ne0$，则 $y/x=(3+C_2e^{-2t}/C_1)/(1+C_2e^{-2t}/C_1)\to3$（$t\to+\infty$）。若 $C_1=0$，则全轨在 $y=x$ 上。令 $u=(y-x)/2,v=(3x-y)/2$，即 $u=C_1e^{-t},v=C_2e^{-3t}$；非特征轨线满足 $v/u^3=C_2/C_1^3$。按正时间方向 $|u|,|v|$ 均减小，可连续绘出四个特征方向扇区内的轨线。

## h06|portrait|P255 第3题（2）|H05

期中考后第4次作业，第 255 页第 3 题（2）。求 $\dot x=4x+y$、$\dot y=-3x$ 的奇点类型并画相图。

### 解答

$$A=\begin{pmatrix}4&1\\-3&0\end{pmatrix},\quad|\lambda I-A|=\begin{vmatrix}\lambda-4&-1\\3&\lambda\end{vmatrix}=\lambda^2-4\lambda+3=0.$$
因 $\det A=3\ne0$，唯一平衡点是原点。特征方程为 $(\lambda-1)(\lambda-3)=0$，解得 $\lambda_1=1,\lambda_2=3$，由 [[N22|两正根的结点分类]] 为不稳定结点。
对于 $\lambda_1=1$，
$$A-I=\begin{pmatrix}3&1\\-3&-1\end{pmatrix},\quad\xi_1=\binom{1}{-3},\quad y/x=-3.$$
对于 $\lambda_2=3$，
$$A-3I=\begin{pmatrix}1&1\\-3&-3\end{pmatrix},\quad\xi_2=\binom{1}{-1},\quad y/x=-1.$$
作图时两条特征直线上的箭头均背离原点；一般轨线在 $t\to-\infty$ 时与 $y=-3x$ 相切，向前远离时转向 $y=-x$ 的方向。由 $dy/dt=-3x$ 判断左右半平面的箭头。

通解
$$\binom{x}{y}=C_1e^t\binom1{-3}+C_2e^{3t}\binom1{-1}.$$
若 $C_1\ne0$，$t\to-\infty$ 时 $y/x=(-3-C_2e^{2t}/C_1)/(1+C_2e^{2t}/C_1)\to-3$；若 $C_2\ne0$，$t\to+\infty$ 时斜率趋于 $-1$。若某一常数为零，轨线就位于另一条特征直线。用 $u=-(x+y)/2,v=(3x+y)/2$，得到 $u=C_1e^t,v=C_2e^{3t}$，非特征轨线满足 $v/u^3=C_2/C_1^3$；$|u|,|v|$ 随正时间增大。

## h07|portrait,polar|P255 第3题（3）|H05

期中考后第4次作业，第 255 页第 3 题（3）。求 $\dot x=-x-5+y$、$\dot y=-3x$ 的奇点类型并画相图。

### 解答

由 [[portrait|奇点平移]]，先令 $-x-5+y=0,-3x=0$，得 $(0,5)$。取 $X=x$、$Y=y-5$ 后有 $\dot X=-X+Y$、$\dot Y=-3X$。令 $A=\begin{pmatrix}-1&1\\-3&0\end{pmatrix}$，$|\lambda I-A|=\begin{vmatrix}\lambda+1&-1\\3&\lambda\end{vmatrix}=\lambda^2+\lambda+3=0$，根为 $(-1\pm i\sqrt{11})/2$，由 [[N21|焦点分类]] 得稳定焦点。

在奇点右侧 $X>0$ 时 $\dot Y<0$，轨线顺时针旋入 $(0,5)$。在化为标准旋转伸缩形的坐标中，半径按 $e^{-t/2}$ 衰减。原坐标中画出的是这个螺线经线性变换再向上平移的图形。

由 [[N43|共轭根的矩阵指数]]，令 $B=A+I/2$，$B^2=-(11/4)I$，因此
$$\binom{X}{Y}=e^{-t/2}\left[I\cos\frac{\sqrt{11}t}{2}+\frac{2B}{\sqrt{11}}\sin\frac{\sqrt{11}t}{2}\right]\binom{X_0}{Y_0}.$$
该通解可作为连续相轨的参数式；回到原坐标 $(x,y)=(X,Y+5)$。进一步，由 [[polar|角速度公式]]
$$\dot\theta=\frac{-3X^2+XY-Y^2}{X^2+Y^2}=-\frac{(Y-X/2)^2+11X^2/4}{X^2+Y^2}<0,$$
可核实整个非零轨线均顺时针。

## h08|portrait,polar|P255 第5题（3）|H06

期中考后第4次作业，第 255 页第 5 题（3）。求 $\dot x=y$、$\dot y=-2x-2y-5$ 的奇点类型并画相图。

### 解答

由 $y=0$、$-2x-5=0$ 得奇点 $(-5/2,0)$，令 $X=x+5/2$、$Y=y$，则

$$\dot X=Y,\qquad \dot Y=-2X-2Y.$$

$A=\begin{pmatrix}0&1\\-2&-2\end{pmatrix}$，$|\lambda I-A|=\begin{vmatrix}\lambda&-1\\2&\lambda+2\end{vmatrix}=\lambda^2+2\lambda+2=0$，根为 $-1\pm i$，由 [[N21|焦点分类]] 得该点是稳定焦点。在 $X>0$、$Y=0$ 处有 $\dot Y=-2X<0$，曲线顺时针旋入。还可取 $X=e^{-t}(c_1\cos t+c_2\sin t)$、$Y=\dot X$ 核对轨线，最后将横坐标减去 $5/2$。

用 [[N43|共轭实通解]]：由 $\dot X=Y$ 得 $\ddot X+2\dot X+2X=0$，故
$$\begin{aligned}X(t)&=e^{-t}(C_1\cos t+C_2\sin t),\\Y(t)&=e^{-t}[(C_2-C_1)\cos t-(C_1+C_2)\sin t].\end{aligned}$$
回代 $(x,y)=(X-5/2,Y)$。由 [[polar|极坐标公式]]
$$\dot\theta=-\frac{2X^2+2XY+Y^2}{X^2+Y^2}=-\frac{X^2+(X+Y)^2}{X^2+Y^2}<0,$$
所以图中各轨线以 $(-5/2,0)$ 为中心顺时针内旋。

## h09|exponential|P138 第1题（2）|H07

期中考后第1次作业，第 138 页第 1 题（2）。据手稿所列方程求通解：

$$x'=-5x-y,\qquad y'=2x-3y.$$

### 解答

$A=\begin{pmatrix}-5&-1\\2&-3\end{pmatrix}$，$|\lambda I-A|=\begin{vmatrix}\lambda+5&1\\-2&\lambda+3\end{vmatrix}=(\lambda+5)(\lambda+3)+2=\lambda^2+8\lambda+17$，两根是 $-4\pm i$。由 Cayley–Hamilton 定理 $A^2+8A+17I=0$，故 $(A+4I)^2=-I$。令 $J=A+4I$，$A=-4I+J$，得

$$J=\begin{pmatrix}-1&-1\\2&1\end{pmatrix},\qquad J^2=-I.$$

按 [[exponential|Cayley–Hamilton 矩阵指数公式]] 及 [[N43|幂级数展开]]，$-4I$ 与 $J$ 交换，故
$$\begin{aligned}e^{At}&=e^{-4t}e^{Jt}\\&=e^{-4t}\left[I+Jt+\frac{J^2t^2}{2!}+\frac{J^3t^3}{3!}+\cdots\right]\\&=e^{-4t}\left[I\left(1-\frac{t^2}{2!}+\cdots\right)+J\left(t-\frac{t^3}{3!}+\cdots\right)\right]\\&=e^{-4t}(I\cos t+J\sin t).\end{aligned}$$
因此实通解为

$$\binom{x}{y}=e^{-4t}\begin{pmatrix}\cos t-\sin t&-\sin t\\2\sin t&\cos t+\sin t\end{pmatrix}\binom{c_1}{c_2}.$$

此通解的展开式为 $x=e^{-4t}[C_1\cos t-(C_1+C_2)\sin t]$、$y=e^{-4t}[C_2\cos t+(2C_1+C_2)\sin t]$。验算时记 $R=I\cos t+J\sin t$，则 $R'=JR$，故 $(e^{-4t}R)'=Ae^{-4t}R$，且 $R(0)=I$。

## h10|exponential|P138 第1题（4）|H07

期中考后第1次作业，第 138 页第 1 题（4）。据手稿所列方程求通解：

$$x'=-x+y+z,\quad y'=x-y+z,\quad z'=x+y-z.$$

### 解答

令 $X=(x,y,z)^T$，
$$A=\begin{pmatrix}-1&1&1\\1&-1&1\\1&1&-1\end{pmatrix}.$$
按特征向量求解法，展开行列式得到 $|A-\lambda I|=-(\lambda+1)^3+3(\lambda+1)+2=-(\lambda-1)(\lambda+2)^2=0$，解得 $\lambda_1=1,\lambda_{2,3}=-2$。
对 $\lambda=-2$，由 $(A+2I)X=0$ 得 $x+y+z=0$，
$$\xi_2=\begin{pmatrix}-1\\1\\0\end{pmatrix},\qquad\xi_3=\begin{pmatrix}-1\\0\\1\end{pmatrix}.$$
因为 $A$ 是实对称矩阵，不同特征值对应的特征向量正交，所以对于 $\lambda_1=1$，取 $\xi_1=\xi_2\times\xi_3=(1,1,1)^T$。
故通解为
$$X=\sum_{i=1}^3 C_i e^{\lambda_i t}\xi_i=\begin{pmatrix} C_1e^t-(C_2+C_3)e^{-2t}\\ C_1e^t+C_2e^{-2t}\\ C_1e^t+C_3e^{-2t}\end{pmatrix},$$
其中 $C_1,C_2,C_3$ 为任意常数。

验算第三个方向：$A(1,1,1)^T=(1,1,1)^T$。另外
$$A(-1,1,0)^T=(2,-2,0)^T,\quad A(-1,0,1)^T=(2,0,-2)^T,$$
即 $A\xi_i=\lambda_i\xi_i$。三向量组成矩阵的行列式为 $3\ne0$，故三条解 $e^{\lambda_i t}\xi_i$ 线性无关。由 [[N09|基本解组与通解]]，它们的任意线性组合恰给出全部解。

## h11|jordan,exponential|P138 第1题（7）|H08

期中考后第1次作业，第 138 页第 1 题（7）。据手稿所列方程求通解：

$$x'=-x-y,\qquad y'=-y-z,\qquad z'=-z.$$

### 解答

令 $X=(x,y,z)^T$，沿用手稿 $A=-J$，其中 $J=\begin{pmatrix}1&1&0\\0&1&1\\0&0&1\end{pmatrix}$。写成 $J=I+N$，则 $N^3=0$、$N^2$ 仅右上角为 $1$。按照 [[exponential|矩阵指数幂级数]]，$I$ 与 $N$ 交换，
$$e^{At}=e^{-tI}e^{-tN}=e^{-t}\sum_{k=0}^\infty\frac{(-t)^kN^k}{k!}.$$
<!-- guide 幂零项使无穷级数截断 -->
由于 $N^k=0$（$k\ge3$），故
$$\begin{aligned}e^{At}&=e^{-t}(I-tN+t^2N^2/2),\\X(t)&=e^{-t}\begin{pmatrix}c_1-tc_2+t^2c_3/2\\c_2-tc_3\\c_3\end{pmatrix}.\end{aligned}$$

从末行反推也能看出二次项的来源：$(e^tz)'=0$，再积分 $(e^ty)'=-e^tz$ 和 $(e^tx)'=-e^ty$，每向上一行，最高次数增加一次。

逐行验证：$(e^tz)'=0$ 得 $z=C_3e^{-t}$；$(e^ty)'=-C_3$ 得 $y=e^{-t}(C_2-tC_3)$；$(e^tx)'=-(C_2-tC_3)$ 得 $x=e^{-t}(C_1-tC_2+t^2C_3/2)$，与矩阵指数一致。由于 $t=0$ 给出任意初值 $(C_1,C_2,C_3)$，故为全部解。

## h12|jordan,exponential|P138 第1题（8）|H08

期中考后第1次作业，第 138 页第 1 题（8）。据手稿所列方程求通解：

$$x'=2x+y+2z,\qquad y'=-x-2z,\qquad z'=z.$$

### 解答

令 $X=(x,y,z)^T$，
$$A=\begin{pmatrix}2&1&2\\-1&0&-2\\0&0&1\end{pmatrix},\qquad |\lambda I-A|=\begin{vmatrix}\lambda-2&-1&-2\\1&\lambda&2\\0&0&\lambda-1\end{vmatrix}=(\lambda-1)[\lambda(\lambda-2)+1]=(\lambda-1)^3=0.$$
解得 $\lambda_{1,2,3}=1$。解 $(I-A)X=0$ 得 $X=(-x_2-2x_3,x_2,x_3)^T$，故
$$\xi_1=\begin{pmatrix}-1\\1\\0\end{pmatrix},\quad\xi_2=\begin{pmatrix}-2\\0\\1\end{pmatrix}.$$
取 $\xi_1$ 扩展 Jordan 链。令
$$B=A-I=\begin{pmatrix}1&1&2\\-1&-1&-2\\0&0&0\end{pmatrix}.$$
用 [[N46|Jordan 链的构造]]。矩阵两非零行互为相反数，秩为 1；$\xi_1=(-1,1,0)^T$ 恰为第一列的相反向量，所以 $R(B,\xi_1)=R(B)=1$，方程 $B\eta=\xi_1$ 有解，即 $\eta_1+\eta_2+2\eta_3=-1$。取 $\eta_1=\eta_3=0,\eta_2=-1$，得 $\eta=(0,-1,0)^T$。
$$P=(\xi_1,\eta,\xi_2)=\begin{pmatrix}-1&0&-2\\1&-1&0\\0&0&1\end{pmatrix},\qquad J=\begin{pmatrix}1&1&0\\0&1&0\\0&0&1\end{pmatrix}.$$
核对 $B\xi_1=B\xi_2=0$、$B\eta=\xi_1$，所以 $A\xi_1=\xi_1,A\eta=\eta+\xi_1,A\xi_2=\xi_2$，逐列即 $AP=PJ$。$\det P=1\ne0$，因此与 $J$ 相似。写 $J=I+N$，这里 $N^2=0$，由 [[N41|Jordan 块]] 的指数计算，
$$e^{Jt}=e^t\begin{pmatrix}1&t&0\\0&1&0\\0&0&1\end{pmatrix}.$$
<!-- guide 先验链等式，再计算指数 -->
故通解为
$$X=e^{At}C=Pe^{Jt}\begin{pmatrix}C_1\\C_2\\C_3\end{pmatrix}=e^t\begin{pmatrix}-C_1-tC_2-2C_3\\C_1+tC_2-C_2\\C_3\end{pmatrix},$$
其中 $C_1,C_2,C_3$ 为任意常数（已将 $P^{-1}$ 吸收入常向量）。

## h13|exponential|P138 第1题（9）|H09

期中考后第1次作业，第 138 页第 1 题（9）。据手稿所列方程求实通解：

$$x'+y'=y+z,\quad y'+z'=z+x,\quad z'+x'=x+y.$$

### 解答

令 $u=x+y,v=y+z,w=z+x$，得 $u'=v,v'=w,w'=u$。记 $X=(u,v,w)^T$，则
$$A=\begin{pmatrix}0&1&0\\0&0&1\\1&0&0\end{pmatrix},\quad |\lambda I-A|=\lambda^3-1=(\lambda-1)(\lambda^2+\lambda+1)=0.$$
解得 $\lambda_1=1,\lambda_{2,3}=(-1\pm\sqrt3i)/2$。解 $(\lambda I-A)X=0$：第二、三分量由 $v=\lambda u,w=\lambda v=\lambda^2u$ 给出，末式 $u=\lambda w=\lambda^3u$ 与特征方程一致。取 $u=1$ 得特征向量 $(1,\lambda,\lambda^2)^T$。
记 $\theta=\sqrt3t/2$，$\lambda_2=e^{2\pi i/3}$，$\lambda_2^2=e^{-2\pi i/3}$，且 $e^{\lambda_2t}=e^{-t/2}(\cos\theta+i\sin\theta)$。按 [[N43|复指数与实正余弦形式]]，将共轭复解取实部和虚部，可把通解写为（$C_1,C_4,C_5$ 均为实常数）
$$\begin{pmatrix}u\\v\\w\end{pmatrix}=C_1e^t\begin{pmatrix}1\\1\\1\end{pmatrix}+C_4e^{-t/2}\begin{pmatrix}\cos\theta\\\cos(\theta+2\pi/3)\\\cos(\theta-2\pi/3)\end{pmatrix}+C_5e^{-t/2}\begin{pmatrix}\sin\theta\\\sin(\theta+2\pi/3)\\\sin(\theta-2\pi/3)\end{pmatrix}.$$
这是因为若 $e^{\lambda_2t}\xi_2=p+iq$，两个共轭项可合成 $2\operatorname{Re}[(a+ib)(p+iq)]=2(ap-bq)$，把常系数并入 $C_4,C_5$。
因 $1+e^{2\pi i/3}+e^{-2\pi i/3}=0$，三组正弦之和、余弦之和分别为零。故 $u+v+w=3C_1e^t$。令 $S=x+y+z=(u+v+w)/2=3C_1e^t/2$，由 $x=S-v,y=S-w,z=S-u$，故
$$\begin{aligned}x&=\frac{C_1}2e^t-C_4e^{-t/2}\cos(\theta+2\pi/3)-C_5e^{-t/2}\sin(\theta+2\pi/3),\\y&=\frac{C_1}2e^t-C_4e^{-t/2}\cos(\theta-2\pi/3)-C_5e^{-t/2}\sin(\theta-2\pi/3),\\z&=\frac{C_1}2e^t-C_4e^{-t/2}\cos\theta-C_5e^{-t/2}\sin\theta.\end{aligned}$$
代回 $x+y$：由 $x+y=(3C_1e^t)-v-w=u$；且 $y+z=2S-w-u=v,z+x=2S-u-v=w$，并且对任一固定相位 $\phi$，
$$\begin{aligned}\frac{d}{dt}[e^{-t/2}\cos(\theta+\phi)]&=e^{-t/2}\cos(\theta+\phi+2\pi/3),\\\frac{d}{dt}[e^{-t/2}\sin(\theta+\phi)]&=e^{-t/2}\sin(\theta+\phi+2\pi/3).\end{aligned}$$
应用到上述三个分量，得到 $u'=v,v'=w,w'=u$，故满足原方程。三维系统的系数矩阵具有三个相异特征值，实解组线性无关，所以所得实通解含三个任意常数。

## h14|exponential|P138 第2题|H10

期中考后第1次作业，第 138 页第 2 题。据手稿所列条件，设 $A,B$ 为 $n$ 阶常矩阵，$\det A\ne0$，求 $Ax'+Bx=0$ 的通解。

### 解答

由于 $|A|\ne0$，$A$ 可逆，原方程化为 $x'+A^{-1}Bx=0$。令 $M=-A^{-1}B$，得 $x'=Mx$。以 $C=x(0)$ 表示任意常向量，则

$$x(t)=\exp(-tA^{-1}B)C.$$

由 [[exponential|矩阵指数定义]]，
$$\begin{aligned}x'(t)&=(-A^{-1}B)e^{-tA^{-1}B}C=-A^{-1}Bx(t),\\Ax'(t)+Bx(t)&=-AA^{-1}Bx(t)+Bx(t)=0.\end{aligned}$$
且 $x(0)=C$，由 [[N05|线性初值问题解的存在唯一性]]，以上给出了全部解。复值解取 $C\in\mathbb C^n$，原矩阵为实矩阵且要求实值解时取 $C\in\mathbb R^n$。不需要 $B$ 可逆，也不要求 $A$ 和 $B$ 交换。

## h15|recurrence,jordan|P138 第3题|H10 H11

期中考后第1次作业，第 138 页第 3 题。讨论差分方程组 $x(t+1)=Ax(t)$ 的求解方法并写出通解，其中 $t=0,1,2,\ldots$，$A$ 为常方阵。

### 解答

依据 [[recurrence|矩阵递推]]，由原式 $x(1)=Ax(0)$，$x(2)=Ax(1)=A^2x(0)$，$x(3)=A^3x(0)$。每前进一步，当前向量左边多乘一个 $A$，故 $x(t)=A^t C$，其中 $C=x(0)$ 任意。$A^0=I$ 给出初值。若第 $k$ 步成立，则 $x(k+1)=A(A^k C)=A^{k+1}C$。归纳即证每个解都具有此形式。反过来令 $x(t)=A^tC$，则 $x(t+1)=A^{t+1}C=A(A^tC)=Ax(t)$，故确为原方程解。

计算时若 $A=PDP^{-1}$ 且 $D$ 对角，则 $A^t=PD^tP^{-1}$，只需对各个对角元取整数次幂。即使 $A$ 奇异，向前递推也仍有唯一解。

若 $A$ 不可对角化，按 [[N41|Jordan 标准形]] 写 $A=PJP^{-1}$，则 $A^t=PJ^tP^{-1}$。对每个 Jordan 块 $J_\lambda=\lambda I+N$，若 $N^m=0$，有
$$J_\lambda^t=\sum_{k=0}^{\min(t,m-1)}\binom tk\lambda^{t-k}N^k.$$
当 $\lambda=0$ 时，直接用 $J_0^t=N^t$，$t\ge m$ 即为零，不需要给负次幂定义。

## h16|scalar|课上作业：二阶线性方程初值问题|H12 N15

期中后第3次作业中的课上作业（[[N15|课堂原题]]、H12 解答，课堂重点）。已知 $(t-1)x''-tx'+p(t)x=0$ 有一组基本解 $t$ 与 $\varphi(t)$。（1）求 $p(t)$ 和 $\varphi(t)$（按二阶线性方程的连续系数条件，$p$ 连续）。（2）求解初值问题（CP）

$$(t-1)x''-tx'+p(t)x=e^t(t-1)^2,\qquad x(0)=x'(0)=0.$$

### 解答

（1）由基本解 $x_1=t$ 得 $x_1'=1,x_1''=0$，代入齐次方程：
$$(t-1)\cdot0-t\cdot1+p(t)t=t(p(t)-1)=0.$$
$t\ne0$ 时 $p(t)=1$；由连续性，在 $t=0$ 也有 $p(0)=1$。在 $t\ne1$ 时首一化，系数 $P(t)=-t/(t-1),Q(t)=1/(t-1)$。由 [[N15|刘维尔公式引申的降阶法]]，
$$e^{-\int P(t)dt}=e^{\int t/(t-1)dt}=e^{t+\ln|t-1|}=e^t|t-1|.$$
<!-- guide 先首一化，注意系数奇点 -->
在 $t<1$ 上取非零常数倍使其为 $(t-1)e^t$，对 $t\ne0$ 先计算

$$\varphi=t\int\frac{(t-1)e^t}{t^2}\,dt=t\int\left(\frac{e^t}{t}\right)'dt=e^t.$$

这个结果可跨过 $t=0$。代入 $x=e^t$，左边为 $e^t[(t-1)-t+1]=0$。两解的朗斯基行列式为 $W(t)=(t-1)e^t$，在含初始点的正规区间 $(-\infty,1)$ 上不为零，可取 $\varphi=e^t$。

（2）在含初值时刻的正规区间 $(-\infty,1)$，先将方程除以 $t-1$，右端变成 $g(t)=e^t(t-1)$。使用 [[N11|常数变易公式]] 和 [[scalar|二阶方程响应核]]，$W(s)=\begin{vmatrix}s&e^s\\1&e^s\end{vmatrix}=(s-1)e^s$。常数变易中用到的 $g(s)/W(s)$ 恰好等于 $1$。取积分下限为 $0$，使两个初值自动为零：

$$\begin{aligned}x(t)&=\int_0^t\frac{s e^t-t e^s}{W(s)}g(s)\,ds\\&=\int_0^t(s e^t-t e^s)\,ds\\&=\frac{t^2}{2}e^t-t(e^t-1).\end{aligned}$$

写出齐次通解的系数：$x(t)=C_1t+C_2e^t+\tfrac12t^2e^t-t(e^t-1)$。对应初值 $x(0)=C_2=0,x'(0)=C_1+C_2=0$，故 $C_1=C_2=0$。所得
$$\begin{aligned}x(t)&=e^t(t^2/2-t)+t,\\x'(t)&=e^t(t^2/2-1)+1,\\x''(t)&=e^t(t^2/2+t-1).\end{aligned}$$
代入未除以 $t-1$ 的原方程：
$$\begin{aligned}(t-1)x''-tx'+x&=e^t[(t-1)(t^2/2+t-1)-t(t^2/2-1)+t^2/2-t]\\&=e^t(t^2-2t+1)=e^t(t-1)^2.\end{aligned}$$
且两初值均为零，故在 $(-\infty,1)$ 上为唯一正规解。表达式在 $t=1$ 也满足原方程。普通存在唯一性定理不能跨过该奇点；若要求全实轴上二次连续可微的解，则仍可验证唯一性。在 $t>1$ 上，任意另一解与所给解的差为 $d(t)=At+Be^t$。它在 $t<1$ 为零，故由 $t=1$ 的连续匹配得 $d(1)=A+Be=0$，$d'(1)=A+Be=0$，而 $d''(1)=Be=0$。所以 $A=B=0$，没有其它 $C^2$ 延拓。对任意非奇点区间，全部可作第二基本解的 $\varphi$ 为 $a t+b e^t$，其中 $b\ne0$。

## h17|floquet,fundamental|P158 第8题|H11 H12 H13

期中考后第3次作业，第 158 页第 8 题。设 $A$ 连续且以 $\omega>0$ 为周期，$\Phi$ 是 $x'=A(t)x$ 的任一基本解矩阵。证明每个解都以 $\omega$ 为周期，当且仅当 $\Phi(\omega)=\Phi(0)$。

### 解答

必要性：设 $\Phi(t)=(\varphi_1(t),\ldots,\varphi_n(t))$，则各列均为解。若每个解以 $\omega$ 为周期，则 $\varphi_j(\omega)=\varphi_j(0)$（$j=1,\ldots,n$）。逐列拼接得到 $\Phi(\omega)=\Phi(0)$。

充分性：用 [[N05|同初值的唯一性]] 与 [[floquet|周期基本解矩阵]]。将整个矩阵平移一周期，令 $\Psi(t)=\Phi(t+\omega)$。由系数的周期性，

$$\Psi'(t)=A(t+\omega)\Phi(t+\omega)=A(t)\Psi(t).$$

又有 $\det\Psi(t)=\det\Phi(t+\omega)\ne0$，且 $\Psi(0)=\Phi(\omega)=\Phi(0)$。两矩阵逐列满足同一线性初值问题，由唯一性 $\Psi_j(t)=\varphi_j(t)$，所以 $\Psi(t)=\Phi(t)$。由 [[N09|基本解组的通解]]，任意解 $x(t)=\Phi(t)c$，故 $x(t+\omega)=\Phi(t+\omega)c=\Psi(t)c=\Phi(t)c=x(t)$。这里的 $\omega$ 无须是每个解的最小正周期。

## h18|scalar|P169 第2题|H13

期中考后第3次作业，第 169 页第 2 题。证明可用 $x=a(t)y$ 将 $x''+p(t)x'+q(t)x=0$ 化为 $y''+r(t)y=0$，求 $a$ 与 $r$。设 $p$ 连续可微、$q$ 连续。

### 解答

在 [[scalar|二阶线性方程的首一形式]] 中，按乘积求导，$x'=a'y+ay'$，$x''=a''y+a'y'+a'y'+ay''$。代入原式，
$$a''y+2a'y'+ay''+pa'y+pay'+qay=0,$$
合并同阶导数的系数，原式变为

$$ay''+(2a'+pa)y'+(a''+pa'+qa)y=0.$$

为了消去 $y\prime$ 项，须令 $2a\prime+pa=0$。$a$ 不能为零，否则代换不可逆；分离变量 $a\prime/a=-p/2$ 并积分得

$$a(t)=C\exp\left(-\frac12\int_{t_0}^t p(s)\,ds\right),\qquad C\ne0.$$

由 $a\prime/a=-p/2$，两边求导：$a\prime\prime/a-(a\prime/a)^2=-p\prime/2$，故 $a\prime\prime/a=-p\prime/2+p^2/4$。将原式除以 $a$ 后，零阶项系数为

$$r=q+p\frac{a'}a+\frac{a''}a=q-\frac12p'-\frac14p^2.$$

因此代换后为 $y''+(q-p'/2-p^2/4)y=0$。$a(t)\ne0$ 在整个所给区间成立，反代 $y=x/a$ 唯一，故该代换确实将方程等价化为所要求的形式。

## h19|scalar|P169 第8题|H13

期中考后第3次作业，第 169 页第 8 题。验证 $x_1(t)=\sin t/t$ 是 $x''+(2/t)x'+x=0$ 的解，并求全部解。

### 解答

（1）验证：对于 $x_1=\sin t/t$，
$$x_1'=\frac{\cos t}{t}-\frac{\sin t}{t^2},\qquad x_1''=-\frac{\sin t}{t}-\frac{2\cos t}{t^2}+\frac{2\sin t}{t^3}.$$
代入左边：
$$\begin{aligned}x_1''+\frac2t x_1'+x_1&=-\frac{\sin t}{t}-\frac{2\cos t}{t^2}+\frac{2\sin t}{t^3}+\frac{2\cos t}{t^2}-\frac{2\sin t}{t^3}+\frac{\sin t}{t}=0.\end{aligned}$$
故 $x_1$ 是原方程在 $t\ne0$ 时的解。

（2）原方程已经首一化，令 $p(t)=2/t$，由 [[N15|刘维尔公式引申的降阶法]]（$e^{-\int pdt}=e^{-2\ln|t|}=1/t^2$），在 $\sin t\ne0$ 的区间取
$$x_2=\frac{\sin t}{t}\int\frac{t^2}{\sin^2 t}e^{\int-2/t\,dt}\,dt=\frac{\sin t}{t}\int\frac{dt}{\sin^2t}=-\frac{\cos t}{t}.$$
改取 $x_2=\cos t/t$。求导：$x_2'=-\sin t/t-\cos t/t^2$，$x_2''=-\cos t/t+2\sin t/t^2+2\cos t/t^3$。代入，$x_2\prime\prime+2x_2\prime/t+x_2=-\cos t/t+2\sin t/t^2+2\cos t/t^3-2\sin t/t^2-2\cos t/t^3+\cos t/t=0$。按 [[N10|朗斯基行列式]]，
$$W=x_1x_2'-x_1'x_2=-\frac{\sin^2t+\cos^2t}{t^2}=-\frac1{t^2}\ne0.$$
所以原方程在任一不含零的区间内的通解
$$x(t)=C_1\frac{\sin t}{t}+C_2\frac{\cos t}{t}.$$
此表达式在所有 $t\ne0$ 处满足方程，正、负半轴可分别选常数。

## h20|cycle,polar,lyapunov|P264 第2题|H14 H15

期中考后第5次作业，第 264 页第 2 题。证明下列系统有唯一闭轨线 $x=\cos t$、$y=-\sin t$，且它是稳定极限环：

$$\dot x=y,\qquad \dot y=-x+y(1-x^2-y^2).$$

### 解答

先验证所给曲线：$x=\cos t,y=-\sin t$，则 $x'=-\sin t=y$，$x^2+y^2=1$，且 $y'=-\cos t=-x=-x+y(1-x^2-y^2)$。它是非恒定的周期解，周期 $2\pi$，顺时针经过单位圆。根据 [[polar|极坐标公式]]，令 $x=r\cos\theta$、$y=r\sin\theta$，由 $r\dot r=x\dot x+y\dot y$ 与 $r^2\dot\theta=x\dot y-y\dot x$，对 $r>0$ 得

$$\begin{aligned}r\dot r&=xy+y[-x+y(1-r^2)]=y^2(1-r^2),\\r^2\dot\theta&=x[-x+y(1-r^2)]-y^2=-r^2+xy(1-r^2).\end{aligned}$$
除以相应的 $r,r^2$ 得
$$\begin{aligned}\dot r&=r(1-r^2)\sin^2\theta,\\\dot\theta&=-1+(1-r^2)\sin\theta\cos\theta.\end{aligned}$$

设 $r(0)=r_0>0,\theta(0)=\theta_0$，取 $V=(r^2-1)^2$，沿系统 $\dot V=4r(r^2-1)\dot r=4r^2(r^2-1)(1-r^2)\sin^2\theta=-4y^2(r^2-1)^2=-4y^2V$。把它看作关于 $V$ 的一阶线性方程，乘积分因子 $e^{4\int_0^t y(\tau)^2d\tau}$ 后导数为零，解得

$$V(t)=(r_0^2-1)^2\exp\left(-4\int_0^t y(\tau)^2d\tau\right).$$
若 $0<r_0<1$，则 $V(t)>0$，由连续性 $r$ 不能穿过 $1$，且 $\dot r\ge0$，故 $r_0\le r(t)<1$；若 $r_0=1$，则 $V(t)=0$，$r(t)=1$，$\theta=\theta_0-t$；若 $r_0>1$，则 $r(t)>1$ 且 $\dot r\le0$，故 $1<r(t)\le r_0$。
先由 [[energy|单调函数限制闭轨]] 证明唯一性。在周期轨道上，单调不增的 $V$ 必为常数。若常数为正，就有 $y\equiv0$，再由 $\dot y=-x$ 得 $x\equiv0$，这只是平衡点。因此非平凡闭轨只能在 $V=0$ 上，即单位圆。

再按 [[cycle|极限圈的稳定性]] 证明稳定性。由径向方程，内侧半径不减，外侧半径不增，解的唯一性保证轨线不能穿越单位圆。因此到圆的距离 $|r-1|$ 不增，且初值满足 $1/2\le r_0^2\le3/2$ 时轨线一直留在这个紧圆环内，可以向前无限延拓。

最后证明吸引性。这里 $\dot V$ 能在 $y=0$ 处取零，需进一步排除轨线停在圆外的可能。由角速度式和 $|1-r^2|\le1/2$ 得 $3/4\le-\dot\theta\le5/4$。因此 $\theta(t)\to-\infty$，且

$$\begin{aligned}\int_0^t y(s)^2\,ds&\ge\frac12\int_0^t\sin^2\theta(s)\,ds\\&\ge\frac25\int_{\theta(t)}^{\theta(0)}\sin^2 u\,du\longrightarrow+\infty.\end{aligned}$$

<!-- guide 用角度换元证明积分发散 -->
最后一项也可按手稿直接计算为 $[\theta_0-\theta(t)]/5-[\sin(2\theta_0)-\sin(2\theta(t))]/10$，因 $\theta(t)\to-\infty$ 而趋于无穷。由 $V(t)=V(0)\exp(-4\int_0^t y(s)^2\,ds)$ 得 $r(t)\to1$。单位圆从两侧吸引邻近轨线，是渐近稳定的极限环。估计中限制的是 $r_0^2$，这样才有 $y^2\ge\sin^2\theta/2$。

## h21|dulac|P264 第4题（1）|H15

期中考后第5次作业，第 264 页第 4 题（1）。判断下列系统是否存在极限环：

$$\begin{cases}\dot x=x+y+\frac13x^3-xy^2,\\\dot y=-x+y+x^2y+\frac23y^3.\end{cases}$$

### 解答

将右端分别记作 $P,Q$。$P_x=1+x^2-y^2$，$Q_y=1+x^2+2y^2$，故

$$P_x+Q_y=2+2x^2+y^2>0.$$

整个平面单连通，向量场连续可微，散度严格为正，符合 [[N29|Bendixson 判别法]] 的条件。若有周期为 $T$ 的非平凡闭轨 $\Gamma$，其围成区域 $D$ 非空。沿轨线 $dx=Pdt,dy=Qdt$，故
$$\oint_\Gamma(Pdy-Qdx)=\int_0^T(PQ-QP)dt=0.$$
按闭轨的正向取向，格林公式给出
$$0=\iint_D(P_x+Q_y)dxdy=\iint_D(2+2x^2+y^2)dxdy>0,$$
矛盾。故没有闭轨，也没有极限环。

## h22|dulac|P264 第4题（2）|H15

期中考后第5次作业，第 264 页第 4 题（2）。判断下列系统是否存在极限环：

$$\begin{cases}\dot x=-2x+y-2xy^2,\\\dot y=y+x^3-x^2y.\end{cases}$$

### 解答

记两式右端为 $P,Q$。第一式对 $x$ 求偏导得 $-2-2y^2$，第二式对 $y$ 求偏导得 $1-x^2$，故

$$P_x+Q_y=-1-x^2-2y^2<0.$$

在整个单连通平面上取 Dulac 函数 $B=1$，散度严格为负，符合 [[N29|Bendixson–Dulac 判别法]] 的条件。若存在非平凡闭轨 $\Gamma$，其所围区域 $D$ 非空。沿轨线 $dx=Pdt,dy=Qdt$，故 $Pdy-Qdx=(PQ-QP)dt=0$。以正向为边界方向，由格林公式
$$0=\oint_\Gamma(Pdy-Qdx)=\iint_D(-1-x^2-2y^2)dxdy<0,$$
矛盾。因此不存在闭轨，更不存在极限环。
