## recurrence|jordan,logistic,exponential,floquet|二阶线性差分方程|补充讲解

<!-- proposition 二阶递推的矩阵表示 -->
给出 $x_0,x_1$，用 $x_{n+2}=a x_{n+1}+b x_n$ 生成往后的序列。每个初值对唯一确定一条轨道。把相邻两项打包后，递推就变成矩阵乘法：

$$u_n=\binom{x_{n+1}}{x_n},\qquad u_{n+1}=\begin{pmatrix}a&b\\1&0\end{pmatrix}u_n.$$

一步变换的特征方程是 $q(r)=r^2-ar-b=0$。直接把 $x_n=r^n$ 代入也得到同一方程。以下按实系数、实初值讨论。
<!-- end -->

方法：令 $x_n=r^n$ 代入 $x_{n+2}=ax_{n+1}+bx_n$，得特征方程 $r^2-ar-b=0$。相异根对应 $r_1^n,r_2^n$；非零重根对应 $r^n,nr^n$；共轭根 $\rho e^{\pm i\theta}$ 可写成 $\rho^n(C_1\cos n\theta+C_2\sin n\theta)$。若重根为零，直接看递推式。

### 补充例题 非零重根与零重根
求 $x_{n+2}-6x_{n+1}+9x_n=0$、$x_{n+2}=0$ 的通项。
<!-- proof -->
第一式特征方程 $(r-3)^2=0$，故 $x_n=(C_1+C_2n)3^n$。第二式两个初值 $x_0,x_1$ 任意，其后 $x_n=0$（$n\ge2$），不能套用非零重根公式。
<!-- end -->

## logistic|recurrence,stability,hopf|Logistic 映射与不动点|补充讲解

<!-- proposition 不动点的局部判据 -->
若 $f(p)=p$，写误差 $e_n=x_n-p$，则 $e_{n+1}=f'(p)e_n+o(|e_n|)$。当 $|f'(p)|<1$ 时不动点局部吸引，当 $|f'(p)|>1$ 时局部排斥。导数为负时，近处的微小误差交替换号。模等于 $1$ 时要另证。
<!-- end -->

方法：对于 $f(x)=\lambda x(1-x)$，两个不动点为 $0,1-1/\lambda$。在递减的不变区间可考察二次迭代 $g=f\circ f$，用单调有界性验证奇偶子列的极限。

### 补充例题 导数为负一的临界不动点
设 $x_{n+1}=-x_n+x_n^3$，$0<|x_0|<1$，证明 $x_n\to0$。
<!-- proof -->
$x_n$ 逐次变号，且 $|x_{n+1}|=|x_n|(1-x_n^2)<|x_n|$，绝对值有下界零故收敛。极限 $L=L(1-L^2)$，只有 $L=0$。虽然 $f'(0)=-1$，仍渐近吸引。
<!-- end -->

## hopf|polar,cycle,linearize,logistic|超临界与亚临界 Hopf 分叉|N27 N30

<!-- definition 超临界 Hopf 分叉的标准形 -->
当平衡点的一对共轭特征值横穿虚轴，先看振幅如何变化。取 $z=x+iy$，以 $\mu$ 为参数。超临界情形的一种标准模型是

$$\dot z=(\mu+i\omega)z-c|z|^2z,\qquad c>0,\quad \omega\ne0.$$
<!-- end -->

补充方法：$\dot x=\mu x-\omega y-cr^2x,\dot y=\omega x+\mu y-cr^2y$（$c>0,\omega\ne0$）化为 $\dot r=r(\mu-cr^2),\dot\theta=\omega$。超临界时 $\mu>0$ 存在半径 $\sqrt{\mu/c}$ 的稳定闭轨，求显式解可令 $u=r^{-2}$，得到 $u'=-2\mu u+2c$。若三次项改为正，$\mu<0$ 时出现不稳定圈，为亚临界。

### 补充例题 求径向显式解
取 $\mu=2,c=1,\omega=-2$，初值 $(x,y)=(1,0)$。
<!-- proof -->
$u'= -4u+2,u(0)=1$，解得 $u=(1+e^{-4t})/2$。故 $r=\sqrt{2/(1+e^{-4t})}$、$\theta=-2t$。轨线顺时针由圆内旋向半径 $\sqrt2$ 的极限圈。
<!-- end -->

## sir|predator,energy,cycle,stability,dulac|SIR 模型与基本再生数|补充讲解

<!-- definition SIR 模型 -->
把总量 $K$ 分为易感者 $S$、感染者 $I$、移出者 $R$。基本模型中从 $S$ 到 $I$ 的流量为 $\beta SI$，从 $I$ 到 $R$ 的流量为 $\gamma I$。各项在流出端取负、流入端取正，相加即得 $\dot S+\dot I+\dot R=0$。

$$\dot S=-\beta SI,\qquad \dot I=(\beta S-\gamma)I,\qquad\dot R=\gamma I.$$
<!-- end -->

方法：封闭人群满足 $\dot S=-\beta SI,\dot I=\beta SI-\gamma I,\dot R=\gamma I$。$K=S+I+R$ 恒定。$R_0=\beta S_0/\gamma>1$ 时初期感染增加，峰值发生在 $S=\gamma/\beta$。相轨由 $dI/dS=-1+\gamma/(\beta S)$ 积分得到。若有等出生死亡率 $b$，则模型中 $\dot S=b(K-S)-\beta SI,\dot I=\beta SI-(b+\gamma)I$，平衡点由两个分量同时置零。

### 补充例题 峰值及阈值
取 $S_0=90,I_0=10,K=100,\beta=0.02,\gamma=1$。求感染峰值。
<!-- proof -->
$R_0=1.8>1$，$S_*=50$。相轨 $I=100-S+50\ln(S/90)$，故峰值 $I_{\max}=50+50\ln(5/9)\approx20.61$。初段 $S$ 减少、$I$ 增大；越过 $S=50$ 后两者均下降。
<!-- end -->

## laurent|residue|解析域与 Laurent 级数|补充讲解

<!-- theorem Laurent 展开 -->
在一个解析圆环 $r<|w|<R$ 内，Laurent 级数 $\sum_{n=-\infty}^{\infty}c_n w^n$ 唯一。负次幂部分称为主部。若 $r=0$，主部只有有限项且首个非零项为 $c_{-m}w^{-m}$，则中心为 $m$ 阶极点。
<!-- end -->

方法：先确定全部奇点，再以指定中心 $w=z-z_0$ 进行部分分式。每一项按 $|w|$ 或 $|1/w|$ 的几何级数展开。收敛环域必须同时满足每项展开的条件。

### 补充例题 混合正幂与负幂
在 $1<|z|<3$ 展开 $1/[(z+1)(z-3)]$。
<!-- proof -->
分解为 $-1/[4(z+1)]+1/[4(z-3)]$。第一项按 $1/z$ 展开，第二项按 $z/3$ 展开：
$$f(z)=-\frac14\sum_{n=0}^{\infty}(-1)^nz^{-n-1}-\frac14\sum_{n=0}^{\infty}\frac{z^n}{3^{n+1}}.$$
两项交集即所给环域。
<!-- end -->

## residue|laurent|留数定理与定积分|补充讲解

<!-- theorem 留数定理 -->
在孤立奇点 $a$ 的去心邻域展开，$(z-a)^{-1}$ 的系数就是 $\operatorname{Res}_{z=a}f$。沿正向简单闭曲线 $\Gamma$ 积分，若曲线上无奇点，内部除有限个孤立奇点外处处解析，则

$$\oint_\Gamma f(z)\,dz=2\pi i\sum_{a\ \mathrm{inside}\ \Gamma}\operatorname{Res}_{z=a}f.$$
<!-- end -->

方法：简单极点 $z_0$ 处留数为 $\lim_{z\to z_0}(z-z_0)f(z)$。对于实轴的有理函数积分，可在上半平面闭合路径，并证明大圆弧积分趋零。单位圆三角积分可令 $z=e^{i\theta}$。

### 补充例题 实轴积分
计算 $\int_{-\infty}^{\infty}dx/(x^2+4)$。
<!-- proof -->
取上半圆闭合路径，唯一内部极点 $2i$ 的留数为 $1/(4i)$。半径 $R$ 的弧上模不超过 $1/(R^2-4)$，故弧积分趋零。留数定理得积分为 $2\pi i/(4i)=\pi/2$。
<!-- end -->
