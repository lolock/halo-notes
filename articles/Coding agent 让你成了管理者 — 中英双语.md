# Coding agent 让你成了管理者 / Your coding agents made you a manager

- 原始链接：https://x.com/addyosmani/status/2119332146485891501
- 作者：Addy Osmani（[@addyosmani](https://x.com/addyosmani)）
- 发布时间：2026-11-08
- X Article：https://x.com/i/article/2118901185377964033

![封面：Addy Osmani 长文「Your coding agents made you a manager」](/halo-notes/articles/assets/x-2119332146485891501/cover.jpg)

---

<!-- bilingual:section -->

<!-- lang:zh -->

管理 agent 所需的技能，与管理一个团队所需的技能几乎相同，而且你并不需要成为一名经理才能掌握它们。

如果你整天都在与 coding agent 打交道，那么你已经在做管理工作了。你在不断地挑选任务、编写指令、委派工作、跟进进度、评估结果，并决定哪些可以交付。那些最能发挥 agent 价值的工程师，不一定是最擅长提示词工程的人，而是那些学会了如何管理的人——不管是有意还是无意。

这可能是个不受欢迎的说法。我所敬佩的许多工程师选择走个人贡献者（IC）的职业道路，正是因为他们想贴近实际工作。他们见过朋友当上经理后，整个人消失在密密麻麻的日程表里。但我并不是要你成为那样的经理。我在一种特定的意义上使用「管理」这个词：通过成就他人的工作来产出好的结果。当然，我也绝不是在说 agent 可以取代经理或同事。

你对糟糕经理的每一条抱怨，都是一份用于与 agent 交互的 bug 报告。想想工作交接吧。如果你经历过糟糕的交接，你可能遇到过这种情况：需求感觉很模糊、缺少上下文，或者预期一直在变来变去。对 IC 来说好消息是：既然你多年来一直是交接的接收方，你很可能知道一次好的交接长什么样。

我之前写过，你的 coding agent 需要一位经理；也写过委派背后的隐性风险——认知投降（cognitive surrender）。本文将优秀工程经理的实践，与我们在使用和打造 Claude Code 过程中学到的东西相对照。各节大致按影响力排序，杠杆最高的习惯排在最前面。

<!-- lang:en -->

The skills for managing agents are pretty much the skills for managing a team, and you don't need to be a manager to learn them.

If you're spending all day with a coding agent, you are managing. You're repeatedly selecting tasks, writing instructions, delegating, following up, evaluating results, and deciding what ships. The engineers who get the most out of agents aren't necessarily the ones who are best at prompt engineering. They're the ones who learned how to manage, intentionally or otherwise.

This might be an unwelcome idea. Many of the engineers I admire took an individual contributor (IC) career path because they want to stay close to the work. They've seen friends become managers and disappear into their calendars. But I'm not telling you to become a manager like that. I'm using "management" in a specific sense: producing good outcomes by enabling others' work. And I'm certainly not saying agents are a substitute for managers or colleagues.

Every gripe you have about bad managers is a bug report for interacting with agents. Think about handoffs. If you’ve experienced a bad one you may have got an ask that felt vague, lacked context or just had expectations shift a lot. The good news for ICs is that since you’ve been on the receiving end of handoffs for years, you might know what a good one looks like.

I've written before that your coding agents need a manager. I've also written about the quiet risk of delegation, cognitive surrender. This piece compares good engineering managers' practices with what we've learned from using and creating Claude Code. The sections are roughly ordered by impact, so that the most high-leverage habit comes first.

<!-- /bilingual:section -->

## 给它一个检验工作成果的方法 / Give it a way to check its work

<!-- bilingual:section -->

<!-- lang:zh -->

**最佳实践：** 为 agent 提供一种验证其工作的机制，比如测试套件、构建或截图，并让它把结果展示给你作为证据。

**反模式：** 把「看起来做完了」当作确认。这会逼着你亲自做所有验证工作，让你自己变成 agent 的测试套件。

如果你问一位经验丰富的经理：如何在不逐行阅读所有产出的情况下，确信团队在做高质量的工作？他们会谈到护栏（guardrails）：CI、代码评审、仪表盘、值班机制等等。不搭建护栏的新手经理最终只能事事亲自验证，不出一个季度，他们自己就成了瓶颈。agent 也是一样。正如 Claude Code 最佳实践指南所解释的，agent 会在工作「看起来做完了」时停下来。如果没有验证机制，「看起来做完了」就是 agent 唯一的验证手段。提供验证机制之后，agent 就能自己完成工作、运行验证、看到失败，并自行修正。对于 UI 改动，这可能意味着真的在浏览器里打开页面，反复迭代直到它既能用又好看。

验证机制几乎可以是任何东西，只要它能给出明确的通过/失败结果。测试、构建的退出码、linter、diff 脚本、截图都可以。该指南指出：运行这些验证的命令，是你的 CLAUDE.md 中最有价值的一行——CLAUDE.md 是 agent 每次开启会话时都会读取的指令文件。有了验证机制之后，可以通过以下几种方式把它融入你的工作流：

- 直接要求。「完成后运行 auth 测试，并一直改到全部通过为止。」

- 设定目标。使用 /goal，会有一个独立的模型在每轮之后检查条件是否满足，这在执行长时间的后台任务时最有用。

- 强制执行。Stop hook 可以阻止这一轮结束，直到类型检查通过为止。

- 让它接受评审。/code-review 会把 diff 发给一个全新的 subagent（它没有看过你的对话）进行评审——就像作者不能批准自己的 PR 一样。

你甚至可以控制评审的范围。如果你让它找问题，它总能找出点什么；但如果你让它只找正确性问题、忽略风格问题，它也会照做。优秀的经理也是这样学会如何征求反馈的。Claude Code 工具箱里的大部分功能，本质上都是为了收紧这个循环：skill、hook、subagent 和 MCP 的存在，都是为了弥合「完成工作」与「验证工作」之间的鸿沟，好让你的注意力只花在 agent 无法自行验证的事情上。这正是经验丰富的工程经理在做的事。

<!-- lang:en -->

Best practice: Provide the agent with a mechanism to validate its work, like a test suite, build, or screenshot, and have it show you the results as proof.

Anti-pattern: Taking "looks done" as confirmation. This forces you to do all the validation, becoming the agent's test suite.

Ask an experienced manager how they can be confident their team is producing good work without reading everything, and they'll talk about guardrails. CI, code review, dashboards, on-call, etc. Inexperienced managers who don't build guardrails end up validating everything themselves, and within a quarter they're the bottleneck. The same is true for agents. As the Claude Code best-practices guide explains, agents stop when the work looks done. If there's no validation, "looks done" is the only validation the agent has. Providing a mechanism to validate the work allows the agent to do the work, run the validator, see the failure, and correct it on its own. For a UI change, this can mean actually opening the page in a browser and iterating until it works and looks good.

The validation mechanism can be almost anything, as long as it's something that yields a definitive pass/fail result. Think tests, build exit codes, linters, diff scripts, and screenshots. The guide notes that the command that runs these validations is the single most useful line you can have in your CLAUDE.md, the instructions file the agent starts each session with. Once you have the validation mechanism, here are some ways you can bring it into your workflow:

- Ask. "Run the auth tests after, and continue until they pass."

- Set a goal. With /goal, a separate model runs a condition check after every turn, which is most useful when doing long background work.

- Enforce. A Stop hook can prevent the turn from completing until the typecheck passes.

- Have it reviewed. /code-review sends the diff to a new subagent (which didn't see your conversation) for review, like how authors don't approve their own PRs.

You can even control the scope of the review. If you ask it to find problems, it will always find something. But if you ask it to find correctness issues and ignore style, it will do that. This is how good managers learn to ask for feedback, as well. Most of the functionality in the Claude Code toolkit is all about tightening this loop. Skills, hooks, subagents, and MCP all exist to bridge the gap between doing the work and validating the work, so your focus is only on the things the agent couldn't validate. This is what experienced engineering managers do.

<!-- /bilingual:section -->

## 提供清晰的上下文 / Set clear context

<!-- bilingual:section -->

<!-- lang:zh -->

**最佳实践：** 清晰概括出 agent 无法通过查看仓库得知的信息，包括：任务的目标及其重要性、约束条件、范围之外的事项，以及成功的标准。

**反模式：** 只丢过去一行任务描述，而真正的期望只存在于你自己的脑子里；或者在任务简报里塞进一堆 agent 读代码就能发现的东西。

高效的经理会清晰地描述期望的结果、约束和目标。他们会讲清楚这项工作应该达成什么，但会把「怎么做」的自由留给做事的人。在军队里，这叫「指挥官意图」（commander's intent）；在 Netflix，这叫「给上下文，而不是控制」。

与 agent 协作的难点在于：你很难知道它缺少哪些上下文。coding agent 在每个任务上做的第一件事，就是读你的代码。目前的模型非常擅长领会你的目录结构、惯例和测试配置，速度远比你口述一遍快得多。

所以在你落笔之前，先想想哪些事情 agent 自己能弄明白。如果它能在你的代码里读到，而且它确实会去读，那你就什么都不用说。把你的笔墨留给仓库里不存在的信息——比如某次会议的决定、某人的内部部署流程、为什么这个任务重要，以及这一次的「完成」到底意味着什么。

举一个模糊任务的例子：「让 dashboard 更快」，我们来把它改写成一段 prompt。下面的数字仅为示例。

<!-- lang:en -->

Best practice: Provide a clear summary of what the agent can't know by inspecting the repo, including: the task's objective and why it's important, constraints, out-of-scope items, and success criteria.

Anti-pattern: Passing a one-line task, while the real expectations live in your head, or padding the brief with things the agent would discover by reading the code.

Effective managers provide clear descriptions of the desired outcome, constraints, and objectives. They articulate what the work should accomplish, but give the person doing the work the freedom to figure out how to do it. In the military, they call it commander's intent. At Netflix, they call it "context, not control."

The challenge of working with agents is that it's hard to know what context the agent is missing. The first thing a coding agent does on every task is read your code. Current models are fantastic at picking up on your folder structure, conventions, and test set-up much faster than you could describe them.

Before you write anything down, think about what the agent can figure out on its own. If the agent can read it in your code, and it would actually go read it, you don't need to say anything. Spend your words on the parts that are not in the repo - e.g. a meeting decision, someone's internal process for deploying, why this task is important, and what it means to be done this time.

Let's take the example of a vague task, "make the dashboard faster", and turn it into a prompt. The numbers here are just for example.

<!-- /bilingual:section -->

```text
Get p95 load time for the /team dashboard under 2s for orgs with 10k+ members.

Why: enterprise admins open it daily, and slow loads are their top support ticket.

Constraints: no schema changes; keep the API response shape.

Out of scope: UI changes; caching the whole page.
Check: run scripts/perf/team.sh and show before and after numbers.
```
<!-- bilingual:section -->

<!-- lang:zh -->

你不需要对每个任务都这么做。如果你在做探索性的工作，写一个泛泛的 prompt 完全没问题，边做边逐步细化就好。如果你还没准备好写 prompt，可以让 agent 反过来采访你，直到它能自己写出规格说明；把这份规格保存成文件，然后用它开启一个新的 agent 会话来进行构建。之后你还可以拿这份规格来核对验收。

你可能还需要给 agent 开放其他工具的访问权限，比如你的 issue 追踪器、错误监控仪表盘或团队聊天工具。对待 agent 的方式，应该和对待团队里新入职的员工一样。如果是它已经熟悉的 CLI 工具，比如 gh，你通常什么都不用告诉它。

<!-- lang:en -->

You don't need to do this for every task. If you're doing discovery work, it's totally fine to write a generic prompt. You'll just refine a little more as you go. If you're not ready to write a prompt, have the agent interview you until it could write the spec, save that spec to a file, and then start a new session with the agent to build from that. You can use that spec to review against later.

You might also need to give your agent access to other tools, like your issue tracker, error dashboard, or team chat. Treat your agent the same way you'd treat a new hire on your team. If it's a CLI tool it already knows about, like gh, you often won't need to tell it anything.

<!-- /bilingual:section -->


## 让每一次纠正都产生复利 / Make every correction compound

<!-- bilingual:section -->

<!-- lang:zh -->

**最佳实践：**当你对同一件事纠正超过一次，就把它写进团队的 CLAUDE.md，或者把它做成一个共享的 skill。随着时间推移，检查更新的模型是否已经减少了这些纠正的必要性。

**反模式：**每个会话都手动纠正同一件事，或者依赖只存在于你自己机器上的隐性知识。

真正最大化 CLAUDE.md 价值的团队，会不定期地更新它，把值得防范的错误教训写下来。有些团队甚至会在代码评审中提及 @claude，把反馈变成永久性的策略。CLAUDE.md 要保持简洁。适合写进去的内容类型包括：

- 如何验证某件事（确切的命令）

- 代码中容易误导人的区域

- 仓库中并不存在的决策

- 任何你已经纠正过两次的东西

这些都是书面信息复利效应的例子。人员流动、模型更替，它们依然长存。

<!-- lang:en -->

Best practice: When you correct the same thing more than once, document it in the team's CLAUDE.md or turn it into a shared skill. Over time, check if newer models reduce the need for these corrections.

Anti-pattern: Manually correcting the same thing every session or relying on tacit knowledge that only exists on your own machine.

Teams that maximize the value of CLAUDE.md update it semi often and write down lessons learned from mistakes worth preventing. Some teams even mention @claude in code reviews, turning feedback into a permanent policy. Keep CLAUDE.md concise. Here are the types of things that belong in it:

- How to verify something (exact commands)

- Misleading areas of the code

- Decisions that don't exist in the repo

- Anything you've corrected twice

These are all examples of the compounding nature of written information. It outlasts people changing teams and models getting replaced.

<!-- /bilingual:section -->

## 让它自行决策，只对不可退让之处强制执行 / Let it decide, and enforce only what can't bend

<!-- bilingual:section -->

<!-- lang:zh -->

**最佳实践：**默认让 agent 自行决策，只对少数必须永远发生或永远不得发生的事，才使用硬性强制手段（例如 hook、deny rules）。

**反模式：**你用全大写（ALL CAPS）写规则，为可选的偏好定义 hook，或者在新模型早已摆脱旧习之后，仍保留着为老模型养成的习惯。

Andy Grove 在《High Output Management》（《高产出管理》）中把这称为「任务相关成熟度」（task-relevant maturity）：监督的程度应当取决于一个人在这项具体任务上的既往表现，而不是他的总体能力。

一条给新任管理者的老话说的也是同一件事：给人们比你舒服的程度多一点的自由度，同时为他们兜底并追究责任。

Claude Code 把这一点显式化了：prompt、CLAUDE.md 和 skills 是请求，模型可以加以权衡并选择是否照做；hook、deny rules 和托管设置（managed settings）则是始终强制执行的要求。大多数情况下，你应该让 agent 来做判断。很多时候，面对真实代码的模型，比你预先定下的规则更有资格判断某条准则是否适用。强制手段要留给硬性要求，比如「永远不要编辑生成的客户端代码」或「始终运行 license-header 脚本」。特别值得一提的是，新的终端和 VS Code 会话默认以 auto 模式启动，有一个分类器会过滤掉不安全的行为，例如部署到生产环境或强推覆盖他人的工作。

这份指南的建议是双向的。如果你反复强调 CLAUDE.md 里的某一行，而 agent 仍然不照着做，那它就应该变成一个 hook。反过来，如果一个 hook 表达的只是偏好而非要求，那就应该删掉它，让 agent 自己拍板。这就像你的团队决定淘汰一个不再有用的流程。这也意味着，当你换上新模型时要做相应调整。指南里列了一份可以丢掉的习惯清单：全大写的指令、「think harder」（现在 effort 已经是一个设置了）、「别偷懒」。对当下的模型来说，这些做法往往导致规则过度强制、agent 过度劳累。在 agent 时代，过度流程就是新的微观管理。

<!-- lang:en -->

Best practice: Let the agent decide by default and only use hard enforcement (e.g. hooks, deny rules) for the few things that must always or never happen.

Anti-pattern: You write rules in ALL CAPS, define hooks for optional preferences, or keep habits from older models long after newer models outgrew them.

Andy Grove's High Output Management describes this as task-relevant maturity: the level of supervision should depend on a person's history of performance in that specific task, not their overall capability.

An old piece of advice for new managers says the same thing: give people a little more latitude than you're comfortable with while backing them up and holding them accountable.

Claude Code takes this and makes it explicit: prompts, CLAUDE.md, and skills are requests that the model can consider and choose to act on; hooks, deny rules, and managed settings are requirements that are always enforced. In most cases, you want the agent to make the call. There are often cases where the model, looking at real code, is better placed to judge if a guideline applies than a rule you set ahead of time. Use enforcement to set hard requirements such as "never edit the generated client" or "always run the license-header script." In particular, new terminal and VS Code sessions start in auto mode, with a classifier that will filter out unsafe behaviors like deploying to production or force pushing over someone's work.

The guide's advice has two sides. If you're putting more emphasis on a CLAUDE.md line and the agent still isn't picking it up, it should be a hook. If a hook is expressing a preference instead of a requirement, it should be removed in favor of letting the agent call the shots. It's like your team deciding to retire a process that is no longer useful. This also means adjusting when you have a new model. The guide keeps a list of habits you can stop: ALL CAPS directions, "think harder" (effort is a setting now), and "don't be lazy." With current models, these tend to lead to over-enforced rules and overwork. With agents, over-process is the new micromanagement.

<!-- /bilingual:section -->

## 构建之前，先定计划 / Plan before it builds

<!-- bilingual:section -->

<!-- lang:zh -->

**最佳实践：**在 agent 开始写代码之前，先约定好计划，审读其中隐藏的假设，并把任务拆分为互不重叠的并行工作。

**反模式：**让多个 agent 同时处理相互重叠的任务，然后花一下午解决合并冲突和重复的决策。

这里一个好的工作流是：先进入计划模式，反复迭代计划直到满意为止，然后再把编码工作委派出去。有了好的计划，模型往往一次就能全部构建完成。对于更大的任务，用第二个会话像一名 staff engineer（资深工程师）那样审阅计划；这相当于一次设计评审，而设计评审是发现错误方向成本最低的地方。审阅计划时，要关注隐藏的假设（放在一对一沟通里，这就相当于问一句："你对哪些地方没把握？"）。

任务拆解正在越来越多地被委派给 agent。Claude Code 的 /batch 可以把一个大型机械性变更拆成 5 到 30 个任务，展示计划，在各自的 worktree（仓库的独立检出副本）中执行，并为每个任务创建一个 PR。你不再需要亲自划分工作，只需检查各个切片是否重叠，并确保共享接口先落地。否则你可能会得到一种虚假的并行。五个 agent 处理相互重叠的任务不会带来五倍的产出，只会带来一个有五个作者的合并冲突。

<!-- lang:en -->

Best practice: Set an agreed-upon plan before the agent starts coding, read for underlying assumptions, and partition tasks into non-overlapping parallel work.

Anti-pattern: Allowing multiple agents to tackle overlapping tasks simultaneously, then spending the afternoon resolving merge conflicts and duplicated decisions.

A good workflow here is to first enter plan mode and iterate on your plan until you have the right one, then delegate the coding. With a good plan, the model can often build it all in a single pass. For larger tasks, use a second session to look through the plan as a staff engineer would; it's a design review, which is the cheapest place to catch a wrong turn. When reviewing the plan, look for underlying assumptions (in a 1:1 this would be asking, "What are you unsure about?").

Decomposition is increasingly being delegated to agents. /batch in Claude Code takes a big mechanical change and creates 5 to 30 tasks, displays the plan, executes them in separate worktrees (separate checkouts of the repo), and creates a PR for each one. You no longer need to divide up the work, just check the slices for overlap and make sure shared interfaces land first. Without this, you might get a false level of parallelism. Five agents taking on overlapping tasks won't lead to five times the output, it leads to one merge conflict with five authors.

<!-- /bilingual:section -->

## 及早引导，果断重来 / Steer early, reset fast

<!-- bilingual:section -->

<!-- lang:zh -->

**最佳实践：**盯住第一分钟并及时引导 agent。一旦发现它偏离方向，立刻纠正。如果两次纠正尝试都失败了，就开一个全新会话、写一份更好的提示词，从头再来。

**反模式：**在纠正 agent 上追加第三次、第四次尝试，而不是去纠正请求本身。

有经验的管理者知道：如果一个能干的人反复出错，问题可能出在更上游——指令、上下文或范围上。agent 版本的做法更加明确：一旦 agent 偏离方向，就按 Esc。如果两次纠正都失败了，清空会话，写一份更好的提示词，把你学到的教训写进去。第三次纠正尝试多半只是又添了一堆信息，模型还得反复重读、反复处理（包括那些失败的尝试）。

廉价的回滚也在改变游戏规则。/rewind 可以把代码和对话回滚到更早的时间点，让先尝试一个更激进的方案变成低风险操作。优秀的管理者对员工也是如此：如果撤销一个错误代价很低，就放手让他们尝试激进的方案。事后再开复盘会，如果适用，把修复经验提炼进 CLAUDE.md。

<!-- lang:en -->

Best practice: Watch the first minute and steer the agent. As soon as you see it go off course, correct. If you've already made two failed attempts to correct the agent, start anew with a fresh session and better prompt.

Anti-pattern: Adding a third or fourth attempt to correct the agent, instead of correcting the request.

An experienced manager knows that if a capable person has a miss multiple times, the problem might be upstream with the instructions, context or scope. The agent version is explicit: as soon as the agent goes off course, hit Esc. If you've already made two failed attempts to correct the agent, clear the session and write a better prompt, incorporating the lessons you learned. A third attempt to correct the agent is mostly just more information that the model has to keep re-reading and re-processing (including failed attempts).

Cheap rollback is also changing the game. /rewind rolls the code and conversation to an earlier point, making it low-risk to try a more ambitious approach first. Good managers do the same with employees: if undoing a mistake is cheap, let them try an ambitious approach. Then run the retro afterwards, and generalize the fix into CLAUDE.md if applicable.

<!-- /bilingual:section -->

## 委派任务，绝不委派判断 / Delegate the task, never the judgment

<!-- bilingual:section -->

<!-- lang:zh -->

**最佳实践：**活儿交给 agent 干，重要的事由你来定：产品决策、安全边界、什么能上线。对待每一个 diff 都要当作出了问题会被打电话叫醒的那种重视程度。

**反模式：**因为测试全绿、命名看起来合理就批准大型 diff。这不是代码评审，这是代码盖章。

没有哪位管理者能说"那是我的下属发的，不是我"。你运行的每一个 agent 也是同理。我自己就掉进过这个坑：我让 agent 研究与竞争对手的差距，并在本地写 PR 来弥合这些差距。我读了研究报告，粗略扫了一眼代码，差点就直接推送了——而那些改动给用户增加了复杂度，收益却微乎其微。我委派的是工作，却差点把决策也一并委派了出去。这个陷阱太容易掉进去了：600 行的 diff，命名看起来合理，测试全绿，批准。

这样分工是合理的：让 agent 做代码风格、lint、评审跟进、常见 bug 和单元测试；让人类负责安全边界、合规和产品决策。

协调工作也是同理。agent 可以跟踪交接进度，但在相互冲突的请求之间做取舍、推动人们真正做出承诺，仍然是人类的工作。

你不必身处每一次变更的内层循环。你真正需要掌控的是外层循环：约束是什么、产出你实际读多少、保留什么证据、哪些环节必须有人类签字确认。另外，让变更保持小步——因为评审的单元就是理解的单元。

<!-- lang:en -->

Best practice: The agent does the work, you decide the important things: product calls, security boundaries, what ships. Treat every diff like you're going to get paged for it.

Anti-pattern: Approving large diffs because the tests are green and the names look reasonable. This is not code review, this is code ratification.

No manager can say "my report shipped that, not me." The same is true for every agent you run. I've fallen into this trap myself. I told an agent to research gaps with competitors and write local PRs to close those gaps. I read the research, skimmed the code and almost went ahead and pushed changes that added complexity for users for little gain. I had delegated the work, and almost delegated the decision as well. It's an easy trap to fall into: it's a 600-line diff, the names look reasonable, the tests are green, approve.

It makes sense to split tasks this way: let agents do the style, linting, follow-ups to reviews, typical bugs and unit testing, but let humans handle security boundaries, compliance and product decisions.

Coordination works the same way. An agent can keep track of handoffs, but deciding between competing requests and getting people to actually commit is still a human job.

You don't need to be in the inner loop of every change. What you do need to own are the outer loops: what the constraints are, how much of the output you actually read, what evidence you keep, and what a human has to sign off on. And keep changes small, since the unit of review is the unit of comprehension.

<!-- /bilingual:section -->

## 设计不需要你在场的运行 / Design the run that doesn't need you

<!-- bilingual:section -->

<!-- lang:zh -->

**最佳实践：**部署自主任务之前，先定义好"完成"的标准、自我验证机制、边界、护栏和人工审批环节。

**反模式：**睡前启动一个长时间运行的任务，既没有"完成"的定义也没有停止条件，第二天醒来发现模型整夜都在一个错误的前提下工作。

跨级管理者（skip-level manager）管理的不是一线工程师的具体工作，而是目标、护栏、检查点和各团队负责人。AI agent 正沿着类似的轨迹演进：它们已经会把任务的某些部分委派给子 agent，可以按计划定时自主运行，或在 CI 失败、新 PR 提交后自动触发。前沿方向是能够自主启动、自我验证、只在需要决策时才请求人工介入的自治系统。

角色正从"控制会话"转向"设计你的循环"。设计一次无人值守的运行时，要问自己的五个问题，与一位优秀管理者把项目交给高级工程师、然后安心休假之前会问的问题完全相同：

- 它知道"完成"长什么样吗？（目标条件、规格文件，或者一个必须由它转绿的失败测试。）

- 它有自我验证机制吗？（测试套件、Stop hook，或评审环节。）

- 它的边界在哪里？（权限控制、沙箱、worktree，或它被允许推送的唯一分支。）

- 它的护栏是什么？（轮次上限或花费上限。）

- 它在哪里输出结果，由谁审批？（一个 PR 或总结，以及一切不可逆操作都需人工批准。）

指南里还有两个习惯，管理者会一眼认出这是好的做法：试点——先让批处理任务跑在三个文件上，迭代提示词，然后再跑剩下的；以及对任何新流程，在放心让它无人值守之前，先盯着前几轮运行。可以把它看作一段试用期。

<!-- lang:en -->

Best practice: Before deploying an autonomous task, define done, the self-verification, the boundaries, the guardrails, and the human approval.

Anti-pattern: Starting a long-running process before bed, without a definition of done or a stopping point, and waking up the next morning to find out that your model has been working overnight on a faulty premise.

Skip-level managers don't manage the work of individual engineers; they manage the work of goals, guardrails, checkpoints, and leads. AI agents are following a similar trajectory. They are already delegating parts of a task to sub-agents, and they can run autonomously on schedules, after CI failures or after new pull requests are opened. The frontier is self-governing systems that can autonomously start, self-verify, and only call for human intervention when decisions are needed.

The role shifts from controlling the session to designing your loops. The five questions to ask yourself when designing an unattended run are the same questions a good manager asks before giving a senior engineer a project and going on vacation:

- Does it know what done looks like? (Goal condition, spec file, or a failing test it has to turn green.)

- Does it have a self-verification mechanism? (Test suite, Stop hook, or review step.)

- What are its boundaries? (Permission controls, sandbox, worktree, or the one branch it's allowed to push to.)

- What are its guardrails? (Turn limit or spend limit.)

- Where does it produce output, and who approves it? (A PR or summary, and a human approval of any non-reversible actions.)

The guide has two more habits that managers will recognize as good practices: pilot, i.e., get a batch job to run on three files, iterate the prompt, then run the rest; and watch the first few runs of anything new before you trust it unattended. Think of it as a probation period.

<!-- /bilingual:section -->

## 扩展的是验证，不是注意力 / Scale verification, not attention

<!-- bilingual:section -->

<!-- lang:zh -->

**最佳实践：**扩大 agent 使用规模的速度，不要超过检查机制、目标和新上下文评审者接管"盯梢"工作的速度；除了吞吐量之外，还要衡量质量。

**反模式：**同时开着你无力认真评审的过多会话，并用"AI 写了多少代码"来衡量成功。

管理者很快就能摸清自己的管理幅度。直接下属超过一定数量后，每个人分到的管理者关注都会减少，质量也随之下降。agent 也是一样——我称之为"编排税"（orchestration tax）：超过最初几个 agent 之后，每新增一个 agent，需要你投入的注意力都比上一个更多。大多数时候我同时跑四五个后台 agent 和几个本地会话，而有些时候这已经是太多了。

管理大量会话的关键不在于高度专注，而在于把大部分监控工作委托给自评估、目标和新上下文的评审者，把注意力留给决策环节。用通知代替轮询、为后台任务提供集中视图也很有帮助。你无法靠"监控得更多"来扩大 agent 的规模，只能靠"需要监控得更少"。接下来，衡量系统本身，而不是活动量。有用的指标包括 PR 的周期时间、新人的上手时间，以及回滚或返工的频率。衡量"AI 所写代码的占比"不是一个有意义的目标，因为你追求的是质量与可靠性。格鲁夫的"用配对指标来衡量"法则在这里同样适用：如果你衡量合并的 PR 数量，那也要同时衡量回滚和返工。

<!-- lang:en -->

Best practice: Scale up the use of agents only as fast as checks, goals and fresh reviewers can take over the watching, and measure quality in addition to throughput.

Anti-pattern: Opening more sessions than you can review well, and measuring success by how much code the AI wrote.

Managers learn their span of control pretty quickly. Past a certain number of direct reports, everyone gets less of the manager and the quality goes down. The same is true for agents. It's what I call the orchestration tax: Past the first few agents, each additional agent requires more of your attention than the last. Most days I run four or five background agents and a few local sessions, and some days that's too many.

Managing lots of sessions isn't about being super-focused, it's about delegating most of the monitoring to self-evaluation, goals and new-context reviewers and reserving attention for decisions. It also helps to have notifications instead of polling and a centralized view of the background jobs. You can't scale the number of agents by monitoring more, only by needing to monitor less. Then measure the system rather than the activity. Useful metrics include cycle time for PRs, ramp up time for new employees and the frequency of reverts or rework. Measuring the percentage of AI-written code isn't a useful goal, because what you're aiming for is quality and reliability. Grove's rule of measuring with a countermeasure applies here: If you measure the number of PRs merged, then also measure reverts and rework.

<!-- /bilingual:section -->

## 决定不做什么 / Decide what not to build

<!-- bilingual:section -->

<!-- lang:zh -->

**最佳实践：**问清楚谁需要它、你怎么知道它奏效了、什么情况会让你叫停，并限制在制品数量（WIP）。

**反模式：**把每个看似可行的想法都扔进一个 PR——反正构建起来很便宜。结果是你会攒出一个杂物抽屉，团队得去评审、加固、维护它。

管理者口中最重要的词往往是「不」。有了 agent，说「不」变得更难了。启动一项工作几乎零成本，午饭前你就能把任何看似可行的想法丢进一个 PR。但这样一来，你就攒下了一堆 PR，团队需要评审、加固、支持和维护它们。如今评审与验证才是稀缺资源。

事实上，那些经典的管理问题如今比过去更重要。是谁提的需求？我们如何衡量成功？我们如何知道何时该停手？如果构建很便宜，真正难的问题就不是「我们能不能」，而是「我们该不该」。

<!-- lang:en -->

Best practice: Ask who needs it, how you'll know it worked and what would make you stop, and limit WIP.

Anti-pattern: Just throwing every plausible idea into a PR; after all it's cheap to build. You'll now have a junk drawer the team needs to review, secure and maintain.

The most important word a manager says is often "no." With agents, it's harder to say no. It's nearly free to start work and you can throw any plausible idea into a PR by lunch. But you'll now have a bunch of PRs that the team needs to review, secure, support and maintain. Review and validation are the scarce resources now.

In fact, the old management questions matter now more than they used to. Who asked for it? How do we measure success? How do we know when to stop? If it's cheap to build the hard question is not "can we?" but "should we?"

<!-- /bilingual:section -->

## 类比在何处失效 / Where the analogy breaks

<!-- bilingual:section -->

<!-- lang:zh -->

**最佳实践：**遵循管理领域的最佳实践，但要考虑 agent 模式下的种种差异——比如几乎免费的返工、它们有多容易顺从，以及随每次模型发布而变化的能力长板。

**反模式：**以为 agent 就是一个初级开发者，或者以为自己能同时跑五个 agent，就等于有能力管理五个人。

这个类比有用，但并不完美，而这项工作最出色的实践者清楚地知道它在哪里失效：

- 管理人更难，而且这些技能不会反向迁移。你能同时跑五个 agent，并不代表你准备好了去管理五个人。激励、冲突、职业发展、长达数月的信任建立——这些都没有对应物。

- 返工几乎免费。你可以要求 agent 做一些你永远不会要求人去做的事。如果白板前发生了一场技术争论，agent 可以把两三个方案都实现出来，让你直接比较。

- Agent 没有经验，只有一本笔记本。自动记忆只在一台机器上记录笔记，不会迁移到你队友的会话里。它们不是你在职业生涯中积累的经验与判断力——这些教训你需要亲手写下来，分享给整个团队。

- Agent 既热切又自信。如果你让一位优秀的工程师去做一件错误的事，他们会反驳你。Agent 则更可能照你说的做，而你也很可能过度信任它们。在 Wharton 关于 cognitive surrender 的研究中，参与者大多数时候都会接受 AI 给出的错误答案，而且信心还越来越强。要对抗这种过度自信，你可以让 agent 反驳它自己的答案。

- 你只有一种 agent 原型，而且每隔几个月就会变。人类团队拥有多样的技能与长处。而你所有的 agent 拥有相同的长处与短板，并且这些会随着每次模型发布而变化。

- 你仍然得培养你的初级工程师。当 agent 接管了初级工程师赖以掌握基本功的入门工作时，作为管理者，你必须有意地为这些练习创造机会。

- 人类团队依然重要。有时你可以花一整天管理 agent，却没有意识到这已经挤掉了建设一个有凝聚力的团队所需的时间。别这样做。

<!-- lang:en -->

Best practice: Follow management best practices, but account for the differences in the agent model, like cheap rework, how quick they are to agree, and strengths that shift with every model release.

Anti-pattern: Thinking that an agent is just like a junior developer, or that you're prepared to manage five people because you can run five agents.

The analogy is a useful but imperfect one, and the best practitioners of this work are aware of where it is imperfect:

- Managing people is harder, and the skills don't transfer back. You're not prepared to manage five people because you've run five agents. There is no equivalent for motivation, conflict, career development, or months-long trust building.

- Rework is almost free. You can ask an agent things you would never ask of a person. If a technical debate happens at the whiteboard, the agent can build two or three options and you can compare them.

- Agents don't have experience, just a notebook. Auto memory only records notes on one machine. They don't transfer to your teammates' sessions. They aren't the experience and judgment you develop over the course of your career, and you need to write those lessons down for the whole team.

- Agents are eager and confident. If you ask a good engineer to do something wrong, they push back. Agents are more likely to do what you ask, and you're likely to overtrust them. In Wharton research on cognitive surrender, participants accepted faulty AI answers most of the time, and grew more confident. You can counter the overconfidence by asking the agent to argue against its own answer.

- You only have one agent archetype, and it changes every few months. Human teams have diverse skills and strengths. All your agents have the same strengths and weaknesses, which shift with each model release.

- You still have to train your junior devs. When agents take over the starter work junior devs need to learn the fundamentals of the craft, you have to create those reps intentionally as a manager.

- The human team still matters. Sometimes you can spend a day managing agents without realizing that you've crowded out the time it takes to build a cohesive team. Don't do this.

<!-- /bilingual:section -->

## 你不需要那个头衔 / You don't need the title

<!-- bilingual:section -->

<!-- lang:zh -->

**最佳实践：**把精力集中在让好软件真正发生上：设定上下文、定义完成标准、认真评审。

**反模式：**一边用代码行数评估自己，一边放着 briefing 不足、无人检查的 agent 乱跑。

优秀的 staff engineer 一直都是这样做的。他们写设计文档，他们设定上下文，他们做彻底的评审，他们让身边的人变得更好。Agent 让所有工程师从第一天起就能做到这些。它们给你上了一堂管理速成课：反馈以分钟计，而不是以季度计；你可以撤销自己犯下的错误。这份工作正在变得越来越不在于写代码本身，而在于成为「好代码得以写出来」的原因。

没有人天生就是出色的管理者（或出色的工程师）。你构建技能的方式一如既往——靠练习。但有了 agent，练习很便宜。

试试这些做法：

- 每项任务都需要一个可以运行的检查。要求它给出证据。

- 告诉 agent 它看不到的东西，略去它能看到的东西。

- 写代码之前，先把计划讲清楚。

- 同一个问题纠正了两次？记进 CLAUDE.md。反复出现的工作流？把它们变成 skills。

- 两次纠正都失败了？重新开始，换个方式表述 prompt。

- 评审 diff 时，当作出了问题半夜被叫起来的是你。

你不一定非要成为管理者。但那些与 agent 协作得好的工程师，会在这个过程中学会管理。

<!-- lang:en -->

Best practice: Focus your effort on making good software happen: setting the context, defining done, and reviewing well.

Anti-pattern: Evaluating yourself by lines of code while running under-briefed, unchecked agents.

Good staff engineers have always been like this. They write the design doc. They set the context. They do a thorough review. They make the people around them better. Agents let all engineers do this on day one. They give you a crash course on management. You get feedback in minutes, not quarters. You can undo your own mistakes. The job is becoming less about writing the code and more about being the reason good code gets written.

Nobody's born a great manager (or a great engineer). You build skills the same way you always have, through practice. But with agents, practice is cheap.

Try these ideas:

- Every task needs a check it can run. Ask for the proof.

- Tell the agent what it can't see and leave out what it can.

- Talk through the plan before writing the code.

- Corrected something twice? Log it in CLAUDE.md. Repeated workflows? Turn them into skills.

- Two failed corrections? Restart and rephrase the prompt.

- Review the diff as if you'll get paged for it.

You don't have to want to be a manager. But the engineers who do well with agents will have learned to manage along the way.

<!-- /bilingual:section -->

![Pangram 分析截图：AI 10%、AI-assisted 0%、Human 90%，显示此文大部分由人类撰写 / Pangram analysis: AI 10%, AI-assisted 0%, Human 90% — most of this text was written by a human](/halo-notes/articles/assets/x-2119332146485891501/fig1-pangram.png)
