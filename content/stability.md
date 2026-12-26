## stability|jordan,exponential,lyapunov,cycle|Lyapunov 稳定性与线性系统特征根判据|N29 N31–N33 N36

<!-- definition 稳定、吸引与渐近稳定 -->
稳定要求任意 $\varepsilon>0$ 都有 $\delta(\varepsilon,t_0)>0$，只要 $\|u(t_0)\|<\delta$，就对所有 $t\ge t_0$ 有 $\|u(t)\|<\varepsilon$。选出的 $\delta$ 不能依赖未来的 $t$。若还能对所有起始时刻用同一 $\delta$，称一致稳定。不稳定是稳定的否定。

吸引要求某邻域内所有解都满足 $u(t)\to0$。稳定并且吸引才称渐近稳定。吸引域是所有正向存在且趋近目标的初值组成的集合。若系统自治，平衡点 $X_*$ 可直接平移至原点。
<!-- end -->

<!-- theorem 常系数线性系统零解的稳定性判据 -->
常系数线性系统 $\dot x=Ax$ 的零解渐近稳定当且仅当全部特征根实部严格为负；稳定当且仅当实部非正且零实部的根仅有一阶 Jordan 块。若有正实部的根，或零实部出现高阶 Jordan 块，则不稳定。
<!-- end -->

### 补充例题 双零根

比较 $A=0$ 与 $B=\begin{pmatrix}0&2\\0&0\end{pmatrix}$ 的零解稳定性。
<!-- proof -->
$A$ 的所有解恒定，稳定但非渐近稳定。$B$ 的解为 $(x_0+2ty_0,y_0)^T$，任意小的非零 $y_0$ 都使第一坐标无界，故不稳定。二者虽同为双零根，Jordan 块阶数不同。
<!-- end -->

### 补充例题 Hurwitz 判别
判定特征多项式 $\lambda^3+3\lambda^2+2\lambda+1$ 的全部根是否实部为负。
<!-- proof -->
$D_1=3>0,D_2=3\cdot2-1=5>0,D_3=1\cdot5>0$。由 Hurwitz 判据，全部实部严格为负。对应线性系统零解渐近稳定。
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
取 $U=3x^2+2y^2$，则 $\dot U=6x(-2y)+4y(3x)=0$。任一正等值线均为椭圆且没有奇点，构成一族闭轨，原点为中心。任意椭圆附近均有另一闭轨，故不是极限圈。
<!-- end -->

## lyapunov|stability,energy,linearize,neural|Lyapunov 直接法与 Krasovskii–Barbashin 判别法|N02–N03 N33–N39

<!-- theorem Lyapunov 直接法 -->
设自治系统零解存在，取 $V\in C^1$ 正定。若 $\dot V=\nabla V\cdot f\le0$，则零解稳定；若 $\dot V$ 负定则渐近稳定。
<!-- end -->
<!-- proof -->
若 $\dot V\le0$，在半径 $\varepsilon$ 的球面上取 $m=\min V>0$，由连续性选 $\delta<\varepsilon$ 使小球内 $V<m$。解不可能首次碰到外球面，故稳定。比如 $V=x^2+4y^2$，可取 $\delta=\varepsilon/2$。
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
取 $V=x^2+y^2/2$，则 $\dot V=2xy+y(-2x-3y-y^3)=-3y^2-y^4\le0$。等号集合为 $y=0$。其中若 $x\ne0$，$\dot y=-2x\ne0$，故不可能整条轨线都位于 $y=0$；只有原点如此。因此零解渐近稳定。这里不能把半负定直接当作负定。
<!-- end -->
