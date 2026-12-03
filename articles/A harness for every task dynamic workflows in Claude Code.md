# 为每个任务定制专属挽具：Claude Code 的动态工作流 / A harness for every task: dynamic workflows in Claude Code
- 原始链接：https://x.com/trq212/status/2061907337154367865
- 作者：Thariq Shihipar
- 发布时间：2026-06-02
- X Article：https://x.com/i/article/2061850535708483585（2026-06-02）

---

![封面：为每个任务定制挽具 / Cover: a harness for every task](/halo-notes/articles/assets/x-2061907337154367865/cover.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

上周，我们在 Claude Code 中发布了动态工作流（dynamic workflows）。现在 Claude 可以即时为自己写一套「挽具」（harness），针对手上的具体任务定制而成。

Claude Code 默认的挽具是为写代码打造的，但它在很多其他类型的任务上同样好用——因为很多任务其实长得很像编程任务。不过有几类任务，为了达到最佳效果，我们不得不在 Claude Code 之上另建专用挽具，比如深度研究（Research）、安全分析（security analysis）、智能体团队（agent teams）和代码评审（Code Review）。

工作流让你可以动态地创建挽具，使 Claude 能在 Claude Code 内部原生地解决上述所有问题，甚至更多。你还可以把这些工作流分享给别人，重复使用。

这篇文章里，我会讲讲自己最初使用工作流的经历和心得，帮你把它用得充分。

<!-- lang:en -->

Last week, we released [dynamic workflows](https://code.claude.com/docs/en/workflows) in Claude Code. Claude can now write its own [harness](https://code.claude.com/docs/en/glossary#agentic-harness) on the fly, custom-built for the task at hand.

While the default Claude Code harness is built for coding, it is also useful for many other types of tasks because, as it turns out, many tasks resemble coding tasks. But there are certain classes of tasks where we have had to build custom harnesses on top of Claude Code to achieve peak performance such as [Research](https://support.claude.com/en/articles/11088861-using-research-on-claude), [security analysis](https://support.claude.com/en/articles/11932705-automated-security-reviews-in-claude-code), [agent teams](https://code.claude.com/docs/en/agent-teams), or [Code Review](https://code.claude.com/docs/en/code-review).

Workflows allow you to dynamically create harnesses that enable Claude to solve all of those problems and more natively inside of Claude Code. You can also share and re-use these workflows with others.

In this article, I’ll cover my initial workflows experiences and learnings so you can take full advantage.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

不过，最佳实践还在形成中。动态工作流往往会消耗更多 token，所以在什么时候用、怎么用上要多想一步。（注：本文也发布在 Claude Blog 上。）

<!-- lang:en -->

That said, best practices are still developing! Dynamic workflows often use more tokens, so think carefully about when and how to use them.

Note: this post is also [available on the Claude Blog](https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code)

<!-- /bilingual:section -->

## 示例提示词 / Example prompts

<!-- bilingual:section -->

<!-- lang:zh -->

在进入技术细节之前，我想先给你几个示例提示词，让你感受一下工作流能做什么：

<!-- lang:en -->

Before diving into the technical details, I’d like to start with some example prompts to get you thinking about the possibilities with workflows:

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

- 「这个测试大概每 50 次跑挂 1 次。搭一个工作流来复现它，提出若干假设，在工作树（worktree）里对抗性地逐一验证。加 /goal：除非有一个假设成立，否则不要停。」

- 「用一个工作流翻我最近 50 次会话，把我反复犯的纠正挖出来，把其中反复出现的那几条变成 CLAUDE.md 里的规则。」

- 「用一个工作流把 Slack 里 #incidents 频道过去半年的记录翻一遍，找出反复出现、却一直没人建单的根因。」

- 「拿我的商业计划跑一个工作流，让不同的智能体分别从投资人、客户和竞争对手的角度把它撕开。」

- 「这里有个装着 80 份简历的文件夹，用工作流按后端岗位排序，并对前十名再复核一遍。先用 AskUserQuestion 工具采访我，把评分标准问出来。」

- 「我要给这个命令行工具起个名字。用工作流先发散一批选项，再跑一轮锦标赛选出前三。」

- 「用一个工作流把我们的 User 模型在所有地方改名为 Account。」

- 「通读我的博客草稿，用工作流把每一条技术断言都对照代码库核实一遍，我不想发出去任何错的东西。」

<!-- lang:en -->

- "This test fails maybe 1 in 50 runs. Set up a workflow to reproduce it, form theories and adversarially test them in worktrees /goal don't stop until one theory works."
- "Using a workflow, go through my last 50 sessions and mine them for corrections I keep making and turn the recurring ones into CLAUDE.md rules"
- “Use a workflow to dig through #incidents in Slack for the past six months and find recurring root causes where nobody has filed a ticket."
- "Take my business plan and run a workflow where different agents tear it apart from an investor's, a customer's, and a competitor's perspective."
- "Here's a folder of 80 resumes, use a workflow to rank them for the backend role and double-check the top ten. Interview me using the AskUserQuestion tool for a rubric."
- "I need a name for this CLI tool. Use a workflow to brainstorm a bunch of options and run a tournament to pick the top 3."
- "Use a workflow to rename our User model to Account everywhere."
- “Go through my blog post draft and using a workflow verify every technical claim against the codebase, I don't want to ship anything wrong."

<!-- /bilingual:section -->

## 动态工作流如何运作 / How dynamic workflows work

<!-- bilingual:section -->

<!-- lang:zh -->

动态工作流会执行一个 JavaScript 文件，文件里有几个特殊函数，用来派生和协调子智能体（subagents）：

<!-- lang:en -->

Dynamic workflows execute a javascript file with a few special functions that help spawn and coordinate [subagents](https://code.claude.com/docs/en/sub-agents):

<!-- /bilingual:section -->

![动态工作流里负责派生与协调子智能体的 API / The API for spawning and coordinating subagents in a dynamic workflow](/halo-notes/articles/assets/x-2061907337154367865/fig1-workflow-api.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

动态工作流也提供 JSON、Math、Array 这类标准 JavaScript 函数，方便处理数据。

有一点特别值得知道：动态工作流可以决定每个智能体使用哪个模型，也可以决定子智能体是否在自己的工作树中运行——这让 Claude 能自行选择所需的智能程度和隔离程度。

如果工作流被打断——比如用户手动中止，或者退出终端——恢复该会话后，工作流可以从中断处接着跑。

<!-- lang:en -->

Dynamic workflows also include standard JavaScript functions like JSON, Math, and Array, to help process data.

It’s particularly useful to know that dynamic workflows can decide which models an agent uses and whether subagents are run in their own worktree, allowing Claude to choose the intelligence level and isolation needed.

If a workflow is interrupted, for example by user action or quitting the terminal, resuming the session will allow the workflow to pick up where it left off.

<!-- /bilingual:section -->

## 为什么要用动态工作流 / Why dynamic workflows

<!-- bilingual:section -->

<!-- lang:zh -->

当你让默认的 Claude Code 挽具去做一件事，它必须在同一个上下文窗口里既做规划又做执行。对许多编程任务，这非常有效；但在长时间运行、大规模并行、结构高度严格的对抗式任务上，它有时会崩掉。

原因是：在单个上下文窗口里工作得越久，Claude 越容易落入几种特定的失败模式：

<!-- lang:en -->

When you ask the default Claude Code harness to do a task, it needs to both plan and execute in the same context window. For many coding tasks, this is highly effective, but it can sometimes break down over long-running, massively parallel and/or highly structured adversarial tasks.

This is because the longer Claude works on a complex task in a single context window, the more it becomes susceptible to a few specific failure modes:

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

- **智能体惰性（agentic laziness）**：面对特别复杂、由多部分组成的任务，Claude 会在做完一部分后就停下来并宣布完成，比如安全复审里的 50 项只处理了 20 项。

- **自我偏好偏差（self-preferential bias）**：Claude 倾向于偏爱自己的结果和结论，尤其在要它对照评分标准去核查或评判这些结果时。

- **目标漂移（goal drift）**：随着轮次增多，对原始目标的忠实度逐渐流失，压缩之后尤其明显。每一次摘要都有信息损耗，像边界情况的要求、「不要做 X」这类约束的细节就可能丢失。

<!-- lang:en -->

- Agentic laziness refers to when Claude stops before finishing a particularly complex, multi-part task and declares the job done after partial progress, for example addressing 20 of the 50 items in a security review.
- Self-preferential bias refers to Claude’s tendency to prefer its own results or findings, especially when asked to verify or judge them against a rubric.
- Goal drift refers to the gradual loss of fidelity to the original objective across many turns, especially after compaction. Each summarization step is lossy, and details like edge-case requirements or "don't do X" constraints can get lost.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

创建一个工作流之所以有效，是因为它把多个 Claude 编排起来，各自拥有独立的上下文窗口和聚焦、隔离的目标。

<!-- lang:en -->

Creating a workflow helps combat these by orchestrating separate Claudes with their own context windows and focused, isolated goals.

<!-- /bilingual:section -->

## 动态工作流与静态工作流 / Dynamic vs static workflows

<!-- bilingual:section -->

<!-- lang:zh -->

你以前可能用 Claude Agent SDK 或 claude -p 创建过静态工作流，把多个 Claude Code 实例协同起来。

但静态工作流必须覆盖所有边界情况，因此通常更通用、更泛化。有了 Claude Opus 4.8 和动态工作流，Claude 现在足够聪明，能为你这个具体场景量身写一套挽具。

<!-- lang:en -->

You may have previously created a static workflow using the Claude Agent SDK or claude -p to coordinate multiple instances of Claude Code together.

But because static workflows need to work for all edge cases, they are usually more generic. With [Claude Opus 4.8](https://www.anthropic.com/news/claude-opus-4-8) and dynamic workflows, Claude is now intelligent enough to write a custom harness tailor-made for your use case.

<!-- /bilingual:section -->

![通用静态挽具与针对具体场景的动态工作流对比 / A generic static harness versus a dynamic workflow fitted to the use case](/halo-notes/articles/assets/x-2061907337154367865/fig2-static-vs-dynamic.png)

## 使用动态工作流的常用模式 / Helpful patterns when using dynamic workflows

<!-- bilingual:section -->

<!-- lang:zh -->

你可以直接让 Claude 创建一个工作流来开始使用，或者用触发词「ultracode」确保 Claude Code 生成一个工作流。

但对动态工作流的运作方式建立心智模型，能帮你想清楚什么时候该用它们，以及如何在提示词里推动 Claude。

下面是 Claude 在构建工作流时常会用到的几种模式，它们还可以相互组合：

<!-- lang:en -->

You can start using dynamic workflows just by asking Claude to make one, or by using the trigger word “ultracode” to ensure that Claude Code creates a workflow.

But building a mental model for how dynamic workflows work will help you understand when to use them and how you might nudge Claude via prompts.

There are a few common patterns that Claude might use and compose together when building workflows:

<!-- /bilingual:section -->

![构建工作流时常用的几种组合模式 / The composition patterns Claude draws on when building a workflow](/halo-notes/articles/assets/x-2061907337154367865/fig3-patterns.jpg)

### 分类后执行 / Classify-and-act

<!-- bilingual:section -->

<!-- lang:zh -->

用一个分类智能体判断任务类型，再按类型路由到不同的智能体或不同的处理方式。也可以把分类器放在最后，用来决定输出形式。

<!-- lang:en -->

Use a classifier agent to decide on the type of task, and then route to different agents or behavior based on the task. Or, use a classifier at the end to determine output.

<!-- /bilingual:section -->

### 扇出再汇总 / Fan-out-and-synthesize

<!-- bilingual:section -->

<!-- lang:zh -->

把任务拆成许多小步骤，每一步派一个智能体去做，最后把结果汇总。当小步骤数量很多，或者每一步都需要各自干净的上下文窗口、避免互相干扰或串味时，这个模式格外有用。汇总这一步是一道屏障——它等所有扇出的智能体返回，再把它们的结构化输出合并成一个结果。

<!-- lang:en -->

Split up a task into many smaller steps, run an agent on each step and then synthesize those results. This is particularly useful for when there are a large number of smaller steps, or when each step benefits from its own clean context window so they don't interfere or cross-contaminate. The synthesize step is a barrier—it waits for all the fan-out agents, then merges their structured outputs into one result.

<!-- /bilingual:section -->

### 对抗式验证 / Adversarial verification

<!-- bilingual:section -->

<!-- lang:zh -->

对每一个派生出去的智能体，再派一个独立智能体，按评分标准或判定条件对抗性地核查它的输出。

<!-- lang:en -->

For each spawned agent, run a separate spawned agent to adversarially verify its output against a rubric or criteria.

<!-- /bilingual:section -->

### 生成后筛选 / Generate-and-filter

<!-- bilingual:section -->

<!-- lang:zh -->

围绕一个主题生成一批想法，再用评分标准或验证来筛选，去掉重复项，只返回质量最高、经过检验的想法。

<!-- lang:en -->

Generate a number of ideas on a topic and then filter them by a rubric or by verification, dedupe duplicates and return only the highest quality, tested ideas.

<!-- /bilingual:section -->

### 锦标赛 / Tournament

<!-- bilingual:section -->

<!-- lang:zh -->

与其把工作拆开，不如让智能体去竞争。派生 N 个智能体，每个用不同的方法做同一件事，然后由提示词或模型充当裁判，两两比较结果，直到决出胜者。

<!-- lang:en -->

Instead of dividing the work, have agents compete on it. Spawn N agents that each attempt the same task using different approaches. Prompts or models then judge the results in a pairwise fashion using a judging agent until you have a winner.

<!-- /bilingual:section -->

### 循环直到完成 / Loop until done

<!-- bilingual:section -->

<!-- lang:zh -->

对于工作量未知的任务，循环派生智能体，直到满足停止条件（没有新发现，或日志里不再有新错误），而不是固定跑几轮。

<!-- lang:en -->

For tasks with an unknown amount of work, loop spawning agents until a stop condition is met (no new findings, or no more errors in the logs) instead of a fixed number of passes.

<!-- /bilingual:section -->

## 应用场景 / Use cases

<!-- bilingual:section -->

<!-- lang:zh -->

大胆想象一下什么时候、怎样让 Claude Code 去做动态工作流。我发现，工作流在非技术类工作上有时反而更有用。

<!-- lang:en -->

Think creatively of when and how to ask Claude Code to make dynamic workflows. I’ve found that workflows are sometimes even more useful for non-technical work.

<!-- /bilingual:section -->

![动态工作流在工程实践中收益最大的场景 / The engineering scenarios where dynamic workflows pay off most](/halo-notes/articles/assets/x-2061907337154367865/fig4-use-cases.png)

### 迁移与重构 / Migrations and refactors

<!-- bilingual:section -->

<!-- lang:zh -->

Bun 就是用工作流从 Zig 重写成了 Rust。具体做法可以看 Jarred 的这条 X 推文串。

关键在于把任务拆成一系列可以逐个处理的操作对象，比如调用点、失败的测试、模块等等。每一个修复都在一个工作树里派一个子智能体去做，再让另一个智能体对抗性地审查，然后合并。可以考虑要求智能体避免使用吃资源的命令，这样你可以把并行开到最大，又不至于把自己的机器跑爆。

<!-- lang:en -->

[Bun](https://bun.com/) was rewritten from Zig to Rust using workflows. You can read more about how that was done in [Jarred’s X thread](https://x.com/jarredsumner/status/2060050578026189172).

The key is to break down the task into a series of steps that need to be operated on for example callsites, failing tests, modules, etc. Spin off a subagent for every fix in a worktree to make the fix, then have another agent adversarially review, and merge them. Consider telling the agent not to use resource intensive commands so that you can maximally parallelize without running out of resources on your machine.

<!-- /bilingual:section -->

### 深度研究 / Deep research

<!-- bilingual:section -->

<!-- lang:zh -->

我们在 Claude Code 里发布了一个深度研究技能（/deep-research），它用的就是动态工作流。具体来说，它扇出多个网页搜索、抓取来源、对抗性地核实其中的说法，最后汇总成一份带引用的报告。

但这种研究不只用于网页搜索。比如你也可以让 Claude 从 Slack 里的上下文汇总一份状态报告，或者通过深入探查一个代码库，搞清楚某个功能是怎么实现的。

<!-- lang:en -->

We published a deep research skill (/deep-research) inside Claude Code that uses dynamic workflows. Specifically, it fans-out web searches, fetches sources, adversarially verifies their claims, and synthesizes a cited report.

But you may do this sort of research for more than just web searches. For example, asking Claude to compile a status report from context in Slack or to research how a feature works by exploring a codebase in-depth.

<!-- /bilingual:section -->

### 深度验证 / Deep verification

![拆出事实断言并逐条核验的验证工作流 / A verification workflow that splits a report into claims and checks each one](/halo-notes/articles/assets/x-2061907337154367865/fig5-verification.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

另一方面，如果你手上有份报告，想核查它的每一条事实性断言并找到出处，可以生成一个工作流：让一个智能体把全部事实性断言找出来，然后为每一条派生一个子智能体去细查。你还可以再加一个验证智能体，去检查那些负责查源的子智能体，确认它们找到的来源质量足够高。

<!-- lang:en -->

On the other hand, if you have a report where you want to check and source every factual claim that it references you may want to generate a workflow which has one agent identify all of the factual claims and then spin off a subagent to check each one in-detail. You could also have a verification agent check the source subagent to make sure its source is high quality.

<!-- /bilingual:section -->

### 排序 / Sorting

![用两两比较的锦标赛给大量条目排序 / Ranking a large item set with a tournament of pairwise comparisons](/halo-notes/articles/assets/x-2061907337154367865/fig6-sorting.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

你可能有一批条目，想按某种你相信 Claude Code 能判好的定性指标来排序，比如按 bug 的严重程度给客服工单排序。但如果你试图在一个提示词里排 1000 行以上，质量会下降，上下文也装不下。更好的做法是跑一轮锦标赛，用一条两两比较的智能体流水线（相对判断比绝对打分更可靠），或者并行分桶排序后再合并。每次比较都是独立的智能体，所以确定性循环只是维护赛程，上下文里只保留当前的推进顺序。

<!-- lang:en -->

You may have a list of items that you want to sort by some qualitative measurement that you believe that Claude Code is good at evaluating, for example: support tickets sorted by severity of the bug. But if you try to sort 1000+ rows in one prompt, quality degrades and it won't fit in context. Instead run a tournament, a pipeline of pairwise-comparison agents (comparative judgment is more reliable than absolute scoring), or bucket-rank in parallel then merge. Each comparison is its own agent, so the deterministic loop holds the bracket and only the running order stays in context.

<!-- /bilingual:section -->

### 记忆与规则遵循 / Memory and rule adherence

![每条规则一个验证者，外加怀疑论者复核 / One verifier per rule, plus a skeptic agent that reviews the rules themselves](/halo-notes/articles/assets/x-2061907337154367865/fig7-rules.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

如果你有一组规则，发现 Claude 老是漏掉或者做不好——即使已经写进 CLAUDE.md——可以创建一个工作流，列出必须由验证智能体逐条检查的规则，一条规则配一个验证者。再造一个「怀疑论者」人格的子智能体去复核这些规则本身是否站得住，有助于避免误报过多。

反方向同样可行：从你最近的会话和代码评审意见里挖出你反复做的纠正，用并行智能体把它们聚类，逐个候选对抗性验证（这条规则真能防住一次真实的错误吗？），再把活下来的规则蒸馏回一份 CLAUDE.md。

<!-- lang:en -->

If you have a particular set of rules that you find Claude misses or struggles with, even when put into the CLAUDE.mds, create a workflow with a list of rules that must be checked by verifier agents—one verifier per rule. Creating a skeptic persona subagent to review the rules to make sure they are in line will help avoid too many false positives.

The reverse direction works too: mine your recent sessions and code review comments for corrections you keep making, cluster them with parallel agents, adversarially verify each candidate (would this rule have prevented a real mistake?), and then distill the survivors back into a [CLAUDE.md](http://claude.md/).

<!-- /bilingual:section -->

### 根因排查 / Root-cause investigation

<!-- bilingual:section -->

<!-- lang:zh -->

调试最有效的做法，是提出几个相互独立的假设并逐一验证；但如果只用单个上下文窗口，Claude 容易陷入自我偏好偏差。工作流可以从结构上避免这一点：让不同的智能体从互不重叠的证据里提出假设，比如日志一个、文件一个、数据一个，然后每个假设都去面对一组验证者和反驳者。

这不只适用于代码。工作流还可以用于销售（三月销量为什么掉了？）、数据工程（这条流水线为什么挂了？），或者任何复盘。

<!-- lang:en -->

Debugging works best when you come up with several independent hypotheses and test them, but if you’re only using one context window, Claude can run into self-preferential bias.

A workflow can structurally prevent this by spinning up agents to generate hypotheses from disjoint evidence. For example, separate agents for logs, files, and data. Each hypothesis can then face a panel of verifiers and refuters.

This isn't just for code. Workflows can be used for sales (why did sales drop in March?), data engineering (why did this pipeline fail?), or any post-mortem exercise.

<!-- /bilingual:section -->

### 大规模分诊 / Triaging at scale

![隔离不可信输入后再分流处理的分诊工作流 / A triage workflow that quarantines untrusted input before acting on it](/halo-notes/articles/assets/x-2061907337154367865/fig8-triage.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

每个团队都有客服队列、bug 报告，或者某种没法靠人力全部处理完的积压。

分诊工作流会给每一条分类、与已跟踪的问题去重，然后采取动作——可以是尝试修复，也可以是升级给人类处理。

分诊工作流里有个好用的模式叫隔离（quarantine）：禁止那些读取不可信公开内容的智能体执行高权限动作，这些动作改由专门负责对信息采取行动的智能体来做。

把分诊工作流和 /loop 搭配起来，就能让 Claude 持续地做这件事。

<!-- lang:en -->

Every team has a support queue, bug reports, or some other backlog that cannot be fully processed by humans.

A triage workflow classifies each item, dedupes against what's already tracked, and takes action. This could mean attempting the fix or escalating to a human user.

A useful pattern for triage workflows is quarantine. This involves barring the agents that read untrusted public content from taking high-privilege actions, which are instead done by the agents in charge of acting on the information.

Pair triage workflows with /loop to have Claude do this continuously.

<!-- /bilingual:section -->

### 探索与品味 / Exploration and taste

<!-- bilingual:section -->

<!-- lang:zh -->

在探索一个问题的多种解法时，工作流很有用，尤其是在依赖品味的事情上，比如设计或命名，并且适合用评分标准来衡量。

试着让 Claude 去探索一批解法，并给评审智能体一份「什么样的解法算好」的评分标准。当评审智能体认为标准已经满足，任务就算完成。这些解法也可以按评分标准通过锦标赛来排序或挑选。

<!-- lang:en -->

Workflows can be useful when exploring different approaches to a solution, especially when it is taste based, like design or naming, and would benefit from a rubric.

Try asking Claude to explore a bunch of solutions, and give a review agent  a rubric for what a good solution looks like. The task is complete when the review agent feels like it has met the criteria. Solutions can also be ordered or selected via a tournament based on the rubric.

<!-- /bilingual:section -->

### 评测（Evals） / Evals

<!-- bilingual:section -->

<!-- lang:zh -->

你可以在工作树里派生多个独立智能体，对特定任务跑轻量评测，然后再派生比较智能体，按评分标准对比并打分这些具体输出。比如，拿某个标准去评测、再迭代你写的一个技能。

<!-- lang:en -->

You can run lightweight evals for particular tasks by spinning off separate agents in a worktree and then spinning off comparison agents to compare and grade the specific outputs against a rubric. For example, evaluating and then refining a skill you’ve created against a particular criteria.

<!-- /bilingual:section -->

### 模型与智能路由 / Model and intelligence routing

<!-- bilingual:section -->

<!-- lang:zh -->

创建一个针对你的任务调好的分类智能体，由它决定用哪个模型。当任务会涉及大量工具调用、而在执行前先做点调研就能判断出最佳模型时，这很有帮助。

比如「解释 auth 模块怎么工作」这个任务该用哪个模型，取决于 auth 模块里有多少个文件、代码库是什么形状。分类智能体可以先做这层调研，再根据预估的任务复杂度路由到 Sonnet 还是 Opus。

<!-- lang:en -->

Create a classifier agent tuned to your tasks that decides which model to use. This can be helpful when your task will involve many tool calls and conducting research prior to execution can identify the best model for the job.

For example, the best model for the task “explain how the auth module works” depends on how many files in the auth module there are and the shape of the codebase. A classifier agent can do this research and then route to Sonnet or Opus based on the expected complexity of the task.

<!-- /bilingual:section -->

### 什么时候不该用动态工作流 / When not to use dynamic workflows

<!-- bilingual:section -->

<!-- lang:zh -->

工作流还很新。虽然有很多场景能让它产出超预期的结果，但它并不是每个任务都需要，而且可能消耗显著更多的 token。

最好的用法是创造性地用工作流，把 Claude Code 推到以前没到过的地方。至于日常的编程任务，先问自己一句：它真的需要更多算力吗？比如大多数传统的编程任务，并不需要 5 个评审组成的评审团。

<!-- lang:en -->

Workflows are new. While there are many use cases where it will create outsized results, they are not needed for every task and may end up using significantly more tokens.

It’s best to use workflows creatively to push Claude Code in ways that you haven’t previously. For regular coding tasks, try and ask yourself does it really need more compute? For example, most traditional coding tasks do not need a panel of 5 reviewers.

<!-- /bilingual:section -->

## 构建动态工作流的技巧 / Tips for building dynamic workflows

### 提示词写法 / Prompting

<!-- bilingual:section -->

<!-- lang:zh -->

针对动态工作流写详细、并且用上前面讲的那些具体技巧的提示词，效果最好。

工作流不只用于大任务。你也可以让模型跑一个「快速工作流」，比如对一个假设做一次快速的对抗性审查。

<!-- lang:en -->

Detailed prompting, using the specific techniques we described above, for dynamic workflows creates the best results.

Workflows are not just for large tasks. You can prompt the model to use a “quick workflow.” For example, you can create a quick adversarial review of an assumption.

<!-- /bilingual:section -->

### 配合 /goal 与 /loop 使用 / Combine with /goal and /loop

<!-- bilingual:section -->

<!-- lang:zh -->

当你用的工作流可以重复执行——比如分诊、研究或验证——就搭配 /loop 让它们按固定间隔运行，并用 /goal 设定一个硬性的完成条件。

<!-- lang:en -->

When using workflows that can be repeated, for example triage, research, or verification, pair them with /loop to be run at regular intervals, and /goal to set a hard completion requirement.

<!-- /bilingual:section -->

### Token 用量预算 / Token usage budgets

<!-- bilingual:section -->

<!-- lang:zh -->

你可以为动态工作流设定明确的 token 用量预算，限制一个任务能花多少 token。在提示词里写一句预算即可，比如「用 10k tokens」，它就会据此设上限。

<!-- lang:en -->

You can set explicit token usage budgets for dynamic workflows to limit how many tokens a task uses. You can prompt it with a budget like: “use 10k tokens,” which will set the cap.

<!-- /bilingual:section -->

### 保存与分享动态工作流 / Saving and sharing dynamic workflows

<!-- bilingual:section -->

<!-- lang:zh -->

在工作流菜单里按「s」就能保存工作流。你可以把它们放进 ~/.claude/workflows 做版本管理，也可以通过技能分发。

<!-- lang:en -->

You can save workflows by pressing “s” in the workflow menu. You can check these into ~/.claude/workflows or distribute them via a skill.

<!-- /bilingual:section -->

![终端里显示工作流运行状态与 token 用量 / Workflow run status and token usage in the terminal](/halo-notes/articles/assets/x-2061907337154367865/fig9-run-status.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

要通过技能分享，就把你的 JavaScript 工作流文件放进技能文件夹，并在 SKILL.md 里引用它们。若想要更多灵活性，可以让 Claude 把这个技能里的工作流当作模板，而不是必须逐字照跑的脚本。

<!-- lang:en -->

To share them via a skill, put your JavaScript workflow files in the skill and folder and reference them in the [SKILL.MD](http://skill.md/). To allow for more flexibility, you may want to prompt Claude to think of the workflows in the skill as a template instead of a script that needs to be run verbatim.

<!-- /bilingual:section -->

![把工作流脚本和 SKILL.md 一起放进技能目录 / A workflow script packaged next to SKILL.md in a skill directory](/halo-notes/articles/assets/x-2061907337154367865/fig10-skill-package.jpg)

## 一个全新的世界 / A whole new world

<!-- bilingual:section -->

<!-- lang:zh -->

工作流是一种扩展 Claude Code 的新方式。我希望你把它当作一个起点——怎么用得最好，还有很多东西等着被发现。发现了什么，欢迎告诉我们。

Thariq Shihipar 与 Sid Bidasaria（@sidbid）是 Anthropic 的技术人员，负责 Claude Code 相关工作。

<!-- lang:en -->

Workflows are a helpful new way to extend Claude Code. I encourage you to think of this as a starting point, there's still much to discover in how to use them best. Let us know what you find.

Thariq Shihipar and Sid Bidasaria (@sidbid) are members of technical staff at Anthropic, working on Claude Code.

<!-- /bilingual:section -->
