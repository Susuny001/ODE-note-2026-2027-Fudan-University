## h23|cycle,energy,dulac|课上作业：证明平面线性自治系统中不包含极限圈|N30

证明平面线性自治系统 $\dot x=Ax$（$x\in\mathbb R^2$）中不包含极限圈。见 [[N30|课堂原题]]，按课上要求用 $U(x,y)=C$ 的通积分说明。

### 解答

设 $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$，即
$$\dot x=ax+by,\qquad\dot y=cx+dy.$$
若 $a+d\ne0$，记 $P=ax+by,Q=cx+dy$，则 $P_x=a,Q_y=d$，散度恒为非零常数。整个平面单连通，满足 [[N29|Bendixson 判别法]] 的条件。假设存在闭轨 $\Gamma$，围成区域 $G$，沿轨有 $dy=Qdt,dx=Pdt$。格林公式给出
$$0=\oint_\Gamma(Pdy-Qdx)=\iint_G(a+d)dxdy=(a+d)\operatorname{area}(G)\ne0$$
（边界取正向），矛盾。故此情形无闭轨，更没有极限圈。

若 $a+d=0$，即 $d=-a$，相轨线方程可写为
$$(cx-ay)\,dx-(ax+by)\,dy=0.$$
观察 $\partial_y(cx-ay)=-a=\partial_x[-(ax+by)]$。先对 $x$ 积分得 $U=\frac c2x^2-axy+g(y)$，再令 $U_y=-ax+g'(y)=-(ax+by)$，解得 $g'(y)=-by$，$g(y)=-by^2/2$。因此 [[energy|首次积分]] 为
$$U(x,y)=\frac c2x^2-axy-\frac b2y^2=C.$$
沿系统验证
$$\dot U=(cx-ay)(ax+by)+(-ax-by)(cx-ay)=0.$$
令 $H=\begin{pmatrix}c&-a\\-a&-b\end{pmatrix}$，则 $U=\tfrac12(x,y)H(x,y)^T$，$\det H=-bc-a^2=\det A$。$H$ 是实对称矩阵，有正交变换可化为 $U=\tfrac12(\mu_1u^2+\mu_2v^2)$，其中 $\mu_1\mu_2=\det A$。

（1）$\det A>0$，则两实根 $\mu_1,\mu_2$ 同号非零。定正时 $C>0$、定负时 $C<0$ 的非零等值线均为椭圆。由于 $\det A\ne0$，椭圆上没有奇点，所以它们均为闭轨；而当 $C'$ 趋于 $C$ 且同号时，相邻椭圆由比例 $\sqrt{C'/C}$ 缩放得到，故任意一条椭圆都不是孤立闭轨。

（2）$\det A<0$，两实根异号，非零等值线是双曲线，$C=0$ 为两条相交直线；其中无非平凡闭曲线。

（3）$\det A=0$。若 $H\ne0$，恰有一个非零特征根，等值线化为 $\mu_1u^2=2C$，为两平行直线、单直线或空集，无闭曲线。若 $H=0$，则 $a=b=c=d=0$，系统为 $\dot x=\dot y=0$，全部轨道为平衡点。综上没有任何非平凡孤立闭轨。

因此平面线性自治系统不包含极限圈。

## h24|stability|课上作业：二、三、四阶 Hurwitz 判据|N31

见 [[N31|课堂原题]]。对于 $n=2,3,4$，根据 Hurwitz 判据写出 $|\lambda I-A|=\lambda^n+p_1\lambda^{n-1}+\cdots+p_n$ 的所有特征根均满足 $\operatorname{Re}\lambda<0$ 的充要条件。

### 解答

按课堂笔记的矩阵方向，令 $p_0=1$，$p_i=0$（$i>n$ 或 $i<0$），依据 [[N31|Hurwitz 判据]] 取 Hurwitz 矩阵的各阶顺序主子式 $D_k$，全体根的实部为负当且仅当各 $D_k>0$。

$n=2$：
$$H_2=\begin{pmatrix}p_1&1\\0&p_2\end{pmatrix},\qquad D_1=p_1,\quad D_2=\begin{vmatrix}p_1&1\\0&p_2\end{vmatrix}=p_1p_2.$$
所以充要条件为 $p_1>0,p_2>0$。

$n=3$：
$$H_3=\begin{pmatrix}p_1&1&0\\p_3&p_2&p_1\\0&0&p_3\end{pmatrix}.$$
$$\begin{aligned}D_1&=p_1,\\D_2&=\begin{vmatrix}p_1&1\\p_3&p_2\end{vmatrix}=p_1p_2-p_3,\\D_3&=p_3\begin{vmatrix}p_1&1\\p_3&p_2\end{vmatrix}=p_3(p_1p_2-p_3).\end{aligned}$$
所以充要条件为 $p_1>0,p_1p_2-p_3>0,p_3>0$。

$n=4$：
$$H_4=\begin{pmatrix}p_1&1&0&0\\p_3&p_2&p_1&1\\0&p_4&p_3&p_2\\0&0&0&p_4\end{pmatrix}.$$
$$\begin{aligned}D_1&=p_1,\\D_2&=p_1p_2-p_3,\\D_3&=\begin{vmatrix}p_1&1&0\\p_3&p_2&p_1\\0&p_4&p_3\end{vmatrix}\\&=p_1(p_2p_3-p_1p_4)-(p_3^2-0)\\&=p_1p_2p_3-p_3^2-p_1^2p_4,\\D_4&=p_4D_3\quad(\text{沿第四行展开}).\end{aligned}$$
由 $D_3>0,D_4=p_4D_3>0$ 必有 $p_4>0$；反过来 $D_1,D_2,D_3>0,p_4>0$ 时 $D_4>0$。因此充要条件为 $p_1>0,p_1p_2-p_3>0,p_1p_2p_3-p_3^2-p_1^2p_4>0,p_4>0$。

这些条件判定的是严格负实部。它们不成立时，须另用课堂的线性零解稳定性判据判断，不能直接得出不稳定。
