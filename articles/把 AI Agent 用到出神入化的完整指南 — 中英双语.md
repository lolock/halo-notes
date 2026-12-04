# 如何把 AI Agent 用到出神入化（Claude、Grok Bot、Gemini 等） / How to get dangerously good with AI agents

- 原始链接：https://x.com/i/article/2128540039353139200
- 作者：Greg Isenberg（@gregisenberg）
- 发布时间：2026-12-03

---

<!-- bilingual:section -->

<!-- lang:zh -->

这是一份关于如何用好 AI agent、把它们的价值榨干的实战指南。如果你正在创业、求职或想升职加薪，这可能是当下最值得学习的技能。

如果你坚持读到这篇文章的结尾，你对 AI 的运用水平大概率会超过 99.9% 的人。

大多数人每天都在用 AI，却只发挥出了它一小部分的能力。他们打开聊天框，输入一个问题，得到一个还过得去的答案，然后就翻篇了。

真正拉开差距的人用的是同样的模型，但他们在模型外围搭了一整套系统：一套向它下达任务简报的方式、一个它能读取的记忆库、针对重复性工作写好的操作指令，以及一套检验这一切是否真正有效的测试方法。

我觉得奇怪的是，这些内容几乎没人讲清楚。你总听人说要搭建记忆系统、写自己的技能文件、跑评测，但从来没有人手把手教你怎么做！！

所以我写下了这份如果我从零开始会希望看到的指南。它分为七个部分，每一部分都附带可以直接复制使用的提示词和文件。

<!-- lang:en -->

The defacto guide for using AI agents and getting more out of 'em. Probably the most important skill to learn right now if you're starting a company, wanting to get hired or want to get a raise.

If you stick around to the end of this article, you'll probably be able to use AI better than 99.9% of people.

Most people use AI every day and still get a fraction of what it can do. They open a chat, type a question, get a decent answer and move on.

The people getting a real edge are using the same models but  what they have is a setup around the model: a way of briefing it, a memory it can read, written instructions for the jobs they repeat, and a way to test whether any of it is working.

What I find strange is how little this gets explained, like you hear that you should build a memory system, write your own skills and run evals, and then nobody shows you how!!

So I wrote the guide I'd want if I were starting from zero. It has seven parts, and each one comes with prompts and files you can copy.

<!-- /bilingual:section -->

![优势来自模型外围的系统搭建：任务简报、记忆、技能、评测和品味 / The edge is the setup around the model](/halo-notes/articles/assets/x-2128546860163879229/fig1.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

每个人的起点都是中间那个相同的模型。它下面的五个方框对应本指南的前五个部分，最后两部分则是关于如何让这套系统跑得更远。

<!-- lang:en -->

Everyone starts with the same model in the middle. The five boxes under it are the first five parts of this guide, and the last two parts are about running more of it.

<!-- /bilingual:section -->

## 先决定你的 agent 住在哪里 / First, pick where your agents live

<!-- bilingual:section -->

<!-- lang:zh -->

Agent 工具有两类（这份指南对两类都适用）。

第一类运行在你自己的电脑上，以一个文件夹里的文件为中心。Claude Code 和 Codex 就是这种工作方式，你自己托管的开源方案也是如此，比如 Hermes Agent 和 OpenClaw。你能看到每一个文件，可以把全部内容放进 git 管理，还可以让不同的模型对着同一个文件夹工作。这份指南里的大多数例子就是为这一类写的。

第二类运行在云端，即使你合上笔记本它也一直在运行。Grok Bot 是目前讨论最多的一个（也是我个人最喜欢的！！）。你给每个 bot 分配一个角色，它保有自己的记忆；这些 bot 在云端的电脑上工作，你还可以把几个 bot 放进一个群聊里，让它们互相交接工作。

如果你走 Grok Bot 路线，这份指南的每个部分都能干净地映射过去。我写进 AGENTS.md 的规则放进 bot 的描述里；记忆文件夹变成 bot 的记忆。有一点值得知道：每个 bot 有自己的记忆，而技能是所有 bot 共享的。这意味着关于你和业务的事实必须喂给每一个需要它们的 bot，或者放在一个它们都会读取的共享文件里。定时任务在那里叫 routine。第六部分的并行方案则变成一个群聊：一个 bot 负责派发工作，另一个的唯一职责是检查工作。

我不建议你在这个决定上纠结太久。选一个你每天都会打开的工具就行；如果你不是技术出身，云端 bot 是更容易的起点。无论选哪个，我仍然建议把记忆、技能和评测都以纯文件的形式保留一份副本，这样当更好的东西出现时，你随时可以迁移。

<!-- lang:en -->

There are 2 kinds of agent tools (this guide works with either).

The first kind runs on your own computer inside a folder of files. Claude Code and Codex work this way, and so do open source options you host yourself, like Hermes Agent and OpenClaw. You see every file, you can keep it all in git, and you can point different models at the same folder. Most of the examples in this guide are written for this kind.

The second kind runs in the cloud and stays on when your laptop is closed. Grok Bot is the one most people are talking about right now (and is my personal fav!!). You give each bot a role and it keeps its own memory, the bots work on a cloud computer, and you can put several of them in a group chat where they hand work to each other.

If you go the Grok Bot route, the parts of this guide map over cleanly. The rules I put in AGENTS.md go in the bot's description. The memory folder becomes the bot's memory, and it's worth knowing that each bot keeps its own memory while skills are shared across all of your bots. That means facts about you and the business have to be given to every bot that needs them, or kept in a shared file they all read. A schedule is called a routine. And the parallel setup in part six becomes a group chat, with one bot that routes the work and one whose only job is to check it.

I wouldn't spend long on this decision. I'd pick the one you'll open every day, and if you're not technical, a cloud bot is the easier place to start. Whichever you choose, I'd still keep a copy of your memory, skills and evals as plain files, so you can move when something better comes along.

<!-- /bilingual:section -->
## 1. 像带新人一样给它下简报 / 1. Brief it like a new hire

<!-- bilingual:section -->

<!-- lang:zh -->

好的提示词本质上就是写一份好的任务简报。有人只输入一句话，得到一个平庸的答案，就去怪模型，但模型手里只有那一句话可以用。

想想你会怎么把一个项目交给一位第一天上班的聪明人。你会告诉他你想要什么、为什么重要、完成的标准是什么，以及要避开哪些坑。Agent 需要的东西完全一样，而且最好每次都按同一个格式写下来。

<!-- lang:en -->

Good prompting is mostly writing a good brief. When someone types one line and gets an average answer, they usually blame the model, but the model only had one line to work with.

Think about how you'd hand a project to a smart person on their first day. You'd tell them what you want and why it matters, what finished looks like, and what to stay away from. An agent needs the same things, and it helps to write them down the same way every time.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

> 目标：[我想要什么，为什么重要]
> 背景：[这是给谁用的，已经有什么，先读哪些文件]
> 完成标准：[确切的产出、格式、长度]
> 避免：[我以前踩过的坑，我不想要的东西]
> 自查：[在拿给我看之前怎么验证]
>
> 开始之前，先就任何不清楚的地方问我最多五个问题。

<!-- lang:en -->

> Goal: [what I want, and why it matters]
> Context: [who this is for, what already exists, files to read first]
> Done looks like: [the exact output, the format, the length]
> Avoid: [mistakes I've seen before, things I don't want]
> Check your work: [how to test it before you show me]
> 
> Before you start, ask me up to five questions about anything unclear.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

这份简报的最后一行比前面所有内容加起来都管用。当 agent 在动手之前先向你提问时，它会在修补成本最低的时候发现你思路里的漏洞。

下面是这个模板填入真实任务后的样子。

<!-- lang:en -->

The last line of that brief does more work than the rest of it. When the agent asks you questions before it starts, it finds the holes in your thinking while they're still cheap to fix.

Here's what the template looks like filled in for a real task.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

> 目标：写十一月的投资人月报。这个月有两位投资人正在决定是否参与过桥轮，所以必须写得清楚、准确。
> 背景：先读 brain/projects/fundraise.md 和 updates/ 里最近三期月报。数据在 metrics/november.csv 里。
> 完成标准：一封不超过 300 词的邮件。先摆数据，然后两个进展、一个问题和一个请求。
> 避免：任何形容增长的形容词。任何不在 CSV 里的数字。上次被我否决的「激动人心的一个月」式开头。
> 自查：每个数字都和 CSV 核对一致。然后以一个挑剔的投资人视角通读一遍，告诉我他们会质疑什么。
>
> 开始之前，先就任何不清楚的地方问我最多五个问题。

<!-- lang:en -->

> Goal: Write the November investor update. Two investors are deciding on the bridge round this month, so it needs to be clear and accurate.
> Context: Read brain/projects/fundraise.md and the last three updates in updates/. The numbers are in metrics/november.csv.
> Done looks like: One email under 300 words. Numbers first, then two wins, one problem and one ask.
> Avoid: Adjectives about growth. Any number that isn't in the CSV. The "exciting month" opening I rejected last time.
> Check your work: Every number matches the CSV. Then read it once as a skeptical investor and tell me what they'd push back on.
> 
> Before you start, ask me up to five questions about anything unclear.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

遇到任何大事，我还会要求它先给出计划，并在开工前亲自批准。如果你在意风格，给它看一个你非常喜欢的例子和一个你无法忍受的例子，因为例子比形容词教得快得多。

如果你不确定一份简报是否足够清楚，想象把它交给一个没有任何背景信息的聪明实习生。如果他们仅凭这一页纸就能把活干好，agent 也可以。

模板用顺手之后，有几件事值得加上。

我会用语音口述简报而不是打字。大多数人打字时只写一行，说话时却能说上两分钟，而那两分钟里恰恰装着 agent 缺的上下文。口述出来的简报可以很乱，因为你可以让 agent 把你说的话整理进模板，再拿给你确认。

「避免」一栏里最有用的内容，是你已经试过但行不通的东西。这样 agent 就不会把你上周刚否决过的点子再端上来一次。

Agent 默认会附和你，所以我会故意要求它唱反调。等它给出计划之后，问它：如果这个项目是它自己的，它会有什么不同的做法？你漏掉了什么？这个回答常常比计划本身更有价值。

当结果不理想时，人们很容易直接手动改掉产出然后翻篇。我会回去修改简报，然后重跑一次。这要多花几分钟，但改进后的简报下次还在。

我也会把每份简报存进一个文件夹。那些你反复重用的简报，正在告诉你要写哪些技能文件——第三部分就会讲到。

<!-- lang:en -->

For anything big, I'd also ask for a plan and approve it before any work begins. And when you care about style, show it one example you love and one you can't stand, because examples teach faster than adjectives do.

If you're not sure a brief is clear enough, imagine handing it to a smart intern who has no other context. If they could do the job from that page alone, an agent can too.

There are a few things I'd add once the template feels natural.

I'd dictate briefs instead of typing them. Most people write one line when they type and talk for two minutes when they speak, and those two minutes hold the context the agent was missing. The brief can come out messy, because you can ask the agent to sort what you said into the template and show it back to you.

The most useful thing to put under Avoid is whatever you already tried that didn't work. It saves the agent from handing you the same idea you rejected last week.

Agents also agree with you by default, so I'd ask for disagreement on purpose. After it shows you the plan, ask what it would do differently if the project were its own, and what you're missing. The answer is often better than the plan.

When a result misses, it's tempting to fix the output by hand and move on. I'd go back and fix the brief, then run it again. It takes a few more minutes, and the improved brief is still there the next time you need it.

I'd save every brief in a folder as well. The ones you keep reusing are telling you which skills to write, and we'll get to those in part three.

<!-- /bilingual:section -->
## 2. 给它一套记忆 / 2. Give it a memory

<!-- bilingual:section -->

<!-- lang:zh -->

没有记忆，每个会话都从零开始，你会发现一天里花在「重新解释自己」上的时间多得惊人。记忆系统听起来很复杂，但它其实就是一个装纯文本文件的文件夹，agent 在做任何事之前都会先读它。

你可以从寥寥几个文件开始。

<!-- lang:en -->

Without a memory, every session starts from zero and you spend a surprising part of your day explaining yourself again. A memory system sounds complicated, but it's a folder of plain text files that your agent reads before it does anything.

You can start with a handful of files.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

> brain/
>    AGENTS.md：规则（先读哪些文件、永远不要覆盖、新增内容一律加日期）
>    me.md：我是谁、我怎么决策、我在乎什么
>    voice.md：我怎么写作，附上我喜欢的范例和我讨厌的范例
>    facts.md：关于我和公司的、agent 可以如实引用的事实
>    decisions.md：我做过什么决定、什么时候、为什么
>    people/：每个共事的人一页
>    projects/：每个项目一页（目标、进展、尝试过什么）

<!-- lang:en -->

> brain/
>    AGENTS.md: the rules (read these files first, never overwrite, always add the date)
>    me.md: who I am, how I make decisions, what I care about
>    voice.md: how I write, with examples I love and examples I hate
>    facts.md: true things about me and the company that agents may say
>    decisions.md: what I decided, when, and why
>    people/: one page per person I work with
>    projects/: one page per project (the goal, the status, what we've tried)

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

最重要的文件是 AGENTS.md，因为它告诉 agent 如何使用其它所有文件。大多数 agent 工具会在每次会话开始时寻找这样一个文件。Claude Code 管它叫 CLAUDE.md，很多其它工具用 AGENTS.md，所以先确认你的工具认哪个名字。

<!-- lang:en -->

The file that matters most is AGENTS.md, because it tells the agent how to use everything else. Most agent tools look for a file like this at the start of every session. Claude Code calls it CLAUDE.md and many others use AGENTS.md, so check which name yours expects.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

> 做任何任务之前，先读 me.md、voice.md 和 facts.md。
> 如果任务涉及某个人或某个项目，把对应的页面也读了。
> 永远不要删除这个文件夹里的任何东西。新增事实一律标注当天日期。
> 如果两个文件互相矛盾，告诉我并问哪个是对的。
> 如果你不确定某件事是否属实，问我，不要猜。

<!-- lang:en -->

> Before any task, read me.md, voice.md and facts.md.
> If the task names a person or a project, read their page too.
> Never delete anything in this folder. Add new facts with today's date.
> If two files disagree, tell me and ask which one is right.
> If you're unsure whether something is true, ask me instead of guessing.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

我会把这个文件夹放进 git 管理，这样每一次修改都有历史记录；如果你喜欢以笔记的方式阅读它，也可以在 Obsidian 里打开。

最快的填充方式是说。花二十分钟大声回答关于你自己和生意的问题，让 agent 把你说的话整理进对应的文件。

如果你不知道从何开始，就让 agent 来主导这场对话。

<!-- lang:en -->

I'd keep the folder in git so every change has a history, and you can open it in Obsidian if you like reading it as notes.

The quickest way to fill it is to talk. Spend twenty minutes answering questions out loud about yourself and your business, and have the agent sort what you said into the right files.

If you don't know where to begin, let the agent run the conversation.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

> 采访我，好让你填写 me.md、voice.md 和 facts.md。
> 一次只问一个问题，等我回答。
> 先问生意是做什么的、服务谁，再问我怎么做决策，然后问哪些说法我绝不想让别人用在我们身上。
> 问满 25 个问题后停下，把文件写出来。

<!-- lang:en -->

> Interview me so you can fill in me.md, voice.md and facts.md.
> Ask one question at a time and wait for my answer.
> Start with what the business does and who it's for, then how I make decisions, then what I never want said about us.
> Stop after 25 questions and write the files.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

你手头还躺着多年积累下来的现成素材，它们本来就在描述你。我会让 agent 读我已发送的邮件，据此写出 voice.md，并引用真实句子作为范例。通话转录、旧提案、过往文章都可以用同样的方式处理。

在那之后，这个文件夹必须持续生长，否则就会过时，所以我会在每个任务结束时附上同一个要求。

<!-- lang:en -->

You also have years of material sitting around that already describes you. I'd point the agent at my sent emails and ask it to write voice.md from them, quoting real sentences as the examples. Call transcripts, old proposals and past posts work the same way.

After that, the folder has to keep growing or it goes stale, so I'd end every task with the same request.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

> 在你结束之前，更新这个知识库。关于我、这个项目或这个人，你学到了哪些下次会想知道的东西？把它加进对应的文件并标注今天的日期。如果里面有什么内容已经不对了，修正它并说明改了什么。

<!-- lang:en -->

> Before you finish, update the brain. What did you learn about me, this project or this person that you'd want to know next time? Add it to the right file with today's date. If something in there is now wrong, fix it and say what changed.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

当你不再需要重复自己的时候，就说明它起作用了。如果你不得不把同一件事对 agent 讲第二遍，那就是文件夹里缺了什么的信号。

有两个习惯能让这个文件夹长期保持健康。第一个是把每个文件控制在一页左右。Agent 每次任务都要读这些文件，文件越长，里面的内容被漏掉的可能性就越大。当一个文件超过一页，我会把它拆成两个。

第二个是每周清理，因为事实会过期，文件之间也会开始出现矛盾。

<!-- lang:en -->

You'll know it's working when you stop repeating yourself. If you ever have to tell an agent the same thing twice, that's a sign something is missing from the folder.

Two habits keep the folder healthy over time. The first is keeping each file to about a page. The agent reads these files on every task, and the longer a file gets, the more likely it is that something in it gets missed. When one runs past a page, I'd split it in two.

The second is a weekly cleanup, because facts go out of date and files start to disagree with each other.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

> 通读 brain/ 里的每一个文件。列出所有看起来过时的内容、所有两个文件互相矛盾的地方，以及所有被重复记录的内容。
> 每改一处之前先问我。

<!-- lang:en -->

> Read every file in brain/. List anything that looks out of date, anything two files disagree about, and anything that's written down twice.
> Ask me about each one before you change it.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

我还会加一个叫 inbox.md 的文件，用来接住白天冒出来的想法。任何时候想到什么就对着它说两句，一天结束时让 agent 把新增的几行分拣进对应的文件。

记忆在单个会话内部同样重要。一个会话跑得越久，里面堆积的旧指令、死胡同和工具输出就越多，回答的质量也会跟着下降。人们把这叫上下文腐烂。解法是以远超直觉的频率开新会话，而这只有在新会话能接上旧会话的进度时才可行。

<!-- lang:en -->

I'd also add a file called inbox.md for thoughts that come up during the day. You talk into it whenever something occurs to you, and at the end of the day the agent sorts the new lines into the right files.

Memory matters inside a single session too. The longer a session runs, the more old instructions, dead ends and tool output pile up in it, and the answers get worse. People call this context rot. The fix is to start fresh sessions far more often than feels natural, and that only works if the new session can pick up where the last one stopped.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

> 我们接下来要在一个新会话里继续。写一份 handoff.md，内容包括：
> - 我们决定了什么，为什么
> - 哪些已经完成，哪些还没做
> - 关键的文件
> - 我们试过但行不通的东西
> 控制在一页以内。

<!-- lang:en -->

> We're going to continue this in a new session. Write handoff.md with:
> - what we decided, and why
> - what's finished and what's left
> - the files that matter
> - what we tried that didn't work
> Keep it under one page.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

我会做到一个任务一个会话，只要 agent 开始自我重复或忘记你之前告诉过它的东西，就开一个新的。至于任务中间需要做的调研，我会让 agent 派一个子 agent 去读资料，带回一份简短的报告。它读过的一切都留在你的主会话之外，只有摘要回来。

<!-- lang:en -->

I'd use one session per task, and open a new one whenever the agent starts repeating itself or forgetting something you told it earlier. For research in the middle of a task, I'd ask the agent to send a subagent to do the reading and come back with a short report. Everything it read stays out of your main session, and only the summary comes back.

<!-- /bilingual:section -->
## 3. 写你自己的技能文件 / 3. Write your own skills

<!-- bilingual:section -->

<!-- lang:zh -->

一个技能就是为一件工作写的一页纸指令，用平实的英文（或中文）写成。如果你能把一项任务讲给同事听，你就能写出一个技能文件。

不过我不会从空白页开始写。更简单的做法是：先和 agent 一起把这件工作做一遍，纠正它直到结果正确，然后让它把学到的东西写下来。

<!-- lang:en -->

A skill is a one page set of instructions for one job, written in plain English. If you can explain a task to a coworker, you can write one.

I wouldn't start from a blank page, though. It's much easier to do the job once with your agent, correct it until the result is right, and then ask it to write down what it learned.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

> 把我们刚才做的事变成一个技能。包括：
> - 什么时候用它
> - 步骤，按顺序
> - 宣告完成之前要跑哪些检查
> - 今天我纠正过你的每一个错误
> 控制在一页以内，保存为 skills/[名称]/SKILL.md。

<!-- lang:en -->

> Turn what we just did into a skill. Include:
> - when to use it
> - the steps, in order
> - the checks to run before calling it finished
> - every mistake I corrected you on today
> Keep it to one page and save it as skills/[name]/SKILL.md.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

以每周团队周报为例，写出来的东西大致是这样的。

<!-- lang:en -->

Here's roughly what comes back, using a weekly team update as the example.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

```markdown
---
name: weekly-update
description: 写每周团队周报。当我要「周报」或「周五的更新」时使用。
---
1. 读 projects/ 里本周有变动的内容。
2. 从 metrics/this-week.csv 取数。永远不要估算数字，因为这封邮件会被人转发。
3. 按这个顺序写：数据、进展、问题、我需要什么。
4. 控制在 250 词以内，遵循 voice.md。
```
>
> 结束前检查：
> - 每个数字都和 CSV 一致。
> - 没有任何一句话以「Excited to share」开头。
>
> 要避免的错误：
> - 11 月 14 日：把一个只有口头意向的交易列为已成交。只统计已签约的。
> - 11 月 21 日：用了上周的 CSV。先看文件日期。

<!-- lang:en -->

```markdown
---
name: weekly-update
description: Write the weekly team update. Use when I ask for "the weekly update" or "Friday's update".
---
1. Read projects/ for anything that changed this week.
2. Pull the numbers from metrics/this-week.csv. Never estimate a number, because people forward this email.
3. Write it in this order: numbers, wins, problems, what I need.
4. Keep it under 250 words and follow voice.md.

Before you finish:
- Every number matches the CSV.
- No sentence starts with "Excited to share".

Mistakes to avoid:
- Nov 14: listed a deal as closed when it was only verbal. Count signed deals only.
- Nov 21: used last week's CSV. Check the date on the file first.
```

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

顶部的描述行最值得用心打磨。Agent 仅凭这一行决定要不要启用这个技能，所以我会用你平时开口要这件工作时真正会说的话来写它。

第一版总会有错误，这很正常。每错一次，你纠正一次，这条纠正就变成文件里新的一行。跑个五六次之后，它做这件工作的方式就和你一样了。

一个很好的入门技能，是你最不喜欢的那件每周必做的事，因为你会立刻感受到差别。接下来我会加上你每天做的那件事，以及只有你会做的那件事。

最好让每个技能只管一件事，因为一个既写周报又开发票的技能，往往两件事都做不好。另外，每个技能都应该写明「完成长什么样」，这样 agent 才知道什么时候停手。

一个技能也可以是一个文件夹，而额外的文件往往正是它好用的原因。三个你喜欢的产出范例，教给 agent 的东西比再多一段规则都多；模板或一段小脚本也可以放进去。

我还会把原因写进步骤里。「永远不要估算数字」是一条 agent 能照做的规则，而「永远不要估算数字，因为这封邮件会被人转发」，能让它在你没想到的情况下也做出正确的判断。

想知道一个技能是否算写完了，就开一个全新会话——不带任何之前的对话——直接要这件工作。如果它只靠这个技能文件就做对了，就算准备好了。如果你发现自己在对话里补充上下文，那这些上下文本来就该写进文件里。

读一读别人公开发表的技能也很值得。我不会照抄内容，因为他们的工作和你的不一样，但你能从他们的组织方式里学到很多东西。

<!-- lang:en -->

The description at the top deserves the most care. The agent decides whether to use a skill from that line alone, so I'd write it with the phrases you say out loud when you ask for the job.

The first version will get things wrong, and that's fine. Each time it does, you correct it and the correction becomes a new line in the file. After five or six runs it does the job the way you would.

A good first skill is the weekly task you like least, since you'll feel the difference right away. From there I'd add the task you do every day and the task only you know how to do.

It helps to keep each skill to a single job, because a skill that writes the weekly update and also sends invoices tends to do both badly. It also helps if every skill says what finished looks like, so the agent knows when to stop.

A skill can also be a folder, and the extra files are often what make it good. Three examples of output you loved will teach the agent more than another paragraph of rules, and a template or a short script can sit in there too.

I'd write the reasons into the steps as well. "Never estimate a number" is a rule the agent can follow. "Never estimate a number, because people forward this email" lets it make a good call in a situation you didn't think of.

To find out whether a skill is finished, open a fresh session that has none of your earlier conversation and ask for the job. If it comes back right with only the skill to go on, it's ready. If you find yourself adding context in the chat, that context belongs in the file.

It's also worth reading skills that other people have published. I wouldn't copy what they say, since their job is different from yours, but you can learn a lot from how they lay a skill out.

<!-- /bilingual:section -->
## 4. 用评测检验它 / 4. Test it with evals

<!-- bilingual:section -->

<!-- lang:zh -->

这是最重要的部分，也恰恰是因为名字听起来很技术而被大家跳过的部分。

评测就是给你的 agent 出考题。你交给它一件你早就知道「好答案长什么样」的工作，然后给它的产出打分。接着改动系统里的一个变量，再考一次，只有分数上升了才保留这个改动。

我们大多数人跳过这一步，凭感觉评判自己的 agent。跑一个提示词，答案看着还行，就翻篇了。这在你改动某个东西之前都没问题——直到你改了，却分不清自己是改好了还是改坏了。

一个下午就能搭出你的第一套评测，我建议围绕单个技能来做。

<!-- lang:en -->

This is the part that matters most, and it's also the part people skip because the word sounds technical.

An eval is a test for your agent. You give it a job where you already know what a great answer looks like, and you score what comes back. Then you change one thing about your setup, run the test again, and keep the change only if the score went up.

Most of us skip this and judge our agents by feel. We run a prompt, the answer seems fine, and we move on. That works until you change something and can't tell whether you made things better or worse.

You can build your first eval in an afternoon, and I'd build it around a single skill.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

在写任何一道考题之前，先看看你的 agent 一直在做什么。打开它最近三十次跑这件工作的记录，看完整的会话过程，包括它中途采取的每一步。给每一次标上通过或不通过，并写一行哪里出了问题。

这是最不光鲜的一步，但最擅长做评测的人都会告诉你这是最重要的一步。看完三十个会话，你会发现同样四五种失败在反复出现，而这些失败正告诉你考题必须抓住什么。

首先，从你已经做过的工作里收集大约二十个真实案例：你回复过的邮件、修过的 bug、表现好的帖子。每个案例保存输入和优秀结果的样子。

每个案例可以是一个小文件夹。

<!-- lang:en -->

Before you write a single test, read what your agent has been doing. Open the last thirty times it ran that job and look at the whole session, including the steps it took along the way. For each one, write pass or fail and a line about what went wrong.

This is the least glamorous step, and the people who are best at evals will tell you it's the most important one. After thirty sessions you'll see the same four or five failures repeating, and those failures tell you what your test has to catch.

Start by collecting about twenty real cases from work you've already done, like emails you answered, bugs you fixed or posts that performed well. For each one, save the input and what a great result looked like.

Each case can be a small folder.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

> evals/weekly-update/cases/2026-10-17/
>    input.md：我当时的要求，加上需要的文件
>    great.md：我最终发出去的版本
>    notes.md：为什么这一版是好的

<!-- lang:en -->

> evals/weekly-update/cases/2026-10-17/
>    input.md: what I asked for, plus the files it needed
>    great.md: the version I ended up sending
>    notes.md: why this one was good

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

我会确保至少三分之一的案例是难的，包括几个 agent 过去做砸过的。如果每个案例都很容易，什么都能通过，你什么也学不到。

接下来需要一种给结果打分的方式。有些检查简单到可以用脚本做，比如长度、必须出现的事实、代码是否通过测试。其余的可以用第二个模型当裁判。

<!-- lang:en -->

I'd make sure at least a third of the cases are hard ones, including a few where the agent got it wrong in the past. If every case is easy, everything passes and you learn nothing.

Next you need a way to grade the results. Some checks are simple enough for a script, such as length, required facts or whether the code passes its tests. For everything else you can use a second model as the judge.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

> 你在给[某类工作]打分。
> 这是输入、产出，以及一个优秀答案的范例。
>
> 用 PASS 或 FAIL 回答每个问题，并附一句理由：
> 1. 每个事实和数字都正确吗？
> 2. 符合 voice.md 吗？
> 3. 避开了[我最常看到的那种失败]吗？
> 4. 我会不做任何修改直接把它发出去吗？
>
> 从严。拿不准就是 FAIL。

<!-- lang:en -->

> You are grading [type of work].
> Here is the input, the output, and an example of a great answer.
> 
> Answer each question with PASS or FAIL and one sentence of reasoning:
> 1. Is every fact and number correct?
> 2. Does it follow voice.md?
> 3. Does it avoid [the failure I see most often]?
> 4. Would I send this without editing it?
> 
> Be strict. If you're unsure, it's a FAIL.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

我会只用通过/不通过，不用 1 到 5 分的量表。三分并不能告诉你该修什么，而且两个裁判很少能对「什么叫三分」达成一致。三到六个是非题效果最好，而且每一题都应该来自你读会话时真实见过的失败。一轮的得分就是通过检查项的百分比。

裁判模型要和干活的模型不是同一家，因为模型对自己的产出总会手下留情。

在信任裁判之前，先拿它跟你自己对一对。手动给十个结果打分，把你的分数和裁判的比较。哪里不一致，就改评分标准，直到基本吻合为止。

还有第二种打分方式，特别适合写作和设计。把旧产出和新产出一起交给裁判，不说哪个是哪个，问它哪个更好、为什么。在两个东西之间做选择，比给单个东西打分容易——对模型如此，对人也是如此。

案例和评分器就位后，一段提示词就能跑完整个流程。

<!-- lang:en -->

I'd use pass or fail and skip the 1 to 5 scale. A three out of five doesn't tell you what to fix, and two judges rarely agree on what a three means. Somewhere between three and six yes-or-no questions works well, and each one should come from a failure you saw when you read the sessions. The score for a run is the percentage of checks that passed.

I'd use a different model for the judge than the one that did the work, because models tend to go easy on their own output.

Before you trust the judge, check it against yourself. Grade ten results by hand and compare your scores with the judge's. Where the two of you disagree, rewrite the rubric until you mostly match.

There's a second way to grade that works well for writing and design. You hand the judge the old output and the new output without saying which is which, and you ask which one is better and why. Picking between two things is easier than scoring one, for models and for people.

With the cases and the grader in place, one prompt can run the whole thing.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

> 用 evals/[名称]/cases 里的每个案例跑一遍[名称]技能。
> 用 evals/[名称]/grader.md 给每个结果打分，使用不同的模型。
> 把分数表写进 evals/[名称]/results/[今天].md。
> 列出最差的三个案例，解释各自为什么失败。
> 然后给出对技能的一个修改建议，要能修掉最多的失败。

<!-- lang:en -->

> Run the [name] skill on every case in evals/[name]/cases.
> Grade each result with evals/[name]/grader.md, using a different model.
> Write a table of scores to evals/[name]/results/[today].md.
> List the three worst cases and explain why each one failed.
> Then suggest one change to the skill that would fix the most failures.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

从这之后流程就简单了：在技能里改一处，重跑评测，分数上升就保留。当 agent 在真实工作中做错时，把那个例子加进案例集，下次就能被抓到。跑顺之后，可以安排它每晚自动运行。

有几个细节能让分数更可信。Agent 不会两次给出相同的答案，所以我会把每个案例跑三遍，看波动范围。一个这次通过、下次失败的技能，藏着会被平均分掩盖的问题。

我会在每个分数旁边记下成本和时间。一个让分数小涨但账单翻倍的改动，未必值得保留。

我还会留出五个案例，调优期间绝不看它们。每隔几周跑一遍，确认技能是真的把活干得更好，而不只是更会做你那二十个例子。

这套测试还很擅长告诉你该删什么。系统会随着时间积攒多余步骤：某个二次复核环节、某份几个月前加进去的长规则文件。开着某个步骤跑一遍评测，再关掉跑一遍，你很快就知道它值不值得留。

当新模型发布时，你也可以重跑一遍测试，亲眼看看它对你的工作到底有没有提升。

一旦信任了这套测试，你就可以把整个循环交给 agent。正是这一步会改变工作的感觉，因为技能会在你离开椅子的时候持续变好。这个模式此前因「让 agent 自动改进模型训练代码」的实践而流行开来，它对技能文件同样有效。

这套配置刻意设计得很窄。Agent 只能编辑一个文件，就是那个技能；它只有一个要优化的数字，就是通过率；它一次只改一处，跑评测，数字升了就保留改动，没升就撤销。

<!-- lang:en -->

From there the routine is simple. You change one thing in the skill, run it again, and keep the change if the score goes up. When the agent gets something wrong in real work, you add that example to the cases so it gets caught next time. Once it's running smoothly, you can schedule it to run every night.

A few details make the numbers easier to trust. Agents don't give the same answer twice, so I'd run each case three times and look at the spread. A skill that passes on one run and fails on the next has a problem that an average would hide.

I'd write down the cost and the time next to every score. A change that lifts the score a little and doubles the bill may not be worth keeping.

And I'd set aside five cases that you never look at while you're tuning. Every few weeks you run them to check that the skill got better at the job, and didn't only get better at your twenty examples.

The same test is also good at telling you what to delete. Setups collect extra steps over time, like a second review pass or a long rules file someone added months ago. If you run the eval with a step turned on and then turned off, you find out quickly whether it's earning its place.

And when a new model comes out, you can rerun the test and see for yourself whether it's better for your work.

Once you trust the test, you can hand the whole loop to the agent. This is the step that changes how the work feels, because the skill keeps getting better without you in the chair. The pattern got popular after researchers used it to let an agent improve a model's training code, and it works just as well on a skill file.

The setup is narrow on purpose. The agent may edit one file, which is the skill. It has one number to improve, which is the pass rate. It makes one change at a time, runs the eval, keeps the change if the number went up and undoes it if it didn't.

<!-- /bilingual:section -->

![只有当通过率上升时改动才会被保留 / The agent keeps a change only when the pass rate goes up](/halo-notes/articles/assets/x-2128546860163879229/fig2.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

Agent 不需要你在场就能绕这个循环跑，而它唯一被允许改动的就是技能文件。

<!-- lang:en -->

The agent goes around this loop without you, and the only thing it's allowed to change is the skill.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

> 你的任务是改进 skills/weekly-update/SKILL.md。
> 这是你唯一可以编辑的文件。绝不要碰案例或评分器。
>
> 最多重复 20 次以下循环：
> 1. 跑评测，记录通过率。
> 2. 读失败记录，挑出最常见的那一种。
> 3. 对技能做一处应该能修掉它的小改动。
> 4. 再跑评测。通过率升了就提交改动，没升就撤销。
> 5. 在 evals/weekly-update/log.md 里加一行，记录你尝试了什么、结果如何。
>
> 如果通过率达到 95% 就提前停止。然后把留存的五个案例跑一遍，汇报结果。

<!-- lang:en -->

> Your job is to improve skills/weekly-update/SKILL.md.
> That is the only file you may edit. Never touch the cases or the grader.
> 
> Repeat this up to 20 times:
> 1. Run the eval and record the pass rate.
> 2. Read the failures and pick the most common one.
> 3. Make one small change to the skill that should fix it.
> 4. Run the eval again. If the pass rate went up, commit the change. If it didn't, undo it.
> 5. Add a line to evals/weekly-update/log.md saying what you tried and what happened.
> 
> Stop early if the pass rate reaches 95 percent. Then run the five held-back cases once and report the result.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

我会在下班前启动它，第二天早上读日志。那段提示词里有两条规则保证它不作弊：如果 agent 能改案例或评分器，它可能会把测试变容易，而不是把技能变好，所以这两样必须锁死；而结尾的留存案例会告诉你，技能是真的进步了，还是只学会了你那几个例子。

<!-- lang:en -->

I'd start it before I leave for the day and read the log the next morning. Two rules in that prompt keep it honest. If the agent can edit the cases or the grader, it may make the test easier when it should be making the skill better, so those stay locked. And the held-back cases at the end tell you whether the skill really improved or only learned your examples.

<!-- /bilingual:section -->
## 5. 打磨你的品味和主观能动性 / 5. Work on your taste and your agency

<!-- bilingual:section -->

<!-- lang:zh -->

当人人都能用上同样的模型时，产出就开始长得越来越像。真正拉开差距的，是能不能分辨出卓越与平庸，以及选择去攻哪些问题。

品味是两者中更容易下功夫的一个，因为你可以把它写下来。

<!-- lang:en -->

When everyone has access to the same models, a lot of the output starts to look alike. What still separates people is whether they can tell great work from average work, and which problems they decide to go after.

Taste is the easier one to work on, because you can write it down.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

> taste.md
>    我喜欢的作品：五个例子，每个附一句为什么
>    我讨厌的作品：五个例子，每个附一句为什么
>    永远要：[我希望所有东西都有的特质]
>    绝不要：[我每次都会砍掉的东西]
>    及格线：我愿署上自己的名字、发给我敬重的人

<!-- lang:en -->

> taste.md
>    Work I love: five examples, with one line each on why
>    Work I hate: five examples, with one line each on why
>    Always: [things I want in everything]
>    Never: [things I cut every time]
>    The bar: I'd put my name on this and send it to someone I respect

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

这个文件是靠拒绝喂养出来的。每次你否掉一个东西，写一句为什么，加进文件里。一个月后，里面就有了几十条你真实的意见，而你的 agent 们在动手之前会通读所有这些。

凭空描述自己的品味很难，所以我会让对比来代劳。让 agent 就同一件事出五个版本，挑出你会发出去的那个，用一句话说清其它几个输在哪。这些句子都进文件。

我还会专门留一个文件夹，收藏那些别人做的、让你希望自己也能做出来的东西。一张截图加一句好在哪里就够了，agent 开工前可以通读整个文件夹。

等文件积累了一些历史，你就可以问 agent 它看到了什么。

<!-- lang:en -->

The file gets good through rejection. Every time you turn something down, write one sentence about why and add it to the file. After a month it holds a few dozen of your real opinions, and your agents read all of them before they start.

Describing your taste from scratch is hard, so I'd let comparisons do the work. Ask the agent for five versions of the same thing, pick the one you'd send, and say in a sentence why the others lost. Those sentences go into the file.

I'd also keep a folder of things other people made that you wish you'd made. A screenshot and one line about what's good in it is enough, and the agent can read the whole folder before it starts.

Once the file has some history, you can ask the agent what it sees.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

> 读 taste.md 和最近 20 个我批准或否决的东西。
> 告诉我我的规则似乎是什么，包括那些我没写下来的。
> 每条都给我看证据。

<!-- lang:en -->

> Read taste.md and the last 20 things I approved or rejected.
> Tell me what my rules seem to be, including any I haven't written down.
> Show me the evidence for each one.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

通常你会发现一两条自己都没意识到的规则。

我还会把这个文件交给一个评审 agent，这样标准的守门员就不止你一个。

<!-- lang:en -->

You'll usually find a rule or two you didn't know you had.

I'd also hand that file to a reviewer agent, so you aren't the only one holding the standard.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

> 你是我的编辑。先读 taste.md。
> 对照它评审这件作品，给我一个结论：发布、修改，还是重做。
> 每一处不达标的地方，引用原文并指出它违反了哪条规则。
> 不要改写任何东西，只告诉我哪里不对。

<!-- lang:en -->

> You are my editor. Read taste.md first.
> Review this work against it and give me a verdict: ship, fix, or start over.
> For each thing that misses the bar, quote the line and name the rule it breaks.
> Do not rewrite anything. Just tell me what's wrong.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

主观能动性很难写进文件，但可以练。我会从这样一个习惯开始：维护一份持续更新的清单，记下工作中所有让你烦的事。凡是慢的、手动的、坏掉的东西，都加一行。然后每周挑最耗你时间的那个，当天下午就让 agent 做一个修复方案。

这份清单比听起来重要得多。很多人手握强大的工具，却找不到值得用它们做的事；而一个写下四十个真实痛点的人不会有这种烦恼。

另一个习惯是不接受第一个「不行」。当 agent 告诉你某件事做不了时，先让它给出三条其它路径，再决定接不接受这个答案。

还有一点很有帮助：事先决定好哪些事 agent 可以不问你就做。我会在 AGENTS.md 里留一个简短的清单——哪些决定它可以自己做（比如任何容易撤销的事），哪些必须交给你（比如任何花钱的或发给客户的事）。没有这份清单的 agent 会事事请示，而这拖慢你的程度远超任何模型。

<!-- lang:en -->

Agency is harder to put in a file, but you can practice it. The habit I'd start with is keeping a running list of everything that annoys you at work. Whenever something is slow, manual or broken, you add a line. Then once a week you pick the one that cost you the most time and have an agent build a fix that afternoon.

That list matters more than it sounds. Plenty of people have great tools and run out of things to point them at, and someone with forty real annoyances written down doesn't have that problem.

The other habit is refusing the first no. When an agent tells you something can't be done, ask it for three other ways to get there before you accept the answer.

One more thing helps here, which is deciding in advance what an agent may do without asking. I'd keep a short list in AGENTS.md of the decisions it can make alone, like anything that's easy to undo, and the ones that always come to you, like anything that spends money or gets sent to a customer. An agent with no list tends to ask about everything, and that slows you down more than the model ever will.

<!-- /bilingual:section -->
## 6. 同时跑多个 agent / 6. Run more than one agent

<!-- bilingual:section -->

<!-- lang:zh -->

到这里，你的系统已经懂你的业务、用你会用的方式干活，还能向你展示它什么时候在进步。自然而然的下一步，是同时跑多个 agent。

第一次尝试，我会写三份简报，对应三件互不依赖的任务。每个 agent 有自己的工作空间：代码任务用独立的 git worktree，其它任务用独立的文件夹。一个跑在别家模型上的评审 agent，会在结果送到你面前之前，拿你的品味文件和评测来检查每一份产出。你的职责是读摘要，决定批准、打回还是取消。

<!-- lang:en -->

By this point your setup knows your business, does the work the way you would, and can show you when it's improving. The natural next step is to run more than one agent at a time.

For a first try, I'd write three briefs for three tasks that don't depend on each other. Each agent gets its own space to work in, which means a separate git worktree if it's code and a separate folder for anything else. A reviewer running on a different lab's model checks each result against your taste file and your evals before you see it. Your part is reading the summary and deciding what to approve, send back or cancel.

<!-- /bilingual:section -->

![三个 agent 干活，一个负责评审，你只需读一份摘要 / Three agents work, one reviews, and you read one summary](/halo-notes/articles/assets/x-2128546860163879229/fig3.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

管理者负责派活，不同的模型负责检查，而抵达你面前的只有一份摘要。

如果你没用过 worktree：每一个 worktree 都是项目在独立分支上的一份副本，所以三个 agent 可以同时编辑而互不干扰。

<!-- lang:en -->

The manager hands out the work, a different model checks it, and the only thing that reaches you is one summary.

If you haven't used worktrees before, each one is a separate copy of the project on its own branch, so three agents can edit at once without touching each other's files.

<!-- /bilingual:section -->

```bash
git worktree add ../myapp-pricing-page -b pricing-page
git worktree add ../myapp-onboarding -b onboarding
git worktree add ../myapp-bug-412 -b bug-412
```

<!-- bilingual:section -->

<!-- lang:zh -->

最适合并行的任务，是那些终点清晰、背后有评测支撑的任务。模糊的、重度依赖判断的任务，我会留给本人坐镇的那个会话。

你可以让一个 agent 专职管理其它 agent。

<!-- lang:en -->

The tasks that work best in parallel are the ones with a clear finish line and an eval behind them. I'd keep the fuzzy, judgment-heavy task for the session you're sitting in.

You can give one agent the job of managing the others.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

> 读 brain/AGENTS.md 和 briefs/today/ 里的三份简报。
> 每份简报启动一个 agent，各自在独立的 worktree 里。
> 每当一个 agent 完成，跑对应的评测和品味评审。
> 给我一份汇总：什么交付了、什么失败了、什么需要我做决定。
> 在三个都完成或卡死之前，不要问我任何事。

<!-- lang:en -->

> Read brain/AGENTS.md and the three briefs in briefs/today/.
> Start one agent per brief, each in its own worktree.
> When an agent finishes, run the matching eval and the taste review.
> Send me one summary: what shipped, what failed, and what needs my decision.
> Do not ask me anything until all three are finished or stuck.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

我会从两三个 agent 起步。一旦跑起来，先不够用的不是算力，而是你自己评审产出的时间——而只有逐个加量，你才能找到自己的上限。

批量评审帮助很大。如果你每有一个 agent 完工就去查看，你就永远没有思考的时间。我会让每个 agent 把进度写进日志文件，每天集中看两次。

保留一个 backlog 文件夹也很有用，存那些你已经写好的简报。Agent 完工的时间点毫无规律，有了 backlog，管理者不用等你就能派发下一件工作。填充它的好时机是每天下班前——趁工作还在脑子里，用语音口述。

你也不需要每个任务都用最好的模型。我会把最强的模型留给规划和评审，中间的大批量工作用更快、更便宜的。

迟早有一天，午饭前你就会撞上用量上限，然后纠结要不要加钱。我会问自己的问题是：你的 agent 是在等额度，还是在等你？如果是在等你，再买一份订阅改变不了什么，写更好的简报才可以。

如果它们真的是在等额度，我会先加一份别家实验室的套餐，这样你的评审模型和干活的模型就不是同一家。之后再加用得最多的那家的席位。顶级套餐每个都要几百美元一个月，堆上十几份就是一笔真金白银的账单——只有当你手上有那么多写清楚了的工作等着派发时，这笔账才划算。

无论你最终为什么付费，我都会把记忆、技能和评测以纯文件的形式留在自己的文件夹里。最好的模型一直在变，而纯文件让你可以随时把最强的那一个指向你已经搭好的一切。

<!-- lang:en -->

I'd start with two or three agents. Once they're running, the thing that runs short is your own time to review what they made, and you only find your limit by adding one at a time.

Reviewing in batches helps a lot. If you check on agents every time one finishes, you never get to think, so I'd have each one write its progress to a log file and look at everything twice a day.

It also helps to keep a backlog folder of briefs you've already written. Agents finish at odd times, and with a backlog the manager can hand out the next job without waiting for you. A good moment to fill it is the end of the day, by voice, while the work is still in your head.

You don't need your best model on every task either. I'd use the strongest one for planning and review, and a faster, cheaper one for the bulk of the work in between.

Sooner or later you'll hit your usage limit before lunch, and you'll wonder whether to pay for more. The question I'd ask is whether your agents are waiting on the limit or waiting on you. If they're waiting on you, another subscription won't change anything, and better briefs will.

If they really are waiting on the limit, I'd add a plan from a second lab first, so your reviewer is a different model from your builder. After that I'd add more seats of whichever one does most of the work. The top plans run a couple hundred dollars a month each, so stacking a dozen of them is a real bill, and it only pays off when you have that much clearly written work ready to hand out.

Whatever you end up paying for, I'd keep the memory, the skills and the evals in plain files in your own folder. The best model keeps changing, and plain files let you point whichever one is best at everything you've built.

<!-- /bilingual:section -->
## 7. 连接你的工具，让它按计划自动运转 / 7. Connect your tools and put it on a schedule

<!-- bilingual:section -->

<!-- lang:zh -->

到这里为止，agent 只在你叫它的时候才工作，也只知道自己文件夹里的东西。最后一步，是让它触达你的工作真正所在的地方，并学会自己开工。

我会一次只接一个工具，从邮件和日历的只读权限开始。大多数 agent 工具都有现成的插件或连接器清单，很多用的是叫 MCP 的标准，所以你基本不用自己造轮子。每接好一个，给 agent 一个小测试任务，确认结果没问题再接下一个。

然后挑一件应该在没有你参与时自动完成的事。晨间简报是个不错的起点。

<!-- lang:en -->

Up to here, the agent only works when you ask it to, and it only knows what's in its folder. The last step is letting it reach the places where your work lives and start on its own.

I'd connect tools one at a time, starting with read-only access to email and calendar. Most agent tools have a list of plugins or connectors for this, and many of them use a standard called MCP, so you rarely have to build anything. After each connection, give the agent a small test task and check the result before you add the next one.

Then pick one job that should happen without you. A morning briefing is a good first one.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

> 每个工作日早上 7:30，读我的收件箱和日历。
> 给我一份简报，包括：
> - 需要我回复的三封邮件，各附一份草稿
> - 今天的会议，各附一行准备要点
> - 昨天遗留下来仍未了结的事
> 只起草。不要发送任何东西。

<!-- lang:en -->

> Every weekday at 7:30, read my inbox and my calendar.
> Send me a briefing with:
> - the three emails that need a reply from me, with a draft for each
> - today's meetings, with one line of prep for each
> - anything from yesterday that's still open
> Draft only. Do not send anything.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

行之有效的模式是：先手动做一遍，存成技能，再把技能排进日程。Grok Bot 把这些叫 routine。它还能观察你在浏览器里做一遍任务，然后照它看到的草拟出技能——如果你不擅长写指令，这是个不错的捷径。

我会设置的第二个 routine 是每晚的复盘，也正是它让整个系统随时间不断变好。每天结束时，一个 agent 会读当天的会话，找出你纠正过的事、你要了两遍的东西，以及你手动做了多次、可以变成技能的工作，然后对你的记忆和技能提出修改建议。

<!-- lang:en -->

The pattern that works is to do a task by hand once, save it as a skill, and then put the skill on a schedule. Grok Bot calls these routines. It can also watch you do a task in the browser once and draft the skill from what it saw, which is a nice shortcut if writing instructions isn't your thing.

The second routine I'd set up is a nightly review, and it's the one that makes the whole setup improve over time. At the end of each day, an agent reads that day's sessions and looks for things you corrected, things you asked for twice, and jobs you did by hand that could be a skill. Then it proposes changes to your memory and your skills.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

> 每晚 11 点，读今天的所有会话。
> 列出我做过的每一处纠正、每一件我不得不重复要的东西、每一件我做了不止一次的工作。
> 对每一项，提出对某个记忆文件或某个技能的确切修改建议。
> 把建议放进 brain/proposed/[日期].md。不要动真正的文件。我早上会审批。

<!-- lang:en -->

> Every night at 11, read today's sessions.
> List every correction I made, anything I had to ask for twice, and any job I did more than once.
> For each one, propose an exact change to a memory file or a skill.
> Put the proposals in brain/proposed/[date].md. Do not change the real files. I'll approve them in the morning.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

有人把这个叫「做梦」。早上花几分钟读一读建议，意味着你再也不用记着亲自去更新所有东西。

<!-- lang:en -->

Some people call this dreaming. Reading the proposals takes a few minutes in the morning, and it means you no longer have to remember to update everything yourself.

<!-- /bilingual:section -->

![每晚系统从当天的工作中学习 / Each night the setup learns from the work of the day](/halo-notes/articles/assets/x-2128546860163879229/fig4.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

这个循环每天跑一遍，你在其中的角色，就是花几分钟批准或否决它的建议。

当 agent 可以自主行动之后，有两条规则变得更加重要。密码和卡号要放进工具的保险库或你的密码管理器，永远不要出现在聊天里。任何不可撤销的操作——发送、付款、删除——都要在 agent 的指令里写明「先问我」。

每一个新的 routine，我都会让它先跑两周的草稿模式：agent 把活准备好，你亲手按发送。等你连续十次认可它的草稿之后，再让那一个真正自动运行。

<!-- lang:en -->

The loop runs once a day, and your part in it is a few minutes of approving or rejecting what it proposes.

Two rules matter more once agents can act on their own. Passwords and card numbers go in the tool's vault or your password manager, and never in the chat. And anything that can't be undone, like sending, paying or deleting, gets an "ask me first" rule in the agent's instructions.

I'd keep every new routine in draft mode for the first couple of weeks, where the agent prepares the work and you press send. Once you've agreed with its drafts ten times in a row, you can let that one run without you.

<!-- /bilingual:section -->

## 捷径：让你的 agent 帮你搭好这一切 / The shortcut: have your agent set this up

<!-- bilingual:section -->

<!-- lang:zh -->

上面的一切你都可以手动搭建，亲手搭一遍的理解也会更深。但最快的起步方式，是让 agent 和你一起完成搭建。把下面这段粘贴进你选的任何工具。

<!-- lang:en -->

You can build everything above by hand, and you'll understand it better if you do. But the fastest way to start is to let the agent do the setup with you. Paste this into whichever tool you picked.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

> 我想为我的 agent 搭建一套工作系统。和我一起一步一步来，等我回答后再继续下一步。
>
> 1. 创建一个叫 brain/ 的文件夹，里面有 AGENTS.md、me.md、voice.md、facts.md、decisions.md、taste.md 和 inbox.md，外加 people/、projects/、skills/、evals/ 和 briefs/ 这些文件夹。
> 2. 写 AGENTS.md，规则如下：做任何任务之前先读 me.md、voice.md 和 facts.md。永远不要删除任何东西。每条新事实标注日期。做任何不可撤销的事之前先问我。
> 3. 采访我来填写 me.md、voice.md 和 facts.md。一次一个问题，最多 25 个。
> 4. 问我最不喜欢哪件每周必做的事。和我一起做一遍，然后在 skills/ 里存成技能。
> 5. 向我要那件工作的十个过往案例。在 evals/ 里为它搭一套评测，每个案例一个文件夹，评分器由是非题构成。
> 6. 跑一遍评测，让我看通过率。
> 7. 向我要五个我喜欢的东西和五个我受不了的东西，根据我的回答写出 taste.md。
> 8. 如果这个工具支持定时任务，设置一个只起草不发送的晨间简报，以及一个把建议写进 brain/proposed/ 的每晚复盘。
>
> 每完成一步，告诉我你做了什么、放在哪里。如果某一步在这个工具里做不了，直说，并告诉我怎么手动完成。

<!-- lang:en -->

> I want to set up a working system for my agents. Do it with me one step at a time, and wait for my answer before you move on.
> 
> 1. Create a folder called brain/ with AGENTS.md, me.md, voice.md, facts.md, decisions.md, taste.md and inbox.md, plus the folders people/, projects/, skills/, evals/ and briefs/.
> 2. Write AGENTS.md with these rules: read me.md, voice.md and facts.md before any task. Never delete anything. Date every new fact. Ask me before doing anything that can't be undone.
> 3. Interview me to fill in me.md, voice.md and facts.md. Ask one question at a time, 25 at most.
> 4. Ask me which weekly task I like least. Do it with me once, then save it as a skill in skills/.
> 5. Ask me for ten past examples of that task. Build an eval for it in evals/, with a folder per case and a grader made of pass or fail questions.
> 6. Run the eval once and show me the pass rate.
> 7. Ask me for five things I love and five I can't stand, and write taste.md from my answers.
> 8. If this tool can schedule work, set up a morning briefing that only drafts, and a nightly review that writes its proposals to brain/proposed/.
> 
> After each step, tell me what you made and where it is. If you can't do a step in this tool, say so and tell me how to do it by hand.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

一个小技巧：在那段提示词之前，先把这整份指南粘贴进去，这样 agent 就理解每一步背后的逻辑，你问为什么的时候它也能讲清楚。

<!-- lang:en -->

It helps to paste this whole guide in ahead of that prompt, so the agent has the reasoning behind each step and can explain it when you ask why.

<!-- /bilingual:section -->

## 写在最后 / Before you go

<!-- bilingual:section -->

<!-- lang:zh -->

如果你一口气读完了这一切，大概会觉得工程量不小（我懂）。但落实到实践，无非就是几个文本文件加几个习惯，而且你不需要按顺序来，也不需要一次全做完。

让我感触很深的一点是：这份指南的每个部分其实都是同一个动作。你把那些曾经只存在于你脑子里的东西——你想要什么、你知道什么、你怎么做一件工作、什么叫好——写下来，写到 agent 能读到的地方。

而且越往后越轻松。第一个技能要磨蹭一阵子，第十个就很快了，因为到那时，记忆文件夹和品味文件已经替你完成了大部分的解释工作。

文件也比工具长寿。几个月后会有更好的模型，大概也会有更好的应用来运行它，而你写下的一切在那里照样管用。

我开头说，大多数人每天都在用 AI，却只发挥出它一小部分的能力。我认为这个差距存在的主要原因是：从聊天窗口到一套能运转的系统，这条路一直留给人们自己去摸索。那些占得先机的人用的模型和别人一模一样——而现在，你知道他们围绕着模型搭建了什么。

如果你从这份指南里只做一件事，那就今天把记忆文件夹建起来——因为它一旦存在，其它一切都会变得更简单。

我为你加油。

—— Greg Isenberg

<!-- lang:en -->

If you read all of that in one sitting, it probably feels like a lot (I feel you). In practice it's a handful of text files and a few habits, and you don't have to set them up in order or all at once.

What strikes me is that every part of this guide is the same move. You take something that used to live only in your head, like what you want, what you know, how you do a job or what good looks like, and you write it down where an agent can read it.

It also gets easier as you go. The first skill takes a while and the tenth goes quickly, because by then the memory folder and the taste file are doing a lot of the explaining for you.

And the files outlast the tools. There will be a better model in a few months and probably a better app to run it in, and everything you wrote down will work there too.

I started by saying that most people use AI every day and still get a fraction of what it can do. I think that gap exists mostly because the path from a chat window to a working setup has been left for people to figure out on their own. The people with an edge are using the same models as everyone else, and now you know what they built around them.

If you only do one thing from this guide, make the memory folder today, because everything else gets easier once it exists.

I'm rooting for you.

Greg Isenberg

<!-- /bilingual:section -->
