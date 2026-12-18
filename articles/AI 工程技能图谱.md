# AI 工程技能图谱 / The AI Engineering Skills Map

- 原始链接：https://x.com/andrewyng/status/2088302050706686198
- 作者：Andrew Ng（@AndrewYNg）
- 发布时间：2026-08-14

---

![AI 工程技能图谱总览：AI Engineering 向下分支出四大技能 / The AI Engineering Skills Map overview: AI Engineering branching into the four key skills](/halo-notes/articles/assets/x-2088302050706686198/cover.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

我很高兴地发布这份《AI 工程技能图谱》。AI 让我们今天的软件开发方式与 2022 年截然不同，每一个掌握了相应技能、能利用这一转变的人，都面对大量激动人心的项目和工作机会。但 AI 周围的信息环境嘈杂、充满炒作，究竟哪些技能最值得你学习？我和我的团队一直在整理一份 AI 工程技能图谱，希望帮助（一）开发者排定学习优先级，（二）雇主招聘到具备扎实技能的开发者。

基于对一万多份招聘启事的分析、对 AI 专家、招聘经理和猎头进行的数十场结构化访谈、问卷调查收集的数据，以及其他线上数据的综合，以下是 AI 工程最重要的四项技能：

- 构建和部署 AI 应用
- 软件工程基础
- 使用编程智能体
- 塑造产品方向（Shaping the build）

你可以把我们的过程非正式地理解为：在一个由招聘岗位和专家访谈构成的庞大数据集上跑聚类，从而找出最重要的一批技能——不仅适用于今天，也适用于不远的将来。

关于术语的一点说明：我谈的是「AI 工程技能」而不是「AI 工程师」这个岗位（指以构建 AI 系统为工作的人），因为前者的范围要宽得多。今天所有开发者都应该懂得如何与云打交道，但只有少数人的头衔是「云工程师」。同样，所有开发者——全栈工程师、数据工程师、DevOps 工程师、机器学习工程师，当然还有 AI 工程师——都将需要 AI 工程技能。

<!-- lang:en -->

I am delighted to present The AI Engineering Skills Map. AI allows us to build software very differently today than in 2022, and everyone with the skills to take advantage of this shift has numerous exciting project and job opportunities. But with the noisy, hype-filled, information environment around AI, what are the most valuable skills for you to learn? I have been working with my team to synthesize a map of AI engineering skills in order to help (i) developers prioritize what to learn, and (ii) employers hire skilled developers.

Based on an analysis of over 10,000 job postings; carrying out dozens of structured interviews with AI experts, hiring managers, and recruiters; gathering data through surveys; and synthesizing other online data, here are the four most important AI engineering skills:

- Building and deploying AI applications
- Software engineering fundamentals
- Using coding agents
- Shaping the build

You can informally think of our process as akin to running clustering on a massive dataset of jobs and expert interviews to identify the most important skills, not just today but also in the near future.

A note on terminology: I talk about AI Engineering skills rather than the "AI Engineer" role (someone whose job is to build AI systems), because the former is much broader. All developers today should know how to work with the cloud, and only a smaller number have a "Cloud engineer" title. Similarly, all developers — full-stack engineers, data engineers, DevOps engineers, machine learning engineers, and, yes, AI engineers — will need AI engineering skills.

<!-- /bilingual:section -->

## 构建和部署 AI 应用 / Building and deploying AI applications

<!-- bilingual:section -->

<!-- lang:zh -->

**构建和部署 AI 应用。** AI 应用与非 AI 应用的关键区别在于：前者的输出不可预测。你给 LLM 一个提示词，无法预知会返回什么。你训练一个深度学习算法，无法预知它在新样本上会做出什么预测。相比之下，传统软件的行为要可预测得多。

擅长构建和部署 AI 应用的人理解 AI 的基本构件（如 LLM、上下文工程、RAG、智能体工作流、机器学习和深度学习），更重要的是，他们懂得如何用统计技术去度量、引导和治理 AI 系统，让系统的行为变得更可预测。其中的核心技能，是懂得如何驱动严谨评估（evals）与错误分析的循环。

<!-- lang:en -->

Building and deploying AI applications. The key difference between AI and non-AI applications is that the former has unpredictable outputs. When you prompt an LLM, you don't know what you'll get back. When you train a deep learning algorithm, you don't know what prediction it will make on new examples. In contrast, traditional software behaves more predictably.

People who are skilled at building and deploying AI applications understand the building blocks of AI (such as LLMs, context engineering, RAG, agentic workflows, machine learning and deep learning) and, importantly, how to use statistical techniques to measure, steer, and govern AI systems so that they behave more predictably. A core skill in doing so is knowing how to drive disciplined evals and error analysis loops.

<!-- /bilingual:section -->

## 软件工程基础 / Software engineering fundamentals

<!-- bilingual:section -->

<!-- lang:zh -->

**软件工程基础。** 当你深刻理解软件的运作原理时，构建的效率会高得多。软件工程要求在成本、可扩展性、可靠性、速度等诸多因素之间做权衡，安全和隐私又让问题进一步复杂化。

理解软件基础，你才能认识到到底存在哪些权衡。这会让你在选择技术栈、设计系统架构、设计数据存储、测试等环节做出更好的决策。它也带来远好于新手开发者的结果——新手只会凭感觉让编程智能体生成方案（vibe code），却不知道智能体正在替他们做哪些权衡，而那些权衡往往很糟糕，因为他们不知道该给智能体什么上下文。理解软件工程基础，让你能用软件工程的精确语言去引导编程智能体，从而做出好的权衡。

<!-- lang:en -->

Software engineering fundamentals. When you deeply understand how software works, you can build much more effectively. Engineering software requires making tradeoffs between cost, scalability, reliability, speed, and more. Security and privacy add further complexity.

Understanding software fundamentals allows you to recognize what tradeoffs even exist. This leads to better decisions in choosing your software stack, designing system architecture, designing your data store, testing, and so on. It also leads to much better outcomes than those for an inexperienced developer who vibe codes a solution without knowing the tradeoffs their coding agent is making — which will often be poor ones, because they don't know what context to give their coding agent. Understanding software engineering fundamentals lets you make good tradeoffs by steering coding agents using the precise language of software engineering.

<!-- /bilingual:section -->

## 使用编程智能体 / Using coding agents

<!-- bilingual:section -->

<!-- lang:zh -->

**使用编程智能体。** 高效使用智能体编程，如今已是每个开发者的关键技能。掌握这项技能，意味着你对智能体的工作方式有一个良好的心智模型：理解它们的局限以及如何绕过这些局限，并且能够快速引导它们——知道该干预多少、又该放手多少——从而既不浪费过多时间也不浪费过多 token，就能构建出健壮的软件。

这要求你知道如何管理编程智能体的上下文，如何在规划与执行之间做取舍，以及如何通过提供验证器（verifier）或评估（evals）帮助智能体自主闭环。你还需要知道如何借助清晰的需求规格（spec）工作（以及什么时候不必费这个劲），如何编排多个智能体协同工作，以及如何避免诸如智能体搞乱生产数据库之类的风险。由于智能体编程演进极快，娴熟使用编程智能体不仅意味着掌握前沿实践，还意味着养成习惯，不断尝试新工具、随最佳实践的变化演进自己的工作流。

<!-- lang:en -->

Using coding agents. Using agentic coding effectively is now a key skill for every developer. When you have this skill, you have a good mental model for how agents work. You understand their limitations and how to work around them, and are able to quickly steer them — knowing how much to intervene and how much to leave them alone — to build robust software without wasting excessive time or tokens.

This requires your knowing how to manage a coding agent's context, make tradeoffs between planning and execution, and help the agent autonomously close loops by providing verifiers or evals. You also need to know how to work with a clear spec (and when not to bother doing so), orchestrate multiple agents that work together, and avoid pitfalls like risk an agent messing up your production database. Because agentic coding is evolving quickly, using coding agents skillfully means not only knowing cutting-edge practices, but also having routines to keep trying new tools and evolve your workflows as best practices change.

<!-- /bilingual:section -->

## 塑造产品方向 / Shaping the build

<!-- bilingual:section -->

<!-- lang:zh -->

**塑造产品方向。** 给定清晰的需求规格后，编程智能体的交付能力正在迅速提升。因此，我们工程师的工作重心正在转向「决定规格里应该写什么」。工程师不应再期望拿到一份像素级完美的设计稿、只负责实现它。相反，高效的 AI 工程要求具备产品 sense，理解业务背景和客户目标，从而参与塑造并推动产品方向。

AI 也让你有机会承担比以往更大的所有权和主动性。你可以识别有趣的问题和机会，并以负责任的方式执行、把握它们。抓住这个机会，需要懂得如何推动项目前进——例如，知道什么时候该快速搭一个 MVP 拿给用户测试，什么时候该放慢节奏、花更多时间精心构建。

<!-- lang:en -->

Shaping the build. Given a clear spec, coding agents are rapidly improving at delivering to it. Thus, our work as engineers is shifting toward deciding what should be in the spec. Engineers should no longer expect to be given a pixel-perfect design and asked only to implement it. Instead, effective AI engineering requires having product sense and understanding business context and customer goals, so you can participate in shaping and driving the build.

AI also gives you the opportunity to take on greater ownership and agency than before. You can identify interesting problems and opportunities, and execute to take advantage of them in responsible ways. Taking advantage of this opportunity requires knowing how to drive projects forward. For example, knowing when to quickly build an MVP to take to users for testing, and when to slow down and take longer in order to build more carefully.

<!-- /bilingual:section -->

## 结语：持续学习的底层心态 / Closing: the mindset of continuous learning

<!-- bilingual:section -->

<!-- lang:zh -->

所有这些技能的底层，是一种持续学习的心态。AI 仍在快速变化，因此我们都必须不断学习、演进自己的技能，拥抱不断涌现的最佳实践。

DeepLearning.AI 的首要使命是帮助开发者获得这些 AI 工程技能。关于这四项技能，我还有更多想说的，会在接下来的文章中逐一展开，并分享一份更详尽的 AI 工程技能图谱。展望 AI 工程的未来，我对我们所有人将能构建的东西感到无比兴奋。希望你也能在这个未来中扮演精彩的角色。

<!-- lang:en -->

Underlying all these skills is a mindset of continuous learning. AI continues to change quickly, so we must all keep learning and evolving our skills to adopt emerging best practices.

DeepLearning.AI's principal focus is to help developers gain these AI engineering skills. I have more to say about each of these four skills, and will flesh out each of them in upcoming posts and share a more detailed AI Engineering Skills Map. As I look at where AI Engineering is going, I am incredibly excited about what all of us will be able to build. I hope you will play an exciting role in this future.

<!-- /bilingual:section -->
