# 把 Google Flow 写成开源 Skill：13 分钟量产 4K 无缝动态壁纸 / I Turned Google Flow Into an Open-Source Skill: Mass-Producing 4K Seamless Live Wallpapers in 13 Minutes

- 原始链接：https://x.com/ddjcxx/status/2131237757767102785
- 作者：硅基废话 DDJCXX（@ddjcxx）
- 发布时间：2026-12-11
- X Article：有

---

![实测成品动态壁纸画面：逆光金发花冠蝴蝶少女（wall_01）静帧 / Poster frame of the tested live wallpaper: the backlit blonde girl with flower crown and butterflies (wall_01)](/halo-notes/articles/assets/flow-live-wallpaper/cover.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

很多开了 Google One Pro 或 Ultra 订阅的人，账户里每个月白送几千上万的Google Flow 积分，最后全在月底清零过期。

一半人偶尔点进去生成两段 8 秒视频，结果镜头乱晃、画面漂移、自带环境杂音，播到第 8 秒直接跳回第 0 秒硬切——根本没法当桌面壁纸。

另一半人想批量做一组高清动态壁纸，结果手工上传、写防晃词、逐条排队、盯着 4K 超分等两分钟、下载完再进剪辑软件静音做循环，折腾两张就劝退了。

所以我把整条路径跑通，封装成了一个 MIT 协议开源的 Antigravity Skill（flow-live-wallpaper-skill），直接推上了 GitHub：

扔进文件夹一句话，全自动跑完「16:9 出图/读图 → 锁镜头微动态提示词 → 操控 Google Flow 串行生成与 1080p/4K 超分 → 本地 FFmpeg 去音轨 + 1.2 秒隐形无缝循环」。

看 4 组本次实机跑通、ffprobe 逐项核验的真实硬数字：

- 端到端仅 13 分钟：从上传首张 1344×756 静态图，到本机落地 2 条 3840×2160 真 4K 无音轨无缝循环母片（6.75s / 24fps）+ 1 条 26.42s 连播合集，全程无需打开任何剪辑软件；

- 三档透明积分账本：实测 Google Flow 首帧模式（Frames · 16:9 · 8s）下，1080p 超分 0 积分免费；用 Veo 3.1 - Lite 最低 5 积分/条 就能出 1080p 动态壁纸，用默认推荐的 Omni 1.2 Flash 仅 24 积分/条，升真 4K 母片全流程 74 积分/条；

- 自带 6 大赛道 × 12 套开箱即用成对模板：覆盖光影二次元、吉卜力/新海诚风景、赛博雨夜、东方水墨、暗黑奇幻、Lo-Fi 治愈窗景，静图和锁镜头视频 Prompt 一一配对；

- 6 个一线踩坑全部写进 Skill 与脚本：连「Google Flow 动态 <input type="file"> 拦截喂图」「禁止并发超分」「剥离 140 kbps AAC 杂音轨」「4K 母片超 GitHub 100 MB 红线」都替你一次性填平。

<!-- lang:en -->

Many people on Google One Pro or Ultra subscriptions get thousands or tens of thousands of free Google Flow credits every month, and they all expire at the end of the month.

Half of them occasionally open it and generate a couple of 8-second videos, only to find shaky cameras, drifting scenes, and built-in ambient noise — plus a hard cut jumping from second 8 back to second 0 — completely unusable as desktop wallpapers.

The other half want to batch-produce a set of HD live wallpapers, but manual uploading, writing anti-shake prompts, queuing videos one by one, staring at the 4K upscale for two minutes, then downloading and opening editing software to strip audio and build loops — that grinds them down after two wallpapers.

So I ran the entire pipeline end to end, packaged it into an MIT-licensed open-source Antigravity Skill (flow-live-wallpaper-skill), and pushed it straight to GitHub:

Drop files into a folder, say one sentence, and everything runs automatically: "16:9 image generation/reading → locked-camera micro-motion prompts → driving Google Flow for serial generation and 1080p/4K upscaling → local FFmpeg audio stripping + 1.2-second invisible seamless loop."

Look at the four hard numbers from this real machine run, verified item by item with ffprobe:

- Just 13 minutes end to end: from uploading the first 1344×756 static image to landing two true-4K 3840×2160 silent seamless-loop masters (6.75s / 24fps) plus one 26.42s showcase reel locally — no editing software opened at any point;

- A transparent three-tier credit ledger: in Google Flow's frames mode (Frames · 16:9 · 8s), 1080p upscaling is free at 0 credits; Veo 3.1 - Lite at just 5 credits per video already yields a 1080p live wallpaper, the recommended Omni 1.2 Flash costs only 24 credits per video, and the full pipeline to a true 4K master is 74 credits per video;

- 6 theme categories × 12 ready-to-use paired templates out of the box: covering backlit anime portraits, Ghibli/Shinkai-style landscapes, cyberpunk rainy nights, Eastern ink wash, dark fantasy, and Lo-Fi healing window scenes, with still-image and locked-camera video prompts paired one-to-one;

- All 6 first-line pitfalls written into the Skill and its scripts: even "intercepting Google Flow's dynamic input[type=file] to feed images", "forbidding concurrent upscales", "stripping the 140 kbps AAC noise track", and "4K masters exceeding GitHub's 100 MB limit" are flattened for you once and for all.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

在这篇完整实操指南里，你会拿到：

- 完整开源仓库（MIT 协议，直接 git clone 开箱用）与 5 阶段全自动架构全景；

- 经 4K 实测验证的 「生图 5 法则 + 锁镜头微动态 4 段公式」（彻底治好 AI 视频爱推拉摇移的毛病）；

- Google One ULTRA 账号实测的 148 积分真账本 与 ffprobe 原片/成品参数实拍对比；

- 可直接复用的 FFmpeg 1.2 秒 xfade 隐形无缝循环源码 与 浏览器动态上传桥接代码；

- 3 条不画饼的下游落地与变现路径（桌面壁纸、横屏治愈/Lo-Fi 内容产线、以及 9:16 竖屏扩展的客观边界）。

全篇干货密度极高，建议先点书签收藏，装 Skill 或写 FFmpeg 脚本时随时翻回来直接抄。

<!-- lang:en -->

In this complete hands-on guide, you will get:

- The complete open-source repository (MIT license, ready to use with a plain git clone) and the full picture of its 5-stage fully automated architecture;

- The 4K-verified "5 image-generation rules + 4-part locked-camera micro-motion formula" (which permanently cures AI video's habit of panning, pushing and pulling);

- A real 148-credit ledger measured on a Google One ULTRA account, with ffprobe parameter comparisons of raw footage versus final output;

- Directly reusable source code for the FFmpeg 1.2-second xfade invisible seamless loop and the browser dynamic-upload bridge;

- 3 honest downstream deployment and monetization paths with no hype (desktop wallpapers, a landscape healing/Lo-Fi content pipeline, and the objective boundaries of 9:16 vertical expansion).

The whole piece is densely practical — bookmark it first, and flip back to copy directly when you install the Skill or write FFmpeg scripts.

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/flow-live-wallpaper/video1.mp4" poster="/halo-notes/articles/assets/flow-live-wallpaper/video1-poster.jpg" controls preload="metadata" playsinline></video>

<center><i>实测成品演示：逆光金发花冠蝴蝶少女 4K 无缝循环母片 / Demo of the finished product: the 4K seamless-loop master of the backlit blonde girl with flower crown and butterflies</i></center>

---

## 全景地图（The Map）：1 条命令装上的 5 阶段全自动流水线 / The Map: A 5-Stage Fully Automated Pipeline Installed with One Command

<!-- bilingual:section -->

<!-- lang:zh -->

这套 Skill 专门面向 Antigravity IDE + Google Flow + 本地 FFmpeg 设计，支持 双入口模式：

- Mode A（从零出图模式）：你只给主题（比如“帮我做 2 张赛博雨夜和烟雨江南 4K 动态壁纸”），Agent 自动按内置生图手册先出 16:9 静图并做视觉质检，再走动态流水线；

- Mode B（自带底图模式）：把你收藏好的 16:9 美图丢进 inputs/ 目录，Agent 逐张看图识别可微动元素（发丝、眼睛、蝴蝶、花瓣、细雨、水波、热气），自动写防漂移 Prompt 批量转成 1080p/4K 动态壁纸。

<!-- lang:en -->

This Skill is designed specifically for Antigravity IDE + Google Flow + local FFmpeg, and supports a dual-entry mode:

- Mode A (generate-from-scratch mode): you only supply the theme (for example, "make me two 4K live wallpapers of a cyberpunk rainy night and misty Jiangnan"), and the Agent automatically generates 16:9 stills following its built-in image-generation handbook, runs visual quality checks, then proceeds down the motion pipeline;

- Mode B (bring-your-own-image mode): drop your collected 16:9 images into the inputs/ directory, and the Agent inspects each image to identify elements that can move subtly (hair strands, eyes, butterflies, petals, fine rain, ripples, steam), automatically writes anti-drift prompts, and batch-converts them into 1080p/4K live wallpapers.

<!-- /bilingual:section -->

![图 1：从双模式入口到 5 阶段闭环——静图质检、锁镜头 Prompt、首条试跑闸门、严控单条串行超分，最后本地 FFmpeg 去音轨与隐形循环交付 / Figure 1: From dual-mode entry to the 5-stage loop — still-image QA, locked-camera prompts, first-run gate, strictly serial upscaling, and final local FFmpeg audio stripping plus invisible-loop delivery](/halo-notes/articles/assets/flow-live-wallpaper/img1.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

仓库已推送至 GitHub（github.com/10291124jcjc-dotcom/flow-live-wallpaper-skill，commit e3b4d04，12 个核心文件，MIT 开源），结构极其干净：

<!-- lang:en -->

The repository has been pushed to GitHub (github.com/10291124jcjc-dotcom/flow-live-wallpaper-skill, commit e3b4d04, 12 core files, MIT open source), with an extremely clean structure:

<!-- /bilingual:section -->

```
flow-live-wallpaper-skill/
├── .agents/skills/flow-live-wallpaper/
│   ├── SKILL.md                             # 主自动化工作流指令（双模式 + 5 阶段规范）/ Main automation workflow instructions (dual mode + 5-stage spec)
│   └── references/
│       ├── image_prompt_cookbook.md         # 16:9 生图 5 法则 + 万能公式 + 6 类 12 套静图 Prompt / 16:9 image-gen 5 rules + universal formula + 12 still-image prompts in 6 categories
│       └── motion_prompt_cookbook.md        # 锁镜头微动态 4 段公式 + 模块化词库 + 12 套视频 Prompt / Locked-camera micro-motion 4-part formula + modular vocabulary + 12 video prompts
├── scripts/
│   └── make_seamless_loop.py                # 本地 FFmpeg 批量去音轨 + xfade/pingpong 无缝循环脚本 / Local FFmpeg batch audio-stripping + xfade/pingpong seamless-loop script
├── inputs/                                  # 16:9 静态底图（内置 2 张 1344×756 实测底图）/ 16:9 base images (2 tested 1344×756 images included)
├── examples/                                # 2 张 4K 六宫格抽帧验片图 + 18 MB 1080p 连播演示片 / Two 4K 6-grid frame-extraction QA images + 18 MB 1080p showcase demo
├── prompts.md                               # 当前批次任务提示词清单 / Prompt list for the current batch
└── README.md
```

<!-- bilingual:section -->

<!-- lang:zh -->

为什么一定要把工作流写成 Skill 而不是每次临时聊天？
临时聊天时，Agent 很容易忘记「先核对可见水印开关」「先试跑第 1 条验质」「严禁并发超分」「下载完剥离音轨」这些硬规则；一旦固化进 SKILL.md 和 references/，每次换新图只要说一句话，所有质检闸门和参数规范全部自动执行。

<!-- lang:en -->

Why insist on writing the workflow as a Skill instead of improvising in a chat every time?
In ad-hoc chats, the Agent easily forgets hard rules like "check the visible-watermark switch first", "test-run the first video for quality", "strictly no concurrent upscales", and "strip the audio track after downloading"; once these are solidified into SKILL.md and references/, every time you swap in new images you only need one sentence, and every QA gate and parameter spec executes automatically.

<!-- /bilingual:section -->

---

## 01. 跑通第一步 - 1 分钟克隆安装与实测 4K 抽帧效果 / Step One: One-Minute Clone-and-Install and the Tested 4K Frame Extraction

<!-- bilingual:section -->

<!-- lang:zh -->

先看环境门槛：Antigravity IDE（已开启本机 Chrome 浏览器自动化，且 Chrome 已登录 flow.google.com）+ Python 3.9+ + FFmpeg。

终端两行命令拉下来，把 .agents/skills/flow-live-wallpaper/ 复制到你的工作区 .agents/skills/（或直接用 Antigravity 打开该仓库目录）即可生效：

<!-- lang:en -->

First the environment requirements: Antigravity IDE (with local Chrome browser automation enabled, and Chrome already logged into flow.google.com) + Python 3.9+ + FFmpeg.

Clone it with two terminal commands, copy .agents/skills/flow-live-wallpaper/ into your workspace's .agents/skills/ (or open the repository directory directly in Antigravity) and it takes effect:

<!-- /bilingual:section -->

```bash
git clone https://github.com/10291124jcjc-dotcom/flow-live-wallpaper-skill.git
cd flow-live-wallpaper-skill
```

<!-- bilingual:section -->

<!-- lang:zh -->

装好之后，在 Antigravity 对话框里一句话直接触发：

- 没图，从零生成一整套：用 flow-live-wallpaper Skill，按赛博雨夜和东方水墨各生成 1 张 16:9 静图，验图没问题后走 Google Flow 转成 4K 无音轨无缝循环动态壁纸。

- 已有图，批量转动态：把图片放进 inputs/，直接说 用 flow-live-wallpaper Skill，把 inputs/ 里的图逐张看图写锁镜头微动态提示词，跑 Google Flow 生成并超分到 4K（或免费 1080p），最后本地去音轨做成无缝循环成片。

下面就是本次用这套 Skill 实测跑出来的 2 组真 4K（3840×2160）成品抽帧验收图——左侧是输入的 1344×756 静态底图，右侧是 FFmpeg 抽取的 3×2 六宫格连续时序帧：

<!-- lang:en -->

Once installed, trigger it with a single sentence in the Antigravity chat box:

- No images, generate a full set from scratch: "Use the flow-live-wallpaper Skill to generate one 16:9 still each in cyberpunk rainy night and Eastern ink-wash styles; after the images pass inspection, run them through Google Flow into 4K silent seamless-loop live wallpapers."

- Already have images, batch-convert to motion: put your images into inputs/ and simply say "Use the flow-live-wallpaper Skill to look at each image in inputs/, write locked-camera micro-motion prompts, generate with Google Flow and upscale to 4K (or free 1080p), then strip audio locally and finish as seamless loops."

Below are the acceptance frame-extraction grids of the two true-4K (3840×2160) outputs produced in this real run with the Skill — the left side shows the input 1344×756 base images, the right side shows 3×2 grids of consecutive time-series frames extracted by FFmpeg:

<!-- /bilingual:section -->

![图 2：本次实测 2 组 4K 无缝循环成片对比——上方为逆光金发花冠蝴蝶少女（高亮通透系），下方为暗调繁花逆光眨眼少女（OLED 暗色护眼系），6 帧连续抽帧背景钉死零晃动、零崩脸 / Figure 2: Comparison of the two tested 4K seamless-loop outputs — top: the backlit blonde girl with flower crown and butterflies (bright and airy), bottom: the dark-toned blinking girl amid backlit blossoms (OLED dark eye-care style); across 6 consecutive frames the background stays nailed down with zero shake and zero facial collapse](/halo-notes/articles/assets/flow-live-wallpaper/img2.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

- 实测 1 · 逆光金发花冠蝴蝶少女（wall_01_butterflies）：深蓝天空与石拱背景像上了三脚架一样纹丝不动，三只半透明水晶蝴蝶拖着细碎逆光星尘缓缓翩飞，金发丝与前景白花在微风中轻摆，闭眼五官和金冠零形变；

- 实测 2 · 暗调繁花逆光眨眼少女（wall_02_peonies）：暗调环境下斑驳树影打在脸颊，起幅琥珀金眸温柔凝视 → 中段完成一次极自然的缓闭眼 → 尾段重新睁开回到初始神态，两片柔焦粉色花瓣从暗处缓缓滑过。

<!-- lang:en -->

- Test 1 · the backlit blonde girl with flower crown and butterflies (wall_01_butterflies): the deep-blue sky and stone-arch background stay as motionless as if on a tripod, three translucent crystal butterflies drift gracefully trailing fine backlit stardust, golden strands of hair and foreground white flowers sway gently in the breeze, and the closed eyes, facial features and golden crown show zero deformation;

- Test 2 · the dark-toned blinking girl amid backlit blossoms (wall_02_peonies): dappled tree shadows fall across her cheek in the dim setting — the opening frame shows amber-gold eyes gazing softly, the middle completes one extremely natural slow blink, and the ending reopens them back to the initial expression, while two soft-focus pink petals drift slowly through the darkness.

<!-- /bilingual:section -->

![逆光金发花冠蝴蝶少女 4K 成片静帧：深蓝天空与石拱背景、半透明水晶蝴蝶环绕 / Still frame of the 4K output of the backlit blonde girl with flower crown: deep-blue sky, stone-arch background, and translucent crystal butterflies](/halo-notes/articles/assets/flow-live-wallpaper/img3.jpg)

---

## 02. 不崩脸、不晃镜的核心 - 生图 5 法则与锁镜头 4 段公式 / The Core of No Face Collapse and No Camera Shake: 5 Image Rules and the 4-Part Locked-Camera Formula

<!-- bilingual:section -->

<!-- lang:zh -->

90% 的 AI 动态壁纸看起来像“晕车片”，根源不在模型不行，而在生图没预埋微动锚点 + 视频 Prompt 没锁死镜头。

我们把反复实测出来的经验沉淀成了仓库里的两份手册（image_prompt_cookbook.md 与 motion_prompt_cookbook.md）：

<!-- lang:en -->

90% of AI live wallpapers look like "motion-sickness footage", and the root cause is not weak models — it's that the generated image carries no pre-planted micro-motion anchors and the video prompt doesn't lock the camera down.

We distilled the experience from repeated real tests into two handbooks in the repository (image_prompt_cookbook.md and motion_prompt_cookbook.md):

<!-- /bilingual:section -->

## 生图 5 条黄金法则（先决定动态上限） / The 5 Golden Rules of Image Generation (They Decide the Motion Ceiling First)

<!-- bilingual:section -->

<!-- lang:zh -->

1. 必须 16:9 宽屏且留呼吸感：主体略偏中或四周留白（天空、暗调虚化、水面、窗景），避免与桌面图标打架，也给粒子留出飘动空间；

2. 强方向性光影：逆光发丝、斑驳树影、雨夜霓虹积水或月光薄雾，哪怕画面只有 1% 的微动，4K 下依然极具电影感；

3. 预埋 2–3 个自然微动锚点：明确画出发丝、蝴蝶、花瓣、细雨、水波、茶烟、灯笼、余烬，或睁开有神的眼睛（给自然慢眨眼留锚点）；

4. 冻结核心姿态：人物安静凝视、轻闭眼、静坐或凭栏，坚决避开奔跑、跳跃、大幅挥手等极易导致视频畸变的动作；

5. 绝对干净画幅：末尾锁死 no text, no watermark, no frame, clean edge-to-edge 16:9 wallpaper composition。

<!-- lang:en -->

1. Must be 16:9 widescreen with breathing room: the subject slightly off-center or surrounded by negative space (sky, dark bokeh, water, window scenes), avoiding clashes with desktop icons and leaving room for particles to drift;

2. Strong directional lighting: backlit hair strands, dappled tree shadows, rainy-night neon reflections in puddles or moonlit mist — even with only 1% micro-motion in the frame, the result remains extremely cinematic at 4K;

3. Pre-plant 2–3 natural micro-motion anchors: explicitly paint hair strands, butterflies, petals, fine rain, ripples, tea steam, lanterns, embers, or open and lively eyes (which serve as the anchor for a natural slow blink);

4. Freeze the core pose: the figure quietly gazing, eyes gently closed, sitting still or leaning on a railing — firmly avoid running, jumping, big waving gestures and other motions that easily cause video distortion;

5. Absolutely clean frame: end the prompt with a hard lock of no text, no watermark, no frame, clean edge-to-edge 16:9 wallpaper composition.

<!-- /bilingual:section -->

## 锁镜头微动态 4 段式公式（直接抄进 Flow） / The Locked-Camera Micro-Motion 4-Part Formula (Copy Straight into Flow)

```
[Block 0 — 死锁三脚架]
Locked static tripod camera, zero camera pan, zero zoom, zero tilt, zero scene drift.

[Block 1 — 1~2 个主体微动作]
A gentle warm breeze softly ruffles loose hair strands / She gazes softly, then slowly closes her eyes in a serene lingering blink and gently opens them again.

[Block 2 — 1~2 个可循环环境粒子]
Two or three translucent iridescent butterflies flutter gracefully / A few soft-focus pink petals drift languidly across the dark shadowed air.

[Block 3 — 画风与五官锚定]
Preserve exact painterly brushstrokes, lighting, architecture, and facial identity of the first frame. Seamless tranquil live wallpaper loop.
```

## 仓库内置 6 大赛道 × 12 套开箱即用成对模板 / The Repository Ships 6 Theme Categories × 12 Ready-to-Use Paired Templates

<!-- bilingual:section -->

<!-- lang:zh -->

- 光影二次元人像：01_sunlit_butterfly_crown（逆光花冠蝴蝶少女 · 已验 4K）、02_chiaroscuro_peony_blink（暗调繁花逆光眨眼少女 · 已验 4K）；

- 吉卜力 / 新海诚风景：03_summer_coastal_train（盛夏海边铁道与积雨云）、04_rainy_shrine_lanterns（雨夜神社石阶与暖光灯笼）；

- 赛博霓虹雨夜：05_neon_alley_noodle_shop（霓虹雨巷深夜拉面店）、06_cyber_rooftop_skyline（赛博摩天楼雨夜天台）；

- 东方古风 / 禅意水墨：07_misty_jiangnan_tea_pavilion（烟雨江南临水茶亭）、08_crimson_maple_swordswoman（红枫古寺白衣侠女）；

- 暗黑奇幻 / 史诗建筑：09_moonlit_cathedral_embers（残月哥特废墟与余烬）、10_bioluminescent_crystal_cave（幽蓝发光水晶森林）；

- 极简治愈窗景：11_lofi_rainy_window_cat（雨夜书桌窗台橘猫）、12_snowy_cabin_fireplace（雪夜木屋窗外飘雪）。

<!-- lang:en -->

- Backlit anime portraits: 01_sunlit_butterfly_crown (backlit flower-crown butterfly girl · 4K-verified), 02_chiaroscuro_peony_blink (dark-toned backlit blinking girl amid blossoms · 4K-verified);

- Ghibli / Shinkai landscapes: 03_summer_coastal_train (midsummer seaside railway with cumulonimbus clouds), 04_rainy_shrine_lanterns (rainy-night shrine stone steps with warm lanterns);

- Cyberpunk neon rainy nights: 05_neon_alley_noodle_shop (late-night ramen shop in a neon rain alley), 06_cyber_rooftop_skyline (cyber skyscraper rooftop on a rainy night);

- Eastern classical / zen ink wash: 07_misty_jiangnan_tea_pavilion (a misty Jiangnan tea pavilion by the water), 08_crimson_maple_swordswoman (a white-robed swordswoman in a crimson-maple ancient temple);

- Dark fantasy / epic architecture: 09_moonlit_cathedral_embers (waning-moon gothic ruins with embers), 10_bioluminescent_crystal_cave (blue glowing crystal forest);

- Minimal healing window scenes: 11_lofi_rainy_window_cat (an orange cat on a rainy-night windowsill desk), 12_snowy_cabin_fireplace (snow drifting outside a cabin window on a snowy night).

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

> 动态壁纸 Prompt 严禁词表（一写必毁循环）：绝对不要写 camera pans、slow push-in、zoom out、dolly、orbit、handheld——只要镜头动了 1 个像素，循环首尾就必然出现肉眼可见的跳切；也不要写 turns head suddenly、walks away、windstorm 或凭空召唤首帧里不存在的新角色。

<!-- lang:en -->

> Forbidden words in live-wallpaper prompts (writing any of them destroys the loop): never write camera pans, slow push-in, zoom out, dolly, orbit, handheld — if the camera moves even a single pixel, the loop's seam is guaranteed to show a visible jump cut; also never write turns head suddenly, walks away, windstorm, or conjure new characters that don't exist in the first frame.

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/flow-live-wallpaper/video2.mp4" poster="/halo-notes/articles/assets/flow-live-wallpaper/video2-poster.jpg" controls preload="metadata" playsinline></video>

<center><i>逆光金发花冠蝴蝶少女成片循环演示 / Loop demo of the backlit blonde girl with flower crown output</i></center>

---

## 03. 真实积分账本 - 5 积分、24 积分与 74 积分怎么选最划算 / The Real Credit Ledger: Choosing Between 5, 24 and 74 Credits

<!-- bilingual:section -->

<!-- lang:zh -->

不谈虚的，直接晒本次实机的完整真实账本（测试账号：Google One ULTRA 订阅，实测前余额 9,101 积分，账号面板「可见水印」开关已关闭）：

<!-- lang:en -->

No fluff — here is the complete real ledger from this actual machine run (test account: Google One ULTRA subscription, balance 9,101 credits before the test, the "visible watermark" switch in the account panel turned off):

<!-- /bilingual:section -->

![图 3：左侧为 Google Flow 实测三档成本方案（最低 5 积分/条即可出免费 1080p，真 4K 母片 74 积分/条），右侧为本次 13 分钟端到端真实耗时拆解 / Figure 3: Left — the three measured cost tiers of Google Flow (as low as 5 credits per video with free 1080p, 74 credits per video for a true 4K master); right — the real 13-minute end-to-end time breakdown of this run](/halo-notes/articles/assets/flow-live-wallpaper/img4.jpg)

## 本次实测花费与耗时（Frames 首帧模式 · 16:9 · 720p · 8s · x1）/ Measured Cost and Time of This Run (Frames Mode · 16:9 · 720p · 8s · x1)

<!-- bilingual:section -->

<!-- lang:zh -->

- 模型选择：本次实测账户下拉菜单提供两档模型——Omni 1.2 Flash（24 积分/条） 与 Veo 3.1 - Lite（5 积分/条）；我们选用 Omni 1.2 Flash 跑了 2 条，单条初版耗时 35–45 秒；

- 1080p 已高清重塑（免费超分）：位于详情页「下载媒体内容」菜单，实测 0 积分（完全免费），对 wall_01 实测仅需 25 秒；

- 4K 已高清重塑（真 4K 超分）：50 积分/条，单条耗时 2 分 ~ 2 分 15 秒（2 条严格串行共约 4.5 分钟）；

- 本次实际总账：2 × 24（初版）+ 0（1 次 1080p 测试）+ 2 × 50（2 次 4K 超分）= 148 积分；

- 本地 FFmpeg 耗时：2 条 4K 批量去音轨 + 无缝循环编码 + 抽帧共 34 秒；拼装 26.42s 4K 连播合集 30 秒；全流程端到端仅约 13 分钟（16:16 → 16:29）。

<!-- lang:en -->

- Model selection: the test account's dropdown offers two model tiers — Omni 1.2 Flash (24 credits per video) and Veo 3.1 - Lite (5 credits per video); we ran 2 videos with Omni 1.2 Flash, each first-pass taking 35–45 seconds;

- 1080p HD-reshaped (free upscale): located in the detail page's "Download media" menu, measured at 0 credits (completely free), taking just 25 seconds for wall_01;

- 4K HD-reshaped (true 4K upscale): 50 credits per video, 2 to 2 minutes 15 seconds each (2 strictly serial videos totaling about 4.5 minutes);

- This run's actual total: 2 × 24 (first passes) + 0 (one 1080p test) + 2 × 50 (two 4K upscales) = 148 credits;

- Local FFmpeg time: batch audio stripping + seamless-loop encoding + frame extraction for the two 4K videos took 34 seconds in total; assembling the 26.42s 4K showcase reel took 30 seconds; the whole pipeline end to end took only about 13 minutes (16:16 → 16:29).

<!-- /bilingual:section -->

## ffprobe 实测成片参数（原片 vs 最终成品）/ ffprobe-Measured Output Parameters (Raw Footage vs Final Products)

<!-- bilingual:section -->

<!-- lang:zh -->

- Flow 4K 原片（raw/wall_01_butterflies_4k.mp4）：3840×2160、24fps、7.93s、H.264 yuv420p、带 AAC LC 音轨、27.99 Mbps、26.46 MB；

- 4K 最终成品 1（output/wall_01_butterflies_4k_loop_silent.mp4）：3840×2160、24fps、6.75s、H.264 yuv420p、无音轨（已静音）、45.85 Mbps、36.89 MB；

- 4K 最终成品 2（output/wall_02_peonies_4k_loop_silent.mp4）：3840×2160、24fps、6.75s、H.264 yuv420p、无音轨（已静音）、29.74 Mbps、23.93 MB；

- GitHub 轻量连播演示片（examples/showcase_demo_1080p.mp4）：1920×1080、24fps、26.42s（每张无缝循环 2 遍）、无音轨、5.72 Mbps、18.00 MB。

<!-- lang:en -->

- Flow 4K raw footage (raw/wall_01_butterflies_4k.mp4): 3840×2160, 24fps, 7.93s, H.264 yuv420p, with an AAC LC audio track, 27.99 Mbps, 26.46 MB;

- 4K final product 1 (output/wall_01_butterflies_4k_loop_silent.mp4): 3840×2160, 24fps, 6.75s, H.264 yuv420p, no audio track (silenced), 45.85 Mbps, 36.89 MB;

- 4K final product 2 (output/wall_02_peonies_4k_loop_silent.mp4): 3840×2160, 24fps, 6.75s, H.264 yuv420p, no audio track (silenced), 29.74 Mbps, 23.93 MB;

- Lightweight GitHub showcase reel (examples/showcase_demo_1080p.mp4): 1920×1080, 24fps, 26.42s (each wallpaper loops twice seamlessly), no audio track, 5.72 Mbps, 18.00 MB.

<!-- /bilingual:section -->

> 最省积分的三档选法：
> 1. 大批量试水 / 1080p 屏幕：Veo 3.1 - Lite（5 点）+ 免费 1080p 超分（0 点）= 5 积分/条（9,000 积分能一口气产 1,800 条！）；
> 2. 主力画质性价比档：Omni 1.2 Flash（24 点）+ 免费 1080p 超分（0 点）= 24 积分/条；
> 3. 4K 旗舰桌面母版：先花 24 点验完 720p 动效确认零崩脸，再只对满意的精品花 50 点上真 4K = 74 积分/条。
>
> The three most credit-efficient choices:
> 1. Batch testing or 1080p screens: Veo 3.1 - Lite (5 credits) + free 1080p upscale (0 credits) = 5 credits per video (9,000 credits yield 1,800 videos in one go!);
> 2. Main quality-value tier: Omni 1.2 Flash (24 credits) + free 1080p upscale (0 credits) = 24 credits per video;
> 3. 4K flagship desktop masters: first spend 24 credits validating the 720p motion with zero face collapse, then spend 50 credits on true 4K only for the keepers = 74 credits per video.

---

## 04. 零剪辑软件做无限循环 - FFmpeg 1.2 秒隐形叠化与去音轨 / Infinite Loops with Zero Editing Software: FFmpeg 1.2-Second Invisible Crossfade and Audio Stripping

<!-- bilingual:section -->

<!-- lang:zh -->

Flow 下载下来的 4K 原片有两个致命小毛病，直接拿去做壁纸体验极差：

1. 自带 140 kbps AAC 环境杂音轨（桌面挂着突然响起一阵奇怪风声非常出戏）；

2. 第 7.93 秒跳回第 0 秒会瞬间跳帧（飞到右上角的蝴蝶和半空的花瓣直接瞬移消失）。

仓库自带的 scripts/make_seamless_loop.py 用 117 行标准库 Python + FFmpeg 彻底解决这个问题，支持两种模式：

- xfade 尾首 1.2 秒隐形叠化（默认推荐）：特别适合蝴蝶、花瓣、雨丝、热气、自然眨眼等单向物理运动（倒放会反物理）；把原片 [0 .. 7.93s] 切成主体段 [1.2s .. 7.93s] 与头部段 [0 .. 1.2s]，在主体段末尾（offset = dur - 2.4s）与头部段做 1.2s 平滑交叉淡化——输出 6.75s 的最后一帧刚好严丝合缝接回输出视频第 0 帧！

- pingpong 正放 + 倒放往复循环：倒放段自动裁掉首帧（trim=start_frame=1）防转折卡顿，适合水面波光、草浪轻摇或呼吸光效。

<!-- lang:en -->

The 4K raw footage downloaded from Flow has two fatal little flaws that make it terrible as a wallpaper out of the box:

1. It carries a 140 kbps AAC ambient-noise track (a sudden gust of strange wind on your desktop is very jarring);

2. Jumping back from second 7.93 to second 0 causes an instant frame jump (the butterfly that flew to the upper-right corner and the petals mid-air simply teleport away).

The repository's bundled scripts/make_seamless_loop.py solves this completely with 117 lines of standard-library Python + FFmpeg, supporting two modes:

- xfade 1.2-second invisible tail-to-head crossfade (the recommended default): especially suited to one-directional physical motions like butterflies, petals, fine rain, steam and natural blinks (playing them backwards would violate physics); it cuts the raw [0 .. 7.93s] footage into a main segment [1.2s .. 7.93s] and a head segment [0 .. 1.2s], then crossfades smoothly for 1.2s at the end of the main segment (offset = dur - 2.4s) into the head segment — the last frame of the 6.75s output joins back to frame 0 of the output video with zero seams!

- pingpong forward + reverse loop: the reversed segment automatically drops the first frame (trim=start_frame=1) to prevent stutter at the turn, suited to water shimmer, gently swaying grass waves or breathing light effects.

<!-- /bilingual:section -->

![图 4：上方展示 FFmpeg 1.2s xfade 把 7.93s 硬切原片变成 6.75s 零接缝无限循环的时间轴原理，下方汇总开发过程中踩烂的 6 条真实暗坑 / Figure 4: Top — the timeline principle of FFmpeg 1.2s xfade turning the 7.93s hard-cut raw footage into a 6.75s zero-seam infinite loop; bottom — a summary of the 6 real pitfalls hit during development](/halo-notes/articles/assets/flow-live-wallpaper/img5.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

核心 FFmpeg 滤镜代码（摘自仓库 scripts/make_seamless_loop.py，同时加 -an 彻底剥离音轨、-movflags +faststart 优化起播）：

<!-- lang:en -->

The core FFmpeg filter code (excerpted from the repository's scripts/make_seamless_loop.py, with -an to strip the audio track completely and -movflags +faststart to optimize startup):

<!-- /bilingual:section -->

```python
offset = max(0.1, dur - 2.0 * xfade_s)
fc = (
    f"[0:v]split=2[v1][v2];"
    f"[v1]trim=start={xfade_s:.3f}:end={dur:.3f},setpts=PTS-STARTPTS[main];"
    f"[v2]trim=start=0:end={xfade_s:.3f},setpts=PTS-STARTPTS[head];"
    f"[main][head]xfade=transition=fade:duration={xfade_s:.3f}:offset={offset:.3f},format=yuv420p[out]"
)
subprocess.run([
    "ffmpeg", "-y", "-loglevel", "error", "-i", src,
    "-filter_complex", fc, "-map", "[out]", "-an",
    "-c:v", "libx264", "-preset", "slow", "-crf", str(crf),
    "-movflags", "+faststart", dst,
], check=True)
```

<!-- bilingual:section -->

<!-- lang:zh -->

即使你已经手动从 Google Flow 下完视频放进 raw/，也能直接单独跑这条批处理命令：

<!-- lang:en -->

Even if you have already downloaded videos manually from Google Flow into raw/, you can run this batch command standalone:

<!-- /bilingual:section -->

```bash
# 默认模式：1.2s 隐形叠化循环 + 彻底静音（蝴蝶/花瓣/眨眼/雨丝首选）
python scripts/make_seamless_loop.py --in-dir raw --out-dir output --xfade 1.2 --mode xfade

# 往复模式：正放 + 裁首帧倒放（水波/呼吸光效/草浪首选）
python scripts/make_seamless_loop.py --in-dir raw --out-dir output --mode pingpong
```

<video src="/halo-notes/articles/assets/flow-live-wallpaper/video3.mp4" poster="/halo-notes/articles/assets/flow-live-wallpaper/video3-poster.jpg" controls preload="metadata" playsinline></video>

<center><i>暗调繁花逆光眨眼少女成片循环演示：琥珀金眸缓闭再睁开 / Loop demo of the dark-toned blinking girl amid backlit blossoms: amber-gold eyes slowly closing and reopening</i></center>

---

## 05. 开发实录：踩烂的 6 个真实暗坑与源码级解法 / Development Log: 6 Real Pitfalls Stepped On and Their Source-Level Fixes

<!-- bilingual:section -->

<!-- lang:zh -->

把一个“手工点几下能跑”的玩具，做成真正可批处理复用的 Skill，真正的含金量全在这 6 个真实踩出来的工程暗坑里：

**坑 01 · 无头 Chrome 挂起 + MCP upload_file 权限拒绝 + 动态 <input type="file">**

- 现象：Windows 沙盒内起无头 Chrome 直接卡死；改用 chrome-devtools MCP 接管本机已登录 Chrome 后，调用 upload_file 又报路径不在工作区白名单内，且 Flow 初始 DOM 里根本搜不到 input[type="file"]；

- 根因：Flow 只在点击「上传媒体」瞬间动态创建 <input type="file">；

- 解法：临时拦截页面 HTMLInputElement.prototype.click 捕获动态节点，同时起一个带 CORS 与 Access-Control-Allow-Private-Network: true 的只读本地静态服务，用 fetch + DataTransfer 无损喂入原图，传完立刻关停服务并恢复原型方法：

<!-- lang:en -->

Turning a toy that "runs if you click a few things by hand" into a truly batch-reusable Skill — the real engineering value lies entirely in these 6 pitfalls actually stepped on:

**Pitfall 01 · headless Chrome hanging + MCP upload_file permission denial + dynamic input[type="file"]**

- Symptom: launching headless Chrome inside the Windows sandbox froze outright; after switching to chrome-devtools MCP to take over the locally logged-in Chrome, calling upload_file reported the path was outside the workspace whitelist, and the initial Flow DOM contained no input[type="file"] at all;

- Root cause: Flow dynamically creates the input[type="file"] only at the instant you click "Upload media";

- Fix: temporarily intercept the page's HTMLInputElement.prototype.click to capture the dynamic node, while spinning up a read-only local static server with CORS and Access-Control-Allow-Private-Network: true, then feed the original image losslessly via fetch + DataTransfer; shut down the server and restore the prototype method immediately after the transfer:

<!-- /bilingual:section -->

```javascript
HTMLInputElement.prototype.click = function () {
  if (this.type === "file") {
    window.__capturedFileInputs.push(this);
    return;
  }
  return window.__origInputClick.apply(this, arguments);
};

const blob = await (await fetch("http://127.0.0.1:18765/wall_01_butterflies.jpg")).blob();
const dt = new DataTransfer();
dt.items.add(new File([blob], "wall_01_butterflies.jpg", { type: "image/jpeg" }));
input.files = dt.files;
input.dispatchEvent(new Event("change", { bubbles: true }));
```

<!-- bilingual:section -->

<!-- lang:zh -->

**坑 02 · 复用第一次捕获的 <input> 句柄上传第二张图静默失败**

- 现象：传完 wall_01 后往同一个旧句柄塞 wall_02，素材列表纹丝不动；

- 解法：Flow 每次点「上传媒体」都会销毁重建 DOM，必须每次重新触发「开始 → 上传媒体」抓当次新句柄，并在资源列表显式按文件名选中后再点「添加到提示」，彻底杜绝首帧错位。

**坑 03 · Google Flow 严禁并发超分 + 4K 超分耗时超 2 分钟**

- 现象：刚点下超分，Flow 顶部直接弹警告：为获得最佳效果，不要同时启动多个高清重塑作业，且 4K 超分（~2 分 15 秒）比免费 1080p（~25 秒）慢 5 倍以上；

- 解法：在 SKILL.md 写死 严格单条串行超分规则，用 35–60 秒间隔轮询页面状态并从网络请求中捕获 Flow 签名 CDN 下载地址（flow-content.google/video/..._4k_upsampled），落盘后再起下一条。

**坑 04 · 视频模型默认爱推拉镜头、乱转头导致无法循环**

- 解法：用上一章的生图 5 法则 + 4 段式锁镜头公式死锁三脚架，并设置 Stage 3 首条试跑闸门——批量跑 5～10 张前，先只跑第 1 张并抽 3×2 六宫格图验质，确认锁镜不崩脸再放行剩余队列。

**坑 05 · Flow 原片自带 AAC 杂音轨 + 7.93s 首尾硬切**

- 解法：make_seamless_loop.py 强制 -an 剥离音轨 + 1.2s xfade 交叉淡化，最后 ffprobe 自动核验 0 音轨与精确分辨率。

**坑 06 · 4K 高码率母片超 GitHub 100 MB 红线**

- 现象：单条 4K 成品 24–37 MB，26 秒 4K 连播合集高达 110.74 MB（直接触发 GitHub 100 MB 拒推）；

- 解法：.gitignore 彻底屏蔽 raw/ 与 output/，仓库只保留 Lanczos 压缩的 1080p 演示片（18.0 MB）与 2 张 4K 六宫格抽帧验片图（147–183 KB），克隆秒下不卡顿。

<!-- lang:en -->

**Pitfall 02 · reusing the first captured input handle silently fails on the second image**

- Symptom: after uploading wall_01, feeding wall_02 into the same old handle left the media list completely unchanged;

- Fix: Flow destroys and rebuilds the DOM on every "Upload media" click, so you must re-trigger "Start → Upload media" each time to capture a fresh handle, then explicitly select by filename in the asset list before clicking "Add to prompt" — eliminating first-frame misplacement entirely.

**Pitfall 03 · Google Flow strictly forbids concurrent upscaling + 4K upscales take over 2 minutes**

- Symptom: the moment you click upscale, Flow pops a warning at the top: for best results, do not start multiple HD-reshaping jobs at once; and a 4K upscale (~2 min 15 s) is over 5× slower than free 1080p (~25 s);

- Fix: hard-code a strictly serial one-at-a-time upscale rule in SKILL.md, poll the page state at 35–60 second intervals and capture the signed CDN download URL (flow-content.google/video/..._4k_upsampled) from network requests; only start the next video after the file lands on disk.

**Pitfall 04 · video models default to camera push-pull and random head turns, making loops impossible**

- Fix: deadlock the tripod with the previous chapter's 5 image rules + 4-part locked-camera formula, and set a Stage-3 first-run gate — before batch-running 5–10 images, run only the first one and extract a 3×2 six-grid QA image; release the remaining queue only after confirming locked camera and zero face collapse.

**Pitfall 05 · Flow raw footage carries an AAC noise track + a 7.93s hard cut at the seam**

- Fix: make_seamless_loop.py enforces -an audio stripping + 1.2s xfade crossfade, and ffprobe automatically verifies zero audio tracks and exact resolution at the end.

**Pitfall 06 · 4K high-bitrate masters exceed GitHub's 100 MB red line**

- Symptom: a single 4K output is 24–37 MB, and the 26-second 4K showcase reel reached 110.74 MB (directly triggering GitHub's 100 MB push rejection);

- Fix: .gitignore completely excludes raw/ and output/; the repository keeps only the Lanczos-compressed 1080p demo reel (18.0 MB) and 2 4K six-grid frame-extraction QA images (147–183 KB), so cloning is instant and smooth.

<!-- /bilingual:section -->

---

## 06. 落地与变现（20% 实操延伸）- 这套 4K 动态壁纸能用在哪？/ Deployment and Monetization (the 20% Practical Extension): Where Can These 4K Live Wallpapers Be Used?

<!-- bilingual:section -->

<!-- lang:zh -->

工具跑通只是起点，把每个月快过期的 Flow 积分真正变成个人极客体验或稳定内容资产，最直接的有 3 条落地路线（顺便把当前边界说清楚，绝不画饼）：

1. 个人极客桌面（开箱即用，0 转码）：成品为原生 16:9 3840×2160 / 1920×1080、24fps、无音轨、H.264 yuv420p + +faststart；Windows 直接拖进 Wallpaper Engine（Steam）或免费开源的 Lively Wallpaper 即可无限无缝循环，macOS 可配合 Aerial / Plash / Dynamic Wallpaper Engine 使用。

2. 横屏治愈系壁纸合集 & Lo-Fi 歌单内容产线（开箱即用）：X、YouTube、B站上「4K 雨夜窗景 / 吉卜力铁道 / 暗黑奇幻余烬 + 1 小时 Lo-Fi 白噪音」类视频天然完播率极高；用 FFmpeg -stream_loop 可把零接缝母片无损拉长成 30 分钟/1 小时 4K 视频，配一段免版税雨声或 Lo-Fi BGM 批量日更。

3. 抖音 / 小红书 9:16 竖屏壁纸号与定制接单（1 步扩展 + 客观边界）：当前 SKILL.md 与 12 套提示词默认锁定 16:9 桌面横屏；想切竖屏只需把生图改 9:16 并在 Google Flow 选原生 9:16 按钮（make_seamless_loop.py 不写死分辨率可直接复用）。唯一边界：仓库目前未内置 iPhone Live Photo（.mov + .heic）转换封装脚本，苹果手机锁屏需引导用户在手机端用免费实况转换 App 导入。

<!-- lang:en -->

Getting the tool working is only the starting point. To actually turn each month's soon-to-expire Flow credits into personal geek experiences or a stable content asset, there are 3 most direct deployment paths (with the current boundaries stated honestly — no hype):

1. Personal geek desktop (ready out of the box, zero transcoding): the output is native 16:9 3840×2160 / 1920×1080, 24fps, no audio track, H.264 yuv420p + +faststart; on Windows just drag it into Wallpaper Engine (Steam) or the free open-source Lively Wallpaper for an infinite seamless loop, and on macOS it works with Aerial / Plash / Dynamic Wallpaper Engine.

2. Landscape healing-wallpaper compilations & Lo-Fi playlist content pipeline (ready out of the box): videos in the vein of "4K rainy-night window scenes / Ghibli railways / dark-fantasy embers + 1 hour of Lo-Fi white noise" naturally enjoy extremely high completion rates on X, YouTube and Bilibili; FFmpeg -stream_loop can losslessly stretch a zero-seam master into a 30-minute or 1-hour 4K video, paired with a royalty-free rain track or Lo-Fi BGM for batch daily updates.

3. Douyin / Xiaohongshu 9:16 vertical wallpaper accounts and custom commission work (one-step expansion + objective boundaries): the current SKILL.md and the 12 prompt sets default to locked 16:9 desktop landscape; switching to vertical only requires changing image generation to 9:16 and selecting the native 9:16 button in Google Flow (make_seamless_loop.py doesn't hard-code resolution and can be reused directly). The only boundary: the repository currently doesn't bundle an iPhone Live Photo (.mov + .heic) conversion script, so iPhone lock screens require guiding users to import via a free live-photo conversion app on the phone itself.

<!-- /bilingual:section -->

---

## 免费资源货架 & 30 分钟上手清单 / Free Resource Shelf & the 30-Minute Onboarding Checklist

![图 5：一键克隆安装命令、本地 FFmpeg 无缝循环指令，以及 3 条实操落地路线速查卡 / Figure 5: Quick-reference card of the one-line clone-and-install command, the local FFmpeg seamless-loop instructions, and the 3 practical deployment paths](/halo-notes/articles/assets/flow-live-wallpaper/img6.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

- 完整开源 GitHub 仓库（MIT 协议）：github.com/10291124jcjc-dotcom/flow-live-wallpaper-skill

- 核心自动化指令：.agents/skills/flow-live-wallpaper/SKILL.md

- 6 大赛道 × 12 套静图生图手册：.agents/skills/flow-live-wallpaper/references/image_prompt_cookbook.md

- 锁镜头微动态 4 段公式与 12 套视频 Prompt：.agents/skills/flow-live-wallpaper/references/motion_prompt_cookbook.md

- 本地去音轨 + 无缝循环脚本：scripts/make_seamless_loop.py

- 1080p 26.4 秒连播实测演示片：examples/showcase_demo_1080p.mp4

<!-- lang:en -->

- Complete open-source GitHub repository (MIT license): github.com/10291124jcjc-dotcom/flow-live-wallpaper-skill

- Core automation instructions: .agents/skills/flow-live-wallpaper/SKILL.md

- Still-image generation handbook of 6 categories × 12 sets: .agents/skills/flow-live-wallpaper/references/image_prompt_cookbook.md

- Locked-camera micro-motion 4-part formula and 12 video prompts: .agents/skills/flow-live-wallpaper/references/motion_prompt_cookbook.md

- Local audio-stripping + seamless-loop script: scripts/make_seamless_loop.py

- The 26.4-second 1080p showcase demo reel from real tests: examples/showcase_demo_1080p.mp4

<!-- /bilingual:section -->

```
00:00 - 00:05  git clone 仓库；确认本机已装 Python 3.9+ / FFmpeg，且 Chrome 已登录 Google Flow 并关闭可见水印
00:05 - 00:10  用仓库自带的 2 张实测底图（inputs/wall_01、wall_02）或放进你自己的 16:9 美图
00:10 - 00:20  在 Antigravity 一句话触发 flow-live-wallpaper Skill，先用 Veo 3.1 Lite (5点) 或 Omni 1.2 Flash (24点) + 免费 1080p 试跑第 1 条
00:20 - 00:26  抽 3×2 六宫格验片确认锁镜不崩脸后，串行超分至 4K（50点/条）下载到 raw/
00:26 - 00:30  跑 make_seamless_loop.py 一键静音 + 1.2s 隐形无缝循环，直接拖进 Wallpaper Engine / Lively Wallpaper 上屏！
```

---

## 结语 / Closing Thoughts

<!-- bilingual:section -->

<!-- lang:zh -->

AI 工具真正拉开差距的，从来不是你今天又刷到了多少个炫技 Demo，而是你能不能把重复点鼠标的苦力活，封装成一套别人拉下来就能直接跑的开源流水线。

把快过期的 Google Flow 积分别再浪费在晃来晃去的 8 秒半成品上。装上这套开源 Skill，13 分钟让你的浏览器自己把 4K 无缝动态壁纸送到桌面上。

写死锁镜。串行超分。隐形循环。

<!-- lang:en -->

What truly widens the gap with AI tools is never how many flashy demos you scrolled past today, but whether you can package the drudgery of repeated mouse-clicking into an open-source pipeline that anyone can clone and run directly.

Stop wasting soon-to-expire Google Flow credits on wobbly 8-second half-finished clips. Install this open-source Skill, and in 13 minutes your browser will deliver 4K seamless live wallpapers to your desktop by itself.

Deadlocked camera. Serial upscaling. Invisible loops.

<!-- /bilingual:section -->

---

## 开源说明与实测声明 / Open-Source Notes and Test Disclosure

<!-- bilingual:section -->

<!-- lang:zh -->

开源说明与实测声明
本文全部实测耗时（约 13 分钟）、积分消耗（Google One ULTRA 账号实测 Omni 1.2 Flash 24 点 / Veo 3.1 - Lite 5 点 / 免费 1080p 超分 / 50 点 4K 超分，总计 148 积分）、ffprobe 成片参数与 6 个工程避坑均来自本项目真实运行记录，完整代码与 12 套成对提示词已按 MIT 协议开源在 github.com/10291124jcjc-dotcom/flow-live-wallpaper-skill。

<!-- lang:en -->

All measured times in this article (about 13 minutes), credit consumption (measured on a Google One ULTRA account: Omni 1.2 Flash at 24 credits / Veo 3.1 - Lite at 5 credits / free 1080p upscale / 50 credits per 4K upscale, totaling 148 credits), ffprobe output parameters and the 6 engineering pitfalls come from real run records of this project; the complete code and the 12 paired prompt sets are open-sourced under the MIT license at github.com/10291124jcjc-dotcom/flow-live-wallpaper-skill.

<!-- /bilingual:section -->
