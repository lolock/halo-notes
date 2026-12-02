# 驾驭 Claude Code：何时用 CLAUDE.md、Skills、Hooks 与 Subagents / Steering Claude Code: when to use CLAUDE.md, skills, hooks, and subagents
- 原始链接：https://claude.com/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more
- 作者：Michael Segner（Anthropic）
- 发布时间：2026-06-18
- 版本说明：本文依据 claude.com/resources 上的扩充修订版重译。相比 2026-06-18 的博客初版，新增了方法对比表、逐项「何时加载」细节、决策清单与 4 张配图。

---

<!-- bilingual:section -->

<!-- lang:zh -->

Claude 的设计出发点是顺着你已经习惯的方式工作，而在 Claude Code 里，这份定制权在你手上。

用来给 Claude 下指令的方法一共有七种：CLAUDE.md 文件、[规则](https://code.claude.com/docs/en/memory#organize-rules-with-claude/rules/)、[技能](https://code.claude.com/docs/en/skills)、[子代理](https://code.claude.com/docs/en/sub-agents)、[钩子](https://code.claude.com/docs/en/hooks-guide)、输出风格，以及追加系统提示。

每种方法都决定三件事：

- 指令在什么时机被加载进上下文；
- 它在长会话中是否一直存在（也就是压缩时的表现）；
- 它带着多重的权威。

下面的表格把七种方法的关键差异并排放在一起，方便快速对照；后文再展开细节，并给出一套判断框架，帮你决定每一条 Claude 指令究竟该写在哪里。

<!-- lang:en -->

Claude is built to work the way you work, and in Claude Code you can customize it.

There are seven methods for instructing Claude's behavior: CLAUDE.md files, [rules](https://code.claude.com/docs/en/memory#organize-rules-with-claude/rules/), [skills](https://code.claude.com/docs/en/skills), [subagents](https://code.claude.com/docs/en/sub-agents), [hooks](https://code.claude.com/docs/en/hooks-guide), output styles, and appending the system prompt.

Each method controls:

- When an instruction loads into context;
- Whether it persists through long sessions (compaction behavior); and
- How much authority it carries.

The table below provides a quick summary of key differences across each method while the post provides additional detail and decision framework for determining where each of your Claude instructions belongs.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

| 方法 | 何时加载 | 压缩时的行为 | 上下文成本 | 适用场景 |
| --- | --- | --- | --- | --- |
| CLAUDE.md（根目录） | 会话开始时加载，整个会话期间留在上下文中 | 记忆化：读取一次并在本次会话内缓存；压缩后缓存清空并重新读取 | 高。每一行都在消耗 token，无论是否与当前任务相关 | 构建命令、目录结构、monorepo 布局、编码约定、团队规范 |
| CLAUDE.md（子目录） | 按需加载，当 Claude 读取该子目录下的文件时 | 直到该子目录再次被触及前都处于丢失状态 | 低。只有在处理相关子目录时才占用上下文 | 某个子目录专属的约定 |
| 规则（Rules） | 会话开始时加载（用户级规则），或仅在触及匹配文件时加载（路径范围规则） | 压缩时会被重新注入 | 中。除非限定路径，否则始终生效 | 具体的约束或约定（例如所有 API 处理器都必须用 Zod 校验输入） |
| 技能（Skills） | 会话开始时只有名称和描述在上下文中；技能被调用时才加载完整正文 | 已调用的技能会被重新注入，共用一份预算；最旧的先被丢弃 | 低。只有被调用时才加载正文；所有已调用技能共用一份 token 预算 | 流程性工作（部署或发布检查清单） |
| 子代理（Subagents） | 会话开始时加载名称、描述与工具列表；只有通过 Agent 工具调用时才加载正文 | 只有最后一条消息（摘要加元数据）回到主会话 | 低。未被调用时对主上下文零占用；运行在自己的隔离上下文窗口中 | 并行工作，或应当在隔离环境中运行、只回传摘要的旁支任务（深度搜索、日志分析、依赖审计） |
| 钩子（Hooks） | 在生命周期事件上触发 | 完全绕过压缩 | 低。配置位于主上下文之外；部分输出可能回流（例如阻断性错误） | 确定性自动化：运行 linter、完成后发到 Slack、拦截命令、在 PreCompact 时备份聊天记录 |
| 输出风格（Output styles） | 会话开始时加载，注入到系统提示中 | 从不被压缩 | 高。占用上下文窗口，但会覆盖默认系统提示 | 角色层面的重大改变（从代码助手变成通用助手） |
| 追加系统提示（Appending the system prompt） | 会话开始时加载，以命令行参数传入 | 从不被压缩；只对那一次调用有效 | 中等。会话内首次请求之后会被缓存 | 语气、回复长度、格式偏好 |

<!-- lang:en -->

| Method | When it's loaded | Compaction behavior | Context cost | When to use |
| --- | --- | --- | --- | --- |
| CLAUDE.md (root) | Session start; stays in context for the entire session | Memoized. Read once and cached for the session; cache cleared and re-read after compaction | High. Every line costs tokens whether relevant or not | Build commands, directory layout, monorepo structure, coding conventions, team norms |
| CLAUDE.md (subdirectory) | On-demand, when Claude reads a file under that subdirectory | Lost until that subdirectory is touched again | Low. Only consumes context when the relevant subdirectory is being worked on | Conventions specific to a subdirectory |
| Rules | Session start (user-level rules) or only when matching files are touched (path-scoped) | Re-injected on compaction | Medium. Always-on unless path-scoped | Specific constraints or conventions (e.g., all API handlers must validate input with Zod) |
| Skills | Name and description at session start; full body loads when the skill is invoked | Invoked skills re-injected up to a shared budget; oldest dropped first | Low. Full body loads only when invoked; subject to a shared token budget across invoked skills | Procedural workflows (deploy or release checklists) |
| Subagents | Name, description, and tool list at session start; body loads only when called via the Agent tool | Only the final message (summary plus metadata) returns to the main session | Low. Zero cost in main context until called; runs in its own isolated context window | Running work in parallel or side tasks that should run in isolation and return only a summary (deep search, log analysis, dependency audit) |
| Hooks | Fire on lifecycle events | Bypass compaction entirely | Low. Configuration lives outside main context; some output may return (e.g., blocking errors) | Deterministic automation: run linters, post to Slack on completion, block commands, back up chat history on PreCompact |
| Output styles | Session start; injected into the system prompt | Never compacted | High. Occupies context window, but overwrites default system prompt | Significant role changes (code assistant to general assistant) |
| Appending the system prompt | Session start; passed as a CLI flag | Never compacted; applies only to that invocation | Moderate. Cached after first request in a session | Tone, response length, formatting preferences |

<!-- /bilingual:section -->

## 七种方法如何传递指令 / The seven methods for delivering instructions

<!-- bilingual:section -->

<!-- lang:zh -->

定制 Claude Code 行为的方式有七种：CLAUDE.md 文件负责始终在线的项目背景，规则承载硬性约束，技能存放可复用的流程，子代理承担委派出去的工作，钩子做确定性自动化，而输出风格与系统提示追加用于全局层面的改变。

每种方法都是在上下文成本和权威程度之间做取舍。这些方法影响的是 Claude 的行为方式；而[选择哪个模型、用哪档 effort](https://claude.com/resources/articles/claude-model-and-effort-level-in-claude-code)是两个独立的旋钮，决定它有多强、肯下多大功夫。

<!-- lang:en -->

There are seven ways to customize Claude Code's behavior: CLAUDE.md files for always-on project context, rules for hard constraints, skills for reusable procedures, subagents for delegated work, hooks for deterministic automation, and output styles or system-prompt appends for global changes.

Each method trades context cost against authority. These methods influence Claude's behavior while two separate dials, [which model and effort level you choose](https://claude.com/resources/articles/claude-model-and-effort-level-in-claude-code), control how capable it is and how hard it works.

<!-- /bilingual:section -->

### CLAUDE.md 文件 / CLAUDE.md files

<!-- bilingual:section -->

<!-- lang:zh -->

CLAUDE.md 是放在项目根目录的 Markdown 文件。它在会话开始时被读进上下文，并在整个会话期间一直留在那里。

构建命令、目录结构、monorepo 布局、编码约定和团队规范，都天然适合写在这里。

它有两种类型，加载方式并不相同：

- **始终加载**：第一种是根目录下的 CLAUDE.md，既可能放在共享仓库里，也可能是保存在本地、记录你个人对这个项目的偏好。这些文件都会在会话开始时加载，而且在长会话中不会丢失或被稀释——当 Claude Code 压缩对话时，它会把这些文件重新读一遍。
- **按需加载**：位于你初始化会话所在目录之下各子目录里的 CLAUDE.md。例如 `app/api/CLAUDE.md`，只有当 Claude 读取 `app/api` 下的文件时才会加载，而不是在会话开始时。它的压缩行为与路径范围规则一致：在该子目录再次被触及之前，内容一直处于丢失状态。

<!-- lang:en -->

CLAUDE.md is a markdown file at the root of your project. It loads into context at session start and stays there for the entire session.

Build commands, directory layout, monorepo structure, coding conventions, and team norms all fit naturally here.

There are two types, and they load differently:

- **Always loaded**: The first type is a root CLAUDE.md file, either in a shared repository and/or saved locally for your personal preferences specific to a project. All these files load at session start, and won't get lost or degraded across long sessions. When Claude Code compacts the conversation, it re-reads these files.
- **On-demand**: CLAUDE.md files in subdirectories below the folder where you initialized the session. For example, app/api/CLAUDE.md loads when Claude reads a file under app/api, not at session start. It shares the compaction behavior of path-scoped rules: gone until that subdirectory is touched again.

<!-- /bilingual:section -->

![子目录结构示意：cwd 之下每个子目录的 CLAUDE.md，都会在 Claude 读取该目录内文件时加载 / Diagram: every subdirectory CLAUDE.md below the cwd loads when Claude reads a file inside that directory](/halo-notes/articles/assets/claude-code-steering/fig1-subdirectory-claude-md.png)

*图 1：cwd 之下每个子目录的 CLAUDE.md，都会在 Claude 读取该目录内文件时加载。 / Figure 1: All subdirectory CLAUDE.md files below the cwd load when Claude reads a file within that directory.*

<!-- bilingual:section -->

<!-- lang:zh -->

在共享仓库里，CLAUDE.md 会像任何无人负责的配置文件一样长起来：每个团队都往里加自己的指令，却没有任何内容被删掉。规模一大，成本就复利式叠加。

每一行都会进入这个仓库里每位工程师的每个会话，不管跟当前任务是否相关。这既消耗 token，也稀释了真正重要那几条指令的遵从度。所以随着文件变长，应当把团队专属的约定推到路径范围规则里，把流程推到技能里——它们只在相关的时候才加载。

**提示：** 把 CLAUDE.md 控制在 200 行以内，给它指定一位负责人，像对待代码一样审查它的改动。内容本身要遵守任何 prompt 的通用规则：[写好 prompt](https://claude.com/resources/articles/best-practices-for-prompt-engineering)意味着表述明确、解释约束背后的原因，并给出示例。

你可以把这个文件理解为给 Claude 一份代码库的鸟瞰图，或者一份索引，指向其他文件，Claude 需要时可以顺着去找更多信息。

在 monorepo 里，给每个团队的目录配一个自己的子目录级 CLAUDE.md，这样各团队只加载自己的约定；开发者还可以用 `claudeMdExcludes` 设置跳过那些自己从不涉及的团队的目录。

对于那些必须适用于组织内每个仓库的标准——安全策略、合规要求——可以通过 MDM 或配置管理把一份集中托管的 CLAUDE.md 部署到开发机上，而且它无法被个人设置排除。

关于 CLAUDE.md 的更多内容，见另一篇文章：[CLAUDE.md 文件：为你的代码库定制 Claude Code](https://claude.com/resources/articles/using-claude-md-files)。

<!-- lang:en -->

In a shared repository, CLAUDE.md grows the way any unowned config file does: every team appends its own instructions and nothing gets deleted. The cost compounds at scale.

Every line loads into every session for every engineer working in the repo, whether it's relevant to their task or not. This consumes tokens and dilutes adherence to the instructions that actually matter. As the file grows, push team-specific conventions into path-scoped rules and procedures into skills, where they load only when relevant.

**Tip:** Keep CLAUDE.md under 200 lines, give it an owner, and review changes to it like code. The content itself should follow the same rules as any prompt: [writing effective prompts](https://claude.com/resources/articles/best-practices-for-prompt-engineering) means being explicit, explaining the why behind constraints, and showing examples.

Think of this file as giving Claude an overview of your codebase, or as an index pointing to other files where Claude can find more information as needed.

In monorepos, give each team's directory its own subdirectory CLAUDE.md so teams only load their own conventions, and developers can use the claudeMdExcludes setting to skip files from teams whose code they never touch.

For [standards that must apply to every repository in the organization](https://claude.com/resources/articles/enterprise-guide-to-securing-coding-agents#chapter-5) — security policies, compliance requirements — a centrally managed CLAUDE.md can be deployed to developer machines via MDM or config management, and it can't be excluded by individual settings.

More on setting up CLAUDE.md in our blog post, [CLAUDE.md files: Customizing Claude Code for your codebase](https://claude.com/resources/articles/using-claude-md-files).

<!-- /bilingual:section -->

### 规则 / Rules

<!-- bilingual:section -->

<!-- lang:zh -->

规则是放在 `.claude/rules/` 下的 Markdown 文件，用来给 Claude 指定具体约束或约定。

未限定范围的规则行为与 CLAUDE.md 类似：会话开始时总是加载，压缩时重新注入。这可能白白浪费 token，因为与当前任务无关的上下文也被一并载入。

路径范围规则允许你只在相关时才加载规则内容——在 frontmatter 里加一个 `paths` 字段，就能控制它在何时加载。

举例来说：作用域是 `src/api/**` 的规则，在一次只改文档的会话里不会进入上下文；只有当 Claude 读取 `src/api/` 目录里的文件时，它才会被加载。

写法大概是这样：

<!-- lang:en -->

Rules are markdown files in .claude/rules/ that give Claude specific constraints or conventions.

Unscoped rules behave like CLAUDE.md in that they are always loaded at session start and get re-injected on compaction. This can waste tokens by loading context even when it's not relevant for the task at hand.

Path-scoped rules allow you to load rule instructions only when they are relevant by adding a paths field that controls when they load.

For example: a rule scoped to src/api/** stays out of context during a docs-only session. It would only be loaded whenever Claude reads files within that src/api/ directory.

Here's what that looks like:

<!-- /bilingual:section -->

```markdown
---
paths:
  - "src/api/**"
  - "**/*.handler.ts"
---
All API handlers must validate input with Zod before processing.
```

<!-- bilingual:section -->

<!-- lang:zh -->

**提示：** 像「迁移脚本只能追加、不能改写」这类针对特定文件的约束，最适合写成带 `paths:` frontmatter 的规则。当一条指令涉及的是横切关注点，或者出现在代码库多个（但不是全部）角落的文件时，优先用路径范围规则，而不是塞进某个嵌套的 CLAUDE.md。

<!-- lang:en -->

**Tip:** A file-specific constraint, like "migrations are append-only," fits best as a rule placed in your paths: frontmatter. Reach for a path scoped rule over a nested CLAUDE.md file when the instruction regards a cross-cutting concern or file that appears in multiple (but not all) corners of the codebase.

<!-- /bilingual:section -->

### 技能 / Skills

<!-- bilingual:section -->

<!-- lang:zh -->

技能存放在 `.claude/skills/` 下，是装着指令、脚本和资源的文件夹，由 Claude 动态加载。每个技能都有一个 `SKILL.md`，里面写着名称、描述和正文。

会话开始时只有名称和描述进入上下文；完整正文要等 Claude 调用这个技能时才加载——无论它是被斜杠命令（如 `/code-review`）显式唤起，还是由任务自动匹配触发。

<!-- lang:en -->

Skills live in .claude/skills/ as folders of instructions, scripts, and resources that Claude loads dynamically. Each skill has a SKILL.md file with a name, description, and body.

Only the name and description load at session start; the full body loads when Claude invokes the skill, either through a slash command (/code-review) or by auto-matching the task.

<!-- /bilingual:section -->

![技能如何经由系统提示被触发：每个技能的一小段说明拼进系统提示，Claude 判断需要时再去读取 SKILL.md 全文 / Diagram: short snippets from each skill are appended to the system prompt, and Claude reads the full SKILL.md when it decides to trigger the skill](/halo-notes/articles/assets/claude-code-steering/fig2-skills-trigger.png)

*图 2：技能经由系统提示被触发——每个技能的一小段说明拼进系统提示，Claude 判断需要时再读取 `SKILL.md` 全文。 / Figure 2: Skills are triggered via your system prompt.*

<!-- bilingual:section -->

<!-- lang:zh -->

举个例子，`/code-review` 是内置技能，它会审查你当前的改动并报告发现的问题，但不改文件。这个技能把套路固定下来，所以你每次调用它，Claude 都走同一套结构化流程。

压缩时，Claude Code 会重新注入已调用的技能，但所有已调用技能共享一个总量预算。如果一次会话里调用了很多技能，最早的会先被丢弃。

**提示：** 流程性指令——部署流程、发布检查清单、评审步骤——应当放进技能，而不是 CLAUDE.md。

Claude Code 自带一批技能，你也可以自己写。[我们的技能构建完整指南](https://claude.com/resources/articles/complete-guide-to-building-skills-for-claude)介绍了具体做法。

<!-- lang:en -->

For example, /code-review is a built-in skill that reviews your current diff and reports its findings without editing files. The skill defines the playbook so Claude follows the same structured approach every time you invoke it.

On compaction, Claude Code re-injects invoked skills up to a total budget across all invoked skills. If you've invoked many skills during a session, the oldest ones drop first.

**Tip:** Instructions that are procedural, like deploy workflows, release checklists, or review processes, belong in a skill rather than in CLAUDE.md.

Claude Code ships with skills, but you can also write your own custom skills. Our [complete guide to building skills for Claude](https://claude.com/resources/articles/complete-guide-to-building-skills-for-claude) shows you how.

<!-- /bilingual:section -->

### 子代理 / Subagents

<!-- bilingual:section -->

<!-- lang:zh -->

子代理是放在 `.claude/agents/` 下的 Markdown 文件，用来定义承担特定旁支任务的隔离助手。每个文件用 YAML frontmatter 声明名称、描述，以及可选的模型与工具访问范围；正文则成为这个子代理的系统提示。

子代理和技能有些相似：名称、描述和工具列表在会话开始时加载，但正文里那份更长的上下文不会自动激活。Claude 通过 Agent 工具调用它们，并把一个 prompt 字符串传进去。

<!-- lang:en -->

Subagents are markdown files in .claude/agents/ that define isolated assistants for specific side tasks. Each file uses YAML frontmatter (name, description, plus optional fields for model and tool access) followed by a body that becomes that subagent's system prompt.

Subagents are similar to skills in that the name, description, and tool list load at session start, but the larger context within the body of the agent doesn't auto-invoke. Claude calls them via the Agent tool, passing in a prompt string.

<!-- /bilingual:section -->

![上下文窗口示意图：Claude Code 的上下文窗口装着 Claude 对本次会话的全部认知，这张交互时间线走一遍什么在何时加载 / Diagram: the context window holds everything Claude knows about your session, and a timeline shows what loads and when](/halo-notes/articles/assets/claude-code-steering/fig3-context-timeline.png)

*图 3：Claude Code 的上下文窗口装着 Claude 对本次会话的全部认知；这张交互时间线（原页面可交互）走一遍什么内容在什么时机加载。 / Figure 3: Claude Code's context window holds everything Claude knows about your session. The interactive timeline here walks through what loads and when.*

<!-- bilingual:section -->

<!-- lang:zh -->

子代理正文里那份更长的指令上下文，不仅不会自动激活，而且根本不会进入父对话。

子代理会跑在自己一个全新的上下文窗口里，回到主会话的只有它最后一条消息——往往是许多子任务的汇总结果——外加元数据。

这个模式可以放大：子代理最高能嵌套五层，[动态工作流](https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code)则可以编排几十到几百个后台 agent，而无需你把子代理架构的每个细节都写出来。编排计划和中间结果存在脚本变量里，而不是存在 Claude 的上下文窗口里，这样才能在放大规模的同时不丢失指令的保真度。

**提示：** 这种隔离正是你该选子代理而不是技能的主要理由。当某个旁支任务（深度搜索、一轮日志分析、依赖审计）会用你之后不会再引用的中间结果把主对话塞满时，用子代理。当你希望流程在主线程里演给你看、你能逐步干预时，用技能。

<!-- lang:en -->

Not only does the larger instructional context within the body of the subagent not auto-invoke, it never enters the parent conversation at all.

The subagent then runs in its own fresh context window, and the only thing that returns to your main session is the subagent's final message (often the aggregated result of many subtasks) plus metadata.

This pattern scales: subagents can nest up to five levels deep, and [dynamic workflows](https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code) orchestrate tens to hundreds of background agents without requiring you to specify each detail of the subagent architecture. The orchestration plan and intermediate results live in script variables rather than in Claude's context window, which enables scale without losing instructional fidelity.

**Tip:** That isolation is one of the main reasons to reach for a subagent instead of a skill. Use a subagent when a side task like deep search, a log analysis pass, or a dependency audit would clutter your main conversation with intermediate results you won't reference again. Use a skill when you want the procedure to play out inside the main thread so you can see and steer each step.

<!-- /bilingual:section -->

### 钩子 / Hooks

<!-- bilingual:section -->

<!-- lang:zh -->

钩子是你自己定义的命令、HTTP 端点或 LLM prompt，它们在 Claude 生命周期的[特定事件](https://code.claude.com/docs/en/hooks#hook-lifecycle)上触发——文件编辑、工具调用、会话开始——从而为 Claude 的行为提供更确定性的控制。

<!-- lang:en -->

Hooks are user-defined commands, HTTP endpoints, or LLM prompts that provide more deterministic control over Claude's behavior by firing on [specific events in Claude's lifecycle](https://code.claude.com/docs/en/hooks#hook-lifecycle) like file edits, tool calls, or session start.

<!-- /bilingual:section -->

![会话事件地图：一次 Claude Code 会话中，钩子可以触发的各个位置 / Diagram: a map of events in a Claude Code session where a hook can fire](/halo-notes/articles/assets/claude-code-steering/fig4-hook-events.png)

*图 4：一次 Claude Code 会话中的事件地图，标出钩子可以触发的各个位置。 / Figure 4: A map of events in a Claude Code session when a hook can fire.*

<!-- bilingual:section -->

<!-- lang:zh -->

你可以在 `settings.json`、受管策略设置，或技能 / agent 的 frontmatter 里注册钩子。

钩子分为几种类型：`command`、`HTTP`、`mcp_tool`、`prompt` 和 `agent`。所有钩子的触发都是确定性的。前三种的执行同样是确定性的；后两种（`prompt` 和 `agent`）则是靠 Claude 的判断、而不是一套固定规则来决定输出。

钩子的上下文成本低，因为配置或指令存在于主上下文窗口之外。运行时由 harness 执行处理程序（`command`、`http`、`mcp_tool`），或者用独立的窗口发起模型调用（`prompt`、`agent`），取决于钩子类型。

有些钩子的输出会被写进主上下文窗口。例如一个阻断型钩子的标准错误会被保存在上下文里，让 Claude 知道这次调用为什么被拒绝。

但大多数钩子的输出不会进入主窗口，除非配置显式要求返回。如果你在压缩之前用 PreCompact 事件把聊天记录备份到了另一个文件，Claude 并不知道这份记录被存到了哪个文件里。

这也让这类钩子与 CLAUDE.md、规则和技能有了本质区别。更多内容见我们的文章[如何配置钩子](https://claude.com/resources/articles/how-to-configure-hooks)。

**提示：** 凡是应当确定发生的事，都交给钩子：编辑后跑 linter、完成后发到 Slack、在特定命令执行前把它拦下。PreToolUse 钩子可以检查任意一次工具调用，并以退出码 2 拒绝它。

它们的上下文成本之所以低，是因为它们是 harness 直接运行的代码，而不是被加载进上下文的、写给 Claude 的指令。技能和钩子也是[设计 agent 循环](https://claude.com/resources/articles/getting-started-with-loops)的积木——所谓循环，就是重复执行直到满足某个停止条件的工作流。

<!-- lang:en -->

You register hooks in settings.json, managed policy settings, or skill/agent frontmatter.

There are several types of hooks: command, HTTP, mcp_tool, prompt, and agent. All hooks are deterministically triggered. The first three execute deterministically while the latter two, prompt and agent, use Claude's judgment rather than a set of rules to determine the output.

Hooks have low context costs because the configuration or instruction lives outside the main context window. The harness runs the handler (command, http, mcp_tool) or makes model calls with separate windows (prompt, agent) depending on the hook type.

Some hooks may have the output saved to the main context window. For example, a blocking hook's standard error is saved within context so Claude knows why the call was denied.

But most hooks won't have the output saved to the main window unless the configuration explicitly returns it. If you backed up your chat history into another file for later reference before compaction using the PreCompact event, Claude wouldn't know which file had the chat history saved.

This makes these hook types fundamentally different from CLAUDE.md, rules, and skills. You can learn more in our post [how to configure hooks](https://claude.com/resources/articles/how-to-configure-hooks).

**Tip:** Use hooks for anything that should happen deterministically: running linters after edits, posting to Slack on completion, or blocking specific commands before they execute. A PreToolUse hook can inspect any tool call and exit code 2 to deny it.

They have low context cost because they are code that the harness runs rather than instructions to Claude that get loaded into context. Skills and hooks are also the building blocks of [designing agent loops](https://claude.com/resources/articles/getting-started-with-loops)—repeating workflows that run until a stop condition is met.

<!-- /bilingual:section -->

### 输出风格 / Output styles

<!-- bilingual:section -->

<!-- lang:zh -->

输出风格是放在 `.claude/output-styles/` 下的文件，会把指令注入系统提示。它们从不被压缩，每个会话开始时加载，并在会话内首次请求之后被缓存，因此上下文成本属于中等。

由于它们身处系统提示之中，输出风格带着目前为止我们讲过的所有方法里最高的指令遵从权重，应当审慎使用。

修改输出风格会替换掉默认输出风格（除非你在该风格的 frontmatter 里设置 `keep-coding-instructions: true`）。

在 Claude Code 里，这意味着移除那些告诉 Claude 它正在帮用户完成软件工程任务的指令，以及其他一些关键的默认指令，例如：

- 如何界定改动范围；
- 什么时候该加、什么时候不该加代码注释；
- 遇到安全方面的顾虑该如何处理；
- 以及验证习惯，比如在宣称工作完成之前先跑测试。

默认情况下，自定义输出风格会把这一整套都丢掉，Claude Code 于是更像一个通用助手，而不是软件工程助手。

**提示：** 在动手写自定义输出风格之前，先看看内置风格。Proactive、Explanatory 和 Learning 覆盖了最常见的需求（自主执行、教学模式、协作式编程），你不必再去维护一个风格文件。

<!-- lang:en -->

Output styles are files in .claude/output-styles/ that inject instructions into the system prompt. They never get compacted, load at the start of every session, and are cached after the first request within a session, meaning they have a moderate context cost.

Because they sit in the system prompt, output styles carry the highest instruction-following weight of any method that we've covered so far and should be used judiciously.

Changes to the output style will replace the default output style (unless you set keep-coding-instructions: true in the style's frontmatter).

In Claude Code, this would remove instructions that tell Claude it is helping users with software engineering tasks and contains other critical default instructions such as:

- How to scope changes;
- When to add or omit code comments;
- What to do about security concerns; and
- Verification habits like running tests before declaring work complete.

By default, a custom output style drops all of this and Claude Code becomes more of a general assistant than a software engineer assistant.

**Tip:** Before writing a custom output style, check the built-in styles. Proactive, Explanatory, and Learning cover the most common needs (autonomy, teaching mode, collaborative coding) without you having to maintain a style file.

<!-- /bilingual:section -->

### 追加系统提示 / Appending the system prompt

<!-- bilingual:section -->

<!-- lang:zh -->

修改输出风格之外的另一条路，是 `append-system-prompt` 参数。改输出风格文件可能给 Claude 的行为带来幅度很大、且非预期的改变；而 append 参数只是对原系统提示做加法——它不改变 Claude 的角色，只是给默认角色追加一些指令。

它也是在调用时传入，只对那一次调用生效，而不是作为文件跨会话保留下来。

相比其他传递指令的方式，追加系统提示的上下文成本偏高。它增加的是输入 token，不过会话中第一次请求之后，prompt 缓存会把这部分成本降下来。如果你让它用更啰嗦、更长的风格，输出 token 也会跟着增加。

**提示：** 追加系统提示最适合补充特定的编码标准、输出格式或领域知识。但要记住，这种方式在遵从度上存在收益递减：一般来说，你用这个方式给的指令越多，Claude 遵守得就越不严格，尤其当指令之间彼此冲突时。

<!-- lang:en -->

An alternative to modifying output styles is the append-system-prompt flag. Whereas modifying output style files can have large, unintended changes to Claude's behavior, the append flag is only additive to the original system prompt. It doesn't modify Claude's role; it just adds instructions to its default role.

It is also passed at invocation time, and only applies to that invocation, rather than persisted as a file across sessions.

Appending the system prompt can have a higher context cost compared to other methods of passing instructions. It increases input tokens, though prompt caching reduces this cost after the first request in a session. Instructing Claude to use a more verbose or longer style also increases output tokens.

**Tip:** Appending the system prompt is best for adding specific coding standards, output formatting, or domain-specific knowledge. Keep in mind that appending the system prompt has diminishing returns for adherence. Generally, the more instructions you provide using this method, the less strictly Claude will follow them, particularly if any contradict.

<!-- /bilingual:section -->

## 何时该换一种方法 / When to use each method

<!-- bilingual:section -->

<!-- lang:zh -->

如果你发现自己正在做下面这几种事，也许该给这条指令换个地方放：

**在 CLAUDE.md 里写「每次 X，就一定要做 Y」。** 如果某个行为应当可靠地发生——比如每次编辑后跑 prettier，或者完成时发到 Slack——请改用 `settings.json` 里的钩子。模型「选择」去运行格式化工具，和格式化工具「自动」运行，是两件不同的事。

**在 CLAUDE.md 里写「永远不要这么做」。** 当某件事绝对不允许发生，指令就是错的工具。Claude 大多数时候会照做，但在压力之下——长会话、含糊的情形，或者任务涉及的文件里被人埋了 prompt 注入——模型可能守不住一条 prompt 层面的规则。真正的护栏必须是确定性的，而强制手段是[钩子](https://code.claude.com/docs/en/hooks)和[权限](https://code.claude.com/docs/en/permissions)。PreToolUse 钩子可以检查一次调用并以退出码 2 阻断它。[受管设置](https://code.claude.com/docs/en/settings#managed-settings)走得更远：它由管理员下发，用户的本地配置无法覆盖，是把确定性、全组织范围的护栏真正落实的唯一途径。

**在 CLAUDE.md 里写一段 30 行的流程。** 流程属于技能。CLAUDE.md 是给 Claude 长期持有的「事实」：构建命令、monorepo 布局、团队约定。一份部署手册或安全检查清单，应当放在 `.claude/skills/` 里，正文只在被调用时才加载。

**一条没限定 paths 的 API 专属规则。** 如果一条规则只适用于 `src/api/**`，用 `paths:` 限定它，就能让它在无关工作中不进入上下文。未限定范围的规则，在机制上和把内容直接写进 CLAUDE.md 毫无二致：永远加载，永远消耗 token。

**把个人偏好写进项目级 CLAUDE.md。** 所有基于文件的方法都有一个用户级对应物，无论你在哪个仓库，每个 Claude Code 会话都会加载它。个人偏好（比如「始终使用语义化提交信息」）放进本地文件；项目级文件留给团队共有、但只针对这个代码库的偏好。

<!-- lang:en -->

If you find yourself doing one of the following, you may want to consider an alternative location for your instructions:

**"Every time X, always do Y" in CLAUDE.md.** If the behavior should happen reliably, like running prettier after every edit or posting to Slack on completion, use a hook in settings.json instead. The model choosing to run a formatter is different from the formatter running automatically.

**"Never do this" in CLAUDE.md.** When there's something that absolutely must not happen, an instruction is the wrong tool. Claude will follow the instruction most of the time, but when under pressure, in a long session or an ambiguous situation, or due to a prompt injection in a file accessed as part of the task, the model can fail to follow a prompted rule. A real guardrail needs to be deterministic, and the enforcement methods are [hooks](https://code.claude.com/docs/en/hooks) and [permissions](https://code.claude.com/docs/en/permissions). A PreToolUse hook can inspect a call and exit with code 2 to block it. [Managed settings](https://code.claude.com/docs/en/settings#managed-settings) go further: they are admin-deployed, cannot be overridden by a user's local config, and are the only way to enforce a deterministic, organization-wide guardrail.

**A 30-line procedure in CLAUDE.md.** Procedures belong in skills. CLAUDE.md is for facts Claude should hold all the time: build commands, monorepo layout, team conventions. A deployment runbook or a security review checklist should live in .claude/skills/, where the body loads only when invoked.

**An API-specific rule without paths.** If a rule only applies to src/api/**, scoping it with paths: keeps it out of context during unrelated work. An unscoped rule is mechanically identical to putting the content in CLAUDE.md: always loaded, always costing tokens.

**Writing personal preferences to a project-level CLAUDE.md file.** All file-based methods have a user-level counterpart loaded for every Claude Code session regardless of which repo you're in. Use local files for personal preferences (always use semantic commit messages). Keep project-level files for preferences that are team-wide but specific to a given codebase.

<!-- /bilingual:section -->

## 开始定制 Claude Code / Getting started with Claude Code customization

<!-- bilingual:section -->

<!-- lang:zh -->

想拿到更多把 Claude Code 用透的技巧和套路——从配置开发环境，到跨多个并行会话扩展——可以看我们的 [Claude Code 最佳实践文档](https://code.claude.com/docs/en/best-practices#write-an-effective-claude-md)。

当你把其中几种跑顺之后，还可以把技能、子代理、钩子、输出风格这些打包成一个[插件](https://code.claude.com/docs/en/plugins)，在队友或项目之间共享一套自洽的配置。

<!-- lang:en -->

You can find more tips and patterns for getting the most out of Claude Code, from configuring your environment to scaling across parallel sessions, in our [best practices for Claude Code](https://code.claude.com/docs/en/best-practices#write-an-effective-claude-md) documentation.

Once you have a few of these working, you can bundle many of them (skills, subagents, hooks, output styles) as a [plugin](https://code.claude.com/docs/en/plugins) to share a coherent setup across teammates or projects.

<!-- /bilingual:section -->
