## picard|gronwall,fundamental,flow|Picard 逐次逼近与全区间解|N04 N05 N06 N07 N16 N17

<!-- definition 初值问题的积分形式 -->
给定速度场 $f(t,x)$ 和起点 $(t_0,x_0)$，求一条满足 $x'=f(t,x)$、$x(t_0)=x_0$ 的曲线。先把瞬时速度累加成位移，就能构造整条曲线。若 $f$ 连续，所求的曲线恰为满足下式的连续函数。

$$x(t)=x_0+\int_{t_0}^t f(s,x(s))\,ds.$$
<!-- end -->

<!-- theorem 线性系统的存在唯一性 -->
设 $A(t)$ 为连续的 $n$ 阶矩阵，$g(t)$ 为连续向量，两者定义在 $I=(\alpha,\beta)$ 上。对每个 $t_0\in I$ 和每个 $x_0\in\mathbb R^n$，方程 $x'=A(t)x+g(t)$ 在整个 $I$ 上有唯一满足初值的解。采用向量范数及相容的矩阵范数。
<!-- end -->

<!-- proof -->
任选包含 $t_0$ 的紧区间 $[a,b]\subset I$，置 $M=\max_{[a,b]}\|A\|$、$T=b-a$。每次迭代仍是连续函数。先估计第一次改变量，再把相邻两次迭代相减，外力项消去。记 $D_k(t)=\|x^{[k+1]}(t)-x^{[k]}(t)\|$，则

$$\begin{aligned}D_0(t)&\le MT\|x_0\|+\int_a^b\|g(s)\|\,ds=:N,\\ D_{k+1}(t)&\le M\left|\int_{t_0}^t D_k(s)\,ds\right|,\\ D_k(t)&\le N\frac{M^k|t-t_0|^k}{k!}.\end{aligned}$$

最后一行由归纳得到。若在积分前就用 $T$ 替换 $|s-t_0|$，只能得到几何级数，区间稍长就无法据此证明收敛。保留变量直到积分完成，便有 $\sum_{k\ge0}\sup D_k\le Ne^{MT}$。把相邻差累加可知 $x^{[k]}$ 一致收敛到连续函数 $x$。积分中的误差不超过 $MT\sup\|x^{[k]}-x\|$，故可取极限，$x$ 满足积分方程。

若 $x,y$ 有相同初值，取 $B=\max_{[a,b]}\|x-y\|$，将差的积分不等式反复代入 $k$ 次，得 $\|x(t)-y(t)\|\le B(MT)^k/k!$。令 $k\to\infty$ 得唯一性。任意两段解在重叠处一致，紧区间又可取到覆盖整个 $I$，结论成立。
<!-- end -->

补充方法：将初值问题 $x'=f(t,x),x(t_0)=x_0$ 写成积分方程。取常函数 $x_0(t)=x_0$，迭代 $x_{k+1}(t)=x_0+\int_{t_0}^t f(s,x_k(s))ds$。若 $f$ 对 $x$ 满足 Lipschitz 条件，逐次估计相邻项之差，由阶乘分母得到一致收敛。唯一性也可反复代入同一估计。

### 补充例题 逐次逼近

求 $x'=2x+t$，$x(0)=1$ 的前两次逼近，并说明可在整个实轴上拼接解。
<!-- proof -->
$x_0=1$，$x_1=1+2t+t^2/2$，$x_2=1+2t+(5/2)t^2+t^3/3$。由于 $|f(t,u)-f(t,v)|=2|u-v|$，任意有限区间上的 Picard 差值可由指数级数控制。各区间的解由唯一性一致，故可延拓到整个实轴。
<!-- end -->

## gronwall|picard,fundamental,stability|Gronwall 不等式|N04 N07 N08 N17

<!-- theorem Gronwall 积分不等式 -->
设 $\varphi,\psi,\beta$ 在 $[t_0,T]$ 上连续，$\psi\ge0$，$\alpha$ 为常数。若

$$\varphi(t)\le\alpha+\int_{t_0}^t[\psi(s)\varphi(s)+\beta(s)]\,ds=:\theta(t),$$

记 $P(t)=\int_{t_0}^t\psi(r)\,dr$，则
$$\varphi(t)\le\alpha e^{P(t)}+\int_{t_0}^t e^{P(t)-P(s)}\beta(s)\,ds.$$
<!-- end -->
<!-- proof -->
$\theta(t_0)=\alpha$，且 $\theta'=\psi\varphi+\beta\le\psi\theta+\beta$。关键是对可导的右端求导，$\varphi$ 自身只需连续。记 $P(t)=\int_{t_0}^t\psi(r)\,dr$，得 $(e^{-P}\theta)'\le e^{-P}\beta$。积分再乘回正数 $e^{P(t)}$，得到

$$\varphi(t)\le\alpha e^{P(t)}+\int_{t_0}^t e^{P(t)-P(s)}\beta(s)\,ds.$$
<!-- end -->

### 补充例题 初值误差估计
设 $x'=\sin x$，两个初值相差 $0.01$，估计 $0\le t\le2$ 的误差。
<!-- proof -->
$|\sin x-\sin y|\le|x-y|$，故 $|x(t)-y(t)|\le0.01+\int_0^t|x(s)-y(s)|ds\le0.01e^t\le0.01e^2$。初值误差为零时也得到唯一性。
<!-- end -->

## fundamental|picard,gronwall,scalar,exponential,floquet|基本解矩阵与状态转移矩阵|N04 N08 N09 N10 N11 N12 N13

<!-- definition 基本解矩阵 -->
以 $n$ 个齐次解作列，记 $\Phi=(\varphi_1,\ldots,\varphi_n)$，则 $\Phi'=A\Phi$。若在某个 $s$ 有 $\det\Phi(s)\ne0$，任意初值 $x_s$ 都能唯一写成 $\Phi(s)c$。由唯一性，解就是 $\Phi(t)c$。这时称 $\Phi$ 为基本解矩阵。反之，若某时刻矩阵奇异，就有非零常向量 $c$ 使 $\Phi(s)c=0$，于是 $\Phi(t)c$ 恒为零，列解线性相关。
<!-- end -->

<!-- theorem Liouville 公式 -->
记朗斯基行列式 $W(t)=\det\Phi(t)$。Liouville 公式为
$$W(t)=W(s)\exp\left(\int_s^t\operatorname{tr}A(r)\,dr\right).$$
<!-- end -->
<!-- proof -->
由行列式多重线性，求导相当于每次只求一行的导数再求和。设第 $i$ 行为 $R_i$，则 $R_i'=\sum_j a_{ij}R_j$。当 $j\ne i$ 时出现两行相同的行列式，故只留下 $a_{ii}W$。于是 $W'=(\operatorname{tr} A)W$，积分得 Liouville 公式

$$W(t)=W(s)\exp\left(\int_s^t\operatorname{tr}A(r)\,dr\right).$$
<!-- end -->

补充方法：从初值 $x(t_0)=x_0$ 得 $C=\Phi(t_0)^{-1}x_0$。非齐次方程 $x'=Ax+b$ 置 $x=\Phi C(t)$，由乘积求导得 $C'=\Phi^{-1}b$。

### 补充例题 基本解矩阵与常数变易
求 $x'=x+1,y'=-y+e^t$，$(x(0),y(0))=(2,3)$。
<!-- proof -->
齐次基本解矩阵为 $\Phi=\operatorname{diag}(e^t,e^{-t})$，且 $\Phi(0)=I$。$C'(t)=(e^{-t},e^{2t})^T$，故 $C=(3-e^{-t},(5+e^{2t})/2)^T$，所以 $x=3e^t-1,y=(5e^{-t}+e^t)/2$，代入初值成立。
<!-- end -->

## scalar|fundamental,flow,energy|二阶线性方程的降阶与常数变易|N04 N14 N15

<!-- proposition 二阶线性方程的降阶表示 -->
先选定最高阶系数不为零的区间，把方程两边同时除以它，得到 $x''+p(t)x'+q(t)x=f(t)$。设 $p,q,f$ 连续，取状态 $X=(x,x')^T$，则

$$X'=\begin{pmatrix}0&1\\-q&-p\end{pmatrix}X+\binom{0}{f}.$$
<!-- end -->

补充方法：在 $x''+p(t)x'+q(t)x=0$ 已知非零特解 $x_1$ 的区间，第二独立解可由刘维尔公式得到：
$$x_2=x_1\int\frac{e^{-\int p(t)dt}}{x_1^2}\,dt.$$
非齐次项 $f(t)$ 必须是首一化后的右端，零初值特解为
$$x(t)=\int_{t_0}^t\frac{x_1(s)x_2(t)-x_2(s)x_1(t)}{W(s)}f(s)ds.$$

### 补充例题 已知特解与零初值
求 $x''-2x'+x=e^t$，$x(0)=x'(0)=0$，已知齐次解 $x_1=e^t$。
<!-- proof -->
$p=-2$，故 $x_2=e^t\int1dt=te^t$，$W=e^{2t}$。代入核公式得 $x=\int_0^t(t-s)e^t ds=t^2e^t/2$，直接求导可核对两初值和方程。
<!-- end -->

## jordan|exponential,stability,recurrence|Jordan 标准形与广义特征向量|N04 N41 N42 N45 N46 N47

<!-- definition Jordan 链 -->
矩阵 $A$ 有重特征值时，先问这个特征值提供了多少个线性无关的特征向量。固定 $\lambda$，写 $B=A-\lambda I$。若要 $P^{-1}AP=J$，更好用的等式是 $AP=PJ$。把一个上超对角线为 $1$ 的 Jordan 块对应的列写成 $v_1,\ldots,v_k$，逐列相乘得到

$$Bv_1=0,\qquad Bv_2=v_1,\quad\ldots,\quad Bv_k=v_{k-1}.$$

所以 $v_1\ne0$ 是普通特征向量。要再接一列，它还必须落在 $B$ 的像空间中。等价的检验是 $\operatorname{rank}(B\mid v_1)=\operatorname{rank}B$。从任意一组特征向量中随手选一个，未必能接出所需长度。
<!-- end -->

### 补充例题 二级 Jordan 链
求 $A=\begin{pmatrix}2&2\\0&2\end{pmatrix}$ 的 Jordan 链及 $e^{At}$。
<!-- proof -->
取 $\xi=(1,0)^T$，$B=A-2I$。由 $B\eta=\xi$ 取 $\eta=(0,1/2)^T$，因 $B^2=0$，$e^{At}=e^{2t}(I+tB)=e^{2t}\begin{pmatrix}1&2t\\0&1\end{pmatrix}$。特征值重根而特征空间只有一维，必须保留 $t$ 项。
<!-- end -->

## exponential|jordan,fundamental,portrait,stability,recurrence|矩阵指数与 Cayley–Hamilton 定理|N04 N13 N43 N44

<!-- definition 矩阵指数 -->
常矩阵系统 $x'=Ax$ 的状态转移矩阵只依赖时间差。定义

$$e^{At}=\sum_{k=0}^{\infty}\frac{t^k A^k}{k!},\qquad U(t,s)=e^{A(t-s)}.$$
<!-- end -->

<!-- proposition 共轭复根的矩阵指数 -->
若二阶实矩阵有共轭根 $\alpha\pm i\beta$，令 $B=A-\alpha I$。由 Cayley–Hamilton 定理有 $B^2=-\beta^2 I$，因此
$$e^{At}=e^{\alpha t}\left(I\cos\beta t+\frac{B}{\beta}\sin\beta t\right).$$
此式无需复特征向量。
<!-- end -->

### 补充例题 共轭复根求实通解
求 $x'=x-2y,y'=2x+y$ 通解。
<!-- proof -->
$A=I+B$，$B=\begin{pmatrix}0&-2\\2&0\end{pmatrix}$，$B^2=-4I$。故
$$X(t)=e^t\begin{pmatrix}\cos2t&-\sin2t\\\sin2t&\cos2t\end{pmatrix}C.$$
代入 $t=0$ 得任意初值 $C$，实旋转和指数增长分离。
<!-- end -->

## floquet|fundamental,gronwall,recurrence|周期线性系统的基本解矩阵|H11 H12 H13

<!-- definition 单周期转移矩阵与 Floquet 乘子 -->
设 $x'=A(t)x$，$A(t+T)=A(t)$ 且连续，$T>0$。若在每个周期的同一相位拍一张照片，就能把连续演化变成离散迭代。取 $X(t)=U(t,0)$、$M=X(T)$，称 $M$ 为单周期转移矩阵。它的特征值称为 Floquet 乘子。
<!-- end -->

<!-- proposition 周期基本解矩阵的单周期关系 -->
$A(t+\omega)=A(t)$ 时，若 $\Phi(0)=I$，由唯一性知 $\Phi(t+\omega)=\Phi(t)\Phi(\omega)$。所有解均以 $\omega$ 为周期，当且仅当 $\Phi(\omega)=I$；不能只由系数周期性推断解周期。
<!-- end -->

### 补充例题 周期系数
考察 $x'=(1+\cos t)x$ 与 $y'=\cos t\,y$ 的解是否均以 $2\pi$ 为周期。
<!-- proof -->
$x=x_0e^{t+\sin t}$，单周期乘子 $e^{2\pi}\ne1$；$y=y_0e^{\sin t}$，单周期乘子 $1$，每个解均以 $2\pi$ 为周期。
<!-- end -->

## flow|picard,portrait,energy,pendulum,polar,cycle|平面自治系统的相轨线|N18 N19 N20

<!-- definition 积分曲线与相轨线 -->
积分曲线把时刻也记下来，写作 $(t,x(t))$。把它投影到状态空间，沿时间增加的方向标上箭头，就得到相轨线。状态维数为一时用相线，维数为二时用相平面。轨线的几何形状能说明它经过哪里，走得快慢还要看速度场。
<!-- end -->

补充方法：$\dot x=P(x,y),\dot y=Q(x,y)$ 的相轨在 $P\ne0$ 处满足 $dy/dx=Q/P$，时间箭头仍由原方程决定。解唯一时不同相轨不能相交；闭轨具有周期性。

### 补充例题 相轨方程与方向
作 $\dot x=x,\dot y=-2y$ 的相轨线。
<!-- proof -->
$x\ne0$ 时 $dy/dx=-2y/x$，积分得 $x^2y=C$。坐标轴各自也是不变轨线；$x>0$ 时向右，$x<0$ 时向左，$y$ 的绝对值随时间下降。原点是鞍点。相图中的每条双曲型轨道均由原方程方向连续画出。
<!-- end -->
