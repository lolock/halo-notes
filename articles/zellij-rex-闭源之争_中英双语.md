# Zellij 官方立场：关于闭源 Rex 与 Superlogical，以及为什么我们相信开源和社区资助的软件（中英双语 / Bilingual）

- 原始链接：https://zellij.dev/news/rex-closed-source/
- 作者：Aram Drevekenin（Zellij 项目）
- 发布时间：2026-12-08

---

<!-- bilingual:section -->
<!-- lang:zh -->

很多人一直在问我们对 Rex 和 Superlogical 的看法，尤其是其创始人针对 Zellij 做出的那些论断。

Zellij 是一个开源的终端和终端复用器（multiplexer），由社区开发、社区资助。Rex 是 Superlogical 公司推出的新的闭源终端和复用器——这是一家风投支持的公司。我们相信这两种模式之间的差异对用户至关重要，这篇文章解释为什么。

Rex 的一些创造者和资助者是生态系统中声名显赫的人物，他们顺理成章地利用这种影响力为自己的产品做营销[1](https://zellij.dev/news/rex-closed-source/#fn:1)[2](https://zellij.dev/news/rex-closed-source/#fn:2)[3](https://zellij.dev/news/rex-closed-source/#fn:3)。在讨论 Zellij 等生态系统中的其他工具时，他们反复把自己的工具包装成更优越的存在，并呼应他们让其他工具过时、被自家产品取而代之的目标[4](https://zellij.dev/news/rex-closed-source/#fn:4)。

我们欢迎生态系统中工具的多样性，也为终端工具领域近年来的复兴和创新感到高兴。如果这只是又一个普通工具，我们会一如既往：保持沉默，创造优秀的软件，欢迎它给用户带来的健康选择。但鉴于这个商业产品背后的影响力和资金，且其创造者点名把它与 Zellij 相提并论，我们决定发布我们的官方立场。

<!-- lang:en -->

A lot of people have been asking us about Rex and Superlogical, especially about the claims its founders make in regards to Zellij.

Zellij is an open-source terminal and multiplexer, developed and funded by its community. Rex is a new closed-source terminal and multiplexer created by Superlogical, a venture-capital-backed company. We believe the difference between those two models matters to users, and this post explains why.

Some of Rex's creators and funders are well-established names in our ecosystem and understandably, they use that influence to market their product[1](https://zellij.dev/news/rex-closed-source/#fn:1)[2](https://zellij.dev/news/rex-closed-source/#fn:2)[3](https://zellij.dev/news/rex-closed-source/#fn:3). When discussing other tools in the ecosystem such as Zellij, they have repeatedly presented their tool as superior and have echoed their goal in making the other tools become obsolete[4](https://zellij.dev/news/rex-closed-source/#fn:4) and replaced by their own.

We welcome the diversity of tools in the ecosystem, happy about the innovation in the terminal tooling space that has seen a renaissance in recent years. If this were just another tool, we would have done what we've always done: remain silent, create great software and welcome the healthy choice it affords users. Given the influence and funding behind this commercial product, and since its creators have compared it to Zellij by name, we have decided to issue our official position.

<!-- /bilingual:section -->

## 技术层面 / Technical

### Rex 带来了一些好想法和令人耳目一新的做法，但并不是其创造者所描述的那种架构突破 / Rex brings some great ideas and refreshing approaches to the table, but is not the architectural break its creators describe

<!-- bilingual:section -->
<!-- lang:zh -->

Rex 及其创造者确实为生态系统带来了一些有价值且急需的改变。举例来说，他们的 OSC 7501 协议让终端程序可以在需要用户注意时发出提醒，这是一个非常棒且急需的新鲜空气。Zellij 已经完全采纳了它，并围绕它构建了自己的注意力收件箱（attention inbox）。

除此之外，尽管其创造者有各种宣称，我们认为 Rex 并没有提供 Zellij 及同类工具尚不具备的任何根本性能力。它宣传的差异化优势是一些打磨和微调，我们相信这些会很快在整个生态系统中普及开来。它的创造者显然对细节很有眼光：它的原生 iOS 客户端看起来很棒，解决了移动端真实存在的可用性问题。它关于为每个多人协作客户端提供独立回滚缓冲区的想法很有意思，其提出的解决方案也有创新性——但这个方案是对多人协作的改良，而非新增的能力。它不是其创造者所描述的架构突破。

<!-- lang:en -->

Rex and its creators have brought some valuable and needed change to the ecosystem. Their OSC 7501 protocol, for example, which lets terminal programs tell users when they need their attention, is a fantastic and much-needed breath of fresh air. Zellij has adopted it fully and built its attention inbox around it.

Otherwise, and despite its creators' claims, we find that Rex offers no fundamental capability Zellij and similar tools don't already provide. Its advertised differentiators are polish and tweaks that we believe will quickly spread into the ecosystem at large. Its creators clearly have an eye for detail: its native iOS client looks great and solves real usability problems on mobile. Its ideas regarding individual scrollback for each multiplayer client are interesting and its proposed solution innovative, but that solution refines multiplayer rather than adding a new capability. It is not the architectural break its creators describe.

<!-- /bilingual:section -->

### 这类架构在生态系统中早已存在多时 / This sort of architecture already exists in the ecosystem and has for a while

<!-- bilingual:section -->
<!-- lang:zh -->

Rex 被其创造者描述为一种全新的、创新的终端架构：不同客户端渲染不同的屏幕、UI 组件和操作状态，从而实现真正的多人协作体验。Zellij 凭借其内置的多人协作能力和客户端无关的插件生态系统，多年来一直在做其中的大部分事情。Rex 的创造者把它呈现为通过 libghostty 集成对任何实现其协议或使用其客户端的程序开放，但在实际中、在撰写本文时，两者似乎都控制在他们自己手中。

Rex 还把自己包装为协议与表现的创新融合：一个终端呈现层与一个状态管理和解析方案合而为一。这避免了终端复用器臭名昭著的「双重解析」问题——来自 pty 的数据流既为复用器自身的状态解析一次，又为外层终端的状态再解析一次。Zellij 最近[发布了内置终端](https://zellij.dev/news/terminal-inbox-session-previews/)，在不增加架构复杂度的情况下解决了双重解析问题。生态系统中多年来也有许多类似的解决方案，我们最喜欢的例子是被严重低估的 [WezTerm](https://github.com/wezterm/wezterm)。

<!-- lang:en -->

Rex is described by its creators as a new, innovative terminal architecture, in which different clients render different screens, UI components and operational state, allowing a true multiplayer experience. Zellij has been doing much of this for years with its built-in multiplayer capabilities and client-agnostic plugin ecosystem. The creators of Rex present this as open to any program that implements their protocols or uses their client, through their libghostty integration. In practice and at the time of writing, both seem to be under their own control.

Rex also presents itself as an innovative fusion of protocol and presentation: a terminal presentation layer and a state-management and parsing solution in one. This prevents the infamous "double-parsing" issue with terminal multiplexers, where data streams from the pty are parsed once for the multiplexer's own state and again for the wrapping terminal's state. Zellij recently [released a built-in terminal](https://zellij.dev/news/terminal-inbox-session-previews/) that solves the double-parsing problem without the added architectural complexity. There have been many other similar solutions in the ecosystem for years, our favorite example is the much-underrated [WezTerm](https://github.com/wezterm/wezterm).

<!-- /bilingual:section -->

## 商业、社区与生态系统 / Business, community and the ecosystem

### 闭源，且没有公开的商业模式 / Closed-source, no stated business plan

<!-- bilingual:section -->
<!-- lang:zh -->

在撰写本文时，Rex 是一个闭源终端，没有任何官方公开的商业模式。它的用户被要求在自己的机器上安装一个不透明的应用程序，却不知道自己在其创造者的盈利模型中将扮演什么角色。虽然有过 Rex 将永远免费、不收集遥测数据的承诺，但在不了解其母公司打算如何盈利的情况下，这些承诺是苍白无力的。对于通过浏览器沙箱安全访问的在线服务，这种风险是一回事；而对于在用户个人机器和服务器上日常运行的主力工具，则是完全不同的另一回事。

<!-- lang:en -->

Rex is, at the time of writing, a closed-source terminal with no officially stated business plan. Its users are being asked to install an opaque application on their machines without transparency about what role they will play in its creators' profit model. While there have been pledges that Rex will always remain free and collect no telemetry, these pledges fall short without an understanding of how its parent company plans to turn a profit. This sort of risk is one thing when dealing with an online service accessed through the safety of a browser sandbox, and quite another when dealing with a daily driver run on users' personal machines and servers.

<!-- /bilingual:section -->

### 首先要服务的是投资人 / There to serve investors first

<!-- bilingual:section -->
<!-- lang:zh -->

即使 Rex 的创造者决定开源他们的代码，他们的产品仍将是一家商业风投支持公司的产品：由雇员和利益相关者控制，对投资人负责——而投资人至少在某一天会期待投资回报。我们相信，与一个真正开源、由仁慈的基金会或社区赞助运营和资助的项目相比，这是一种本质上更糟糕的软件创造方式。Rex 构建在 libghostty 之上，libghostty 由一个非营利组织持有。但 libghostty 由唯一的最终决策者治理，而这位决策者同时也是在其之上构建 Rex 的公司的创始人[5](https://zellij.dev/news/rex-closed-source/#fn:5)。非营利结构能保护项目不被出售，却不能防止它被操纵方向。

<!-- lang:en -->

Even if the creators of Rex decide to open-source their code, their product will remain one created by a commercial, venture-capital-backed company: controlled by employees and stakeholders, and answerable to investors who will, at least some day, expect a return on their investment. We believe this is an inherently poor way of creating software compared to a truly open-source project run and funded either by a benevolent foundation or by sponsorships from its community. Rex is built on libghostty, which is owned by a non-profit. But libghostty is governed by a single final decision-maker who is also a founder of the company building Rex on top of it[5](https://zellij.dev/news/rex-closed-source/#fn:5). A non-profit structure protects a project from being sold, it does not keep it from being steered.

<!-- /bilingual:section -->

### 社区运营的项目珍视思想多样性，不需要主导任何市场 / Community-run projects value diversity of ideas and do not need to dominate any market

<!-- bilingual:section -->
<!-- lang:zh -->

风险投资建立在对超额回报的期待之上，这种期待会拉向主导市场，而不是分享市场。社区运营的项目没有这种压力：它们可以珍视解决方案与思想的多样性，而这些不必生活在同一把大伞之下。我们相信，我们在 Rex 和 Superlogical 身上看到的正是这种走向市场主导的压力——体现在产品如何针对现有工具进行定位，也体现在其创造者希望看到这些工具消失的公开表态[4](https://zellij.dev/news/rex-closed-source/#fn:4)。无论其创造者今天意图如何，即使他们开源了自己的产品，这些激励机制也不会消失。

我们相信 Superlogical 和 Rex 只会像其他风投资助的科技产品一样获得暂时的成功。我们将继续捍卫另一种选择：开放的、社区驱动的、对用户负责的软件。

<!-- lang:en -->

Venture capital is built on the expectation of outsized returns, and that expectation pulls toward dominating a market rather than sharing it. Community-run projects have no such pressure: they can value a diversity of solutions and ideas that don't need to live under the same umbrella. We believe the pressure toward market dominance is what we're seeing with Rex and Superlogical, in how the product is positioned against existing tools and in its creators' stated wish to see those tools disappear[4](https://zellij.dev/news/rex-closed-source/#fn:4). Whatever its creators intend today, and even if they open-source their product, those incentives will not go away.

We believe that Superlogical and Rex will succeed only temporarily, as other VC tech often does. We will continue to stand for the alternative: software that is open, community-driven and accountable to its users.

<!-- /bilingual:section -->

## 你可以做什么？ / What can you do?

<!-- bilingual:section -->
<!-- lang:zh -->

我们相信，保持生态系统自由、开源和社区驱动的最好方式是通过用户和开发者的选择：用户选择使用什么软件，开发者选择为哪些软件贡献劳动。Zellij 两者都能给你。

Zellij 能做 Rex 的所有基本功能，它是开源的，由社区开发。它面向新手和高级用户。今天，Zellij 提供：

- **Linux、macOS 和 Windows 上的内置终端**，也可以在你已经在用的任何终端里运行
- **带移动端界面的 Web 客户端**，让你可以从任何设备接入会话
- **多人协作会话**，每个用户有独立的光标
- **基于沙箱化 WebAssembly 的插件生态系统**，插件可以用多种语言编写
- **基于 OSC 7501 的注意力收件箱**，Claude Code、Codex、OpenCode 等工具开箱即用支持

**还有更多**：[5 分钟内上手](https://zellij.dev/tutorials/zellij-terminal/)。

试试看，欢迎把它带进你的工作流。如果你发现功能或能力上的缺口，告诉我们，并考虑通过自己开发或帮助我们来为项目做贡献。如果你希望看到 Zellij 保持独立和社区资助，请考虑[支持它的开发](https://github.com/sponsors/imsnif)。

我们很期待在这里见到你。

<!-- lang:en -->

We believe the best way to keep our ecosystem free, open-source and community-driven is through user and developer choice: user choice in the software we use, and developer choice in the software to which we contribute our labor. Zellij offers you both.

Zellij does everything fundamental Rex does, is open-source and is developed by its community. It is geared toward beginners and power-users alike. Today, Zellij offers:

- **A built-in terminal on Linux, macOS and Windows**, which can also run inside any terminal you already use
- **A web client with a mobile interface**, so you can reach your sessions from any device
- **Multiplayer sessions**, with an independent cursor for each user
- **A plugin ecosystem** built on sandboxed WebAssembly, so plugins can be written in many languages
- **An attention inbox** built on OSC 7501, supported out of the box by Claude Code, Codex, OpenCode and others

**And much more**: [become productive in under 5 minutes](https://zellij.dev/tutorials/zellij-terminal/).

Try it, and welcome it into your workflow. If you find gaps in features or capabilities, let us know, and consider contributing to the project by developing them yourself or helping us do so. If you'd like to see Zellij remain independent and community-funded, please consider [supporting its development](https://github.com/sponsors/imsnif).

We would love to see you around.

<!-- /bilingual:section -->

## 注释 / Footnotes

<!-- bilingual:section -->
<!-- lang:zh -->

1. [https://x.com/mitchellh/status/2082936029426892960](https://x.com/mitchellh/status/2082936029426892960)
2. [https://x.com/mitchellh/status/2095218879714996629](https://x.com/mitchellh/status/2095218879714996629)（该帖提出的两个问题已在 Zellij 0.46 中解决。我们欢迎今后在我们的 issue tracker 上收到这类报告。）
3. [https://x.com/mitchellh/status/2128264539456278960](https://x.com/mitchellh/status/2128264539456278960)
4. [https://www.youtube.com/watch?v=o-qtso47ECk&t=117s](https://www.youtube.com/watch?v=o-qtso47ECk&t=117s)
5. [https://ghostty.org/docs/sponsor#governance-and-licensing](https://ghostty.org/docs/sponsor#governance-and-licensing)

<!-- lang:en -->

1. [https://x.com/mitchellh/status/2082936029426892960](https://x.com/mitchellh/status/2082936029426892960)
2. [https://x.com/mitchellh/status/2095218879714996629](https://x.com/mitchellh/status/2095218879714996629) (The two issues raised in this thread have been addressed in Zellij 0.46. We welcome such reports on our issue tracker in the future.)
3. [https://x.com/mitchellh/status/2128264539456278960](https://x.com/mitchellh/status/2128264539456278960)
4. [https://www.youtube.com/watch?v=o-qtso47ECk&t=117s](https://www.youtube.com/watch?v=o-qtso47ECk&t=117s)
5. [https://ghostty.org/docs/sponsor#governance-and-licensing](https://ghostty.org/docs/sponsor#governance-and-licensing)

<!-- /bilingual:section -->
