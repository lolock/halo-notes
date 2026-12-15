# 用 Claude Code 构建应用的十个心得 / How I use Claude Code to build apps

- 原始链接：https://x.com/addyosmani/status/2132737146096353512
- 作者：Addy Osmani（@addyosmani）
- 发布时间：2026-12-15

---

![《用 Claude Code 构建应用的十个心得》封面：橙色背景上的雪山插画 / Cover: mountain illustration on orange background](/halo-notes/articles/assets/x-2132737146096353512/cover.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

TL;DR：要有野心。挑那个你觉得对 Claude 来说太大的任务，一次性要完整的成果。然后给 Claude 一个验证自己工作的途径，比如让它自己运行应用并试用。当 Claude 卡住时，问它缺了什么，然后把缺口补上，这样下次它不用你也能走得更远。

我刚用 Claude Code 做了一个圣诞滑雪游戏，叫 [Shred The Halls](https://claude.ai/artifact/ACwVjAUcdEe4EzqNKdE4YD)。我想借这个机会，带你走一遍我用 Claude 构建应用的方式之一，希望其中一些建议对你有用。

<!-- lang:en -->

TL;DR: Be ambitious. Pick the task you think is too big for Claude and ask for all of it. Then give Claude a way to verify its own work, like letting it run the app and try it. When Claude gets stuck, ask what it was missing and fix that, so next time it can go further without you.

I just built a Christmas snowboarding game with Claude Code, called [Shred The Halls](https://claude.ai/artifact/ACwVjAUcdEe4EzqNKdE4YD). I wanted to take this as an opportunity to walk you through one of the ways I use Claude for building apps. Hopefully some of the advice helps.

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/x-2132737146096353512/video1.mp4" poster="/halo-notes/articles/assets/x-2132737146096353512/video1-poster.jpg" controls preload="metadata" playsinline></video>
<center><i>游戏预告片：Clawd 滑下雪峰，飞跃火车，穿过冰洞，落在极光下的村庄 / Game trailer: Clawd rides down the peak, jumps a train, grinds through an ice cave, and lands in a village under the aurora</i></center>

<!-- bilingual:section -->

<!-- lang:zh -->

在游戏里，你扮演 Claude Code 的吉祥物 Clawd，从阳光明媚的山顶一路滑下，飞跃一列行驶的火车，在冰洞里擦杆滑行，最后落在极光笼罩的村庄里——一切都在一个浏览器标签页中完成。

<!-- lang:en -->

In the game, you ride down a sunny peak as Clawd, the Claude Code mascot, jump a moving train, grind through an ice cave, then land in a village beneath the aurora, all within a browser tab.

<!-- /bilingual:section -->

![Claude Code 的构建对话和正在运行的 3D 滑雪游戏 / The Claude Code build conversation and the running 3D snowboarding game](/halo-notes/articles/assets/x-2132737146096353512/img1.jpg)
<center><i>构建对话与运行中的游戏 / The build conversation and the running game</i></center>

<!-- bilingual:section -->

<!-- lang:zh -->

对我来说，这个游戏最酷的部分是 Claude 让自己拥有了玩它的能力。这是我[验证](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)环路的一部分。

为了写这篇文章，它沿着雪山跑了 36 局，总共大约 10 秒，并发现四个骑手里有两个只靠按住上箭头键就能赢比赛。正常情况下，我得自己发现这个问题，然后再发第二条消息。

如果一个会话每五分钟就需要一条提示，那你顶多同时跑两三个；如果一天只要干预几次，你就能同时跑几十个。所以每当我确实需要介入时，我都会问自己：「Claude 当时缺了什么？」然后尽力在下一次把这个缺口补上。

下面是给终端和桌面应用、本地和云端的 10 条心得。我会用这个 side project 作为示例，因为它的一切我都能公开分享。我们团队每个人的工作流都略有不同，所以请只取对你有用的部分。

<!-- lang:en -->

The coolest part of the game for me is Claude gave itself the ability to play it. This is part of my [verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/) loop. 

For this post, it made 36 runs down the mountain, taking about 10 seconds total, and discovered that two of the four riders can win the race by just holding the up arrow. Normally I'd have to discover this myself and then send a second message.

If a session needs a prompt every five minutes, you can run two or three. If it's a couple times a day, you can run dozens. So whenever I do need to jump in, I ask myself, “What was Claude missing?” and do my best to provide that the next time.

Here are 10 tips for the terminal and desktop app, local and cloud. I'll be using this side project as the example, as I'm able to share everything in it. The workflow is slightly different for each person on our team, so please take what’s helpful.

<!-- /bilingual:section -->

## 1. 放开胆子，直接要完整的成品 / 1. Be ambitious and ask for the whole build

<!-- bilingual:section -->

<!-- lang:zh -->

大多数人向 Claude 要的，只是它实际能力的一小部分。

我以前写过要[更有野心](https://x.com/addyosmani/status/2128026328871952420)地使用 agent。在模型还比较弱的时候，我们学会了把工作拆成小块，这个习惯一直留到了今天。Shred The Halls 有四个骑手、三种模式和三公里的雪山。但与其为此来回折腾 50 次，我会从这样一段话开始：

<!-- lang:en -->

Most people ask Claude for a fraction of what it can actually do. 

I've written about [being more ambitious](https://x.com/addyosmani/status/2128026328871952420) with agents before. When models were weaker, we figured out how to break work into small pieces, and it’s stuck. Shred The Halls has four riders, three modes, and three kilometers of mountain. But rather than going back and forth 50 times for that, I’d start out with a paragraph like this:

<!-- /bilingual:section -->

```
Build a 3D Christmas snowboarding game where I can ride as Clawd.
Start on a sunny summit and finish in a village under the northern
lights. Carving should feel fast and big jumps should feel huge. It
has to work on my phone. Play it yourself, then cut me a trailer.

Keep in mind that I need this to have an incredibly high bar for
detail and quality. I want the sound effects and the music to be
amazing.
```

<!-- bilingual:section -->

<!-- lang:zh -->

注意，这里面没有提任何框架或物理引擎。

这段提示只描述了玩起来的感觉，而「感觉」是许多小决策的集合：当你从最大的跳台飞出去时，游戏会放慢到大约一半速度，相机拉远，音乐变得模糊。当你向 Claude 描述你的优先级时，它自己就能做出这类决策。同样的技巧也能用在一个有十年历史的代码库上：

<!-- lang:en -->

Notice there’s no mention of frameworks or physics engines. 

The prompt just describes the feeling of playing, and a feeling is a collection of many small decisions. When you go off the biggest jumps, the game slows to about half speed, the camera zooms out, and the music gets muffled. When you describe your priorities to Claude, it can make decisions like this on its own. You can use the same technique in a 10-year-old codebase:

<!-- /bilingual:section -->

```
Checkout feels slow on cheap Android phones. Find out why and get it
under two seconds without changing the payments API. Send me a
recording of before and after.
```

<!-- bilingual:section -->

<!-- lang:zh -->

我喜欢要求录屏，因为 Claude 为了录下来就必须真的去用这个应用。

比如 Shred The Halls 的预告片，用的就是真实游戏的物理和渲染器。所以你不真的去飞跃火车，就录不到飞跃火车的画面。

我还会试着提出比你以为可能的更高的要求。做 Shred The Halls 时，我告诉 Claude：完成之后，我希望它把游戏再改好 5 到 10 倍。你也可以在那些你觉得「不错但可以更出色」的东西上试试：

<!-- lang:en -->

I like prompting for a recording, because Claude is forced to use the app to capture it. 

The Shred The Halls trailer, for example, uses the physics and renderer of the actual game. So you can’t capture the train jump without jumping the train.

I would also try to ask for more than you think is possible. When I built Shred The Halls, I told Claude that once it was finished, I wanted it to make the game 5-10 times better. Try that on something you think is good but could be great:

<!-- /bilingual:section -->

```
this page is fast, but I think there's a 10x speedup we've missed. Go
find it. Don't change the core functionality of the app and show me
the before/after timings
```

<!-- bilingual:section -->

<!-- lang:zh -->

还写不出第一段话？让 Claude 采访你，再让它把答案整理成文。那些你答不上来的问题，正是值得在它动手构建之前先理清楚的问题。

注：真正优秀的游戏需要刻意的打磨——角色、世界和关卡设计，尤其是当你希望它值得玩第二次的时候。这里的思路与这一点兼容，只是取决于你愿意在前期投入多少时间来改善最终的成果。

<!-- lang:en -->

Can’t write that first paragraph yet? Ask Claude to interview you about it and have it write up the answers. The questions you can’t answer are the ones worth sorting out before it builds anything.

Note: Really good games require intentionality - character/world/level design, especially if you want it to be worth playing more than once. The ideas here are compatible with this, but it just depends on how much upfront time you want to invest to improve the outcome.

<!-- /bilingual:section -->

## 2. 跟一个 Claude 对话，让它去指挥其他 Claude / 2. Talk to a Claude and let it run the others

<!-- bilingual:section -->

<!-- lang:zh -->

当你构建更复杂的东西时，把它放进一个 Claude [项目（project）](https://code.claude.com/docs/en/claude-projects)里。项目是一场有协调者的长期对话。协调者把任务委派给各个线程，每个线程都是一个完整的 Claude Code 会话，默认运行在独立的云机器上。它阅读这些线程的报告，并随时回应你。

这让你可以「混乱」一点。举个例子：你可以把游戏试玩几遍，注意到一些问题（比如雪崩卡顿、极光太暗），再决定怎么改（比如要不要和自己的幽灵幻影比赛），然后把它们全塞进一条提示里。之后当你发现村庄的烟花掉帧时，协调者会自己弄清楚该把更新交给谁。

<!-- lang:en -->

When you build something more complex, put it in a Claude [project](https://code.claude.com/docs/en/claude-projects). Projects are a long-running conversation with a coordinator. The coordinator delegates to threads, each of which is a full Claude Code session, by default on a separate cloud machine. It reads their reports and stays available to respond to you.

This allows you to be a bit more chaotic. To give you an example you can run the game a few times, notice issues (like the the avalanche stutter, the aurora being too dim) and then decide the fix (e.g. do you want to race your own ghost) and put it all in one prompt. Later, when you notice the fireworks drop frames, the coordinator figures out who needs the update.

<!-- /bilingual:section -->

![Claude 项目界面：协调者把修复雪崩卡顿、调亮极光等任务分派给不同线程 / A Claude project interface: the coordinator delegating fixes like the avalanche stutter and aurora brightness to threads](/halo-notes/articles/assets/x-2132737146096353512/img2.jpg)
<center><i>项目协调者与各线程 / The project coordinator and its threads</i></center>

<!-- bilingual:section -->

<!-- lang:zh -->

项目的指令（instructions）让你定义什么时候 Claude 应该打断你：

<!-- lang:en -->

A project’s instructions let you define when Claude should interrupt you:

<!-- /bilingual:section -->

```
If it's easy to undo, just make the call and let me know what it was.
If you want to change the save format, or merge, ask me first and say what you'd pick. Anything touching the same files, like board physics, stays in the same thread. Commit and push as you go, and leave me a build I can try.
```

<!-- bilingual:section -->

<!-- lang:zh -->

[项目](https://x.com/ClaudeDevs/status/2108621476538781878)在桌面、网页和移动端都可用。在终端里，你也可以让单个会话表现得很像一个项目：「你是编排者。把每项任务交给一个后台子代理，各自在独立的 git worktree 里，然后检查返回的结果。」

<!-- lang:en -->

[Projects](https://x.com/ClaudeDevs/status/2108621476538781878) are available on desktop, web, and mobile. In the terminal, you can make a single session act a lot like one: "You’re the orchestrator. Hand each task to a background subagent in its own git worktree, and check what comes back."

<!-- /bilingual:section -->

## 3. 把应用建造成 Claude 能自己使用的样子 / 3. Build the app so Claude can use it

<!-- bilingual:section -->

<!-- lang:zh -->

如果你只从这篇文章带走一条心得，那就是这一条。Shred The Halls 有种子化随机数、可步进的时钟，以及从对手骑手那里复制过来的自动驾驶。这意味着 Claude 可以把任何骑手放到山上的任何位置，并在任何一帧暂停。

<!-- lang:en -->

If you only take one tip from this article, take this one. Shred The Halls has seeded randomness, a steppable clock, and an autopilot copied over from the rival riders. This means Claude can place any rider anywhere on the mountain and pause on any frame.

<!-- /bilingual:section -->

![三个游戏内起点：Cocoa Express Gap、Crystal Cavern、Santa's Leap / Three in-game starting points: Cocoa Express Gap, Crystal Cavern, Santa's Leap](/halo-notes/articles/assets/x-2132737146096353512/img3.jpg)
<center><i>山上任意一处都可以成为起点 / Any spot on the mountain can be a starting point</i></center>

<!-- bilingual:section -->

<!-- lang:zh -->

它还可以在完全不渲染任何画面的情况下玩，这让 36 局——大约一小时的滑雪——在 10 秒内完成。于是它能测遍骑手和模式的每一种组合，并用三种不同的玩法来测试：

<!-- lang:en -->

It can also play without actually rendering anything, allowing it to complete 36 runs, or about an hour of snowboarding, in 10 seconds. That let it test every combination of rider and mode, with three different ways to play:

<!-- /bilingual:section -->

![「Claude 是怎么玩的」对照表：全自动驾驶赢了 4 局中的 4 局，只按上箭头赢了 2 局，什么都不按一局没赢 / Table of how Claude played: full autopilot won 4 of 4 races, only holding the up arrow won 2 of 4, touching nothing won none](/halo-notes/articles/assets/x-2132737146096353512/img4.jpg)
<center><i>三种玩法的成绩对照 / Results of the three ways to play</i></center>

<!-- bilingual:section -->

<!-- lang:zh -->

你的应用可能需要的是一个种子数据库、一个测试用户，以及一种能链接到每个偏僻状态的方式。在做下一个功能之前，先让 Claude 把这些建好，之后所有会话都能受益。在桌面端，Claude 可以在浏览器面板里验证自己的改动；在终端里，试试 /verify。

要把「如何启动你的应用」固化下来，就创建一个[名为 verify 的 skill](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)，放进 .claude/skills/。对这个游戏来说，内容就是怎么启动它、选一个骑手、直接跳到 Santa's Leap。Claude 知道在提交改动前要先使用 verify skill。

一旦 Claude 能够测量某件事，你就可以给它一个目标：

<!-- lang:en -->

Your app might need a seeded database, a test user, and a way to link to every obscure state. Have Claude build these for you before the next feature, so all future sessions can benefit. On desktop, Claude can verify its changes in the Browser pane. In the terminal, try /verify.

To codify how to start your app, create [a skill called verify](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/) and put it in .claude/skills/. For the game that’s how to boot it, pick a rider and skip to Santa’s Leap. Claude knows to use the verify skill before committing changes.

Once Claude is able to measure something, you can give it a goal:

<!-- /bilingual:section -->

```
/goal no rider can win the race by only holding the up arrow, and the
autopilot still wins with all four. No edits to board handling or the test. Print the standings each round. Or stop after 25 turns.
```

<!-- bilingual:section -->

<!-- lang:zh -->

[设好目标](https://code.claude.com/docs/en/goal)之后，会有第二个模型在每轮结束时检查，不达标就把 Claude 打回去。那个模型只能看到对话内容，所以一定要让 Claude 把证据打印出来。你还需要定义什么是绝对不能改的，因为最容易钻的空子就是一场根本赢不了的比赛。

还有，别让 Claude 碰测试。如果一次改动能修改评判它的检查，那这个检查就已经失效了。

<!-- lang:en -->

With [a goal set](https://code.claude.com/docs/en/goal), a second model checks at the end of each turn and sends Claude back if the goal isn’t met. That model only has access to the conversation, so be sure to have Claude print the evidence. You’ll also need to define what must not change, as the easiest loophole is a race that can’t be won.

And don’t let Claude touch the test. If a change can modify the check that judges it, the check is broken.

<!-- /bilingual:section -->

![图解：Claude 能测试游戏是因为游戏让它玩——种子随机数、可步进时钟、自动驾驶，36 局约 10 秒，再用 /goal 修正 / Diagram: Claude can test the game because the game lets it play — seeded randomness, a steppable clock, an autopilot, 36 runs in about 10 seconds, then set a /goal and play again](/halo-notes/articles/assets/x-2132737146096353512/img5.jpg)
<center><i>Claude 的 36 局试玩以及由此产生的目标 / Claude's 36 playtest runs, and the goal that came out of them</i></center>

## 4. 在 artifact 里做决定 / 4. Make decisions in artifacts

<!-- bilingual:section -->

<!-- lang:zh -->

一份计划没法告诉我相机应该跟在 Clawd 身后 3.4 米还是 7 米。我亲自上板滑五秒就有答案了。

所以每当遇到品味问题时，就要一个 [artifact](https://code.claude.com/docs/en/artifacts)——一个 Claude 从终端或桌面端发布到私密链接的实时页面。

<!-- lang:en -->

A plan won’t tell me if the camera should be 3.4 meters or seven meters behind Clawd. It takes me about five seconds on the board to find out. 

So whenever a question of taste comes up, ask for an [artifact](https://code.claude.com/docs/en/artifacts), a live page that Claude publishes to a private link from the terminal or desktop.

<!-- /bilingual:section -->

```
Make an artifact with three cameras for Aurora Woods. Add sliders
for anything you had to guess, and a button that copies my choices
as a prompt.
```

<!-- bilingual:section -->

<!-- lang:zh -->

有些 artifact 可以长期存活——让 Claude 在你构建过程中自动更新它们；另一些则是短命的、用完即弃的快速决策工具。

<!-- lang:en -->

Some artifacts can be long-lived where you have Claude automatically update them as you build and others might be short-lived and throwaway for quick decision making.

<!-- /bilingual:section -->

![artifact：Aurora Woods 的三种相机方案，带距离、高度、视场滑杆和「复制为提示」按钮 / An artifact with three camera options for Aurora Woods, with sliders for distance, height and field of view, and a copy-as-prompt button](/halo-notes/articles/assets/x-2132737146096353512/img6.jpg)
<center><i>用滑杆调参、一键复制成提示的相机决策 artifact / A camera-decision artifact with sliders and a copy-as-prompt button</i></center>

<!-- bilingual:section -->

<!-- lang:zh -->

我的同事 Felix Rieseberg [重新设计他的个人网站](https://felixrieseberg.com/made-by-mechanical-means/)时，前后过了大约 25 个原型，对喜欢的方向又各要了五个变体。整个项目用了大约 60 个线程，而且大部分工作是他在手机上完成的。

不过你还是得自己玩。Claude 可以告诉你某个按键能跑赢雪崩，但这是不是太简单了、或者对圣诞早晨的五岁小孩来说刚刚好——这个判断得你来做。

对于一个全新的应用，可以要一个能点遍主界面 UX 的页面，改到你满意为止，然后让 Claude 照它把真的建出来。

<!-- lang:en -->

When my colleague Felix Rieseberg [redesigned his site](https://felixrieseberg.com/made-by-mechanical-means/), he went through about 25 prototypes and asked for five more variations on the ones he liked. The whole project took around 60 threads, and he did most of the work on his phone.

You do still have to play. Claude can tell you that one key outruns the avalanche. But you’re the one to decide whether that’s too easy, or just right for a five-year-old on Christmas morning.

For a brand new app, ask for a page where you can click through the UX for the main screens, change it until you like it and then have Claude build the real one from that.

<!-- /bilingual:section -->

## 5. 让子代理互相辩论 / 5. Have subagents argue

<!-- bilingual:section -->

<!-- lang:zh -->

我不需要一个 agent 的组织架构图。Claude 自己能处理任务拆分，而且单个 agent 往往就足以完成工作。这篇文章的全部试玩都是在一个没有子代理的会话里跑完的。当你确实想用多个 agent 时，关键考虑的是告诉每一个多少信息：

- 如果是支线任务，就给它完整上下文。在终端里，/subtask 会启动一个了解你全部对话内容的子代理并返回结果。或者，如果你想试试更陡的 U 型池，用 /fork 把对话克隆到一个新会话里。

- 如果是评审，就几乎什么都不给它。一个崭新的子代理完全不知道你的代码为什么「应该」能跑，所以把应用喂给它，让它想办法搞坏。一个从没见过我构建对话的 Claude 发现：按 V 切换到 Wide 相机之后，暂停菜单仍然显示「Chase camera」。/code-review 会在 diff 上帮你做这件事。只是别让它永无止境地跑下去：我们自己的一个 PR 曾在一夜之间经历了[五十多轮](https://claude.dev/blog/solving-code-review-at-anthropic/)评审和修复，直到作者喊停。如果三轮之后它还在不断发现新问题，退后一步，重新想想这个方案本身。

- 如果是大范围扫荡，就只给它一小片。「Use a workflow」会让 Claude [写一个脚本](https://code.claude.com/docs/en/workflows)来调度 agents，这样山脚下的村庄就能和山顶得到同等的关注。（Pro 用户在 /config 里打开 Dynamic workflows。）

<!-- lang:en -->

I don’t need an org chart of agents. Claude can handle splitting up the work, and a single agent is often enough to get the job done. The entire playtest for this post ran in a session with no subagents. When you want to use more than one, consider how much to tell each:

- Give it full context if it’s a side task. In the terminal, /subtask starts a subagent that knows everything about your conversation and returns the result. Or, if you’d like to try out a steeper halfpipe, use /fork to clone the conversation into a new session.

- Give it almost nothing if it’s a review. A fresh subagent will have no idea why your code is supposed to work, so feed it the app and ask it to break it. A Claude that had never seen my build conversation found that after switching to Wide by pressing V, the pause menu still displayed “Chase camera.” /code-review will do this for you on a diff. Just don’t let it go on forever. One of our own PRs went through [more than fifty rounds](https://claude.dev/blog/solving-code-review-at-anthropic/) of review and fixes overnight before its author stopped it. If it’s still finding things after three rounds, step back and reconsider the approach.

- Give it just a slice if it’s a big sweep. “Use a workflow” will have Claude [write a script](https://code.claude.com/docs/en/workflows) to run the agents, so that the village at the bottom of the mountain gets as much attention as the summit. (On Pro, turn on Dynamic workflows in /config.)

<!-- /bilingual:section -->

```
Use a workflow to stress test all nine zones of the mountain: land
upside down, hit rails sideways, pause in midair. Delegate each finding
to a new agent that attempts to disprove it. Output only findings that
can be reproduced.
```

<!-- bilingual:section -->

<!-- lang:zh -->

保留最后两句话，否则你得花一整个下午去验证一堆听起来煞有介事的 bug 报告。

<!-- lang:en -->

Keep those last two sentences or you’ll spend your afternoon validating a bunch of plausible bug reports.

<!-- /bilingual:section -->

![图解：每种任务该告诉子代理多少——支线任务告诉一切、评审几乎不告诉、大扫荡各给一片 / Diagram: how much each subagent needs to know depends on its job — tell side tasks everything, reviews almost nothing, big sweeps a slice each](/halo-notes/articles/assets/x-2132737146096353512/img7.png)
<center><i>每种任务该告诉子代理多少信息 / What to tell a subagent for each kind of job</i></center>

## 6. 用 TLA+ 检验你的状态机 / 6. Point TLA+ at your state machines

<!-- bilingual:section -->

<!-- lang:zh -->

有些 bug 只在一种谁都没试过的事件顺序下才会出现。

用 TLA+，你定义系统的各个状态，模型检查器会探索所有可能的顺序。我们很多人没时间学 TLA+，但现在你可以让 Claude 替你写。

创造了 Claude Code 的 Boris Cherny，用证明语言 Lean 为 Claude Agent SDK 做过类似的事。几条简短的提示就[产出了 16 个](https://x.com/bcherny/status/2102543349102338309)修 bug 的 PR。

为了写这篇文章，Claude 用 TLA+ 检查了 Shred The Halls。它发现了「完成一局」和「保存成绩」之间的缝隙，写了一个 18 行的模型，里面有一条规则：完成的一局永远算数。检查器用四步就打破了这条规则。

<!-- lang:en -->

Some bugs only occur under a specific ordering of events that nobody has tried before. 

With TLA+, you define the states of your system, and a model checker explores all possible orderings. Many of us don’t have time to learn TLA+, but now you can have Claude write it for you. 

Boris Cherny, who created Claude Code, did something similar for the Claude Agent SDK with the proof language Lean. A couple of short prompts [yielded 16 PRs](https://x.com/bcherny/status/2102543349102338309) with bug fixes.

Claude used TLA+ to check Shred The Halls for this post. It spotted a gap between finishing a run and saving it, and wrote an 18-line model with a rule in it: a finished run always counts. The checker broke that rule in four steps.

<!-- /bilingual:section -->

![终端会话：TLA+ 模型检查报告不变量被违反，四步复现——DropIn、Finish、Pause、Restart，浏览器里复现得分 496,682、存档最佳为 0，修复后模型检查通过 / Terminal session: the TLA+ model check reports the invariant violated, a four-step repro — DropIn, Finish, Pause, Restart — reproduced in a browser scoring 496,682 with saved best 0, then model checking passes after the fix](/halo-notes/articles/assets/x-2132737146096353512/img8.png)
<center><i>TLA+ 抓到的四步反例与修复后的通过 / The four-step counterexample TLA+ found, and the passing check after the fix</i></center>

<!-- bilingual:section -->

<!-- lang:zh -->

玩家冲线后，有三秒的庆祝动画，然后成绩才会保存。如果你在这段时间里暂停并点 Restart，成绩就被删掉了。在浏览器里，Claude 复现了这一幕：它跑出 496,682 分赢下比赛，个人最佳成绩却变成了零。

<!-- lang:en -->

When the player finishes, there’s a three-second celebration before the score is saved. If you pause during that time and hit Restart, it deletes the score. In a browser, Claude reproduced this and won with 496,682 points, only to end up with a personal best of zero.

<!-- /bilingual:section -->

![图解：预期流程是冲线、三秒庆祝、保存 496,682 分；Claude 发现的实际流程是庆祝期间暂停加 Restart 导致保存从未执行、最佳成绩为 0 / Diagram: the expected flow is finish line, three-second celebration, save of 496,682 points; what Claude found is pause plus restart during the celebration means the save never runs and the best score is 0](/halo-notes/articles/assets/x-2132737146096353512/img9.jpg)
<center><i>TLA+ 找到并在浏览器复现的丢分 bug / The lost score that TLA+ found, reproduced in a browser</i></center>

<!-- bilingual:section -->

<!-- lang:zh -->

修复只需要一行代码。这个 bug 在 36 局测试里一次都没出现过，因为自动驾驶从不急躁。如果你在写自动保存、重试或同步这类东西：

<!-- lang:en -->

It takes just one line to fix. This bug didn’t come up in any of the 36 test runs, because an autopilot never gets impatient. If you’re writing something like autosave, retries, or sync:

<!-- /bilingual:section -->

```
Model the sync logic in TLA+. State the invariants in English.
Reproduce each counterexample in the actual implementation, and only then fix it.
```

<!-- bilingual:section -->

<!-- lang:zh -->

顺序问题用 TLA+；要证明对所有输入都成立的性质（比如连击倍率从不超过 10、退款从不超过实收金额）用 Lean。无论用哪个，你测的都是代码的模型，模型本身可能是错的。所以要读规则，并要求给出复现。

如果你不打算上 TLA+，[属性测试（property tests）](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)也是让 agent 保持诚实的好办法：写下一个你认为不可能失败的断言（「完成的一局永远算数」），然后用 fast-check 或 Hypothesis 之类的库生成成千上万个输入来试图推翻它——暂停和重启也包括在内。

<!-- lang:en -->

Use TLA+ for ordering problems, and use Lean to prove properties that hold for all inputs (e.g. a combo multiplier is never above 10, or a refund is never more than the charge). With either of those, you’re testing a model of your code, so it can be wrong. Read the rules and demand the repro.

If you’re not up for TLA+, [property tests](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/) are a great way to keep agents honest. Write a statement you think can’t fail (“a finished run always counts”) and use a library like fast-check or Hypothesis to generate thousands of inputs that try to prove otherwise, pausing and restarting included.

<!-- /bilingual:section -->

## 7. 合上笔记本 / 7. Close the laptop

<!-- bilingual:section -->

<!-- lang:zh -->

Shred The Halls 的预告片有 17 个镜头、1,400 帧，一帧一帧渲染出来。这种事不需要有人守着。这篇文章的所有试玩也都是在云端跑的。

[云端会话](https://claude.dev/blog/claude-code-in-the-cloud/)的好处是：你合上笔记本它们也继续跑，而且你可以从任何地方回复它们。我很喜欢能出门走走的同事还在手机上继续推进游戏的感觉。趁你对成品还有直观反应的时候持续推进；一旦你知道「完成」长什么样，就可以放手交给它。

<!-- lang:en -->

The Shred The Halls trailer is 17 shots and 1,400 frames, drawn one at a time. No one has to be there to watch that. All the playtests for this post were run in the cloud.

The nice thing about [cloud sessions](https://claude.dev/blog/claude-code-in-the-cloud/) is they keep going when you close your laptop and you can reply to them from anywhere. I love being able to leave the house and still keep working on the game from my phone. Keep working while you're still reacting to what's been built and when you know what "done" means you can hand it over.

<!-- /bilingual:section -->

![桌面会话菜单里的「Continue in cloud」选项，旁边是极光村庄场景里运行中的游戏 / The desktop session menu with the Continue in cloud option, next to the game running in the aurora village scene](/halo-notes/articles/assets/x-2132737146096353512/img10.jpg)
<center><i>把本地会话移交云端 / Handing a local session over to the cloud</i></center>

<!-- bilingual:section -->

<!-- lang:zh -->

只要你的电脑保持唤醒，本地开发也一样可以离开人。

<!-- lang:en -->

You can also step away from local development if your computer is kept awake.

<!-- /bilingual:section -->

![对照表：把工作交给云端、用手机启动本地工作、保持本地工作运行（开盖），各自的终端命令与桌面端设置 / Reference table: handing work to the cloud, starting local work from your phone, and keeping local work running with the lid open — terminal commands and desktop settings for each](/halo-notes/articles/assets/x-2132737146096353512/img11.jpg)
<center><i>云端移交、手机启动与保持唤醒的对照设置 / Cloud handoff, phone-started sessions, and keep-awake settings</i></center>

![桌面端设置：允许手机和 claude.ai 在这台电脑上启动会话，以及 Claude 工作期间保持电脑唤醒的开关 / Desktop settings: letting your phone and claude.ai start sessions on this computer, plus the keep-computer-awake toggles](/halo-notes/articles/assets/x-2132737146096353512/img12.jpg)
<center><i>远程控制与睡眠设置 / Remote Control and sleep settings</i></center>

<!-- bilingual:section -->

<!-- lang:zh -->

机器连上之后，同一个项目可以同时使用两种环境。比如某个任务需要你的 VPN 或模拟器来验证触摸输入，你可以要求它那个线程在你的机器上运行。

离开之前，记得保护好 main 分支并开启 auto 模式。云项目线程不会应用你仓库的 hooks 和权限规则，所以要把必须的检查放进 CI，并尽量少分享密钥。配置的起手式可以参考 Claude Code [最佳实践](https://code.claude.com/docs/en/best-practices)。

对于本地会话，你还可以更进一步：为任何无法挽回的操作添加 [deny 规则](https://code.claude.com/docs/en/permissions)——比如丢弃未提交的改动。Claude Code 会在 auto 模式插手之前先检查这些规则。

<!-- lang:en -->

Once your machine is connected, you can use both environments for a single project. For example, if a task requires your VPN or the simulator to verify touch inputs, you can request that its thread be run on your machine.

Make sure you protect your main branch and set up auto mode before walking away. Cloud project threads won’t apply your repo’s hooks or permission rules, so include required checks in CI and minimize the number of secrets you share. For a starting point on the setup, see the Claude Code [best practices](https://code.claude.com/docs/en/best-practices).

For local sessions, you can go a step further and add [deny rules](https://code.claude.com/docs/en/permissions) for anything you can’t take back, such as throwing away uncommitted changes. Claude Code checks those before auto mode even gets a look.

<!-- /bilingual:section -->

## 8. 把本地会话当收件箱用 / 8. Treat local sessions like an inbox

<!-- bilingual:section -->

<!-- lang:zh -->

有时候最好还是本地跑。我的云端会话没有 GPU，Shred The Halls 每帧要渲染一到三秒。截个图是够了，但它没法告诉我雪崩到底顺不顺畅。

在终端里运行 claude agents，可以看到[你所有后台会话的列表](https://code.claude.com/docs/en/agent-view)。你也可以输入一个任务来启动新会话，它会在动手改动之前先进入一个全新的 worktree。

<!-- lang:en -->

Sometimes it’s best to run things locally. In my cloud session with no GPU, Shred The Halls was taking between one and three seconds per frame to render. That’s good enough for a screenshot, but it doesn’t tell me if the avalanche is running smoothly or not.

In the terminal, you can run claude agents to see [a list of all your background sessions](https://code.claude.com/docs/en/agent-view). You can also launch a new one by typing in a task and it will move into a fresh worktree before making changes.

<!-- /bilingual:section -->

![终端的 agents 列表：极光线程已开 PR 待评审，ghost rider 等待输入，雪崩卡顿、iOS 触摸、对手配速正在进行中 / The terminal agents list: the aurora thread has a PR ready for review, ghost rider needs input, and avalanche stutter, iOS touch and rival pace are working](/halo-notes/articles/assets/x-2132737146096353512/img13.png)
<center><i>后台会话一览 / A list of background sessions</i></center>

<!-- bilingual:section -->

<!-- lang:zh -->

在[桌面应用](https://code.claude.com/docs/en/desktop)里，Claude 能读取你其他本地桌面会话并给它们发消息，所以你可以问其中一个：「我哪些会话需要我？ghost rider 和 rival pace 的改动是不是快冲突了？」然后你可以 Option-点击（Windows 和 Linux 上是 Alt）一个会话，在分屏视图里打开它。

<!-- lang:en -->

In the [desktop app](https://code.claude.com/docs/en/desktop), Claude can read and message your other local desktop sessions, so you can ask one of them, “Which of my sessions need me, and are the ghost rider and rival pace changes about to conflict?” You can then Option-click a session (Alt on Windows and Linux) to open it in a split view.

<!-- /bilingual:section -->

![桌面应用分屏：左侧会话回答「ghost rider 和 rival pace 会冲突，先合并 ghost rider」，右侧 iOS 触摸会话询问转向应该从哪里开始 / Desktop split view: one session answering that ghost rider and rival pace will conflict and to merge ghost rider first, the other asking where steering should start](/halo-notes/articles/assets/x-2132737146096353512/img14.jpg)
<center><i>会话之间互相读取与回答 / Sessions reading and answering each other</i></center>

<!-- bilingual:section -->

<!-- lang:zh -->

一些能让本地体验更好的做法：

- 把你的开发用 .env 文件列进 .worktreeinclude，这样[新 worktree](https://code.claude.com/docs/en/worktrees) 一创建就有它。

- 让 Claude 给每个 worktree 分配自己的端口和数据库，免得一个会话在另一个会话里乐呵呵地验证雪崩。

- 如果你希望新 worktree 基于你尚未推送的提交而不是远程默认分支，把 worktree.baseRef 设为 "head"。

- 如果你身处一个信得过的仓库，可以用 /ship 结束一个前台终端会话。Claude 会[创建一个 PR](https://code.claude.com/docs/en/ship-command)、评审它，并一路打穿 CI 失败和评论，直到它可以被你合并。

我仍然希望任何有风险的改动、以及其他代码将要效仿的模式，都有[人来读一遍](https://claude.dev/blog/solving-code-review-at-anthropic/)——或者（通过 Claude 给出的证据）验证一遍。

<!-- lang:en -->

Some things that make the local experience even better:

- List your dev .env file in .worktreeinclude so that [new worktrees](https://code.claude.com/docs/en/worktrees) will have it when they’re first created.

- Ask Claude to assign each worktree its own port and database, to prevent one session from happily verifying the avalanche in another.

- Set worktree.baseRef to "head" if you want new worktrees to be based on your unpushed commits rather than the remote’s default branch.

- If you’re in a repo you trust, you can finish a foreground terminal session by running /ship. Claude will [create a PR](https://code.claude.com/docs/en/ship-command), review it, and fight through CI failures and comments until it’s ready for you to merge.

I still want [a human to read](https://claude.dev/blog/solving-code-review-at-anthropic/) or verify (via Claude's evidence) anything risky and any patterns that other code will follow.

<!-- /bilingual:section -->

![图解：改动风险越高越需要人来把关——菜单笔误绿灯即合、新滑行手感要你亲自试滑、新存档格式要你亲自读代码 / Diagram: the riskier the change, the more it needs a person — a menu typo merges on green, new carving feel needs you to ride it, a new save format needs you to read the code](/halo-notes/articles/assets/x-2132737146096353512/img15.jpg)
<center><i>改动合并前谁来把关的示例 / An example of who looks at what before a change merges</i></center>

## 9. 让它压缩 / 9. Let it compact

<!-- bilingual:section -->

<!-- lang:zh -->

对话变长时，Claude 会把它替换成一份摘要，然后继续工作。在当前的 1M token 模型上，这默认发生在[大约 40 万 token 的位置](https://code.claude.com/docs/en/model-config#compaction-near-400k-on-a-1m-model)，我的建议是别动这个默认。

摘要的问题是会丢失一些细节——尽管大部分时候这没什么大不了。所以问问自己：一个新会话能不能仅凭磁盘上的东西恢复过来？我无意中测过一次：试玩 Shred The Halls 的那个会话有全部的游戏文件，但完全没有我们的对话记录，而它几分钟内就重新滑起来了。

它没能恢复的是「原因」。游戏的存档名是 clawdmus，没人记录过为什么。但如果你为了贴合标题把它改规整了，所有玩家已解锁的滑板就都没了。你的根 CLAUDE.md 会在每次压缩后重新加载，所以我会在里面留一条备注：

<!-- lang:en -->

When the conversation gets long, Claude will replace it with a summary and keep working. On the current 1M-token models, this happens by default [around the 400k token mark](https://code.claude.com/docs/en/model-config#compaction-near-400k-on-a-1m-model), and I’d leave this alone.

The problem with summaries is that they lose some of the detail - though this is largely fine for the most part. So ask yourself if a new session could resume from what’s on disk. I tested this by accident. The session that playtested Shred The Halls had all of the game files but none of our conversation, and it was able to ride within minutes.

What it wasn’t able to recover were the reasons. The game saves under the name clawdmus, and nobody had documented why. But if you clean that up to match the title, then all of your players will lose their unlocked boards. Your root CLAUDE.md gets reloaded after every compaction, so I’d keep a note in there:

<!-- /bilingual:section -->

```
On long tasks, keep a NOTES.md with the goal, what we decided and why, what didn't work, and what's next. Go read it after you compact.
Don't rename the clawdmus save key. Existing saves depend on it.
```

<!-- bilingual:section -->

<!-- lang:zh -->

这些笔记在你迁到云端、或者周一回来的时候也会帮到你。如果你想一开始就避免把对话弄乱，支线问题用 /btw，想撤销一段弯路用 /rewind，而不是跟它争论。你也可以告诉 Claude 接下来的打算：/compact keep the carving and camera decisions, the trailer is next.

有时候一段弯路走得太远，已经没法撤销了。那我会把整个构建扔掉：让 Claude 把学到的东西写下来，然后用一段更好的开场白开一个新会话。

<!-- lang:en -->

Those notes will also help you when you move to the cloud, or when you’re back on Monday. If you want to avoid making a mess in the first place, use /btw for side questions, and use /rewind to undo a detour rather than arguing with it. You can also tell Claude what you plan to do next: /compact keep the carving and camera decisions, the trailer is next.

Sometimes a detour goes on for too long to undo. Then I’d throw the build away. Have Claude write down what you learned, and start a new session with a better first paragraph.

<!-- /bilingual:section -->

## 10. 让 Claude 打造你的工作环境 / 10. Have Claude build your setup

<!-- bilingual:section -->

<!-- lang:zh -->

当你发现自己在想「Claude Code 要是还能做某件事就好了」的时候，把它描述出来，然后[要一个 mod](https://claude.dev/blog/getting-started-with-claude-code-mods/)。Mod 在终端和桌面端都能用。

举个例子，我让 Claude 做了 Blast Radius——它会拦下危险命令并向你展示它会改动什么；还有 Token Weather——我的上下文窗口天气预报。（是的，我知道我说过让它压缩。我只是喜欢在出发滑行之前先看看天气。）

<!-- lang:en -->

When you find yourself wishing Claude Code could do something extra, describe it and [ask for a mod](https://claude.dev/blog/getting-started-with-claude-code-mods/). Mods work in the terminal and on desktop. 

For example, I had Claude build Blast Radius, which pauses a dangerous command and shows you what it will change, and Token Weather, which is a forecast for my context window. (Yes, I know I said to let it compact. I just like to know the weather before I ride.)

<!-- /bilingual:section -->

![终端会话：三个后台子代理分头测试雪崩模式，只有一个发现可复现，底部是 Token Weather 上下文用量条 / Terminal session: three background subagents stress-testing avalanche mode with only one reproducible finding, and the Token Weather context-usage bar at the bottom](/halo-notes/articles/assets/x-2132737146096353512/img16.png)
<center><i>后台子代理的试测与上下文「天气」 / Background subagent testing and the context weather</i></center>

<!-- bilingual:section -->

<!-- lang:zh -->

如果你同一件事做了好几遍，就把它自动化。同一个问题纠正过两次？写一条 lint 规则。一个 bug 从你眼皮底下溜过去了？问问本该由哪个检查抓住它，然后让 Claude 在修复的同时把那个检查加上。发现自己在反复发同一条提示？用定时任务，连第一条提示都不用你发。这是给 Shred The Halls 配的「滑雪巡逻队」：

<!-- lang:en -->

If you’re doing the same thing multiple times, automate it. Have you corrected the same issue twice? Make a lint rule. And when a bug gets past you, ask which check should have caught it, then have Claude add that check along with the fix. You find yourself sending the same prompt over and over? Use a scheduled task, and you don’t even have to send the first prompt. Here’s a ski patrol for Shred The Halls:

<!-- /bilingual:section -->

```
/schedule every night, ride Shred The Halls with every rider in every
mode. If anyone gets stuck or a high score doesn't save, open a PR
with a repro and a fix. Otherwise stop.
```

<!-- bilingual:section -->

<!-- lang:zh -->

Claude 不会每次修复都对。如果你早上醒来看到一个你不会合并的 PR，就把 Claude 缺的东西补进上面那条提示里，这样第二天晚上它就知道。新模型发布时，运行 /doctor prompt-audit，找出那些可以从你的配置里删掉的旧指令。

<!-- lang:en -->

Claude won’t get every fix right. If you wake up to a PR you wouldn’t merge, add what Claude was missing to the prompt above, so it knows the next night. And when a new model comes out, run /doctor prompt-audit to find old instructions you can delete from your setup.

<!-- /bilingual:section -->

## 今晚就试试 / Try it tonight

<!-- bilingual:section -->

<!-- lang:zh -->

要有野心！挑出那个你一直拖着没做的更大任务。

给它一段一整段的说明，要求一个演示视频，然后去睡觉。第二天早上，想好你要发的第二条消息是什么，再问 Claude：要靠自己走到那一步，它当时需要什么。

<!-- lang:en -->

Be ambitious! Pick the bigger task you've been putting off. 

Give it a paragraph-long explainer, request a demo video and sleep. Then, in the morning, figure out what second message you want to send and ask Claude what it would have needed to get there on its own.

<!-- /bilingual:section -->

![Pangram 文本分析：本文 97% 由人类撰写 / Pangram text analysis: 97 percent of this text was written by a human](/halo-notes/articles/assets/x-2132737146096353512/img17.png)
<center><i>作者附上的文本来源分析：97% 人类撰写 / The author's text-provenance analysis: 97 percent human-written</i></center>
