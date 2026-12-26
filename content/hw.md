## h01|picard|P145 第3题|H01

期中考后第2次作业，第 145 页第 3 题。设 $f(t,x)$ 在 $\alpha<t<\beta$、$x\in\mathbb R$ 上连续，且处处有 $|\partial f/\partial x|\le M$。证明对任意 $t_0\in(\alpha,\beta)$ 和 $x_0\in\mathbb R$，初值问题 $x'=f(t,x)$、$x(t_0)=x_0$ 在整个 $(\alpha,\beta)$ 上有唯一解。

### 解答

固定 $t$，对 $x$ 用中值定理，得到 $|f(t,u)-f(t,v)|\le M|u-v|$，其中 $u,v$ 可取任意实数。任取 $\alpha<a<t_0<b<\beta$，在 $[a,b]$ 上将初值问题写成积分方程
$$x(t)=x_0+\int_{t_0}^t f(s,x(s))\,ds.$$
取
$$x_0(t)\equiv x_0,\qquad x_{k+1}(t)=x_0+\int_{t_0}^t f(s,x_k(s))\,ds,\quad k=0,1,2,\ldots.$$
$f$ 连续且对所有实数 $x$ 有定义，所以各 $x_k$ 在 $[a,b]$ 上连续。由 Lipschitz 不等式，
$$|x_1(t)-x_0(t)|\le M|x_0|(b-a)+\int_a^b |f(s,0)|\,ds=:N.$$
假设 $|x_k(t)-x_{k-1}(t)|\le M^{k-1}N|t-t_0|^{k-1}/(k-1)!$，当 $k=1$ 时成立。记 $I_t=[\min(t,t_0),\max(t,t_0)]$，则
$$\begin{aligned}|x_{k+1}(t)-x_k(t)|&\le\int_{I_t}|f(s,x_k(s))-f(s,x_{k-1}(s))|\,ds\\&\le\frac{M^kN}{(k-1)!}\int_{I_t}|s-t_0|^{k-1}\,ds\\&=\frac{M^kN|t-t_0|^k}{k!}.\end{aligned}$$
归纳得上述估计。望远镜求和：
$$x_m(t)=x_0(t)+\sum_{k=1}^m(x_k(t)-x_{k-1}(t)).$$
各差的绝对值由可求和级数 $N\sum_{k=1}^\infty M^{k-1}(b-a)^{k-1}/(k-1)!=Ne^{M(b-a)}$ 控制，故 $x_m$ 一致收敛于连续函数 $x$。又
$$\left|\int_{t_0}^t[f(s,x_k(s))-f(s,x(s))]ds\right|\le M(b-a)\max_{a\le s\le b}|x_k(s)-x(s)|\to0.$$
在迭代式两边令 $k\to\infty$，即得积分方程，求导即证解存在。
唯一性：设 $x(t),y(t)$ 都满足原初值问题，记 $D=\max_{a\le t\le b}|x(t)-y(t)|$。则
$$|x(t)-y(t)|\le M\int_{I_t}|x(s)-y(s)|ds\le MD|t-t_0|.$$
反复代回得 $|x(t)-y(t)|\le M^kD|t-t_0|^k/k!\to0$。所以 $x=y$。任取上述闭区间，两解在交叠处相同，遂拼成整个 $(\alpha,\beta)$ 上的唯一解。

## h02|fundamental|P157 第2题|H02

期中考后第2次作业，第 157 页第 2 题。设 $\Phi$ 是 $x'=A(t)x$ 的基本解矩阵。证明 $n$ 阶矩阵函数 $X$ 是解矩阵当且仅当 $X(t)=\Phi(t)C$，其中 $C$ 为常矩阵。再给出 $X$ 成为基本解矩阵的条件。

### 解答

若 $X=\Phi C$，则 $X'=\Phi'C=A\Phi C=AX$。反过来（补全原手稿未单独证明的方向），若 $X'=AX$，因 $\Phi$ 可逆，可令 $C(t)=\Phi(t)^{-1}X(t)$。对 $X=\Phi C(t)$ 求导，得

$$AX=A\Phi C+\Phi C'=AX+\Phi C'.$$

左乘 $\Phi^{-1}$ 即得 $C'=0$，故 $C$ 为常矩阵。在这一步不需要假设 $X$ 或 $C$ 可逆。最后，$\det X=(\det\Phi)(\det C)$，故 $X$ 为基本解矩阵的充要条件是 $\det C\ne0$。

## h03|fundamental|P157 第5题|H02

期中考后第2次作业，第 157 页第 5 题。设 $\varphi' =A(t)\varphi$，$\psi'=-A^*(t)\psi$，其中星号表示共轭转置。证明两解的内积与时间无关。

### 解答

手稿采用转置计算；对于实矩阵，直接写成 $\varphi^T\psi$，其中 $A^*=A^T$。一般复数情形，内积应写成 $\varphi^*\psi$。由于 $t$ 为实数，共轭转置和求导可交换，乘积法则给出

$$\begin{aligned}(\varphi^*\psi)'&=(A\varphi)^*\psi-\varphi^*A^*\psi\\&=\varphi^*A^*\psi-\varphi^*A^*\psi=0.\end{aligned}$$

所以内积恒等于它在初始时刻的值。这里 $A^*=\overline A^{\,T}$，实矩阵时就是 $A^T$。手稿旁注的 $(\det A)A^{-1}$ 在 $A$ 可逆时表示代数余子式组成的伴随矩阵，与本题的共轭转置含义不同。

## h04|pendulum,energy,portrait|P255 第2题|H03 H04

期中考后第4次作业，第 255 页第 2 题。对 $\dot x=-ax-b\sin y$、$\dot y=x$，其中 $a\ge0$、$b>0$，求奇点类型并画相图。沿用手稿的摆角 $y$ 和角速度 $x$。

### 解答

令两导数为零，解得 $(x,y)=(0,k\pi)$，$k\in\mathbb Z$。
$$Df(x,y)=\begin{pmatrix}-a&-b\cos y\\1&0\end{pmatrix}.$$
（1）考虑 $(0,(2n+1)\pi)$。此处 $Df=\begin{pmatrix}-a&b\\1&0\end{pmatrix}$，特征方程 $\lambda^2+a\lambda-b=0$。两根 $(-a\pm\sqrt{a^2+4b})/2$ 异号，由 Perron 定理均为鞍点。

（2）考虑 $(0,2m\pi)$。此处 $Df=\begin{pmatrix}-a&-b\\1&0\end{pmatrix}$，特征根 $\lambda_{1,2}=(-a\pm\sqrt{a^2-4b})/2$。

① $a^2<4b$。若 $a>0$，共轭复根的实部为 $-a/2<0$，由 Perron 定理为稳定焦点。若 $a=0$，有纯虚根；由相轨线方程
$$\frac{dx}{dy}=-a-\frac{b\sin y}{x}$$
在 $a=0$ 时分离变量积分得
$$\frac12x^2-b\cos y=C.$$
若奇点 $(0,0)$ 是焦点，附近轨线 $(x(t),y(t))\to(0,0)$（$t\to+\infty$ 或 $-\infty$），代入首积分取极限应有 $C=-b$，但任取附近不同的初值 $(x_0,y_0)$，其常数 $\frac12x_0^2-b\cos y_0>-b$，矛盾。$-b<C<b$ 的等值线是围绕偶数倍 $\pi$ 的闭曲线，故为中心。

② $a^2>4b$，两个不同负实根，为稳定结点。③ $a^2=4b$，两个相等负实根，只有一个特征方向，为退化稳定结点。手稿此两处分界条件所写的 $a$ 应为 $a^2$。

作相图沿用手稿：横轴 $y$、纵轴 $x$。由 $\dot y=x$，上半平面箭头向右，下半平面向左。$a=0$ 时 $C=b$ 为连接鞍点的分界轨线，$C>b$ 为连续转动轨线。有阻尼时 $E=x^2/2-b\cos y$ 满足 $\dot E=-ax^2$；欠阻尼轨线绕入焦点，临界及过阻尼不再无限盘旋。

## h05|portrait|P255 第3题（1）|H04

期中考后第4次作业，第 255 页第 3 题（1）。求 $\dot x=-4x+y$、$\dot y=-3x$ 的奇点类型并画相图。

### 解答

令 $X=(x,y)^T$，$\dot X=AX$，$A=\begin{pmatrix}-4&1\\-3&0\end{pmatrix}$。
$$|\lambda I-A|=\begin{vmatrix}\lambda+4&-1\\3&\lambda\end{vmatrix}=\lambda^2+4\lambda+3=0.$$
解得 $\lambda_1=-1,\lambda_2=-3$，故原点为稳定结点。
对于 $\lambda_1=-1$，
$$A+I=\begin{pmatrix}-3&1\\-3&1\end{pmatrix},\quad \xi_1=\binom{1}{3},\quad y/x=3.$$
对于 $\lambda_2=-3$，
$$A+3I=\begin{pmatrix}-1&1\\-3&3\end{pmatrix},\quad \xi_2=\binom{1}{1},\quad y/x=1.$$
两条特征直线 $y=3x,y=x$ 上均向原点运动。一般轨线以较慢衰减的方向 $y=3x$ 为切线进入原点；由 $dy/dt=-3x$ 判断相图中箭头方向。

## h06|portrait|P255 第3题（2）|H05

期中考后第4次作业，第 255 页第 3 题（2）。求 $\dot x=4x+y$、$\dot y=-3x$ 的奇点类型并画相图。

### 解答

$$A=\begin{pmatrix}4&1\\-3&0\end{pmatrix},\quad\lambda^2-4\lambda+3=0.$$
解得 $\lambda_1=1,\lambda_2=3$，为不稳定结点。
对于 $\lambda_1=1$，
$$A-I=\begin{pmatrix}3&1\\-3&-1\end{pmatrix},\quad\xi_1=\binom{1}{-3},\quad y/x=-3.$$
对于 $\lambda_2=3$，
$$A-3I=\begin{pmatrix}1&1\\-3&-3\end{pmatrix},\quad\xi_2=\binom{1}{-1},\quad y/x=-1.$$
作图时两条特征直线上的箭头均背离原点；一般轨线在 $t\to-\infty$ 时与 $y=-3x$ 相切，向前远离时转向 $y=-x$ 的方向。由 $dy/dt=-3x$ 判断左右半平面的箭头。

## h07|portrait,polar|P255 第3题（3）|H05

期中考后第4次作业，第 255 页第 3 题（3）。求 $\dot x=-x-5+y$、$\dot y=-3x$ 的奇点类型并画相图。

### 解答

先令两导数为零，得 $(0,5)$。取 $X=x$、$Y=y-5$ 后有 $\dot X=-X+Y$、$\dot Y=-3X$。特征方程 $\lambda^2+\lambda+3=0$ 的根为 $(-1\pm i\sqrt{11})/2$，故是稳定焦点。

在奇点右侧 $X>0$ 时 $\dot Y<0$，轨线顺时针旋入 $(0,5)$。在化为标准旋转伸缩形的坐标中，半径按 $e^{-t/2}$ 衰减。原坐标中画出的是这个螺线经线性变换再向上平移的图形。

## h08|portrait,polar|P255 第5题（3）|H06

期中考后第4次作业，第 255 页第 5 题（3）。求 $\dot x=y$、$\dot y=-2x-2y-5$ 的奇点类型并画相图。

### 解答

由 $y=0$、$-2x-5=0$ 得奇点 $(-5/2,0)$，手稿在写回原坐标时漏了负号。令 $X=x+5/2$、$Y=y$，则

$$\dot X=Y,\qquad \dot Y=-2X-2Y.$$

特征方程 $\lambda^2+2\lambda+2=0$ 的根为 $-1\pm i$，所以该点是稳定焦点。在 $X>0$、$Y=0$ 处有 $\dot Y=-2X<0$，曲线顺时针旋入。还可取 $X=e^{-t}(c_1\cos t+c_2\sin t)$、$Y=\dot X$ 核对轨线，最后将横坐标减去 $5/2$。

## h09|exponential|P138 第1题（2）|H07

期中考后第1次作业，第 138 页第 1 题（2）。据手稿所列方程求通解：

$$x'=-5x-y,\qquad y'=2x-3y.$$

### 解答

系数矩阵 $A$ 的特征多项式为 $\lambda^2+8\lambda+17$，两根是 $-4\pm i$。由 Cayley–Hamilton 定理 $A^2+8A+17I=0$，故 $(A+4I)^2=-I$。令 $J=A+4I$，$A=-4I+J$，得

$$J=\begin{pmatrix}-1&-1\\2&1\end{pmatrix},\qquad J^2=-I.$$

将 $e^{Jt}$ 的幂级数按奇偶次分开，便得到实值的基本解矩阵，通解为

$$\binom{x}{y}=e^{-4t}\begin{pmatrix}\cos t-\sin t&-\sin t\\2\sin t&\cos t+\sin t\end{pmatrix}\binom{c_1}{c_2}.$$

此通解的展开式为 $x=e^{-4t}[C_1\cos t-(C_1+C_2)\sin t]$、$y=e^{-4t}[C_2\cos t+(2C_1+C_2)\sin t]$。验算时记 $R=I\cos t+J\sin t$，则 $R'=JR$，故 $(e^{-4t}R)'=Ae^{-4t}R$，且 $R(0)=I$。

## h10|exponential|P138 第1题（4）|H07

期中考后第1次作业，第 138 页第 1 题（4）。据手稿所列方程求通解：

$$x'=-x+y+z,\quad y'=x-y+z,\quad z'=x+y-z.$$

### 解答

令 $X=(x,y,z)^T$，
$$A=\begin{pmatrix}-1&1&1\\1&-1&1\\1&1&-1\end{pmatrix}.$$
由 $|A-\lambda I|=-(\lambda+1)^3+3(\lambda+1)+2=-(\lambda-1)(\lambda+2)^2=0$，解得 $\lambda_1=1,\lambda_{2,3}=-2$。
对 $\lambda=-2$，由 $(A+2I)X=0$ 得 $x+y+z=0$，
$$\xi_2=\begin{pmatrix}-1\\1\\0\end{pmatrix},\qquad\xi_3=\begin{pmatrix}-1\\0\\1\end{pmatrix}.$$
因为 $A$ 是实对称矩阵，不同特征值对应的特征向量正交，所以对于 $\lambda_1=1$，取 $\xi_1=\xi_2\times\xi_3=(1,1,1)^T$。
故通解为
$$X=\sum_{i=1}^3 C_i e^{\lambda_i t}\xi_i=\begin{pmatrix} C_1e^t-(C_2+C_3)e^{-2t}\\ C_1e^t+C_2e^{-2t}\\ C_1e^t+C_3e^{-2t}\end{pmatrix},$$
其中 $C_1,C_2,C_3$ 为任意常数。

## h11|jordan,exponential|P138 第1题（7）|H08

期中考后第1次作业，第 138 页第 1 题（7）。据手稿所列方程求通解：

$$x'=-x-y,\qquad y'=-y-z,\qquad z'=-z.$$

### 解答

令 $X=(x,y,z)^T$，沿用手稿 $A=-J$，其中 $J=\begin{pmatrix}1&1&0\\0&1&1\\0&0&1\end{pmatrix}$。写成 $J=I+N$，则 $N^3=0$、$N^2$ 仅右上角为 $1$。因此

$$\begin{aligned}e^{At}&=e^{-t}(I-tN+t^2N^2/2),\\X(t)&=e^{-t}\begin{pmatrix}c_1-tc_2+t^2c_3/2\\c_2-tc_3\\c_3\end{pmatrix}.\end{aligned}$$

从末行反推也能看出二次项的来源：$(e^tz)'=0$，再积分 $(e^ty)'=-e^tz$ 和 $(e^tx)'=-e^ty$，每向上一行，最高次数增加一次。

## h12|jordan,exponential|P138 第1题（8）|H08

期中考后第1次作业，第 138 页第 1 题（8）。据手稿所列方程求通解：

$$x'=2x+y+2z,\qquad y'=-x-2z,\qquad z'=z.$$

### 解答

令 $X=(x,y,z)^T$，
$$A=\begin{pmatrix}2&1&2\\-1&0&-2\\0&0&1\end{pmatrix},\qquad |\lambda I-A|=(\lambda-1)^3=0.$$
解得 $\lambda_{1,2,3}=1$。解 $(I-A)X=0$ 得 $X=(-x_2-2x_3,x_2,x_3)^T$，故
$$\xi_1=\begin{pmatrix}-1\\1\\0\end{pmatrix},\quad\xi_2=\begin{pmatrix}-2\\0\\1\end{pmatrix}.$$
取 $\xi_1$ 扩展 Jordan 链。令
$$B=A-I=\begin{pmatrix}1&1&2\\-1&-1&-2\\0&0&0\end{pmatrix}.$$
原手稿的秩写为 $2$，应为 $R(B,\xi_1)=R(B)=1$。解 $B\eta=\xi_1$，即 $\eta_1+\eta_2+2\eta_3=-1$。保留原特征向量可取 $\eta=(0,-1,0)^T$（原稿取 $(0,1,0)^T$，符号须改）。
$$P=(\xi_1,\eta,\xi_2)=\begin{pmatrix}-1&0&-2\\1&-1&0\\0&0&1\end{pmatrix},\qquad J=\begin{pmatrix}1&1&0\\0&1&0\\0&0&1\end{pmatrix}.$$
由 $AP=PJ$，通解为
$$X=e^{At}C=Pe^{Jt}\begin{pmatrix}C_1\\C_2\\C_3\end{pmatrix}=e^t\begin{pmatrix}-C_1-tC_2-2C_3\\C_1+tC_2-C_2\\C_3\end{pmatrix},$$
其中 $C_1,C_2,C_3$ 为任意常数（已将 $P^{-1}$ 吸收入常向量）。

## h13|exponential|P138 第1题（9）|H09

期中考后第1次作业，第 138 页第 1 题（9）。据手稿所列方程求实通解：

$$x'+y'=y+z,\quad y'+z'=z+x,\quad z'+x'=x+y.$$

### 解答

令 $u=x+y,v=y+z,w=z+x$，得 $u'=v,v'=w,w'=u$。记 $X=(u,v,w)^T$，则
$$A=\begin{pmatrix}0&1&0\\0&0&1\\1&0&0\end{pmatrix},\quad |\lambda I-A|=\lambda^3-1=(\lambda-1)(\lambda^2+\lambda+1)=0.$$
解得 $\lambda_1=1,\lambda_{2,3}=(-1\pm\sqrt3i)/2$。解 $(\lambda I-A)X=0$ 得特征向量 $(1,\lambda,\lambda^2)^T$。
记 $\theta=\sqrt3t/2$，将共轭复解取实部和虚部，可把通解写为（$C_1,C_4,C_5$ 均为实常数）
$$\begin{pmatrix}u\\v\\w\end{pmatrix}=C_1e^t\begin{pmatrix}1\\1\\1\end{pmatrix}+C_4e^{-t/2}\begin{pmatrix}\cos\theta\\\cos(\theta+2\pi/3)\\\cos(\theta-2\pi/3)\end{pmatrix}+C_5e^{-t/2}\begin{pmatrix}\sin\theta\\\sin(\theta+2\pi/3)\\\sin(\theta-2\pi/3)\end{pmatrix}.$$
这是因为若 $e^{\lambda_2t}\xi_2=p+iq$，两个共轭项可合成 $2\operatorname{Re}[(a+ib)(p+iq)]=2(ap-bq)$，把常系数并入 $C_4,C_5$。
由 $x+y+z=(u+v+w)/2=3C_1e^t/2$，故
$$\begin{aligned}x&=\frac{C_1}2e^t-C_4e^{-t/2}\cos(\theta+2\pi/3)-C_5e^{-t/2}\sin(\theta+2\pi/3),\\y&=\frac{C_1}2e^t-C_4e^{-t/2}\cos(\theta-2\pi/3)-C_5e^{-t/2}\sin(\theta-2\pi/3),\\z&=\frac{C_1}2e^t-C_4e^{-t/2}\cos\theta-C_5e^{-t/2}\sin\theta.\end{aligned}$$
最后一行是按手稿 $x=S-v,y=S-w,z=S-u$ 更正相位次序所得。

## h14|exponential|P138 第2题|H10

期中考后第1次作业，第 138 页第 2 题。据手稿所列条件，设 $A,B$ 为 $n$ 阶常矩阵，$\det A\ne0$，求 $Ax'+Bx=0$ 的通解。

### 解答

由于 $|A|\ne0$，$A$ 可逆，原方程化为 $x'+A^{-1}Bx=0$。令 $M=-A^{-1}B$，得 $x'=Mx$。以 $C=x(0)$ 表示任意常向量，则

$$x(t)=\exp(-tA^{-1}B)C.$$

求导后左乘 $A$ 即得 $Ax'=-Bx$。复值解取 $C\in\mathbb C^n$，原矩阵为实矩阵且要求实值解时取 $C\in\mathbb R^n$。不需要 $B$ 可逆，也不要求 $A$ 和 $B$ 交换。

## h15|recurrence,jordan|P138 第3题|H10 H11

期中考后第1次作业，第 138 页第 3 题。讨论差分方程组 $x(t+1)=Ax(t)$ 的求解方法并写出通解，其中 $t=0,1,2,\ldots$，$A$ 为常方阵。

### 解答

每前进一步，当前向量左边多乘一个 $A$，故 $x(t)=A^t C$，其中 $C=x(0)$ 任意。$A^0=I$ 给出初值。若第 $k$ 步成立，则 $x(k+1)=A(A^k C)=A^{k+1}C$。归纳即证每个解都具有此形式。反过来该表达式逐步满足递推式。

计算时若 $A=PDP^{-1}$ 且 $D$ 对角，则 $A^t=PD^tP^{-1}$，只需对各个对角元取整数次幂。即使 $A$ 奇异，向前递推也仍有唯一解。

## h16|scalar|课上作业：二阶线性方程初值问题|H12 N15

期中后第3次作业中的课上作业（N15 题面、H12 解答，课堂重点）。已知 $(t-1)x''-tx'+p(t)x=0$ 有一组基本解 $t$ 与 $\varphi(t)$。（1）求 $p(t)$ 和 $\varphi(t)$（按二阶线性方程的连续系数条件，$p$ 连续）。（2）求解初值问题（CP）

$$(t-1)x''-tx'+p(t)x=e^t(t-1)^2,\qquad x(0)=x'(0)=0.$$

### 解答

代入 $x=t$ 得 $t(p(t)-1)=0$，由连续性知 $p\equiv1$。手稿先在 $t<0$ 或 $0<t<1$ 上降阶，取积分因子中的常数倍使 $W=(t-1)e^t$，得到

$$\varphi=t\int\frac{(t-1)e^t}{t^2}\,dt=t\int\left(\frac{e^t}{t}\right)'dt=e^t.$$

这个结果可跨过 $t=0$。代入 $x=e^t$，左边为 $e^t[(t-1)-t+1]=0$。两解的朗斯基行列式为 $W(t)=(t-1)e^t$，在含初始点的正规区间 $(-\infty,1)$ 上不为零，可取 $\varphi=e^t$。

先将方程除以 $t-1$，右端变成 $g(t)=e^t(t-1)$。常数变易中用到的 $g(s)/W(s)$ 恰好等于 $1$。取积分下限为 $0$，使两个初值自动为零：

$$\begin{aligned}x(t)&=\int_0^t\frac{s e^t-t e^s}{W(s)}g(s)\,ds\\&=\int_0^t(s e^t-t e^s)\,ds\\&=\frac{t^2}{2}e^t-t(e^t-1).\end{aligned}$$

所得表达式本身光滑，代回未除以 $t-1$ 的原方程，在 $t=1$ 也成立。用标准形的存在唯一性定理时则必须避开这个奇点。

## h17|floquet,fundamental|P158 第8题|H11 H12 H13

期中考后第3次作业，第 158 页第 8 题。设 $A$ 连续且以 $\omega>0$ 为周期，$\Phi$ 是 $x'=A(t)x$ 的任一基本解矩阵。证明每个解都以 $\omega$ 为周期，当且仅当 $\Phi(\omega)=\Phi(0)$。

### 解答

若每个解都以 $\omega$ 为周期，取 $\Phi$ 的每一列作为解，立即得到 $\Phi(\omega)=\Phi(0)$。

反过来，用手稿批注中的同初值思路。将整个矩阵平移一周期，令 $\Psi(t)=\Phi(t+\omega)$。由系数的周期性，

$$\Psi'(t)=A(t+\omega)\Phi(t+\omega)=A(t)\Psi(t).$$

又有 $\Psi(0)=\Phi(\omega)=\Phi(0)$。逐列应用初值问题的唯一性，得 $\Psi(t)=\Phi(t)$。任意解都可写成 $\Phi(t)c$，故 $x(t+\omega)=x(t)$。这里的 $\omega$ 无须是每个解的最小正周期。

## h18|scalar|P169 第2题|H13

期中考后第3次作业，第 169 页第 2 题。证明可用 $x=a(t)y$ 将 $x''+p(t)x'+q(t)x=0$ 化为 $y''+r(t)y=0$，求 $a$ 与 $r$。设 $p$ 连续可微、$q$ 连续。

### 解答

展开 $x'=a'y+ay'$ 和 $x''=a''y+2a'y'+ay''$，原式变为

$$ay''+(2a'+pa)y'+(a''+pa'+qa)y=0.$$

令 $2a'+pa=0$，取非零解

$$a(t)=C\exp\left(-\frac12\int_{t_0}^t p(s)\,ds\right),\qquad C\ne0.$$

由 $a'/a=-p/2$，得 $a''/a=-p'/2+p^2/4$。将原式除以 $a$ 后，零阶项系数为

$$r=q+p\frac{a'}a+\frac{a''}a=q-\frac12p'-\frac14p^2.$$

## h19|scalar|P169 第8题|H13

期中考后第3次作业，第 169 页第 8 题。验证 $x_1(t)=\sin t/t$ 是 $x''+(2/t)x'+x=0$ 的解，并求全部解。

### 解答

（1）验证：对于 $x_1=\sin t/t$，
$$x_1'=\frac{\cos t}{t}-\frac{\sin t}{t^2},\qquad x_1''=-\frac{\sin t}{t}-\frac{2\cos t}{t^2}+\frac{2\sin t}{t^3}.$$
代入 $x_1''+(2/t)x_1'+x_1$，各项抵消为零。

（2）原方程已经首一化，令 $p(t)=2/t$，由刘维尔公式引申结论，在 $\sin t\ne0$ 的区间取
$$x_2=\frac{\sin t}{t}\int\frac{t^2}{\sin^2 t}e^{\int-2/t\,dt}\,dt=\frac{\sin t}{t}\int\frac{dt}{\sin^2t}=-\frac{\cos t}{t}.$$
改取 $x_2=\cos t/t$。两解的 Wronski 行列式为 $-1/t^2\ne0$（$t\ne0$），所以原方程通解
$$x(t)=C_1\frac{\sin t}{t}+C_2\frac{\cos t}{t}.$$
此表达式在所有 $t\ne0$ 处满足方程，正、负半轴可分别选常数。

## h20|cycle,polar,lyapunov|P264 第2题|H14 H15

期中考后第5次作业，第 264 页第 2 题。证明下列系统有唯一闭轨线 $x=\cos t$、$y=-\sin t$，且它是稳定极限环：

$$\dot x=y,\qquad \dot y=-x+y(1-x^2-y^2).$$

### 解答

直接代入得周期为 $2\pi$ 的顺时针圆周运动。令 $x=r\cos\theta$、$y=r\sin\theta$，由 $r\dot r=x\dot x+y\dot y$ 与 $r^2\dot\theta=x\dot y-y\dot x$，对 $r>0$ 得

$$\begin{aligned}\dot r&=r(1-r^2)\sin^2\theta,\\\dot\theta&=-1+(1-r^2)\sin\theta\cos\theta.\end{aligned}$$

设 $r(0)=r_0>0,\theta(0)=\theta_0$，取 $V=(r^2-1)^2$，则 $\dot V=-4y^2V$，解得

$$V(t)=(r_0^2-1)^2\exp\left(-4\int_0^t y(\tau)^2d\tau\right).$$
若 $0<r_0<1$，则 $V(t)>0$，由连续性 $r$ 不能穿过 $1$，且 $\dot r\ge0$，故 $r_0\le r(t)<1$；若 $r_0=1$，则 $V(t)=0$，$r(t)=1$，$\theta=\theta_0-t$；若 $r_0>1$，则 $r(t)>1$ 且 $\dot r\le0$，故 $1<r(t)\le r_0$。
先证唯一性。在周期轨道上，单调不增的 $V$ 必为常数。若常数为正，就有 $y\equiv0$，再由 $\dot y=-x$ 得 $x\equiv0$，这只是平衡点。因此非平凡闭轨只能在 $V=0$ 上，即单位圆。

再证稳定性。由径向方程，内侧半径不减，外侧半径不增，解的唯一性保证轨线不能穿越单位圆。因此到圆的距离 $|r-1|$ 不增，且初值满足 $1/2\le r_0^2\le3/2$ 时轨线一直留在这个紧圆环内，可以向前无限延拓。

最后证明吸引性。这里 $\dot V$ 能在 $y=0$ 处取零，需进一步排除轨线停在圆外的可能。由角速度式和 $|1-r^2|\le1/2$ 得 $3/4\le-\dot\theta\le5/4$。因此 $\theta(t)\to-\infty$，且

$$\begin{aligned}\int_0^t y(s)^2\,ds&\ge\frac12\int_0^t\sin^2\theta(s)\,ds\\&\ge\frac25\int_{\theta(t)}^{\theta(0)}\sin^2 u\,du\longrightarrow+\infty.\end{aligned}$$

最后一项也可按手稿直接计算为 $[\theta_0-\theta(t)]/5-[\sin(2\theta_0)-\sin(2\theta(t))]/10$，因 $\theta(t)\to-\infty$ 而趋于无穷。由 $V(t)=V(0)\exp(-4\int_0^t y(s)^2\,ds)$ 得 $r(t)\to1$。单位圆从两侧吸引邻近轨线，是渐近稳定的极限环。估计中限制的是 $r_0^2$，这样才有 $y^2\ge\sin^2\theta/2$。

## h21|dulac|P264 第4题（1）|H15

期中考后第5次作业，第 264 页第 4 题（1）。判断下列系统是否存在极限环：

$$\begin{cases}\dot x=x+y+\frac13x^3-xy^2,\\\dot y=-x+y+x^2y+\frac23y^3.\end{cases}$$

### 解答

将右端分别记作 $P,Q$。$P_x=1+x^2-y^2$，$Q_y=1+x^2+2y^2$，故

$$P_x+Q_y=2+2x^2+y^2>0.$$

整个平面单连通，向量场连续可微，散度严格为正。若有闭轨，它围成的区域上散度积分为正，但边界处向量场始终沿切向，外向通量为零，与格林公式矛盾。故没有闭轨，也没有极限环。

## h22|dulac|P264 第4题（2）|H15

期中考后第5次作业，第 264 页第 4 题（2）。判断下列系统是否存在极限环：

$$\begin{cases}\dot x=-2x+y-2xy^2,\\\dot y=y+x^3-x^2y.\end{cases}$$

### 解答

记两式右端为 $P,Q$。第一式对 $x$ 求偏导得 $-2-2y^2$，第二式对 $y$ 求偏导得 $1-x^2$，故

$$P_x+Q_y=-1-x^2-2y^2<0.$$

在整个平面上取 Dulac 函数 $B=1$，散度严格为负。由 Bendixson 判据排除所有非平凡闭轨，故无极限环。
