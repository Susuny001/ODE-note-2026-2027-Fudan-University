## stability|jordan,exponential,lyapunov,cycle|Lyapunov 稳定性与线性系统特征根判据|N29 N31–N33 N36

<!-- definition 稳定、吸引与渐近稳定 -->
稳定要求任意 $\varepsilon>0$ 都有 $\delta(\varepsilon,t_0)>0$，只要 $\|u(t_0)\|<\delta$，就对所有 $t\ge t_0$ 有 $\|u(t)\|<\varepsilon$。选出的 $\delta$ 不能依赖未来的 $t$。若还能对所有起始时刻用同一 $\delta$，称一致稳定。不稳定是稳定的否定。

吸引要求某邻域内所有解都满足 $u(t)\to0$。稳定并且吸引才称渐近稳定。吸引域是所有正向存在且趋近目标的初值组成的集合。若系统自治，平衡点 $X_*$ 可直接平移至原点。
<!-- end -->

<!-- theorem 常系数线性系统零解的稳定性判据 -->
常系数线性系统 $\dot x=Ax$ 的零解渐近稳定当且仅当全部特征根实部严格为负；稳定当且仅当实部非正且零实部的根仅有一阶 Jordan 块。若有正实部的根，或零实部出现高阶 Jordan 块，则不稳定。
<!-- end -->

### 补充例题 双零根

分别判断 $d\vec x/dt=A\vec x$、$d\vec x/dt=B\vec x$ 零解在 Lyapunov 意义下的稳定性，其中 $A=0$，$B=\begin{pmatrix}0&2\\0&0\end{pmatrix}$。
<!-- proof -->
对 $A=0$，方程组为 $\dot x=\dot y=0$，所以 $\vec x(t)=\vec x_0$。任给 $\varepsilon>0$，取 $\delta=\varepsilon$，则 $\|\vec x_0\|<\delta$ 时 $\|\vec x(t)\|=\|\vec x_0\|<\varepsilon$，由 [[N36|稳定性定义]]，零解稳定。但任一非零初值的解为非零常值，不能趋于零，故不是渐近稳定。
对 $B$，解 $\dot x=2y,\dot y=0$：
$$y(t)=y_0,\quad x(t)=x_0+2y_0(t-t_0).$$
取 $\varepsilon=1$，任给 $\delta>0$，取 $x_0=0,0<y_0<\delta$。当 $t=t_0+1/(2y_0)$ 时，$x(t)=1$，所以 $\|\vec x(t)\|\ge1$，零解不稳定。由 [[N44|常系数系统解的有界性判据]] 亦可判断：两系统特征值都为零，但 $A$ 是两个一阶块，而 $B$ 是二阶 Jordan 块。
<!-- end -->

### 补充例题 Hurwitz 判别
判定特征多项式 $\lambda^3+3\lambda^2+2\lambda+1$ 的全部根是否实部为负。
<!-- proof -->
按 [[N31|Hurwitz 判据]]，$p_1=3,p_2=2,p_3=1$，Hurwitz 矩阵及顺序主子式为
$$H=\begin{pmatrix}3&1&0\\1&2&0\\0&3&1\end{pmatrix},\qquad \Delta_1=3,\quad\Delta_2=\begin{vmatrix}3&1\\1&2\end{vmatrix}=5,\quad\Delta_3=1\cdot\Delta_2=5.$$
三个顺序主子式均大于 0，故全部特征根实部严格为负。由 [[N44|常系数系统的稳定性判据]]，对应系统的零解渐近稳定。
<!-- end -->

## energy|pendulum,predator,dulac,lyapunov|首次积分与单调量|N25–N26 N28 N37

<!-- definition 首次积分 -->
对 $\dot x=P,\dot y=Q$，沿解有 $\dot F=F_xP+F_yQ$。若在区域内恒为零，非平凡的 $F$ 是首次积分。相轨留在初值选出的等值集上，但同一等值集可能有多个连通分支，还可能含有平衡点。紧致、光滑、无奇点的简单闭等值线才可直接读作周期轨道。
<!-- end -->

<!-- proposition 单调函数限制闭轨 -->
导数固定符号时，非平凡周期轨道上的 $U$ 必恒定，否则一周期后无法回到同一点。
<!-- end -->

### 补充例题 二次型首次积分
考察 $\dot x=-2y,\dot y=3x$。
<!-- proof -->
在 $y\ne0$ 时，$\dfrac{dy}{dx}=\dfrac{3x}{-2y}$。分离变量后积分得
$$2y\,dy=-3x\,dx\Rightarrow y^2=-\frac32x^2+C_1\Rightarrow 3x^2+2y^2=C.$$
按 [[N34|沿系统求导]] 验证通积分 $U=3x^2+2y^2$：
$$\dot U=6x\dot x+4y\dot y=6x(-2y)+4y(3x)=0.$$
$C>0$ 时等值线为椭圆，且 $(\dot x,\dot y)=\vec0$ 仅在原点成立；$C=0$ 对应奇点。计算 $\dot\theta=(3x^2+2y^2)/(x^2+y^2)>0$，所以轨线逆时针绕行。由相图分类（见 [[N21|平面线性系统奇点分类]]），原点是中心；每个正椭圆都是闭轨线但不孤立，所以不是极限圈。
<!-- end -->

## lyapunov|stability,energy,linearize,neural|Lyapunov 直接法与 Krasovskii–Barbashin 判别法|N02–N03 N33–N39

<!-- theorem Lyapunov 直接法 -->
设自治系统零解存在，取 $V\in C^1$ 正定。若 $\dot V=\nabla V\cdot f\le0$，则零解稳定；若 $\dot V$ 负定则渐近稳定。
<!-- end -->
<!-- proof -->
证明见 [[N36|Lyapunov 定理一的完整证明]]。在二维例 $V=x^2+4y^2$ 中，外圆 $\|\vec x\|=\varepsilon$ 上有 $V\ge\varepsilon^2$。取 $\delta=\varepsilon/2$，则 $\|\vec x_0\|<\delta$ 时
$$V(\vec x_0)=x_0^2+4y_0^2\le4(x_0^2+y_0^2)<4\delta^2=\varepsilon^2.$$
若 $\dot V\le0$，则 $V(\vec x(t))\le V(\vec x_0)<\varepsilon^2$，解不可能到达外圆。所以 $\|\vec x(t)\|<\varepsilon$ 对所有 $t\ge t_0$ 成立。定理二、定理三的证明亦见 [[N36|上述判别法的证明]]。
<!-- end -->

<!-- theorem 不变集原理与渐近稳定 -->
若 $\dot V$ 负定则渐近稳定。半负定时，在紧的正向不变集内，LaSalle 不变集原理说明轨道趋近 $\{\dot V=0\}$ 中最大的完整不变集。若其中只有原点即可推出趋零。若 $V$ 还径向无界且条件全局成立，可对每个初值选紧的子水平集。
<!-- end -->

<!-- theorem Krasovskii–Barbashin 判别法 -->
设 $f(0)=0$，$V(0)=0$，且在原点充分小邻域内 $V$ 定正、$\dot V\le0$。若 $\dot V=0$ 的集合中除零解外无完整轨道，则零解渐近稳定。
<!-- end -->

### 补充例题 负半定导数
证明 $\dot x=y,\dot y=-2x-3y-y^3$ 的零解渐近稳定。
<!-- proof -->
取 $V=x^2+\frac12y^2$，则 $V(0,0)=0$，$(x,y)\ne(0,0)$ 时 $V>0$，所以 $V$ 定正。由 [[N34|导数定义]]，
$$\begin{aligned}\left.\frac{dV}{dt}\right|_{(*)}&=2x\dot x+y\dot y\\&=2xy+y(-2x-3y-y^3)\\&=-3y^2-y^4\le0.\end{aligned}$$
由 [[N34|定理一]]，零解稳定。由于 $\dot V$ 仅常负，使用 [[N37|Krasovskii–Barbashin 判别法]]。令
$$S=\{(x,y)\in C_H:-3y^2-y^4=0\}=\{(x,0)\in C_H\}.$$
若一条完整轨线在 $S$ 中，则 $y(t)\equiv0$，故 $\dot y(t)\equiv0$。从原方程的第二式得 $0=-2x(t)$，即 $x(t)\equiv0$。因此 $S$ 内只含零解，零解渐近稳定。
<!-- end -->
