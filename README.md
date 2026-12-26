# 智能科学的数学基础

复旦大学 · INFO130357.01 · 2026–2027 学年课程复习笔记

[下载单文件 HTML](https://github.com/Susuny001/ODE-note-2026-2027-Fudan-University/raw/refs/heads/main/index.html)　·　[阅读 PDF](book.pdf)　·　[ElegantBook 源码](book.tex)　·　[预设网站索引](https://ode-fudan.traesite.cn/#index)

## ElegantBook 实际书页

下图从 [book.pdf](book.pdf) 直接渲染。点击可放大。

| [封面](preview/cover.png) | [目录与真题索引](preview/index.png) |
| --- | --- |
| [![封面](preview/cover.png)](preview/cover.png) | [![双栏目录](preview/index.png)](preview/index.png) |
| [第一章的定义、定理与证明](preview/ch1.png) | [第三章的作业、题解与连续相轨](preview/h07.png) |
| [![第一章](preview/ch1.png)](preview/ch1.png) | [![相图与解答](preview/h07.png)](preview/h07.png) |

[排印源文件](book.tex) 直接调用 [ElegantBook 文档类](elegantbook.cls) 的 `\maketitle`、`\tableofcontents`、`\chapter` 和 `\section`。章首用 `introduction`，知识点用 `definition`、`theorem`、`proposition` 等环境，课堂与期末例题用 `example`。章末作业使用 `problemset` 和 `exercise`，解答使用 `solution`。单文件 HTML 使用独立的交互阅读布局。

## 阅读与部署

- 离线阅读时下载 `index.html` 并用浏览器打开。全文、数学公式、KaTeX 字体和图形计算都在文件内。GitHub 的代码浏览页不能执行交互。
- 将 `index.html` 和 `book.pdf` 放在同一目录。PDF 的「本地 HTML 索引」链接到同目录的对应锚点，「网站索引」链接到拟部署的域名。部分 PDF 阅读器限制打开本地 HTML，遇到这种情况可直接打开 HTML，按题号或标题搜索。
- 部署只需将 `index.html` 上传为站点根目录的首页。保留 UTF-8 编码、行内样式和脚本。站点无需访问原始照片或 npm 依赖。网站链接待域名部署后生效。
- 按 `/` 搜索题名、年份、知识点、来源编号或公式源码。图解集可直接跳到图形，在带选点提示的相图中点击可添加金色轨线。拖动滑块比较参数变化，点击放大按钮看细节。
- 相图用解析式或四阶 Runge–Kutta 数值积分生成。每条相轨按时间顺序连续连线，箭头标出方向。视窗边界、停止阈值和有限积分时间限制了显示范围。数学结论以推导为准。

## 内容

8 章共 26 节，每节均配图。24 道作业放在各自章节的末尾。2020 年卷 10 题、2022 年 A 卷 6 题均随知识点讲解，后者的第 1 题和第 6 题按小题拆成多组，全书共 19 个期末例题。每份题解都可回到主知识点，跨节题还可跳到相关方法。

| 章 | 主题 | 内容源 |
| --- | --- | --- |
| 01 | 初值问题与解的性质 | [迭代、估计与自治流](content/linear.md) |
| 02 | 线性微分方程 | [基本解矩阵、Jordan 链与周期系数](content/linear.md) |
| 03 | 相平面与奇点 | [极坐标、分类、一次近似与单摆](content/plane.md) |
| 04 | 稳定性与能量方法 | [谱判据、首次积分、Lyapunov 方法](content/stability.md) |
| 05 | 闭轨、极限环与分叉 | [环域与散度](content/cycles.md) · [Hopf 分叉](content/extra.md) |
| 06 | 种群与神经网络 | [捕食模型、网络与同步](content/cycles.md) · [SIR](content/extra.md) |
| 07 | 差分方程与迭代 | [矩阵幂、特征根、Logistic 映射](content/extra.md) |
| 08 | 复变函数与留数 | [Laurent 展开与积分](content/extra.md) |

[作业本](content/hw.md)　·　[课堂作业](content/class-hw.md)　·　[真题及解答](content/exam.md)　·　[原始资料](数学复习/)

N 和 H 分别按 `数学复习/笔记` 和 `数学复习/作业` 下 JPG 文件名升序编号。N01 是非课程通知，N02、N03 分别和 N34、N35 重复。N15 与 H12 的同一道题合并为作业 16。部分照片只记录解题过程，题面据可辨认的条件还原。正文按主题重排、补证和订正，期末题解为独立推导，未使用官方参考答案。

## 更新与重新生成

在仓库根目录操作。修改 `content/` 下的段落，运行生成器同时更新两种版本。标题行用竖线分隔稳定 ID、相关 ID 列表、标题和来源。每道题的第一个相关 ID 决定归属，其余用于跨节引用。关系由编者指定，程序补齐反向链接。各节顺序和题目配图在 `tools/build.py` 中配置，图形数据在 `tools/linear.js`、`tools/phase.js`、`tools/extra.js`。

网页构建使用 Python 3.10+、Node.js 和锁定的 KaTeX。PDF 构建需要 XeLaTeX、Inkscape 和 PyMuPDF 1.26。ElegantBook 4.7 已随仓库提供。建议使用完整 TeX Live，精简安装时需包含中文与 Fandol、newtx、TeX Gyre、adforn、biblatex、binhex.tex（Debian 的 texlive-plain-generic）等依赖。测试使用 Python Playwright 与 Chromium。

```bash
npm ci
python3 tools/build.py --only web
```

云环境已在仓库外准备 TeX 依赖。完整构建与验证可运行

```bash
source /workspace/.ode-tex/activate
npm run build
npm test
```

若只需排印已有的 `book.tex`，保留同级 `elegantbook.cls`、`figure/`（模板封面与标志）和 `figures/`（课程插图），在完整 TeX Live 环境下用 XeLaTeX 连续编译两次即可更新页码。正文中形如 `<!-- theorem 定理标题 -->` 和 `<!-- end -->` 的独立行标记排印范围。网页沿用同一段文字和公式。

完整构建会生成 `index.html`、`book.tex`、`book.pdf`、矢量图和 `preview/` 中的书页预览。构建时检查 XeLaTeX 生成的 `.cache/elegantbook/book.fls`，确认实际加载了仓库内的文档类、封面和标志。测试还核对上游文件校验值、模板环境的使用、章节首页、题目归属、双向链接、PDF 目的地、图形参数范围和浏览器离线交互。

## ElegantBook 模板来源

[ElegantLaTeX/ElegantBook 4.7 完整上游源码](https://github.com/ElegantLaTeX/ElegantBook/tree/8b90c11e4a5ffd9d1e07174011303c133093d09c) 中的[文档类](elegantbook.cls)、[封面照片](figure/cover.jpg) 和 [标志](figure/logo-blue.png) 均逐字节保留上游版本。排版参考同一版本的[中文示例](https://github.com/ElegantLaTeX/ElegantBook/blob/8b90c11e4a5ffd9d1e07174011303c133093d09c/elegantbook-cn.tex)。模板版权归 ElegantLaTeX 所有，按 [LPPL 1.3c 或更新版本](LICENSE-ElegantBook) 分发，另见 [CTAN](https://ctan.org/pkg/elegantbook)。课程笔记由本仓库整理，与模板作者无关。
