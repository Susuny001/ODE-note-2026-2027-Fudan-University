## picard|gronwall,fundamental,flow|Picard 逐次逼近与全区间解|N04 N05 N06 N07 N16 N17

<!-- definition 初值问题的积分形式 -->
设 $\vec f(t,\vec x)$ 连续，则初值问题
$$(CP)\quad\begin{cases}\dfrac{d\vec x}{dt}=\vec f(t,\vec x),\\\vec x(t_0)=\vec x_0\end{cases}$$
等价于连续函数 $\vec x(t)$ 满足积分方程
$$\vec x(t)=\vec x_0+\int_{t_0}^t\vec f(s,\vec x(s))\,ds.$$
<!-- end -->

<!-- theorem 线性系统的存在唯一性 -->
设 $A(t)$ 是连续的 $n$ 阶方阵值函数，$\vec f(t)$ 是连续的 $n$ 维向量值函数，两者定义在 $I=(\alpha,\beta)$ 上。对每个 $t_0\in I$ 和每个 $\vec x_0\in\mathbb R^n$，线性初值问题
$$\begin{cases}\dfrac{d\vec x}{dt}=A(t)\vec x+\vec f(t),\\\vec x(t_0)=\vec x_0\end{cases}$$
在整个 $I$ 上存在唯一解。见 [[N05|线性方程组解的存在唯一性定理]]。
<!-- end -->

<!-- proof -->
（1）积分方程。由微分方程积分得
$$\begin{aligned}\vec x(t)-\vec x(t_0)&=\int_{t_0}^t\{A(s)\vec x(s)+\vec f(s)\}\,ds,\\\vec x(t)&=\vec x_0+\int_{t_0}^t\{A(s)\vec x(s)+\vec f(s)\}\,ds.\end{aligned}$$
反之，连续函数满足第二式时，取 $t=t_0$ 得初值；积分被积函数连续，两边求导即得 $\dot{\vec x}=A(t)\vec x+\vec f(t)$。

（2）逐次逼近。任取 $\alpha<a<t_0<b<\beta$，记 $M=\max_{[a,b]}\|A(t)\|,T=b-a$，采用相容的矩阵范数。定义
$$\vec x_0(t)\equiv\vec x_0,\quad\vec x_{k+1}(t)=\vec x_0+\int_{t_0}^t\{A(s)\vec x_k(s)+\vec f(s)\}\,ds.$$
因 $A,\vec f$ 连续且 $\vec x_0(t)$ 连续，逐次可知所有 $\vec x_k(t)$ 连续。记 $I_t=[\min(t,t_0),\max(t,t_0)]$。

（3）相邻差估计。先有
$$\begin{aligned}\|\vec x_1(t)-\vec x_0(t)\|&\le\int_{I_t}(\|A(s)\|\|\vec x_0\|+\|\vec f(s)\|)ds\\&\le MT\|\vec x_0\|+\int_a^b\|\vec f(s)\|ds=:N.\end{aligned}$$
再将两次迭代相减，外力项消去：
$$\begin{aligned}\|\vec x_2(t)-\vec x_1(t)\|&\le M\int_{I_t}\|\vec x_1(s)-\vec x_0(s)\|ds\le MN|t-t_0|,\\\|\vec x_3(t)-\vec x_2(t)\|&\le M^2N\int_{I_t}|s-t_0|ds=\frac{M^2N|t-t_0|^2}{2!}.\end{aligned}$$
假设 $\|\vec x_k(t)-\vec x_{k-1}(t)\|\le M^{k-1}N|t-t_0|^{k-1}/(k-1)!$，由递推定义：
$$\begin{aligned}\|\vec x_{k+1}(t)-\vec x_k(t)\|&\le M\int_{I_t}\|\vec x_k(s)-\vec x_{k-1}(s)\|ds\\&\le\frac{M^kN}{(k-1)!}\int_{I_t}|s-t_0|^{k-1}ds=\frac{M^kN|t-t_0|^k}{k!}.\end{aligned}$$
<!-- guide 保留积分变量，逐次获得阶乘分母 -->
由归纳法对全部 $k\ge0$ 成立（[[N06|逐次逼近的相邻差估计]]）。

（4）一致收敛与存在性。由
$$\sum_{k=0}^\infty\sup_{t\in[a,b]}\|\vec x_{k+1}(t)-\vec x_k(t)\|\le N\sum_{k=0}^\infty\frac{M^kT^k}{k!}=Ne^{MT}<\infty,$$
望远镜级数 $\vec x_0(t)+\sum_{k=0}^\infty(\vec x_{k+1}(t)-\vec x_k(t))$ 在 $[a,b]$ 上一致收敛，记极限为连续函数 $\vec x$。又
$$\left\|\int_{t_0}^t A(s)(\vec x_k(s)-\vec x(s))ds\right\|\le MT\max_{[a,b]}\|\vec x_k-\vec x\|\to0.$$
在迭代式两边取极限，得 $\vec x=\vec x_0+\int_{t_0}^t(A\vec x+\vec f)ds$。由（1），它满足原初值问题。

（5）唯一性。按 [[N07|唯一性证明]]，若 $\vec x(t),\vec x^*(t)$ 为同初值的两个解，则
$$\vec x(t)-\vec x^*(t)=\int_{t_0}^tA(s)(\vec x(s)-\vec x^*(s))ds.$$
记 $B=\max_{[a,b]}\|\vec x-\vec x^*\|$，得到
$$\begin{aligned}\|\vec x(t)-\vec x^*(t)\|&\le MB|t-t_0|,\\\|\vec x(t)-\vec x^*(t)\|&\le M^2B\int_{I_t}|s-t_0|ds=\frac{M^2B|t-t_0|^2}{2!},\\\|\vec x(t)-\vec x^*(t)\|&\le\frac{M^kB|t-t_0|^k}{k!}\quad(k=1,2,\ldots).\end{aligned}$$
末式由反复代入前一估计归纳得到，令 $k\to\infty$ 得 $\vec x(t)=\vec x^*(t)$。各包含 $t_0$ 的紧子区间上的解在公共区间一致，且这些区间覆盖 $I$，所以整个 $I$ 上的解存在且唯一。
<!-- end -->

<!-- remark -->
一般非线性初值问题只在连续性、Lipschitz 条件成立的矩形内保证局部解（[[N16|一般存在唯一性定理]]），不一定延拓到整个实轴。最大存在区间和定理保证的局部区间须区分（[[N17|解的延展]]）。
<!-- end -->

### 补充例题 逐次逼近
求 $x'=2x+t$，$x(0)=1$ 的前两次逼近，并说明可在整个实轴上拼接解。
<!-- proof -->
按 [[N05|Picard 迭代]]，取 $x_0(t)=1$，有
$$\begin{aligned}x_1(t)&=1+\int_0^t[2x_0(s)+s]ds=1+\int_0^t(2+s)ds=1+2t+\frac12t^2,\\x_2(t)&=1+\int_0^t[2x_1(s)+s]ds=1+\int_0^t(2+5s+s^2)ds=1+2t+\frac52t^2+\frac13t^3.\end{aligned}$$
因为 $A(t)=2,f(t)=t$ 在整个实轴连续，线性存在唯一性定理保证解在 $(-\infty,+\infty)$ 唯一存在。具体可在任意有限区间取 $M=2$，由上述阶乘估计得到一致收敛；区间交叠处由唯一性拼接。
<!-- end -->

## gronwall|picard,fundamental,stability|Gronwall 不等式|N04 N07 N08 N17

<!-- theorem Gronwall 积分不等式 -->
设 $\varphi,\psi,\beta$ 在 $[t_0,T]$ 上连续，$\psi\ge0$，$\alpha$ 为常数。若
$$\varphi(t)\le\alpha+\int_{t_0}^t[\psi(s)\varphi(s)+\beta(s)]\,ds,$$
则（[[N08|Gronwall 积分不等式]]）
$$\varphi(t)\le\alpha e^{\int_{t_0}^t\psi(s)ds}+\int_{t_0}^t e^{\int_s^t\psi(r)dr}\beta(s)ds.$$
<!-- end -->
<!-- proof -->
令 $\theta(t)=\alpha+\int_{t_0}^t[\psi(s)\varphi(s)+\beta(s)]ds$，则 $\theta(t_0)=\alpha,\varphi(t)\le\theta(t)$。
$$\dot\theta(t)=\psi(t)\varphi(t)+\beta(t)\le\psi(t)\theta(t)+\beta(t).$$
记 $P(t)=\int_{t_0}^t\psi(r)dr$，同乘积分因子 $e^{-P(t)}>0$，
$$\begin{aligned}\dot\theta-\psi\theta&\le\beta,\\\frac d{dt}[\theta(t)e^{-P(t)}]&\le\beta(t)e^{-P(t)},\\\theta(t)e^{-P(t)}-\alpha&\le\int_{t_0}^t\beta(s)e^{-P(s)}ds,\\\theta(t)&\le\alpha e^{P(t)}+\int_{t_0}^t e^{P(t)-P(s)}\beta(s)ds.\end{aligned}$$
<!-- guide 对可导的右端求导并乘积分因子 -->
因 $\varphi\le\theta$ 且 $P(t)-P(s)=\int_s^t\psi(r)dr$，结论成立。
<!-- end -->

### 补充例题 初值误差估计
设 $x'=\sin x$，两个初值相差 $0.01$，估计 $0\le t\le2$ 的误差。
<!-- proof -->
设解为 $x(t),y(t)$，由 [[N16|中值定理与 Lipschitz 条件]]，$|\sin x-\sin y|=|\cos\zeta|\,|x-y|\le|x-y|$。
$$\begin{aligned}|x(t)-y(t)|&=\left|x(0)-y(0)+\int_0^t[\sin x(s)-\sin y(s)]ds\right|\\&\le0.01+\int_0^t|x(s)-y(s)|ds.\end{aligned}$$
由 [[N08|Gronwall 不等式]]，取 $\varphi(t)=|x(t)-y(t)|,\alpha=0.01,\psi=1,\beta=0$，得
$$|x(t)-y(t)|\le0.01e^{\int_0^t1ds}=0.01e^t\le0.01e^2.$$
若初值相同，即 $\alpha=0$，则 $0\le|x(t)-y(t)|\le0$，故解唯一。
<!-- end -->

## fundamental|picard,gronwall,scalar,exponential,floquet|基本解矩阵与状态转移矩阵|N04 N08 N09 N10 N11 N12 N13

<!-- definition 基本解矩阵 -->
设 $\vec\varphi_1(t),\ldots,\vec\varphi_n(t)$ 是 $\dot{\vec x}=A(t)\vec x$ 的 $n$ 个解，以它们作列，记
$$\phi(t)=(\vec\varphi_1(t),\ldots,\vec\varphi_n(t)),\qquad\dot\phi(t)=A(t)\phi(t).$$
列解线性无关时称其为基本解方阵（[[N09|基本解组和基本解方阵]]），即 $\sum_{i=1}^n c_i\vec\varphi_i(t)\equiv\vec0$ 当且仅当所有 $c_i=0$。
<!-- end -->

<!-- proposition -->
解矩阵 $\phi(t)$ 是基本解方阵的充要条件是在任意某个 $s$ 上 $\det\phi(s)\ne0$。相应齐次方程的通解为 $\vec x(t)=\phi(t)\vec C$。
<!-- end -->
<!-- proof -->
先取同一时刻 $s$ 的标准基向量 $\vec e_1,\ldots,\vec e_n$ 为初值，由 [[N05|线性初值问题定理]] 得对应解 $\vec\varphi_i(t)$，因而 $\phi(s)=I$，基本解方阵确实存在。

若 $\det\phi(s)\ne0$，则任意初值 $\vec x_0$ 均可唯一写成 $\phi(s)\vec C$，其中 $\vec C=\phi(s)^{-1}\vec x_0$。并且
$$\frac d{dt}(\phi(t)\vec C)=A(t)\phi(t)\vec C,$$
故 $\phi(t)\vec C$ 与原解有相同初值，由 [[N05|唯一性定理]] 必为同一解。若某个 $s$ 有 $\det\phi(s)=0$，取 $\vec C\ne\vec0$ 且 $\phi(s)\vec C=\vec0$。$\phi(t)\vec C$ 与零解满足同一初值问题，故 $\phi(t)\vec C\equiv\vec0$，列解线性相关，矛盾。
<!-- end -->

<!-- theorem Liouville 公式 -->
记朗斯基行列式 $W(t)=\det\phi(t)$。由 [[N10|刘维尔公式]]
$$W(t)=W(t_0)\exp\left(\int_{t_0}^t\operatorname{tr}A(s)ds\right).$$
<!-- end -->
<!-- proof -->
记 $\phi(t)$ 的第 $i$ 行为 $R_i(t)$，由 $\dot\phi=A\phi$ 得 $R_i'=\sum_{j=1}^n a_{ij}R_j$。按行列式的多重线性对行求导，
$$\begin{aligned}\dot W(t)&=\sum_{i=1}^n\det(R_1,\ldots,R_i',\ldots,R_n)\\&=\sum_{i=1}^n\sum_{j=1}^na_{ij}\det(R_1,\ldots,R_j,\ldots,R_n)\\&=\sum_{i=1}^na_{ii}W=(\operatorname{tr}A)W.\end{aligned}$$
此处 $j\ne i$ 时出现重复行的行列式，故为零。乘积分因子 $e^{-\int_{t_0}^t\operatorname{tr}A(s)ds}$，得到
$$\frac d{dt}[W(t)e^{-\int_{t_0}^t\operatorname{tr}A(s)ds}]=0.$$
由初值 $W(t_0)$ 得所证公式。
<!-- end -->

<!-- definition 状态转移矩阵 -->
按 [[N12|状态转移矩阵]]，$U(t,s)=\phi(t)\phi^{-1}(s)$。
<!-- end -->
<!-- proposition 状态转移矩阵的性质 -->
$$U(t,t)=I,\quad U(t,s)U(s,p)=U(t,p),\quad U(t,s)^{-1}=U(s,t),\quad\frac{\partial U}{\partial t}=A(t)U(t,s).$$
<!-- end -->
<!-- proof -->
$$\begin{aligned}U(t,t)&=\phi(t)\phi^{-1}(t)=I,\\U(t,s)U(s,p)&=\phi(t)\phi^{-1}(s)\phi(s)\phi^{-1}(p)=U(t,p),\\U(t,s)U(s,t)&=U(t,t)=I,\\\frac{\partial U}{\partial t}&=\dot\phi(t)\phi^{-1}(s)=A(t)U(t,s).\end{aligned}$$
若另一基本解方阵为 $\psi(t)$，由上述通解结构存在非奇异常矩阵 $H$ 使 $\phi(t)=\psi(t)H$，所以
$$\phi(t)\phi^{-1}(s)=\psi(t)HH^{-1}\psi^{-1}(s)=\psi(t)\psi^{-1}(s),$$
即状态转移矩阵与基本解方阵的选取无关。
<!-- end -->

<!-- proposition 常数变易公式 -->
对 $\dot{\vec x}=A(t)\vec x+\vec f(t)$，初值 $\vec x(t_0)=\vec x_0$ 的解为
$$\vec x(t)=U(t,t_0)\vec x_0+\int_{t_0}^tU(t,s)\vec f(s)ds.$$
<!-- end -->
<!-- proof -->
采用 [[N11|常数变易法]]，设 $\vec x=\phi(t)\vec C(t)$，代入原方程得
$$\begin{aligned}A(t)\phi(t)\vec C(t)+\phi(t)\dot{\vec C}(t)&=A(t)\phi(t)\vec C(t)+\vec f(t),\\\dot{\vec C}(t)&=\phi^{-1}(t)\vec f(t),\\\vec C(t)&=\phi^{-1}(t_0)\vec x_0+\int_{t_0}^t\phi^{-1}(s)\vec f(s)ds.\end{aligned}$$
左乘 $\phi(t)$，并以 $U(t,s)=\phi(t)\phi^{-1}(s)$ 代换，得到所证。
<!-- end -->

### 补充例题 基本解矩阵与常数变易
求 $x'=x+1,y'=-y+e^t$，$(x(0),y(0))=(2,3)$。
<!-- proof -->
齐次基本解方阵和逆矩阵分别为
$$\phi(t)=\begin{pmatrix}e^t&0\\0&e^{-t}\end{pmatrix},\qquad \phi^{-1}(t)=\begin{pmatrix}e^{-t}&0\\0&e^t\end{pmatrix},\quad\phi(0)=I.$$
按 [[N11|常数变易公式]]，设 $\binom{x}{y}=\phi(t)\vec C(t)$，
$$\begin{aligned}\dot{\vec C}(t)&=\phi^{-1}(t)\binom{1}{e^t}=\binom{e^{-t}}{e^{2t}},\\\vec C(t)&=\binom23+\int_0^t\binom{e^{-s}}{e^{2s}}ds=\binom{3-e^{-t}}{(5+e^{2t})/2},\\\binom{x(t)}{y(t)}&=\phi(t)\vec C(t)=\binom{3e^t-1}{(5e^{-t}+e^t)/2}.\end{aligned}$$
检验：$x(0)=2,y(0)=3$，且 $x'=3e^t=x+1$，$y'=(-5e^{-t}+e^t)/2=-y+e^t$，满足方程及初值。
<!-- end -->

## scalar|fundamental,flow,energy|二阶线性方程的降阶与常数变易|N04 N14 N15

<!-- proposition 二阶线性方程的降阶表示 -->
在最高阶系数非零的区间首一化，得到 $\ddot x+p(t)\dot x+q(t)x=f(t)$，其中 $p,q,f$ 连续。按 [[N14|二阶方程改写为一阶方程组]]，令 $y=\dot x$，则
$$\frac{d\vec x}{dt}=\begin{pmatrix}0&1\\-q(t)&-p(t)\end{pmatrix}\vec x+\binom0{f(t)},\qquad\vec x=\binom xy.$$
齐次方程的基本解方阵为 $\phi(t)=\begin{pmatrix}x_1(t)&x_2(t)\\\dot x_1(t)&\dot x_2(t)\end{pmatrix}$，其中 $x_1,x_2$ 线性无关。
<!-- end -->

<!-- proposition 已知一个非零解求第二独立解 -->
在 $x_1(t)\ne0$ 的区间，齐次方程的第二独立解可取
$$x_2(t)=x_1(t)\int\frac{e^{-\int p(t)dt}}{x_1^2(t)}dt.$$
<!-- end -->
<!-- proof -->
由 [[N14|刘维尔公式]]，在选定非零常倍后，朗斯基行列式 $W=x_1\dot x_2-\dot x_1x_2=e^{-\int p(t)dt}$。所以
$$\begin{aligned}\frac d{dt}\left(\frac{x_2}{x_1}\right)&=\frac{x_1\dot x_2-\dot x_1x_2}{x_1^2}=\frac{e^{-\int p(t)dt}}{x_1^2},\\x_2&=Cx_1+x_1\int\frac{e^{-\int p(t)dt}}{x_1^2}dt.\end{aligned}$$
取 $C=0$。反向验证：设 $x_2=x_1v$，$v'=e^{-\int p(t)dt}/x_1^2$。在该区间求导可得
$$v''=\left(-p-2\frac{x_1'}{x_1}\right)v'.$$
又
$$\begin{aligned}x_2''+px_2'+qx_2&=v(x_1''+px_1'+qx_1)+(2x_1'+px_1)v'+x_1v''\\&=0+(2x_1'+px_1)v'+(-px_1-2x_1')v'=0.\end{aligned}$$
所得 $W=x_1^2v'=e^{-\int p(t)dt}\ne0$，所以 $x_1,x_2$ 线性无关。此即 [[N15|降阶法]]。
<!-- end -->

<!-- proposition 二阶线性方程的常数变易公式 -->
$$x(t)=C_1x_1(t)+C_2x_2(t)+\int_{t_0}^t\frac{x_1(s)x_2(t)-x_2(s)x_1(t)}{W(s)}f(s)ds.$$
<!-- end -->
<!-- proof -->
由 [[N14|响应核的矩阵推导]]，$\vec x(t)=\phi(t)\vec C+\int_{t_0}^t\phi(t)\phi^{-1}(s)\vec f(s)ds$。其中
$$\phi^{-1}(s)=\frac1{W(s)}\begin{pmatrix}\dot x_2(s)&-x_2(s)\\-\dot x_1(s)&x_1(s)\end{pmatrix},\quad \vec f(s)=\binom0{f(s)}.$$
计算被积项的第一分量：
$$\begin{aligned}[x_1(t),x_2(t)]\phi^{-1}(s)\vec f(s)&=\frac{[x_1(t),x_2(t)]}{W(s)}\binom{-x_2(s)f(s)}{x_1(s)f(s)}\\&=\frac{x_1(s)x_2(t)-x_2(s)x_1(t)}{W(s)}f(s).\end{aligned}$$
于是得到上述公式。若初值为零，则 $\vec C=\phi^{-1}(t_0)\vec0=\vec0$。
<!-- end -->

### 补充例题 已知特解与零初值
求 $x''-2x'+x=e^t$，$x(0)=x'(0)=0$，已知齐次解 $x_1=e^t$。
<!-- proof -->
已首一化，$p=-2$。应用 [[N15|降阶公式]]：
$$x_2=e^t\int\frac{e^{2t}}{e^{2t}}dt=te^t.$$
$W=\begin{vmatrix}e^t&te^t\\e^t&(1+t)e^t\end{vmatrix}=e^{2t}\ne0$。由 [[scalar|二阶常数变易公式]]，两初值为零时
$$\begin{aligned}x(t)&=\int_0^t\frac{e^s te^t-se^s e^t}{e^{2s}}e^sds=\int_0^t(t-s)e^tds\\&=e^t\left[ts-\frac12s^2\right]_0^t=\frac12t^2e^t.\end{aligned}$$
验证：$x'=e^t(t+t^2/2)$，$x''=e^t(1+2t+t^2/2)$，因此 $x''-2x'+x=e^t[1+2t+t^2/2-2t-t^2+t^2/2]=e^t$，并且 $x(0)=x'(0)=0$。
<!-- end -->

## jordan|exponential,stability,recurrence|Jordan 标准形与广义特征向量|N04 N41 N42 N45 N46 N47

<!-- definition Jordan 链 -->
固定特征值 $\lambda$，写 $B=A-\lambda I$。若 $P^{-1}AP=J$，则 $AP=PJ$。设一个上超对角线为 $1$ 的 Jordan 块的对应列为 $\vec\xi_1,\ldots,\vec\xi_k$，逐列相乘得到（[[N41|Jordan 链]]）
$$B\vec\xi_1=\vec0,\qquad B\vec\xi_2=\vec\xi_1,\quad\ldots,\quad B\vec\xi_k=\vec\xi_{k-1},\qquad\vec\xi_1\ne\vec0.$$
普通特征向量 $\vec\xi_1$ 能否再引出一列，取决于 $\vec\xi_1\in\operatorname{im}B$，等价于 $\operatorname{rank}(B\mid\vec\xi_1)=\operatorname{rank}B$。并非每一个非零特征向量均能扩展成所需长度的链。
<!-- end -->

<!-- proposition Jordan 链长度与核空间维数 -->
固定特征值 $\lambda$，记 $d_j=\dim\ker(A-\lambda I)^j$，$d_0=0$，则 $d_j-d_{j-1}$ 是该特征值对应的阶数至少为 $j$ 的 Jordan 块数。
<!-- end -->
<!-- proof -->
由 [[N42|核维数判别法]]，对阶数为 $m$ 的 Jordan 块，$B$ 限制为超对角线为 $1$ 的幂零块，$\dim\ker B^j=\min(j,m)$。故其对维数差的贡献为
$$\min(j,m)-\min(j-1,m)=\begin{cases}1,&m\ge j,\\0,&m<j.\end{cases}$$
对全部属于 $\lambda$ 的 Jordan 块求和即得结论；属于其他特征值的块上 $B$ 可逆，对核空间没有贡献。
<!-- end -->

### 补充例题 二级 Jordan 链
求 $A=\begin{pmatrix}2&2\\0&2\end{pmatrix}$ 的 Jordan 链及 $e^{At}$。
<!-- proof -->
$|\lambda I-A|=(\lambda-2)^2$，唯一特征根 $\lambda=2$。令
$$B=A-2I=\begin{pmatrix}0&2\\0&0\end{pmatrix},\quad B^2=0.$$
解 $B\vec\xi_1=0$ 得 $2\xi_{12}=0$，取 $\vec\xi_1=(1,0)^T$。按 [[N45|广义特征向量方程]] 解 $B\vec\xi_2=\vec\xi_1$，得 $2\xi_{22}=1$，取 $\vec\xi_2=(0,1/2)^T$。故
$$P=(\vec\xi_1,\vec\xi_2)=\begin{pmatrix}1&0\\0&1/2\end{pmatrix},\quad J=\begin{pmatrix}2&1\\0&2\end{pmatrix}.$$
核对 $AP=\begin{pmatrix}2&1\\0&1\end{pmatrix}=PJ$，$P^{-1}=\operatorname{diag}(1,2)$。令 $J=2I+N$，$N^2=0$，则
$$\begin{aligned}e^{Jt}&=e^{2t}(I+tN)=e^{2t}\begin{pmatrix}1&t\\0&1\end{pmatrix},\\e^{At}&=Pe^{Jt}P^{-1}=e^{2t}\begin{pmatrix}1&0\\0&1/2\end{pmatrix}\begin{pmatrix}1&t\\0&1\end{pmatrix}\begin{pmatrix}1&0\\0&2\end{pmatrix}=e^{2t}\begin{pmatrix}1&2t\\0&1\end{pmatrix}.\end{aligned}$$
特征空间一维，故必须包含 $te^{2t}$ 项。
<!-- end -->

## exponential|jordan,fundamental,portrait,stability,recurrence|矩阵指数与 Cayley–Hamilton 定理|N04 N13 N43 N44

<!-- definition 矩阵指数 -->
对常矩阵 $A$ 定义
$$e^{At}=\sum_{k=0}^{\infty}\frac{t^kA^k}{k!},\qquad U(t,s)=e^{A(t-s)}.$$
由级数逐项求导 $\frac d{dt}e^{At}=Ae^{At}$ 且 $e^{A\cdot0}=I$，故解为 $\vec x(t)=e^{A(t-t_0)}\vec x_0$（[[N13|常系数系统矩阵指数解]]）。
<!-- end -->

<!-- proposition 共轭复根的矩阵指数 -->
设二阶实矩阵有共轭根 $\alpha\pm i\beta$（$\beta\ne0$），令 $B=A-\alpha I$，则
$$e^{At}=e^{\alpha t}\left(I\cos\beta t+\frac{B}{\beta}\sin\beta t\right).$$
<!-- end -->
<!-- proof -->
特征多项式为 $(\lambda-\alpha)^2+\beta^2$。由 Cayley–Hamilton 定理，$B^2=-\beta^2 I$。令 $J=B/\beta$，则 $J^2=-I$。按 [[N43|矩阵指数的奇偶幂级数展开]]，由于 $\alpha I$ 与 $\beta J$ 交换，
$$\begin{aligned}e^{At}&=e^{\alpha tI}e^{\beta tJ}\\&=e^{\alpha t}\left[I+\beta tJ-\frac{(\beta t)^2}{2!}I-\frac{\beta^3t^3}{3!}J+\cdots\right]\\&=e^{\alpha t}\left(I\sum_{k=0}^\infty\frac{(-1)^k(\beta t)^{2k}}{(2k)!}+J\sum_{k=0}^\infty\frac{(-1)^k(\beta t)^{2k+1}}{(2k+1)!}\right)\\&=e^{\alpha t}(I\cos\beta t+J\sin\beta t).\end{aligned}$$
代入 $J=B/\beta$ 即得公式。
<!-- end -->

### 补充例题 共轭复根求实通解
求 $x'=x-2y,y'=2x+y$ 通解。
<!-- proof -->
记 $A=\begin{pmatrix}1&-2\\2&1\end{pmatrix}$。$|\lambda I-A|=(\lambda-1)^2+4$，其根为 $1\pm2i$。$B=A-I=\begin{pmatrix}0&-2\\2&0\end{pmatrix}$，$B^2=-4I$。用上述 [[exponential|共轭根矩阵指数公式]]，
$$\begin{aligned}e^{At}&=e^t\left(I\cos2t+\frac B2\sin2t\right)=e^t\begin{pmatrix}\cos2t&-\sin2t\\\sin2t&\cos2t\end{pmatrix},\\\binom{x(t)}{y(t)}&=e^{At}\binom{C_1}{C_2}=e^t\binom{C_1\cos2t-C_2\sin2t}{C_1\sin2t+C_2\cos2t}.\end{aligned}$$
在 $t=0$ 取任意 $C_1,C_2$ 即得到任意初值，由 [[N09|齐次方程的通解]]，这是全部解。
<!-- end -->

## floquet|fundamental,gronwall,recurrence|周期线性系统的基本解矩阵|H11 H12 H13

<!-- definition 单周期转移矩阵与 Floquet 乘子 -->
设 $\dot{\vec x}=A(t)\vec x$，$A(t+T)=A(t)$ 且连续，$T>0$。取 $\phi(t)=U(t,0)$、$M=U(T,0)$。称 $M$ 为单周期转移矩阵，其特征值为 Floquet 乘子。
<!-- end -->

<!-- proposition 周期基本解矩阵的单周期关系 -->
$A(t+\omega)=A(t)$ 时，若基本解方阵 $\phi(0)=I$，则 $\phi(t+\omega)=\phi(t)\phi(\omega)$。所有解均以 $\omega$ 为周期，当且仅当 $\phi(\omega)=I$（见 [[h17|P158 第8题]]）。
<!-- end -->
<!-- proof -->
令 $\psi(t)=\phi(t+\omega)$，则 $\dot\psi=A(t+\omega)\phi(t+\omega)=A(t)\psi(t)$，$\det\psi(t)\ne0$。同时令 $\chi(t)=\phi(t)\phi(\omega)$，则
$$\dot\chi(t)=\dot\phi(t)\phi(\omega)=A(t)\phi(t)\phi(\omega)=A(t)\chi(t).$$
由于 $\chi(0)=I\phi(\omega)=\psi(0)$，由 [[N05|解的唯一性]] 逐列比较即得 $\psi(t)=\chi(t)$。故
$$\phi(t+\omega)=\phi(t)\phi(\omega).$$
若 $\phi(\omega)=I$，则任意解 $\vec x=\phi(t)\vec C$ 满足 $\vec x(t+\omega)=\phi(t+\omega)\vec C=\phi(t)\vec C$。反之，若所有解均以 $\omega$ 为周期，逐列取 $\phi$ 的列解，有 $\phi(\omega)=\phi(0)=I$。
<!-- end -->

### 补充例题 周期系数
考察 $x'=(1+\cos t)x$ 与 $y'=\cos t\,y$ 的解是否均以 $2\pi$ 为周期。
<!-- proof -->
以初值 $x(0)=x_0$、$y(0)=y_0$，对于非零初值分离变量：
$$\begin{aligned}\ln|x/x_0|&=\int_0^t(1+\cos s)ds=t+\sin t,\quad x=x_0e^{t+\sin t},\\\ln|y/y_0|&=\int_0^t\cos s\,ds=\sin t,\quad y=y_0e^{\sin t}.\end{aligned}$$
初值为零时两表达式仍给零解。第一方程的基本解为 $e^{t+\sin t}$，在 $2\pi$ 处为 $e^{2\pi}\ne1$。因此 $x(t+2\pi)=e^{2\pi}x(t)$，并非所有解周期。第二方程 $y(t+2\pi)=y_0e^{\sin(t+2\pi)}=y(t)$，单周期乘子为 $1$，所有解均以 $2\pi$ 为周期。
<!-- end -->

## flow|picard,portrait,energy,pendulum,polar,cycle|平面自治系统的相轨线|N18 N19 N20

<!-- definition 积分曲线与相轨线 -->
对于系统 $\dot{\vec x}=\vec f(\vec x)$，积分曲线为 $\{(t,\vec x(t))\}$，其向状态空间的投影为相轨线，并以时间增加为正方向。状态空间维数为一称相线，维数为二称相平面（[[N18|积分曲线与相轨线]]）。平面系统 $\dot x=P(x,y),\dot y=Q(x,y)$ 在 $P\ne0$ 处的相轨线方程为 $dy/dx=Q/P$。
<!-- end -->

<!-- proposition 自治系统相轨线的唯一性 -->
在满足初值问题唯一性条件的自治系统中，任意不同两条相轨线不在有限时间相交；如相交，则两相轨重合。
<!-- end -->
<!-- proof -->
由 [[N19|自治系统时间平移不变性]]，若 $\vec y(t)$ 是解，则 $\vec y(t+\tau)$ 也是解：其导数为 $\vec f(\vec y(t+\tau))$。设 $\vec x(t_1)=\vec y(t_2)$，构造 $\tilde{\vec y}(t)=\vec y(t+t_2-t_1)$，则两解在 $t=t_1$ 有相同初值。由 [[N20|自治系统性质3]] 的唯一性论证，$\vec x(t)=\tilde{\vec y}(t)$。在最大存在区间内，其相轨线重合。
<!-- end -->

### 补充例题 相轨方程与方向
作 $\dot x=x,\dot y=-2y$ 的相轨线。
<!-- proof -->
令两导数为零，得唯一奇点 $(0,0)$。当 $x\ne0,y\ne0$ 时，消去时间：
$$\frac{dy}{dx}=-\frac{2y}{x}\quad\Longrightarrow\quad\frac{dy}{y}=-2\frac{dx}{x}\quad\Longrightarrow\quad\ln|y|=-2\ln|x|+C_0.$$
故轨线为 $x^2y=C$，其中 $C$ 的正负与 $y$ 一致。$x=0$ 及 $y=0$ 也分别是原系统的不变直线，且由 [[N20|自治系统性质4]]，非奇点不能在有限时间进入奇点。
$$x(t)=x_0e^t,\qquad y(t)=y_0e^{-2t}.$$
所以 $x>0$ 时向右，$x<0$ 时向左；$y>0$ 时向下，$y<0$ 时向上。$x=0$ 上轨线趋于原点，$y=0$ 上轨线远离原点；对其余轨线，$t\to+\infty$ 时 $|x|\to\infty,y\to0$，$t\to-\infty$ 时 $x\to0,|y|\to\infty$。特征根为 $1,-2$，由 [[N23|异号实根的分类]]，原点为鞍点。
<!-- end -->
