"""Reading sections, independent of image boundaries: continuation pages have no title."""
TOPIC_STARTS={
 'N04':'期中至期末课程目录',
 'N05':'线性微分方程组初值问题解的存在唯一性',
 'N08':'Gronwall 不等式',
 'N09':'基本解组与基本解方阵',
 'N12':'状态转移矩阵',
 'N14':'二阶线性方程',
 'N16':'解的存在、延展与连续依赖性',
 'N18':'自治系统与相轨线',
 'N21':'平面线性自治系统的奇点分类',
 'N26':'捕食者与被捕食者',
 'N28':'环域定理与闭轨线判别法',
 'N30':'Hopf 分叉',
 'N31':'线性系统零解的稳定性',
 'N34':'Lyapunov 稳定性判别法',
 'N37':'有阻尼单摆与 Krasovskii–Barbashin 判别法',
 'N38':'人工神经网络',
 'N39':'一次近似理论',
 'N40':'反馈控制与同步',
 'N41':'Jordan 标准型与广义特征向量',
 'N43':'矩阵指数',
 'N45':'Jordan 链的求解',
}
def reading_title(key):
    return TOPIC_STARTS[max(k for k in TOPIC_STARTS if k<=key)]
