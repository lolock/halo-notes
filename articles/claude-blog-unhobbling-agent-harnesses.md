# 解开 Agent 套具的束缚 / Unhobbling Agent Harnesses

- 原始链接：https://claude.dev/blog/unhobbling-agent-harnesses/
- 作者：Lance Martin / Claude Blog
- 发布时间：2026-12-08

---

<!-- bilingual:section -->

<!-- lang:zh -->

智能体 harness 需要在*增加结构*与*不挡 Claude 的路*之间取得平衡。

harness 工程往往涉及*增加结构*，比如用指令性规定来弥补模型能力的不足、修复已观察到的智能体故障。但随着 Claude 能力不断增强，*不挡 Claude 的路*——移除那些不再有帮助的结构——变得愈发重要（图 1）。

本文将识别几种会拖累前沿模型的 harness 反模式。我们还在 [claude-api skill](https://github.com/anthropics/skills/tree/main/skills/claude-api) 中分享了两个命令：[harness-audit 和 prompt-audit](#applying-this-guidance)，帮助你发现并修复这些问题。

<!-- lang:en -->

Agent harnesses need to balance *adding structure* with *getting out of Claude’s way*.

Harness engineering often involves *adding structure*, such as prescriptive instructions, to patch model limitations or fix observed agent failures. But, as Claude gets more capable, it’s important to *get out of Claude’s way* by removing structure that is no longer helpful (Figure 1).

This article identifies several harness anti-patterns that hobble frontier models. We also share two commands, [harness-audit and prompt-audit](#applying-this-guidance), in the [claude-api skill](https://github.com/anthropics/skills/tree/main/skills/claude-api) to help you find and fix them.

<!-- /bilingual:section -->

![图 1 — 框架结构的“恰到好处”区间随模型而变：对旧模型刚刚好的同一框架，对新模型已变成过度约束 / FIG 1 — The goldilocks zone of harness structure shifts from model to model: the same harness that is just right for an earlier model becomes over-constraining for a newer one](/halo-notes/articles/assets/claude-blog-unhobbling-agent-harnesses/fig1.png)

## 修补 Claude 已不再存在的缺口 / PATCHING A GAP THAT CLAUDE NO LONGER HAS

<!-- bilingual:section -->

<!-- lang:zh -->

Claude 在检查自身工作和处理长程任务方面变得更出色了，这让昨天的最佳实践变成了今天的反模式。下面这些补丁如今往往只增加成本，却带不来任何性能提升。

<!-- lang:en -->

Claude has gotten better at checking its work and longer-horizon tasks, which has turned yesterday’s best practices into today’s anti-patterns. The patches below now often add cost without adding any performance gains.

<!-- /bilingual:section -->

### 验证仪式 / Verification rituals

<!-- bilingual:section -->

<!-- lang:zh -->

早期的 Claude 模型[不检查就直接宣称工作已完成](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)。为解决这个问题，harness 增加了结构，以"double-check your work"这类指令性规定的形式打补丁。

从 Opus 5 发布开始，更先进的模型已经会主动检查自己的工作，无需提示。我们如今在文档中建议[移除这类验证仪式指令](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5#task-scope-and-over-verification)。

为了演示其负面影响，我们在一个玩具级的客服工单基准测试中使用了一种验证仪式。当我们注入一条仪式指令、要求 Claude Opus 5.5 在任何退款或升级处理后再次查询订单时，成本上升了约 23%——全因不必要的查询——而性能毫无提升（图 2）。

<!-- lang:en -->

Earlier Claude models [would call work completed without checking it](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents). To address this, harnesses added structure in the form of prescriptive instructions like “double-check your work.”

More advanced models, starting with the Opus 5 release, began to check their own work without being asked. We now recommend in our documentation to [remove these types of verification ritual instructions](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5#task-scope-and-over-verification).

To demonstrate the negative effects, we used a verification ritual on a toy support-desk benchmark. When we injected a ritual telling Claude Opus 5.5 to look an order up again after any refund or escalation, we saw cost increase ~23% due to unnecessary lookups without any gain in performance (Figure 2).

<!-- /bilingual:section -->

![图 2 — 在客服工单基准上，要求代理在任何退款或升级后重新查询订单的核对仪式使每单平均成本从 1.59¢ 升至 1.95¢，增加约 23% / FIG 2 — On a support-desk benchmark, a verification ritual telling the agent to look the order up again after any refund or escalation raised average cost per ticket from 1.59¢ to 1.95¢, about +23%](/halo-notes/articles/assets/claude-blog-unhobbling-agent-harnesses/fig2.png)

### 冗余的审查步骤 / Redundant review steps

<!-- bilingual:section -->

<!-- lang:zh -->

早期的 Claude 模型在长程任务上可靠性较差。可以通过 harness 增加结构来缓解，比如提示 Claude 审查*中间*操作或工作阶段，以引导其下一步决策。例如，在用 Claude Opus 4.5 构建游戏制作工具时，[我们添加了一个评估者智能体](https://www.anthropic.com/engineering/harness-design-long-running-apps)，在每个构建阶段之后测试应用。

到了 Claude Opus 4.6，我们把这个评估者从中间构建阶段挪到了对最终应用的一次性完工检查上。现在你可以使用 harness 功能来完成这些最终完工检查，例如 Claude Code 中的 [`/goal`](https://code.claude.com/docs/en/goal) 和 Claude Managed Agents（beta）中的[动态工作流](https://platform.claude.com/docs/en/managed-agents/workflow-runs)。

在我们的客服工单基准测试上，一个检查每次工具调用的审查者使每张工单的成本上升了约 89%，而准确率并未提高（图 3）。

<!-- lang:en -->

Earlier Claude models were less reliable at long-horizon tasks. This could be mitigated with harnesses that added structure such as prompting Claude to review *intermediate* actions or work stages to steer its next decision. For example, when building a game maker with Claude Opus 4.5, [we added an evaluator agent](https://www.anthropic.com/engineering/harness-design-long-running-apps) to test the app after each build stage.

With Claude Opus 4.6, we moved this evaluator from the intermediate build stages to a single work completion check of the final application. Now you can use harness features, such as [`/goal`](https://code.claude.com/docs/en/goal) in Claude Code and [dynamic workflows](https://platform.claude.com/docs/en/managed-agents/workflow-runs) in Claude Managed Agents (beta), to do those final completion checks.

On our support-desk benchmark, a reviewer that checks every tool call raised cost per ticket by ~89% and didn’t improve accuracy (Figure 3).

<!-- /bilingual:section -->

![图 3 — 在客服工单基准上，让一个审查模型检查每一次工具调用使每单平均成本从 1.81¢ 升至 3.42¢，比基线框架高约 89% / FIG 3 — On our support-desk benchmark, a reviewer model checking every tool call raised average cost per ticket from 1.81¢ to 3.42¢, about +89% over the baseline harness](/halo-notes/articles/assets/claude-blog-unhobbling-agent-harnesses/fig3.png)

### 推理脚手架 / Reasoning scaffolds

<!-- bilingual:section -->

<!-- lang:zh -->

在内置思考能力出现之前，Claude 只能在可见输出中进行推理。harness 于是增加结构，告诉 Claude 把思考说出来，或在特定的 `<brainstorm>` 标签中进行头脑风暴。后来，harness 还可以使用专门的["think" 工具](https://www.anthropic.com/engineering/claude-think-tool)，在工具调用之间启用思考。

从 Claude 4 系列模型开始，[交错思考](https://platform.claude.com/docs/en/build-with-claude/extended-thinking)让 Claude 能够在工具调用之间原生地进行推理，专门的 think 工具在大多数情况下不再必要。而在 [Opus 5.5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5) 上，要求 Claude 写出推理过程的指令甚至可能导致请求被拒绝。

<!-- lang:en -->

Before built-in thinking, Claude could only reason in its visible output. Harnesses added structure that told Claude to think out loud or brainstorm in specific `<brainstorm>` tags. Later, harnesses also could use dedicated [“think” tools](https://www.anthropic.com/engineering/claude-think-tool) to enable thinking between tool calls.

Starting with Claude 4 models, [interleaved thinking](https://platform.claude.com/docs/en/build-with-claude/extended-thinking) let Claude reason between tool calls natively, and dedicated think tools became unnecessary in most cases. With [Opus 5.5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5), instructions that ask Claude to write out its reasoning may even cause a request to be declined.

<!-- /bilingual:section -->

## 告诉 Claude 如何解决问题 / TELLING CLAUDE HOW TO SOLVE PROBLEMS

<!-- bilingual:section -->

<!-- lang:zh -->

结构可以规定 Claude 解决问题的方式，但如今 Claude 往往能够自行找到更好的解决方案（图 4）。

<!-- lang:en -->

Structure can prescribe how Claude solves a problem, but now Claude can often find a better solution on its own (Figure 4).

<!-- /bilingual:section -->

![图 4 — 框架可以通过规定固定的解题步骤来约束 Claude：五个步骤必须按顺序执行，而 Claude 自己本可以走更短的路径 / FIG 4 — Harnesses can constrain Claude by specifying a particular way to solve problems: five fixed steps run in order, where Claude's own path would have been shorter](/halo-notes/articles/assets/claude-blog-unhobbling-agent-harnesses/fig4.png)

### 固定流程引导 / Fixed process guidance

<!-- bilingual:section -->

<!-- lang:zh -->

早期的 Claude 模型往往需要关于如何完成任务的引导。Harness 通过代码来添加这种结构，例如采用固定步骤顺序的[工作流](https://www.anthropic.com/research/building-effective-agents)，或者采用规则的形式。在我们的游戏制作器（game maker）中，Claude Opus 4.5 需要[将长时间构建拆分为多个冲刺（sprint）](https://www.anthropic.com/engineering/harness-design-long-running-apps)才能保持连贯性，而 Claude Code 则使用规则来防止诸如删除文件之类的错误。

对于 Claude Opus 5 和 Claude Fable 5 这类模型，Claude Code 移除了其[超过 80% 的系统提示词](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/)，其中包括许多固定规则，而在编程评测中没有出现可测量的损失。这一改变将判断力从提示词转移到了 Claude 本身。

例如，旧的 Claude Code 系统提示词要求 Claude 默认避免写注释。这条规则是预先决定的，因此对于拥有详细文档字符串的代码库来说可能是错误的。取而代之的提示词告诉 Claude 去匹配周围代码的"注释密度、命名和惯用法"，于是 Claude 会根据代码库的上下文自行做决定。

我们对[费马大定理](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/)（FLT）的形式化工作也显示出类似的转变。在我们的[第一次形式化尝试](https://www.anthropic.com/research/formalizing-fermats-last-theorem)中，智能体在几次早期尝试中跟丢了项目进度。我们通过切换到 Prove2Me 平台来添加结构——该平台组织了智能体拆分和追踪工作的方式。随后，一个与 Claude Fable 5.1 大致相当的内部研究模型完成了证明。在[后来的一次运行](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/)中，我们用通用工具（如 git 和 SQL 数据库）取代了 Prove2Me。Fable 5.2 的一个早期版本自行选择了如何协调团队（图 5）。从先前证明的部分成果起步，团队完成得更快，且只使用了三分之一的输出 token。

<!-- lang:en -->

Earlier Claude models often needed guidance on how to do a task. Harnesses added this structure in code, such as a [workflow](https://www.anthropic.com/research/building-effective-agents) with a fixed order of steps, or as rules. In our game maker, Claude Opus 4.5 needed [long builds split into sprints](https://www.anthropic.com/engineering/harness-design-long-running-apps) to stay coherent, and Claude Code used rules to prevent mistakes such as deleting files.

For models like Claude Opus 5 and Claude Fable 5, Claude Code removed [over 80% of its system prompt](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/), including many fixed rules, with no measurable loss on coding evaluations. The change moved judgment from the prompt to Claude.

For example, the old Claude Code system prompt told Claude to avoid comments by default. That rule was decided in advance, so it could be wrong for a codebase with detailed docstrings. The prompt that replaced it told Claude to match the surrounding code’s “comment density, naming, and idiom,” so Claude decided based on the codebase context.

Our formalizations of [Fermat’s Last Theorem](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/) (FLT) show a similar shift. In our [first formalization](https://www.anthropic.com/research/formalizing-fermats-last-theorem), agents lost track of the project in several early attempts. We added structure by switching to Prove2Me, a platform that organized how agents split and tracked the work. An internal research model roughly comparable to Claude Fable 5.1 then completed the proof. In a [later run](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/), we replaced Prove2Me with general tools, like git and a SQL database. An early version of Fable 5.2 chose how to coordinate the team (Figure 5). Starting with parts of the earlier proof, the team finished faster and used one-third of the output tokens.

<!-- /bilingual:section -->

![图 5 — 在 FLT 形式化项目中，我们给了 Claude 一个数据库但没有告诉它如何使用；领衔代理建立了六张表，1,000 个代理的团队向其写入 36,612 次（红）并读取 311,734 次（绿） / FIG 5 — For the formalization of FLT, we gave Claude a database but did not tell it how to use it; the lead agent set up six tables that the 1,000-agent team wrote to 36,612 times (red) and read from 311,734 times (green)](/halo-notes/articles/assets/claude-blog-unhobbling-agent-harnesses/fig5.png)

### 窄化工具 / Narrow tools

<!-- bilingual:section -->

<!-- lang:zh -->

工具通过决定 Claude 可以采取哪些行动，塑造它解决问题的方式。窄化工具可以帮助能力较弱的模型，因为它让某个特定操作容易被发现和使用。例如，消息传递工具为智能体提供了一条清晰的沟通途径。

但随着 Claude 能力增强，窄化工具可能变成天花板，因为其作者预先决定了它能做什么。能力更强的模型可以更好地利用通用工具——这类工具通常将 Claude 熟知的简单接口与广泛的用途结合在一起。

在我们的 [FLT](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/) 工作中，我们给智能体提供了一个共享的 SQL 数据库，而不是消息传递工具。Claude 创建了用于公告、任务分配、笔记、子任务和已完成工作的数据库表（图 5）。

<!-- lang:en -->

Tools shape how Claude solves a problem by determining which actions it can take. Narrow tools can help less capable models by making a specific action easy to find and use. For example, a messaging tool gives agents a clear way to communicate.

But as Claude gets more capable, a narrow tool can become a ceiling because its author decides in advance what it can do. More capable models can make better use of general tools, which often pair a simple interface Claude understands well with a wide range of uses.

In our [FLT](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/) work, we gave agents a shared SQL database instead of a messaging tool. Claude created database tables for announcements, assignments, notes, subtasks, and finished work (Figure 5).

<!-- /bilingual:section -->

### 校准失当的子智能体 / Mis-calibrated sub-agents

<!-- bilingual:section -->

<!-- lang:zh -->

Harness 还可以通过划分工作来塑造 Claude 解决问题的方式。对于早期模型，harness 有时会添加这样的结构：将上下文拆分到预先定义的子智能体角色中，并强制执行子智能体委派决策。

Claude 在上下文管理方面已经变得更好，并且[无需被告知就会委派给子智能体](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#subagent-orchestration)。在多个企业部署案例中，我们[发现](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop)：使用技能（skills）来管理其上下文的单个智能体，其表现往往超过一个预先定义的专家子智能体团队。

在我们的客服台基准测试中，要求 Claude 必须把事实调查交给专家智能体——而不是仅仅提供一个可用的专家——使每张工单的成本上升了约 55%。专家会运行自己的查询，而 Claude 往往还是会去查同一个订单（图 6）。

<!-- lang:en -->

Harnesses can also shape how Claude solves problems by dividing the work. With earlier models, harnesses sometimes added structure that split context across pre-defined sub-agent roles and enforced sub-agent delegation decisions.

Claude has gotten better at context management and [delegates to sub-agents without being told](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#subagent-orchestration). Across several enterprise deployments, we [found](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop) that a single agent using skills to manage its context often outperformed a pre-defined team of specialist sub-agents.

On our support-desk benchmark, requiring Claude to send fact-finding to a specialist, rather than just making one available, raised cost per ticket by ~55%. The specialist ran its own lookups, and Claude often looked up the same order anyway (Figure 6).

<!-- /bilingual:section -->

![图 6 — 在客服工单基准上，强制要求把事实核查委派给专家代理使每单平均成本从 1.63¢ 升至 2.52¢，比仅提供专家但不强制使用的同一框架高约 55% / FIG 6 — On our support-desk benchmark, a mandate to delegate fact-finding to a specialist raised average cost per ticket from 1.63¢ to 2.52¢, about +55% over the same harness with the specialist offered but not required](/halo-notes/articles/assets/claude-blog-unhobbling-agent-harnesses/fig6.png)

## 隐藏或扭曲资源信号 / HIDING OR DISTORTING RESOURCE SIGNALS

<!-- bilingual:section -->

<!-- lang:zh -->

在决定如何解决一个问题时，Claude 往往受益于知道自己有多少时间、可以花费多少、需要多努力。运行框架（harness）可能会隐藏或扭曲这些信号（图 7）。

<!-- lang:en -->

To decide how to solve a problem, Claude often benefits from knowing how much time it has, how much it can spend, and how hard to work. Harnesses can hide or distort these signals (Figure 7).

<!-- /bilingual:section -->

![图 7 — Claude 无法围绕看不见的限制做规划：隐藏的限额会直接截断工作，可见但过小的限额会让它提前收尾，只有可见且与工作量匹配的限额才能让它完成任务 / FIG 7 — Claude cannot plan around a limit it cannot see: a hidden limit cuts the work off, a visible limit that is too small makes it wrap up early, and only a visible limit sized to the work reaches done](/halo-notes/articles/assets/claude-blog-unhobbling-agent-harnesses/fig7.png)

### 过小的 token 预算 / Undersized token budgets

<!-- bilingual:section -->

<!-- lang:zh -->

运行框架可以增加限制 Claude 工作输出的结构，例如固定的 token 预算。token 的使用量因模型而异，为某个模型设定的预算对另一个模型来说可能太小。

例如，思考（thinking）会增加每次请求输出的 [token 数量](https://platform.claude.com/docs/en/models/opus-5-5/migration-guide)，在 Claude Opus 4.8 及更早的 Opus 模型中默认关闭。而在 Opus 5.5 中，它始终开启。

当预算相对于任务过小时，Claude 可能会在工作完成之前停止。在我们的客服台基准测试中，我们给 Claude 设定了 6,000 token 的预算来执行一个 12 张工单的班次，并向它显示倒计时。

没有什么机制强制这个限制，但随着倒计时接近尾声，Claude 停了下来，写下了没有任何人接手的交接笔记。它在每个班次最后五张工单中只解决了 41%，而 40,000 token 预算下这一数字是 100%（图 8）。

<!-- lang:en -->

Harnesses can add structure that limits Claude’s work output, such as a fixed token budget. Token use varies by model and a budget sized for one model may be too small for another.

For example, thinking, which can increase output [tokens per request](https://platform.claude.com/docs/en/models/opus-5-5/migration-guide), was off by default with Claude Opus 4.8 and earlier Opus models. With Opus 5.5, it’s always on.

When a budget is too small for the task, Claude may stop before the work is done. On our support-desk benchmark, we gave Claude a 6,000-token budget for a shift of 12 tickets and showed it a countdown.

Nothing enforced the limit, but as the countdown ran low, Claude stopped and wrote hand-off notes that nothing picked up. It resolved only 41% of the last five tickets in each shift, compared with 100% for a 40,000-token budget (Figure 8).

<!-- /bilingual:section -->

![图 8 — 在玩具客服基准上，12 张工单轮班只有 6,000 token 预算时，90 张晚班工单仅解决 37 张（41%），而同样倒计时从 40,000 token 开始时 90 张全部解决（100%） / FIG 8 — On our toy support-desk benchmark, a 6,000-token budget for a shift of 12 tickets left only 37 of 90 late-shift tickets resolved (41%), against 90 of 90 (100%) with the same countdown from 40,000 tokens](/halo-notes/articles/assets/claude-blog-unhobbling-agent-harnesses/fig8.png)

### 没有时间感 / No sense of time

<!-- bilingual:section -->

<!-- lang:zh -->

运行框架可以增加限制 Claude 工作时长的结构，例如超时。如果没有一个时钟来对照该限制显示已用时间，Claude 就可能错误判断自己已经工作了多久。它可能开始一项在超时前无法完成的工作，或者在仍有时间检查工作成果时提前停止。

当运行框架向 Opus 5.5 展示已用时间时，它对时间信号[反应非常灵敏](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5#time-signals-for-multi-agent-harnesses)。这对于管理子代理（sub-agents）很有用，因为 Claude 必须就如何使用分配给它的的时间做出决策。有了时间预算，Claude 可以调节工作节奏，让更多子代理并行工作以更快完成。

<!-- lang:en -->

Harnesses can add structure that limits how long Claude can work, such as a timeout. Without a clock that shows elapsed time against that limit, Claude can misjudge how long it has worked. It may start work it can’t finish before the timeout, or stop when it still has time to check its work.

Opus 5.5 is [highly responsive to elapsed time](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5#time-signals-for-multi-agent-harnesses) when a harness shows it. This is useful for managing sub-agents, where Claude has to make decisions about how to use its allotted time. With a time budget, Claude can pace its work and keep more sub-agents working in parallel to finish sooner.

<!-- /bilingual:section -->

### 助推词 / Boosters

<!-- bilingual:section -->

<!-- lang:zh -->

早期模型对指令的响应较弱。运行框架加入了从 Claude 身上激发更多努力的结构，包括诸如 IMPORTANT、MUST 或 CRITICAL 之类的指令助推词（boosters）。

Claude 此后对系统提示词的响应[变得更加灵敏](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#tool-usage)，你可以使用 [effort 参数](https://platform.claude.com/docs/en/build-with-claude/effort)来控制它做多少工作。助推词现在成了一种次级的、未经校准的努力信号。在我们的客服台基准测试中，"对每张工单格外小心"这一要求使 Claude 在退款工单上增加了对客户退款历史的检查，成本上升约 11%（图 9）。

<!-- lang:en -->

Earlier models were less responsive to instructions. Harnesses added structure to elicit effort from Claude, including instruction boosters like IMPORTANT, MUST, or CRITICAL.

Claude has since become [more responsive](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#tool-usage) to the system prompt, and you can use the [effort parameter](https://platform.claude.com/docs/en/build-with-claude/effort) to control how much work it does. Boosters are now a secondary, uncalibrated effort signal. In our support-desk benchmark, “be extra careful on every ticket” added a check of the customer’s refund history on refund tickets, raising cost about 11% (Figure 9).

<!-- /bilingual:section -->

![图 9 — 在客服工单基准上，要求代理对每张工单格外小心的强化提示使每单平均成本从 1.59¢ 升至 1.77¢，增加约 11%，因为代理多做了一次退款历史查询 / FIG 9 — On our support-desk benchmark, a booster telling the agent to be extra careful on every ticket raised average cost per ticket from 1.59¢ to 1.77¢, about +11%, as the agent added an extra refund-history check](/halo-notes/articles/assets/claude-blog-unhobbling-agent-harnesses/fig9.png)

## 增加和移除结构 / ADDING AND REMOVING STRUCTURE

### 总体指导原则 / Overall guidance

<!-- bilingual:section -->

<!-- lang:zh -->

以下是我们目前关于如何解决和避免这些反模式的指导原则。

<!-- lang:en -->

Here is our current guidance for how to resolve and avoid these anti-patterns.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

**验证**

- 针对明确的完成标准,对已完成的工作[运行检查](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)。
- 将具体的验证失败反馈给 Claude,并限制重试次数。
- 避免冗余的验证指令或中间质量审查步骤。

<!-- lang:en -->

**Verification**

- [Run checks](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/) on finished work against clear completion criteria.
- Send specific verification failures back to Claude, and limit retries.
- Avoid redundant verification instructions or intermediate quality review steps.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

**努力程度**

- 通过 [effort](https://platform.claude.com/docs/en/build-with-claude/effort) 控制 Claude 的工作强度。
- 避免使用强化词(IMPORTANT、MUST、CRITICAL)和脚本化推理。
- 如果工作成果显得肤浅,先尝试提高 effort,再考虑增加指令。

<!-- lang:en -->

**Effort**

- Control how hard Claude works with [effort](https://platform.claude.com/docs/en/build-with-claude/effort).
- Avoid boosters (IMPORTANT, MUST, CRITICAL) and scripted reasoning.
- If work looks shallow, try higher effort before adding instructions.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

**过程指导**

- 告诉 Claude 目标、[目标背后的原因](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#add-context-to-improve-performance),以及完成标准。
- 除非步骤的顺序或完整性确实重要,否则避免规定具体步骤。
- 移除过时的规则。
- 对于保留的规则,说明它们何时适用以及为什么。

<!-- lang:en -->

**Process guidance**

- Give Claude the goal, [the reasons behind it](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#add-context-to-improve-performance), and completion criteria.
- Avoid prescribing steps unless their order or completeness matters.
- Remove outdated rules.
- For the rules you keep, say when they apply and why.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

**工具设计**

- 为 Claude 提供接口简单的通用工具(如 shell 或 SQL)。
- 避免功能重叠、用途单一的工具。
- 保留那些强制执行某种边界、或经测试证明有用的窄用途工具。

<!-- lang:en -->

**Tool design**

- Give Claude general tools with simple interfaces (e.g., shell or SQL).
- Avoid overlapping, single-purpose tools.
- Keep narrow tools that enforce a boundary or that testing shows are useful.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

**多智能体**

- 告诉 Claude [何时值得进行子代理委派](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5#controlling-subagent-spawning)。
- 避免强制性委派。
- 让 Claude [按各部分所需的上下文来划分工作](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop)。
- 避免固定的子代理角色(例如照搬你的组织架构图的角色)。

<!-- lang:en -->

**Multi-agent**

- Tell Claude [when sub-agent delegation is worthwhile](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5#controlling-subagent-spawning).
- Avoid mandatory delegation.
- Let Claude [divide work by the context each part needs](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop).
- Avoid fixed sub-agent roles (e.g., roles that mirror your org chart).

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

**资源信号与持久性**

- 向 Claude 展示它应当围绕其规划的真实时间和 token 限制。
- 说明是应快速完成,还是充分利用可用资源。
- 如果 Claude [过早停止](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2),指明要避免的停止类型,但保留必要的审批。
- 避免对任务而言过小的资源限制,但保留硬性上限作为兜底。

<!-- lang:en -->

**Resource signals and persistence**

- Show Claude the real time and token limits it should plan around.
- Say whether to finish quickly or use the resources available.
- If Claude [stops early](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2), name the kinds of stops to avoid, but keep required approvals.
- Avoid resource limits that are too small for the task, but keep hard limits as backstops.

<!-- /bilingual:section -->

### 应用这些指导原则 / Applying this guidance

<!-- bilingual:section -->

<!-- lang:zh -->

我们还将这些指导原则收录在一个可以在 Claude Code 中运行的[技能](https://github.com/anthropics/skills/tree/main/skills/claude-api)中。要审计你的 Claude Code 指令,如 `CLAUDE.md` 和技能,请先在终端中更新,然后在会话中运行:

<!-- lang:en -->

We also capture this guidance in a [skill](https://github.com/anthropics/skills/tree/main/skills/claude-api) that can be run in Claude Code. To audit your Claude Code instructions, such as `CLAUDE.md` and skills, update in your terminal, run this in a session:

<!-- /bilingual:section -->

```shell
$ claude update
$ claude
> /doctor prompt-audit
```

<!-- bilingual:section -->

<!-- lang:zh -->

对于构建在 [Claude Platform](https://platform.claude.com/) 之上的自定义 harness,在你的代理工作目录中运行以下命令,以检查提示词、工具描述或技能:

<!-- lang:en -->

For custom harnesses built on [Claude Platform](https://platform.claude.com/), run the following commands in your agent's working directory to check prompts, tool descriptions, or skills:

<!-- /bilingual:section -->

```shell
$ claude update
$ claude
> /claude-api prompt-audit
```

<!-- bilingual:section -->

<!-- lang:zh -->

你还可以检查 harness 代码本身是否存在反模式:

<!-- lang:en -->

You can also check the harness code itself for anti-patterns:

<!-- /bilingual:section -->

```shell
> /claude-api harness-audit
```

<!-- bilingual:section -->

<!-- lang:zh -->

我们在客服工单基准测试中一次植入一个反模式,共植入了八个,并对每个运行相应的审计。平均而言,审计命令将每张工单的成本降低了约 23%(图 10)。这些模式是我们自己植入的,因此请将此结果视为示意性的。

<!-- lang:en -->

We planted eight anti-patterns in our support-desk benchmark one at a time and ran the matching audit on each. On average, the audit commands reduced cost per ticket by about 23% (Figure 10). We planted these patterns ourselves, so treat this as illustrative.

<!-- /bilingual:section -->

![图 10 — 在客服工单基准上，审计使每单成本从 2.23¢ 降至 1.72¢（约 -23%），准确率从 99.1% 升至 99.9%，提高约 0.8 个百分点 / FIG 10 — On our support-desk benchmark, the audits cut cost per ticket from 2.23¢ to 1.72¢ (about -23%) while accuracy rose from 99.1% to 99.9%, around +0.8 points](/halo-notes/articles/assets/claude-blog-unhobbling-agent-harnesses/fig10.png)

<!-- bilingual:section -->

<!-- lang:zh -->

我们发现这些指导原则总体上有用,但它们未必适用于每一个 harness。要衡量它们对你的 harness 的影响,请在应用审计建议的更改前后分别运行评估,并比较得分和成本。要发现你的 harness 中超出本文指导范围的问题,让 Claude 自己告诉你。

<!-- lang:en -->

We've found these guidelines to be generally useful, but they may not apply to every harness. To measure the effect on your own harness, run evals before and after applying the audits' suggested changes, and compare score and cost. To find problems with your harness outside the scope of the guidance here, let Claude tell you.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

在无人值守的运行中,给 Claude 一个用于报告其任务或环境问题的工具,例如文件缺失、凭据失效、或工具无报错地失败。这些报告可以揭示你可能遗漏的 harness 问题——那些没有报告就难以察觉的问题。`/claude-api harness-audit` 会建议为没有该工具的无人值守 harness 添加它。如果你的项目保留这些报告,审计会将它们用作证据。

<!-- lang:en -->

In unattended runs, give Claude a tool to report problems with its task or environment, such as a missing file, a credential that doesn't work, or a tool that fails without an error. These reports can reveal harness problems you might otherwise miss. `/claude-api harness-audit` suggests adding this tool to unattended harnesses that don't have one. If your project keeps the reports, the audit uses them as evidence.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

随着时间推移,随着 Claude 能力的提升,这些指导原则以及 harness 结构的"金发姑娘"区间也会发生变化。这些命令会持续更新,以反映我们最好的、最新的指导,因此你可以继续使用这些命令,让你的提示词和 harness 与 Claude 的能力保持匹配。

<!-- lang:en -->

Over time, this guidance and the "goldilocks" zone of harness structure change as Claude gets more capable. These commands are updated to capture our best, current guidance, so you can continue to use these commands to calibrate your prompts and harnesses to Claude's capabilities.

<!-- /bilingual:section -->
