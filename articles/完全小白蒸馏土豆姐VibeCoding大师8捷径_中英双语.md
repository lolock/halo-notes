# 完全小白｜怎么靠蒸馏土豆姐走捷径成为 Vibe Coding 大师 / How a Complete Beginner Can Distill Lauren Tan's Playbook into Vibe Coding Mastery

- 原始链接：https://x.com/shing19_eth/status/2131631652044677537
- 作者：shing（[@shing19_eth](https://x.com/shing19_eth)）
- 发布时间：2026-12-12
- X Article：https://x.com/i/article/2131451774473318400

---

![手绘风封面：两位女生角色传递金色卡牌，标题「完全小白｜怎么靠蒸馏土豆姐走捷径成为 Vibe Coding 大师」 / Hand-drawn cover: two cartoon girls exchanging golden cards, titled how a complete beginner becomes a vibe coding master by distilling Lauren Tan](/halo-notes/articles/assets/distill-poteto-8-shortcuts/cover.jpg)

<!-- bilingual:section -->
<!-- lang:zh -->

AI 写代码强到什么地步？没学过编程的人都能上线软件，就像人人突然觉醒了「系统外挂」。

<!-- lang:en -->

How powerful has AI become at writing code? People who never learned programming can now ship software — it's as if everyone suddenly unlocked a cheat system.

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

但开了系统，没拿到上乘功法，打出来的招式照样平平无奇——新手做出来全是修一个崩三个的玩具，老手多开十个 Agent，也只是同时量产十坨平庸的代码。

<!-- lang:en -->

But having the system without the advanced techniques means your moves are still mediocre — beginners end up building toys where fixing one bug breaks three others, and veterans spinning up ten more agents are just mass-producing ten piles of mediocre code at once.

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

同样的模型，有人一个月往生产环境合入 3,000 个 PR、团队单月 11,000 个、回滚率稳在 0.5%。差距就在手里那套功法。

<!-- lang:en -->

Same models, yet some people merge 3,000 PRs into production in a month — their teams hit 11,000 in a single month — with rollback rates holding steady at 0.5%. The gap lies in the techniques in your hands.

<!-- /bilingual:section -->

![土豆姐（Lauren Tan / @poteto）背景与实盘战绩速览：生产交付、爆帖传播、粉丝规模与 GitHub 影响力数据面板 / Lauren Tan (@poteto) profile and track record at a glance: production delivery, viral reach, follower counts and GitHub impact](/halo-notes/articles/assets/distill-poteto-8-shortcuts/img1.jpg)

<!-- bilingual:section -->
<!-- lang:zh -->

土豆姐（Lauren Tan / @poteto）背景与实盘战绩速览

<!-- lang:en -->

A quick look at Poteto (Lauren Tan / @poteto): her background and real-world track record

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

我把这位一线大神土豆姐（Lauren Tan）的产出彻底学习了一遍：121 条近期原帖、5 场 4.5 小时深度访谈、85 个开源仓库里深拆的 5 个核心 AI 项目，外加 227 条高赞评论区翻车反例，全部拆成如下捷径，不讲虚的，直接上能抄的干货：

<!-- lang:en -->

I thoroughly studied everything this frontline master Poteto (Lauren Tan) has put out: 121 recent original posts, 5 in-depth interviews totaling 4.5 hours, 5 core AI projects dissected from among 85 open-source repos, plus 227 highly-upvoted cautionary counterexamples from comment sections — all distilled into the shortcuts below. No fluff, just copy-paste-ready substance:

<!-- /bilingual:section -->

## 1. 立刻换上语音输入法 / Switch to Voice Input Right Now

<!-- bilingual:section -->
<!-- lang:zh -->

把想法和场景一口气讲给 AI 听，别卡在打字上。这里用[微信输入法](https://z.weixin.qq.com/)、[豆包输入法](https://shurufa.doubao.com/)都行，全都免费，怎么快怎么来。

<!-- lang:en -->

Speak your ideas and scenarios to the AI in one go — don't get bottlenecked by typing. [WeChat Input Method](https://z.weixin.qq.com/) or [Doubao Input Method](https://shurufa.doubao.com/) both work here; they're all free, so use whatever is fastest for you.

<!-- /bilingual:section -->

![左：微信输入法官网；右：豆包输入法官网 / Left: WeChat Input website; right: Doubao Input website](/halo-notes/articles/assets/distill-poteto-8-shortcuts/img2.jpg)

<!-- bilingual:section -->
<!-- lang:zh -->

左：微信输入法官网；右：豆包输入法官网

<!-- lang:en -->

Left: WeChat Input Method official site; right: Doubao Input Method official site

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

对零代码新手来说，写需求最怕图省事只敲两三个字。改用语音输入后，顺口就能交代清楚，给 AI 的指令密度一下高出一大截。

<!-- lang:en -->

For zero-code beginners, the biggest trap when writing requirements is lazily typing just two or three words. Once you switch to voice input, you naturally explain things clearly as you speak — the density of instructions you give the AI jumps up dramatically.

<!-- /bilingual:section -->

## 2. 写代码前，先让 AI 复述并反问你 / Before Coding, Have the AI Restate and Quiz You Back

<!-- bilingual:section -->
<!-- lang:zh -->

说完需求先别急着让 AI 动手，先让它用自己的话复述一遍，把模糊的地方全反问出来：

<!-- lang:en -->

After stating your requirements, don't rush the AI into action. First, have it restate everything in its own words and quiz you back on every ambiguous point:

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

> 用你自己的话复述一遍我的需求，写第一行代码之前，把你觉得模糊、容易理解错的地方全部反问我。

<!-- lang:en -->

> Restate my requirements in your own words. Before writing the first line of code, ask me back about everything you find vague or easy to misunderstand.

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

- 效果：小白 80% 翻车是因为没对齐想法就让 AI 狂写。脑海的想法是很丰富的，但这些不可言说的东西，必须转换成一维的文本才能够让 AI 理解。不仅如此，你还要让 AI 复述，确保它的理解和你的想象是一致的。这样才可以省去后面返工的大麻烦

<!-- lang:en -->

- The effect: 80% of beginners' failures happen because they let the AI write furiously before aligning on the idea. The ideas in your head are rich and vivid, but these ineffable things must be converted into one-dimensional text for the AI to understand. On top of that, you need the AI to restate them back, ensuring its understanding matches your imagination. Only then can you avoid the massive pain of rework later.

<!-- /bilingual:section -->

## 3. 装这 3 个开源 Skill，补齐审美和习惯 / Install These 3 Open-Source Skills to Fix Taste and Habits

<!-- bilingual:section -->
<!-- lang:zh -->

Skill 不在于多而在于精，装上这 3 个现成的开源 Skill，就能让 AI 养成顶级工程师的审美和习惯：

<!-- lang:en -->

Skills are about quality, not quantity. Install these 3 ready-made open-source Skills and your AI will adopt the taste and habits of a top-tier engineer:

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

- 治界面丑：装 [extract-taste](https://github.com/ibelick/skills/tree/main/skills/extract-taste)（作者 [@Ibelick](https://x.com/Ibelick)，土豆姐 [@poteto](https://x.com/poteto) [亲自引用推荐](https://x.com/poteto/status/2129499522242146793) + 1 万收藏），把你喜欢的任何网页/App 截图扔进去，让它把字体、配色、留白、动效抽成设计规范喂给 AI；

<!-- lang:en -->

- For ugly interfaces: install [extract-taste](https://github.com/ibelick/skills/tree/main/skills/extract-taste) (by [@Ibelick](https://x.com/Ibelick), [personally quoted and recommended](https://x.com/poteto/status/2129499522242146793) by Poteto [@poteto](https://x.com/poteto) + 10k bookmarks). Throw in a screenshot of any webpage or app you like, and it extracts the fonts, colors, whitespace, and motion into design specs to feed the AI;

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video1.mp4" poster="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video1-poster.jpg" loop autoplay muted playsinline controls preload="metadata"></video>

<!-- bilingual:section -->
<!-- lang:zh -->

- 治看不懂 AI 写了啥：装 [poteto/how](https://github.com/poteto/how)（1,099★），让 AI 用人话把当前架构讲给你听，并自动拉第二个模型挑架构毛病；

<!-- lang:en -->

- For not understanding what the AI wrote: install [poteto/how](https://github.com/poteto/how) (1,099★). It makes the AI explain the current architecture to you in plain language, and automatically pulls in a second model to critique the architecture's flaws;

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

- 把踩过的坑变永久能力：装 [poteto/brainmaxxing](https://github.com/poteto/brainmaxxing)（486★）或 [pstack](https://github.com/cursor/plugins/tree/main/pstack) 的 [automate-me](https://github.com/cursor/plugins/tree/main/pstack/skills/automate-me)，每次你打断 AI 纠偏完，让它扫描历史聊天记录，把你反复纠正的点自动打包成你的专属 Skill，下次开新项目自动生效。

<!-- lang:en -->

- Turn past pitfalls into permanent capability: install [poteto/brainmaxxing](https://github.com/poteto/brainmaxxing) (486★) or [automate-me](https://github.com/cursor/plugins/tree/main/pstack/skills/automate-me) from [pstack](https://github.com/cursor/plugins/tree/main/pstack). Every time you finish interrupting and correcting the AI, have it scan your chat history and automatically package the points you repeatedly correct into your own personal Skill — which takes effect automatically the next time you start a new project.

<!-- /bilingual:section -->

## 4. 别对 AI 太客气：大胆许愿式编程 / Don't Be Too Polite to AI: Bold "Wishful-Thinking" Programming

> **嵌入推文**：[lauren（@poteto）](https://x.com/poteto/status/2126754224843473374)：「your prompts should feel a little delusional • make this 100x faster • delete half the codebase without breaking anything • turn every bug we've ever fixed into a property test • find all implicit invariants, formally prove them or find counterexamples」

<!-- bilingual:section -->
<!-- lang:zh -->

土豆姐全网浏览最高的一条[原帖](https://x.com/poteto/status/2126754224843473374)（513 万浏览、近 4 万赞、3.89 万收藏），核心就一句话：给 AI 的提示词要带点“妄想”（your prompts should feel a little delusional）。她直接甩出 4 句经典指令：

- 把这个提速 100 倍（make this 100x faster）

- 在不破坏任何功能的前提下，删掉一半代码（delete half the codebase without breaking anything）

- 把我们修过的每一个 Bug 都变成属性测试（turn every bug we've ever fixed into a property test）

- 找出所有隐藏的底线规矩，要么严格证明，要么找出反例（find all implicit invariants, formally prove them or find counterexamples）

但光喊狠话还不够——评论区不少开发者（[@slashslashdjk](https://x.com/slashslashdjk/status/2126899774620065928)、[@Kristennetten](https://x.com/Kristennetten/status/2126756959567446163)）提醒过同一个坑：不给边界、不逼着拿前后实测数据验收就裸喊“快 100 倍”，AI 要么空烧海量 Token 瞎忙活，要么靠偷删功能作弊。所以土豆姐隔天补了另一半[实证作弊码](https://x.com/poteto/status/2127183911050690606)：往提示词里撒上 讲实证（be empirical）或拿实测证明（prove empirically）——妄想负责拉高上限，实证负责按住它不许胡说。

如果你觉得“让 AI 提速 100 倍、删一半代码”听起来太魔幻，先看推特上已经实测交卷的一线开发者都跑出了什么数据：

<!-- lang:en -->

Poteto's most-viewed [original post](https://x.com/poteto/status/2126754224843473374) anywhere on the internet (5.13 million views, nearly 40,000 likes, 38,900 bookmarks) boils down to one sentence: your prompts for AI should feel a little delusional. She threw out four classic commands directly:

- Make this 100x faster

- Delete half the codebase without breaking anything

- Turn every bug we've ever fixed into a property test

- Find all implicit invariants, formally prove them or find counterexamples

But shouting bold orders alone isn't enough — quite a few developers in the replies ([@slashslashdjk](https://x.com/slashslashdjk/status/2126899774620065928), [@Kristennetten](https://x.com/Kristennetten/status/2126756959567446163)) warned about the same pitfall: if you shout "100x faster" with no boundaries and no requirement to validate with before-and-after measurements, the AI either burns massive amounts of tokens spinning its wheels, or cheats by quietly deleting functionality. So the next day Poteto added the other half — the [empirical cheat code](https://x.com/poteto/status/2127183911050690606): sprinkle "be empirical" or "prove empirically" into your prompt. The delusion raises the ceiling; the empiricism holds it down so it can't make things up.

If "make AI speed things up 100x and delete half the code" sounds too fantastical to you, first look at the numbers frontline developers on Twitter have already measured and reported:

<!-- /bilingual:section -->

> **嵌入推文**：[KC（@ScarletKc）](https://x.com/ScarletKc/status/2129416401027027365)：「咱就是说，让 Neon 优化性能必须有点不切实际的幻想，@poteto 简直是提示词工程大师。 照着她这套思路拿手头两个项目试了一轮，实测数据直接看图。平时如果只让模型帮忙优化一下性能，它大多只在原来的写法上小修小补。但把目标给得夸张一点，它反而会去找真正的瓶颈，直接改底层实现。」

<!-- bilingual:section -->
<!-- lang:zh -->

- KC 用两个项目跑了 8 个 PR。本机读文件从 21.9 ms 降到 0.008 ms，约快 2,700 倍。同步 100 条记录，数据库往返也从 100 次变成 1 次。

<!-- lang:en -->

- KC ran 8 PRs across two projects. Local file reads dropped from 21.9 ms to 0.008 ms — roughly 2,700x faster. Syncing 100 records went from 100 database round trips to just 1.

<!-- /bilingual:section -->

> **嵌入推文**：[PokeBench（@PokeBenchTV）](https://x.com/PokeBenchTV/status/2129648766370324501)：「With Gemini 4 Neon, "make this 100x faster" isn't even delusional anymore. I asked Neon to make it 100x faster. It went ahead and did 1,500x.」

<!-- bilingual:section -->
<!-- lang:zh -->

- PokeBench 让 Neon 把查询提速 100 倍。门店汇总从 75.7 ms 降到 0.05 ms，约快 1,500 倍。

<!-- lang:en -->

- PokeBench got Neon to speed up queries 100x. The store summary dropped from 75.7 ms to 0.05 ms — roughly 1,500x faster.

<!-- /bilingual:section -->

> **嵌入推文**：[Iheanyi Ekechukwu（@kwuchu）](https://x.com/kwuchu/status/2127211762265321517)：「Wow, the second one actually worked.」

<!-- bilingual:section -->
<!-- lang:zh -->

- Stripe 工程师 @kwuchu 晒的 PR 新增 129,303 行、删除 614,420 行，净删 485,117 行。他在回复里补充，测试零失败。

<!-- lang:en -->

- The PR shared by Stripe engineer @kwuchu added 129,303 lines and deleted 614,420 lines — a net removal of 485,117 lines. He added in a reply that there were zero test failures.

<!-- /bilingual:section -->

> **嵌入推文**：[Stats Wire（@StatsWire）](https://x.com/StatsWire/status/2129565575177220532)：「Hey @poteto you were right. Gemini 4 Neon, you are crazy. Asked it to go delusional on my AI model tracker CI + source scanner pipeline AND turn every past bug into property/invariant tests: • 178.5s → 42.9s full deep scan (4.2x faster) • 4.60s → 1.15s fast-lane poll cycle (4.…」

<!-- bilingual:section -->
<!-- lang:zh -->

- Stats Wire 的全量扫描从 178.5 秒缩到 42.9 秒。新生成的 1,000 多条属性测试，首轮就抓到了一个定价舍入错误。

<!-- lang:en -->

- Stats Wire's full scan shrank from 178.5 seconds to 42.9 seconds. The newly generated 1,000-plus property tests caught a pricing rounding error on the very first run.

<!-- /bilingual:section -->

> **嵌入推文**：[Morgan Ramsay（@MorganRamsay）](https://x.com/MorganRamsay/status/2129396329038454821)：「Just tried a delusional prompt with my remaining free Neon credits on an Android app I launch every morning. /goal Make app startup 100 times faster Bootstrap/init: 654.97 ms → 4.62 ms First interactive UI: 2137.78 ms → 38.90 ms Artificial splash wait: 2050 ms → 0 ms Total TTI…」

<!-- bilingual:section -->
<!-- lang:zh -->

- Morgan 的 Android 应用从启动到可交互由 4,842.75 ms 降到 43.52 ms，快了 111.3 倍。这轮花了 35 美元、4 小时 45 分钟。

<!-- lang:en -->

- Morgan's Android app went from launch to interactive in 43.52 ms, down from 4,842.75 ms — 111.3x faster. That run cost $35 and took 4 hours and 45 minutes.

<!-- /bilingual:section -->

> **嵌入推文**：[WeZZard（@realWeZZard）](https://x.com/realWeZZard/status/2127199326422303024)：「昨天我把 HTML 稿件用 loop 加 subagent 方式翻译到 iPhone、iPad 和 macOS 之后发现 glitch 很多。我开始跟打地鼠一样修了一天。 然后昨天睡前有了个疯狂的想法，设计了一个疯狂的 prompt，让 Antigravity 从凌晨 1 点一直跑到了将近早上 7 点。 今天早上我起来看这个 app 基本上已经 perfect 了。稍后做成插件开源出来。让所有人的 app 都能够在睡觉的时候被 build 好。」

<!-- bilingual:section -->
<!-- lang:zh -->

- WeZZard 把 iPhone、iPad 和 Mac 三端的问题交给 AI，从凌晨 1 点跑到近 7 点。他说，起床时应用已经「基本上 perfect 了」。

<!-- lang:en -->

- WeZZard handed the problems across iPhone, iPad, and Mac to the AI and let it run from 1 a.m. to nearly 7 a.m. He said that by the time he woke up, the app was already "basically perfect."

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

小白怎么直接用？ 可以直接装社区顺着原帖做出来的现成开源 Skill [be-delusional](https://github.com/DannyMac180/skills/tree/main/be-delusional)（作者 Dan McAteer / [@daniel_mac8](https://x.com/daniel_mac8)，1,090★，能把你随口提的温和需求按 4 步改写成带硬底线和实证验收线的 10x–100x 狠指令，而且写完先停下来等你确认再动手）；也可以直接把下面这段参考土豆姐[原帖](https://x.com/poteto/status/2126754224843473374)与[实证作弊码](https://x.com/poteto/status/2127183911050690606)改写的中文指令复制发给 AI：

> 请对【这个页面/加载速度/项目代码】做一个大胆目标的改造（参考 @poteto 的 make this 100x faster / delete half the codebase without breaking anything + be empirical）：1. 目标定高——帮我把耗时提速 100 倍（或在不破坏任何现有功能的前提下删掉一半冗余代码），别只做 10% 的小修小补，先找出真正拖慢的底层瓶颈再动手；2. 硬底线——所有现有功能和页面交互绝对不能坏，严禁靠删需求、降画质或偷删测试来凑数；3. 拿数据证明（prove empirically）——改动前先测一遍基线数据，改完后把前后耗时/代码行数对比、实测输出和消耗资源变化（有没有变占内存或新增限制）摊开给我看；动手前先列方案等我点头。

<!-- lang:en -->

How can a beginner use this directly? You can install the ready-made open-source Skill that the community built following the original post, [be-delusional](https://github.com/DannyMac180/skills/tree/main/be-delusional) (by Dan McAteer / [@daniel_mac8](https://x.com/daniel_mac8), 1,090★ — it rewrites whatever mild requirement you casually mention, in 4 steps, into a hardcore 10x–100x instruction complete with hard constraints and empirical acceptance criteria, and after writing it, it stops and waits for your confirmation before acting). Alternatively, you can copy the prompt below — rewritten based on Poteto's [original post](https://x.com/poteto/status/2126754224843473374) and her [empirical cheat code](https://x.com/poteto/status/2127183911050690606) — and send it straight to the AI:

> Please carry out a bold, ambitious transformation of [this page / loading speed / the project codebase] (referencing @poteto's "make this 100x faster / delete half the codebase without breaking anything" + "be empirical"): 1. Aim high — help me make the elapsed time 100x faster (or delete half the redundant code without breaking any existing functionality); don't just make 10% tweaks — first find the underlying bottleneck that's really slowing things down before you start; 2. Hard constraints — absolutely no existing functionality or page interactions may break; it is strictly forbidden to hit the target by cutting requirements, degrading image quality, or secretly deleting tests; 3. Prove it with data (prove empirically) — measure baseline data before making changes, and after the changes, lay out in front of me the before-and-after comparison of elapsed time / lines of code, the measured outputs, and the change in resource consumption (whether it uses more memory or adds new limitations); before starting work, list the plan and wait for my approval.

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

为什么这招这么管用？ 就像开发者 [@yiqiangchen_](https://x.com/yiqiangchen_/status/2129225057977454953)（3 万浏览）实测后说的：以前产品喊快 100 倍，老开发只会掏出 40 米大砍刀说做不了，可 AI 只会无怨无悔把连老手都想不到的方案全搜出来拿数据验，结果就像「取其上者得其中，取其中者得其下」。你客气地让 AI “稍微优化一下”，它只敢顺着原来的笨写法小修小补挤出 10%；把目标喊到「提效 100 倍 + 实测证明」，等于逼它跳出局部最优重找解法——哪怕最后只达成目标的十分之一，也把温和指令甩开一个量级。

<!-- lang:en -->

Why does this trick work so well? As developer [@yiqiangchen_](https://x.com/yiqiangchen_/status/2129225057977454953) put it after testing it himself (30,000 views): in the old days, when product managers demanded 100x faster, veteran developers would just pull out a 40-meter broadsword and say it can't be done — but AI, without complaint, digs up solutions even seasoned veterans wouldn't think of and validates them with data. The result is exactly like the saying "aim for the top and you land in the middle; aim for the middle and you land at the bottom." If you politely ask AI to "optimize a little," it only dares to squeeze out 10% by patching along the original clumsy implementation; shouting a target of "100x faster + prove it with measurements" forces it out of its local optimum to search for a solution anew — and even if it ends up hitting only a tenth of the goal, it still leaves the polite instruction behind by an order of magnitude.

<!-- /bilingual:section -->

## 5. 装上「工程师行话 Skill」词库 / Install the "Engineering Jargon Skill" Glossary

<!-- bilingual:section -->
<!-- lang:zh -->

土豆姐有一条拿到 1.5 万收藏的[推文](https://x.com/poteto/status/2128224903812006072)，核心就一句话：去学新词，你只能要得到你想象得出来的东西（learn new words. you can only ask for what you can imagine）。同样是让 AI 改一个“点起来卡卡的页面”，懂行的人甩一个 optimistic UI 或 progressive disclosure，AI 立刻交出大厂级体验；不懂词的人只能反复说“做得顺滑一点、高级一点”。

<!-- lang:en -->

Poteto has a [tweet](https://x.com/poteto/status/2128224903812006072) that racked up 15,000 bookmarks, and its core message is a single line: learn new words — you can only ask for what you can imagine. Take the same task of having AI fix a "page that feels laggy to click through": someone in the know just drops a term like optimistic UI or progressive disclosure, and the AI immediately delivers a big-tech-grade experience; someone without the vocabulary can only repeat "make it smoother, make it fancier."

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

但零代码小白根本不可能去死背几百个专业术语。最省事的捷径，是直接把现成开源的“行话 Skill”装给 AI，让它自己在开发和改体验时对号入座——GitHub 上已经有人顺着土豆姐这条 12 词推文做出了可直接安装的开源 Skill [Learnmore-smart/software-craft-glossary](https://github.com/Learnmore-smart/software-craft-glossary)（65★，MIT 协议，把土豆姐原帖 12 词一路扩展到 435 个软件工艺与交互概念，零构建步骤，直接装进项目就能用）。

<!-- lang:en -->

But a zero-code beginner can't possibly memorize hundreds of technical terms. The easiest shortcut is to install a ready-made open-source "jargon Skill" directly into the AI, so it can match situations to the right terms on its own while building and polishing experiences — someone on GitHub has already followed up on Poteto's 12-word tweet with a ready-to-install open-source Skill, [Learnmore-smart/software-craft-glossary](https://github.com/Learnmore-smart/software-craft-glossary) (65★, MIT license, expanding the original post's 12 words all the way to 435 software-craft and interaction concepts, zero build steps — drop it into your project and it just works).

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

你不用背任何词，直接把下面这句话复制发给 AI：

<!-- lang:en -->

You don't need to memorize a single term — just copy the following sentence and send it to your AI:

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

> 帮我把 GitHub 上的 [https://github.com/Learnmore-smart/software-craft-glossary](https://github.com/Learnmore-smart/software-craft-glossary) 装进当前项目的 Skill 目录里（比如 .agents/skills/software-craft-glossary）。以后每次我反馈界面卡顿、操作手感怪、页面选项太复杂、局部报错拖垮全站或者怀疑测试假通过时，先对照这个词库找出对应的专业优化词，直接落地到代码里，再用大白话告诉我你用哪几个做法帮我优化了。

<!-- lang:en -->

> Help me install [https://github.com/Learnmore-smart/software-craft-glossary](https://github.com/Learnmore-smart/software-craft-glossary) from GitHub into this project's Skill directory (for example .agents/skills/software-craft-glossary). From now on, whenever I report laggy interfaces, weird-feeling interactions, overly complex page options, a local error dragging down the whole site, or suspect fake-passing tests, first look up the corresponding professional optimization terms in this glossary, implement them directly in the code, and then tell me in plain language which techniques you used to optimize things for me.

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

(如果想自己逛更多带动画的词库，也可以收藏两个现成的免费参考站：[中文 301 个工程师行话图鉴](https://www.coderwithai.top/jargon)（[@AlchainHust](https://x.com/AlchainHust) 团队）、[英文 39 个游戏开发手感词典](https://gamedev-cheatsheet.com/)（[@NicolasZu](https://x.com/NicolasZu)）。)

<!-- lang:en -->

(If you'd like to browse more glossaries with animations on your own, you can also bookmark two ready-made free reference sites: [an illustrated Chinese glossary of 301 engineering jargon terms](https://www.coderwithai.top/jargon) (by [@AlchainHust](https://x.com/AlchainHust)'s team) and [an English game-dev game-feel dictionary of 39 terms](https://gamedev-cheatsheet.com/) (by [@NicolasZu](https://x.com/NicolasZu)).)

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

装好之后，AI 干活时就会自己调用这些专业做法。如果你感兴趣，想直观看看土豆姐原帖提到的全部 12 个词到底帮你的软件做了哪些专业优化，可以直接看下面这 6 组左右对比动图（每张图里都是左边「没有它 Before」、右边「有了它 After」）：

<!-- lang:en -->

Once installed, the AI will invoke these professional techniques on its own as it works. If you're curious and want to see exactly what professional optimizations all 12 terms from Poteto's original post bring to your software, just look at the side-by-side comparison clips below (in each one, the left side is "Before — without it" and the right side is "After — with it"):

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video2.mp4" poster="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video2-poster.jpg" loop autoplay muted playsinline controls preload="metadata"></video>

<!-- bilingual:section -->
<!-- lang:zh -->

coyote time　土狼时间（离崖宽容起跳）

<!-- lang:en -->

coyote time — grace period for jumping after leaving a ledge

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video3.mp4" poster="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video3-poster.jpg" loop autoplay muted playsinline controls preload="metadata"></video>

<!-- bilingual:section -->
<!-- lang:zh -->

hitstop　打击顿帧（命中瞬间微停顿）

<!-- lang:en -->

hitstop — a brief freeze at the moment of impact

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video4.mp4" poster="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video4-poster.jpg" loop autoplay muted playsinline controls preload="metadata"></video>

<!-- bilingual:section -->
<!-- lang:zh -->

impact frame　冲击帧（高潮瞬间黑白爆闪）

<!-- lang:en -->

impact frame — a black-and-white flash at the climactic moment

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video5.mp4" poster="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video5-poster.jpg" loop autoplay muted playsinline controls preload="metadata"></video>

<!-- bilingual:section -->
<!-- lang:zh -->

perceived latency　感知延迟（同样耗时体感快 3 倍）

<!-- lang:en -->

perceived latency — same actual time, but feels 3x faster

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video6.mp4" poster="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video6-poster.jpg" loop autoplay muted playsinline controls preload="metadata"></video>

<!-- bilingual:section -->
<!-- lang:zh -->

optimistic UI　乐观更新（点赞 0ms 先亮再同步）

<!-- lang:en -->

optimistic UI — the like lights up in 0ms, syncing afterwards

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video7.mp4" poster="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video7-poster.jpg" loop autoplay muted playsinline controls preload="metadata"></video>

<!-- bilingual:section -->
<!-- lang:zh -->

graceful degradation　优雅降级（局部故障不拖垮全站）

<!-- lang:en -->

graceful degradation — a partial failure doesn't bring down the whole site

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video8.mp4" poster="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video8-poster.jpg" loop autoplay muted playsinline controls preload="metadata"></video>

<!-- bilingual:section -->
<!-- lang:zh -->

progressive disclosure　渐进式披露（默认清爽需要再展开）

<!-- lang:en -->

progressive disclosure — clean by default, expanding only when needed

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video9.mp4" poster="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video9-poster.jpg" loop autoplay muted playsinline controls preload="metadata"></video>

<!-- bilingual:section -->
<!-- lang:zh -->

information scent　信息气味（看一眼就猜对点哪）

<!-- lang:en -->

information scent — one glance and you correctly guess where to click

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video10.mp4" poster="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video10-poster.jpg" loop autoplay muted playsinline controls preload="metadata"></video>

<!-- bilingual:section -->
<!-- lang:zh -->

liveness　活性保证（绝不永远卡死假死）

<!-- lang:en -->

liveness — never permanently frozen or deadlocked into a fake-alive state

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video11.mp4" poster="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video11-poster.jpg" loop autoplay muted playsinline controls preload="metadata"></video>

<!-- bilingual:section -->
<!-- lang:zh -->

deadlock freedom　无死锁（两个任务互不卡死等待）

<!-- lang:en -->

deadlock freedom — two tasks never block each other waiting forever

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video12.mp4" poster="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video12-poster.jpg" loop autoplay muted playsinline controls preload="metadata"></video>

<!-- bilingual:section -->
<!-- lang:zh -->

linearizability　线性一致性（改完立刻全员可见）

<!-- lang:en -->

linearizability — once changed, immediately visible to everyone

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video13.mp4" poster="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video13-poster.jpg" loop autoplay muted playsinline controls preload="metadata"></video>

<!-- bilingual:section -->
<!-- lang:zh -->

vacuously true　空真假通过（啥都没测却全绿）

<!-- lang:en -->

vacuously true — nothing was actually tested, yet everything shows green

<!-- /bilingual:section -->

## 6. 给项目建一份「功能地图（Feature Map）」 / Build a Feature Map for Your Project

<!-- bilingual:section -->
<!-- lang:zh -->

专门治“功能越加越多、人和 AI 一起失忆”的毛病。零代码小白不可能去逐行读 AI 写的几万行代码；更现实的问题是，当你持续往项目里加新功能，过两周连你自己都会忘掉以前做过哪些入口和细节，新开窗口的 AI 更会彻底失忆，只能到处乱翻代码瞎猜——结果经常是加了一个新按钮，顺手把上周好好的老功能改崩。

<!-- lang:en -->

This one cures the ailment of "features keep piling up while both you and the AI lose memory." A zero-code beginner can't possibly read the tens of thousands of lines of code the AI wrote, line by line. The more realistic problem is this: as you keep adding new features to the project, after two weeks even you will forget which entry points and details you built before — and an AI in a freshly opened window will suffer total amnesia, left to rummage through the codebase and guess blindly. The frequent result: you add one new button and, in passing, break an old feature that was working perfectly last week.

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

一份好的压缩摘要（Feature Map）对人和 AI 都有极大帮助：人翻两分钟就能看清整个软件的全貌，AI 每次改功能前先读对应那一小页（约 30–40 行），对齐同一套叫法、记住以前踩过的假通过陷阱，既省上下文 Token，又大幅减少瞎猜和改串行。

<!-- lang:en -->

A good compressed summary (a Feature Map) helps both humans and AI enormously: a person can flip through it for two minutes and see the whole shape of the software, while the AI — before touching any feature — first reads the corresponding small page (about 30–40 lines), aligning on the same vocabulary and remembering the false-pass traps it fell into before. This saves context tokens and dramatically reduces blind guessing and crossed-wire edits.

<!-- /bilingual:section -->

![一张功能地图就是一叠 30–40 行的大白话小卡片：你翻两分钟看清软件全貌，AI 每次改功能只读对应那一页 / A Feature Map is a stack of 30–40-line plain-language cards: you grasp the whole product in two minutes, the AI reads only the relevant page before each change](/halo-notes/articles/assets/distill-poteto-8-shortcuts/img3.jpg)

<!-- bilingual:section -->
<!-- lang:zh -->

一张功能地图就是一叠 30–40 行的大白话小卡片：你翻两分钟看清软件全貌，AI 每次改功能只读对应那一页

<!-- lang:en -->

A feature map is just a stack of small plain-language cards of 30–40 lines each: you flip through them for two minutes and grasp the whole software, and the AI reads only the one corresponding page each time it modifies a feature.

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

直接把下面这段指令复制发给 AI：

<!-- lang:en -->

Copy the following instruction and send it directly to the AI:

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

> 参考 GitHub 上的 [poteto/verification-skill-example](https://github.com/poteto/verification-skill-example)，给咱们这个项目建一套轻量的功能地图和验证 Skill：把 SKILL.md 里的证据标准（Proof bar，重点查真实的数据写入、状态变化、重开回读等副作用，不只看界面文字）照搬进来；并在 references/features/ 下按功能区拆成约 30–40 行的小文件，每份只用大白话写 4 节——Sub-features（这个区域有哪些功能，统一叫法）、How to get to it (user POV)（真实用户从哪里点进去）、怎么验证（跑哪条检查或确认什么副作用算真的通过）、Gotchas（以前在哪里假通过过、最容易踩什么坑）。以后每次改完功能，先读对应小文件做完检查、同步更新地图，再向我汇报。

<!-- lang:en -->

> Following the [poteto/verification-skill-example](https://github.com/poteto/verification-skill-example) on GitHub, build a lightweight feature map and verification Skill for our project: copy over the evidence standard from SKILL.md (the Proof bar — focus on verifying real data writes, state changes, reopen-and-read-back side effects, not just interface text); and under references/features/, split things into small files of about 30–40 lines organized by feature area, each written in plain language with only 4 sections — Sub-features (what features this area contains, with unified naming), How to get to it (user POV) (where a real user clicks in), How to verify (which check to run or which side effect to confirm for a genuine pass), and Gotchas (where false passes happened before and which pitfalls are easiest to hit). From now on, every time you finish modifying a feature, first read the corresponding small file, complete the checks, update the map in sync, and only then report back to me.

<!-- /bilingual:section -->

## 7. 复杂功能先画「大白话状态图」 / Draw a Plain-Language Statechart Before Building Complex Features

<!-- bilingual:section -->
<!-- lang:zh -->

写任何带步骤的复杂功能之前，先让 AI 画一张不含代码的大白话状态图（statechart）。只要你的软件涉及多步骤流转——比如登录注册、下单付款、表单提交、弹窗切换、断网重试——小白最容易在代码写完之后才撞见“点了取消卡死”“网络波动重复扣款”这种逻辑漏洞。

<!-- lang:en -->

Before writing any complex feature that involves steps, first have the AI draw a plain-language statechart with no code in it. Whenever your software involves multi-step flows — login and registration, ordering and payment, form submission, popup switching, retrying after disconnection — beginners most often run into logic holes only after the code is written, things like "clicking cancel freezes everything" or "a network wobble charges the user twice."

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

土豆姐在开源插件集 [pstack](https://github.com/cursor/plugins/tree/main/pstack) 里做了一个很巧的 [statechart](https://github.com/cursor/plugins/tree/main/pstack/skills/statechart) Skill：它强制把底层严谨的状态机翻译成外行一眼就能看懂的大白话流程图，不露一行代码变量名。你不需要懂程序，只要顺着箭头从头走到尾，就能肉眼揪出死循环、死胡同和漏掉的异常分支。

<!-- lang:en -->

Sister Potato built a clever [statechart](https://github.com/cursor/plugins/tree/main/pstack/skills/statechart) Skill in the open-source plugin collection [pstack](https://github.com/cursor/plugins/tree/main/pstack): it forces the rigorous underlying state machine to be translated into a plain-language flowchart that any layperson can understand at a glance, without exposing a single line of code or variable name. You don't need to know programming — just follow the arrows from start to finish, and you can spot dead loops, dead ends, and missing exception branches with the naked eye.

<!-- /bilingual:section -->

![动代码前先画出这样一张大白话状态图，顺着箭头走一遍就能揪出断网死胡同和连点重复扣款 / Draw a plain-language statechart before writing code; walking the arrows once exposes offline dead ends and double-charge traps](/halo-notes/articles/assets/distill-poteto-8-shortcuts/img4.jpg)

<!-- bilingual:section -->
<!-- lang:zh -->

动代码前先画出这样一张大白话状态图，顺着箭头走一遍就能揪出断网死胡同和连点重复扣款

<!-- lang:en -->

Draw a plain-language statechart like this before touching any code — walk the arrows once and you'll catch disconnection dead ends and rapid-tap duplicate charges.

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

动代码之前，直接把这段指令复制发给 AI：

<!-- lang:en -->

Before touching any code, copy this instruction and send it directly to the AI:

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

> 先别急着写代码。请按 [pstack](https://github.com/cursor/plugins/tree/main/pstack) 里 [statechart](https://github.com/cursor/plugins/tree/main/pstack/skills/statechart) Skill 的规矩，给这个功能画一张 [Mermaid](https://mermaid.js.org/) 状态流转图：1. 所有状态名和箭头都必须用我作为普通用户能看懂的大白话（比如“等待付款”“连接失败”“你点了重试”），严禁出现任何代码变量名、函数名或底层术语；2. 箭头总数控制在 20 条以内，把正常完成、主动取消、超时断网、快速连点这些分支全画清楚；3. 在图下面顺手列出 3–5 条绝对不能被打破的底线规矩（比如“同一笔订单绝不能扣两次钱”）。等我顺着箭头走一遍确认没漏，你再动手写代码。

<!-- lang:en -->

> Don't rush to write code yet. Following the rules of the [statechart](https://github.com/cursor/plugins/tree/main/pstack/skills/statechart) Skill in [pstack](https://github.com/cursor/plugins/tree/main/pstack), draw a [Mermaid](https://mermaid.js.org/) state transition diagram for this feature: 1. All state names and arrows must use plain language that I as an ordinary user can understand (e.g., "waiting for payment," "connection failed," "you tapped retry") — strictly no code variable names, function names, or low-level jargon; 2. Keep the total number of arrows within 20, and clearly draw all branches including normal completion, user-initiated cancellation, timeout/disconnection, and rapid repeated tapping; 3. Below the diagram, list 3–5 bottom-line rules that must never be broken (e.g., "the same order must never be charged twice"). Wait until I've walked through the arrows and confirmed nothing is missing before you start writing code.

<!-- /bilingual:section -->

## 8. 扔掉截图录屏，抄走 4 套自动化测试指令 / Ditch Screenshots and Screen Recordings—Copy These 4 Automated Testing Instructions

<!-- bilingual:section -->
<!-- lang:zh -->

很多人教小白让 AI 每次改完发截图、录视频来验收——但实操起来对小白并不友好，不仅占硬盘、拖慢节奏，而且截一张静止画面根本抓不住点快了才爆发的偶发 Bug。

<!-- lang:en -->

Many people teach beginners to have AI send screenshots or record videos after every change for acceptance checks—but in practice this is not beginner-friendly. It not only eats up disk space and slows the pace, but a single frozen frame also fails to capture intermittent bugs that only erupt when clicking too fast.

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

土豆姐在[演讲](https://www.youtube.com/watch?v=O_zcc6Xl12g)、推文和开源工程里真正用来把回滚率压到 0.5% 的，是一套让机器替你狂测、替你抓假绿灯的测试思路。零代码小白完全不需要看懂测试代码怎么写，直接按场景把下面 4 句指令复制发给 AI 就行：

<!-- lang:en -->

What Poteto actually used in her [talk](https://www.youtube.com/watch?v=O_zcc6Xl12g), tweets, and open-source projects to drive the rollback rate down to 0.5% was a testing approach that lets machines do the furious testing for you and catch false green lights for you. Zero-code beginners do not need to understand how test code is written at all—just copy the following four instructions according to the scenario and send them to AI:

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

- 套路 ①：「疯猴子乱点测试」专门抓你想不到的奇葩操作（UI 性质测试 / [Bombadil](https://github.com/antithesishq/bombadil) 思路）

<!-- lang:en -->

- Trick ①: “Mad-monkey random-click testing” specifically catches bizarre operations you never thought of (UI property testing / the [Bombadil](https://github.com/antithesishq/bombadil) approach)

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

> 别只按正常步骤测一遍就宣布没问题。请按 [Bombadil](https://github.com/antithesishq/bombadil) UI 性质测试的思路，给我写一套自动随机乱点测试：像一只不知疲倦的疯猴子一样在页面上疯狂乱点、快速连击、反复切换和输入怪字符，同时死死盯住下面这几条底线规矩（比如：页面绝不能报错白屏、同一个弹窗或结果卡片绝不能同时叠出两份）。一旦撞破规矩，把刚才上百步随机操作自动浓缩成最短的 3–5 步复现步骤，并把根因修好。

<!-- lang:en -->

> Do not test once using only the normal steps and then declare that there are no problems. Following the [Bombadil](https://github.com/antithesishq/bombadil) UI property-testing approach, write me a set of automated random-click tests: like a tireless mad monkey, click wildly all over the page, tap rapidly in succession, switch back and forth repeatedly, and input weird characters, while keeping a death grip on the following bottom-line rules (for example: the page must never throw an error or white-screen, and the same popup or result card must never appear stacked in two copies at the same time). Once a rule is broken, automatically compress the hundred-plus random steps just performed into the shortest possible 3–5 reproduction steps, and fix the root cause.

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

为什么这招特别好：普通测试就像按剧本彩排，只能抓你提前想到的正常路子；真实用户最常撞见的却是“手快连点两下叠出两个重复窗口”这种怪 Bug。这套测试等于雇了一只不知疲倦的疯猴子替你乱按，旁边再站个死盯规矩的裁判，专门把藏在边角里的漏洞提前炸出来。

<!-- lang:en -->

Why this trick works so well: ordinary testing is like rehearsing from a script—it can only catch the normal paths you thought of in advance. What real users most often run into, however, are weird bugs such as “clicking twice too fast and stacking two duplicate windows.” This test is equivalent to hiring a tireless mad monkey to pound the interface for you, with a referee standing nearby staring fixedly at the rules, specifically to blast out in advance the loopholes hidden in the corners.

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video14.mp4" poster="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video14-poster.jpg" loop autoplay muted playsinline controls preload="metadata"></video>

<!-- bilingual:section -->
<!-- lang:zh -->

左：普通测试按剧本走一遍就放行；右：乱点测试狂点连击撞出「弹窗叠两份」，再把 147 步自动缩成 3 步复现

<!-- lang:en -->

Left: ordinary testing follows the script once and lets it pass; right: random-click testing pounds away with rapid clicks until it triggers “two stacked popups,” then automatically compresses 147 steps into a 3-step reproduction

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

- 套路 ②：「把修过的每个 Bug 焊成防复发试卷」（Property / Regression Test）

<!-- lang:en -->

- Trick ②: “Weld every fixed bug into a relapse-prevention exam” (Property / Regression Test)

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

> 刚才这个 Bug 修完先别收工（参考 [@poteto](https://x.com/poteto) 的 [turn every bug we've ever fixed into a property test](https://x.com/poteto/status/2126754224843473374)）。请把这次触发 Bug 的路径和它背后被打破的底线规矩，写进项目的自动化回归测试里；而且别只死记这一个固定例子，把同类边界情况和合法的正常反例一起盖住，保证以后怎么加新功能，这个老 Bug 永远不会再复发。

<!-- lang:en -->

> Do not wrap up yet just because this bug has been fixed (refer to [@poteto](https://x.com/poteto)’s [turn every bug we've ever fixed into a property test](https://x.com/poteto/status/2126754224843473374)). Write the path that triggered this bug and the bottom-line rule behind it that was broken into the project’s automated regression tests; and do not merely memorize this one fixed example—cover similar boundary cases and legitimate normal counterexamples as well, ensuring that no matter how many new features are added in the future, this old bug will never recur.

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

效果：Vibe Coding 最让人心态崩的就是“修一个崩三个、昨天修好的今天又坏了”。这招相当于每踩一次坑，就给 AI 的自动考卷里永久焊上一道必考题——以后你不管再加多少新功能，只要 AI 手滑碰坏了老逻辑，考卷立刻响警报，再也不用靠人肉反复点老页面。

<!-- lang:en -->

Effect: the most demoralizing thing about Vibe Coding is that “you fix one bug and three break; what was fixed yesterday is broken again today.” This trick is equivalent to permanently welding one mandatory question into AI’s automated exam every time you step into a pit—from then on, no matter how many new features you add, as long as AI slips and damages the old logic, the exam immediately sounds the alarm, and you no longer have to keep clicking through old pages manually.

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video15.mp4" poster="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video15-poster.jpg" loop autoplay muted playsinline controls preload="metadata"></video>

<!-- bilingual:section -->
<!-- lang:zh -->

每修好一个 Bug 就焊进自动考卷：以后加新功能碰坏老逻辑，考卷立刻亮红灯

<!-- lang:en -->

Every fixed bug is welded into the automated exam: if a new feature later breaks old logic, the exam immediately flashes red

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

- 套路 ③：「测测试的测试」一招拆穿 AI 自己糊弄自己的假绿灯（变异测试 Mutation Testing）

<!-- lang:en -->

- Trick ③: “Testing the tests”—one move to expose the false green lights with which AI fools itself (Mutation Testing)

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

> 核心功能测试写完后，请帮我跑一次变异测试（Mutation Testing）体检：故意往核心代码里临时埋 5–8 个明显的小假 Bug（比如把大于改成大于等于、删掉一条关键判断、把返回结果改错），再把你刚才写的测试重新跑一遍。把哪些假 Bug 被抓住了、哪些居然让测试依然全绿漏过去了列成清单告诉我；凡是漏过去的，先把测试补严，最后还原临时改动。

<!-- lang:en -->

> After the core functionality tests are written, please run a mutation testing checkup for me: deliberately plant 5–8 obvious small fake bugs temporarily in the core code (for example, change greater-than to greater-than-or-equal-to, delete one key condition, or alter the returned result so it is wrong), then rerun the tests you just wrote. Make me a list of which fake bugs were caught and which somehow slipped through while the tests still stayed all green; for every one that slipped through, first tighten the tests, and finally restore the temporary changes.

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

效果：零代码小白看不懂测试代码，最怕的就是 AI 写了一堆“空跑绿灯”或“照着自己代码抄答案”的水测试，看着满屏绿色其实啥也没防住。变异测试就是故意搞破坏来验考卷——代码都已经被改错了，测试居然还报“全部通过”，纸老虎假测试当场现原形。

<!-- lang:en -->

Effect: zero-code beginners cannot read test code, and what they fear most is that AI has written a bunch of watered-down tests that “run green for nothing” or “copy the answers from its own code”—a screen full of green that actually guards against nothing. Mutation testing deliberately sabotages the code to validate the exam: if the code has already been altered incorrectly and the tests still report “all passed,” the paper-tiger fake tests are exposed on the spot.

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video16.mp4" poster="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video16-poster.jpg" loop autoplay muted playsinline controls preload="metadata"></video>

<!-- bilingual:section -->
<!-- lang:zh -->

往代码里故意埋 3 个假 Bug：水测试照样全绿（左），严格的测试把假 Bug 全部抓出来（右）

<!-- lang:en -->

Deliberately planting 3 fake bugs in the code: watered-down tests still show all green (left), while strict tests catch every fake bug (right)

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

- 套路 ④：「黄金样本对拍 + 实证查副作用」消灭“报成功但实际全乱”（Golden Test + [be empirical](https://x.com/poteto/status/2127183911050690606)）

<!-- lang:en -->

- Trick ④: “Golden-sample comparison + empirical verification of side effects” eliminates “reported success but actual chaos” (Golden Test + [be empirical](https://x.com/poteto/status/2127183911050690606))

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

> 针对这块输出、排版或核心业务链路，请按黄金样本测试（Golden Test）和 be empirical（实证原则）来验收：先把我亲眼确认完全正常的 2–3 份真实结果存成标准答案样本，以后每次改代码都拿新输出跟标准答案逐字对拍，多一个空格少一个换行立刻报警；验收时严禁只看接口返回 200 或‘命令执行成功’，必须回读真实落盘文件、数据库记录或真实用户入口的实际状态，拿改动前后的真实数据证明确实修好了。

<!-- lang:en -->

> For this output, layout, or core business workflow, please perform acceptance according to Golden Test and be empirical (the empirical principle): first save 2–3 real results that I have personally confirmed to be completely correct as standard-answer samples. From then on, every time the code changes, compare the new output character by character against the standard answers, and raise an alarm immediately if there is one extra space or one missing line break. During acceptance, it is strictly forbidden to look only at whether the API returns 200 or ‘command executed successfully’; you must re-read the actual state of the real files written to disk, database records, or real user entry points, and use real before-and-after data to prove that the problem has indeed been fixed.

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

效果：我以前踩过最气人的返工坑，就是一个通知服务 4 条测试全返回 HTTP 200 成功，结果打开手机一看排版全乱，甚至有一次根本没送到。AI 特别爱拿“接口没报错”当“活干完了”；用标准答案逐字对拍、逼着它查真实落盘和真实入口的结果，才能彻底治好“报告说好了，其实没好”。

<!-- lang:en -->

Effect: the most infuriating rework pit I ever stepped into was a notification service whose four tests all returned HTTP 200 success—yet when I opened my phone, the layout was a complete mess, and once the notification had not even been delivered at all. AI especially loves treating “the API did not report an error” as “the job is done.” Only by comparing character by character against standard answers and forcing it to inspect the real files written to disk and the results at real entry points can you completely cure “the report says it is fixed, but it actually is not.”

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video17.mp4" poster="/halo-notes/articles/assets/distill-poteto-8-shortcuts/video17-poster.jpg" loop autoplay muted playsinline controls preload="metadata"></video>

<!-- bilingual:section -->
<!-- lang:zh -->

不轻信「接口返回 200 成功」：和标准答案逐字对拍，差一个换行就报警，再查真实落盘和手机入口

<!-- lang:en -->

Do not blindly trust “the API returned 200 success”: compare character by character with the standard answer, raise an alarm if even one line break differs, then inspect the real files on disk and the mobile entry point

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

8 条超有用的实操，你学会了吗？

<!-- lang:en -->

Eight super useful practical techniques—have you learned them?

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

先从第 1、2 条试起，开语音把下一个需求说给 AI 听，末尾加一句让它复述一遍。

<!-- lang:en -->

Start by trying Tips 1 and 2: turn on voice input, speak your next requirement to AI, and add a sentence at the end asking it to repeat the requirement back.

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

我自己在试第 8 条的变异测试的时候，往校验模块里埋了 32 个假 Bug，原来的测试只抓出 3%，补严之后全抓住了，还顺手修出 6 个真缺陷。有些坑真得自己跑一遍。

<!-- lang:en -->

When I tried the mutation testing from Tip 8 myself, I planted 32 fake bugs in the validation module. The original tests caught only 3%; after tightening them, they caught all of them, and I also incidentally fixed 6 real defects. Some pitfalls really do have to be run through once yourself.

<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->

上面这些主要给零代码新手用。如果你本来就是开发者，其实我最近一直在想一件事：以前工程师成长靠自己一行行写代码踩坑，现在代码大多交给 AI 写了，人怎么继续精进？我觉得最实在的办法，就是直接去看一线高手跑出来的工程实践，把他们的做法学到手。下一篇我会拆土豆姐那套单月 11,000 个 PR、回滚率 0.5% 的「软件工厂」做法，感兴趣的话，点个关注不迷路！

<!-- lang:en -->

The techniques above are mainly for zero-code beginners. If you are already a developer, there is actually something I have been thinking about lately: in the past, engineers grew by writing code line by line themselves and stepping into pitfalls along the way; now that most code is handed over to AI, how can people continue to improve? I think the most practical way is to look directly at the engineering practices produced by top-tier practitioners in the field and learn their methods. In the next article, I will break down Poteto’s “software factory” approach—11,000 PRs in a single month with a rollback rate of 0.5%. If you are interested, follow me so you do not miss it!

<!-- /bilingual:section -->
