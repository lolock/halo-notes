# 构建常驻 Agent / Building always-on agents

- 原始链接：https://claude.com/resources/articles/building-always-on-agents
- 作者：William Hu / Anthropic
- 发布时间：2026-11-13

---

<!-- bilingual:section -->

<!-- lang:zh -->

过去几个月，我们看到常驻 Agent（always-on agent）重新兴起。

常驻 Agent 是有状态、主动型的 Agent：它们跨会话管理上下文，无需直接监督即可采取行动。底层上，它们与其他 Agent 运行在相同的[核心循环](https://www.anthropic.com/research/building-effective-agents)之上。区别在于外围架构——它由一组原语构成，控制 Agent 何时醒来、两次运行之间保留什么、以及工作成果如何送达用户。

这波复兴很大程度上归功于近期的模型进步，它们让常驻 Agent 变得更实用。首先，最新模型有更好的判断力：理解用户意图、知道何时该汇报，都更可靠。其次，智能的成本在下降，长程任务受益最大。例如，在一个[长程编程基准测试](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)上，Opus 5.5 每解决一个任务的成本比 Opus 5 低 78%，而典型工作负载只低 40%。

客户已经开始问我们如何把这类体验集成进他们自己的产品。有些公司想让现有 Agent 更主动，另一些则想[从零开始构建](https://claude.dev/blog/building-effective-agent-automations/)。

本文拆解常驻 Agent 背后的各个原语，并讲解它们如何组合在一起。

<!-- lang:en -->

Over the past few months, we’ve seen a resurgence of always-on agents.

Always-on agents are stateful and proactive, meaning they manage context across sessions and take actions without direct supervision. Underneath, they run on the same [core loop](https://www.anthropic.com/research/building-effective-agents) as other agents. The difference is the surrounding architecture, which is built from primitives that control when the agents wake up, what carries over between runs, and how their work reaches the user.

The resurgence is largely due to recent model advancements, which have made always-on agents more practical to run. First, the latest models have better judgment: they’re more reliable at understanding user intent and knowing when to check in. Second, intelligence is becoming cheaper, with long-horizon tasks benefiting the most. For example, on one [long-horizon coding benchmark](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence), Opus 5.5 cost 78% less per solved task than Opus 5, compared with 40% less on typical workloads.

Customers have started to ask us how to integrate this type of experience into their own products. Some companies want to make their existing agents more proactive, while others are looking to [build them from the ground up](https://claude.dev/blog/building-effective-agent-automations/).

This post breaks down the primitives behind always-on agents and walks through how they fit together.

<!-- /bilingual:section -->

## 常驻 Agent 背后的循环 / The cycle behind the always-on agent

<!-- bilingual:section -->

<!-- lang:zh -->

常驻 Agent 其实并不是真的「永远在线」，这只是对用户体验的一种描述。

实际上，Agent 大部分时间都在休眠，周期性地醒来工作。每一段工作称为一次运行（run）：Agent 接收一个事件、完成任务、然后保存所发生情况的信息。运行在会话（session）中进行——会话是消息和工具调用组成的记录。运行结束后，Agent 回到休眠，这个循环无限重复。

<!-- lang:en -->

An always-on agent is not actually “always on.” This is just a description of the user experience.

In reality, the agent spends most of its time asleep, waking up periodically to do work. Each stretch of work is called a run: the agent receives an event, completes its task, and then saves information about what happened. A run works inside a session, which is the transcript of messages and tool calls. Once the run is finished, the agent goes back to sleep, and the cycle repeats indefinitely.

<!-- /bilingual:section -->

![常驻 Agent 时间线动画：长时间休眠不消耗 token，间以短暂的运行 / Animated timeline of an always-on agent: long stretches asleep, broken by brief runs](/halo-notes/articles/assets/claude-blog-building-always-on-agents/img1.gif)

## 核心原语 / The core primitives

<!-- bilingual:section -->

<!-- lang:zh -->

常驻 Agent 的外围架构有五个核心原语：事件收件箱（event inbox）、定时器（timers）、记忆（memory）、权限（permissions）和发件箱（outbox）。

你可以用 Messages API 或 Agent SDK 自行构建这些组件，也可以使用 Claude Managed Agents（beta）来运行循环，并使用托管的调度、记忆和权限组件。

第一种方案给了你最大的灵活性，但也意味着你要对 Agent 基础设施承担最大的所有权责任。第二种方案能加速构建，但你可能仍需自己实现一些部分。下文按自行构建来讲解，最后会介绍 Claude Managed Agents 的做法。

我们逐个来看。

<!-- lang:en -->

The surrounding architecture of an always-on agent has five core primitives: an event inbox, timers, memory, permissions, and an outbox.

You can custom build these using the Messages API or Agent SDK, or use Claude Managed Agents (beta) to run the loop and access hosted components for scheduling, memory, and permissions.

The first option provides you the most flexibility, but also the most ownership, over the agent infrastructure. The second option can accelerate your build, but you may still need to build some pieces yourself. The article below assumes a custom build. We walk through the Claude Managed Agents approach at the end.

Let’s take a look at each component.

<!-- /bilingual:section -->

### 事件收件箱 / Event inbox

<!-- bilingual:section -->

<!-- lang:zh -->

大多数 AI Agent 只在用户发消息时才运行。相比之下，常驻 Agent 可以被多种事件触发，包括 webhook、定时任务和后台作业。

一个诱人的做法是让每个事件源直接调用 Agent，但这有几种失败模式。例如，两个事件同时到达可能启动相互竞争的运行；一次崩溃则可能让整个事件彻底丢失。

这就是事件收件箱的用武之地。每个事件源不再直接调用 Agent，而是把事件发送到一个收件箱，由 worker 从中领取。

最简单的版本有三个组件：

- 一个持久化的事件列表，通常是一张数据库表；
- 一个 handler，通常是 HTTP 端点，负责把事件写入列表；
- 一个 worker，通常是后台服务，负责从列表中读取。

<!-- lang:en -->

Most AI agents only run when the user sends a message. In contrast, always-on agents can be triggered by many types of events, including webhooks, scheduled tasks, and background jobs.

One tempting approach is to have each event source call the agent directly, but that has a few failure modes. For example, two events arriving at the same time can start competing runs, and a crash can lose an event entirely.

This is where the event inbox comes in. Instead of calling the agent, every source sends an event to an inbox, where a worker picks it up.

The simplest version has three components:

- A durable list of events, usually a database table;
- A handler, usually an HTTP endpoint, that writes events to the list; and
- A worker, usually a background service, that reads from the list.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

收件箱应跟踪每个事件的状态，并可基于来源的唯一标识符去重。关系型数据库很适合做收件箱，每个事件追加为新的一行。我们建议从每个用户一个收件箱开始，如果需要更高的并行度可以进一步拆分。

<!-- lang:en -->

The inbox should track the status of each event, and events can be deduplicated based on unique identifiers from the source. A relational database works well for the inbox, with every event appended as a new row. We recommend starting with one inbox per user, but you can split this further if you need more parallelism.

<!-- /bilingual:section -->

![事件收件箱示意图：handler 写入事件并唤醒 worker，worker 读取待办、启动运行、完成后标记事件 / Diagram of the event inbox: a handler writes events, the worker reads pending ones and starts runs](/halo-notes/articles/assets/claude-blog-building-always-on-agents/img2.png)

<!-- bilingual:section -->

<!-- lang:zh -->

当新事件到达时，handler 把它写入收件箱并唤醒 worker。worker 读取所有待处理事件并启动一次运行。延续先前工作的事件——比如用户的回复——会恢复一个已存在的会话，其他事件则开启新会话。

随后，worker 把事件交给 Agent 循环，等待运行结束，并把相应事件标记为已完成。实现细节可能有些棘手，以下是几条最佳实践：

- handler 应快速确认收到事件。有些来源（如 webhook 提供方）会把响应缓慢视为失败。handler 仍可做轻量检查，但更深层的验证——比如提示注入检查——应该在运行期间做。
- 收件箱应是唯一事实来源。worker 被唤醒时，应先从收件箱拉取最新事件。这样即使 worker 在运行中途死亡，新的 worker 也能捡起同一事件重试。
- 一个收件箱同一时间只能有一个活跃 worker。这能防止两个运行重复工作或互相覆盖。当运行中途出现新事件时，你可以把它推到下一次运行、并入当前运行，或者中断重启。
- worker 应把待处理事件合并成批。例如，如果用户连续发来多条消息，worker 可以把它们合并为一次运行，Agent 只需回复一次。

<!-- lang:en -->

When a new event comes in, the handler writes the event to the inbox and wakes the worker. The worker reads whatever is pending and starts a run. Events that continue earlier work, such as a reply from the user, resume an existing session, while everything else starts a new session.

From there, the worker passes the events to the agent loop, waits for the run to finish, and marks the corresponding events as done. The implementation details can get tricky, so here are a few best practices:

- The handler should acknowledge events quickly. Some sources, such as webhook providers, treat slow responses as failures. The handler can still run lightweight checks, but any deeper verification, such as checking for prompt injection, should be done during the run.
- The inbox should be the source of truth. When the worker is woken up, it should pull the latest events from the inbox first. That way, if the worker dies mid-run, a new one can pick up the same event and retry.
- An inbox should only have one active worker at a time. This prevents two runs from duplicating work or overwriting each other. When a new event shows up mid-run, you can either push it to the next run, fold it into the current run, or interrupt and restart.
- The worker should batch pending events together. For example, if the user sends several messages in a row, the worker can merge them into a single run, so the agent only needs to reply once.

<!-- /bilingual:section -->
### 定时器 / Timers

<!-- bilingual:section -->

<!-- lang:zh -->

定时器与事件收件箱配合，让常驻 Agent 能够主动行动。定时器一般分两类：跟进（follow-up）和日程（schedule）。跟进是 Agent 给自己设定的截止期限，例如跟进某个回复；日程则是按已知节奏重复发生的任务，例如每日新闻简报。

定时器存放在自己的持久化存储中——通常是另一张数据库表——与收件箱分开。收件箱只应存放已经可以被处理的事件。跟进和日程可以共用相似的 schema，但日程还需要跟踪其重复规律。

<!-- lang:en -->

Together with the event inbox, timers let always-on agents be proactive. Timers generally fall into one of two categories: follow-ups or schedules. A follow-up is a deadline that the agent sets for itself, such as checking in on a reply. A schedule, on the other hand, is a recurring task that happens on a known cadence, such as a daily newsletter.

Timers live in their own durable store, usually another database table, separate from the inbox. The inbox should only hold events that are ready to be worked on. A follow-up and a schedule can share a similar schema, but a schedule needs to track its recurrence as well.

<!-- /bilingual:section -->

![定时器示意图：运行向数据库表写入跟进或日程定时器，调度器找到到期项并向事件收件箱加入事件 / Diagram of timers: a run sets a timer, a scheduler finds what’s due and adds an event to the inbox](/halo-notes/articles/assets/claude-blog-building-always-on-agents/img3.png)

<!-- bilingual:section -->

<!-- lang:zh -->

定时器本身不会启动运行。相反，一个调度器（scheduler，通常是后台服务）按固定间隔轮询存储，触发所有到期的定时器。每轮执行时，调度器：

1. 扫描存储，找到到期的定时器。
2. 按类别更新每个定时器。
3. 向收件箱加入事件并唤醒 worker。

对于调度器，你可以自己构建服务，也可以使用持久执行引擎（durable execution engine）。

<!-- lang:en -->

A timer doesn’t initiate a run on its own. Instead, a scheduler, usually a background service, polls the store at a fixed interval and fires anything that’s due. On each pass, the scheduler:

1. Scans the store and finds timers that are due.
2. Updates each timer based on its category.
3. Adds an event to the inbox and wakes the worker.

For the scheduler, you can either build your own service or use a durable execution engine.

<!-- /bilingual:section -->

### 记忆 / Memory

<!-- bilingual:section -->

<!-- lang:zh -->

常驻 Agent 跨许多互不连续的运行工作，依赖记忆（memory）来维持连续性。

与事件收件箱和定时器类似，记忆应该有自己的存储。在我们的产品中——例如 Claude Code 的 [auto memory](https://code.claude.com/docs/en/memory) 和 Messages API 的 [memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)——它被实现为一个文件目录。对于常驻 Agent，这些目录应映射到持久化存储，通常是数据库或对象存储。这样记忆的寿命就超过了 worker。

一个经验法则是：记忆只应保存 Agent 无法重新查到的内容。如果某些信息已经存在于其他系统（例如 issue 跟踪器）中，你应该保存一个指针而不是内容本身。常驻 Agent 应存储的记忆类型可以拆解如下：

- 用户指令：任何来自用户的、关于 Agent 行为的指令，都应保存到专属文件中，并在每次运行开始时加载。用户不会总在旁边指导 Agent，所以这些指令必须在运行之间延续。
- 用户笔记：Agent 应保存它对用户的了解，比如用户的角色、偏好，或者他们给出的纠正。可以从一个文件开始，随着笔记增多再拆成多个小文件。后一种情况下，每次运行开始时只加载索引，Agent 需要细节时再把单个文件拉入上下文。
- 过往消息：Agent 应记录自己已经告诉过用户什么，避免重复。它可以把它存在一个每次运行开始时加载的单独文件里，也可以由 worker 加载 Agent 与用户的最近几条消息。
- 任务进度：对每个进行中的任务，Agent 应维护一个进度文件，覆盖已完成和未完成的部分。任何新的运行都可以读取该文件，接着上一次运行的进度继续。与用户笔记类似，每次运行开始时只加载索引，Agent 需要细节时再把单个文件拉入上下文。

下面的示意图展示了一种示例配置。

<!-- lang:en -->

Always-on agents work across many disjointed runs and rely on memory to maintain continuity.

Similar to the event inbox and timers, memory should have its own store. In our products, such as Claude Code’s [auto memory](https://code.claude.com/docs/en/memory) and the Messages API’s [memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool), this is implemented as a directory of files. For an always-on agent, the directories should map to durable storage, usually a database or an object store. This way memories outlive the worker.

As a rule of thumb, memory should only hold what the agent can’t look up again. If something already lives in another system, such as an issue tracker, you should save a pointer instead. Here is a breakdown of the types of memory an always-on agent should store:

- User instructions: Any instructions from the user about agent behavior should be saved in their own file and loaded at the start of every run. The user won’t always be around to steer the agent, so the instructions have to carry over between runs.
- User notes: The agent should save what it’s learned about the user, such as their role, their preferences, or any corrections they’ve given. You can start with one file and move to several small files as the notes grow. In the latter case, only an index is loaded at the start of each run, but the agent can pull the individual files into context when it needs more details.
- Past messages: The agent should keep track of what it’s already told the user so nothing is repeated. It can either store this in a separate file that’s loaded at the start of each run, or have the worker load the agent’s last few messages with the user.
- Task progress: For each ongoing task, the agent should keep a progress file that covers what’s been done and what’s left. Any new run can then read that file and pick up where the previous run left off. Similar to user notes, only an index is loaded at the start of each run, but the agent can pull the individual files into context when it needs more details.

The diagram below shows one example setup.

<!-- /bilingual:section -->

![记忆配置示例：instructions.md、index.md、reported.md 每次运行开始加载，notes 与 progress 文件夹按需读取 / Example memory setup as a directory of files loaded at run start or on demand](/halo-notes/articles/assets/claude-blog-building-always-on-agents/img4.png)

<!-- bilingual:section -->

<!-- lang:zh -->

以上讲的都是运行期间保存的记忆。你还可以加入「做梦」（dreaming）：回顾过去的会话来整理记忆。做梦可以替换过时的条目，还能发现只有跨多次运行才会显现的模式。如果想深入了解，我们关于 [agent memory](https://www.anthropic.com/research/components-of-agent-memory) 的文章有更详细的介绍。

<!-- lang:en -->

All of the above describes memory that’s saved during a run. You can also add dreaming, which reviews past sessions to curate memories. Dreaming can replace outdated entries and find patterns that only show up across many runs. If you’re interested in learning more, our post on [agent memory](https://www.anthropic.com/research/components-of-agent-memory) covers this in more detail.

<!-- /bilingual:section -->

#### 上下文窗口内部 / Inside the context window

<!-- bilingual:section -->

<!-- lang:zh -->

在开始做任何事情之前，Agent 会加载系统提示、工具定义和记忆文件。这部分初始的上下文「开销」包含在每次运行中，所以我们建议保持精简，并使用[提示缓存](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)来降低成本。

新会话开始时只有这部分上下文开销和触发本次运行的事件。而已存在的会话则会带回先前运行中的消息和工具调用。

如果会话变得太长，你可以[压缩较旧的消息](https://platform.claude.com/docs/en/build-with-claude/compaction)，或者开启新会话。两种做法都会丢失细节，所以任何需要持久保存的内容都应沿途写入记忆。

<!-- lang:en -->

Before doing any work, the agent loads the system prompt, tool definitions, and memory files. This initial context “overhead” is included in every run, so we recommend keeping it lean and using [prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) to lower costs.

A new session starts only with this context overhead and the events that triggered the run. An existing session, on the other hand, brings back the messages and tool calls from its earlier runs.

If a session becomes too long, you can either [compact the older messages](https://platform.claude.com/docs/en/build-with-claude/compaction) or start a new session. Both approaches lose detail, so anything that needs to persist should be saved to memory along the way.

<!-- /bilingual:section -->

![上下文占用随时间变化动画：系统提示、工具、记忆构成固定开销带，会话记录增长直至压缩为摘要 / Animated chart of context used over time, with a fixed overhead band and a transcript that grows until compaction](/halo-notes/articles/assets/claude-blog-building-always-on-agents/img5.gif)
### 权限 / Permissions

<!-- bilingual:section -->

<!-- lang:zh -->

权限是常驻 Agent 风险最大的部分。一次运行持有[用户的访问权限](https://claude.com/resources/articles/agent-identity-access-model)，并且按设计无人值守地运作。对每一次工具调用，Agent 都需要决定：是自行继续、阻止它，还是等待批准。

权限所需的组件与其他 Agent 使用的相同：

- 凭据存储：常驻 Agent 往往需要用户的敏感凭据（如密码或访问令牌）才能发挥作用。推荐的模式是在 Agent 环境之外设置一个代理，为出站请求注入凭据。Agent 发出不带凭据的请求，代理在转发前注入真实凭据。
- 自动模式（auto mode）：常驻 Agent 应能在没有用户持续输入的情况下工作。我们已经在 Claude Code 的自动模式中解决过这个问题的一个版本：自动模式用分类器审查更高风险的操作，拦截被识别为危险的操作，好让 Claude 找到更安全的做法。不过最重要的决策仍需用户审查。
- 延迟工具调用（deferred tool calls）：在 Claude Code 中，hook 可以推迟一次工具调用，等待用户的额外输入。同样的模式也适用于常驻 Agent——它们可能需要在采取某些行动前获得澄清或批准。调用被推迟时，运行结束，会话在调用中途被保存。请求会展示给用户（例如通过用 MCP Apps 构建的交互卡片），用户的答复作为事件回到收件箱。该事件启动一次新运行，带着用户输入恢复保存的会话。在等待延迟调用答复期间，worker 可以处理其他事件，Agent 不会被阻塞。

<!-- lang:en -->

Permissions are where always-on agents carry the most risk. A run holds [the user’s access](https://claude.com/resources/articles/agent-identity-access-model) and, by design, operates unattended. For each tool call, the agent needs to decide whether to proceed on its own, block it, or wait for approval.

The components for permissions are the same ones other agents use:

- Credential store: Always-on agents often need sensitive user credentials like passwords or access tokens to be useful. The recommended pattern is a proxy outside the agent’s environment that adds credentials to outgoing requests. The agent sends requests without credentials, and the proxy injects the real credentials before forwarding.
- Auto mode: An always-on agent should be able to work without constant user input. We’ve already tackled a version of this problem with auto mode in Claude Code. Auto mode uses classifiers to review higher-risk actions and block the ones they identify as dangerous so Claude can find a safer approach. User review, however, is still necessary for the most important decisions.
- Deferred tool calls: In Claude Code, a hook can defer a tool call and wait for additional input from the user. The same pattern applies to always-on agents, which may need clarification or approval before taking certain actions. When a call is deferred, the run ends and the session is saved mid-call. The request is shown to the user (e.g., through an interactive card built with MCP Apps), and their answer comes back as an event in the inbox. That event starts a new run, which resumes the saved session with the user’s input. While the deferred call waits for a response, the worker can pick up other events, so the agent isn’t blocked.

<!-- /bilingual:section -->

### 发件箱 / Outbox

<!-- bilingual:section -->

<!-- lang:zh -->

对于大多数 AI Agent，响应在生成时就会流式传给用户，用户可以跟着看 Claude 如何推理问题、调用工具、写出答案。

常驻 Agent 则不同，它们的大部分工作在后台完成。用户得到的是结果和少量细节，而不是完整的逐步过程。

<!-- lang:en -->

With most AI agents, the response is streamed to the user as it’s generated, so they can follow along as Claude reasons through the problem, calls tools, and writes its answer.

Always-on agents, on the other hand, do most of their work in the background. The user gets the outcome and a few details, rather than the entire step-by-step breakdown.

<!-- /bilingual:section -->

![发件箱示意图：运行以无话可说、send 工具调用或延迟工具调用结束，消息进入发件箱由分发器送达用户 / Diagram of the outbox: messages go to a database table and a dispatcher delivers them to the user](/halo-notes/articles/assets/claude-blog-building-always-on-agents/img6.png)

<!-- bilingual:section -->

<!-- lang:zh -->

一次运行可以以三种方式结束：

- Agent 把消息发送到发件箱；
- Agent 判断没有什么需要发送；
- Agent 使用延迟工具调用来请求许可或额外输入。

大多数常驻 Agent 用一个直接把消息送达用户的「send」工具就够了。只有当你想控制 Agent 消息的节奏、或想让 Agent 能从错误中恢复时，才需要正式的发件箱。

发件箱是一张独立的出站消息表，与事件收件箱相对应。它也有一个分发器（dispatcher），通常是后台服务，与 worker 相对应。分发器读取待发送的消息，决定投递哪些，然后发给用户。来自延迟工具调用的请求既可以走发件箱，也可以直接展示在你自己的界面里。

除了投递之外，调整 Agent 发送消息的数量也很重要。发得太多的 Agent 会变得嘈杂，发得太少的 Agent 会漏掉用户需要知道的事情。我们建议构建[评估](https://claude.dev/blog/automating-eval-design-and-hillclimbing/)来找到恰当的平衡。实践中，更好的做法是让 Agent 一开始保持安静，然后随时间推移逐渐赢得用户更多的注意力。

<!-- lang:en -->

A run can end in one of three ways:

- The agent sends a message to the outbox,
- The agent decides that nothing needs to be sent, or
- The agent uses a deferred tool call to request permission or additional input.

Most always-on agents can get by with a “send” tool that delivers the message directly to the user. You only need a formal outbox when you want to pace your agent’s messages or allow your agent to recover from errors.

The outbox is a separate table of outgoing messages, analogous to the event inbox. There’s also a dispatcher, usually a background service, that’s analogous to the worker. The dispatcher reads the pending messages, decides what to deliver, and sends those to the user. A request from a deferred tool call can either go through the outbox or be shown directly in the interface.

Beyond delivery, it’s important to tune how many messages the agent sends. An agent that sends too many becomes noisy, while an agent that doesn’t send enough misses things that the user needs to know. We recommend building [evals](https://claude.dev/blog/automating-eval-design-and-hillclimbing/) to find the right balance. In practice, it’s better for the agent to start quiet and then earn more of the user’s attention over time.

<!-- /bilingual:section -->
## 各部分如何组合 / How everything fits together

<!-- bilingual:section -->

<!-- lang:zh -->

以下是自行构建时五个原语的组合方式：

<!-- lang:en -->

Here is how the five primitives fit together for a custom build:

<!-- /bilingual:section -->

![五个原语组合动画：定时器与收件箱启动运行，运行在会话内结合记忆与权限工作，发件箱把消息送达用户，用户回复作为事件回流 / Animated diagram of how the five primitives fit together into one cycle](/halo-notes/articles/assets/claude-blog-building-always-on-agents/img7.gif)

<!-- bilingual:section -->

<!-- lang:zh -->

每次运行都从收件箱的一个事件开始，无论它是用户消息、webhook 还是定时器。当 worker 领取事件时，它启动一次运行，在新会话或已存在的会话中唤醒 Agent。Agent 读取记忆以获得基线，在权限范围内采取行动，然后把学到的东西写回记忆。运行结束后，Agent 向发件箱推送一行，由分发器把消息送达用户。

这些环节共同构成一个循环。一次运行可以设定定时器，稍后再唤醒 Agent；当用户回复消息时，答复作为事件回到收件箱。每次运行都很短暂，但循环无限持续——这正是 Agent 让人感觉「永远在线」的原因。

<!-- lang:en -->

Every run starts with an event from the inbox, whether it’s a user message, a webhook, or a timer. When the worker picks up an event, it kicks off a run and wakes the agent in a new or existing session. The agent reads its memory to get a baseline, works within its permissions to take actions, and then updates its memory with anything it has learned. Once the run is finished, the agent pushes a row to the outbox, and the dispatcher delivers the message to the user.

Together, these form a cycle. A run can set a timer that wakes the agent again later, and when the user replies to a message, their answer comes back as an event in the inbox. Each run is brief, but the cycle keeps going indefinitely, and that’s what makes the agent feel like it’s always on.

<!-- /bilingual:section -->

### 用 Claude Managed Agents 构建常驻 Agent / Always-on agents with Claude Managed Agents

<!-- bilingual:section -->

<!-- lang:zh -->

Claude Managed Agents 帮助解决常驻 Agent 中最有挑战的几个方面，例如记忆、可靠性和安全。

**记忆**

如果你用 Claude Managed Agents 构建，记忆存储基础设施由 Anthropic 构建和托管（如果自托管，则在你自己的环境中）。你创建存储、写入初始指令文件，并将其附加到 Agent 的会话上。

Claude Managed Agents 可以让记忆在每次运行间保持同步，并为所有变更做版本管理。你还可以选择存储是否只读——这在 Agent 处理外部内容时很重要，详见[文档](https://platform.claude.com/docs/en/managed-agents/memory#attach-a-memory-store-to-a-session)。[做梦](https://platform.claude.com/docs/en/managed-agents/dreams)也已在 research preview 中提供支持。

**有状态**

Claude Managed Agents 将「大脑」与「双手」解耦（详见 [managed agents](https://www.anthropic.com/research/managed-agents)），意味着 harness、沙箱和会话日志彼此分离。如果沙箱失败，harness 可以再 provisioning 一个；如果 harness 失败，新的 harness 可以从日志中的最后一个事件恢复。

**安全**

权限与安全基础设施是使用 Claude Managed Agents 节省时间和复杂性最多的地方。凭据存储由 [vault](https://platform.claude.com/docs/en/managed-agents/vaults) 处理，而[权限策略](https://platform.claude.com/docs/en/managed-agents/permission-policies)可以检查危险操作，并允许你推迟工具调用。

**定时器与客户端宿主**

你可以使用[定时部署](https://platform.claude.com/docs/en/managed-agents/scheduled-deployments)实现日程类定时器，它直接启动会话，不经过收件箱。跟进类定时器、收件箱，以及（如果你需要的）发件箱，仍按上文所述由你自己构建。

要上手的话，可以看如何用 [Claude Managed Agents 构建定时 Agent](https://claude.dev/blog/building-effective-agent-automations/)。

<!-- lang:en -->

Claude Managed Agents helps resolve some of the most challenging aspects of always-on agents such as memory, reliability, and security.

**Memory**

If you are building with Claude Managed Agents, the memory store infrastructure is built and hosted by Anthropic (or on your own environment if you self-host). You create the store, seed the instructional files, and attach it to your agent’s sessions.

Claude Managed Agents can keep memory in sync across every run and version all changes. You can also choose whether a store is [read-only](https://platform.claude.com/docs/en/managed-agents/memory#attach-a-memory-store-to-a-session), which is important when the agent handles external content. [Dreaming](https://platform.claude.com/docs/en/managed-agents/dreams) is also supported in research preview.

**Stateful**

Claude Managed Agents decouples [the brain from the hands](https://www.anthropic.com/research/managed-agents), meaning the harness, the sandbox, and the session log are separate. If a sandbox fails, the harness can provision another. If the harness fails, a new one can resume from the last event in the log.

**Security**

The permissions and security infrastructure is where building with Claude Managed Agents saves the most time and complexity. The credential store is handled by the [vault](https://platform.claude.com/docs/en/managed-agents/vaults) while [permission policies](https://platform.claude.com/docs/en/managed-agents/permission-policies) can check for dangerous actions and allow you to defer tool calls.

**Timers and client host**

You can use [scheduled deployments](https://platform.claude.com/docs/en/managed-agents/scheduled-deployments) for a schedule timer, which starts a session directly without going through the inbox. You still build follow-up timers, the inbox, and, if you need one, the outbox, as described above.

To get started, see how to build a [scheduled agent with Claude Managed Agents](https://claude.dev/blog/building-effective-agent-automations/).

<!-- /bilingual:section -->

![用 Claude Managed Agents 构建的常驻 Agent 动画：日程、记忆、权限与会话内置，跟进定时器、收件箱与发件箱自行构建 / Animated diagram of an always-on agent built with Claude Managed Agents](/halo-notes/articles/assets/claude-blog-building-always-on-agents/img8.gif)

## 致谢 / Acknowledgements

<!-- bilingual:section -->

<!-- lang:zh -->

作者：William Hu。特别感谢 Rodrigo Olivares 和 Michael Segner 的贡献。

<!-- lang:en -->

Written by William Hu. Special thanks to Rodrigo Olivares and Michael Segner for their contributions.

<!-- /bilingual:section -->
