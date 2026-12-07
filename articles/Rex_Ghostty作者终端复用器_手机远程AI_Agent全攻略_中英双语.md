# Rex：Ghostty 作者的免费终端复用器，手机丝滑远程控制 AI Coding Agent 全攻略（中英双语 / Bilingual）
- 原始链接：https://x.com/boss_leo_liu/status/2129081598176096670
- 作者：刘老板（赛博版）（@boss_leo_liu）
- 发布时间：2026-12-05
- X Article：有

---

![Rex 终端：Ghostty 作者的持久化复用器 / Rex terminal multiplexer hero](/halo-notes/articles/assets/rex-ghostty-harness/cover.jpg)

## 开篇 / Opening

<!-- bilingual:section -->

<!-- lang:zh -->

以前出门旅游或在外办事，想用手机远程看一眼家里 Mac 跑的代码，只能靠 UU 远程或 ToDesk 硬扛，把高分屏挤在 6 寸手机里双指放大，体验实在折磨。

但就在 2026 年 12 月 3 日，Ghostty 作者 Mitchell Hashimoto 带着新公司 Superlogical，把一款叫 Rex 的终端全面开放了，而且永久免费，无需登录账号，也没有任何遥测数据。

它直接把 libghostty 装进底座，把终端模拟器和持久化复用器合二为一，再通过原生手机端接管 Mac 上跑着的 Claude Code、Codex 和 Antigravity 等任意 AI Harness，人在外面敲两个字就能提交代码并推上生产。

这篇长文不吹概念，带你一次看清 iTerm2 vs Ghostty vs Rex 的真实边界，并附上实测跑通的 41 套主题与视觉调校 + ~/.config/rex/init.lua 完整配置模板 + iPhone 扫码与小火箭排坑全实录。

<!-- lang:en -->

In the past, when I was traveling or out taking care of errands, if I wanted to use my phone to remotely check on the code running on my Mac at home, I had no choice but to grit my teeth and use UU Remote or ToDesk—cramming a high-resolution display onto a 6-inch phone screen and pinch-zooming with two fingers. The experience was truly miserable.

But on December 3, 2026, Ghostty author Mitchell Hashimoto, together with his new company Superlogical, fully opened up a terminal called Rex. It is permanently free, requires no account login, and collects no telemetry data whatsoever.

It builds libghostty directly into its foundation, merging the terminal emulator and the persistent multiplexer into one. Through native mobile clients, it can then take over any AI Harness running on your Mac—Claude Code, Codex, Antigravity, and more—so that while you are out, you can type a couple of characters, submit code, and push it to production.

This long article does not hype concepts. It gives you a clear, one-shot look at the real boundaries between iTerm2, Ghostty, and Rex, and it includes a fully tested collection of 41 themes and visual tweaks, a complete `~/.config/rex/init.lua` configuration template, and a full record of iPhone QR-code scanning and Shadowrocket pitfalls.

<!-- /bilingual:section -->

![Rex 桌面端中的 Antigravity 智能体会话，含中文对话与底部状态栏 / Antigravity agent session running inside Rex with Chinese chat and status bar](/halo-notes/articles/assets/rex-ghostty-harness/img1.jpg)

---

## PART 1：先搞清楚一件事——Rex 和 iTerm2、Ghostty 到底是什么关系？ / PART 1: First, Get One Thing Straight—What Exactly Is the Relationship Between Rex, iTerm2, and Ghostty?

<!-- bilingual:section -->

<!-- lang:zh -->

很多开发者看到 Rex 的第一反应是懵的：

“我刚把 ~/.config/ghostty/config 调得明明白白，怎么作者转头又发了一个新终端？Ghostty 是要凉了吗？”

先吃一颗定心丸，Ghostty 不会凉，Rex 也不是 Ghostty 的简单换皮。

Ghostty 依然保持独立开源，专注做好“纯终端模拟器”。而 Superlogical（由 Mitchell Hashimoto 联合 HashiCorp 1 号员工 Jack Pearkes，以及前 Vercel 设计副总裁 Alasdair Monk、前 Poolside 设计师 Hector Simpson 创立）做 Rex，盯上的是另一个层级，也就是“为所有工作而生的复用器（The multiplexer for all work）”。

要看懂 Rex 为什么值得你花十分钟研究，最好的办法是把 iTerm2、Ghostty、Rex 放在同一张演进坐标轴上对比。

<!-- lang:en -->

Many developers’ first reaction when they see Rex is confusion:

“I just finished tuning `~/.config/ghostty/config` exactly the way I want it. Why has the author suddenly turned around and released a new terminal? Is Ghostty about to die?”

First, rest easy: Ghostty is not going to die, and Rex is not merely a reskin of Ghostty.

Ghostty remains independently open source and focused on being an excellent “pure terminal emulator.” Superlogical—founded by Mitchell Hashimoto together with HashiCorp employee No. 1 Jack Pearkes, former Vercel VP of Design Alasdair Monk, and former Poolside designer Hector Simpson—built Rex to target a different layer: “the multiplexer for all work.”

The best way to understand why Rex deserves ten minutes of your attention is to place iTerm2, Ghostty, and Rex on the same evolutionary axis and compare them.

<!-- /bilingual:section -->

---

## 1. 第一代全能王者：iTerm2（为什么大家开始离开它？） / 1. The First-Generation All-Powerful King: iTerm2 (Why Are People Starting to Leave It?)

<!-- bilingual:section -->

<!-- lang:zh -->

iTerm2 统治了 macOS 开发者桌面十多年，它几乎什么都有：既有 Profiles 和 Triggers，也配齐了 Shell 历史回放与图形化配置面板，生态相当成熟稳定。

但在 2026 年的工作流里，它的两个历史包袱越来越明显：

- 高吞吐渲染吃力：当你在三个分屏里同时跑 Claude Code、编译日志和前端 HMR 时，海量高频流式输出很容易让 iTerm2 掉帧甚至出现输入粘滞。

- 架构绑定“单机单窗口”：窗口一关，进程就挂。为了保活，你必须在里面再套一层 tmux，从此陷入套娃地狱，滚动条失灵，鼠标选中复制很别扭，连系统剪贴板都不通。

<!-- lang:en -->

iTerm2 dominated macOS developer desktops for more than a decade. It has almost everything: Profiles and Triggers, shell history replay, and a graphical configuration panel, all backed by a mature and stable ecosystem.

But in 2026 workflows, two of its historical burdens are becoming increasingly obvious:

- High-throughput rendering struggles: when you run Claude Code, build logs, and frontend HMR simultaneously across three split panes, massive volumes of high-frequency streaming output can easily make iTerm2 drop frames or even develop sticky, laggy input.

- Its architecture is bound to “one machine, one window”: close the window and the process dies. To keep things alive, you have to nest another layer of tmux inside it, descending into matryoshka-doll hell: broken scrollbars, awkward mouse selection and copying, and no proper integration with the system clipboard.

<!-- /bilingual:section -->

---

## 2. 第二代极速新星：Ghostty（它解决了什么，没解决什么？） / 2. The Second-Generation Speed Star: Ghostty (What Did It Solve, and What Did It Not?)

<!-- bilingual:section -->

<!-- lang:zh -->

Ghostty 凭什么在知乎和 GitHub 上成为爆款？

因为它用 Zig + 原生平台渲染（macOS 上是 Metal）把“终端模拟器”这件事做到了极致。应用几乎秒开，几十万行日志滚动照样丝滑，配置精简到只留一个纯文本 config，对原生 macOS 窗口和字体渲染也极其讲究。

但 Mitchell Hashimoto 自己也最清楚 Ghostty 的边界。Ghostty 本质上依然是一个纯粹的 Terminal Emulator。

它解决的是“单机上把字画得又快又好看”，但碰到下面这些 2026 年的日常场景，Ghostty 就帮不了你：

- 电脑重启或升级一下软件，开着的 6 个项目窗口和 Claude Code 对话全散架了；

- 代码跑在公司 Linux 开发机、云端 GPU 盒子或家里 Homelab 上，每次都要手敲 SSH + tmux attach；

- 同时放出去 4 个 Coding Agent 干活，你根本不知道哪一个卡在“请求执行权限”上等你点头，只能一个个 Tab 切过去肉眼排查；

- 下楼拿个外卖，想在手机上顺手给卡住的 Agent 点个确认，无从下手。

<!-- lang:en -->

Why did Ghostty become such a hit on Zhihu and GitHub?

Because it uses Zig plus native platform rendering—Metal on macOS—to push the idea of a “terminal emulator” to its limit. The app launches almost instantly, scrolling through hundreds of thousands of log lines remains silky smooth, the configuration is pared down to a single plain-text config file, and enormous care has gone into native macOS window behavior and font rendering.

But Mitchell Hashimoto himself understands Ghostty’s boundaries better than anyone. At its core, Ghostty is still a pure terminal emulator.

What it solves is “drawing characters fast and beautifully on a single machine.” But when you run into the following everyday scenarios in 2026, Ghostty cannot help you:

- Your computer restarts, or you upgrade some software, and the six project windows you had open—along with their Claude Code conversations—all fall apart;

- Your code runs on a company Linux development machine, a cloud GPU box, or your home Homelab, and every time you have to manually type SSH plus `tmux attach`;

- You have four coding agents working simultaneously, and you have no idea which one is stuck at “requesting execution permission,” waiting for your approval. You can only switch through the tabs one by one and inspect them visually;

- You go downstairs to pick up a food delivery and want to use your phone to quickly confirm a stuck agent’s prompt—but there is no way to do it.

<!-- /bilingual:section -->

---

## 3. 第三代新物种：Rex = libghostty 渲染内核 + 持久化复用器 + Agent 控制平面 / 3. The Third-Generation New Species: Rex = libghostty Rendering Core + Persistent Multiplexer + Agent Control Plane

<!-- bilingual:section -->

<!-- lang:zh -->

这就是 Rex 切入的位置。

Rex 直接复用了 MIT 协议的 libghostty 作为底层渲染核心，所以你在 Ghostty 里迷恋的极速按键响应、字形渲染和低延迟，Rex 原封不动全继承了。

在此之上，它做了一次彻底的架构拆解（Client-Server Split）：

- 后台的 Rex Server：真正持有你的所有 Session（会话）、Window（标签页）和 Block（窗格），跑在你的 Mac 本地，或者跑在远端的 Linux / FreeBSD / Windows 服务器上。

- 前台的 Rex Client：只是一个原生视图壳（目前已有 macOS、iPhone/iPad 原生 App，Windows 客户端处于 Alpha，Linux 与 Android 客户端在开发中）。

这意味着什么？

你直接 Cmd+Q 退出 Rex，甚至合上 Mac 换到 iPad 上打开，刚才跑着的编译任务、日志流和 AI Agent 纹丝不动，所有历史滚动记录原样接续。而且滚动和框选都走系统原生体验，还能直接跨机器复制文本和图片，完全没有 tmux 那些反人类割裂感。

<!-- lang:en -->

This is exactly where Rex comes in.

Rex directly reuses the MIT-licensed libghostty as its underlying rendering core, so the instantaneous key response, glyph rendering, and low latency you love in Ghostty are inherited by Rex intact.

On top of that, it carries out a thorough architectural split—a client-server split:

- The backend Rex Server: this is what actually holds all of your sessions, windows, and blocks. It can run locally on your Mac, or on a remote Linux, FreeBSD, or Windows server.

- The frontend Rex Client: this is just a native viewing shell. Native macOS and iPhone/iPad apps are already available, the Windows client is in alpha, and Linux and Android clients are in development.

What does that mean?

You can quit Rex directly with Cmd+Q, or even close your Mac and open it on an iPad instead, and the compilation tasks, log streams, and AI agents that were just running remain completely undisturbed. Every bit of scrollback continues exactly where it left off. Scrolling and text selection use the system-native experience, and you can copy text and images directly across machines—without any of tmux’s inhuman, fragmented feel.

<!-- /bilingual:section -->

---

## 一张表看懂 iTerm2 vs Ghostty vs Rex / Understand iTerm2 vs Ghostty vs Rex in One Table

<!-- bilingual:section -->

<!-- lang:zh -->

下面这张表对比 iTerm2、Ghostty 和 Rex。

<!-- lang:en -->

The table below compares iTerm2, Ghostty, and Rex.

<!-- /bilingual:section -->

| 对比维度 | iTerm2 | Ghostty | Rex (Superlogical) |
| :--- | :--- | :--- | :--- |
| **核心定位** | 全能型传统终端模拟器 | 极致性能开源终端模拟器 | `libghostty` 底座 + 原生持久化复用器 + Agent 控制台 |
| **渲染与速度** | 成熟但高频大吞吐易掉帧 | Zig + GPU 加速，极速流畅 | 复用 `libghostty`，流式输出下按键依然瞬时响应 |
| **架构模式** | 单体应用（关窗即杀进程） | 单体应用（需外挂 tmux 保活） | **Client-Server 分离**（关 App 不丢进程，服务端重启还能自动恢复程序） |
| **多端与远程** | 仅 macOS，靠传统 SSH | macOS / Linux，靠传统 SSH | macOS + iOS/iPadOS 原生 App；Server 支持 Linux/FreeBSD/Windows；内置 **SSH + Tailscale** |
| **AI Agent 适配** | 无原生协议，靠人工盯屏 | 无原生协议，靠第三方脚本 | 原生 **OSC 7501 状态协议** + **Activity Mode 监管** + 一键 `rex skill setup` |
| **配置与主题** | 庞大 GUI 面板，`.itermcolors` | 纯文本 `~/.config/ghostty/config` | **GUI 管视觉与 41 套主题（可一键导入 Ghostty/iTerm2 主题）+ Lua `init.lua` 管键位与自动化** |
| **开源与费用** | 开源免费 | 开源免费（非营利运作） | **永久免费、无账号、零遥测**（商业公司出品，非开源） |
| **当前门槛/局限** | 仅 macOS | 无内置持久化复用器 | 需 **macOS 15+ / iOS 18+**；Linux 桌面端与 Windows 正式版尚在推进中 |

---

## 客观选型建议 / Objective Selection Advice

<!-- bilingual:section -->

<!-- lang:zh -->

> 客观选型建议：如果你在 Linux 桌面端主力办公、或者坚持纯开源且只爱 Ghostty + Zellij/tmux 的极简组合，Ghostty 依然是最强选择。
> 如果你的旧 Mac 停留在 macOS 14 及以下，或重度依赖 iTerm2 的 Triggers 生态，没必要硬换。
> 如果你是 macOS 15+ 开发者，日常同时开多个项目、连远程 Linux/Homelab、或者每天挂着 Claude Code / Codex / OpenCode 干活，Rex 基本就是为你量身定做的降维打击。

<!-- lang:en -->

> Objective selection advice: if your primary work environment is the Linux desktop, or if you insist on pure open source and only love the minimalist combination of Ghostty + Zellij/tmux, Ghostty is still the strongest choice.
> If your older Mac is still on macOS 14 or below, or if you heavily depend on iTerm2’s Triggers ecosystem, there is no need to force yourself to switch.
> If you are a macOS 15+ developer who routinely keeps multiple projects open at once, connects to remote Linux machines or a Homelab, or spends every day working with Claude Code, Codex, or OpenCode running in the background, Rex is essentially an overwhelming upgrade tailor-made for you.

<!-- /bilingual:section -->

![Rex 架构图：客户端经 Tailscale/SSH 连接本地与远程服务器 / Rex architecture diagram: clients connect to local and remote servers via Tailscale or SSH](/halo-notes/articles/assets/rex-ghostty-harness/img2.jpg)

---

## PART 2：除了架构，Rex 真正让人“回不去”的 4 个杀手锏 / PART 2: Beyond the Architecture, Rex's 4 Killer Features That Make It Impossible to Go Back

<!-- bilingual:section -->

<!-- lang:zh -->

公测两个月发出近 14 万份邀请、沉淀出数万日活开发者，Rex 靠的绝对不只是“Mitchell Hashimoto 光环”。以下几个能力，用过一次就会明显感觉到代差：

<!-- lang:en -->

In just two months of public beta, Rex sent out nearly 140,000 invites and built a base of tens of thousands of daily active developers — and that's absolutely not just thanks to the "Mitchell Hashimoto halo." The following capabilities make the generational gap obvious after a single use:

<!-- /bilingual:section -->

---

## 1. Activity Mode + OSC 7501：多路 AI Agent 的“空中交通管制塔” / 1. Activity Mode + OSC 7501: An "Air Traffic Control Tower" for Multiple AI Agents

<!-- bilingual:section -->

<!-- lang:zh -->

以前同时开 4 个 Claude Code 改不同模块，写提示词还在其次，真正费神的是反复切窗口检查谁跑完了、谁卡在权限确认上。

Superlogical 干脆推出了一套开放终端协议，叫作 Program Status Protocol（OSC 7501）。运行在终端里的程序可以直接向终端汇报结构化状态：

- working（运行中，甚至可带 0–100% 进度扇形）

- blocked（卡住等你，细分为 permission 权限确认、question 等待回答、auth 需要登录）

- done（已完工，结果等你验收）

- error（报错中断）

在 Rex 里，这些状态既会汇聚到 Activity Mode 和侧边栏标签徽章里，也会通过 macOS 系统通知、Dock 红色角标和提示音提醒你。哪个 Agent 需要你批准一条命令，它的标签会跳动提醒，点一下直接瞬移到对应窗格。

更绝的是，官方把接入做成了一行命令：

<!-- lang:en -->

In the past, running 4 Claude Code instances at once to work on different modules meant that writing prompts was the easy part — the real drain was constantly switching windows to check which one had finished and which one was stuck waiting on a permission confirmation.

Superlogical simply went ahead and created an open terminal protocol called the Program Status Protocol (OSC 7501). Programs running inside the terminal can directly report structured status to the terminal:

- working (running, can even carry a 0–100% progress pie)

- blocked (stuck waiting for you, subdivided into permission confirmation, question awaiting an answer, and auth requiring login)

- done (finished, results awaiting your review)

- error (interrupted by an error)

In Rex, these statuses are aggregated into Activity Mode and the sidebar tab badges, and they also reach you through macOS system notifications, Dock red badges, and alert sounds. When an agent needs you to approve a command, its tab pulses to alert you — one click teleports you straight to the corresponding pane.

Even better, the official integration is a single command:

<!-- /bilingual:section -->

```bash
# 在命令行执行，或在命令面板 (Shift+Cmd+P) 搜索 "Install Rex for Agents"
rex skill setup
```

## 接入后的闭环 / The Closed Loop After Setup

<!-- bilingual:section -->

<!-- lang:zh -->

执行后，Rex 会自动扫描本机已安装的 Claude Code、Codex、OpenCode、Pi，一键装好专属 Skill 和 Session Hooks。装完之后，你甚至可以直接对 Claude Code 说：

> “在旁边开个分屏跑测试，等跑完把报错读出来顺手修了。”

Agent 会自己调用 rex run、rex wait、rex capture 和 rex send 完成整套闭环，不需要脆弱的屏幕正则抓取。

<!-- lang:en -->

After running it, Rex automatically scans the machine for installed Claude Code, Codex, OpenCode, and Pi, and installs the dedicated Skills and Session Hooks in one click. Once installed, you can even say directly to Claude Code:

> "Open a split next to this one, run the tests, and when they finish, read the errors and fix them along the way."

The agent will call rex run, rex wait, rex capture, and rex send on its own to complete the entire closed loop — no fragile screen-scraping regex required.

<!-- /bilingual:section -->

![Rex 移动端风格的任务列表，并行管理多个 AI 编程会话 / Mobile-style task list in Rex managing multiple parallel AI coding sessions](/halo-notes/articles/assets/rex-ghostty-harness/img3.jpg)

---

## 2. Program Resume：连电脑重启，Claude Code 都能回到原对话 / 2. Program Resume: Even After a Reboot, Claude Code Returns to the Same Conversation

<!-- bilingual:section -->

<!-- lang:zh -->

普通复用器能保活，前提是机器没重启。一旦系统更新重启或者服务端升级重启，tmux 里的所有会话默认也会灰飞烟灭。

Rex 设计了第二套开放协议，叫作 Program Resume Protocol。

当你重启 Rex Server 或重启电脑后，它不仅能还原所有 Session、Tab、Pane 布局和工作目录，还会结合你在 init.lua 里写的信任规则（Resume Rules），把支持该协议的程序精准拉起。

比如你之前在某个分屏里跑着 claude --model opus，重启后 Rex 会自动在该目录执行 claude --resume <uuid> --model opus，直接回到中断前的同一段对话。你甚至可以在配置里精细控制安全策略，例如允许恢复会话，但强制剥离危险参数（下文配置篇直接给代码）。

<!-- lang:en -->

Ordinary multiplexers can keep sessions alive — as long as the machine doesn't reboot. Once a system update reboots the machine or a server upgrade restarts it, all the sessions in tmux go up in smoke by default.

Rex designed a second open protocol called the Program Resume Protocol.

When you restart the Rex Server or reboot the computer, it not only restores all Sessions, Tabs, Pane layouts, and working directories — it also uses the trust rules (Resume Rules) you wrote in init.lua to precisely relaunch programs that support the protocol.

For example, if you previously had claude --model opus running in some split, after a reboot Rex will automatically execute claude --resume <uuid> --model opus in that directory, taking you straight back to the exact same conversation you were in before the interruption. You can even fine-tune the security policy in your config — for instance, allowing session resumption but forcibly stripping dangerous arguments (the configuration chapter below gives the code directly).

<!-- /bilingual:section -->

---

## 3. Make any machine feel like localhost：SSH + 内置 Tailscale + 手机端无缝接力 / 3. Make Any Machine Feel Like localhost: SSH + Built-in Tailscale + Seamless Mobile Handoff

<!-- bilingual:section -->

<!-- lang:zh -->

如果你有云端 Linux 开发机或家里放了一台 Linux 小主机，只需在远端跑一行官方脚本装上 Rex Server：

<!-- lang:en -->

If you have a cloud Linux dev machine or a small Linux box at home, you only need to run a single official script on the remote machine to install Rex Server:

<!-- /bilingual:section -->

```bash
# Linux (支持 x86-64 / ARM64，也提供 NixOS 模块)
curl -fsSL https://pkgs.superlogical.com/rex/install.sh | sh

```

## 连接远端与手机接管 / Connecting to Remote Hosts and Handing Off to Your Phone

<!-- bilingual:section -->

<!-- lang:zh -->

然后在 Mac 版 Rex 里点击 Add Remote Host…，直接填入 ssh://user@your-server（自动复用你本机的 ~/.ssh/config 以及 1Password / Secretive 等 SSH Agent），或者开启内置 Tailscale。

注意，这里的 Tailscale 是内置在 Rex 里的。哪怕你的 iPhone 上没装 Tailscale 客户端，甚至用的是自建的 Headscale 控制服务器，也能直接在 Rex 里登录组网，在 Mac 端打开 Pair Device with QR Code… 扫个码，手机瞬间接管你 Mac 和远端服务器上的所有终端。

再加上通用剪贴板（Universal Clipboard），在远端机器复制文字甚至图片，切回本地直接 Cmd+V，这台远端机器真的用出了 localhost 的错觉。

<!-- lang:en -->

Then, in the Mac version of Rex, click Add Remote Host… and simply enter ssh://user@your-server (it automatically reuses your local ~/.ssh/config and SSH agents like 1Password / Secretive), or enable the built-in Tailscale.

Note: Tailscale here is built into Rex itself. Even if your iPhone doesn't have the Tailscale client installed — even if you're using a self-hosted Headscale control server — you can log in and join the network directly inside Rex. Open Pair Device with QR Code… on the Mac, scan the code, and your phone instantly takes over all the terminals on your Mac and remote servers.

Add Universal Clipboard to the mix: copy text or even images on the remote machine, switch back to local and hit Cmd+V — this remote machine genuinely creates the illusion of localhost.

<!-- /bilingual:section -->

---

## 4. 一切皆可编程的 rex CLI 与 rex do / 4. The Fully Programmable rex CLI and rex do

<!-- bilingual:section -->

<!-- lang:zh -->

除了给人用，Rex 天生就是给脚本和 CI 驱动的。看一眼官方的五连招，懂自动化的人一眼就能看出威力：

<!-- lang:en -->

Besides being for humans, Rex is born to be driven by scripts and CI. One look at the official five-move combo and anyone who knows automation can immediately see its power:

<!-- /bilingual:section -->

```bash

# 1. 在下方新分屏里启动测试，并打上标签 "tests"
rex run --label tests --split=below -- make test
# 2. 阻塞等待它执行结束，并直接拿到真实退出码
rex wait tests; echo $?
# 3. 直接读取该窗格的屏幕与历史回滚输出
rex capture -b tests | grep -- '--- FAIL'
# 4. 往名为 "codex" 的窗格里自动输入指令
rex send -b codex $'api/sync is failing. Fix it.\n'
# 5. 实时订阅服务端事件流（支持 --json 输出）
rex events -s api

```

## 串成自动化流水线 / Chaining It Into a Fully Automated Pipeline

<!-- bilingual:section -->

<!-- lang:zh -->

把这几条命令串进 Shell 脚本，或者用 rex do 跑一段 Lua 脚本，你就能搭出一条全自动流水线。测试一挂就自动截取日志，接着唤醒另一个分屏里的 Agent 修 Bug，修完再自动重跑测试。

<!-- lang:en -->

Chain these commands into a shell script, or run a Lua script with rex do, and you can build a fully automated pipeline: the moment tests fail, logs are captured automatically, then an agent in another split is woken up to fix the bug, and once fixed, the tests are rerun automatically.

<!-- /bilingual:section -->

---

## PART 3：颜值即生产力——Rex 主题、材质与视觉调校全攻略 / PART 3: Beauty Is Productivity — A Complete Guide to Rex Themes, Materials, and Visual Tuning

<!-- bilingual:section -->

<!-- lang:zh -->

像当年大家折腾 Ghostty 一样，终端是每天盯 8 小时以上的工具，好不好看、护不护眼，以及字清不清晰，直接决定你愿不愿意切过来。

Rex 在视觉设计上有前 Vercel 设计副总裁和 Poolside 设计师亲自操刀，它和 Ghostty 有一个显著区别：

> Ghostty 把所有外观参数都塞进纯文本文件；Rex 则把主题配色、窗口材质和字体视觉全部做进了带实时预览的原生 macOS 设置面板（Cmd+,），把键位和工作流逻辑留给 init.lua。

这套分工用起来非常舒服。调透明度、看字体粗细，或者切换主题配色，再也不用“改数字 → 保存 → 重载 → 嫌丑再改”。

<!-- lang:en -->

Just like everyone tinkered with Ghostty back in the day, a terminal is a tool you stare at for 8+ hours a day — whether it looks good, whether it's easy on the eyes, and whether the text is crisp directly determines whether you're willing to switch to it.

Rex's visual design was personally crafted by a former Vercel VP of Design and a Poolside designer, and it has one significant difference from Ghostty:

> Ghostty stuffs all appearance parameters into a plain-text file; Rex builds theme colors, window materials, and font visuals entirely into a native macOS settings panel (Cmd+,) with live preview, leaving keybindings and workflow logic to init.lua.

This division of labor is very comfortable in practice. Adjusting transparency, checking font weights, or switching theme colors no longer requires the "change a number → save → reload → hate it and change it again" cycle.

<!-- /bilingual:section -->

---

## 1. 主题系统：41 套内置精品 + 一键导入 Ghostty / iTerm2 配色 / 1. Theme System: 41 Built-in Themes + One-Click Import of Ghostty / iTerm2 Color Schemes

<!-- bilingual:section -->

<!-- lang:zh -->

打开 Settings > Themes，你会发现 Rex 非常懂视觉强迫症：

- 41 套内置主题（27 套暗色 + 14 套亮色）：支持 Light Mode 和 Dark Mode 分别指定独立配色，配合 Settings > Interface > Appearance 里的 Color scheme = Auto，白天黑夜自动无缝切换。

- 一键无痛迁移老主题：在 Settings > Themes > Import Theme 里，直接支持导入 Ghostty 主题文件和 iTerm2 的 .itermcolors 文件！你在 Ghostty 爆款配置里最爱的 Kanagawa Wave、Tokyo Night、Catppuccin Mocha、Gruvbox、Dracula，一秒就能原样搬进 Rex。

- 灵魂开关 Tint with theme：在 Settings > Interface > Appearance 打开它，Rex 会自动提取当前主题的主色调，去柔和染色整个窗口材质、侧边栏和标签页，彻底消除“上面白条标题栏 + 下面黑框终端”的割裂感。

<!-- lang:en -->

Open Settings > Themes and you'll find that Rex truly understands visual perfectionists:

- 41 built-in themes (27 dark + 14 light): you can specify separate color schemes for Light Mode and Dark Mode, and combined with Color scheme = Auto under Settings > Interface > Appearance, it switches seamlessly between day and night automatically.

- Painless one-click migration of your old themes: under Settings > Themes > Import Theme, you can directly import Ghostty theme files and iTerm2 .itermcolors files! Your favorites from popular Ghostty configs — Kanagawa Wave, Tokyo Night, Catppuccin Mocha, Gruvbox, Dracula — can be moved into Rex exactly as they were, in a second.

- The soulful toggle Tint with theme: turn it on under Settings > Interface > Appearance, and Rex automatically extracts the dominant color of the current theme to gently tint the entire window material, sidebar, and tabs — completely eliminating the jarring "white title bar on top + black terminal below" disconnect.

<!-- /bilingual:section -->

![Rex 多标签分屏界面：Claude Code、Vite 与 Vercel 部署并存 / Rex tabbed split view with Claude Code, Vite dev server and Vercel deploy panes](/halo-notes/articles/assets/rex-ghostty-harness/img4.jpg)

---

## 2. 材质与光影：把 Liquid Glass 和光标拖尾调到刚刚好 / 2. Materials and Lighting: Dialing Liquid Glass and Cursor Trails in Just Right

<!-- bilingual:section -->

<!-- lang:zh -->

以前在 Ghostty 里，大家为了实现毛玻璃通透感，要调 background-opacity 和 macos-titlebar-style = transparent。想折腾丝滑光标拖尾，还得满 GitHub 找第三方 Shadertoy .glsl 文件塞进 custom-shader。

在 Rex 里，这些全都是原生一等公民：

- 界面材质（Settings > Interface > Appearance）：提供 Glass（Liquid Glass 液态玻璃） 和 Classic 两种基础风格。
点开下方的 Advanced customization，可以分别微调四个滑块：Window transparency（透明度）、Background blur（背景模糊半径）、Background saturation（饱和度）、Background brightness（明暗度），以及 Specular highlights（窗口与窗格边缘的微弱高光质感）。
实操建议：日常写代码建议保持高可读性，透明感点到为止，开启高模糊度 + 轻微降暗，既有玻璃呼吸感又绝不干扰代码阅读。

- 原生光标 Shader（Settings > Terminal > Cursor）：光标形状推荐 Bar（竖线），开启 Cursor shaders，直接在内置预设里挑选 Warp / Comet / Blaze 等拖尾动效，切屏、跳行时视线追踪极度舒适，再也不用折腾外部着色器文件。

- 颜色保真与护眼（Settings > Terminal > Colors）：强烈建议打开 Use Display P3 color space（对应 Ghostty 的 window-colorspace = display-p3），Mac 屏幕下的色彩层次立刻通透一截。
打开 Improve text contrast，自动校正暗色背景下某些难以辨认的暗蓝/暗黄文字，阅读日志极其护眼。

<!-- lang:en -->

Back in Ghostty, achieving that frosted-glass transparency meant tweaking `background-opacity` and `macos-titlebar-style = transparent`. And if you wanted silky cursor trails, you had to scour GitHub for third-party Shadertoy .glsl files to stuff into `custom-shader`.

In Rex, all of these are native first-class citizens:

- Interface material (Settings > Interface > Appearance): two base styles are offered — Glass (Liquid Glass) and Classic.
Open Advanced customization below and you can individually fine-tune four sliders: Window transparency, Background blur (blur radius), Background saturation, and Background brightness, plus Specular highlights (the subtle glossy highlights along window and pane edges).
Practical advice: for everyday coding, keep readability high and go easy on transparency — enable high blur plus a slight darkening, giving you that glassy breathing feel without ever interfering with reading code.

- Native cursor shaders (Settings > Terminal > Cursor): the Bar cursor shape is recommended. Turn on Cursor shaders and pick trail effects like Warp / Comet / Blaze directly from the built-in presets — tracking your cursor across screen switches and line jumps becomes extremely comfortable, and you'll never fiddle with external shader files again.

- Color fidelity and eye comfort (Settings > Terminal > Colors): it's strongly recommended to enable Use Display P3 color space (equivalent to Ghostty's `window-colorspace = display-p3`) — color depth on a Mac screen instantly becomes noticeably more vivid.
Turn on Improve text contrast to automatically correct hard-to-read dark blue/dark yellow text on dark backgrounds — extremely easy on the eyes when reading logs.

<!-- /bilingual:section -->

---

## 3. 字体与中文排版：照抄这套就对了 / 3. Fonts and Chinese Typography: Just Copy This Setup

<!-- bilingual:section -->

<!-- lang:zh -->

中文开发者最容易踩的坑，就是英文字体很漂亮，中文字却发虚，Yazi 或 Starship 的图标还动不动变方块。

打开 Settings > Terminal > Typography 和 Advanced Font Settings，推荐直接上这套黄金参数：

- 首选字体：Maple Mono NF CN（中英文 2:1 完美对齐 + 内置 Nerd Font 图标 + 极客感斜体连字，目前中文终端第一梯队）
备选：JetBrainsMono Nerd Font、Fira Code Nerd Font

- 字号与行高：字号选 14–15pt，适当调高 Line height（等价于 Ghostty 里经典的 adjust-cell-height = 6），代码呼吸感瞬间拉开。

- 高级字体项：Ligatures（连字）：开启（让 ->、!=、=== 渲染成优雅符号）
Font smoothing（字体平滑/加粗，对应 Ghostty 的 font-thicken）：在 Retina 屏暗色主题下开启，笔画更扎实不发飘
Fallback fonts（回退字体）：如果你选了纯英文 Nerd Font，在这里按顺序指定中文字体（如 PingFang SC / Sarasa Term SC）和 Emoji，彻底告别缺字豆腐块

<!-- lang:en -->

The pitfall Chinese developers hit most often: the Latin glyphs look beautiful, but the Chinese characters render blurry, and Yazi or Starship icons keep turning into tofu boxes.

Open Settings > Terminal > Typography and Advanced Font Settings, and go straight with this golden set of parameters:

- First-choice font: Maple Mono NF CN (perfect 2:1 Chinese-English alignment + built-in Nerd Font icons + geeky italic ligatures — currently top-tier for Chinese terminals)
Alternatives: JetBrainsMono Nerd Font, Fira Code Nerd Font

- Font size and line height: choose 14–15pt, and raise Line height a bit (equivalent to the classic `adjust-cell-height = 6` in Ghostty) — your code instantly gains breathing room.

- Advanced font options: Ligatures: on (so `->`, `!=`, `===` render as elegant symbols)
Font smoothing (corresponds to Ghostty's `font-thicken`): enable it on Retina screens with dark themes — strokes become more solid and less washed-out
Fallback fonts: if you picked a Latin-only Nerd Font, specify Chinese fonts here in order (e.g. PingFang SC / Sarasa Term SC) plus Emoji, and say goodbye to missing-glyph tofu boxes for good

<!-- /bilingual:section -->

---

## 4. 布局与极客细节：这几个开关一定要打开 / 4. Layout and Geeky Details: These Toggles Are Must-Enables

<!-- bilingual:section -->

<!-- lang:zh -->

- 侧边栏垂直标签（Settings > Interface > Toolbar）：把 Toolbar layout 放到 Left，完美契合多 Session + 多 Agent 状态监控。同时打开 Preserve width when resizing sidebar，折叠侧边栏时窗口不乱抖。

- 极简无打扰：把 Pane header behavior 设为 Show on hover，鼠标移过去才显示窗格标题栏。在 Interface > Panes > Inactive Panes 里稍微调低非聚焦窗格的 Content opacity，分屏四开时一眼就能锁定光标在哪。

- Quick Terminal（Quake 下拉终端，Settings > Interface > Quick Terminal）：录一个顺手的全局快捷键（如 `Ctrl+``），任意界面一键下拉终端。
两个封神细节：第一，它的 Host 可以直接选你的远端服务器。第二，勾选 Hide during screen sharing，开 Zoom / 腾讯会议共享屏幕或录屏时，这个下拉终端会自动隐身，再也不怕切出敏感环境变量社死！

- 触控板手势（Settings > Interface > Keyboard and Trackpad）：双指在窗格上向外张开直接 Zoom 放大当前窗格，双指捏合还原，用过一次就会上瘾。

<!-- lang:en -->

- Vertical sidebar tabs (Settings > Interface > Toolbar): set Toolbar layout to Left — a perfect fit for monitoring multiple Sessions + multiple Agents. Also enable Preserve width when resizing sidebar so the window doesn't jitter when collapsing the sidebar.

- Minimal and distraction-free: set Pane header behavior to Show on hover so pane title bars only appear when the mouse moves over them. Under Interface > Panes > Inactive Panes, slightly lower the Content opacity of unfocused panes — when running four splits, you can instantly spot where your cursor is.

- Quick Terminal (Quake-style drop-down terminal, Settings > Interface > Quick Terminal): record a handy global hotkey (e.g. `` Ctrl+` ``) and drop a terminal down from anywhere with one keystroke.
Two god-tier details: first, its Host can directly be your remote server. Second, check Hide during screen sharing — when you're sharing your screen or recording in Zoom / Tencent Meeting, this drop-down terminal automatically hides itself, so you'll never have the social death moment of flashing sensitive environment variables!

- Trackpad gestures (Settings > Interface > Keyboard and Trackpad): spreading two fingers outward on a pane directly Zooms the current pane, pinching restores it — one try and you're hooked.

<!-- /bilingual:section -->

![MacBook 上运行的 Rex，菜单栏显示 Rex 图标 / Rex running on a MacBook, icon visible in the macOS menu bar](/halo-notes/articles/assets/rex-ghostty-harness/img5.jpg)

---

## PART 4：核心实战——一份可直接抄走的 ~/.config/rex/init.lua / PART 4: The Core Hands-On — a Ready-to-Copy ~/.config/rex/init.lua

<!-- bilingual:section -->

<!-- lang:zh -->

聊完颜值，进入重头戏：配置文件。

Rex 的配置文件采用 Lua 5.1，默认路径在：

- macOS / Linux：~/.config/rex/init.lua（支持 $XDG_CONFIG_HOME）

- Windows：%AppData%\rex\init.lua

<!-- lang:en -->

Enough about looks — now for the main event: the configuration file.

Rex's config uses Lua 5.1, and lives at these default paths:

- macOS / Linux: ~/.config/rex/init.lua (supports $XDG_CONFIG_HOME)

- Windows: %AppData%\rex\init.lua

<!-- /bilingual:section -->

---

## 动手前先记 3 条铁律 / Three Iron Rules to Remember Before You Start

<!-- bilingual:section -->

<!-- lang:zh -->

1. 零配置也能用：Rex 默认已经内置了一套非常符合 macOS 直觉的快捷键（比如 Cmd+D 右分屏、Shift+Cmd+D 下分屏、Cmd+Enter 智能按长宽比最佳分屏、Opt+Cmd+方向键 切窗格、Cmd+K 切 Session、Cmd+T 新 Tab、Shift+Cmd+T 撤销刚关掉的窗格、Shift+Cmd+P 命令面板）。

2. 手动校验 + 热重载：Rex 目前不会自动监听文件改动，每次改完 init.lua，顺手跑两条命令（和 Ghostty 的 ghostty +validate-config 一样安心）：

3. 优先级规则：App 内手动修改的快捷键 > init.lua > 客户端默认快捷键。如果某条绑定没生效，先用 rex keymap 查一眼是不是在 App 设置里覆盖过。

<!-- lang:en -->

1. It works with zero configuration: Rex ships with a built-in set of shortcuts that feel very native to macOS (e.g. Cmd+D split right, Shift+Cmd+D split down, Cmd+Enter smart split by best aspect ratio, Opt+Cmd+arrow keys to switch panes, Cmd+K switch Session, Cmd+T new Tab, Shift+Cmd+T undo closing a pane, Shift+Cmd+P command palette).

2. Manual validation + hot reload: Rex doesn't yet watch the file for changes automatically, so after every edit to init.lua, run these commands as a habit (just as reassuring as Ghostty's `ghostty +validate-config`):

3. Priority rules: shortcuts manually changed inside the App > init.lua > client default shortcuts. If a binding doesn't take effect, first check with `rex keymap` whether it's been overridden in the App settings.

<!-- /bilingual:section -->

```bash
rex config check   # 语法与配置项静态检查
rex config reload  # 热重载，瞬间同步到所有已连接的客户端
rex keymap         # 查看当前生效的完整快捷键映射及源码行号
```

---

## 完整实战模板：~/.config/rex/init.lua / The Complete Practical Template: ~/.config/rex/init.lua

<!-- bilingual:section -->

<!-- lang:zh -->

下面这份配置把 Ghostty/iTerm2 习惯迁移 + tmux 按键序列 + 模态调窗（Key Modes）+ 自定义命令面板 UI + Claude Code 安全恢复策略 全部打包好了，你可以整份复制，按需注释掉不用的模块：

> 模块化小技巧：如果你的配置越来越长，可以直接在 ~/.config/rex/ 目录下拆出 keys.lua、actions.lua，在 init.lua 里用 require("keys") 和 require("actions") 引入，报错时会精确指明是哪个文件第几行写错了。

<!-- lang:en -->

The config below packages everything together — Ghostty/iTerm2 habit migration + tmux key sequences + modal window resizing (Key Modes) + custom command palette UI + Claude Code safe-resume policy. You can copy it wholesale and comment out the modules you don't need:

> Modularization tip: if your config keeps growing, you can split out keys.lua and actions.lua directly under ~/.config/rex/, then pull them into init.lua with `require("keys")` and `require("actions")` — errors will pinpoint exactly which file and which line went wrong.

<!-- /bilingual:section -->

```lua
-- ============================================================================
-- Rex Terminal - Practical init.lua Configuration
-- Path: ~/.config/rex/init.lua
-- Validate & Reload: rex config check && rex config reload
-- ============================================================================

-- ----------------------------------------------------------------------------
-- 1. iTerm2 / Ghostty 无痛迁移区
-- 注：Rex 默认已有 Cmd+D(右分屏)、Shift+Cmd+D(下分屏)、Cmd+T(新标签)、
--     Opt+Cmd+方向键(切换窗格)、Cmd+K(切换Session)、Cmd+Enter(智能分屏)
-- ----------------------------------------------------------------------------

-- 快速放大/还原当前窗格（对齐许多人的 Ghostty/iTerm2 肌肉记忆）
rex.bind("shift+cmd+f", "pane.zoom")

-- 快速切换左右标签页（与 Ghostty 常见配置保持一致）
rex.bind("shift+cmd+left", "client.tab.previous")
rex.bind("shift+cmd+right", "client.tab.next")

-- 如果你习惯用 Cmd+K 清屏而不是切换 Session，可以把下面两行取消注释：
-- rex.bind("cmd+k", "pane.send_key", { key = "ctrl+l" })
-- rex.bind("cmd+j", "session.switch")

-- ----------------------------------------------------------------------------
-- 2. tmux 老兵肌肉记忆区（Key Sequences 按键序列）
-- 配合 Settings > Terminal > Keyboard 开启 "Show key sequence hints"
-- 按下 Ctrl+B 后屏幕会自动弹出类似 Neovim which-key 的按键提示！
-- ----------------------------------------------------------------------------
rex.bind("ctrl+b>c", "client.tab.new")
rex.bind("ctrl+b>n", "client.tab.next")
rex.bind("ctrl+b>p", "client.tab.previous")
rex.bind("ctrl+b>shift+5", "pane.split", { direction = "right" }) -- %
rex.bind("ctrl+b>shift+'", "pane.split", { direction = "down" })  -- "
rex.bind("ctrl+b>z", "pane.zoom")
rex.bind("ctrl+b>x", "pane.close")
-- 连续按两次 Ctrl+B，把 Ctrl+B 透传给终端内程序（如 Vim/Emacs）
rex.bind("ctrl+b>ctrl+b", "pane.send_key", { key = "ctrl+b" })

-- ----------------------------------------------------------------------------
-- 3. 模态调窗（Key Modes）：按 Alt+Cmd+R 进入调尺寸模式，方向键连续微调，Esc 退出
-- ----------------------------------------------------------------------------
rex.bind("alt+cmd+r", "client.mode.enter", { name = "resize" })
rex.bind("resize/left",  "pane.resize", { direction = "left",  amount = 5 })
rex.bind("resize/right", "pane.resize", { direction = "right", amount = 5 })
rex.bind("resize/up",    "pane.resize", { direction = "up",    amount = 5 })
rex.bind("resize/down",  "pane.resize", { direction = "down",  amount = 5 })
-- 按住 Shift 步长放大到 15，精细与粗调兼得
rex.bind("resize/shift+left",  "pane.resize", { direction = "left",  amount = 15 })
rex.bind("resize/shift+right", "pane.resize", { direction = "right", amount = 15 })
rex.bind("resize/escape", "client.mode.exit")
rex.bind("resize/enter",  "client.mode.exit")

-- ----------------------------------------------------------------------------
-- 4. 进阶玩法：Custom Action + Custom UI（把原生命令面板变成你的效率启动器）
-- 这些自定义弹窗甚至会自动同步到连接的 iPhone / iPad 客户端！
-- ----------------------------------------------------------------------------

-- 示例 A：一键呼出弹窗输入分支名，自动在当前终端执行 git switch -c
rex.action {
  name = "git.new_branch",
  title = "Git: New Branch…",
  run = function(ctx, args)
    local name = rex.ui.input {
      title = "New Git Branch",
      placeholder = "feat/...",
      value = "feat/",
      confirm = "Create & Switch",
    }
    if name == nil or name == "" then return end

    rex.block.call("com.superlogical.terminal", "write", {
      data = "git switch -c " .. name .. "\r",
    })
  end,
}
rex.bind("alt+cmd+b", "git.new_branch")

-- 示例 B：常用项目快速选择器（替代手敲 cd，直接在新标签页打开对应目录）
rex.action {
  name = "project.open",
  title = "Open Project Tab…",
  run = function(ctx, args)
    local dir = rex.ui.pick {
      title = "Open Project",
      placeholder = "Filter projects...",
      items = {
        { id = "/Users/yourname/code/api",      title = "Backend API",  subtitle = "~/code/api",      icon = "server" },
        { id = "/Users/yourname/code/frontend", title = "Web Frontend", subtitle = "~/code/frontend", icon = "code" },
        { id = "/Users/yourname/code/notes",    title = "Tech Notes",   subtitle = "~/code/notes",    icon = "document" },
      },
    }
    if dir == nil then return end

    rex.session.new_window {
      layout = rex.layout.block {
        flavor = "com.superlogical.terminal.shell",
        options = { cwd = dir },
      },
    }
  end,
}
rex.bind("alt+cmd+o", "project.open")

-- ----------------------------------------------------------------------------
-- 5. 会话自动恢复安全边界（Resume Rules）
-- 服务器或电脑重启后，控制哪些目录/哪些参数允许自动拉起 AI Agent
-- ----------------------------------------------------------------------------

-- 仅允许在 ~/code 目录树下自动恢复 Claude Code 会话
rex.set("resume.trust.claude.dir", "~/code")

-- 极度推荐的安全策略：
-- 如果重启前你用 --dangerously-skip-permissions 跑了 Claude Code，
-- 自动恢复时用 "drop" 剥离掉该参数，让恢复后的会话重新开启权限确认！
rex.set("resume.trust.claude.flags.--dangerously-skip-permissions", "drop")

-- 如果你不希望某个 Agent 自动恢复，设为 false 即可
-- rex.set("resume.trust.codex", false)
```

![Rex 会话切换器：按主机分组，快捷键直达 / Rex session switcher grouped by host with keyboard shortcuts and remote host option](/halo-notes/articles/assets/rex-ghostty-harness/img6.jpg)

---

## PART 5：现代终端全家桶联动——Rex + Zoxide + Yazi + Zsh 避坑指南 / PART 5: The Modern Terminal Toolchain — Rex + Zoxide + Yazi + Zsh Pitfall Guide

<!-- bilingual:section -->

<!-- lang:zh -->

当年 Ghostty 的爆款配置之所以好用，是因为大家把终端配成了一套完整作战体系：高性能终端 + Zoxide（智能目录跳转）+ Yazi（极速文件管理器）+ Zsh/Starship。

这套黄金组合搬进 Rex 里几乎 100% 兼容，因为底层就是 libghostty（原生支持 Kitty Graphics Protocol 等现代协议，Yazi 的图片预览依然丝滑）。

你只需要用 Homebrew 补齐周边工具：

<!-- lang:en -->

The reason the wildly popular Ghostty setups worked so well back then was that everyone configured the terminal as a complete battle system: a high-performance terminal + Zoxide (smart directory jumping) + Yazi (blazing-fast file manager) + Zsh/Starship.

This golden combination is almost 100% compatible when moved into Rex, because the underlying foundation is libghostty (native support for modern protocols like the Kitty Graphics Protocol, so Yazi's image previews remain silky smooth).

You only need to fill in the surrounding tools with Homebrew:

<!-- /bilingual:section -->

```bash
brew install zoxide yazi starship ffmpegthumbnailer poppler
```

## / (continued)

<!-- bilingual:section -->

<!-- lang:zh -->

但切到 Rex 时，有一个极易踩坑的 ~/.zshrc 细节必须单独拎出来说：

<!-- lang:en -->

But when switching to Rex, there is one extremely easy-to-miss ~/.zshrc detail that must be called out separately:

<!-- /bilingual:section -->

---

## 避坑：PATH 别把 $REX_BIN_DIR 覆盖掉了！ / Pitfall: Don't Let PATH Overwrite $REX_BIN_DIR!

<!-- bilingual:section -->

<!-- lang:zh -->

Rex 打开每一个终端时，都会自动把当前服务端对应的 rex 可执行文件目录注入 PATH 最前面，同时设置环境变量 REX_BIN_DIR。

但很多人的 ~/.zshrc（尤其是用 Nix / nix-darwin 或手工重排过 PATH 的同学）会在启动脚本里重写 PATH，导致终端里敲 rex 提示找不到命令，或者调到了旧版本的 rex。

解决方法：在 ~/.zshrc 的最末尾加上这几行（同时附上 Yazi 退出自动切目录函数 y 和 Zoxide 初始化）：

<!-- lang:en -->

Whenever Rex opens a terminal, it automatically injects the directory of the rex executable corresponding to the current server at the front of PATH, and sets the environment variable REX_BIN_DIR.

But many people's ~/.zshrc (especially those using Nix / nix-darwin, or who have manually reordered PATH) rewrites PATH in the startup script, causing the terminal to report "command not found" when you type rex, or to invoke an old version of rex.

The fix: add these lines at the very end of ~/.zshrc (along with the Yazi auto-cd-on-exit function y and Zoxide initialization):

<!-- /bilingual:section -->

```bash
# =================== 确保 Rex CLI 始终在 PATH 最前面 ===================
if [ -n "$REX_BIN_DIR" ]; then
    export PATH="$REX_BIN_DIR:$PATH"
fi
# =================== Yazi 文件管理器（退出时自动 cd 到最后目录） ===================
function y() {
    local tmp="$(mktemp -t "yazi-cwd.XXXXXX")" cwd
    yazi "$@" --cwd-file="$tmp"
    if cwd="$(command cat -- "$tmp")" && [ -n "$cwd" ] && [ "$cwd" != "$PWD" ]; then
        builtin cd -- "$cwd"
    fi
    rm -f -- "$tmp"
}
# =================== Zoxide 智能目录跳转 ===================
eval "$(zoxide init zsh)"
# =================== Starship 提示符（轻量替代重型主题） ===================
eval "$(starship init zsh)"
```

<!-- bilingual:section -->

<!-- lang:zh -->

顺便提醒一条 Linux 远端服务器避坑：如果你通过 ssh:// 连接远端 Linux 上的个人 Rex Server，记得在远端执行一次：

<!-- lang:en -->

One more pitfall warning for Linux remote servers: if you connect to a personal Rex Server on remote Linux via ssh://, remember to run this once on the remote machine:

<!-- /bilingual:section -->

```bash
loginctl enable-linger $USER
```

<!-- bilingual:section -->

<!-- lang:zh -->

否则 Linux 默认会在你退出 SSH 时清理用户级运行时目录，把你后台保活的 Rex Server 一起带走。加上这一行，你的远端会话就真正永生了。

<!-- lang:en -->

Otherwise, Linux by default cleans up user-level runtime directories when you log out of SSH, taking your backgrounded Rex Server down with it. With this line in place, your remote sessions achieve true immortality.

<!-- /bilingual:section -->

---

## PART 6：还要什么 UU 远程？手机丝滑控任意 AI Harness 与代理排坑全记录 / PART 6: Who Needs UU Remote? Silky Mobile Control of Any AI Harness, plus a Full Proxy Troubleshooting Log

<!-- bilingual:section -->

<!-- lang:zh -->

以前出门在外想临时管一下家里的 Mac，大多数人只能靠 UU 远程或 ToDesk 这类远程桌面软件。

但用传统远控看终端写代码，体验其实非常折磨。它们本质上是在传整块屏幕的视频流，把高分屏硬塞进 6 寸手机竖屏里，字小得像蚂蚁，点个确认全靠两根手指反复放大拖拽，遇到弱网还会发糊卡顿。

换到 Rex 之后，远程控制彻底变成了另一种体验。

Rex 传输的是底层终端状态流，iPhone 客户端会按手机竖屏宽度重新排版文字、原生自适应浅色或深色主题，字迹跟本地聊天软件一样锐利。更狠的是它不挑任何 AI Harness，不管你 Mac 上同时挂着 Claude Code、Codex 还是 Antigravity，只要跑在 Rex 标签里，手机端就能全部接管。

直接看手机端同步接管的效果（对应文章开头 Mac 桌面里同时开着 Antigravity、Claude Code 和 Codex 的同一组会话）：

- 左图（iPhone 会话列表）：同一台 MacBook Pro 下的 6 个 Agent 会话化作清爽的原生 iOS 卡片，每个 Harness 的图标和项目路径一目了然，底部直接带搜索和活动状态过滤。

- 右图（点进同一会话详情）：与开头 Mac 桌面提交 64 个文件、推送 origin/main 的对话完全实时同步，竖屏自动换行重排、切回浅色模式也不费眼，连底部的 Context 占用和 Token 速度栏都完整保留。出门旅游时掏出手机看一眼变更清单，敲两个字“提交吧”“执行”就能把代码稳稳推上线，丝滑得像发微信。

<!-- lang:en -->

In the past, when you were out and wanted to briefly check on your Mac at home, most people could only rely on remote desktop software like UU Remote or ToDesk.

But using traditional remote control to view a terminal and write code is a truly torturous experience. They essentially stream video of the entire screen, cramming a high-resolution display into a 6-inch phone in portrait mode — text as small as ants, tapping a confirm button requires repeated two-finger zooming and dragging, and on a weak network everything blurs and stutters.

After switching to Rex, remote control becomes a completely different experience.

Rex transmits the underlying terminal state stream. The iPhone client re-flows text to the phone's portrait width, natively adapts to light or dark themes, and renders text as sharply as a local chat app. Even better, it doesn't discriminate among AI Harnesses: whether your Mac is simultaneously running Claude Code, Codex, or Antigravity, as long as they run inside Rex tabs, the phone can take over all of them.

Here is the effect of the phone taking over in sync (corresponding to the same set of sessions on the Mac desktop at the beginning of this article, with Antigravity, Claude Code, and Codex all open):

- Left image (iPhone session list): the 6 Agent sessions on the same MacBook Pro become clean, native iOS cards; each Harness's icon and project path is clear at a glance, with search and activity-status filtering built into the bottom.

- Right image (tapping into the same session's detail): fully real-time synced with the conversation on the Mac desktop at the start that committed 64 files and pushed to origin/main. Portrait mode automatically re-wraps and re-flows lines, switching back to light mode is easy on the eyes, and even the Context usage and Token speed bars at the bottom are fully preserved. While traveling, pull out your phone, glance at the change list, type two words — "commit it" or "execute" — and the code goes live steadily, as smooth as sending a WeChat message.

<!-- /bilingual:section -->

![Rex iPhone 端：会话列表与终端输出，随时随地监控智能体 / Rex on iPhone: session list and live terminal output for monitoring agents anywhere](/halo-notes/articles/assets/rex-ghostty-harness/img7.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

接下来看看怎么把这套“旅游办公”环境从零配通。实际把手机连上 Mac 时，Rex 一共给了三条路：

1. 内置 Tailscale 扫码配对（最推荐）：借助 MagicDNS 与 HTTPS 加密穿透外网，不用折腾路由器端口转发，也不用单独在 Mac 装 Tailscale 客户端。

1. SSH 通道（适合已有内网穿透或局域网固定 IP）：打开 macOS 系统设置 > 通用 > 共享 > 远程登录，在手机端 Rex 选择 Add Remote Host，填入 SSH 地址、端口与凭据即可接管会话。

1. 局域网明文端口（仅限完全可信的本地内网）：手动用 --extra-listen :7297 --allow-anonymous 启动监听，公网环境切勿开启。

下面重点走一遍最实用的 内置 Tailscale 扫码方案，以及国内网络挂着代理工具（以 Shadowrocket 小火箭为例）几乎必踩的三个连环坑。

<!-- lang:en -->

Next, let's see how to set up this "work-while-traveling" environment from scratch. When actually connecting a phone to a Mac, Rex gives you three paths:

1. Built-in Tailscale QR pairing (most recommended): uses MagicDNS and HTTPS encryption to traverse the external network — no messing with router port forwarding, and no need to install a separate Tailscale client on the Mac.

1. SSH tunnel (suitable if you already have intranet penetration or a fixed LAN IP): open macOS System Settings > General > Sharing > Remote Login, then in the mobile Rex app choose Add Remote Host and fill in the SSH address, port, and credentials to take over sessions.

1. LAN plaintext port (only for fully trusted local networks): manually start listening with --extra-listen :7297 --allow-anonymous; never enable this on the public internet.

Below we'll walk through the most practical option — the built-in Tailscale QR pairing — plus the three chained pitfalls you'll almost certainly hit in China when running a proxy tool (using Shadowrocket as the example).

<!-- /bilingual:section -->

---

## 1. 四步跑通 Mac + iPhone 配对 / 1. Four Steps to Pair Mac + iPhone

<!-- bilingual:section -->

<!-- lang:zh -->

- 准备工作：Mac 端运行 Rex（macOS 15.0+，已内置本地 Rex Server）；iPhone 或 iPad 在 App Store 安装 Rex by Superlogical（要求 iOS / iPadOS 18.0+）。

- 第一步（Mac 开启内置 Tailscale）：打开 Mac 版 Rex，按 Cmd+, 进入 Settings > Server。在 Tailscale 区域填一个好记的 Preferred Hostname（例如 my-mac-rex），点击 Sign In，在浏览器里登录免费 Tailscale 账号完成授权。

- 第二步（确认访问策略）：开启 Serve over Tailscale，顺手把下方的 Limit access to your Tailscale account 也打开，确保只有你自己的账号能连入这台 Mac。

- 第三步（生成地址并扫码）：授权生效后，页面顶部会出现 https://<hostname>.<your-tailnet>.ts.net 加密地址，右侧蓝色 Pair 按钮会点亮。点击弹出二维码，用手机 Rex 里的 Pair via QR Code 扫一下即可同步接管所有分屏会话（也可以直接在手机端手填这个 HTTPS 地址）。

<!-- lang:en -->

- Preparation: run Rex on the Mac (macOS 15.0+, with the local Rex Server built in); install Rex by Superlogical from the App Store on your iPhone or iPad (requires iOS / iPadOS 18.0+).

- Step 1 (enable built-in Tailscale on the Mac): open Rex on the Mac, press Cmd+, to enter Settings > Server. In the Tailscale section, fill in a memorable Preferred Hostname (e.g. my-mac-rex), click Sign In, and log into a free Tailscale account in the browser to complete authorization.

- Step 2 (confirm access policy): turn on Serve over Tailscale, and while you're at it also enable Limit access to your Tailscale account below, ensuring only your own account can connect to this Mac.

- Step 3 (generate the address and scan the code): once authorization takes effect, an encrypted https://<hostname>.<your-tailnet>.ts.net address appears at the top of the page, and the blue Pair button on the right lights up. Click it to pop up a QR code, then scan it with Pair via QR Code in the mobile Rex app to sync and take over all split-pane sessions (you can also manually type this HTTPS address into the phone).

<!-- /bilingual:section -->

---

## 2. 国内代理环境实测三连坑（附实拍与解法） / 2. Three Chained Pitfalls in Real-World Chinese Proxy Environments (with Screenshots and Fixes)

<!-- bilingual:section -->

<!-- lang:zh -->

如果你像大多数国内开发者一样，Mac 上常年挂着 Shadowrocket（小火箭）或其他开启了 TUN 模式的代理工具，大概率会依次撞上下面三堵墙。

<!-- lang:en -->

If, like most developers in China, you keep Shadowrocket or another TUN-mode proxy tool running on your Mac year-round, you will very likely hit the following three walls in sequence.

<!-- /bilingual:section -->

---

## 坑 1：浏览器明明显示 Login successful，Mac 端却一直卡在 Ready to connect... / Pitfall 1: The Browser Clearly Shows "Login successful", yet the Mac App Stays Stuck at "Ready to connect..."

<!-- bilingual:section -->

<!-- lang:zh -->

网页端明明已经注册成功，Rex 界面却死活刷不出绿色已连接状态，点 Reopen 也没用。

原因出在网络接管冲突：浏览器通过代理完成了登录，但后台的 rex server 进程内置了 tsnet，它在建立 Tailscale 隧道和接收状态回调时，流量被小火箭的 TUN 虚拟网卡或全局路由截胡了。

解法：不需要彻底卸载代理，把小火箭切回规则模式（Rule），在配置（Configuration）的 [Rule] 区域最上方加入以下分流规则即可共存：

<!-- lang:en -->

The web side clearly registered successfully, yet the Rex interface refuses to show the green connected state no matter what, and clicking Reopen doesn't help.

The cause is a network-takeover conflict: the browser completed login through the proxy, but the background rex server process has tsnet built in. When it establishes the Tailscale tunnel and receives status callbacks, its traffic gets hijacked by Shadowrocket's TUN virtual network interface or global routing.

The fix: you don't need to fully uninstall the proxy. Switch Shadowrocket back to Rule mode, and add the following routing rules at the very top of the [Rule] section of your Configuration so the two can coexist:

<!-- /bilingual:section -->

![Rex 服务器设置页：Tailscale 正在等待浏览器授权连接 / Rex server settings page waiting for Tailscale browser authorization to finish](/halo-notes/articles/assets/rex-ghostty-harness/img8.jpg)

```ini
# 1. Tailscale 虚拟内网段、MagicDNS 与虚拟域名必须直连（核心）
IP-CIDR,100.64.0.0/10,DIRECT,no-resolve
IP-CIDR,100.100.100.100/32,DIRECT,no-resolve
DOMAIN-SUFFIX,ts.net,DIRECT
# 2. Tailscale 控制面与 Let's Encrypt 证书签发分流
# 本地能直接握手优先用 DIRECT；若运营商阻断控制面，可将 tailscale.com 改为 PROXY
DOMAIN-SUFFIX,tailscale.com,DIRECT
DOMAIN-SUFFIX,tailscale.io,DIRECT
DOMAIN-SUFFIX,letsencrypt.org,DIRECT
```

<!-- bilingual:section -->

<!-- lang:zh -->

应用规则后，回到 Rex 的 Settings > Server 点 Cancel 重新登录（或完全退出 Cmd+Q 重开一次 Rex），状态会立刻刷新成已登录。

<!-- lang:en -->

After applying the rules, go back to Rex's Settings > Server, click Cancel and log in again (or fully quit with Cmd+Q and relaunch Rex), and the status will immediately refresh to logged-in.

<!-- /bilingual:section -->

---

## 坑 2：登录成功了，却弹红框报错 HTTPS certificates are off，右侧 Pair 按钮灰着点不了 / Pitfall 2: Login Succeeds, but a Red Error Box Says "HTTPS certificates are off" and the Pair Button Is Greyed Out

<!-- bilingual:section -->

<!-- lang:zh -->

这一步卡在账号设置上。新开的 Tailscale 账号默认没启用 HTTPS 证书，Rex 拿不到加密访问地址，所以把 Pair 按钮锁死了。

解法：直接点报错框下方的 Open Tailscale DNS settings 跳到 Tailscale 后台 DNS 页面。先确认上方的 MagicDNS 处于开启状态，再把网页一路滑到最底部，找到 HTTPS Certificates 点击 Enable HTTPS（完全免费）。回到 Mac 端 Rex 点一下 Retry，红框就会消失。

<!-- lang:en -->

This step is blocked by an account setting. Newly created Tailscale accounts don't have HTTPS certificates enabled by default, so Rex can't obtain an encrypted access address and locks the Pair button.

The fix: click Open Tailscale DNS settings below the error box to jump to the Tailscale admin DNS page. First confirm that MagicDNS at the top is enabled, then scroll all the way to the bottom of the page, find HTTPS Certificates, and click Enable HTTPS (completely free). Back in Rex on the Mac, click Retry once and the red box will disappear.

<!-- /bilingual:section -->

![Tailscale HTTPS 证书未开启的报错提示，需到 DNS 设置启用 / Error prompt: enable Tailscale HTTPS certificates in DNS settings, then retry](/halo-notes/articles/assets/rex-ghostty-harness/img9.jpg)

---

## 坑 3：打开 HTTPS 后，一直卡在 Waiting for an HTTPS certificate... 转圈 / Pitfall 3: After Enabling HTTPS, It Spins Forever at "Waiting for an HTTPS certificate..."

<!-- bilingual:section -->

<!-- lang:zh -->

首次开启 HTTPS 证书时，Tailscale 后台需要向 Let's Encrypt 做 DNS-01 验证并签发免费 SSL 证书，正常耗时在 30 秒到 2 分钟。

如果转圈超过 2 分钟还没动静，多半是小火箭把 acme-v02.api.letsencrypt.org 或 100.100.100.100 的查询拦住了。确认上面规则里的 letsencrypt.org 和 100.100.100.100/32 已放行，或者干脆暂时断开小火箭 30 秒，把 Serve over Tailscale 开关关掉等 3 秒再打开。证书一旦签发就会缓存在本地，后续再开小火箭也不受影响。

走完这一步，顶部 Remote Address 顺利生成，右侧蓝色 Pair 按钮点亮，扫码秒连。

<!-- lang:en -->

The first time you enable HTTPS certificates, the Tailscale backend needs to perform a DNS-01 validation with Let's Encrypt and issue a free SSL certificate, which normally takes 30 seconds to 2 minutes.

If it spins for more than 2 minutes with no progress, Shadowrocket has most likely blocked queries to acme-v02.api.letsencrypt.org or 100.100.100.100. Confirm that letsencrypt.org and 100.100.100.100/32 in the rules above are allowed through, or simply disconnect Shadowrocket for 30 seconds, turn off the Serve over Tailscale switch, wait 3 seconds, and turn it back on. Once issued, the certificate is cached locally, and running Shadowrocket afterward has no effect.

Once this step is done, the Remote Address at the top is generated successfully, the blue Pair button on the right lights up, and scanning the code connects instantly.

<!-- /bilingual:section -->

![Rex 服务器设置完成：Tailscale 已登录，远程地址可配对 / Rex server configured: signed into Tailscale, remote address ready to pair](/halo-notes/articles/assets/rex-ghostty-harness/img10.jpg)

---

## 3. 手机端小火箭与 Tailscale 怎么共存？ / 3. How Do Shadowrocket and Tailscale Coexist on the Phone?

<!-- bilingual:section -->

<!-- lang:zh -->

iOS 系统同一时间只允许生效一个 VPN，如果你平时手机一直开着小火箭，切去开官方 Tailscale App 就会把代理顶掉。

有两个省心做法：

- 用 Rex iOS 1.0 自带的内置 Tailscale：iOS 端 Rex 1.0.0 起已经内置 Tailscale 登录，不装独立 Tailscale App 也能直接加入你的 Tailnet。

- 把 Tailscale 节点直接导进手机小火箭：去 Tailscale 网页后台 Settings > Keys 生成一个 Auth Key，在手机 Shadowrocket 点击右上角 +，类型选 Tailscale 填入密钥，再补一条 100.64.0.0/10 指向该节点的分流规则。之后手机开着小火箭就能一边正常上网，一边直接在 Rex 里遥控 Mac。

<!-- lang:en -->

iOS only allows one VPN to be active at a time. If you normally keep Shadowrocket running on your phone, switching on the official Tailscale app will knock the proxy off.

There are two hassle-free approaches:

- Use the built-in Tailscale in Rex iOS 1.0: starting with Rex 1.0.0 on iOS, Tailscale login is built in — you can join your Tailnet directly without installing the standalone Tailscale app.

- Import the Tailscale node directly into Shadowrocket on your phone: go to Settings > Keys in the Tailscale web admin console and generate an Auth Key. In Shadowrocket on the phone, tap the + in the top-right corner, choose Tailscale as the type, and fill in the key; then add a routing rule pointing 100.64.0.0/10 to that node. Afterward, with Shadowrocket running, your phone can browse the internet normally while remotely controlling the Mac directly in Rex.

<!-- /bilingual:section -->

---

## 4. 外出远程控机，顺手做好 3 条防断连习惯 / 4. When Remotely Controlling Your Machine on the Go, Adopt These 3 Anti-Disconnect Habits

<!-- bilingual:section -->

<!-- lang:zh -->

1. Mac 防休眠：打算合上 MacBook 盖子或长时间离开电脑时，先在终端跑一行 caffeinate -s（或打开 Amphetamine 这类防休眠工具），避免系统休眠断网。

1. 关闭 6 个月密钥过期：在 Tailscale 网页后台 Machines 列表里，点这台 Mac 右侧的 ... 菜单，开启 Disable key expiry，省得半年后密钥自动失效、人在外面连不上。

1. 工作期间别误点重启服务：在 Mac 的 Settings > Server 页面里，干活时别顺手点 Stop Server 或 Update Server，否则会直接重启后台进程，打断当前运行中的任务。

<!-- lang:en -->

1. Prevent the Mac from sleeping: before closing the MacBook lid or leaving the computer for a long time, first run caffeinate -s in the terminal (or turn on an anti-sleep tool like Amphetamine) to avoid the system sleeping and dropping the network.

1. Disable the 6-month key expiry: in the Machines list of the Tailscale web admin console, click the ... menu to the right of this Mac and enable Disable key expiry — otherwise the key automatically expires after half a year and you can't connect while out.

1. Don't accidentally restart the service while working: on the Mac's Settings > Server page, don't casually click Stop Server or Update Server while working — doing so directly restarts the background process and interrupts currently running tasks.

<!-- /bilingual:section -->

---

## PART 7：冷静浇一盆冷水——Rex 目前有哪些短板？ / PART 7: A Cold Splash of Water — What Are Rex's Current Shortcomings?

<!-- bilingual:section -->

<!-- lang:zh -->

一篇负责任的深度评测，不能只夸优点。在全面迁移前，这 4 个现状你必须提前知道：

1. 它不是开源软件：虽然底层用了 MIT 协议的 libghostty，官方也承诺永久免费、无需登录账号且不做遥测，但 Rex 本身是商业公司 Superlogical 的闭源产品。对开源协议有硬性洁癖的同学，Ghostty + tmux/Zellij 仍是稳妥之选。

1. 平台覆盖还在追赶期：目前最成熟的是 macOS（要求 15.0+）和 iOS/iPadOS（要求 18+）。Windows 原生客户端还在 Alpha（预计 2027 年初公测），Linux 原生桌面客户端和 Android 客户端还在路上。

1. 配置还没完全统一：目前视觉/字体/主题配置存在 App 的原生 GUI 里，而 init.lua 主要管快捷键、自定义 Action 和 Resume Rules（官方已在文档里说明，未来会把全部通用设置也纳入 rex.set）。如果你习惯把一整套 dotfiles 放进 Git 一键同步所有视觉参数，现在还需要稍微等一等。

1. 安全细节需留意：启用 Session Restore 自动恢复后，Rex 会把待恢复命令（包含启动参数）以 0600 权限明文保存在本地状态目录（macOS 在 ~/Library/Application Support/rex），官方计划未来引入密钥加密。因此千万不要在命令行参数里直接明文传 API Key。

<!-- lang:en -->

A responsible in-depth review can't only praise the strengths. Before migrating wholesale, there are 4 current realities you must know in advance:

1. It is not open-source software: although the underlying foundation uses the MIT-licensed libghostty, and the official team promises it will be free forever, require no account login, and do no telemetry, Rex itself is the closed-source product of the commercial company Superlogical. For those with a hard-line open-source purity requirement, Ghostty + tmux/Zellij remains the safe choice.

1. Platform coverage is still catching up: the most mature platforms right now are macOS (requires 15.0+) and iOS/iPadOS (requires 18+). The native Windows client is still in Alpha (public beta expected in early 2027), and native Linux desktop and Android clients are still on the way.

1. Configuration is not yet fully unified: currently visual/font/theme configuration lives in the app's native GUI, while init.lua mainly handles keybindings, custom Actions, and Resume Rules (the official documentation states that all general settings will eventually be folded into rex.set). If you're used to keeping a full set of dotfiles in Git to sync all visual parameters in one shot, you'll need to wait a bit longer.

1. Security details need attention: with Session Restore auto-recovery enabled, Rex saves pending restore commands (including launch arguments) in plaintext with 0600 permissions in the local state directory (on macOS, ~/Library/Application Support/rex); the team plans to introduce key-based encryption in the future. Therefore, never pass API keys in plaintext directly in command-line arguments.

<!-- /bilingual:section -->

---

## 写在最后 / Closing Thoughts

<!-- bilingual:section -->

<!-- lang:zh -->

回看过去十年的终端史：

- iTerm2 定义了 macOS 时代“功能齐全的终端”；

- Ghostty 用现代系统工程重写了“快且克制的终端”；

- 而 Rex 正在尝试回答 2026 年之后的新命题：当每个开发者手里都握着本地机器、远端服务器和七八个并行干活的 AI Agent，终端不再只是一个黑框，而是整个研发工作流的总控台。

更难得的是，它没有为了“AI 化”把界面做成臃肿的网页套壳，而是守住了原生质感与键盘优先的手感，也留住了毫秒级响应和零遥测的底线。

如果你正在用 macOS 15+，不妨今晚就去 superlogical.com/rex 下载下来，导入你原来的 Ghostty 或 iTerm2 主题，跑一行 rex skill setup，把这篇文章里的 init.lua 粘进去试跑两天。

评论区聊聊：你现在的主力终端还是 iTerm2，已经换了 Ghostty，还是准备直接一步到位上 Rex？如果你在配置 Lua 动作或远端 Tailscale 组网时遇到坑，留言告诉我，我来补一篇进阶脚本实战。

<!-- lang:en -->

Looking back at the past decade of terminal history:

- iTerm2 defined the "full-featured terminal" of the macOS era;

- Ghostty rewrote the "fast and restrained terminal" with modern systems engineering;

- And Rex is attempting to answer the new question of the post-2026 era: when every developer holds a local machine, remote servers, and seven or eight AI Agents working in parallel, the terminal is no longer just a black box — it is the master control console of the entire R&D workflow.

What's even more rare is that it didn't turn the interface into a bloated web-wrapper shell for the sake of "AI-ification"; instead it held onto native texture and a keyboard-first feel, and kept the bottom line of millisecond-level responsiveness and zero telemetry.

If you're on macOS 15+, why not go to superlogical.com/rex tonight and download it, import your original Ghostty or iTerm2 theme, run rex skill setup, paste in the init.lua from this article, and test-drive it for two days.

Let's chat in the comments: is your main terminal still iTerm2, have you already switched to Ghostty, or are you planning to jump straight to Rex in one step? If you hit pitfalls configuring Lua actions or remote Tailscale networking, leave me a message and I'll write a follow-up piece on advanced scripting in practice.

<!-- /bilingual:section -->

DROPPED: none
