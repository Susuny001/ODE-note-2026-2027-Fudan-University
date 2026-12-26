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
极坐标下 $\dot r=r(2-r^2),\dot\theta=-1$。环域 $1\le r\le2$ 的内边界 $\dot r>0$，外边界 $\dot r<0$，无奇点。$r=\sqrt2$ 为闭轨，且其内外的 $r$ 分别递增和递减趋于 $\sqrt2$，故唯一且稳定。相图内外两侧顺时针旋向与闭轨一致。
<!-- end -->

## dulac|cycle,energy,predator|Bendixson–Dulac 判据|N28–N29

<!-- theorem Bendixson 判据 -->
第二条路线用散度。设 $P,Q$ 在单连通开集 $D$ 上连续可微。若 $P_x+Q_y$ 不变号且不在任何非空开子集恒为零，就不存在完全落在 $D$ 里的非常值周期轨。
<!-- end -->
<!-- proof -->
否则设该轨围成 $G$，由格林公式
$$0=\oint_{\partial G}(P\,dy-Q\,dx)=\iint_G(P_x+Q_y)\,dx\,dy,$$
与定号矛盾。左边为零是因为 $dx=P\,dt,\ dy=Q\,dt$。环形区域有洞，闭曲线内部未必都在定义域内，不能照搬。
<!-- end -->

<!-- theorem Bendixson–Dulac 判据 -->
若在单连通域上存在连续可微乘子 $B$，使 $(BP)_x+(BQ)_y$ 不变号且在任一非空开子集上不恒为零，则原系统不存在完全落在该域的闭轨。
<!-- end -->

### 补充例题 Dulac 乘子
判断 $\dot x=x(2-x-y),\dot y=y(1+x-y)$ 的正象限内是否有闭轨。
<!-- proof -->
取 $B=1/(xy)$。则 $BP=(2-x-y)/y$，$BQ=(1+x-y)/x$。故 $(BP)_x+(BQ)_y=-1/y-1/x<0$，正象限单连通，因此无闭轨。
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
正平衡为 $(2,4)$，Jacobi 矩阵 $\begin{pmatrix}0&-2\\4&0\end{pmatrix}$，特征根为 $\pm2\sqrt2i$。首次积分 $U=x-2\ln x+y-4\ln y$ 在平衡点为严格极小，附近闭合等值线说明为中心。周期积分给出 $0=4-\bar y,0=-2+\bar x$，故 $\bar x=2,\bar y=4$。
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
$y=e^a x$，令 $m=e^a>0$，最小二乘 $\hat m=\sum x_jy_j/\sum x_j^2=42/14=3$。所以 $a=\ln3$，全部样本精确拟合。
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
令 $e=x-y$，则 $\dot e=(2-2k)e$，故 $e=e_0e^{(2-2k)t}$。对任意误差初值趋于零的条件是 $k>1$。同步并不要求两个状态本身趋于零。
<!-- end -->
