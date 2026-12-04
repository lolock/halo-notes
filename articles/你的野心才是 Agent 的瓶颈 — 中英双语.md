# 你的野心才是 Agent 的瓶颈 / Your Ambition is your Agent's Bottleneck

- 原始链接：https://x.com/addyosmani/status/2128026328871952420
- X Article：https://x.com/i/article/2127631642999336960（2026-12-02）
- 作者：Addy Osmani（@addyosmani）
- 发布时间：2026-12-02

---

![封面：一本关于野心与瓶颈的随笔 / Cover](/halo-notes/articles/assets/x-2128026328871952420/cover.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

你以为 10 倍、100 倍野心的那版目标遥不可及，其实用今天的模型，它比你想的更可行。真正把你拖住的可能是你自己。

因为你要跨过的不只是自己的估计，还有模型对自己能力的估计。跨过去之后，你很少会被它「干不动」卡住；卡住你的是验证它、为它做决定，以及在它不行的时候把它砍掉。所以这篇主要讲这三件事。

<!-- lang:en -->

The 10-100x more ambitious version of your goals may be more achievable with today's models than you think. You may be holding yourself back. That's because you need to overcome not just your own but also the model's estimate of its capabilities. If you do, you will rarely be blocked by its ability to do the work; you'll be blocked by the need to verify it, make decisions about it, or kill it. So the essay is mostly about these.

<!-- /bilingual:section -->

## 引擎与马达 / The engine and the motor

<!-- bilingual:section -->

<!-- lang:zh -->

大约从 1900 年起，美国工厂开始用电机替换蒸汽机。但很多工厂留了旧布局：贯穿厂房、上下几层的天轴和皮带，好让每台机器都靠近一根轴。生产率几乎没变。

直到 1920 年代，工厂才普遍围绕电机重新设计：一台机器一台电机、单层厂房、按工序排布。经济史学家 Paul David 在 1990 年的论文《发电机与计算机》里用这个例子，解释为什么计算机当时也没能体现在生产率数据里。

<!-- lang:en -->

Starting around 1900, US factories began swapping steam engines for electric motors. But many kept the old layout which was line shafts and belts running through the building and multiple floors to keep every machine close to a shaft. Productivity didn't change much!

It wasn't until the 1920s that factories were widely built around the motor (one per machine), single stories, and layouts designed for the workflow. The economic historian Paul David uses this example in his 1990 paper The Dynamo and the Computer to explain why computers were also failing to turn up in productivity stats.

<!-- /bilingual:section -->

![示意图：电机顶替了蒸汽机，天轴和皮带原样不动 / A motor dropped into the spot the steam engine left, line shafts and belts untouched](/halo-notes/articles/assets/x-2128026328871952420/img1.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

把新电机装进旧引擎那栋楼里，结果还是老样子。

常见的解读落在流程上。David 的解释有一部分是经济层面的：替掉一座还能运转的工厂，往往并不划算。工厂主并不蠢。但我认为这里对我们还有一个关于勇气的教训：今天试一种新设计，成本远低于重盖一座工厂。可换掉引擎仍然显得是显而易见的选择，彻底重新设计仍然显得不合常理。每周我都能看到团队在 agent 上重复同一件事：「我们能拿到 3 倍提速，这活儿 30 天干完，不用 90 天。」方案没变，三个功能没变，只是更快。他们交给 agent 的任务，跟交给实习生的一样小，然后用这种任务上的表现来评判它。

Astro Teller 掌管 Alphabet 的登月工厂 X，他多年来一直在说：10 倍的改进往往比 10% 更容易。10% 还在同一个框架里，10 倍是另一个框架。这话曾经只适用于少数登月团队，现在对任何做产品的人都算常识。所以这篇文章说得直白些：用 agent 时，要比「感觉合理」更有野心。很多时候，今天的模型就能交付你目标的 10 倍、100 倍版本，只是你和模型都觉得它做不到。下面我们看为什么，以及你必须建起什么，才能保证这不会变成规模化生产的垃圾。

如今 10 倍的产出很容易，但我认为现在的目标是「10 倍且经过验证的产出」。验证，我指的是三件事都做得好：核对工作是否正确、判断它值不值得上线、在不值得上线时把它砍掉。同行的 Felix Rieseberg 写过一篇 [《如何更有野心：写给带模型的人类的一份教程》](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/)。

<!-- lang:en -->

If you put a new motor in the same building as the old engine, you get the same old results.

The common take is about process. David's explanation is partly economic: it often didn't pay to replace a plant that still worked. The factory owners weren't stupid. But I think there's a lesson about courage here for us, because trying a new design now costs far less than rebuilding a factory. Swapping the engine still feels like the obvious choice, and a completely new design still feels unreasonable. Every week, I see teams do the same with agents: "We'll get a 3x speedup, this is going to take 30 days instead of 90." They keep the same plan, same three features, but faster. They give the agent the same small task they'd give an intern, and judge it by its performance on that.

Astro Teller, who runs X, Alphabet's moonshot factory, has been saying for years that a 10x improvement is often easier than a 10% one. A 10% improvement is in the same framework, but a 10x is a different framework. There was a time when this was advice for a few moonshot teams. It's now normal for any team building a product. So the essay says plainly: be more ambitious than feels reasonable with agents. Often, you can get the 10x or 100x version of your goal with today's models, but both you and the model think it won't work. We'll explore why and what you have to build to make sure it doesn't end up as scaled-up slop.

10x production is easy these days, but I'd say 10x validated production is the goal now. By validation, I mean doing well on three things: verifying that the work is right, deciding whether it's worth shipping and killing it when it isn't. colleague [Felix Rieseberg's essay, How to be more ambitious: A tutorial for humans with models)](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/)

<!-- /bilingual:section -->

## 你往往是那个卡点 / You're usually the limiting factor

<!-- bilingual:section -->

<!-- lang:zh -->

有一种模式，我见过几十次。某人让 agent 做一件小而安全、边界清楚的事。agent 做得不错，他很满意，于是再给一件小而安全的事。六个月后，他这样描述这个 agent：「做小事还行。」你的 agent 之所以「只适合做小事」，是因为你只让它做过小事。

我们常常因为任务给得太保守，而把 agent 的手脚绑住。我们交给 agent 的工作，就是能探到它能力上限的天花板。如果永远只要小的东西，我们就永远发现不了它能建更复杂的功能、更完整的产品。不去发现，那份能力看起来就不存在。

<!-- lang:en -->

There's a pattern I've seen dozens of times. Someone asks an agent to do something small, benign and bounded. The agent does well, so they feel good and ask it to do another small, benign task. Six months later, they describe the agent as "good for small stuff." Your agent is only 'good for small stuff' because that's all you've asked it to do.

We tend to hobble our agents by being under ambitious with the tasks we give them. The job we give an agent is the ceiling for what we can discover about its ability. If we only ever ask for something small, we won't discover the ability to build the more ambitious features or products. If we don't try to discover that ability, it looks like it doesn't exist.

<!-- /bilingual:section -->

![左图只有「小任务」一层被点亮，右图一直填到「生意」层：你给多大的任务，就只测到多高 / Give small tasks and only the small-task tier lights up; the higher tiers stay undiscovered](/halo-notes/articles/assets/x-2128026328871952420/img2.png)

<!-- bilingual:section -->

<!-- lang:zh -->

假装你的 agent 是超级智能。你信不信不重要，只要按超级智能那版去跑这个任务。如果你假设它具备超级智能（信不信另说），它完成的事情往往会让你意外。

模型自己的估计是另一个要留意的东西。模型是从人类那里学来「什么算工作」的，所以它有时只是在背我们关于耗时的记忆。同样的继承也让模型在边界上很保守。有时候这是聪明的做法，但很多时候，那只是写下这些文本的谨慎人类的条件反射。你应该把模型推得比它自己认为能走的更远。所以要跨过两个估计：你的和模型的。把更大的目标、护栏和清楚的完成标准交给 agent，别去写步骤脚本，让一个真正被想清楚的检查来帮忙判断。

<!-- lang:en -->

Pretend your agent is a superintelligence. It doesn't matter if you believe it's true, just run that superintelligent version of the task. If you assume they have super intelligence (whether you believe that or not), more often than not they can surprise you at what they can complete.

The model's own estimates are another thing to watch out for. Models learned what work is from humans, so at times they just recite our memory of how long things take. The same inheritance makes models modest about scope. Sometimes it's an intelligent thing to do, but often it's just the reflex of cautious humans who wrote the texts they learned from. You should push models further than even they might suggest they can go. So there are two estimates to get past both yours and the model's. Give the agent the bigger goal, guardrails, and a clear definition of done. Don't script the steps. Let a real thought out check help decide.

<!-- /bilingual:section -->

## 垃圾也照样规模化 / Slop also scales

<!-- bilingual:section -->

<!-- lang:zh -->

这件事有一种尴尬的对称性：任何让「做对」变便宜的因素，同样让「做错」变便宜——而且降得更多，因为没人在验证。有大量证据表明，如今生产垃圾内容的成本，比两年前便宜了 1000 倍。

野心决定你瞄准什么，验证让 agent 知道自己离目标还有多远。

其实这一幕我们见过。印刷术发明之后，又过了几十年书才变便宜；而在同样长的时间里，自信满满的胡言乱语也变便宜了。然后又花了两个世纪，才建起验证好书的整套基础设施——编辑、可信的出版社，最后是同行评审的科学出版。瓶颈从生产挪到了验证。

<!-- lang:en -->

This subject is awkwardly symmetric: any factor that reduces the cost of getting things right also reduces the cost of getting things wrong - and, actually, more than reduces it, because no one is validating anything. There is plenty of evidence that slop is now 1000x cheaper to build than it was two years ago.

Ambition sets the target you're after and verification helps the agent know how well its reached it.

In fact, we've seen this before. It was some decades after the invention of the printing press that books became cheap, but it took the same amount of time for confident gibberish to also become cheap. And then it took another couple centuries to build the infrastructure for validating good books (editors, trustworthy publishers, eventually peer-reviewed scientific publications) — the bottleneck moved from production to validation.

<!-- /bilingual:section -->

![印刷机产出一大摞，真正被打勾的只有三张 / A press produces a pile; only a few sheets get the check mark](/halo-notes/articles/assets/x-2128026328871952420/img3.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

对产品团队来说，验证不只是测试通过：

<!-- lang:en -->

For product teams, validation means more than the tests passing:

<!-- /bilingual:section -->

![表：验证的四层——自动拒绝、安全曝光、真实信号、先把规格写下来 / Table: the layers of validation — automated rejection, safe exposure, real signal, a spec written down first](/halo-notes/articles/assets/x-2128026328871952420/img4.png)

<!-- bilingual:section -->

<!-- lang:zh -->

我听到的「AI 只会产垃圾」的抱怨，很多来自那些从没定义过什么是「好」的组织。没有东西可以拿来对照，模型就只能猜。

如果 agent 给你写了五十个看起来合理的功能，这周五你能把其中几个上到生产环境，并且说「这是我的产品，我认」？不会是五十个。那才是你真实的交付速度。

<!-- lang:en -->

Many of the "AI just produces slop" complaints I hear are from orgs who don't have a spec for what "good" is, so there's nothing to check the result against and the model guesses.

If an agent wrote fifty reasonable-looking features for you, how many of those would you be able to ship to production this Friday and say "this is my product, I stand by it"? Not fifty. That's your real velocity.

<!-- /bilingual:section -->

## 阶梯：2x、5x、10x、100x / The ladder: 2x, 5x, 10x, 100x

<!-- bilingual:section -->

<!-- lang:zh -->

被问到怎么更有野心时，我会请对方先选一个倍数。不是把它当效率承诺，而是当一个提问：如果这东西的制作成本便宜 2 倍、5 倍、10 倍或 100 倍，我会怎么做？倍数的好处在于，它们会在不同的地方断掉。

<!-- lang:en -->

When I get asked how to be more ambitious, I ask the person to choose a multiplier. Not as a productivity statement, but as a question: if this was 2x, 5x, 10x or 100x cheaper to make, what would I do? What is helpful about using multipliers is that they break at different points.

<!-- /bilingual:section -->

![阶梯逐级向上 2x→5x→10x→100x，每一级先断的东西不同：工具、流程、验证、判断 / Each rung breaks something different: tools, process, verification, judgment](/halo-notes/articles/assets/x-2128026328871952420/img5.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

只在 2 倍的做法上加码，永远到不了 5 倍。你必须改点什么，而改的那一点，就是瓶颈真正所在。

<!-- lang:en -->

You can't get to 5x if you just double down on the 2x approach. You have to change something. What that something is is a sign of where the bottleneck actually is.

<!-- /bilingual:section -->

![表：倍数、你实际在做的事、必须改变什么、瓶颈挪到哪里、该问的问题 / Table: the multiplier, what you're really doing, what has to change, where the bottleneck moves, the question to ask](/halo-notes/articles/assets/x-2128026328871952420/img6.png)

<!-- bilingual:section -->

<!-- lang:zh -->

「瓶颈」这一列，其实就是未来几年软件业的剧情。有两行和 Felix 的框架对得上：2 倍（把同一件事做得更快）是他的 Speed；100 倍（问不一样的问题）接近他的 Range。

每多一个零，就有一个新瓶颈等着你去猎。野心，就是找瓶颈的习惯。

从上面那张表里，可以拎出几点：

<!-- lang:en -->

The bottleneck column is really a plot of the next few years of software. Two rows line up with Felix's framing: 2x (doing the same thing faster) is his Speed, and 100x (asking different questions) is close to his Range.

Every zero is a new bottleneck to go hunt. Ambition is the habit of finding the bottleneck.

A few takeaways from the table above:

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

- 跟我聊过的大多数人处在 2 倍，却以为自己处在 10 倍。这不是批评。2 倍是真实而且重要的，人人从这里起步。但如果团队在 2 倍却以为在 10 倍，他们永远不会去建 10 倍所需的验证，最后得出的结论是「AI 只会产垃圾」。

- 从你能检查的最难版本开始。阶梯可以跳，检查不能跳。一个直接跳到二十个实验、却没有办法协调它们的团队，会被协调问题活活吃掉。一个试 10 倍、却没有自动验证的团队，会被评审问题活活吃掉。

- 最上面两行属于产品世界。2 倍和 5 倍只是换来一双更快的手；到 10 倍，方案要改；到 100 倍，公司要改。这是产品问题，不是工程问题。

<!-- lang:en -->

- Most people I talk to are at 2x but they think they're at 10x. I don't mean this as a criticism. 2x is real and important, and that's where everyone starts. But if a team is at 2x but thinks they're at 10x, they'll never build the verification needed to be at 10x, then conclude that AI just produces slop.

- Start with the hardest version you can check. You can skip rungs, but you can't skip the checks. A team that jumps straight to twenty experiments but doesn't have a way to coordinate them will get eaten alive by coordination problems. A team that tries 10x but doesn't have automated validation will get eaten alive by review problems.

- The top two rows are the product world. 2x and 5x are just a faster pair of hands. At 10x, the plan changes. At 100x, the company changes. It's a product problem, not an engineering problem.

<!-- /bilingual:section -->

## 为什么不干脆明天？ / Why not tomorrow?

<!-- bilingual:section -->

<!-- lang:zh -->

人们谈野心时，说出来的往往是一个「体面」的折扣：「用 AI，这事 30 天能做完，不用 90 天。」大家点头。听起来很有野心，但那通常只是在人肉敲键盘的做法上打了 3 倍效率折扣，而且没人问：为什么不是三天？

估算是关于过去的回忆。你听过的所有「这事要多久」，都是一串故事：以前做同样的事要几个冲刺，而那些冲刺又基于人类打字的速度。可实施成本降下来之后，你的估算不会自动更新，它只会被打折。

有一个练习，可以用在任何一条估算上。把估算除以 30：三个月变成三天，三周变成明天。不要对这个数字做承诺，而是问自己：「要让它在这个日期之前发生，需要什么？」把答案都写下来，你会发现它们分三类：

<!-- lang:en -->

When people talk about ambitious things, it usually translates to a "respectable" discount. "With AI, we can build this in 30 days instead of 90." Everyone nods. It sounds ambitious, but it's usually a 3x efficiency gain on a human-typing approach, and nobody questions why it can't be done in three days.

Estimates are a recollection of the past. Everything you've ever heard about "how long something takes" is a series of stories based on how many sprints it took to do the same thing before, which were based on how long it takes a human to type. But if implementation costs go down, your estimates don't update automatically; they just get discounted.

Here's an exercise you can use on any individual estimate. Take the estimate and divide by 30: three months becomes three days, three weeks becomes tomorrow. Don't commit to this estimate, instead ask yourself "what would it take to make this happen by (date)?" Write down all the answers, and notice that they fall into three categories:

<!-- /bilingual:section -->

![表：三类东西——真实约束、继承下来的约束、验证缺口，以及各自怎么处理 / Table: real constraints, inherited constraints, verification constraints — and what to do with each](/halo-notes/articles/assets/x-2128026328871952420/img7.png)

<!-- bilingual:section -->

<!-- lang:zh -->

举个很无聊的例子：加 SSO 以支持企业客户。这个项目按季度排期。除以 30 之后很清楚，开发并不是约束——agent 一天就能做出一个能对接测试 IdP 的集成。真正的约束是安全评审，以及与客户 IT 管理员的协调。这两件事今天就能开始。被假设的约束是两轮设计文档流程，那是为当年做不出原型的某个功能设计的。缺失的验证是对真实 IdP 沙箱跑的自动化测试。它可能花两周而不是三天，但肯定不是一个季度，而且你现在知道为什么。

帝国大厦大约用了十三个月建成，钢结构一周能起好几层。这不是什么超人的工程奇迹，而是整个项目就是按速度设计的：材料被精确安排在现场需要的时候到达，构件预先切好、为快速装配而设计，工序排得让工人不必互相等。速度是方案的属性，不是人的属性。

<!-- lang:en -->

Let's take a very boring example: adding SSO to support enterprise customers. The project is scoped for a quarter. Divided by 30, it's clear that the development portion isn't the constraint - an agent can have a working integration with a test IdP in a day. The real constraints are security review and coordination with your enterprise customers' IT admins. You can start on those today. The assumed constraint is a two-round design doc process, designed for a feature you couldn't prototype. The missing verification is automated tests against real IdP sandboxes. It might take two weeks instead of three days, but it definitely isn't a quarter, and now you know why.

The Empire State Building took about thirteen months to build. In fact, the steel framework went up several floors a week. That wasn't because of some super-human engineering feat; it was because the entire project was designed for speed. Materials were carefully timed to arrive on-site when they were needed. Components were pre-cut and designed for a fast assembly. Work was coordinated so that workers weren't waiting on each other. Speed was a property of the plan, not of the people.

<!-- /bilingual:section -->

![卡车把钢梁按点送到，楼一周起几层：速度写在计划里 / Steel arriving on schedule, several floors a week: speed was designed into the plan](/halo-notes/articles/assets/x-2128026328871952420/img8.png)

<!-- bilingual:section -->

<!-- lang:zh -->

有几点要注意。第一，别把它当承诺，它是一次实验。低调地试一次「明天」版本。至少它会告诉你那三周的工作到底卡在哪，这对大多数估算来说，已经比你能指望的好。第二，记住速度之所以重要，是因为它意味着什么。如果你能一天上线而不是一个月，你就多了一个月的真实用户，而不是一个月的臆测。

速度不是目的。它让你更早拿到证据，也就更早决定留下什么、砍掉什么。

<!-- lang:en -->

A few caveats. First, don't see this as a commitment; it's an experiment. Try the "tomorrow" version under the radar. At minimum, it will show you where the three weeks of work was. It's better than you can hope for with most estimates. Second, remember that speed matters because of what it means. If you can ship in a day instead of a month, you'll have a month of real users, not a month of speculating.

Speed isn't the point. It gets you evidence sooner, so you can decide sooner what to keep and what to kill.

<!-- /bilingual:section -->

## 产品野心 1：清空那份早已达成共识的待办 / Product ambition 1: Clear out your agreed-upon backlog

<!-- bilingual:section -->

<!-- lang:zh -->

每个产品团队都有待办清单。它是按优先级排好的：已经定义、估过、达成共识的条目。你的待办清单，是一堆你已经认定值得做、后来又没做的事。当年是产能问题，而产能已经变了。

与其问「接下来做哪三个」，有野心的问题是：「要在一个月内把待办清单前五十项全部上线，需要什么？」认真想过就会发现，挡在「下个月前五十项」前面的东西很多：五十次代码评审、含糊的规格（「优化上手流程」）、互相冲突的需求、消化不了五十个变更的客户。这些都不是「把代码写出来」。

<!-- lang:en -->

All product teams have a backlog. The backlog is a prioritized list of items that have been specified, estimated, and agreed upon. Your backlog is a list of things you already decided were worth doing, and then didn't. It was a capacity issue, and that capacity changed.

Instead of asking "which three can we do next?", the ambitious question is "what would it take to ship the top fifty items on our backlog in a month?" Once you really think about it, you'll see a lot of things that stand in the way of next month's top fifty. Fifty code reviews. Vague specifications ("improve onboarding"). Conflicting requirements. Customers who can't absorb fifty changes. None of these are "write the code."

<!-- /bilingual:section -->

![矩阵：按风险高低与是否易验证把待办分四格，并写明每格怎么处理 / A 2x2 matrix sorting the backlog by risk and by how easy it is to verify](/halo-notes/articles/assets/x-2128026328871952420/img9.png)

<!-- bilingual:section -->

<!-- lang:zh -->

试着不只按优先级整理待办，也按风险和可验证性整理。

<!-- lang:en -->

Try organizing your backlog by priority, but also by risk and verification.

<!-- /bilingual:section -->

![矩阵：易验证／难验证 × 低风险／高风险，四格里各放什么 / The same matrix: easy to verify vs. hard to verify, low risk vs. high risk](/halo-notes/articles/assets/x-2128026328871952420/img10.png)

<!-- bilingual:section -->

<!-- lang:zh -->

待办清单里很大一块在左上角。团队常常好几年都不碰它，因为在冲刺规划会上提出来显得太小。很多公司想用一年一次的「修补周」来补偿。但有了 agent 和可靠的验证，这可以变成每晚的习惯。重点不是为发五十个东西而发五十个东西，而是让可靠的验证扛住那 45 个常规项，把你的判断力留给真正需要的那 5 个。

<!-- lang:en -->

So much of the backlog is the top left. Teams often go years without working on it because it feels too small to bring up in sprint planning. Many companies try to make up for it with a yearly "fixit week". But with agents and good verification you can make this a nightly habit. The point isn't to ship 50 things for the sake of it. It's to let good verification carry the 45 routine ones, so your judgment goes to the 5 that need it.

<!-- /bilingual:section -->

## 产品野心 2：实验二十次，不争论一次 / Product ambition 2: Experiment 20 times, don't argue once

<!-- bilingual:section -->

<!-- lang:zh -->

我们都经历过：为了定一个新的上手体验开会，三个方案摆着。设计师出了两张线框图，某位高层坚信第三个。三周里开四次会，最后决定上线其中一个。下一个冲刺拿来把它做出来，而另外两个想法会不会更好，我们永远不会知道。

当一个变体要花一个冲刺时，这套做法是合理的；当它只花一个下午时，就没那么合理了。当构建时间小于开会时间，就别开会。

这个结论有点难堪：曾在亚马逊和微软负责个性化的 Ronny Kohavi 说，亚马逊测过的改动里，超过一半没有推动他们想推动的指标，而这些改动都已经通过了优先级筛选。Booking.com 把这种谦逊写进了产品文化：按他们工程师的说法，任何时候都有上千个测试在跑。

但我们不都是 Booking.com。过去，这话足够作为回答。可现在构建时间不再是约束，唯一站得住的反驳只剩一句：「你大概没有足够流量同时跑二十个 A/B 测试。」这是真的。那就别跑。但要在一个漏斗里测，每一层用更便宜的测法：

<!-- lang:en -->

We've all been here: a meeting to decide on a new onboarding UX, where there are three ideas under consideration. The designer has created two wireframes, and a senior leader has a hard belief in the third. Four meetings over three weeks end with a decision to ship one of the three. The next sprint is spent building that one, and we never find out if the other two ideas would have been better.

This model made sense when it took a sprint to build a variant. It makes less sense when it takes an afternoon. When build time is less than meeting time, don't have the meeting.

It's embarrassing to learn, but Ronny Kohavi, who ran personalization at Amazon and Microsoft, says that more than half of the changes Amazon tested didn't move the metrics they were trying to move. And these were changes that had already passed the prioritization filter. Booking.com took this level of humility and embedded it in their product culture. As their engineers describe it, they're running over a thousand tests at any given time.

But we aren't all Booking.com. In the past, this was a good enough answer. But now that build time is no longer the constraint, the only legitimate objection is "but you probably don't have enough traffic to run twenty different A/B tests". Which is true. So don't. But test in a funnel. Use a cheaper test at each stage:

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

- 做出十个真原型，不是线框图。要真代码，能用的界面、真实的后端交互，跑在沙箱里。

- 自己用一整天，十个全用。很可能你会砍掉五个，理由多半是看线框图时想不到的。

- 对剩下的每个跑五次真实用户测试。Jakob Nielsen 那句经典说法——测五个用户就能发现大部分可用性问题——依然站得住，尽管他一向更看重便宜的多轮迭代，而不是「五」这个数字。

- 最后两三个用假门（fake-door）或小范围人群测，跟踪早期指标。

- 把最后一个和你手上的现有版本做 A/B 测试，就用你现有的流量。

<!-- lang:en -->

- Build ten real prototypes, not wireframes. They should be real code, with a working UI, real backend interactions, running in a sandbox.

- Dogfood all ten for a day. Chances are you'll kill five of them, and probably for reasons you wouldn't have imagined from the wireframes.

- Run five real-user tests for each of the remaining. The classic Jakob Nielsen wisdom that you find most usability problems when you test five users still holds up, though he has always been more focused on the cheap iterations than the number five.

- Test the final two or three with a fake-door or small cohort test and track early metrics.

- A/B test the final one against the current version, with the traffic you have.

<!-- /bilingual:section -->

![漏斗：十个原型 → 自用一天剩五个 → 每个五个用户 → 两三个进小人群 → 一次 A/B / The funnel: 10 built, 5 after dogfooding, 2-3 to a small cohort, then one A/B](/halo-notes/articles/assets/x-2128026328871952420/img11.png)

<!-- bilingual:section -->

<!-- lang:zh -->

大多数想法在漏斗上层就被砍掉了，在自用和五人测试那两步。你不再是写规格的人，你在设计测试漏斗、设定阈值和成功标准。原型就是你的规格，学习日志就是你的 PRD。

<!-- lang:en -->

Most ideas get cut at the top, in the dogfooding and five-user-test stage. You're not a spec-writer anymore. You're designing the test funnel, setting the thresholds and success criteria. The prototype is your spec. The learning log becomes your PRD.

<!-- /bilingual:section -->

## 产品野心 3：去构建你不知道的东西 / Product ambition 3: Build what you don't know

<!-- bilingual:section -->

<!-- lang:zh -->

产品组织通常都有一份「将来也许会做」的功能清单。要不要做公开 API？要不要出移动端？三个竞争对手都做了 Slack 集成，我们是不是也该做？

这东西在规划文档里躺几个月、甚至几年。过去，搞清楚答案的成本几乎等于承诺去做的成本，所以我们靠辩论和类比做决定：「竞品 X 有，我们也该有。」那是类比，不是数据。而现在，搞清楚的成本几乎为零：先做一个像样的猜测，标出来，拿给提出需求的那批用户看，一周后你就知道了。

构建便宜，意味着知道答案便宜。接下来说真正的反方意见，以及反方的反方：构建便宜，不等于维护便宜。你每做一个功能，同时也在增加工单量、文档、边界情况、安全暴露面，以及多了一样用户会无视的东西。产品很少贵在构建，但经常贵在维护。这意味着，任何「什么便宜就做什么」的组织，很快就会剩下一堆功能、一堆困惑，和一堆让人看不懂的产品。

代码很便宜，承诺不便宜。

下面这条路径，明确区分了「为了学习而建」和「为了维护而建」：

<!-- lang:en -->

Product orgs often have a list of possible features they might do in the future. Should we have a public API? Should we build a mobile app? Three of our competitors have done a Slack integration, so should we?

It sits in the planning docs for months or years. In the past, the cost of discovery was nearly equal to the cost of commitment. So we made decisions by arguing and analogizing. "Competitor X has this, so we should do this too." Analogy, not data. They're going all-in for their users. But now, the cost of discovery is almost zero. Just build a decent guess, flag it, show it to the users who asked for it, and you know a week later.

Being cheap to build means being cheap to know. Now, for the real counter and counter-counter-argument: being cheap to build does not mean being cheap to maintain. Every feature you build, you're also adding support ticket volume, documentation, edge cases, security exposure, and one more thing that your users are going to ignore. It's rare for a product to be expensive to build, but it's common for a product to be expensive to maintain. That means that any organization that builds everything that's cheap to build is quickly going to be left with a bunch of features, a bunch of confusion, and a bunch of incomprehensible product.

Code is cheap. Promises aren't.

Here's a path forward that explicitly distinguishes between build for learning and build for maintaining:

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

- 先把指标写在前头：「如果 30 天后有 15% 的提出需求者每周都在使用，我们就留下它。」把指标写进文档，标上日期，在上线之前。

- 给它一个死亡日期：「如果到某天还没决定留下，它就下线。」而且默认就是下线。只要提前计划过，砍掉也很便宜。

- 把爆炸半径压到最小：打标记、放进特定人群、贴上「实验性」标签，明确写出来。

- 为「砍掉」庆祝：Teller 在 X 的实验室出了名地奖励人们早早砍掉自己的想法，而不是像多数公司那样默默皱眉头。如果砍一个想法会影响职业前途，就没人会真的去做实验。

<!-- lang:en -->

- Put your metrics upfront: "If 15% of requesters are actively using this weekly after 30 days, we'll keep it." Document the metric. Date it. Before you launch.

- Put a kill date on it: "If we don't keep it by [date], it gets killed." And by default, it gets killed. If you've planned for it, killing is cheap too.

- Minimize blast radius: Mark it, put it in a cohort, label it "experimental," make it explicit.

- Celebrate the kill: Teller's lab at X is famous for incentivizing people to kill their own ideas early, rather than the norm across companies of quietly frowning on it. If killing is a career-impacting activity, nobody is going to really run an experiment.

<!-- /bilingual:section -->

## 产品野心 4：下一个产品，下一门生意 / Product ambition 4: The next product, the next business

<!-- bilingual:section -->

<!-- lang:zh -->

1985 年，英特尔陷在深坑里。他们的核心业务——起家的内存芯片市场——正在变成大宗商品，一条不赚钱的死亡螺旋。于是 Andy Grove 问了 Gordon Moore 那个如今已是管理传奇的问题：如果我们被解雇了，董事会请来一位新 CEO，他会做什么？Moore 立刻回答：他会退出内存业务。Grove 接着说，那不如我们自己从座位上站起来，走出这间屋子，再走回来，然后就这么干。

英特尔就这样变成了微处理器公司。这就是那个 100 倍的问题：你这个市场里的一个新团队会做什么？不是又一个功能，而是如果今天从零开始，他们会做出什么新产品？

<!-- lang:en -->

In 1985, Intel was in a deep hole. Their core business – the memory chip market they'd started in – was becoming a commodity, an unprofitable death spiral. So Andy Grove asked Gordon Moore the question that is now management legend: if we got fired, and the board hired a new CEO, what would they do? Moore answered instantly: they'd get out of the memory business. Grove then said basically, "why don't we just get up from our desks, walk out of the room, come back in, and do that?"

And that's how Intel became a microprocessor business. That's the 100x question: what would a new team in your market build? Not another feature – but a new product if you started today?

<!-- /bilingual:section -->

![走出这间屋子再走回来：一个新团队会造什么？ / Walk out, walk back in: what would a new team build?](/halo-notes/articles/assets/x-2128026328871952420/img12.png)

<!-- bilingual:section -->

<!-- lang:zh -->

看看那些其实是产品的内部工具（Slack 起初是一家失败游戏工作室的聊天工具，Basecamp 起初是一家网页设计公司的项目管理工具），再看看客户为了绕开你做的那些变通：周一的 CSV 导出、Zapier 自动化、实习生手动在你的产品和另一个产品之间搬数据。每一个变通，都是一个有人真正需要、却只做了一半的产品。

再看看那家能把你赶出城的创业公司。假设你今天创业，你会怎么讲那家能让你关门的公司？想象那家公司团队很小，AI agent 长在核心里。再想象它早期的原型长什么样：不是一页战略幻灯片，而是一两个工程师几周里做出来的一段代码。把它拿去跟你的产品比一比，看你学到什么。如果你学到的是「有人能做出更好的产品」，那是你今年能学到的最重要的一件事，远胜过看着别人发布。在别人动手之前，先造出那家会取代你的公司。

当然，这里很容易自欺。真正贵的部分依然难做：分发、信任、销售、支持，以及一千个关于「不做什么」的判断。构建从来不是唯一难的部分，现在它只是更小的一部分。而现在，你不需要融资，也不需要新设一个事业部，就能先试出一个新点子值不值得去做那些贵的部分。

<!-- lang:en -->

Look at the internal tools that are secretly products (Slack started as a chat tool for a failing game studio, Basecamp as a project tool for a web design agency), and at the workarounds your customers run around you: the Monday CSV export, the Zapier automation, the intern manually porting data between your product and the other one. Every workaround is a half-assed product someone really needed.

And look at the startup that'd run you out of town. Imagine you were a startup today. How'd you pitch the company that'd take you out of business? Imagine that startup had a small team, and AI agents built into the core. Now imagine what that startup's early prototype would look like. Not a strategy slide deck, but a piece of code that you prototype over a few weeks, with one or two engineers. Run that up against your product and see what you learn. If you learn that someone could build a better product, that's the single most important thing you learn this year. It's way better to learn that than to watch someone's launch. Build the company that'll replace you before someone else does.

Obviously you can fool yourself here. It's still hard work to do the expensive parts: distribution, trust, sales, support, and a thousand other judgment calls on what not to build. Building was never the only hard part. Now it's a much smaller one. Now, you don't have to raise money or spin up a division to explore if a new idea is worth the expensive parts.

<!-- /bilingual:section -->

## 10x 和 100x 真正卡住你的地方 / What actually stops you at 10x and 100x

<!-- bilingual:section -->

<!-- lang:zh -->

构建越来越便宜，约束就移到了三件事上：验证工作、判断什么值得上线、砍掉不行的东西。agent 在三点上都能帮忙，但判断依然归人。这就是开头那间厂房：启动电机，却不动车间布局，于是你在这里撞墙。

<!-- lang:en -->

As building gets cheaper, the constraint moves to verifying the work, deciding what deserves to ship, and killing what doesn't. Agents can help with all three, but people still own the judgment. This is the factory floor we opened with. Spin up the motor, leave the floor alone, and here's where you run into the walls.

<!-- /bilingual:section -->

![表：五类非构建类约束，agent 为什么修不掉，以及该怎么办 / Table: the constraints agents don't fix, and what to do about them](/halo-notes/articles/assets/x-2128026328871952420/img13.png)

<!-- bilingual:section -->

<!-- lang:zh -->

精益制造对第二行有个很好的说法：「库存」。做完了、但还没上线的东西。让它摆在那儿不动、一直到过期，可不是什么好事。走上这条路的很多团队，很快会发现自己其实在经营一座仓库。

<!-- lang:en -->

Lean manufacturing has a great phrase for the second row: "inventory". The stuff that's done, but hasn't shipped yet. Not a great thing to leave sitting there, not going anywhere, until it expires. Many of the teams taking this path are about to find out they're actually operating a warehouse.

<!-- /bilingual:section -->

![货架上摆满做完却发不出去的箱子：那叫库存 / Shelves of finished work that never ships: that's inventory](/halo-notes/articles/assets/x-2128026328871952420/img14.png)

<!-- bilingual:section -->

<!-- lang:zh -->

我想得最多的是最后一行。构建很贵的时候，稀缺替我们做了很多决定，「不是什么都要做」是理所当然的。现在我们不必再依赖稀缺，我们需要新的方式来强制纪律，而这些方式都扎根于有判断力的人，以及敢用这份判断力的胆量。

你选择不做的东西，才是产品。

<!-- lang:en -->

The row I think about most is the last one. When it was expensive to build, scarcity did a lot of our decision-making for us. It made sense that we didn't build everything. Now we don't have to rely on scarcity. We need new ways to force discipline, and they're all rooted in humans with judgment, and the guts to use it.

The stuff you choose not to build is the product.

<!-- /bilingual:section -->

## 赚到每一个零 / Earning each zero

![表：下一级台阶、前提条件、以及「什么时候算到站」 / Table: next level, prerequisites, and you've arrived when](/halo-notes/articles/assets/x-2128026328871952420/img15.png)

<!-- bilingual:section -->

<!-- lang:zh -->

每个约束都盯一个信号：验证看回滚率，决策看从拿到证据到做出决定的时间，砍掉看「未达阈值的实验里，有多少你真的按时砍了」的比例。

回滚率就是你的垃圾产出仪表，先盯它。

<!-- lang:en -->

Track one signal for each constraint: revert rate for verification, time from evidence to decision for deciding, and the share of missed-threshold experiments you actually kill on time for killing.

Revert rate is your slop meter, so watch it first.

<!-- /bilingual:section -->

![图：虚线是跳过检查——回滚率随倍数飙升；实线是补齐检查——回滚率一路平稳 / Dashed: skip the checks and revert rate climbs with every zero; solid: build them and it stays flat](/halo-notes/articles/assets/x-2128026328871952420/img16.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

如果你在加零，而回滚率在爬升，就退回上一级，把跳过的检查补上。加零的速度，只能和检查能跟上的速度一样快。

<!-- lang:en -->

If you're adding a zero and the revert rate is climbing, go back a level and build the checks you skipped. Only add zeros as fast as your checks can keep up.

<!-- /bilingual:section -->

## 留一份「不可能清单」 / Keep an impossible list

<!-- bilingual:section -->

<!-- lang:zh -->

在仓库里留一份 IMPOSSIBLE.md：记录 agent 试过但失败了的东西，写上任务、提示、上下文，以及没通过的那项检查。当有人问你「AI 真的能跨过去吗」，你能拿出的最好答案就是这份清单，以及它一路怎么演变的。模型几个月就换一代。如果有人很笃定地说「这个 agent 做不了 X」，很可能三个月后他就错了。下次重跑清单时，换一个更好的输入和更好的检查，因为很多「不可能」其实只是没说清楚。

这份清单用真实发生的事，同时检验你和模型这两个估计。随着模型和你的检查变好，重跑它，让你的野心跟着结果一起抬高。

我用来推方案的一些提示：

<!-- lang:en -->

Keep an IMPOSSIBLE.md in your repo: what your agent tried and failed at, with the task, the prompt, the context and the check that failed. When someone asks you, "but can the AI really make the leap?", the best thing you can say is your impossible list and how your list has evolved. Models are changing every few months. If someone says confidently "this agent can't do X" it's likely that in three months they will be wrong. The next time you re-run your impossible list, try a better input and a better check, because many things that are impossible are simply underspecified.

Your impossible list tests both estimates, yours and the model's, against what actually happened. As models and your checks improve, rerun it and let your ambition rise with the results.

Some prompts I'd use to push a plan:

<!-- /bilingual:section -->

![一段可以直接抄的提示：假设构建便宜 10 倍，重估路线图和待办 / A copyable prompt: re-evaluate the roadmap and backlog assuming building is 10x cheaper](/halo-notes/articles/assets/x-2128026328871952420/img17.png)

## 搬动机器 / Move the machines

<!-- bilingual:section -->

<!-- lang:zh -->

尽快挑一个项目，最好是你一直拖着、因为看起来太大的那个。把估算除以 30 这样的数，然后问：要在这个日期交货，什么必须成立？把所有挡路的东西写下来。

今天就动手做那些事。其中一部分之所以存在，只是因为过去构建很慢，那就试着跳过这些步骤做这个项目。剩下的会是你还没有的检查，先把它们建起来。然后把目标交给 agent，连同护栏、清楚的完成标准和一套能检查成果的办法，看它能走多远。

如果成了，就试更大的。如果没成，找出为什么。

也许目标太含糊，也许缺了检查，也许模型现在还做不到。能修的就修，剩下的写进 IMPOSSIBLE.md，等下一个模型出来再试。持续盯回滚率、决策耗时，以及你有没有按时砍东西。如果回滚开始爬升，先修检查，再加下一个零。

电机帮到了工厂，但很多工厂的布局仍围着旧的天轴。要从电机里榨出更多，他们得把机器搬开。

你的方案大概是在构建还很贵的时候做的。在要求 agent 把它做得更快之前，先问：今天你还会做同样的方案吗？如果不会，就从那里改起。

我知道我是站在 AI 实验室的视角写这些的，大多数人都得考虑 token 预算。我不是让你把这些烧个遍。在你现有的方案里挑一个最有野心的任务——最能让你看清 agent 到底能做什么的那个——从它开始。

<!-- lang:en -->

Pick a project soon, ideally one you've been putting off because it seems too big. Take the estimate and divide it by a number like 30. Then ask what would have to be true to hit that date. Write down everything in the way.

Start on those today. Some of it will be there because building used to be slow. Try the project without those steps. The rest will be checks you don't have yet. Build those first. Then give the agent the goal, along with guardrails, a clear definition of done and a way to check its work. See how far it gets.

If it works, try something bigger! If it doesn't, find out why.

Maybe the goal was vague, the checks were missing or the model can't do it yet. Fix what you can, add the rest to IMPOSSIBLE.md, and try again when the next model comes out. Keep an eye on your revert rate, how long decisions take, and whether you kill things on time. If reverts start climbing, fix your checks before you add another zero.

Electric motors helped factories, but many still had layouts built around the old shafts. To get more out of the motors, they had to move the machines.

Your plan was probably made when building was expensive. Before you ask an agent to do it faster, ask if you'd still make the same plan today. If you wouldn't, start there.

I know I'm writing this from the perspective of someone at an AI lab and most folks have to think about a token budget. I'm not suggesting you burn through these. Pick one ambitious task on your existing plan that would teach you most about what your agent can do and start there.

<!-- /bilingual:section -->

![原文末尾的检测结果：AI 1%、AI 辅助 0%、人类 99%（Pangram） / Source-closing detection result: AI 1%, AI-assisted 0%, human 99% (Pangram)](/halo-notes/articles/assets/x-2128026328871952420/img18.png)
