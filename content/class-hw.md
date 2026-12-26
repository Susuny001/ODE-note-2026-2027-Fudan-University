## h23|cycle,energy,dulac|课上作业：证明平面线性自治系统中不包含极限圈|N30

证明平面线性自治系统 $\dot x=Ax$（$x\in\mathbb R^2$）中不包含极限圈。课堂笔记注明老师希望用 $U(x,y)=C$ 通积分说明。

### 解答

设 $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$，即
$$\dot x=ax+by,\qquad\dot y=cx+dy.$$
若 $a+d\ne0$，散度 $P_x+Q_y=a+d$ 恒为非零常数，由 Bendixson 判据，系统没有闭轨线，当然没有极限圈。

若 $a+d=0$，即 $d=-a$，相轨线方程可写为
$$(cx-ay)\,dx-(ax+by)\,dy=0.$$
左端恰为全微分，积分得
$$U(x,y)=\frac c2x^2-axy-\frac b2y^2=C.$$
也可直接验证
$$\dot U=(cx-ay)(ax+by)+(-ax-by)(cx-ay)=0.$$
当 $\det A=-a^2-bc>0$ 时，该二次型的 Hessian 矩阵的行列式为 $-a^2-bc>0$，故是正定或负定的；相应非零水平线为一族椭圆，每一条都不是孤立闭轨线。当 $\det A<0$ 时，等值线为双曲线或直线；当 $\det A=0$ 时，等值线为平行直线、单直线或退化的全平面（$A=0$ 时所有轨道是平衡点）。均无非平凡孤立闭轨。

因此平面线性自治系统不包含极限圈。

## h24|stability|课上作业：二、三、四阶 Hurwitz 判据|N31

对于 $n=2,3,4$，根据 Hurwitz 判据写出 $|\lambda I-A|=\lambda^n+p_1\lambda^{n-1}+\cdots+p_n$ 的所有特征根均满足 $\operatorname{Re}\lambda<0$ 的充要条件。

### 解答

按课堂笔记的矩阵方向，令 $p_0=1$，$p_i=0$（$i>n$ 或 $i<0$），取 Hurwitz 矩阵的各阶顺序主子式 $D_k$，全体根的实部为负当且仅当各 $D_k>0$。

$n=2$：
$$H_2=\begin{pmatrix}p_1&1\\0&p_2\end{pmatrix},\qquad D_1=p_1,\quad D_2=p_1p_2.$$
所以充要条件为 $p_1>0,p_2>0$。

$n=3$：
$$H_3=\begin{pmatrix}p_1&1&0\\p_3&p_2&p_1\\0&0&p_3\end{pmatrix}.$$
$$D_1=p_1,\qquad D_2=p_1p_2-p_3,\qquad D_3=p_3(p_1p_2-p_3).$$
所以充要条件为 $p_1>0,p_1p_2-p_3>0,p_3>0$。

$n=4$：
$$H_4=\begin{pmatrix}p_1&1&0&0\\p_3&p_2&p_1&1\\0&p_4&p_3&p_2\\0&0&0&p_4\end{pmatrix}.$$
$$\begin{aligned}D_1&=p_1,\\D_2&=p_1p_2-p_3,\\D_3&=p_1p_2p_3-p_3^2-p_1^2p_4,\\D_4&=p_4D_3.\end{aligned}$$
所以充要条件为 $p_1>0,p_1p_2-p_3>0,p_1p_2p_3-p_3^2-p_1^2p_4>0,p_4>0$。

这些条件判定的是严格负实部。它们不成立时，须另用课堂的线性零解稳定性判据判断，不能直接得出不稳定。
