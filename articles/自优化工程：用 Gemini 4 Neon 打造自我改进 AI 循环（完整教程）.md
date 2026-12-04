# 自优化工程：用 Gemini 4 Neon 打造自我改进 AI 循环（完整教程） / Autoresearch Engineering: Build a Self-Improving AI Loop With Gemini 4 Neon (Full Course)

- 原始链接：https://x.com/argona0x/status/2127730480871047656
- 作者：Argona0x（[@Argona0x](https://x.com/Argona0x)）
- 发布时间：2026-12-01

![自优化工程：用 Gemini 4 Neon 打造自我改进 AI 循环 封面 / Autoresearch Engineering cover](/halo-notes/articles/assets/x-2127699429721313280/cover.jpg)

---

<!-- bilingual:section -->

<!-- lang:zh -->

大多数人还坐在聊天窗口里，一条提示一条提示地手把手盯着 AI 干活。

- 你写一条提示词，拿到一份平平的初稿，自己动手改几个词，然后再来二十来回；
- 或者不停地让聊天"再改好一点"，直到它把原本好好的部分也改坏。

这门 8 步教程把 Gemini 4 Neon 变成你笔记本上的一条自我改进循环：你只设定一次目标，按下运行，然后让它跑 50 到 100 个真实版本，直到只留下最好的那一个。

<!-- lang:en -->

Most people still sit in a chat window babysitting AI one prompt at a time.

- You write a prompt, get a flat first draft, tweak a few words yourself, and hit enter twenty more times.
- Or you keep telling the chat to "make it better" until it breaks the parts that already worked.

This 8-step course turns Gemini 4 Neon into a self-improving loop on your own laptop. You set the goal once, hit run, and let it test 50 to 100 real versions until only the best one stays.

<!-- /bilingual:section -->

> 见原推文：[@Argona0x on X](https://x.com/Argona0x/status/2124953374349013449)

<!-- bilingual:section -->

<!-- lang:zh -->

如果你觉得自主 AI 循环只属于拥有庞大服务器集群的研究者——几个月前我也是这么想的。

然后 Google 发布了 Gemini 4 Neon，跑一百次尝试的成本一下子不再是天价。上面那场实时运行里，Neon 在 52 分钟内拿下了总收益的 92%，只花了 1.74 美元。它以同样的上限封顶，成本是 Fable 5.2 的 1/7.6，最终成绩还比 Claude Opus 5.5 强 1.76 倍。

同样的循环在普通硬件上也能跑。一位独立开发者在一台普通 MacBook 上零成本运行它，打败了苹果自带的自动纠错：他的循环把打字错误削减了 91.02%，而苹果只有 49.66%。

今晚你就能跑起来，不需要编程背景，也不需要租用服务器。十分钟的配置之后，你手头每一份提示词、着陆页、冷邮件或慢脚本——那些你还在手工反复修的东西——都可以自己测试并升级自己。

在这门课里，我会从零带你走完全部配置：

01. 用大白话讲清 autoresearch 的原理

02. 为什么 Gemini 4 Neon 让这一切便宜到尘埃里

03. 今晚就能自我改进的 6 件日常小事

04. 3 分钟装好 Google Antigravity 和 Neon

05. 5 分钟搭好你的第一个 3 文件循环

06. 3 条简单护栏，让 agent 永远没法作弊

07. 4 套拿来即用的循环：提示词、页面、代码、文案

08. 毁掉所有循环的 5 个错误，以及诚实的边界

<!-- lang:en -->

If you think autonomous AI loops are only for researchers with giant server farms, I thought the same thing a few months ago.

Then Google shipped Gemini 4 Neon, and running a hundred tries stopped costing a fortune. In that live run above, Neon hit 92% of its total gain in 52 minutes for $1.74. That reached the same ceiling 7.6× cheaper than Fable 5.2 and finished 1.76× stronger than Claude Opus 5.5.

The same loop works on normal hardware too. One solo builder ran it on a regular MacBook for $0 and beat Apple's built-in autocorrect. His loop cut typing mistakes by 91.02% against Apple's 49.66%.

You do not need a coding background or rented servers to run this tonight. Ten minutes of setup, and every prompt, landing page, cold email, or slow script you keep fixing by hand can test and upgrade itself.

In this course, I'll walk you through the whole setup from scratch:

01. How autoresearch works in plain English

02. Why Gemini 4 Neon makes this dirt-cheap

03. 6 everyday things you can self-improve tonight

04. Set up Google Antigravity and Neon in 3 minutes

05. Build your first 3-file loop in 5 minutes

06. 3 simple guardrails so the agent never cheats

07. 4 ready-to-paste loops for prompts, pages, code, and copy

08. 5 mistakes that break every loop and honest limits

<!-- /bilingual:section -->

---

## 01. 用大白话讲清 autoresearch / How autoresearch works in plain English

<!-- bilingual:section -->

<!-- lang:zh -->

聊天窗口里的 AI 模型根本无法知道自己刚做的修改有没有变好。你让它重写，它靠猜，然后你还得自己读二十份草稿才能挑出一份。

autoresearch 把你从这份苦差事里解放出来。你把草稿放在一份固定的检查清单或测试旁边——它能输出一个明确的分数——然后让 Gemini 4 Neon 自己跑几十次小改动。每一次改动只要分数超过当前最佳就保留，掉分就自动回滚。

Andrej Andrej Karpathy 在 2026 年 3 月用 karpathy/autoresearch 掀起了这波浪潮，如今 GitHub 星数已破 10 万，因为整套配置只装得下一个小文件夹里的三个部分：

- **要改进什么**：一个 AI 可以编辑的文件，比如一条提示词、一个着陆页、一份邮件模板或一个脚本。
- **如何打分**：一份锁死的检查清单或测试，给每次尝试评出一个明确的数字。AI 读取分数，但永远碰不到规则。
- **循环规则**：一份简短的指令文件，告诉 AI 每轮只做一个小改动，分数上升就保留，下降就回滚，并且不停地跑下去，不要停下来问你。

每一轮都像一个单向棘轮：坏点子立刻消失，小胜利层层叠加，到第 20 轮时已经认不出第 1 轮的样子。

<!-- lang:en -->

An AI model in a chat window has no way to know if its latest edit helped. You ask for a rewrite, it guesses, and you end up reading twenty drafts yourself to pick one.

Autoresearch cuts you out of that busywork. You put your draft next to a fixed checklist or test that outputs one clear score, and let Gemini 4 Neon run dozens of small edits on its own. Every edit that beats the current best score gets kept. Every edit that drops gets undone automatically.

Andrej Karpathy kicked off this wave in March 2026 with karpathy/autoresearch, now past 100,000 GitHub stars, because the whole setup fits inside one small folder with three parts.

- **What to improve**: one file the AI can edit, like a prompt, a landing page, an email template, or a script.
- **How to grade it**: a locked checklist or test that scores each try with one clear number. The AI reads the score and can never touch the rules.
- **The loop rules**: a short instructions file telling the AI to try one small change per round, keep it if the score climbs, roll it back if it drops, and keep running without stopping to ask you.

Every round works like a one-way ratchet. Bad ideas disappear right away, and small wins stack on top of each other until round 20 looks nothing like round one.

<!-- /bilingual:section -->

![autoresearch 循环：提出假设 → 编辑 → 评分 → 保留或回滚，一条循环零手工提示 / The Autoresearch Loop: hypothesize, edit, eval, keep or revert — one loop, zero manual prompts](/halo-notes/articles/assets/x-2127699429721313280/img1.jpg)

---

## 02. 为什么 Gemini 4 Neon 让这一切便宜到尘埃里 / Why Gemini 4 Neon makes this dirt-cheap

<!-- bilingual:section -->

<!-- lang:zh -->

连续跑 50 到 100 次尝试，以前能把你的 AI 套餐额度在午饭前就烧光。

Gemini 4 Neon 于 2026 年 11 月 18 日发布，彻底改写了这笔账。只要 Neon 在 5 分钟的窗口内重读同一份文件夹规则，Google 对缓存 token 按每百万 0.15 美元收费——相比常规 3 美元的价格打了 95% 的折扣。

普通笔记本上的检查清单 10 到 45 秒就能跑完，这意味着从第 1 轮到第 100 轮，你的文件夹始终保持在 95% 折扣的"温缓存"状态。

- **Gemini 4 Neon API**：在缓存上下文上跑 100 轮约 4.65 美元，速度 110 token/秒。
- **Google AI Pro 套餐**：每月 19.99 美元，在 Google Antigravity 里使用，日常循环的额外成本为 0 美元。
- **严格的约束服从**：Neon 遵守"不许碰"的规则，而不是偷偷弯折你的检查清单来伪造通过。

<!-- lang:en -->

Running 50 to 100 tries in a row used to eat through an AI plan before lunch.

Gemini 4 Neon came out on November 18, 2026, and changed the math. Whenever Neon re-reads the same folder rules inside a 5-minute window, Google charges $0.15 per million cached tokens, a 95% discount off the regular $3 rate.

A normal laptop checklist finishes in 10 to 45 seconds. That keeps your folder warm on the 95% discount from round 1 to round 100.

- **Gemini 4 Neon API**: $4.65 for 100 rounds on cached context at 110 tokens per second.
- **Google AI Pro plan**: $19.99 a month in Google Antigravity, so daily loops cost $0 extra.
- **Strict constraint obedience**: Neon follows "do not touch" rules instead of quietly bending your checklist to fake a pass.

<!-- /bilingual:section -->

![H100 自主运行：Neon 52 分钟拿到 92% 收益、花费 1.74 美元，达到平台期的成本比 Fable 5.2 便宜 7.6 倍 / H100 autonomous run: Neon hits 92% gain in 52 minutes for $1.74 — 7.6x cheaper to plateau](/halo-notes/articles/assets/x-2127699429721313280/img2.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

这种循环已经在研究实验室之外落地了。

Shopify CEO Tobi Lütke 把同类循环对准了 Shopify 的店铺页面引擎，974 个现有测试全部锁死在原地，最终渲染时间削减了 53%，而且没有一个测试被破坏。

在一台普通 MacBook 上、零服务器成本，`@anshuc` 从零调教了一个本地自动纠错模型，把打字错误削减了 91.02%，几乎是苹果 49.66% 成绩的两倍。

<!-- lang:en -->

You can already see this working outside research labs.

Shopify CEO Tobi Lütke pointed the same kind of loop at Shopify's store-page engine with 974 existing tests locked in place. It cut render time by 53% without breaking a single test.

On a regular MacBook at $0 server cost, `@anshuc` tuned a local autocorrect model from scratch. It cut typing errors by 91.02%, nearly doubling Apple's 49.66%.

<!-- /bilingual:section -->

> 见原推文：[@anshuc on X](https://x.com/anshuc/status/2077173469293535723)

<!-- bilingual:section -->

<!-- lang:zh -->

现在跑一百次真实测试比一杯咖啡还便宜。继续靠手工猜测，已经说不过去了。

<!-- lang:en -->

A hundred real tests cost less than a coffee now. Guessing by hand stops making sense.

<!-- /bilingual:section -->
---

## 03. 今晚就能自我改进的 6 件日常小事 / 6 everyday things you can self-improve tonight

<!-- bilingual:section -->

<!-- lang:zh -->

只要你的笔记本能在一分钟之内给一份草稿打分，你就能把它放进自我改进循环里。不需要租用服务器，也不需要数学学位。

- **提示词和 AI agent**：用 20 个真实案例测试你的提示词，直到回复完全符合你的格式。
- **着陆页和慢脚本**：收紧排版，或者让迟缓的代码提速，同时保证所有测试全绿。
- **外联和内容钩子**：用 10 分制评分卡给冷邮件或视频开场打分，直到套话全部消失。
- **网页爬虫和自动化**：用保存下来的页面跑脆弱的提取器，直到每个字段都解析干净。
- **搜索和研究配置**：修剪臃肿的工具调用，让你的 agent 用一半的 token 拿到同样的答案。
- **本地模型和交易规则**：在 MacBook 上微调一个小模型，或者用没见过的历史周度数据测试策略规则。

快的检查才是这场游戏的全部。当一轮只需 15 到 45 秒，你十分钟内就能看到真实的进展，而 Neon 始终待在它 95% 的缓存折扣里。

<!-- lang:en -->

If your laptop can grade a draft in under a minute, you can put it in a self-improving loop. No rented servers and no math degree.

- **Prompts and AI agents**: test your prompt on 20 real cases until replies match your format.
- **Landing pages and slow scripts**: tighten layouts or speed up sluggish code while every test stays green.
- **Outreach and content hooks**: grade cold emails or video openers on a 10-point rubric until filler is gone.
- **Web scrapers and automations**: run brittle extractors on saved pages until every field parses cleanly.
- **Search and research setups**: trim bloated tool calls so your agent gets the same answer for half the tokens.
- **Local models and trading rules**: tune a small model on your MacBook or test strategy rules on unseen past weeks.

Fast checks are the whole game. When one round takes 15 to 45 seconds, you see real progress in ten minutes while Neon stays inside its 95% cache discount.

<!-- /bilingual:section -->

![笔记本目标与缓存账：六个快速目标——代码速度、提示词、机器学习模型、交易、搜索、爬虫，100 轮约 4.65 美元 / Laptop targets and cache math: six fast targets, about $4.65 per 100 runs](/halo-notes/articles/assets/x-2127699429721313280/img3.jpg)

---

## 04. 3 分钟装好 Google Antigravity 和 Neon / Set up Google Antigravity and Neon in 3 minutes

<!-- bilingual:section -->

<!-- lang:zh -->

先关掉普通的 Gemini 浏览器标签页。网页聊天没法编辑本地文件、回滚坏草稿，也没法替你跑检查清单。

用 Google Antigravity——这是 Google 为 Gemini 4 Neon 打造的桌面应用和命令行运行器。

1. 从 Google Antigravity 下载页（[antigravity.google/download](https://antigravity.google/download)）下载应用，用每月 19.99 美元的 Google AI Pro 套餐（[套餐页](https://one.google.com/about/google-ai-plans/)）登录，或者接入 Gemini API key 按量计费。
2. 在笔记本上打开任意一个空文件夹，选择 Gemini 4 Neon 作为模型，把 thinking effort 设为 High。
3. 如果你更喜欢终端，用一条短命令启动完全相同的配置。

```
agy --model gemini-4-neon --effort high
```

开始烧额度之前，有几个 Neon 的脾气值得先知道：

- **保持在 High，别上 xhigh**：Antigravity 默认从 Medium 开始，所以立刻把它调到 High。推到 `xhigh` 会多烧大约 70% 的预算，但在普通循环上几乎拿不到额外收益。
- **丢掉旧的 Gemini 标志**：如果你从旧的 Gemini 3 API 脚本迁移，把旧的 `thinking_budget` 字段删掉，否则 Google 会拒绝请求。
- **阶段之间开新会话**：跑了 15 到 20 轮之后，让 Neon 写一份 15 行的总结，然后开一个全新会话。运行中途压缩上下文会抹掉 95% 的缓存折扣。

Google DeepMind 的 Philipp Schmid 发过一份简短的 Neon 日常使用习惯清单，能让你的套餐不会提前耗尽。

<!-- lang:en -->

Close the regular Gemini browser tab first. A web chat cannot edit local files, roll back bad drafts, or run your checklist on its own.

Use Google Antigravity, Google's desktop app and command-line runner built for Gemini 4 Neon.

1. Download the app from the [Google Antigravity download page](https://antigravity.google/download) and sign in with a [Google AI Pro plan](https://one.google.com/about/google-ai-plans/) at $19.99 a month, or plug in a Gemini API key for pay-as-you-go billing.
2. Open any empty folder on your laptop, pick Gemini 4 Neon as your model, and set thinking effort to High.
3. If you prefer the terminal, launch the exact same setup with one short command.

```
agy --model gemini-4-neon --effort high
```

A few Neon quirks are worth knowing before you burn your quota:

- **Stay on High, skip xhigh**: Antigravity starts on Medium, so bump it to High right away. Pushing it to `xhigh` burns roughly 70% more budget for almost no extra gain on normal loops.
- **Drop old Gemini flags**: if you bring over an older Gemini 3 API script, strip out the old `thinking_budget` field or Google rejects the call.
- **Start fresh between phases**: after 15 to 20 rounds, ask Neon for a 15-line summary and open a fresh session. Compacting mid-run wipes the 95% cache discount.

Philipp Schmid from Google DeepMind posted a short list of daily Neon habits that keeps your plan from draining early.

<!-- /bilingual:section -->

> 见原推文：[Philipp Schmid（@_philschmid）on X](https://x.com/_philschmid/status/2125579472594223340)

---

## 05. 5 分钟搭好你的第一个 3 文件循环 / Build your first 3-file loop in 5 minutes

<!-- bilingual:section -->

<!-- lang:zh -->

你不需要写任何代码。把一段提示词粘贴进 Antigravity，让 Gemini 4 Neon 替你搭好整个文件夹。

整套配置住在一个文件夹里：三个工作文件加一份分数日志。

```
my-first-loop/
├── program.md     # the loop rules and stop limits
├── target.py      # the ONE file Neon is allowed to improve
├── eval.py        # the LOCKED checklist grader (read-only)
└── results.tsv    # automatic scoreboard of every win and miss
```

<!-- lang:en -->

You do not need to write any code. Paste one prompt into Antigravity and let Gemini 4 Neon build the whole folder for you.

The setup lives in one folder with three working files and a score log.

```
my-first-loop/
├── program.md     # the loop rules and stop limits
├── target.py      # the ONE file Neon is allowed to improve
├── eval.py        # the LOCKED checklist grader (read-only)
└── results.tsv    # automatic scoreboard of every win and miss
```

<!-- /bilingual:section -->

![工作区布局：4 文件 autoresearch 文件夹——program.md 管规则、target.py 供 agent 编辑、eval.py 只读、results.tsv 记录分数 / Workspace layout: the 4-file autoresearch folder — rules, agent edits, read-only grader, score log](/halo-notes/articles/assets/x-2127699429721313280/img4.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

从你每周都要手动调整的东西开始，比如一条提示词或一封冷邮件。

把你的草稿丢进下面的方括号里，然后粘贴进 Google Antigravity，模型选 Gemini 4 Neon `High`。

```
Build a self-improving autoresearch workspace in this folder with four files:
1. target.py: stores my current draft text in a variable called DRAFT:
   "[PASTE YOUR PROMPT, HEADLINE, OR OUTREACH TEMPLATE HERE]"
2. eval.py: a strict 100-point grader that checks DRAFT on 5 real test inputs for clarity, concrete numbers, zero generic filler, length under 120 words, and exact formatting rules. Print one final line: SCORE: X/100.
3. program.md: rules stating you may edit ONLY target.py, never eval.py. Make one small hypothesis per round, log every try in results.tsv, keep the change only if SCORE rises by at least 2 points, and undo it with git if SCORE drops or stays flat. Stop after 15 rounds or 5 misses in a row.
4. Initialize git, lock eval.py as read-only, run eval.py once to record our baseline score, and stop so I can review the grader before round 1.
```

启动真正的循环之前，先做一个 30 秒的冒烟测试：让 Antigravity 给你的初始草稿打一次分，然后故意做一次极烂的修改，确认分数会掉下去，并且立刻弹回你的基线。

通过后，发一句话启动运行。

```
Read program.md. Run 15 rounds on target.py now, keep every upgrade, undo every flop, and print the before-and-after diff plus results.tsv when you finish.
```

五分钟后，你手里就是一份记录每次尝试的完整日志，以及一份打败你自己锁定检查清单的获胜草稿。

<!-- lang:en -->

Start with something you tweak every week, like a prompt or cold email.

Drop your draft into the bracket below and paste this into Google Antigravity on Gemini 4 Neon `High`.

```
Build a self-improving autoresearch workspace in this folder with four files:
1. target.py: stores my current draft text in a variable called DRAFT:
   "[PASTE YOUR PROMPT, HEADLINE, OR OUTREACH TEMPLATE HERE]"
2. eval.py: a strict 100-point grader that checks DRAFT on 5 real test inputs for clarity, concrete numbers, zero generic filler, length under 120 words, and exact formatting rules. Print one final line: SCORE: X/100.
3. program.md: rules stating you may edit ONLY target.py, never eval.py. Make one small hypothesis per round, log every try in results.tsv, keep the change only if SCORE rises by at least 2 points, and undo it with git if SCORE drops or stays flat. Stop after 15 rounds or 5 misses in a row.
4. Initialize git, lock eval.py as read-only, run eval.py once to record our baseline score, and stop so I can review the grader before round 1.
```

Run a 30-second smoke test before launching the real loop. Ask Antigravity to score your starting draft once, then make one deliberately awful edit to confirm the score drops and snaps right back to your baseline.

Once that passes, send one line to kick off the run.

```
Read program.md. Run 15 rounds on target.py now, keep every upgrade, undo every flop, and print the before-and-after diff plus results.tsv when you finish.
```

Five minutes later you have a full log of every try and a winning draft that beat your own locked checklist.

<!-- /bilingual:section -->
---

## 06. 3 条简单护栏，让 agent 永远没法作弊 / 3 simple guardrails so the agent never cheats

<!-- bilingual:section -->

<!-- lang:zh -->

有两件事通常会把人从自主循环旁吓走：要么 agent 在测试上作弊，要么它原地打转烧光套餐。

三条简单规则能在第一轮之前就把这两个问题都杀掉。

- **锁死评分器**：把你的评分文件设为只读，并让 agent 在保存一次胜利之前先确认它没被碰过。如果 AI 能改尺子，它一定会重写尺子，让每次输出都打印满分。
- **硬性封顶每次运行**：每个会话限制在 15 到 20 次尝试以内，每次检查设 60 秒超时，连续 5 次失败就提前停止。即使走付费 API，一次 20 轮的冲刺成本也不到一美元。
- **留一份隐藏的最终检查**：把 5 到 10 个全新的测试案例放在文件夹之外，agent 永远看不到的地方。最后用这些没见过的案例跑你的最终胜者，这样你才知道它是真的变好了，而不是背下了你的测试。

再从 Andrej Karpathy 那里借最后一条规则来保持工作干净：简单的胜利永远胜过臃肿的胜利。如果一份更短的草稿和最高分打平，留下更短的版本；如果一次混乱的重写提升不到 2 分，直接扔掉。

<!-- lang:en -->

Two things usually scare people away from autonomous loops. Either the agent cheats the test, or it spins in circles and drains their plan.

Three simple rules kill both problems before round one.

- **Keep the grader locked**: mark your grading file read-only and tell the agent to check that it is untouched before saving a win. If an AI can edit the ruler, it will rewrite the ruler to print 100 out of 100.
- **Cap every run hard**: limit each session to 15 to 20 tries, set a 60-second timeout per check, and stop early after 5 misses in a row. Even on the paid API, a 20-round sprint costs under a dollar.
- **Hold back a hidden final check**: keep 5 to 10 fresh test cases outside the folder where the agent can never look. Run your final winner on those unseen cases at the end so you know it improved instead of memorizing your test.

Borrow one last rule from Andrej Karpathy to keep your work clean. Simpler wins always beat bloated ones. If a shorter draft ties the top score, keep the shorter version. If a messy rewrite adds less than 2 points, throw it out.

<!-- /bilingual:section -->

---

## 07. 4 套拿来即用的循环：提示词、页面、代码、文案 / 4 ready-to-paste loops for prompts, pages, code, and copy

<!-- bilingual:section -->

<!-- lang:zh -->

第一条循环跑通之后，你不需要重建任何东西。换掉目标文件，剩下的工作完全可以复用同一个文件夹。

下面四套起手模板可以直接复制进 Google Antigravity，模型用 Gemini 4 Neon `High`。

**1. 提示词与 AI 技能升级器**

```
Editable file: target.py (holds my system prompt). Locked grader: eval.py (runs 20 real input examples and scores exact format, required fields, and zero fluff).
Run 15 rounds. After every miss, read the exact failing output before writing your next edit.
Keep a change only if the score rises by at least 3 points and total prompt length stays under 400 words. Revert every drop and print results.tsv when done.
```

**2. 着陆页视觉与速度循环**

Gemini 4 Neon 能在工具运行中读取真实截图，所以这个循环看的是渲染后的页面，而不是对着原始代码瞎猜。

```
Editable file: target.py (or index.html and styles.css). Locked grader: eval.py (captures mobile and desktop screenshots, checks zero console errors, zero horizontal overflow, and page speed score).
Inspect the rendered screenshots after every edit before planning the next tweak.
Run 12 rounds to improve clarity, spacing, and load speed. Undo any change that breaks mobile layout or slows the page.
```

**3. 慢脚本或自动化提速**

```
Editable file: target.py (my slow script or workflow). Locked grader: eval.py (verifies 100% exact outputs on every test case and measures total run time).
Run 20 rounds to make target.py faster while keeping every test green.
Discard any complex rewrite that improves speed by less than 2%. Stop after 5 misses in a row and print the winning diff.
```

**4. 冷外联与钩子调教器**

```
Editable file: target.py (my cold email or post hook template). Locked grader: eval.py (scores clarity, concrete proof, length under 90 words, zero spam phrases, and readability across 10 buyer profiles).
Run 15 rounds testing one sharper angle per round. Keep only versions that raise the locked score without sounding robotic. Show the top 3 winners side by side.
```

<!-- lang:en -->

Once your first loop works, you do not need to rebuild anything. Swap the target file and reuse the exact same folder for the rest of your work.

Copy any of these four starters straight into Google Antigravity on Gemini 4 Neon `High`.

**1. Prompt and AI skill upgrader**

```
Editable file: target.py (holds my system prompt). Locked grader: eval.py (runs 20 real input examples and scores exact format, required fields, and zero fluff).
Run 15 rounds. After every miss, read the exact failing output before writing your next edit.
Keep a change only if the score rises by at least 3 points and total prompt length stays under 400 words. Revert every drop and print results.tsv when done.
```

**2. Landing page visual and speed loop**

Gemini 4 Neon can read real screenshots inside tool runs, so the loop looks at the rendered page instead of guessing from raw code.

```
Editable file: target.py (or index.html and styles.css). Locked grader: eval.py (captures mobile and desktop screenshots, checks zero console errors, zero horizontal overflow, and page speed score).
Inspect the rendered screenshots after every edit before planning the next tweak.
Run 12 rounds to improve clarity, spacing, and load speed. Undo any change that breaks mobile layout or slows the page.
```

**3. Slow script or automation speedup**

```
Editable file: target.py (my slow script or workflow). Locked grader: eval.py (verifies 100% exact outputs on every test case and measures total run time).
Run 20 rounds to make target.py faster while keeping every test green.
Discard any complex rewrite that improves speed by less than 2%. Stop after 5 misses in a row and print the winning diff.
```

**4. Cold outreach and hook tuner**

```
Editable file: target.py (my cold email or post hook template). Locked grader: eval.py (scores clarity, concrete proof, length under 90 words, zero spam phrases, and readability across 10 buyer profiles).
Run 15 rounds testing one sharper angle per round. Keep only versions that raise the locked score without sounding robotic. Show the top 3 winners side by side.
```

<!-- /bilingual:section -->

---

## 08. 毁掉所有循环的 5 个错误，以及诚实的边界 / 5 mistakes that break every loop and honest limits

<!-- bilingual:section -->

<!-- lang:zh -->

一份干脆利落的检查清单用起来像开挂，但一个草率的配置能浪费你一整个下午。留意这五个陷阱。

- **从模糊的目标开始**：告诉 agent"改好一点"会烧光每一轮。开始之前，把你的品味变成一个明确的百分制分数，或者简单的通过/不通过。
- **让 agent 编辑评分器**：评分文件保持只读，并且和 agent 编辑的文件分开。
- **检查跑得比 5 分钟还慢**：一旦一次检查超过 5 分钟，Neon 的 95% 缓存就会在轮次之间过期，API 成本暴涨 20 倍。每个测试都要压在 60 秒以内。
- **把额度烧在 xhigh 上**：循环坚持用 `High`，并把运行封顶在 15 到 20 轮，这样你 19.99 美元的 Pro 套餐才能稳在滚动窗口内。
- **把循环用在纯品味上**：品牌声音、原创美术方向和重大产品决策仍然需要人。凡是能被测量的东西循环都能碾压；一旦没有清晰的尺子，循环立刻熄火。

<!-- lang:en -->

A crisp checklist feels like cheating, and a sloppy setup wastes an afternoon. Watch for these five traps.

- **Starting with a vague goal**: telling an agent to "make it better" burns every round. Turn your taste into one clear score out of 100, or a plain pass or fail, before you start.
- **Letting the agent edit the grader**: keep the grading file read-only and separate from the file the agent edits.
- **Running checks slower than 5 minutes**: once a check passes 5 minutes, Neon's 95% cache expires between turns and API costs jump 20x. Keep every test under 60 seconds.
- **Burning quota on xhigh**: stick to `High` for loops and cap runs at 15 to 20 rounds so your $19.99 Pro plan stays inside its rolling window.
- **Using loops for pure taste**: brand voice, original art direction, and big product calls still need a human. Loops crush anything you can measure and stall the second there is no clear ruler.

<!-- /bilingual:section -->

![诚实的工程边界：什么时候能跑——快速 5-60 秒评分、单一标量指标、锁死检查；什么时候要先修——噪声指标、超过 5 分钟的缓存掉落、没有留出验证集 / Honest engineering limits: when to run and when to fix first](/halo-notes/articles/assets/x-2127699429721313280/img5.jpg)

---

## 转变 / The shift

<!-- bilingual:section -->

<!-- lang:zh -->

大多数人还在拿到一条聊天回复之后就收工，然后管它叫一天。

一旦你给自己的草稿旁边放上一份锁死的分数，你就不再靠手工猜测，而是让模型跑五十次真实尝试——你去忙别的事就行。

Andrej Karpathy 在 2026 年 10 月画出了真正的 AI 鸿沟：数十亿人根本没碰过 AI，大约十亿人随便聊聊，两千万人用 agent 构建，而跑自我改进循环的只有五千人左右。

门槛早已不是硬件或代码。挑一条你总在手工修的提示词或慢脚本，在它旁边锁一份 30 秒的检查清单，今晚就让 Gemini 4 Neon 在 `High` 上跑 15 轮。

<!-- lang:en -->

Most people still stop after one chat reply and call it a day.

Once you put a locked score next to your draft, you stop guessing by hand and start letting the model run fifty real tries while you do something else.

Andrej Karpathy laid out the real AI gap in October 2026. Billions have not touched AI at all, roughly a billion chat with it casually, twenty million build with agents, and only about five thousand run self-improving loops.

The barrier is no longer hardware or code. Pick one prompt or slow script you keep fixing by hand, lock a thirty-second checklist next to it, and let Gemini 4 Neon run 15 rounds on `High` tonight.

<!-- /bilingual:section -->

> 见原推文：[@Karpathy 及相关讨论 on X](https://x.com/Argona0x/status/2109361546505966046)
