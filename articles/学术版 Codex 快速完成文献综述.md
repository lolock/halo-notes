# 学术版 Codex 快速完成文献综述 / How to Finish a Literature Review Fast with an "Academic Codex"

- 原始链接：https://x.com/DrRabbitAI/status/2133423388316316122
- 作者：Roxy（@DrRabbitAI）
- 发布时间：2026-12-17

---

![作者用 AI 工具工作台写作的场景 / The author working with AI tools at her desk](/halo-notes/articles/assets/yila-literature-review/cover.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

今天早上起来，我看到几个月前写的一篇“如何写文献综述”的文章，最近仍然有人在转发，而且时间基本都在后半夜。

[新手如何写好一篇文献综述？](https://mp.weixin.qq.com/s?__biz=MzkzNjY4NTE0OA==&mid=2247484340&idx=1&sn=b2485acaa1ada56c5bbe93aa2b5b7b84&scene=21#wechat_redirect)

我猜，明年 7 月要毕业的硕博同学，大概已经无心假期了。

所以今天这篇文章，我想跟大家分享两件事。

第一件是心法：如果迟迟无法动笔，怎么降低自己的心理预期，先把论文写起来。

第二件是方法：在 AI 时代，怎么借助 Agent 完成文献检索、阅读和整理，快速得到一份可以继续修改的综述初稿。

如果你正好在赶毕业论文、开题报告或者基金本子，希望这篇文章能让你少熬几个夜。

<!-- lang:en -->

This morning I noticed that an article I wrote a few months ago on "how to write a literature review" was still being shared — and the reposts were almost all happening in the small hours of the night.

[How should a beginner write a good literature review?](https://mp.weixin.qq.com/s?__biz=MzkzNjY4NTE0OA==&mid=2247484340&idx=1&sn=b2485acaa1ada56c5bbe93aa2b5b7b84&scene=21#wechat_redirect)

I suspect the master's and PhD students graduating next July have already lost all appetite for a holiday.

So today I want to share two things.

The first is a mindset: if you can't get started no matter what, how to lower your own expectations and just get the paper moving.

The second is a method: in the AI era, how to use an Agent for literature search, reading, and organization, so you can quickly get a review draft you can keep editing.

If you happen to be racing against a thesis, a proposal defense, or a grant application, I hope this article saves you a few all-nighters.

<!-- /bilingual:section -->

## 01｜心法：写不出来时，先允许自己“写一篇垃圾” / Mindset: when you can't write, allow yourself to "write garbage first"

<!-- bilingual:section -->

<!-- lang:zh -->

很多人迟迟无法动笔，不是因为脑子里真的没有内容，而是因为对第一稿的期待太高。

我们总觉得，写下来的第一段就应该逻辑完整、引用准确、语言漂亮，最好还能有一点学术深度。结果一边写，一边否定自己，改了半天还停留在第一句话。

如果你也处在这种状态，我建议你先把心理预期降到最低，然后告诉自己：

> 我今天的任务不是写出一篇好论文，而是先写一个垃圾出来。

当目标从“完成一篇高质量论文”变成“先写出一份很差的初稿”，压力反而会小很多。

论文的写作原则：先有，再好。

有了一份 60 分的初稿，我们可以继续调整结构、补充证据、核对引用，慢慢把它改到 70 分、80 分。但如果文档始终是一片空白，它永远只有 0 分。

<!-- lang:en -->

Many people can't get started not because their minds are truly empty, but because their expectations for the first draft are too high.

We tell ourselves the very first paragraph should be logically complete, accurately cited, beautifully written — ideally with a touch of academic depth. So we write and reject ourselves at the same time, and after hours of editing we're still stuck on the first sentence.

If that's where you are, I suggest lowering your expectations to the floor and telling yourself:

> Today's task is not to write a good paper. It's to write a piece of garbage first.

When the goal shifts from "finish a high-quality paper" to "produce a terrible first draft," the pressure actually drops.

The writing principle for papers: first have it, then make it good.

With a 60-point draft we can keep restructuring, adding evidence, checking citations, and slowly polish it to 70 or 80 points. But as long as the document stays blank, it will always be worth zero.

<!-- /bilingual:section -->

## 02｜如果我上学时有 AI，写论文应该会少吃很多苦 / If I'd had AI back in school, writing papers would have hurt a lot less

<!-- bilingual:section -->

<!-- lang:zh -->

我是 AI 的重度用户。我经常感叹，如果我上学的时候就有这些工具，写论文应该会少吃很多苦。

以前写一篇综述，光是切换数据库、调整关键词、下载论文和整理表格，就要花掉很多时间。

有些苦确实能训练科研能力，但还有一些苦，真的只是重复劳动。

现在有了 Agent，很多环节都能实现10倍以上的提效。

本文示范使用的工具是 [YILA](https://yila.ai/)。它的底层是Codex Agent，应用层接入了论文库和常用科研 Skill，可以自己检索、阅读和整理文献，所以我习惯把它叫作“学术版 Codex”。

如果你已经是 Codex 用户，也可以通过接入论文数据库 API、安装相应 Skill，完成下面同样的流程。Codex 的自由度更高，适合动手能力比较强、希望自己搭建工作流的同学。

如果你刚开始接触 Agent，不想配置 API，也不想研究应该安装什么 Skill，请直接使用[YILA](https://yila.ai/)。

如果你可以自行配置论文搜索API，可以通过Codex或者是Claude Code接入论文数据库的方式完成下面操作。可以看这一期：[AI如何赋能科研完整工作流](https://x.com/drrabbitai/status/2117952642593017862)

Agent的使用原则是，先用起来！不要被安装、科学上网、信用卡支付挡在了第一步。

<!-- lang:en -->

I'm a heavy AI user. I often sigh that if I'd had these tools back in school, writing papers would have cost me far less pain.

In the old days, just switching databases, tweaking keywords, downloading papers, and organizing spreadsheets for one review ate up huge amounts of time.

Some hardship genuinely trains research ability, but some of it is really just repetitive labor.

Now that we have Agents, many steps can be made more than ten times faster.

The tool I use for the demonstration in this article is [YILA](https://yila.ai/). Under the hood it's a Codex Agent, and at the application layer it connects to paper databases and common research Skills, so it can search, read, and organize literature on its own — which is why I like to call it the "academic Codex."

If you're already a Codex user, you can run the same workflow below by plugging into paper database APIs and installing the corresponding Skills. Codex is more flexible and suits hands-on people who want to build their own workflows.

If you're new to Agents and don't want to configure APIs or figure out which Skills to install, just use [YILA](https://yila.ai/) directly.

If you can configure paper search APIs yourself, you can do everything below by connecting Codex or Claude Code to the paper databases. See this earlier piece: [How AI empowers the complete research workflow](https://x.com/drrabbitai/status/2117952642593017862)

The first principle of using Agents: start using them! Don't let installation, network setup, or credit card payments stop you at step one.

<!-- /bilingual:section -->

## 03｜第一步：先找到足够、相关、权威的文献 / Step 1: first find enough relevant, authoritative literature

<!-- bilingual:section -->

<!-- lang:zh -->

文献综述的第一步，是找到足够、相关，而且质量可靠的文献。

以前的“古法”检索，是在知网、Web of Science、Google Scholar 等数据库中不断更换关键词，再逐篇阅读题目和摘要，人肉剔除不相关的论文和水刊。这个过程当然严谨，但非常消耗时间，新手也很容易遗漏同义词和英文表达。

Agent 的方式会简单很多。学术类的Agent会自动拆分检索表达式。我以我的研究方向为例，给大家示范我的检索过程。

例如，我想了解“媒体融合传播效果评估”，可以直接输入：

「我要搜索媒体融合传播效果评估相关论文，主要搜索核心期刊」

<!-- lang:en -->

The first step of a literature review is finding literature that is sufficient, relevant, and reliably high-quality.

The old-school "manual" way is to keep swapping keywords in databases like CNKI, Web of Science, and Google Scholar, then read titles and abstracts one by one, weeding out irrelevant papers and predatory journals by hand. The process is rigorous, but it devours time, and beginners easily miss synonyms and English phrasings.

The Agent way is much simpler. An academic Agent automatically splits up the search expressions. Let me demonstrate with my own research direction.

For example, to look into "evaluating the communication effects of media convergence," I can type directly:

"I want to search for papers on evaluating the communication effects of media convergence, mainly in core journals."

<!-- /bilingual:section -->

![YILA 返回 51 篇论文检索结果与中文核心期刊论文卡片 / YILA returns 51 papers with paper cards tagged for core Chinese journals](/halo-notes/articles/assets/yila-literature-review/img1.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

这个提示词里，大家需要限定一下Agent搜索核心期刊。这样我们就不再需要自己过滤「水刊」。大家可以看一下上图，不仅给出了详细的搜索结果，而且直接制作了论文卡片。可以直观的看到论文的全貌。

<!-- lang:en -->

In this prompt, you need to constrain the Agent to search core journals. That way you no longer have to filter out "predatory journals" yourself. As you can see in the image above, it not only returns detailed search results but also builds paper cards directly, so you can see the full picture of each paper at a glance.

<!-- /bilingual:section -->

![检索结果同时覆盖英文期刊论文 / Search results also cover English-language journal papers](/halo-notes/articles/assets/yila-literature-review/img2.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

除了直接能制作论文卡片，筛选核心期刊以外。我个人还特别喜欢的点是，Agent可以直接搜索中英文的论文库。

<!-- lang:en -->

Beyond making paper cards and filtering for core journals, the feature I personally love most is that the Agent can search both Chinese and English paper databases directly.

<!-- /bilingual:section -->

## 04｜第二步：不需要精读所有论文，只精读真正重要的 / Step 2: you don't need to read every paper closely — only the ones that truly matter

<!-- bilingual:section -->

<!-- lang:zh -->

文献找到以后，很多同学会进入第二个误区：觉得下载下来的每篇论文，都必须从第一页读到最后一页。

其实没有必要。上方已经给我们制作了一个文献的列表，你可以通过阅读概况，快速找到与你课题相关，并且值得精读的文章。

可以先把文献分成三类：

<!-- lang:en -->

Once the literature is found, many students fall into a second trap: feeling that every downloaded paper must be read from the first page to the last.

There's really no need. The list above already gives us an overview of the literature, and by scanning it you can quickly spot the papers that are relevant to your topic and worth a close read.

You can start by sorting the literature into three types:

<!-- /bilingual:section -->

| 文献类型 / Type | 怎么读 / How to read | 用来做什么 / What it's for |
| --- | --- | --- |
| 核心文献 / Core literature | 精读全文 / Read the full text closely | 理解理论、方法、关键结论和争议 / Understand the theory, methods, key findings, and controversies |
| 相关文献 / Related literature | 重点看摘要、方法和结论 / Focus on the abstract, methods, and conclusions | 补充证据，比较不同研究 / Add evidence and compare studies |
| 背景文献 / Background literature | 快速浏览 / Skim quickly | 交代概念、政策或研究背景 / Establish concepts, policy, or research background |

<!-- bilingual:section -->

<!-- lang:zh -->

对于英文论文，AI 会大幅提高阅读速度。我们可以让 Agent 先提取每篇论文的研究问题、理论、样本、方法、结论和局限，再决定哪些论文值得花时间精读。

在文献阅读环节，我们可以把文献直接给到AI帮我们总结。但是我个人使用下来最顺手的方式还是，「chat with Pdf」，我希望通过聊天的方式来阅读文献。下面是我自己阅读文献的截图。

<!-- lang:en -->

For English-language papers, AI speeds up reading enormously. We can have the Agent first extract each paper's research question, theory, sample, method, conclusions, and limitations, and only then decide which papers deserve a close read.

When it comes to reading, we can hand the literature straight to AI for summaries. But the way that works best for me personally is "chat with PDF" — I want to read papers through conversation. Below are screenshots of my own reading.

<!-- /bilingual:section -->

![YILA 的 Chat with PDF 入口 / The "Chat with PDF" entry point in YILA](/halo-notes/articles/assets/yila-literature-review/img3.jpg)

![AI 对《Attention Is All You Need》生成中文导读概览 / AI generates a Chinese reading-guide overview of "Attention Is All You Need"](/halo-notes/articles/assets/yila-literature-review/img4.jpg)

![选中论文中的文字后可唤起解释与对话功能 / Selecting text in the paper brings up explain-and-chat actions](/halo-notes/articles/assets/yila-literature-review/img5.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

可以选中论文中的任何一段话和AI聊天：

<!-- lang:en -->

You can select any passage in the paper and chat with the AI about it:

<!-- /bilingual:section -->

## 05｜第三步：先让 AI 写出初稿，再把 60 分改到 80 分 / Step 3: let AI write the first draft, then edit it from 60 points to 80

<!-- bilingual:section -->

<!-- lang:zh -->

完成了论文搜索和论文精读，下面可以进入到论文综述撰写环节。

但是很多同学已经读了不少文献，但仍然无法动笔。

没有关系，我也这样。这很正常。

回到前面说的原则：「先有，再好。」

我们可以先让 AI 基于已经筛选和核实的文献，生成一份 70 分的初稿。有了文章骨架以后，再补证据、调结构、加判断，比一直面对空白文档容易得多。

不过，我自己测试过不少通用 AI 工具。直接让它们写文献综述，结果通常只有 60 分左右。核心问题不只是虚假文献，还在于很多通用 AI 并不知道什么才是一篇好的综述。它最常见的写法，是把论文按照作者和年份排队：

> 张三（2022）认为……李四（2023）发现……王五（2024）提出……

如果你的动手能力比较强，可以先找几十篇自己认可的高质量综述，交给 AI 作为写作范例。“训练”你的AI。让它知道什么是「好」。

如果觉得这个过程比较麻烦，也可以直接使用学术类专用Agent。

下面示范Agent一键写出初稿的过程：

<!-- lang:en -->

With searching and close reading done, we can move on to writing the review itself.

But many students have already read plenty of literature and still can't start writing.

That's fine — I'm the same. It's completely normal.

Back to the principle from earlier: "first have it, then make it good."

We can have AI generate a 70-point draft based on the literature we've already screened and verified. Once the skeleton exists, filling in evidence, restructuring, and adding judgment is far easier than staring at a blank document forever.

That said, I've tested quite a few general-purpose AI tools myself. Asked to write a literature review directly, they usually score around 60 points. The core problem isn't just fabricated citations — many general AIs simply don't know what a good review looks like. Their most common move is to line papers up by author and year:

> Zhang San (2022) argues... Li Si (2023) finds... Wang Wu (2024) proposes...

If you're hands-on, you can first collect a few dozen high-quality reviews you endorse and give them to the AI as writing exemplars — "train" your AI so it knows what "good" means.

If that sounds like too much trouble, you can also use a dedicated academic Agent directly.

Here's a demonstration of the Agent writing a first draft in one shot:

<!-- /bilingual:section -->

![在 YILA 输入综述写作需求并选定 Literature Review 模式 / Entering the review request in YILA with the Literature Review skill selected](/halo-notes/articles/assets/yila-literature-review/img6.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

输入非常简单，「帮我写一个媒体融合传播效果综述，要求5000字，使用核心期刊文献」。

<!-- lang:en -->

The input is very simple: "Write me a review of the communication effects of media convergence, about 5,000 words, using core-journal literature."

<!-- /bilingual:section -->

![Agent 列出四步写作计划并开始检索文献 / The Agent lays out a four-step writing plan and starts searching the literature](/halo-notes/articles/assets/yila-literature-review/img7.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

整个写作过程中，对我来说，我觉得还是很「安全」的。我看到Agent是先搜索文献，再进行写作。我非常害怕有些AI「黑盒」操作整个写作过程。

<!-- lang:en -->

The whole writing process felt quite "safe" to me. I could see the Agent search the literature first and only then start writing. I'm genuinely afraid of AIs that run the entire writing process as a black box.

<!-- /bilingual:section -->

![生成的综述 Word 文档与候选文献池文件 / The generated review as a Word document plus the candidate paper pool files](/halo-notes/articles/assets/yila-literature-review/img8.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

大概4分钟，第一版的综述结果就出来了。我除了看内容以后。我还关注AI是基于哪些论文撰写的综述。

<!-- lang:en -->

In about four minutes, the first version of the review was ready. Besides the content itself, I also care about which papers the AI based the review on.

<!-- /bilingual:section -->

![初稿综述正文：媒体融合传播效果评估研究综述 / The first-draft review body: a research review of media-convergence communication effects](/halo-notes/articles/assets/yila-literature-review/img9.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

综述质量写作质量方面，这个初稿我感觉有70分。我截图给大家感受一下。我自己评测AI写作质量的一个简单标准有两个。第一个，我看看综述的写作有没有「批判性思考」。第二个，参考文献的质量。

<!-- lang:en -->

In terms of writing quality, I'd give this first draft about 70 points. I've included screenshots so you can judge for yourselves. My own simple test of AI writing quality has two parts. First, does the review show "critical thinking"? Second, the quality of its references.

<!-- /bilingual:section -->

![综述中批判性分析与文献评述段落截图 / Screenshot of the review's critical analysis and literature discussion passages](/halo-notes/articles/assets/yila-literature-review/img10.jpg)

## 写在最后 / Closing thoughts

<!-- bilingual:section -->

<!-- lang:zh -->

再次总结一下快速写作的两个原则：

1. 心法：请降低预期，先允许自己写个垃圾。写作一定是「先有后好」！

2.办法：充分使用AI，把效率提到极致。

<!-- lang:en -->

One more recap of the two principles of fast writing:

1. Mindset: lower your expectations and allow yourself to write garbage first. Writing is always "have it first, then make it good"!

2. Method: use AI to the fullest and push efficiency to its limit.

<!-- /bilingual:section -->
