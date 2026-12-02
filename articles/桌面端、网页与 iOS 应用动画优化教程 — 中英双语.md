# 桌面端、网页与 iOS 应用动画优化教程 / Continuity Animations on Desktop, Web and iOS: A Practical Guide

- 原始链接：https://x.com/zacharyzhang/status/2127945353873768523
- 作者：雷电芽衣（[@ZacharyZhang](https://x.com/zacharyzhang)）
- 发布时间：2026-12-02
- X Article：https://x.com/i/article/2127940073316388864

---

![桌面端、网页与 iOS 应用动画优化教程封面 / Cover: continuity animations on desktop, web and iOS](/halo-notes/articles/assets/x-2127945353873768523/cover.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

首先，该教程基于 @Kubai087 的这篇帖子：用好连续性，让你的产品更丝滑——《999 个小技巧，让你 Vibe 的产品更有质感》015 ，并且我自己实测下来非常好用，已经基于这个基础应用到了我的全自动化工作流中。

该文章也在我个人blog发布：
https://zacharyzhang.com/blog/app-animation

<!-- lang:en -->

To start with, this tutorial builds on a post by @Kubai087: *Use continuity to make your product feel smoother — 999 small tricks that give your vibe-coded product more texture, 015*. I tested it myself and it works very well; I have already put it to work as the base of my fully automated workflow.

This article is also published on my personal blog:
https://zacharyzhang.com/blog/app-animation

<!-- /bilingual:section -->

![FLIP 演示：浏览器窗口里的画廊网格与静止的鼠标指针 / Demo: a photo grid in a browser window with the cursor at rest](/halo-notes/articles/assets/x-2127945353873768523/fig1.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

很多软件写完功能后，操作起来有割裂感：点击列表行，屏幕闪一下切出新页面；点击卡片，弹窗从屏幕中间凭空跳出来。
问题出在缺少连续性。连续性是指界面状态变化时，用户点击的元素变形并过渡成下一个状态，中途不消失、不重建，让人始终清楚自己从哪里来、现在在哪里。这套方案适用于 Web 网页、Electron 与 Tauri 桌面端应用，以及 iOS、Android、Flutter 客户端。把下文拆解好的规范发给 AI，AI 会先扫描现有代码库，找出最多 10 个生硬跳转点，等你挑中编号后再逐条修改。

<!-- lang:en -->

Many products feel disjointed once the features are written: you tap a list row and the screen flashes into a new page; you tap a card and the modal jumps out of nowhere in the middle of the screen.
The problem is the lack of continuity. Continuity means that when the interface changes state, the element you touched morphs and carries into the next state without vanishing or being rebuilt halfway, so you always know where you came from and where you are. The approach works for web pages, Electron and Tauri desktop apps, and iOS, Android and Flutter clients. Hand the specification broken down below to an AI: it first scans the existing codebase, finds up to 10 abrupt transition points, and edits them one by one after you pick the numbers.

<!-- /bilingual:section -->

## 一、什么是连续过渡 / 1. What a continuous transition is

<!-- bilingual:section -->

<!-- lang:zh -->

日常软件里的生硬跳转集中在以下八类场景，改成连续过渡后的表现如下：

<!-- lang:en -->

In everyday software the abrupt transitions cluster into the eight scenarios below; this is how each one behaves once it becomes a continuous transition:

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

**页面导航**
列表行标题延续为页面标题，原页面标题收为返回按钮；向下滚动页面时，标题收入顶栏。

<!-- lang:en -->

**Page navigation**
The list row's title continues as the page title and the previous page's title collapses into a back button; scrolling down tucks the big title into the top bar.

<!-- /bilingual:section -->

![页面导航改造前后：列表行标题延续为页面标题 / Page navigation, before and after: the row title carries into the page title](/halo-notes/articles/assets/x-2127945353873768523/fig2.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

**卡片展开**

卡片展开为正文，卡片图片延展为头图；下拉关闭时，沿原路缩回原位。

<!-- lang:en -->

**Card expansion**

The card opens into the article view and the card's image stretches into the hero image; when you close it or pull down, it folds back into the same card in its original place.

<!-- /bilingual:section -->

![卡片展开改造前后：卡片图片延展为头图 / Card expansion, before and after: the card image stretches into the hero image](/halo-notes/articles/assets/x-2127945353873768523/fig3.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

**迷你播放条**

迷你播放条展开为播放页，封面、标题与按钮各归其位。

<!-- lang:en -->

**Mini player**

The mini player bar expands into the player page, with the cover, title and buttons each settling into their own place.

<!-- /bilingual:section -->

![迷你播放条改造前后：底部迷你条展开为播放页 / Mini player, before and after: the bottom bar expands into the player page](/halo-notes/articles/assets/x-2127945353873768523/fig4.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

**搜索框**

搜索框移至顶部，匹配项随输入上移，其余项淡出。

<!-- lang:en -->

**Search field**

The search field moves to the top, matching items rise with the input, and everything else fades out.

<!-- /bilingual:section -->

![搜索框改造前后：搜索框上移，列表项随输入上移 / Search field, before and after: the field rises and list items move with the input](/halo-notes/articles/assets/x-2127945353873768523/fig5.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

**数据图表**

数据卡片展开为图表，卡片中的小柱延续为图表的柱。

<!-- lang:en -->

**Data chart**

The data card expands into a chart, and the small bars inside the card continue as the bars of the chart.

<!-- /bilingual:section -->

![数据图表改造前后：数据卡片展开为图表 / Data chart, before and after: the data card opens into a chart](/halo-notes/articles/assets/x-2127945353873768523/fig6.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

**弹出菜单**

菜单自按钮原位展开；新增项落入首位，其余项依次后移。

<!-- lang:en -->

**Pop-up menu**

The menu opens from the button's own position; a newly added item drops into the first slot and the rest shift down in order.

<!-- /bilingual:section -->

![弹出菜单改造前后：菜单自按钮原位展开 / Pop-up menu, before and after: the menu opens from the button's own position](/halo-notes/articles/assets/x-2127945353873768523/fig7.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

**标签切换**

选中胶囊先伸展，再落位。

<!-- lang:en -->

**Tab switch**

The selected pill stretches out first, then settles into place.

<!-- /bilingual:section -->

![标签切换改造前后：底部导航的选中胶囊移动 / Tab switch, before and after: the selected pill travels along the bottom bar](/halo-notes/articles/assets/x-2127945353873768523/fig8.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

**列表重排**

网格切列表、排序或增删条目时，每个元素从旧位置移向新位置。

<!-- lang:en -->

**List reflow**

When a grid becomes a list, or items are sorted, added or removed, every element travels from its old position to its new one.

<!-- /bilingual:section -->

![列表重排改造前后：网格元素移向新位置 / List reflow, before and after: grid items travel to their new positions](/halo-notes/articles/assets/x-2127945353873768523/fig9.jpg)

## 二、六个规则模块拆解 / 2. The six rule modules, taken apart

<!-- bilingual:section -->

<!-- lang:zh -->

整套 Prompt 删去重复描述后拆分为六个模块。日常使用时，可以把第 2 至第 6 模块存入项目的规则文件，每次对话只发送第 1 模块；也可以复制第三节的合并版一次发送。

<!-- lang:en -->

Once the duplicated descriptions are removed, the whole prompt splits into six modules. In daily use you can keep modules 2 to 6 in the project's rules file and send only module 1 in each conversation, or copy the merged version in section 3 and send it in one go.

<!-- /bilingual:section -->

### 1. 改造边界与执行流程 / 1. Boundaries of change and the execution flow

```text
【改造边界与执行流程】
1. 改造边界：在现有代码库、技术栈、组件、设计变量和布局内修改。保留每个操作原有的功能、展示内容和最终落位，只修改状态之间的过渡过程。被操作元素变形并移入下一状态，禁止先消失再重现。禁止套用演示场景，不加手机外框、背景幕布、假数据或额外字体。未经询问，禁止新增第三方依赖或修改路由架构。
2. 盘点现状：先读取页面、路由、面板、抽屉、弹窗、菜单与列表代码，查明现有动画方案、时长曲线、弹簧参数、减弱动态效果逻辑及各端输入方式，用几句话汇报结果。
3. 诊断排序：按操作频率、用户迷失程度和改造成本，输出最多 10 条改造清单。每条包含：所在位置与触发端、当前表现、对应模式编号与延续元素、移动路径与时长曲线、价值评级、代码修改范围与风险。高频、易迷失、低成本的排在前面。输出清单后停下，询问我要实现哪几条并等待回复。
4. 逐条实现：针对选中的条目，结合当前平台说明实现方案，列出待修改文件，等待确认后再写代码。每次只改一条，完成后列出修改过的文件，并按验收清单逐项自检。
```

<!-- bilingual:section -->

<!-- lang:zh -->

直接让 AI 修改全站动画，AI 容易安装多余的第三方库、塞入测试假数据，或者改坏路由结构。这个模块锁死现有代码边界，要求 AI 先盘点现状、交出最多 10 条改造报告，等人工挑中编号并确认修改文件后，再逐处动工。

<!-- lang:en -->

Tell an AI to fix the animations across the whole site and it will happily install unnecessary third-party libraries, stuff in fake test data, or break the routing structure. This module locks the existing code boundary: the AI has to inventory the current state first and hand back at most 10 proposed changes, and only starts work item by item after a human picks the numbers and confirms which files to touch.

<!-- /bilingual:section -->

### 2. 八类连续过渡模式 / 2. The eight continuous transition patterns

```text
【八类连续过渡模式】
a. 页面导航：列表行标题延续为页面标题，行图片延展为头图，上一页标题收为返回按钮。页面滚动时，大标题收入顶栏并在控件行居中。返回时原路退回。
b. 卡片展开：卡片自身的外框、圆角与图片展开为正文视图或弹窗；标题保持同一行文字做字号缩放；其余内容在卡片展开大半后淡入。关闭或下拉时缩回原位置的同一张卡片。
c. 迷你条展开：迷你播放条、聊天悬浮球、上传下载胶囊或详情通知条展开为完整面板，封面、标题与主按钮移入新位置。面板保持不透明，底层页面缩放至 0.94 并压暗 30%。
d. 搜索与筛选：搜索框上移至顶栏，原页面标题退场，取消或关闭按钮滑入；输入时，匹配项从原位置滑向结果列表，其余项淡出。桌面端打开命令面板同理。
e. 数据摘要展开：数据卡片展开为图表、进度环展开为报告、缩略图展开为相册。微缩折线变成图表折线，卡片小柱延续为图表大柱，标签移入标题位，数字按比例放大，禁止重绘替换。
f. 控件打开面板：更多按钮、加号按钮、下拉框或日期框打开对应菜单或选择器时，面板自控件自身边角展开，展开大半后内部条目间隔 25ms 依次淡入，高亮块随光标或手指滑动。增删或移动条目时，目标项落入对应位置，其余项平移腾出空间，禁止跳变。
g. 标签栏切换：顶部标签、分段控件、底部栏与侧边导航共用一个选中胶囊。切换时胶囊前缘先走、后缘跟进，途中伸展，最长处高度压缩约 15%，到达后恢复落位；文字标签收起或展开，相邻项平移腾位，新内容从所选标签同侧进入。
h. 布局重排：网格切列表、排序、换位、插入、删除、展开与收起时，每个元素从旧坐标移向新坐标；跨行元素从原行末尾离开，从下一行开头进入，禁止斜穿网格。
```

<!-- bilingual:section -->

<!-- lang:zh -->

这个模块把八种常见跳转写成具体的元素对应表。AI 扫描代码时按 a 到 h 对号入座，明确哪行文字缩放、哪张图片延展、底层背景缩小多少比例，省去逐个页面口头描述的步骤。

<!-- lang:en -->

This module turns the eight common transitions into a concrete element-mapping table. When the AI scans the code it matches each spot to a through h, pinning down which line of text scales, which image stretches, and by how much the layer underneath shrinks — no need to describe every page by hand.

<!-- /bilingual:section -->

### 3. 动画渲染与时间参数 / 3. Rendering and timing parameters

```text
【动画渲染与时间参数】
1. 单一元素与属性：运动主体复用同一个元素，或由框架按 ID 匹配的共享元素。测量起点和终点矩形框，只用 transform 完成平移与缩放；禁止在触发页面重排的元素上为 width、height、top、margin 添加动画。
2. 淡入淡出时机：仅在起点存在的内容在前 25%–35% 进度内淡出；仅在终点存在的内容在位移完成 45%–55% 后淡入。变字号的文字直接缩放，禁止复制节点做交叉淡化。
3. 层级与圆角：展开面板保持不透明，禁止透出底层文字；运动元素在移动期间层级高于相邻元素，落位后恢复原层级。圆角半径按产品圆角曲线过渡，嵌套图形保持等距内边距与同心圆角。
4. 时长与曲线：展开与收起采用快起慢收曲线 cubic-bezier(.32, .72, 0, 1) 或产品现有弹簧参数。手机端：全屏展开 450–700ms，菜单与抽屉 350–500ms，选中胶囊移动 400–450ms。桌面端：时长取手机端的三分之二，键盘触发时再缩短。同屏内部位移使用 ease-in-out，列表交错间隔控制在 20–50ms。
5. 手势与打断：手指或光标拖拽时画面 1:1 跟随，被拖拽卡片同步缩小至 0.82；松手时继承释放速度，滑向更近的一端。动画中途触发新动作时从当前帧接管，禁止等待动画结束，禁止锁定输入。
```

<!-- bilingual:section -->

<!-- lang:zh -->

这组参数解决前端动画的三个常见问题：

<!-- lang:en -->

This set of parameters solves the three recurring problems in frontend animation:

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

防掉帧：修改宽高和外边距会让浏览器每一帧重新计算全页排版。先测量首尾位置，只用 transform 做平移和缩放，计算交给显卡完成，避免卡顿。

<!-- lang:en -->

**No dropped frames**: changing width, height and margins makes the browser recompute the whole page layout on every frame. Measure the start and end positions first, use only transform for translation and scaling, and let the GPU do the arithmetic so nothing stutters.

<!-- /bilingual:section -->

![防掉帧：设置列表改造前后，只用 transform 做动画 / No dropped frames: the settings list before and after, animated with transform only](/halo-notes/articles/assets/x-2127945353873768523/fig10.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

防重影：新旧内容同时渐变会叠在一起模糊不清。旧内容在前三分之一行程退场，新内容在过半后入场，过渡期间画面干净。

<!-- lang:en -->

**No ghosting**: cross-fading old and new content at the same time stacks them into a blur. The old content leaves within the first third of the journey and the new content enters after the halfway point, which keeps the frame clean during the transition.

<!-- /bilingual:section -->

![防重影：日历日程卡片切换前后 / No ghosting: calendar event cards before and after the switch](/halo-notes/articles/assets/x-2127945353873768523/fig11.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

防锁死：动画播放中途不锁定点击。用户点错页面按返回时，动画从当前位置原路退回，不需要等上一轮动画播完。

<!-- lang:en -->

**No input lock**: clicks are never locked while an animation plays. If the user hits the wrong page and goes back, the animation retraces from its current position instead of waiting for the previous run to finish.

<!-- /bilingual:section -->

![防锁死：项目列表在动画中途点击后立即反向 / No input lock: the project list reverses at once when tapped mid-animation](/halo-notes/articles/assets/x-2127945353873768523/fig12.jpg)

### 4. 手机端与桌面端差异 / 4. Where phones and desktops differ

```text
【手机端与桌面端差异】
1. 手机端：侧滑返回、下拉关闭手势与点击按钮驱动同一套动画，每一帧遵守安全区域边界。
2. 桌面端：幅度更小、速度更快。卡片或列表行展开为侧边面板或弹窗，从原卡片生长为目标面板，禁止缩放整个应用窗口。鼠标悬停禁止触发布局位移。动画进行中保持点击热区留在原位，确保连续点击命中目标。分栏视图只在变化的分栏内部执行动画。
3. 静态豁免：调整窗口大小与响应式断点切换不属于转场，禁止添加动画。
```

<!-- bilingual:section -->

<!-- lang:zh -->

电脑屏幕面积大、鼠标移动距离短。把手机端的全屏缩放照搬到桌面端，放大整个软件窗口会晃眼，动画时长也偏慢。这条规则把桌面端时长缩短三分之一，限制动画只在侧边栏或局部弹窗内发生，并关掉拉拽窗口边缘时的多余动画。

<!-- lang:en -->

A computer screen is large and the mouse travels a short distance. Copying the phone's full-screen zoom onto the desktop — scaling the whole app window — is dizzying, and the durations feel sluggish. This rule cuts desktop durations by a third, confines the animation to a sidebar or a local dialog, and switches off the gratuitous animation you get when dragging a window edge.

<!-- /bilingual:section -->

![桌面端与手机端差异：桌面只在侧边栏内过渡，手机为全屏过渡 / Desktop vs. phone: the transition stays inside the sidebar on desktop and goes full-screen on the phone](/halo-notes/articles/assets/x-2127945353873768523/fig13.jpg)

### 5. 无障碍与验收清单 / 5. Accessibility and the acceptance checklist

```text
【无障碍与验收清单】
1. 减弱动态效果：用户开启系统减弱动态效果时，移除位移与缩放，只保留状态切换与约 150ms 的淡入淡出。
2. 无障碍支持：打开新状态后焦点移至标题或首个控件，关闭后焦点退回触发元素；屏幕阅读器保持原有播报逻辑。
3. 逐项自检：首帧与末帧同真实静止状态重合，运动元素交接回真实元素时无像素跳变；测试长文本、短文本、缺图、首项、末项、空列表与滚动后的列表；测试快速连点、动画中途返回、手势拖到一半取消；核对手机与桌面布局、亮暗色模式、减弱动态效果、键盘操作与屏幕阅读器；静止画面与改造前一致，原有测试全部通过。
```

<!-- bilingual:section -->

<!-- lang:zh -->

动画写完常出现首尾帧错位一两个像素，或者遇到超长标题、缺图时破版。这份清单要求 AI 每改完一处代码都用极端数据核对，同时处理系统“减弱动态效果”开关与键盘焦点转移。

<!-- lang:en -->

Finished animations often land a pixel or two off between the first and last frame, or break the layout on an extremely long title or a missing image. This checklist requires the AI to check every change against extreme data, and to handle the system Reduce Motion switch and keyboard focus transfer at the same time.

<!-- /bilingual:section -->

![无障碍对比：标准动态与减弱动态效果 / Accessibility: standard motion versus Reduce Motion](/halo-notes/articles/assets/x-2127945353873768523/fig14.jpg)

### 6. 平台实现方案 / 6. Implementation per platform

```text
【平台实现方案】
1. Web 端：核对版本后优先使用 View Transitions API，为共享元素设置 view-transition-name，覆盖同文档与跨文档切换，不支持的环境降级为直接更新。其余场景使用 FLIP 机制：测量初态、执行变更、测量末态、用 transform 反向过渡，可复用 Motion 的 layout 与 layoutId、Svelte 的 flip 与 crossfade、Vue 的 TransitionGroup。路由页面从路由导航钩子启动过渡。
2. iOS 端：SwiftUI 同视图共享元素用 matchedGeometryEffect；iOS 18 及以上版本的 Push 和 Sheet 用 navigationTransition(.zoom(sourceID:in:)) 配合 matchedTransitionSource。UIKit 在 iOS 18 用 preferredTransition = .zoom；支持手势打断的自定义转场用 UIViewControllerAnimatedTransitioning 配合 UIViewPropertyAnimator。
3. Android 端：Compose 使用 SharedTransitionLayout 配合 Modifier.sharedElement 与 sharedBounds、AnimatedContent、列表项 Modifier.animateItem，手势返回接入 Predictive Back；View 体系使用 MaterialContainerTransform 与共享元素转场。
4. Flutter：跨路由共享元素用 Hero，卡片展开页面用 animations 包的 OpenContainer，布局重排用 AnimatedList 与隐式动画。
5. 桌面端应用：Electron 与 Tauri 采用 Web 端方案，Tauri 需在系统 WebView 中实测 View Transitions 兼容性并保留降级；原生桌面应用按相同的坐标测量与插值规则调用各自平台的原生动画接口。
```

<!-- bilingual:section -->

<!-- lang:zh -->

不同技术栈有各自的官方共享元素接口。指定标准 API 能防止 AI 手写定时器算坐标。实际放入项目时，只保留你当前项目用到的那一条即可。

<!-- lang:en -->

Each stack has its own official shared-element API. Naming the standard API keeps the AI from hand-rolling timers to compute coordinates. When you actually put this into a project, keep only the one line your project uses.

<!-- /bilingual:section -->

![平台实现方案配图：画廊网格中的共享元素过渡 / Platform notes: shared-element transitions in a photo grid](/halo-notes/articles/assets/x-2127945353873768523/fig1.jpg)

## 三、完整合并版 Prompt / 3. The complete merged prompt

<!-- bilingual:section -->

<!-- lang:zh -->

在Cindy或Claude Code中开启对话，复制下面整段内容发送：

<!-- lang:en -->

Open a conversation in Cindy or Claude Code and paste the whole block below:

<!-- /bilingual:section -->

```text
# 界面连续性动画改造规范

## 1. 改造边界与执行流程
- 改造边界：在现有代码库、技术栈、组件、设计变量和布局内修改。保留每个操作原有的功能、展示内容和最终落位，只修改状态之间的过渡过程。被操作元素变形并移入下一状态，禁止先消失再重现。禁止套用演示场景，不加手机外框、背景幕布、假数据或额外字体。未经询问，禁止新增第三方依赖或修改路由架构。
- 盘点现状：先读取页面、路由、面板、抽屉、弹窗、菜单与列表代码，查明现有动画方案、时长曲线、弹簧参数、减弱动态效果逻辑及各端输入方式，用几句话汇报结果。
- 诊断排序：按操作频率、用户迷失程度和改造成本，输出最多 10 条改造清单。每条包含：所在位置与触发端、当前表现、对应模式编号与延续元素、移动路径与时长曲线、价值评级、代码修改范围与风险。高频、易迷失、低成本的排在前面。输出清单后停下，询问我要实现哪几条并等待回复。
- 逐条实现：针对选中的条目，结合当前平台说明实现方案，列出待修改文件，等待确认后再写代码。每次只改一条，完成后列出修改过的文件，并按第 5 节逐项自检。

## 2. 八类连续过渡模式
- a. 页面导航：列表行标题延续为页面标题，行图片延展为头图，上一页标题收为返回按钮。页面滚动时，大标题收入顶栏并在控件行居中。返回时原路退回。
- b. 卡片展开：卡片自身的外框、圆角与图片展开为正文视图或弹窗；标题保持同一行文字做字号缩放；其余内容在卡片展开大半后淡入。关闭或下拉时缩回原位置的同一张卡片。
- c. 迷你条展开：迷你播放条、聊天悬浮球、上传下载胶囊或详情通知条展开为完整面板，封面、标题与主按钮移入新位置。面板保持不透明，底层页面缩放至 0.94 并压暗 30%。
- d. 搜索与筛选：搜索框上移至顶栏，原页面标题退场，取消或关闭按钮滑入；输入时，匹配项从原位置滑向结果列表，其余项淡出。桌面端打开命令面板同理。
- e. 数据摘要展开：数据卡片展开为图表、进度环展开为报告、缩略图展开为相册。微缩折线变成图表折线，卡片小柱延续为图表大柱，标签移入标题位，数字按比例放大，禁止重绘替换。
- f. 控件打开面板：更多按钮、加号按钮、下拉框或日期框打开对应菜单或选择器时，面板自控件自身边角展开，展开大半后内部条目间隔 25ms 依次淡入，高亮块随光标或手指滑动。增删或移动条目时，目标项落入对应位置，其余项平移腾出空间，禁止跳变。
- g. 标签栏切换：顶部标签、分段控件、底部栏与侧边导航共用一个选中胶囊。切换时胶囊前缘先走、后缘跟进，途中伸展，最长处高度压缩约 15%，到达后恢复落位；文字标签收起或展开，相邻项平移腾位，新内容从所选标签同侧进入。
- h. 布局重排：网格切列表、排序、换位、插入、删除、展开与收起时，每个元素从旧坐标移向新坐标；跨行元素从原行末尾离开，从下一行开头进入，禁止斜穿网格。

## 3. 动画渲染与时间参数
- 单一元素与属性：运动主体复用同一个元素，或由框架按 ID 匹配的共享元素。测量起点和终点矩形框，只用 transform 完成平移与缩放；禁止在触发页面重排的元素上为 width、height、top、margin 添加动画。
- 淡入淡出时机：仅在起点存在的内容在前 25%–35% 进度内淡出；仅在终点存在的内容在位移完成 45%–55% 后淡入。变字号的文字直接缩放，禁止复制节点做交叉淡化。
- 层级与圆角：展开面板保持不透明，禁止透出底层文字；运动元素在移动期间层级高于相邻元素，落位后恢复原层级。圆角半径按产品圆角曲线过渡，嵌套图形保持等距内边距与同心圆角。
- 时长与曲线：展开与收起采用快起慢收曲线 cubic-bezier(.32, .72, 0, 1) 或产品现有弹簧参数。手机端：全屏展开 450–700ms，菜单与抽屉 350–500ms，选中胶囊移动 400–450ms。桌面端：时长取手机端的三分之二，键盘触发时再缩短。同屏内部位移使用 ease-in-out，列表交错间隔控制在 20–50ms。
- 手势与打断：手指或光标拖拽时画面 1:1 跟随，被拖拽卡片同步缩小至 0.82；松手时继承释放速度，滑向更近的一端。动画中途触发新动作时从当前帧接管，禁止等待动画结束，禁止锁定输入。

## 4. 手机端与桌面端差异
- 手机端：侧滑返回、下拉关闭手势与点击按钮驱动同一套动画，每一帧遵守安全区域边界。
- 桌面端：幅度更小、速度更快。卡片或列表行展开为侧边面板或弹窗，从原卡片生长为目标面板，禁止缩放整个应用窗口。鼠标悬停禁止触发布局位移。动画进行中保持点击热区留在原位，确保连续点击命中目标。分栏视图只在变化的分栏内部执行动画。
- 静态豁免：调整窗口大小与响应式断点切换不属于转场，禁止添加动画。

## 5. 无障碍与验收清单
- 减弱动态效果：用户开启系统减弱动态效果时，移除位移与缩放，只保留状态切换与约 150ms 的淡入淡出。
- 无障碍支持：打开新状态后焦点移至标题或首个控件，关闭后焦点退回触发元素；屏幕阅读器保持原有播报逻辑。
- 逐项自检：首帧与末帧同真实静止状态重合，运动元素交接回真实元素时无像素跳变；测试长文本、短文本、缺图、首项、末项、空列表与滚动后的列表；测试快速连点、动画中途返回、手势拖到一半取消；核对手机与桌面布局、亮暗色模式、减弱动态效果、键盘操作与屏幕阅读器；静止画面与改造前一致，原有测试全部通过。

## 6. 平台实现方案
- Web 端：核对版本后优先使用 View Transitions API，为共享元素设置 view-transition-name，覆盖同文档与跨文档切换，不支持的环境降级为直接更新。其余场景使用 FLIP 机制：测量初态、执行变更、测量末态、用 transform 反向过渡，可复用 Motion 的 layout 与 layoutId、Svelte 的 flip 与 crossfade、Vue 的 TransitionGroup。路由页面从路由导航钩子启动过渡。
- iOS 端：SwiftUI 同视图共享元素用 matchedGeometryEffect；iOS 18 及以上版本的 Push 和 Sheet 用 navigationTransition(.zoom(sourceID:in:)) 配合 matchedTransitionSource。UIKit 在 iOS 18 用 preferredTransition = .zoom；支持手势打断的自定义转场用 UIViewControllerAnimatedTransitioning 配合 UIViewPropertyAnimator。
- Android 端：Compose 使用 SharedTransitionLayout 配合 Modifier.sharedElement 与 sharedBounds、AnimatedContent、列表项 Modifier.animateItem，手势返回接入 Predictive Back；View 体系使用 MaterialContainerTransform 与共享元素转场。
- Flutter：跨路由共享元素用 Hero，卡片展开页面用 animations 包的 OpenContainer，布局重排用 AnimatedList 与隐式动画。
- 桌面端应用：Electron 与 Tauri 采用 Web 端方案，Tauri 需在系统 WebView 中实测 View Transitions 兼容性并保留降级；原生桌面应用按相同的坐标测量与插值规则调用各自平台的原生动画接口。
```

## 四、实操步骤 / 4. Step-by-step practice

<!-- bilingual:section -->

<!-- lang:zh -->

1. 发送规范获取清单：在项目根目录启动 AI 编程工具，粘贴完整合并版 Prompt，等待 AI 读取代码并输出前 10 条改造清单。
2. 挑出两三条先做：从排在最前面的高价值、低成本条目里挑出 2 到 3 项，回复对应编号，核对 AI 列出的待修改文件后让它逐个修改。
3. 运行程序做三项检查：每改完一条，打开界面测试三个动作——慢速拖拽检查首尾交接处有无闪跳，动画播到一半点返回检查能否中途退回，打开系统“减弱动态效果”开关检查位移是否关闭。检查通过后提交代码，继续下一条。

<!-- lang:en -->

1. Send the spec and get the list: start your AI coding tool in the project root, paste the full merged prompt, and wait for the AI to read the code and output the top 10 changes.
2. Pick two or three to start with: from the high-value, low-cost items ranked at the top, choose 2 or 3, reply with their numbers, check the files the AI lists, and let it edit them one by one.
3. Run the app and do three checks: after each item, open the interface and try three things — drag slowly to see whether the hand-off between the first and last frame jumps, press back halfway through an animation to see whether it reverses mid-flight, and switch on the system Reduce Motion setting to see whether the movement is gone. Commit once the checks pass, then continue with the next item.

<!-- /bilingual:section -->
