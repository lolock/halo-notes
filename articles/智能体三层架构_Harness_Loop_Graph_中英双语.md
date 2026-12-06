# 智能体的三层架构：Harness、Loop 与 Graph / Harness, Loop, Graph: The 3 Layers That Decide If Your AI Agent Works

- 原始链接：https://x.com/0xwhitemon/status/2119430401701621865
- 作者：Whitemon（@0xWhitemon）
- 发布时间：2026-11-08

---

![AI智能体技术栈架构图，涵盖模型推理、环境封装、循环机制与工作流四大核心要素 / Cover: the AI agent technical stack — model reasoning, environment harness, loops and workflow](/halo-notes/articles/assets/harness-loop-graph/cover.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

你的智能体失败了，于是你重写提示词。它又失败了，于是你换模型。第三次失败，你加上大写的「IMPORTANT」然后听天由命。大多数人已经在这个循环里困了一年。

问题几乎从来不是提示词，大多数时候也不是模型。问题是模型周围的系统。到了 2026 年，这套系统终于有了名字：harness、loop 和 graph。

人们把这三个词当成同义词来用。它们不是。每一层修复的是不同种类的故障；修错了层，你可能烧掉一周时间去调试一个本来就好的层。

这是完整的拆解：每一层是什么、修什么、接下来会坏什么、怎么判断你的智能体缺的是哪一层。建议收藏，后面那份清单你会用得上。

<!-- lang:en -->

Your agent fails, so you rewrite the prompt. It fails again, so you switch the model. It fails a third time, so you add "IMPORTANT" in caps and hope for the best. Most people have been stuck in this cycle for a year now.

The problem is almost never the prompt, and most of the time it isn't the model either. The problem is the system around the model. In 2026 that system finally got names: harness, loop and graph.

People use these three words like they mean the same thing. They don't. Each one fixes a different kind of failure, and if you fix the wrong one you can burn a week debugging a layer that was fine all along.

This is the full breakdown: what each layer is, what it fixes, what breaks next, and how to tell which one your agent is missing. Bookmark it, you'll want the checklist later.

<!-- /bilingual:section -->

---

## 30 秒速览 / The 30-Second Version

![围绕模型构建的三层工程架构，分别通过运行环境、验证循环与工作流编排，解答能否行动、是否正确及下一步动作 / The three engineering layers around the model: environment, verification loop, and workflow orchestration — what the agent can do, whether it's right, and what happens next](/halo-notes/articles/assets/harness-loop-graph/fig1-layers.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

Harness 给模型装上双手、记忆和围墙。Loop 给它一个真正可能失败的检验。Graph 给工作赋予形状，让正确的步骤在正确的时间带着正确的输入运行。

<!-- lang:en -->

The harness gives the model hands, memory and walls. The loop gives it a check that can actually fail. The graph gives the work a shape, so the right step runs at the right time with the right inputs.

<!-- /bilingual:section -->

```text
HARNESS   what the agent CAN do        environment
LOOP      how it knows it's RIGHT      evidence
GRAPH     what happens NEXT            flow
```

<!-- bilingual:section -->

<!-- lang:zh -->

如果你只记住这篇文章的一句话，就记这句：先是环境，然后是反馈，然后是流程。

<!-- lang:en -->

If you remember one line from this article, make it this one: environment, then feedback, then flow.

<!-- /bilingual:section -->

## 为什么这件事突然重要 / Why This Suddenly Matters

<!-- bilingual:section -->

<!-- lang:zh -->

去年底 Karpathy 写下了对我们所处位置最诚实的一段描述：

<!-- lang:en -->

At the end of last year Karpathy posted the most honest description of where we all are:

<!-- /bilingual:section -->
> **嵌入推文**：[Andrej Karpathy](https://x.com/Andrej Karpathy/status/2004607146781278521)：「作为程序员，我从未感到如此落后。这个行业正在被剧烈重构，程序员亲手贡献的比特越来越稀疏。我感觉到，只要把过去一年半涌现出来的东西正确地串起来，我完全可以强大十倍——而没能拿到这份提升，显然就是自己的问题。除了原有的技术层，现在多了一层需要掌握的全新可编程抽象层：智能体、子智能体、它们的提示词、上下文、记忆、模式、权限、工具、插件、技能、钩子、MCP、LSP、斜杠命令、工作流、IDE 集成，以及需要为那些本质上随机、会犯错、难以理解且不断变化、又突然闯入传统工程领域的实体建立一套完整的优劣心智模型。显然有人把一件强大的外星工具递到了我们手上，却没有说明书，每个人都得自己摸索怎么握、怎么操作，而一场九级地震正在撼动这个行业。卷起袖子，别掉队。」（I've never felt this much behind as a programmer. The profession is being dramatically refactored as the bits contributed by the programmer are increasingly sparse and between. I have a sense that I could be 10X more powerful if I just properly string together what has become available over the last ~year and a failure to claim the boost feels decidedly like skill issue. There's a new programmable layer of abstraction to master (in addition to the usual layers below) involving agents, subagents, their prompts, contexts, memory, modes, permissions, tools, plugins, skills, hooks, MCP, LSP, slash commands, workflows, IDE integrations, and a need to build an all-encompassing mental model for strengths and pitfalls of fundamentally stochastic, fallible, unintelligible and changing entities suddenly intermingled with what used to be good old fashioned engineering. Clearly some powerful alien tool was handed around except it comes with no manual and everyone has to figure out how to hold it and operate it, while the resulting magnitude 9 earthquake is rocking the profession. Roll up your sleeves to not fall behind.）

<!-- bilingual:section -->

<!-- lang:zh -->

再读一遍他的清单：agents、subagents、prompts、contexts、memory、modes、permissions、tools、plugins、skills、hooks、MCP。这不是一个东西，而是被压进一句话里的三个层。

一旦把它们拆开，「AI 智能体不可靠」就不再是个谜，而变成一个有着正常工程解法的正常工程问题。

<!-- lang:en -->

Read his list again: agents, subagents, prompts, contexts, memory, modes, permissions, tools, plugins, skills, hooks, MCP. That isn't one thing. It's three layers mashed into a single sentence.

Once you split them apart, "AI agents are unreliable" stops being a mystery and turns into a normal engineering problem with normal engineering fixes.

<!-- /bilingual:section -->

---

## 第一部分：Harness / Part 1. Harness

<!-- bilingual:section -->

<!-- lang:zh -->

Harness 是模型周围一切让它能真正干活的东西。我知道的最干净的定义是：把模型从你的架构图里拿掉，页面上剩下的一切就是 harness。

同一个模型，放进一个带终端、测试、浏览器、项目记忆和权限的仓库里，它就能交付功能。权重没有变，变的是 harness。

OpenAI 在用 Codex、零手写代码构建一个产品时撞上的正是这个问题。早期进展缓慢，不是因为模型弱，而是因为环境规格不足。他们的解法不是「再努力一点」，而是问：缺的是哪个能力？然后让这个能力对智能体可见且可执行。

连 Terraform 和 Ghostty 背后的 Mitchell Hashimoto 都说，通用智能体 harness 胜过他试过的每一个定制聊天框：

<!-- lang:en -->

The harness is everything around the model that lets it do real work. The cleanest definition I know: remove the model from your architecture diagram, and everything still on the page is the harness.

Same model in a repo with a terminal, tests, a browser, project memory and permissions, and it ships features. The weights didn't change. The harness did.

OpenAI ran into exactly this when they built a product with Codex and zero hand-written code. Early progress was slow, and it wasn't because the model was weak. The environment was underspecified. Their fix wasn't "try harder". They asked which capability was missing, then made it visible and enforceable for the agent.

Even Mitchell Hashimoto, the guy behind Terraform and Ghostty, says a generic agent harness beats every custom chat box he's tried:

<!-- /bilingual:section -->
> **嵌入推文**：[Mitchell Hashimoto](https://x.com/Mitchell Hashimoto/status/2077788454860316915)：「用一个通用智能体 harness（比如 Codex、Claude、OpenCode）加上 CLI/MCP，比我试过的所有产品内置的「随便问」聊天框都好用。一大原因是我能用上最新的前沿模型，另一大原因是可以混入更多上下文。凭什么用你的框不用我的？」（Using a generic agent harness (e.g. Codex, Claude, OpenCode) + CLI/MCP is better than "Ask me anything" built-in product chat boxes in every product I've ever tried. A big reason is I can use the latest frontier models, another is mixing more context. Why your box over mine?）

### 真正的 Harness 由六部分组成 / The 6 Parts of a Real Harness

![展示AI Agent工程架构（Harness）的六大核心要素：契约、地图、工具、记忆、权限边界与调用追踪 / The six core elements of a real harness: contract, map, tools, memory, walls, and traces](/halo-notes/articles/assets/harness-loop-graph/fig2-harness.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

**1. 契约（Contract）。** 在智能体动手之前，把请求变成有终点线的东西。

<!-- lang:en -->

**1. Contract.** Before the agent acts, turn the request into something with a finish line.

<!-- /bilingual:section -->

```text
goal:        fix login redirect loop (#482)
inputs:      issue, repo, logs
output:      reviewable pull request
constraints: no schema changes, touch only auth/
done_when:   new test reproduces the bug
             same test passes after the fix
             full suite is green
```

<!-- bilingual:section -->

<!-- lang:zh -->

这里最重要的字段是 done_when。没有它，智能体会悄悄地去解一个更简单的任务版本，然后告诉你做完了。

<!-- lang:en -->

The most important field here is done_when. Without it the agent will quietly solve an easier version of the task and tell you it's done.

<!-- /bilingual:section -->
<!-- bilingual:section -->

<!-- lang:zh -->

**2. 地图（Map）。** 不要把每份文档都塞进上下文窗口。给智能体一个简短的根文件，告诉它东西都在哪，只在任务需要时才加载细节。

<!-- lang:en -->

**2. Map.** Don't dump every doc into the context window. Give the agent a short root file that tells it where things live, and let it load the details only when the task needs them.

<!-- /bilingual:section -->

```text
AGENTS.md
-> architecture   docs/architecture.md
-> tests          docs/testing.md
-> security       docs/security.md
-> commands       docs/commands.md
```

<!-- bilingual:section -->

<!-- lang:zh -->

上下文不是存储，是注意力预算。地图帮你省下预算，而一本巨型手册会在智能体写出第一行代码之前就把预算吃光。

<!-- lang:en -->

Context isn't storage, it's an attention budget. A map saves it, a giant manual eats it before the agent writes a single line.

<!-- /bilingual:section -->
<!-- bilingual:section -->

<!-- lang:zh -->

**3. 工具（Tools）。** 你每加一件工具，模型就多一种出错的方式，所以十个窄工具胜过四十个互相重叠的工具。每件工具都需要清晰的输入、可预测的输出、明确的失败状态和权限级别。

<!-- lang:en -->

**3. Tools.** Every tool you add is one more way for the model to be wrong, so ten narrow tools beat forty overlapping ones. Each tool needs a clear input, a predictable output, an explicit failure state and a permission level.

<!-- /bilingual:section -->

```text
READ FILES     allowed
RUN TESTS      allowed in sandbox
WRITE FILES    allowed in workspace
NETWORK        scoped by task
DEPLOY         needs approval
DELETE DATA    needs approval
```

<!-- bilingual:section -->

<!-- lang:zh -->

**4. 记忆（Memory）。** 上下文窗口是内存，harness 是硬盘。决策、走过的死胡同和悬而未决的风险应该进文件和 git 提交，而不是留在聊天里。

<!-- lang:en -->

**4. Memory.** The context window is RAM and the harness is the disk. Decisions, dead ends and open risks go into files and git commits, not into the chat.

<!-- /bilingual:section -->

```text
PROGRESS.md
goal    fix #482 login redirect loop
tried   reorder auth middleware -> still red
known   only happens with expired session cookie
next    inspect auth/refresh.py
never   touch migrations/
```

<!-- bilingual:section -->

<!-- lang:zh -->

这就是智能体扛过崩溃、上下文重置或交接的方式。下一个会话继承的是工作的真实状态，而不是一段模糊的对谈摘要。

<!-- lang:en -->

This is how an agent survives a crash, a context reset or a handoff. The next session inherits the actual state of the work instead of a blurry summary of the conversation.

<!-- /bilingual:section -->
<!-- bilingual:section -->

<!-- lang:zh -->

**5. 围墙（Walls）。** 「请不要碰 migrations」是一个愿望；智能体没有的权限才是一堵墙。模型可以提议一个动作，但要不要执行由模型之外的策略决定。永远不要让同一套系统既发明计划、又批准风险、还执行副作用。

**6. 轨迹（Traces）。** 每次运行都应该留下一条你真能读的踪迹：加载了什么上下文、调用了哪些工具、改了什么、跑了哪些测试、重试了多少次、花了多少钱。没有轨迹，失败是个谜；有了轨迹，失败就是下一次修复的输入。

<!-- lang:en -->

**5. Walls.** "Please don't touch migrations" is a wish. A permission the agent doesn't have is a wall. The model can suggest an action, but a policy outside the model decides whether it runs. Never let the same system invent the plan, approve the risk and execute the side effect.

**6. Traces.** Every run should leave a trail you can actually read: what context was loaded, which tools were called, what changed, which tests ran, how many retries, how much it cost. Without traces a failure is a mystery. With traces it's input for the next fix.

<!-- /bilingual:section -->
### 「写两遍」的技巧 / The "Write It Twice" Trick

<!-- bilingual:section -->

<!-- lang:zh -->

大多数团队把重要规则写成散文。智能体读了，遵守一阵子，然后某一天它就无视了其中一条。修法是把每条重要规则写两遍：一遍写成智能体能理解的指引，一遍写成它绕不过去的检查。

<!-- lang:en -->

Most teams keep their important rules in prose. The agent reads them, follows them for a while, and then one day it ignores one. The fix is to write every important rule twice: once as guidance the agent can understand, and once as a check it can't get around.

<!-- /bilingual:section -->

```text
GUIDE  (AGENTS.md, the agent reads it)
UI code may not query the database directly

CHECK  (CI, the agent can't argue with it)
lint fails if src/ui/** imports src/db/**
```

<!-- bilingual:section -->

<!-- lang:zh -->

指引解释原因。检查则即使在模型无视指引的那一天依然成立。久而久之，这会把过去的错误变成基础设施——下一个智能体不需要记住那次事故，因为 harness 替它记着。

Anthropic 现在基本上把这整层当作产品在卖。模型负责推理，沙箱负责执行，会话日志在任何一边死掉之后都能存活：

<!-- lang:en -->

The guide explains the reason. The check holds even on the day the model ignores the guide. Over time this turns past mistakes into infrastructure, so the next agent doesn't have to remember the incident because the harness remembers it.

Anthropic now basically sells this whole layer as a product. The model reasons, the sandbox acts, and the session log survives if either one dies:

<!-- /bilingual:section -->
> **嵌入推文**：[Claude（@claudeai）](https://x.com/status/2041927687460024721)：「隆重推出 Claude Managed Agents：大规模构建和部署智能体所需的一切。它将性能调优过的智能体 harness 与生产级基础设施配对，让你几天内从原型走到上线。现已在 Claude 平台开放公测。」（Introducing Claude Managed Agents: everything you need to build and deploy agents at scale.  It pairs an agent harness tuned for performance with production infrastructure, so you can go from prototype to launch in days.  Now in public beta on the Claude Platform.）

### 接下来会坏什么 / What Breaks Next

<!-- bilingual:section -->

<!-- lang:zh -->

有了像样的 harness，你的智能体可以独立工作一小时。然后它以「修好了！所有测试现在应该能过了」收尾。注意那个词——「应该」。harness 让智能体有了能力，但系统里还没有任何东西保证它是正确的。

<!-- lang:en -->

With a decent harness your agent can work alone for an hour. Then it finishes with "Fixed! All tests should pass now." Notice the word "should". The harness made the agent capable, but nothing in the system makes it correct yet.

<!-- /bilingual:section -->

---

## 第二部分：Loop / Part 2. Loop

<!-- bilingual:section -->

<!-- lang:zh -->

每个智能体内部都已经有一个小小的循环：调用模型、运行工具、把结果喂回去、重复。Loop 工程始于你有意去设计这个循环——不是「再问一次」，不是「重试」，而是一个真正有目标、有证据、有停止方式的工作-反馈系统。

它主流化的速度快得惊人。Claude Code 甚至把它做成了命令：

<!-- lang:en -->

Every agent already has a tiny loop inside it: call the model, run a tool, feed the result back, repeat. Loop engineering starts when you design that cycle on purpose. Not "ask again", not "retry", but a real work-and-feedback system with a goal, evidence and a way to stop.

It went mainstream fast. Claude Code even shipped it as a command:

<!-- /bilingual:section -->
> **嵌入推文**：[Boris Cherny（@bcherny）](https://x.com/status/2030193932404150413)：「今天发布：/loop。/loop 是一种强大的调度重复任务的新方式，最长可连续运行 3 天。例如「/loop 照看我的所有 PR。自动修复构建问题，评论进来时用 worktree 智能体去修」，又如「/loop 每天早上用 Slack MCP 给我一份我被标记的热门帖子摘要」。告诉我们你的想法！」（Released today: /loop  /loop is a powerful new way to schedule recurring tasks, for up to 3 days at a time  eg. “/loop babysit all my PRs. Auto-fix build issues and when comments come in, use a worktree agent to fix them”  eg. “/loop every morning use the Slack MCP to give me a summary of top posts I was tagged in”  Let us know what you think!）

### 一个循环的解剖 / Anatomy of a Loop

![AI智能体闭环工作流架构：围绕目标展开“生成-检查-反馈-修复”的迭代循环与多维退出机制 / Anatomy of a loop: an iterative build-check-feedback-repair cycle around a goal, with multiple exit mechanisms](/halo-notes/articles/assets/harness-loop-graph/fig3-loop.jpg)


```text
TRIGGER    what starts a cycle (failed test, new ticket, schedule)
GOAL       the exact condition we want, not "keep improving"
STATE      what the next cycle needs to know
ACTION     what the agent is allowed to do
EVIDENCE   how we know it worked
FEEDBACK   what exactly failed
STOP       when it ends, no matter what
```

<!-- bilingual:section -->

<!-- lang:zh -->

Loop 工程最重要的一条规则一行就能写完：不要靠信心循环，要靠证据循环。「智能体说它做完了」不是停止条件，测试通过才是。

<!-- lang:en -->

The most important rule of loop engineering fits in one line: don't loop on confidence, loop on evidence. "The agent says it's done" is not a stop condition. Tests passing is.

<!-- /bilingual:section -->
### 不是所有证据都平等 / Not All Evidence Is Equal

![软件验证中的证据强度层级：确定性测试结果最为可靠，而主观自我报告效力最弱 / The evidence-strength hierarchy in verification: deterministic test results are strongest, self-reports weakest](/halo-notes/articles/assets/harness-loop-graph/fig4-evidence.jpg)


```text
STRONGEST    deterministic   tests exit 0, schema validates, build compiles
             observable      the trace shows it really ran the test
             independent     a reviewer in a separate context
WEAKEST      self-report     "looks good", "I'm confident", "should pass"
```

<!-- bilingual:section -->

<!-- lang:zh -->

一个检验的强度，取决于它接受作为证据的最弱的东西。如果你的循环接受「模型说它做完了」，那不管它有多少步骤，它都是一个自报循环。

<!-- lang:en -->

A check is only as strong as the weakest thing it accepts as proof. If your loop accepts "the model says it's done", it's a self-report loop no matter how many steps it has.

<!-- /bilingual:section -->
<!-- bilingual:section -->

<!-- lang:zh -->

**先写检查，再写代码。** 在智能体碰任何文件之前，写下「绿了」意味着什么，并包含一个在当前代码上会失败的测试。修复前就能通过的测试什么也证明不了。这里还有个红利：如果你写不出这个检查，说明你还没真正理解这个任务——写检查就是在写规格。

**要反馈，不要判决。** 「红了」是一个判决，几乎不告诉智能体任何信息。真正的反馈要说：预期是什么、实际发生了什么、去哪里看、什么已经试过了：

<!-- lang:en -->

**Write the check before the code.** Before the agent touches a single file, write down what green means, and include a test that fails on the current code. A test that already passes before the fix proves nothing. There's a bonus here too: if you can't write the check, you don't actually understand the task yet. Writing the check is writing the spec.

**Feedback, not verdicts.** "Red" is a verdict, and it tells the agent almost nothing. Real feedback says what was expected, what actually happened, where to look, and what has already been tried:

<!-- /bilingual:section -->

```text
FAILED      test_expired_session_redirect
EXPECTED    302 -> /login
SAW         302 -> /dashboard  (auth/refresh.py:61)
FENCE       auth/refresh.py only
DEAD ENDS   middleware reorder
```

<!-- bilingual:section -->

<!-- lang:zh -->

EXPECTED 对 SAW，把红灯变成了方向。DEAD ENDS 则阻止第三次尝试悄悄退回成第一次尝试。

<!-- lang:en -->

EXPECTED vs SAW turns a red light into a direction. DEAD ENDS stops attempt three from quietly turning back into attempt one.

<!-- /bilingual:section -->
### 出口 / Exits

<!-- bilingual:section -->

<!-- lang:zh -->

没有出口的循环不是坚持，是成本泄漏。

<!-- lang:en -->

A loop without exits isn't persistence, it's a cost leak.

<!-- /bilingual:section -->

```python
for attempt in range(3):
    artifact = build(state)
    evidence = verify(artifact)          # tests, not vibes

    if evidence.passed:
        return artifact
    if evidence.saw in state.dead_ends:  # same result twice
        break
    state.dead_ends.append(evidence.saw)
    state.repair = evidence.gap

return escalate_to_human(state)
```

<!-- bilingual:section -->

<!-- lang:zh -->

中间那条规则最重要。当智能体两次得到完全相同的结果，它已经不再从循环里学到东西，更多尝试也无济于事。缺的那块是它看不见的东西，或者任务本身就框错了。循环能修好工作，但修不好问题本身。

看看构建 Claude Code 的那个人给出的第五条建议。一句话，那就是 loop 工程：

<!-- lang:en -->

The middle rule matters most. When the agent gets the exact same result twice, it has stopped learning from the loop and more attempts won't help. The missing piece is something it can't see, or the task was framed wrong. A loop can fix the work, but it can't fix the question.

Look at tip number five from the guy who built Claude Code. That's loop engineering in one sentence:

<!-- /bilingual:section -->
> **嵌入推文**：[Boris Cherny（@bcherny）](https://x.com/status/2063792263067754658)：「不少基准测试显示 Opus 是长时间运行任务的最佳模型。让 Opus 自主运行几小时/几天的五条建议：1. 权限用 auto 模式，免得 Claude 总来要批准；2. 用动态工作流，让 Claude 编排成百上千个智能体完成任务；3. 用 /goal 或 /loop，推 Claude 一直走到完成；4. 在云端用 Claude Code，这样你可以合上笔记本（最简单的方式是桌面或移动应用）；5. 确保 Claude 有办法端到端自我验证工作成果：网页用 Chrome 浏览器扩展里的 Claude，移动端用 iOS/Android 模拟器 MCP，后端任务则要能启动完整的 Web 服务器或服务。」（Seeing a number of benchmarks showing Opus is the best model for long-running work.  Five tips for running Opus autonomously for hours/days:  1. Use auto mode for permissions, so Claude doesn’t ask for approval 2. Use dynamic workflows, to have Claude orchestrate hundreds/thousands of agents to get a task done 3. Use /goal or /loop, to nudge Claude to keep going until it’s done 4. Use Claude Code in the cloud, so you can close your laptop (easiest way is the desktop or mobile app) 5. Make sure Claude has a way to self-verify its work end to end: Claude in Chrome browser extension for web, iOS/Android sim MCP for mobile, a way to start the full web server or service for backend work）

### 接下来会坏什么 / What Breaks Next

<!-- bilingual:section -->

<!-- lang:zh -->

现在每个单独的步骤都很好。但真正的工单从来不是一个步骤，而是：修这个 bug、检查 billing 和 admin 是否共用同一个辅助函数、更新文档。

一个智能体在一个上下文里一口气做完所有事。第二个审查者读的是第一个的笔记，然后只是复述它们。整个东西又慢、又是串行、只有一种观点，更要命的是同一个智能体在给自己的工作打分。多少循环调优都修不了这个，因为问题不在任何一步的内部，而在步骤之间。

<!-- lang:en -->

Now every individual step is great. But the real ticket was never one step. It was: fix the bug, check whether billing and admin use the same helper, and update the docs.

One agent does all of it in a line, inside one context. The second audit reads the first one's notes and just repeats them. The whole thing is slow, serial and holds one opinion, and on top of that the same agent grades its own work. No amount of loop tuning fixes this, because the problem isn't inside any step. It's between them.

<!-- /bilingual:section -->

---

## 第三部分：Graph / Part 3. Graph

<!-- bilingual:section -->

<!-- lang:zh -->

七月，Peter Steinberger 一个简短的问题拿下了 310 万浏览：

<!-- lang:en -->

In July one short question from Peter Steinberger got 3.1M views:

<!-- /bilingual:section -->
> **嵌入推文**：[Peter Steinberger（@steipete）](https://x.com/status/2078277297791189132)：「我们还在聊 loop 吗，还是已经转向 graph 了？」（Are we still talking loops or did we shift to graphs yet?）

<!-- bilingual:section -->

<!-- lang:zh -->

时间线在几小时内给出了回答：

<!-- lang:en -->

The timeline answered within hours:

<!-- /bilingual:section -->
> **嵌入推文**：[Santiago（@svpino）](https://x.com/status/2078516761318584774)：「Loop 工程已死。Graph 工程万岁！」（Loop Engineering is dead. Long live Graph Engineering!）

> **嵌入推文**：[Rohit（@rohit4verse）](https://x.com/status/2078776077745623498)：「Loop 工程是上一次解锁，Graph 工程是下一次。智能体正在从 while 循环毕业，走向组织架构图：专门化的节点并行运行，状态在它们之间流动。AI 正在速通软件工程 50 年的历史。把这四张图贴给 Claude 就能了解这场转变。」（Loop engineering was the last unlock. Graph engineering is the next one.  Agents are graduating from while-loops to org charts. Specialized nodes running in parallel, state flowing between them.  AI is speedrunning 50 years of software engineering.  paste these four images into claude to learn about the shift）

### 它是什么 / What It Is

<!-- bilingual:section -->

<!-- lang:zh -->

一个 graph 由三样东西组成。节点（Node）是有边界的作业，一个输入进、一个输出出。边（Edge）是真实的依赖——一个节点的输出喂给另一个节点的输入。状态（State）是在节点之间存活的东西。

<!-- lang:en -->

A graph is three things. Nodes are bounded jobs with one input and one output. Edges are real dependencies, where one node's output feeds another node's input. State is whatever survives between nodes.

<!-- /bilingual:section -->

```text
NODE    one bounded job, one input in, one output out
EDGE    a real dependency, this output feeds that input
STATE   what survives between nodes
```

<!-- bilingual:section -->

<!-- lang:zh -->

让它一下子点透的部分在这里：loop 只不过是一个只有一个节点、一条边指回自己的 graph。Graph 并不取代你的循环——它是当多个循环必须互相交接工作时你才需要的东西。

<!-- lang:en -->

Here's the part that makes it click: a loop is just a graph with one node and an edge back to itself. The graph doesn't replace your loops. It's what you need once several loops have to hand work off to each other.

<!-- /bilingual:section -->

![将单个任务工单转化为图结构工作流，通过拆解需求实现多任务并行执行，再经合并与门禁验证生成PR / Turning one ticket into a graph workflow: splitting the work for parallel execution, then merging and gating to produce a PR](/halo-notes/articles/assets/harness-loop-graph/fig5-graph.jpg)

### 提前启动测试 / The Early-Start Test

<!-- bilingual:section -->

<!-- lang:zh -->

工作流图里的大多数箭头不是真实依赖，只是习惯——某个人恰好按这个顺序想到了这些步骤。所以对每一条箭头，问一句：如果 B 在 A 完成之前就开始，什么会坏掉？如果答案是「什么都不会」，删掉这条箭头，让它们并行跑。

billing 审查能在修复落地之前开始吗？能，那就并行跑。PR 能在修复落地之前开吗？不能，所以那条箭头是真的。

<!-- lang:en -->

Most arrows in a workflow diagram aren't real dependencies. They're habits, just the order someone happened to think of the steps. So for every arrow, ask what would break if B started before A finished. If the answer is "nothing", delete the arrow and run them in parallel.

Can the billing audit start before the fix lands? Yes, so it runs in parallel. Can the PR open before the fix lands? No, so that arrow is real.

<!-- /bilingual:section -->
### 决定 graph 是否有用的四刀 / 4 Cuts That Decide If a Graph Helps

<!-- bilingual:section -->

<!-- lang:zh -->

**在各自独立失败的地方切。** 如果两个步骤可以因为不同的原因坏掉，它们就是两个节点；如果它们总是一起坏，那就是一个节点。

**给每个工人自己的上下文。** 四个智能体共享一个上下文不是团队，而是一个智能体戴了四顶帽子。第一个被写下来的观点会变成所有人的观点。

**如果答案永远不该变，那就是代码。** 合并、排序、去重、计数是普通函数。只在「另一个答案也可能正确」的地方才用模型。

**冻结已经通过的东西。** 一个节点一旦过了它的门禁，输出就是只读的。出问题时，只带着反馈重跑那个节点。重跑好的工作，只是白送一次把它弄坏的机会。

这才是 graph 存在的真正原因，Rohit 说得很好：

<!-- lang:en -->

**Split where things fail separately.** If two steps can break for different reasons, they're two nodes. If they always break together, they're one.

**Give every worker its own context.** Four agents sharing one context aren't a team, they're one agent wearing four hats. The first opinion written down becomes everyone's opinion.

**If the answer should never change, it's code.** Merging, sorting, deduping and counting are plain functions. Use a model only where a different answer could also be right.

**Freeze what passed.** Once a node gets through its gate, its output is read-only. When something fails, rerun only that node with its feedback. Rerunning good work is just a free chance to break it.

This is the real reason graphs exist, and Rohit put it well:

<!-- /bilingual:section -->
> **嵌入推文**：[Rohit（@rohit4verse）](https://x.com/status/2079945989511905549)：「Loop 工程最大的缺口：一个智能体既干活又打分，没人抓错误。Graph 工程修好了这个问题：一个单独的步骤审查输出，一个坏掉的步骤独自失败，而不是拖垮整个运行。如果你还没搞懂，clone 这个仓库，释放 graph 工程的力量。」（The biggest gap with loop engineering: one agent does the work and grades it. nobody catches the mistakes.  Graph engineering fixes it. A separate step reviews the output, and a broken step fails alone, not the whole run.  if you don't understand it yet. clone this repo and unleash the power of graph engineering.）

### 什么时候不该用 graph / When Not to Use a Graph

<!-- bilingual:section -->

<!-- lang:zh -->

大多数任务不需要 graph。如果你能把五个节点收拢回一个循环而不损失任何东西，那就收拢。也得替怀疑者说句公道话：LangGraph 和 Google ADK 早在这个标签流行之前就在做节点、边和共享状态了。这个词是新的，但从单个循环走向协作节点的转变是真的。只是在工作逼你之前，别急着伸手去够它。

<!-- lang:en -->

Most tasks don't need one. If you can collapse your five nodes back into a single loop and lose nothing, do it. And to be fair to the skeptics, LangGraph and Google ADK were doing nodes, edges and shared state long before the hashtag. The word is new, but the move from one loop to coordinated nodes is real. Just don't reach for it until the work forces you to.

<!-- /bilingual:section -->

---

## 你在这其中的位置 / Where You Sit in All This

<!-- bilingual:section -->

<!-- lang:zh -->

在第零级，你就是整个系统。你的手跑代码，你的眼睛检查结果，你的头决定下一步。模型是整个系统里唯一不干重活的部分。

目标不是一个永远不需要你的智能体。你是 graph 里最慢也最贵的节点，所以只把自己放在错误无法挽回的地方。门禁按撤销的代价来设，而不是按模型的信心来设：

<!-- lang:en -->

At level zero you are the whole system. Your hands run the code, your eyes check the result, and your head decides what happens next. The model is the only part that isn't doing the hard work.

The goal isn't an agent that never needs you. You're the slowest and most expensive node in the graph, so put yourself only where a mistake can't be taken back. Gate on the price of undo, not on the model's confidence:

<!-- /bilingual:section -->

```text
ONE-CLICK UNDO   docs, tests, one function      ships on green
CLEANUP UNDO     shared helpers, auth, schemas  green + trace + second opinion
NO UNDO          migrations, deletes, emails, $ a human signs
```

<!-- bilingual:section -->

<!-- lang:zh -->

最后一档没有附带任何分数。不是 0.95，也不是 0.99。没有数字供模型去打败，也就没有什么可争辩的。

<!-- lang:en -->

The last tier has no score attached. Not 0.95, not 0.99. There's no number for the model to beat, so there's nothing to argue with.

<!-- /bilingual:section -->

---

## 坏掉的是哪一层？/ Which Layer Is Broken?

![AI智能体系统故障排查对照表，按架构层级展示了典型运行症状及对应的修复建议 / Diagnostic table: typical agent failure symptoms mapped to the layer that needs fixing](/halo-notes/articles/assets/harness-loop-graph/fig6-symptoms.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

在你改动任何东西之前，先在这个列表从上往下找到你的第一个症状。那就是你的下一个修复——而不是再下一个。

<!-- lang:en -->

Before you change anything, find your first symptom from the top of this list. That's your next fix, not the one after it.

<!-- /bilingual:section -->

```text
SYMPTOM                                         FIX THE
you copy-paste between chat and terminal        harness (tools)
it retries things it already tried              harness (memory)
"done" means nothing until you check            loop (the check)
retries burn budget on the same error           loop (feedback + exits)
every step is right, the whole thing is slow    graph (shape)
one failure means everything reruns             graph (gates)
the same mistake comes back every week          all layers (learning)
```

## 每一次失败都应该让系统升级 / Every Failure Should Upgrade the System

<!-- bilingual:section -->

<!-- lang:zh -->

大多数人修的是输出。好团队修的是这一类故障，诀窍在于把每条教训归档到拥有它的那一层。

<!-- lang:en -->

Most people fix the output. Good teams fix the class of failure, and the trick is filing each lesson in the layer that owns it.

<!-- /bilingual:section -->

```text
FAILURE                               LESSON BECOMES               LAYER
couldn't see production logs          read-only log tool           harness
retried last week's dead approach     line in the "never" list     harness
touched a file it shouldn't           permission it no longer has  harness
"fixed" with no reproducing test      required check in CI         loop
same error 6 times in a row           same-result-twice exit       loop
two audits overlapped                 split rule in scope node     graph
typo and auth change got same review  undo-price gate              graph
```

<!-- bilingual:section -->

<!-- lang:zh -->

注意这里没有「提示词」这一行。在提示词里写「注意不要重复工作」是一个愿望，而调度器里的一条拆分规则是结构。下个季度的模型会用不同的方式读你的提示词，但一个测试永远只有一种读法。

<!-- lang:en -->

Notice there's no "prompt" row. "Be careful not to duplicate work" in a prompt is a hope, while a split rule in the scheduler is structure. Next quarter's model will read your prompt differently, but a test reads the same way forever.

<!-- /bilingual:section -->

---

## 杀死智能体系统的五个错误 / 5 Mistakes That Kill Agent Systems

<!-- bilingual:section -->

<!-- lang:zh -->

**1. 过早建 graph。** 人们还没看智能体把活儿干完一次，就先画了一张十二节点的图。先从一个 harness 和一个循环开始，收集轨迹，只把真正配得上形式化的东西形式化。

**2. 同一个模型既写又评。** 自我评审和原始工作共享同一批盲点。先用测试，其次用独立上下文里的评审者，凡是无法撤销的都交给人。

**3. 拿「继续试」当循环。** 那不是循环，是你信用卡上一个没关的标签页。每个循环都需要目标、真实证据、重试上限和出口。

**4. 把 harness 当杂物抽屉。** 更多工具不会让智能体更好，只会让它有更多错误的选择。好的 harness 不拥挤，它精确。

**5. 怪模型。** 没有任何模型能补偿坏掉的 API、过期的状态、含糊的工具规格或缺失的出口。修拥有这个故障的那一层。

<!-- lang:en -->

**1. Building the graph too early.** People draw a twelve-node diagram before they've watched the agent do the job once. Start with a harness and one loop, collect traces, and formalize only what actually deserves it.

**2. The same model writes and grades.** Self-review shares the same blind spots as the original work. Use tests first, a reviewer in a separate context second, and a human for anything you can't undo.

**3. "Keep trying" as a loop.** That isn't a loop, it's an open tab on your credit card. Every loop needs a goal, real evidence, a retry cap and an exit.

**4. The harness as a junk drawer.** More tools don't make a better agent, they make more wrong choices. A good harness isn't crowded, it's precise.

**5. Blaming the model.** No model can compensate for broken APIs, stale state, vague tool schemas or missing exits. Fix the layer that owns the failure.

<!-- /bilingual:section -->

---

## 起飞前检查清单 / The Checklist

![AI智能体开发的“起飞前检查清单”，从运行环境、执行循环与工作流图三个维度归纳了关键工程设计规范 / The pre-flight checklist for agent engineering, organized by harness, loop and graph](/halo-notes/articles/assets/harness-loop-graph/fig7-checklist.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

**Harness**

- 成功在运行开始之前就已定义
- 根指引是一幅地图，不是一本手册
- 每件工具都有清晰的契约和失败状态
- 决策住在文件里，不住在聊天里
- 智能体在沙箱或 worktree 里运行
- 每一次工具调用都被记录

**Loop**

- 「绿」在写代码之前就已写下
- 检查至少故意失败过一次
- 反馈说明预期与实际的对比
- 有重试上限和 token 预算
- 同样结果出现两次就升级给人

**Graph**

- 你先试过保持为单一循环
- 每条箭头都通过了提前启动测试
- 每个工人有自己的上下文
- 已通过的节点被冻结
- 门禁按撤销代价定价，而不是按信心

<!-- lang:en -->

**Harness**

- Success is defined before the run starts
- The root guide is a map, not a manual
- Every tool has a clear contract and failure state
- Decisions live in files, not in the chat
- The agent runs in a sandbox or worktree
- Every tool call is traced

**Loop**

- Green is written before the code
- The check fails at least once on purpose
- Feedback says expected vs saw
- There's a retry cap and a token budget
- Same result twice means escalate

**Graph**

- You tried to keep it a single loop first
- Every arrow passed the early-start test
- Each worker has its own context
- Passed nodes are frozen
- Gates are priced by undo, not confidence

<!-- /bilingual:section -->
<!-- bilingual:section -->

<!-- lang:zh -->

如果这里面有好几项答案是「否」，更聪明的模型救不了你——它只会让失败来得更快、更贵。

<!-- lang:en -->

If several of these are a no, a smarter model won't save you. It'll just make the failure faster and more expensive.

<!-- /bilingual:section -->

---

## 真正的转变 / The Real Shift

<!-- bilingual:section -->

<!-- lang:zh -->

提示词工程告诉模型做什么。上下文工程决定它看到什么。Harness 工程构建它行动的世界。Loop 工程让它证明自己的工作。Graph 工程决定下一步谁做什么。

<!-- lang:en -->

Prompt engineering tells the model what to do. Context engineering decides what it sees. Harness engineering builds the world it acts in. Loop engineering makes it prove its work. Graph engineering decides who does what next.

<!-- /bilingual:section -->

```text
PROMPT    -> instruction
CONTEXT   -> working view
HARNESS   -> environment
LOOP      -> evidence
GRAPH     -> coordination
```

<!-- bilingual:section -->

<!-- lang:zh -->

模型每个季度都会继续变。你的契约、工具、测试、状态文件和门禁会留下来，并且随着每一次被你归档到正确位置的失败而变得更好。真正的优势如今就住在这里。

Harness 让智能体有能力。Loop 让它诚实。Graph 让它有序。

下一次你的智能体说「做完了」，问一句：是哪一层说的。

<!-- lang:en -->

Models will keep changing every quarter. Your contracts, tools, tests, state files and gates stay, and they get better with every failure you file in the right place. That's where the real advantage lives now.

The harness makes the agent capable. The loop makes it honest. The graph makes it organized.

Next time your agent says "done", ask which layer said so.

<!-- /bilingual:section -->
