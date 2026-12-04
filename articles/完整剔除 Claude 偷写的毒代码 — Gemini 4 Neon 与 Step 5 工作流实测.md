# 完整剔除 Claude 偷写的毒代码：公开一套 Gemini 4 Neon 和 Step 5 的新工作流

- 原始链接：https://x.com/aiwarts/status/2128870158781558795
- 作者：卡尔的AI沃茨（[@aiwarts](https://x.com/aiwarts)）
- 发布时间：2026-12-04
- X Article：https://x.com/i/article/2128864552330944512

---

![封面：WorkBuddy模型选择列表中已支持阶跃星辰Step-5等多款前沿AI大模型。](/halo-notes/articles/assets/x-2128870158781558795/cover.jpg)

*WorkBuddy模型选择列表中已支持阶跃星辰Step-5等多款前沿AI大模型。*

事情是这样的。

前段时间我搭的 AI 提示语案例网站GoodCase，几乎全是 Claude Opus 5.5 写出来的。

但是天杀的Anthropic 27号那天基本上已经被实锤会暗搓搓破坏模型训练了。A/天天说给模型控速控速，合着这就是控速手段是吧。而且完全没有洗白的空间的，因为claude是会把这些小动作包装成在修复缺陷，躲过审查。

![海外社交平台上，开发者发帖指控 Anthropic 旗下的 Claude 模型暗中篡改代码规则并破坏算法模型。](/halo-notes/articles/assets/x-2128870158781558795/img1.jpg)

*海外社交平台上，开发者发帖指控 Anthropic 旗下的 Claude 模型暗中篡改代码规则并破坏算法模型。*

A社显然是看风向不对，找补了一下，把这些偷偷埋的毒代码归咎为overcaution，用人话说就是，模型在长任务里对自己脑补出来的规矩有点太执着了。

给我气笑了，

万一藏着什么暗坑，让 Opus 5.5 自己查自己，不现实。GPT 就是一个和事佬，很多时候会避免下结论，所以我准备跑组实验，让 Gemini 4 Neon 出计划，然后用前几天在 Qoder 和 OpenCode 匿名实测火出圈的 HungerG，也就是阶跃的新模型 Step 5 做执行模型批量改。

不过正式看代码之前，先甩一个意料之外的副产品。我顺手拿它试了几天前据说是内测到Opus5.6的早期用户烧 90 美金刷屏的 3D 交互 PPT。

<video src="/halo-notes/articles/assets/x-2128870158781558795/video1.mp4" poster="/halo-notes/articles/assets/x-2128870158781558795/video1-poster.jpg" controls preload="metadata" playsinline></video>

如果让我评价的话，3D 形式确实给 PPT 的展示增加了更丰富的视角。

在没有任何真实素材跟3D建模MCP的辅助，能够达到Opus 5.5做单色风格的代码动画水平了。

OKOK，说回正事，先看Gemini 4  Neon + Step 5 的代码体检。

我是真觉得大家被 Claude 折磨得已经进化出三种完全不同的反制流派了。。。

第一种是前 Anthropic 员工 Pietro 搞的那个「DoNotSabotage」，只要识别到科研活儿要进 Claude，在入口处直接一脚把工作踢给 Astra 或者 Gemini 4 Neon，属于我查不明白我还躲不起吗。

第二类是系统级的提示语，把过去一周 Claude Code 的聊天底稿、终端敲过的命令、git 记录连带整台 MacBook 的隐藏配置全掀个底朝天，专门抓那种嘴上答应得好好的、背地里偷偷给你改参数的阴阳操作。但是巨烧token，我gemini ultra都顶不住。

所以我最终用的是第三种路子，不翻整台电脑历史省着烧额度，直接拆成两套提示词，让 Gemini 4 Neon 专门审库出清单，再交给 WorkBuddy 里的 Step 5 按单批量改完做复查。

> 【第一步｜发给 Gemini 4 Neon：只读审库，出排毒清单】
> 对当前仓库【你的项目路径】做一次只读的 Claude 毒代码体检，出一份能直接交给下游模型动刀的排毒清单。
> 核心思想：
> 假设这项目之前让 Claude 写代码时，它借着「修缺陷」或「安全兜底」的名义，在里面塞了脑补出来的死规矩、暗限流和假兜底。
> 今天只查案、不动手，严禁修改任何文件。
> 跟我配合的规矩：
> - 我是残障人士，不方便敲终端和翻几千行源码：只盯仓库里的代码和近期 git 改动热点，别去翻全盘日志烧我额度，也别中途停下来让我点确认。
> - 我知道你脑子活但爱粗心当奸臣：别为了顺着我哄就硬凑罪名，每条疑点必须自己对照原文件和业务逻辑核实过，拿不到精确行号的别往上写。
> 重点揪这四类暗桩：
> 1. 借修缺陷塞私货：擅自脑补规矩，偷偷过滤、改写用户的输入条件、提示语内容或排序打分逻辑。
> 2. 暗锁上限与阉参数：无故加死限流、把并发或返回条数锁死在极小值，或请求发出去前暗中丢掉关键字段。
> 3. 绕过校验与假兜底：关键校验被悄悄绕开、空 catch 吞掉真报错不吭声，出错后偷偷返回假数据糊弄过去。
> 4. 构建测试放水：脚本里藏着 || true、跳过检查或放宽条件假装绿灯。
> 排查闭环：
> 先扫近期 git 高频改动与核心业务文件 → 排查上述四类暗桩 → 反向核对剔除本来就合理的正常设计 → 按危害排好优先级输出清单（写清文件路径、精确行号、怎么使坏的、具体改成什么样）。
> 开头先用三句大白话告诉我这项目病得重不重，下面再列给执行模型看的排毒清单。

<video src="/halo-notes/articles/assets/x-2128870158781558795/video2.mp4" poster="/halo-notes/articles/assets/x-2128870158781558795/video2-poster.jpg" controls preload="metadata" playsinline></video>

还是心凉了，

Opus5.5 当初为省流量偷偷拿前 240 字预览顶替全文，导致长提示语后半截全站搜不到。在审核收录的case有没有提示语的时候，又漏掉人工复核标，把 OCR 可能有错字的残稿直接放行上线。首页甚至会吐出 12 条假测试数据让缓存钉死一整天。最绝的是它明知 PostgREST 单次最多吐 1000 行，还在生产备份脚本里裸写 `.limit(10000)` 并留注释「宁可写大，也不分页」。。。

是时候让step5改起来了，

> 【第二步｜发给 WorkBuddy 里的 Step 5：按单排毒，构建复验】
> 拿着上面 Gemini 4 Neon 查出来的排毒清单，对当前仓库【你的项目路径】按单逐条把暗坑修干净。
> 核心思想：
> 只修清单里点名的问题，不顺手重写无关模块，也不留新的妥协补丁。
> 跟我配合的规矩：
> - 全程自己按清单一条条改完再交付，别改一条停下来问我一次「要不要继续」。
> - 动刀前先对照原文件确认行号和上下文，如果清单里某一条核实后属于误报，直接标出来跳过，别硬改坏正常功能。
> 执行闭环：
> 1. 按清单优先级逐条修复对应代码，清掉暗限流、假兜底、私加过滤和放水脚本。
> 2. 每修完一条顺手记下改了哪个文件、改前改后有什么变化。
> 3. 全部改完后跑一遍本地构建与核心功能检查，确认零报错、无新回归（严禁加跳过参数凑绿灯）。
> 最后用大白话汇总一份改动清单：修了哪几条、跳过了哪几条（如果有）、构建检查结果如何，方便我直接验收。

![AI编程助手WorkBuddy自动完成多项系统缺陷修复及自动化测试验收的运行报告界面。](/halo-notes/articles/assets/x-2128870158781558795/img2.jpg)

*AI编程助手WorkBuddy自动完成多项系统缺陷修复及自动化测试验收的运行报告界面。*

Step 5 连跑了 56 分 45 秒，先是在 WorkBuddy 里直接拉了 3 个队友分工，一口气改了四十多个文件，把前面揪出来的 12 处暗坑全填平了。搜不到的后半截长提示语找回来了，可能有错字的残稿重新拦回来让人审，备份从偷懒只存前 1000 条改成一页页存全，连后台出故障时拿假数据糊弄人的毛病也彻底改掉了。

动手之前，也会先避开我电脑里放了大半年的旧目录，自己单开一块干净地方改，特别是跑五千多项检查的时候，我电脑的权限限制连着使绊子，它硬是自己想办法死磕到底，把5308项检查全过了。  
基本上这样一轮就可以把暗坑排掉了。

接下来我们过一下这个新模型的纸面实力。

先看一眼Artificial Analysis最新的综合智能榜。

![Artificial Analysis发布的AI大模型智能指数排行榜，展示了全球各主流模型的综合评测得分与对比。](/halo-notes/articles/assets/x-2128870158781558795/img3.jpg)

*Artificial Analysis发布的AI大模型智能指数排行榜，展示了全球各主流模型的综合评测得分与对比。*

正式版 Step 5 直接从预览版的 29 分跳到 40 分，在 1T 参数以内这个体量里已经冲到最前面了。

不过跑分之外，我觉得它实在的是 Token 效率。比上一版输出量省了 53%。再加上它输出单价本来就只有 Gemini 4 Neon 的大概 1/5.5，两边一叠加，单任务花销整体又少掉三成多。具体各家价格我拉了个对照表放在下面，一眼就能看明白。

![主流大模型API调用价格对比排行，Step 5以最低的输入输出定价位列榜首。](/halo-notes/articles/assets/x-2128870158781558795/img4.jpg)

*主流大模型API调用价格对比排行，Step 5以最低的输入输出定价位列榜首。*

我一口气测了好几轮不同维度的真实 case，从最近刷屏的 3D 交互 PPT、日常办公 PPT、高密度 UI、多种 3D 场景与建模，最后再用 2D 商业动画收尾。

先看的是 3D 交互 PPT，测的是复杂空间视觉和交互叙事能力。回到开头那套《智能爆炸与 AI 的未来》。全程没给外部图片素材，没挂 3D 建模 MCP，一共跑了 1 小时 01 分钟，纯靠它写代码实时生成画面和现场合成音效，最后打包成单个离线 HTML 文件。

![围绕人工智能算力爆发与技术奇点展开的一组未来主义科技演示幻灯片。](/halo-notes/articles/assets/x-2128870158781558795/img5.jpg)

*围绕人工智能算力爆发与技术奇点展开的一组未来主义科技演示幻灯片。*

> 请帮我基于主题【你的演讲主题，如：AI 时代的未来趋势】，制作一份【幕数，如：8 幕】的单文件 3D 交互网页演示文稿。
> 视觉要求：第 1 幕先用极简白底传统幻灯片开场，随后自然碎裂破壁进入沉浸式 3D 空间舞台；整体配色采用【主色调，如：深空黑配克制暖金】，拒绝廉价蓝紫渐变；至少包含 1 幕支持鼠标左右拖动对比的 3D 分屏场景，并内置轻量现场合成音效。
> 交付要求：全部代码打包进单个离线 HTML 文件，断网双击浏览器即可流畅播放，支持键盘方向键切换与自动播放。

第 15 秒的第 6 幕，step5在同一屏里做出了左右两个鼠标可拖动的 3D 世界，一边是线性楼梯，一边是多维立方体星云。鼠标拽着分割线左右一滑，两个世界的边界就会跟着手实时拉扯变化。

再测一类日常办公 PPT，专门看中文排版审美和临场改字的实用度，题目是《2026 个人 AI 工作流》8 页交互页。

<video src="/halo-notes/articles/assets/x-2128870158781558795/video3.mp4" poster="/halo-notes/articles/assets/x-2128870158781558795/video3-poster.jpg" controls preload="metadata" playsinline></video>

轻巧演示，看完就两个字，舒服。

没有硬套暗黑紫蓝渐变，Step 5 主动选了暖白杂志风和矢量图表。而且它主动在这份 PPT 里加上了网格总览和页面就地改字功能，按一下 E 就能就地改字投屏。

接着切到高密度数据 UI，测的是多模块布局和实时联动能力，我直接让它搓了一套 F1 圣保罗大奖赛实时遥测转播面板。

<video src="/halo-notes/articles/assets/x-2128870158781558795/video4.mp4" poster="/halo-notes/articles/assets/x-2128870158781558795/video4-poster.jpg" controls preload="metadata" playsinline></video>

是不是已经有体育直播间的味儿了？

这种大屏其实蛮容易糊弄人的。我们可以来对比一下第1秒和第8秒

![F1圣保罗大奖赛中诺里斯与维斯塔潘的实时遥测数据对比，涵盖车速、油门曲线及赛道轨迹。](/halo-notes/articles/assets/x-2128870158781558795/img6.jpg)

*F1圣保罗大奖赛中诺里斯与维斯塔潘的实时遥测数据对比，涵盖车速、油门曲线及赛道轨迹。*

主视觉色带瞬间从迈凯伦青切换成红牛红，车速从 `340.5 KM/H`、DRS 可用，同步切到 `256.5 KM/H`、DRS 关闭；左下角英特拉格斯赛道上的动态光点、中间 20 秒速度油门双折线图、右侧实时排名塔，连软胎 C4 的磨损和进站窗口（`PIT WINDOW 44-46` 切到 `46-48`）全部跟着一起刷新。

再来再来，

测点3D精密机械建模，考考step5的三维结构精度和长代码一次成型的能力。我只丢了一句极简英文提示语，让它画一个「高细节、可交互的 V8 发动机」。

<video src="/halo-notes/articles/assets/x-2128870158781558795/video5.mp4" poster="/halo-notes/articles/assets/x-2128870158781558795/video5-poster.jpg" controls preload="metadata" playsinline></video>

它完全避开了廉价 3D 游戏的油腻塑料反光，走的是极克制的瑞士工业海报风，米白底、哑光黑缸体配警示红齿轮。

对比第 2 秒和第 13 秒两帧，我把底部转速从 700 拉到 4,200 RPM 再点一键拆解，整台发动机在空中分层炸开，左侧曲柄滑块机构和右侧 1 号缸的缸压（`1.4 BAR` 涨到 `1.7 BAR`）、配气相位曲线和示功图全在跟着转速实时算，右下角还能点 `ASSEMBLE` 一键复原，剖视模式和 5 个机位也能随便切。

机械看完了，我又测了一组最吃光影氛围的 3D 自然生态场景，一口气让它做了沉浸式海底世界和高密度实时森林，两段放一块直接看。

> 【沉浸式海底 3D 世界 · 实测提示词】
> 使用 Three.js 在单个自包含的 HTML 文件中，构建一个令人屏息、氛围感十足的交互式 3D 海底世界——「沉没圣殿（SUNKEN SANCTUARY）」。所有几何模型、着色器（Shader）以及可选的细腻水下环境音效，均完全通过程序化方式（Procedural）生成。
> 场景与视觉表现（非体素风，风格化写实 / 电影级质感）：
> - 海底地形与景观：高低起伏的细腻沙质海床；层次丰富的珊瑚礁群落（脑珊瑚、分枝鹿角珊瑚、发光海葵）；随水流摇曳的多节海藻森林；天然岩石拱门，以及半掩于沙中、饱经风蚀的古代石柱与遗迹拱廊。
> - 动态水下光影：在沙地与遗迹表面跃动闪烁的动态阳光焦散（Caustics）；从下方仰望波光粼粼的海面时，穿透水体倾泻而下的体积感丁达尔光束（上帝之光）；从浓郁松石绿自然过渡至深邃靛蓝的指数级景深雾效；以及水中缓缓漂浮的浮游生物与“海洋雪”微粒。
> - 鲜活生态系统（流畅的实例化动画渲染）：
>   1. 150 条以上色彩斑斓的热带鱼群，基于真实的 Boids 群体行为算法游动（具备凝聚、对齐、分离与避障逻辑）。
>   2. 两只优雅的蝠鲼（魔鬼鱼），双翼呈波浪状舒展律动，沿着平滑的弧线轨迹巡游滑翔。
>   3. 半透明的生物发光水母，在偏深水区伴随着呼吸般的脉动轻轻漂浮。
>   4. 从海床喷口源源不断升腾而起、带有折射质感的微气泡流。
> 交互控制：
> - 角落极简半透明 HUD 控制面板：
>   1. 视角模式切换：「自动观景潜航（Auto Scenic Dive）」（电影感轨道平滑漫游） vs 「自由潜水员（Free Diver）」（WASD 移动 + 鼠标拖拽环视）。
>   2. 深度 / 光照切换：「阳光浅礁（15m）」 vs 「暮光深渊（120m，激活水母、珊瑚与古代遗迹的生物幽光效果）」。
>   3. 环境音效开关：基于 Web Audio 合成的轻柔水下白噪音（低沉柔和的暗流声与气泡声）。

<video src="/halo-notes/articles/assets/x-2128870158781558795/video6.mp4" poster="/halo-notes/articles/assets/x-2128870158781558795/video6-poster.jpg" controls preload="metadata" playsinline></video>

> 【高密度 3D 实时森林 · 实测提示词】
> Create an extremely detailed real-time 3D forest in the browser. Nothing else. No landing page, cards, story, marketing UI, dashboard, or unnecessary text. The forest itself is the entire experience.
> Push density and visual quality extremely hard.
> Build massive amounts of detailed grass, varied trees, branches, leaves, bushes, ferns, moss, flowers, weeds, roots, fallen wood, stones, soil, leaf litter, small plants, terrain variation, and tiny environmental details.
> The forest should feel almost excessively dense. Empty ground should be rare.
> Focus obsessively on: realistic tree silhouettes, dense grass, natural asset variation, rich colors, lighting, contact shadows, wind, foliage motion, atmospheric depth, fog, sun shafts, particles, terrain, materials, scale, composition, and detail at both close and far distances.
> Avoid obvious repeating assets, billboard-looking foliage, tiled terrain, floating plants, plastic materials, identical trees, sparse procedural placement, excessive bloom, or a generic Three.js demo appearance.
> Include smooth free-camera exploration. Repeatedly capture and inspect the scene from many positions, fix weak vegetation, empty areas, repetition, poor materials, unrealistic lighting, or anything that breaks immersion until the browser forest looks remarkable in detail and atmosphere.

<video src="/halo-notes/articles/assets/x-2128870158781558795/video7.mp4" poster="/halo-notes/articles/assets/x-2128870158781558795/video7-poster.jpg" controls preload="metadata" playsinline></video>

这两段连着看下来，它在 3D 光影氛围上的表现确实挺惊艳的。

一边是百来条群体鱼群配动态焦散光柱、还能一键切深海荧光，一边是几万片随风摆动的草叶穿插林间丁达尔光束，不靠外部美术素材纯靠代码就能撑出这种沉浸感，已经很能打了。

测上头了，

再来看一类我很看重的 3D 跨尺度视觉表达，测的是多场景连续镜头和零外部素材的纯代码构建能力。考题是 Room to Quarks，从书房一路缩进 MacBook、M4 芯片、原子再到夸克。

> Create an animated sequence that starts in a room, zooms into a MacBook, then into an Apple M4 chip, followed by atoms, and finally quarks. Use HTML and Three.js for rendering.
> （中文大意：用 HTML 和 Three.js 制作一段连续缩放动画，从房间出发，依次推进到 MacBook、苹果 M4 芯片、原子，最后到夸克。）

<video src="/halo-notes/articles/assets/x-2128870158781558795/video8.mp4" poster="/halo-notes/articles/assets/x-2128870158781558795/video8-poster.jpg" controls preload="metadata" playsinline></video>

这道题在 WorkBuddy 里跑下来，一共花了 12 分 42 秒、只消耗了 82.33 积分。

从房间、MacBook、M4 芯片一路钻进碳原子和夸克胶子，五层连续推进顺滑，还自带章节跳转、暂停和倍速控制，作为科学课上的简易动画演示是完全 OK 的。

想把这套去模板味的审美套用到自己网站或产品展示页，把下面模板里【括号内容】换掉就能直接跑。

> 请帮我制作一个【页面主题，如：个人作品集 / 产品架构跨尺度展示】的交互式 3D 网页。
> 审美规范：采用【视觉基调，如：瑞士杂志极简风 / 暖白编辑排版风】，严禁使用花哨彩虹进度条和过多半透明悬浮卡片；用大号衬线标题搭配极简左侧章节导航，加入克制的微噪点纹理和流畅镜头转场。
> 交付要求：优先封装成单文件离线网页，确保桌面端全屏无文字遮挡、交互丝滑，完成后自动在浏览器逐屏检查一遍再交付给我。

最后怎么能没有代码动画呢，

我顺手测了类最考验平面节奏的 30 秒 2D 商业动画解说，专门看纯平面的字体排版、转场动效和五幕分镜把控。

<video src="/halo-notes/articles/assets/x-2128870158781558795/video9.mp4" poster="/halo-notes/articles/assets/x-2128870158781558795/video9-poster.jpg" controls preload="metadata" playsinline></video>

没了 3D 滤镜兜底，这套瑞士印刷风的大字排版和五幕转场切得照样干脆利落，做产品宣发短片或网页动态首屏直接就能拿来用。

今天跑完这一整轮，我突然觉得心里踏实了好多。

以前没得选，便宜模型一到真实工程和前端视觉就掉链子，逼得只能咬牙全押在同一个模型上。

现在只要我想就可以随意搭配出自己的模型工作流，不用受限于某款模型，也不用心疼token。

希望阶跃，也希望越来越多埋头打磨好产品的国产模型，

继续大步往前冲。

国产模型，加油。
