## polar|flow,exponential,hopf|平面自治系统的极坐标变换|N21 N27 N30

<!-- proposition 径向速度与角速度 -->
设平面自治系统为 $\dot x=P(x,y),\ \dot y=Q(x,y)$。取极坐标 $x=r\cos\theta,\ y=r\sin\theta$。在 $r>0$ 时，
$$\begin{aligned}
r\dot r&=\frac12\frac{d}{dt}(x^2+y^2)=xP+yQ,\\
xQ-yP&=r\cos\theta(\dot r\sin\theta+r\dot\theta\cos\theta)
-r\sin\theta(\dot r\cos\theta-r\dot\theta\sin\theta)=r^2\dot\theta.
\end{aligned}$$
因此
$$\dot r=\frac{xP+yQ}{r},\qquad\dot\theta=\frac{xQ-yP}{r^2}.$$
原点处极坐标不再适用，应代回原方程判断其是否为奇点。$\dot\theta>0$ 表示逆时针运动，$\dot\theta<0$ 表示顺时针运动。参见 [[N21|共轭复根的一阶线性系统极坐标推导]]。
<!-- end -->

### 补充例题 极坐标求相轨
求 $\dot x=-2x+3y,\dot y=-3x-2y$ 的相轨，判断奇点类型与运动方向。
<!-- proof -->
令两式右端同时为零，由系数行列式 $(-2)^2+3^2=13\ne0$，得到唯一奇点 $(0,0)$。系数矩阵是
$$A=\begin{pmatrix}-2&3\\-3&-2\end{pmatrix},\qquad |\lambda I-A|=(\lambda+2)^2+9.$$
因此 $\lambda_{1,2}=-2\pm3i$。由 [[N21|复根实部与焦点的分类]]，原点为稳定焦点。

为进一步确定相轨线，根据本节命题，计算
$$\begin{aligned}
r\dot r&=x(-2x+3y)+y(-3x-2y)=-2(x^2+y^2)=-2r^2,\\
r^2\dot\theta&=x(-3x-2y)-y(-2x+3y)=-3(x^2+y^2)=-3r^2.
\end{aligned}$$
于是 $\dot r=-2r,\ \dot\theta=-3$。设非零初值的极坐标为 $(r_0,\theta_0)$，初始时刻为零，则
$$r(t)=r_0e^{-2t},\qquad\theta(t)=\theta_0-3t.$$
消去 $t$，得到相轨的极坐标方程
$$r=r_0e^{\frac23(\theta-\theta_0)}.$$
在正时间方向上，$\theta$ 连续减小且 $r\to0$，轨线顺时针盘旋趋于原点。
<!-- end -->

## portrait|jordan,polar,linearize,stability|平面线性系统的奇点类型|N21–N24

<!-- definition 迹、行列式与判别式 -->
考虑仿射系统 $\dot{\vec X}=A\vec X+\vec b$。平衡点满足 $A\vec X^*=-\vec b$。当 $\det A\ne0$ 时，平衡点唯一。作 $\vec U=\vec X-\vec X^*$，则 $\dot{\vec U}=A\vec U$。
记 $\tau=\operatorname{tr}A,\ D=\det A,\ \Delta=\tau^2-4D$，其特征方程为
$$|\lambda I-A|=\lambda^2-\tau\lambda+D=0.$$
<!-- end -->

<!-- proposition 平面线性系统的奇点分类 -->
当 $D<0$，两实根异号，原点为鞍点。

当 $D>0,\Delta\ge0$，两实根同号，$\tau<0$ 为稳定结点、$\tau>0$ 为不稳定结点。若为重根，还需检查是否有两个独立特征向量，以区分临界结点与退化结点。

当 $D>0,\Delta<0$，两根为 $\lambda_{1,2}=\tau/2\pm i\sqrt{-\Delta}/2$。$\tau<0$ 为稳定焦点，$\tau>0$ 为不稳定焦点，$\tau=0$ 为中心。上述分类见 [[N21|复特征根情形]]、[[N22|同号实根及可对角化重根情形]]、[[N23|不可对角化重根与异号实根情形]]。

若 $D=0$，需单独讨论零特征值，不能套用上述孤立奇点分类。特殊直线轨线的方向由特征向量决定，由 $(A-\lambda I)\vec h=\vec0$ 求得。
<!-- end -->

### 补充例题 非齐次常系数系统的平移
作 $\dot x=-x+y-2,\dot y=-2y+2$ 的相图。
<!-- proof -->
令 $\dot x=\dot y=0$，得 $-x+y-2=0,\ -2y+2=0$，从而 $y=1,x=-1$。唯一平衡点为 $(-1,1)$。

作平移 $X=x+1,Y=y-1$，则
$$\dot X=-X+Y,\qquad\dot Y=-2Y,\qquad A=\begin{pmatrix}-1&1\\0&-2\end{pmatrix}.$$
计算特征根：
$$|\lambda I-A|=\begin{vmatrix}\lambda+1&-1\\0&\lambda+2\end{vmatrix}=(\lambda+1)(\lambda+2)=0.$$
故 $\lambda_1=-1,\lambda_2=-2$。分别解特征向量方程
$$\begin{aligned}
(A+I)\vec h_1&=\begin{pmatrix}0&1\\0&-1\end{pmatrix}\vec h_1=\vec0
&\Rightarrow\ \vec h_1&=(1,0)^T,\\
(A+2I)\vec h_2&=\begin{pmatrix}1&1\\0&0\end{pmatrix}\vec h_2=\vec0
&\Rightarrow\ \vec h_2&=(1,-1)^T.
\end{aligned}$$
依 [[jordan|线性系统的特征向量方法]]，通解为
$$\binom{X(t)}{Y(t)}
=c_1e^{-t}\binom10+c_2e^{-2t}\binom1{-1},$$
即 $X=c_1e^{-t}+c_2e^{-2t}$，$Y=-c_2e^{-2t}$。两指数均随正时间衰减，故由 [[N22|同号负实根的结点分类]]，原点为稳定结点。

当 $c_2=0$ 时，轨线位于 $Y=0$；当 $c_1=0$ 时，位于 $Y=-X$。当 $c_1c_2\ne0$ 时，$Y/X\to0$（$t\to+\infty$），因此一般轨线沿较慢衰减的 $\vec h_1$ 方向切入原点。两组特殊半直线均指向原点。

回到原坐标，特征直线分别为 $y=1$ 与 $y-1=-(x+1)$，即 $y=-x$；两条直线上的轨线均指向 $(-1,1)$。其余轨线由上述通解确定。因为 $\dot y=-2(y-1)$，当 $y>1$ 时向下，当 $y<1$ 时向上。
<!-- end -->

## linearize|portrait,lyapunov,polar,neural|一次近似与 Perron 判别|N24–N25 N39

<!-- theorem 一次近似稳定性判据 -->
设 $\dot{\vec X}=\vec f(\vec X)$，$\vec X^*$ 是平衡点，且 $\vec f$ 在平衡点附近连续可微。作 $\vec U=\vec X-\vec X^*$，则
$$\begin{aligned}
\dot{\vec U}&=\vec f(\vec X^*+\vec U)
=\vec f(\vec X^*)+D\vec f(\vec X^*)\vec U+\vec g(\vec U)\\
&=A\vec U+\vec g(\vec U),\qquad A=D\vec f(\vec X^*),\quad \|\vec g(\vec U)\|=o(\|\vec U\|).
\end{aligned}$$
若 $A$ 的全部特征值具有严格负实部，则原系统的平衡点局部渐近稳定；若至少有一个特征值具有严格正实部，则原系统的平衡点不稳定。当全部特征值实部非正，且至少有一个实部等于零时，不能从这两条判据直接推断原系统平衡点的稳定性。见 [[N39|Lyapunov 一次近似理论]]。
<!-- end -->

判断具体奇点类型时，还须满足 [[N24|Perron 定理]] 所要求的高阶余项条件。连续可微只能保证 $o(\|\vec U\|)$ 余项，不一定足以确定结点与焦点的精细区别。当线性化系统为中心时，高阶项也可能使原系统的轨线盘旋趋向或远离原点。一般光滑系统还可能出现闭轨线和螺旋区域交替趋于奇点的中心焦点；在 [[N24|中心与焦点的分类命题]] 所述非退化纯虚根的解析情形中，可以利用局部返回映射的解析性排除这种交替。相关例题可见 [[e22-3|2022 年 A 卷第3题]]。

### 补充例题 纯虚根时另行判别
考察 $\dot x=-y+x(x^2+y^2),\dot y=x+y(x^2+y^2)$，判断原点的稳定性。
<!-- proof -->
令两方程右端为零。写 $r^2=x^2+y^2$，则
$$\begin{pmatrix}r^2&-1\\1&r^2\end{pmatrix}\binom xy=\binom00.$$
由于行列式 $r^4+1>0$，得到唯一奇点 $(0,0)$。
计算 Jacobi 矩阵：
$$D\vec f(x,y)=\begin{pmatrix}
3x^2+y^2&-1+2xy\\
1+2xy&x^2+3y^2
\end{pmatrix},\qquad A=D\vec f(0,0)=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.$$
特征方程为 $\lambda^2+1=0$，根为 $\lambda_{1,2}=\pm i$，对应的线性系统是中心。然而，按 [[N39|一次近似稳定性判据]]，不能由线性化的中心推出原非线性系统是中心。

由 [[polar|极坐标变换公式]]，对原系统计算
$$\begin{aligned}
r\dot r&=x[-y+xr^2]+y[x+yr^2]=r^4,\\
r^2\dot\theta&=x[x+yr^2]-y[-y+xr^2]=r^2,
\end{aligned}$$
于是 $\dot r=r^3,\dot\theta=1$。对于任意 $0<r_0<\varepsilon$，分离变量，
$$\int_{r_0}^{r(t)}r^{-3}\,dr=t,\qquad
r(t)=\frac{r_0}{\sqrt{1-2r_0^2t}},\qquad \theta(t)=t+\theta_0.$$
当 $t=\tfrac12(r_0^{-2}-\varepsilon^{-2})>0$ 时，半径达到 $\varepsilon$。无论初始半径多小，邻近的非零轨线最终都离开固定小邻域。因此根据 [[N29|零解不稳定的定义]]，原点不稳定，且轨线逆时针盘旋远离原点，为不稳定焦点。该例也可参照 [[N35|Lyapunov 函数判断纯虚根情形]]。
<!-- end -->

## pendulum|energy,lyapunov,portrait,flow|有阻尼单摆的平衡点与相轨|N25 N37 H03–H04

<!-- definition 阻尼单摆的状态方程 -->
设 $q$ 为从竖直向下位置量起的摆角，$v=\dot q$。摆锤质量为 $m$、摆长为 $l$，重力矩为 $-mgl\sin q$，线性阻尼力矩为 $-c\dot q$。由转动定律，
$$ml^2\ddot q+c\dot q+mgl\sin q=0.$$
令 $a=c/(ml^2)\ge0$，$b=g/l>0$，得
$$\ddot q+a\dot q+b\sin q=0,\qquad\dot q=v,\quad\dot v=-av-b\sin q.$$
在 [[N25|无阻尼单摆]] 与 [[N37|有阻尼单摆及 K–B 判别法]] 中，原稿使用 $x$ 表示摆角、$y$ 表示角速度，并以 $b$ 表示阻尼系数、$g/l$ 表示重力参数。本节例题沿用教材题目的另一套记号：$y=q$、$x=v$、$a$ 为阻尼系数、$b=g/l$ 为重力参数，因此
$$\dot x=-ax-b\sin y,\qquad\dot y=x.$$
<!-- end -->

在本节坐标下，所有平衡点满足 $x=0,\sin y=0$，即 $(0,k\pi)$。Jacobi 矩阵为
$$D\vec f(x,y)=\begin{pmatrix}-a&-b\cos y\\1&0\end{pmatrix}.$$
当 $y=2k\pi$ 时，特征方程为 $\lambda^2+a\lambda+b=0$；当 $y=(2k+1)\pi$ 时，特征方程为 $\lambda^2+a\lambda-b=0$。判断偶数倍 $\pi$ 的奇点类型需要计算判别式 $a^2-4b$，而并非 $a-4b$。

能量函数取
$$E(x,y)=\frac12x^2-b\cos y.$$
沿解求导，
$$\dot E=x(-ax-b\sin y)+b\sin y\cdot x=-ax^2.$$
这正是 [[N37|阻尼单摆机械能及其导数]] 在本节参数和坐标约定下的形式：物理机械能与 $E$ 只相差正常数倍 $ml^2$ 和常数项。$a=0$ 时能量守恒；$a>0$ 时，取偶数倍 $\pi$ 平衡点附近的 $V=E+b$，则 $V$ 定正，$\dot V=-ax^2\le0$。零导数集合为 $x=0$，其中若有一条整轨，则必须 $\dot x=-b\sin y=0$；在该平衡点的充分小邻域中仅剩平衡解。由 [[N37|Krasovskii–Barbashin 判别法]]，该平衡点局部渐近稳定。

### 补充例题 临界阻尼与无阻尼
取 $b=4$，比较 $a=4$ 和 $a=0$。
<!-- proof -->
先考虑 $a=4$。偶数倍 $\pi$ 的平衡点，作平移 $X=x,\ Y=y-2k\pi$，一次近似系统的系数矩阵为
$$A=\begin{pmatrix}-4&-4\\1&0\end{pmatrix},\qquad
|\lambda I-A|=\lambda^2+4\lambda+4=(\lambda+2)^2.$$
两重特征值为 $\lambda=-2$。解特征向量方程
$$(A+2I)\vec h=\begin{pmatrix}-2&-4\\1&2\end{pmatrix}\vec h=\vec0
\quad\Rightarrow\quad h_1=-2h_2.$$
故只有一个独立特征向量，可取 $\vec h=(-2,1)^T$；广义特征向量可取 $\vec a=(1,0)^T$，满足 $(A+2I)\vec a=\vec h$。依 [[N23|退化结点的通解及相轨方向]]，
$$\binom{X(t)}{Y(t)}
=e^{-2t}\big[C_1\vec h+C_2(t\vec h+\vec a)\big]\to\vec0.$$
一次近似系统为稳定退化结点；原系统在该点附近余项为 $O(Y^3)$，由 [[N24|Perron 定理]] 为稳定结点，并由一次近似理论得局部渐近稳定。

对于奇数倍 $\pi$，特征方程为 $\lambda^2+4\lambda-4=0$，根为 $-2\pm2\sqrt2$，一正一负，故奇点为鞍点。

再考虑 $a=0$。偶数倍 $\pi$ 的一次近似系统特征根为 $\lambda=\pm2i$，但纯虚根情形仍需判断原系统。此时 $\dot E=0$，由 [[N25|无阻尼单摆的首次积分]]，
$$E(x,y)=\tfrac12x^2-4\cos y=C.$$
设 $-4<C<4$，围绕 $y=0$ 的能量等值线满足
$$x=\pm\sqrt{2(C+4\cos y)},\qquad
|y|\le y_m=\arccos(-C/4)\in(0,\pi).$$
在端点 $y=\pm y_m$ 处 $x=0$，而 $\dot x=-4\sin y_m\ne0$（在负端点符号相反），所以轨线不是在端点停下，而是改变角速度方向继续运动。由 $\dot y=x$，从 $y=0$ 运动到 $y_m$ 所需时间为
$$\int_0^{y_m}\frac{dy}{\sqrt{2(C+4\cos y)}}.$$
因为 $0<y_m<\pi$，根号内函数在端点有一阶零点，积分有限；由对称性一个周期为上述积分的四倍。因此这些能量等值线是围绕平衡点的闭合摆动轨线，偶数倍 $\pi$ 处为中心。

当 $C=4$ 时，$x=\pm\sqrt{8(1+\cos y)}=\pm4|\cos(y/2)|$，这是连接相邻上方平衡点之间的分界轨线，而非周期闭轨线。$C>4$ 时角速度不为零，单摆作连续旋转。奇数倍 $\pi$ 处的特征根为 $\lambda=\pm2$，仍为鞍点。

在相图上取 $y$ 为横轴、$x$ 为纵轴，因 $\dot y=x$，上半平面的轨线沿正时间向右运动，下半平面向左运动。
<!-- end -->
