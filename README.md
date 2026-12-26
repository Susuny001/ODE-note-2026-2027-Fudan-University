# 智能科学的数学基础 · 常微分方程笔记

复旦大学 INFO130357.01，2026–2027 学年。

[下载离线单文件 HTML](https://github.com/Susuny001/ODE-note-2026-2027-Fudan-University/raw/refs/heads/main/index.html) · [ElegantBook 排印 PDF](book.pdf) · [TeX 源文件](book.tex) · [预设网站索引](https://ode-fudan.traesite.cn/#index)

## 阅读顺序

章节依数学主题命名。延续的推导不另起大标题，页号只作小号来源标注；定义、定理、命题、推论、例题、证明和注记各用对应的 ElegantBook 环境。正文依据[手写笔记照片](数学复习/笔记/)整理；[逐页转录](transcripts/)供核对。N、H 都按照片文件名升序编号，不等于教材页码。47 张照片中 N01 不是课程笔记，N02、N03 是 N34、N35 的重复照片。故正文按 N04 到 N47 排列，44 页各出现一次；同一页跨话题不拆散。成稿保留原符号和解法，将缺步写回证明；对照用转录另保留疑读、修订依据和笔误，阅读正文不夹校对标签。HTML 正文直接阅读；需核对时再打开手稿原图，作业题也保留对应的手写页。

| 章 | 原稿页 | 内容 |
|---|---|---|
| 一 | N04–N17 | 初值问题与线性微分方程 |
| 二 | N18–N25 | 自治系统与相平面 |
| 三 | N26–N37 | 闭轨线、极限环与零解稳定性 |
| 四 | N38–N40 | 神经网络、一次近似与同步 |
| 五 | N41–N47 | 补记：Jordan 标准型与矩阵指数 |
| 六 | 无相应课堂手稿 | 差分方程与迭代：为期末题补充的方法 |
| 七 | 无相应课堂手稿 | 复变函数与留数：为期末题补充的方法 |

[15 张作业照片](数学复习/作业/)及两项课上作业整理为 24 题，在各自章末；N15 和 H12 的同一题不重复。[2020 卷](数学复习/2020FinalExam.pdf)及 [2022 A 卷](数学复习/2022FinalExamA.pdf)的 16 道大题按小问归入 19 组例题，紧跟所用方法，不放在卷末。试卷解答为另作，不是老师给的参考答案。讲授辅助图、另举的例题和论文拓展均与原稿区分。解题链接指向本题实际用到的方法，方法处可返回题号。

## 拓展示例与图例

- [零解稳定性：线性化与非线性原系统、轨线与能量](research/stability-lab.html)。N39 的双零特征值例题，比较同一起点的连续相轨。课程图中的含义、显示范围和时间方向见各自图注；等值线不等于轨线。
- [环域定理反例](research/annulus-counterexample.html)。第三章的完整例题证明两个系统同时满足同一严格进入环域的条件，其中一个有孤立极限圈，另一个有连续闭轨线带、没有极限圈。
- [三次系统中的代数极限环](research/ap-extension.html)。第三章正文给出系统族、极坐标化简、回归映射、最低次数的出处及全部三个例子；按[预印本原文第 7.1 节](https://arxiv.org/html/2612.40505v1)展示最低代数次数分别是 2、4、6 的三个例子。每个系统只有一条极限环，不是画 2、4、6 条环。二维图可对照积分曲线与截面回归；论文拓展不是课堂内容，也不是同行评审结论。

## 本地阅读与部署

下载 `index.html` 后用支持 AVIF 的现代浏览器打开，不需要 npm、服务器或联网。原图、公式字体、交互图和三个专题都打包在其中。把 `book.pdf` 和 `index.html` 放在同一目录：PDF 中「本地对照」指向同目录对应锚点，「网站」指向 `https://ode-fudan.traesite.cn/#同名锚点`。有些 PDF 阅读器禁止打开本地 HTML，可直接打开 HTML 搜索原稿页、题号或定理名。部署到上述域名只需上传 `index.html` 为静态首页。此仓库不代表该域名已部署。

## 构建及校验

`content/` 存放补充方法、习题、期末例题；`transcripts/` 存放课堂原稿转录。题目首行的第一个方法 ID 指定归属，其余 ID 只用于本题实际采用的其他方法。`tools/build.py` 中逐一列出原稿与方法的对应关系。手工校对的行段区间保存在 `semantics/`，课程主题标题与续页规则在 `tools/course_outline.py`。成稿行级修订在 `overrides/`；`guides/` 只记录证明中值得标在对应步骤旁的简短依据。版式参考 [calculus-notes](https://github.com/Susuny001/calculus-notes)：题面用例题或练习环境、解答用 `proof`，方法总结用 `remark`；步骤旁的短红标不代替正文。使用随库提供的 [ElegantBook 4.7](https://github.com/ElegantLaTeX/ElegantBook/tree/8b90c11e4a5ffd9d1e07174011303c133093d09c)，按 [LPPL](LICENSE-ElegantBook) 分发。

构建需 Python、支持 AVIF 编码的 Pillow（例如包含 libavif 的 Pillow 11.3+）、PyMuPDF、Node 和锁定的 KaTeX。刷新矢量插图需要 Inkscape；PDF 使用含中文字体、biblatex 和 newtx 的 XeLaTeX/TeX Live，或设置 `ODE_TEX_ENGINE=tectonic` 使用 Tectonic。浏览器回归另需 Python Playwright 与可执行 Chromium；若不在 Playwright 默认位置，可用 `ODE_CHROMIUM=/path/to/chromium` 指定。

```sh
npm ci
python3 tools/build.py --only web
# 直接重排当前插图与书稿（先执行上一行生成共享数据）
ODE_TEX_ENGINE=tectonic python3 tools/book.py
# 原稿、题号、链接、数学表达式、图形与离线浏览器交互：
npm test
```

完整版入口是本仓库的 `index.html` 与 `book.pdf`，独立图例只用于快速打开相图。环域反例和三次系统拓展的定义、定理、例题及证明均在第三章正文，不依赖交互图。
