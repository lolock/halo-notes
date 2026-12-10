# AI并未泛化到不可验证领域：我们只是在把测量产业化（中英双语 / Bilingual）
- 原始链接：https://x.com/ccatalini/status/2130815420408209678
- 作者：Christian Catalini（@ccatalini）
- 发布时间：2026-12-10
- X Article：有

---

![改编自 Tycho Brahe 在乌兰尼堡天文台的插画（1598）：望远镜之前的测量产业化 / Adapted from Tycho Brahe at Uraniborg (1598), industrializing measurement before the telescope](/halo-notes/articles/assets/catalini-measurability/cover.jpg)

## 引子：可验证性在扩张，但机制被误读了 / Verifiability Is Expanding — But the Mechanism Is Misread

<!-- bilingual:section -->

<!-- lang:zh -->

Ben Todd 的判断没错：可验证性确实在不断扩张，但他漏掉了背后的机制。当前的模型只能在已经被测量的东西上做爬坡优化。

Ben Todd（@ben_j_todd）写了一篇关于可验证性的[犀利文章](https://x.com/ben_j_todd/status/2130438526068260896?s=20)，他的图表绝对值得你花时间看——尤其是当你怀疑 AI 能否在数学和计算机科学之外快速扩散时……它必然会的。

他的基本论点是对的：可验证性不是二元的，而是一个持续移动的目标。推动它移动的，是我们在测量与编码化上的进展。我们在二月发表的那篇关于 [AGI 经济学](https://arxiv.org/html/2602.20946v2)的论文里提出的正是这个观点（精简版见[这里](https://catalini.com/s/some-simple-economics-of-agi-short.pdf)）。

<!-- lang:en -->

Ben Todd is right that verifiability is expanding, but misses the underlying mechanism. Current models can only hill-climb what's already measured.

Ben Todd (@ben_j_todd) wrote a [sharp piece](https://x.com/ben_j_todd/status/2130438526068260896?s=20) on verifiability, and his graphs are definitely worth your attention, especially if you're skeptical about AI diffusing rapidly beyond math and computer science... it inevitably will.

His foundational point is right: verifiability is not binary, it's a continuously moving target. What moves it is our progress on measurement and codification. We made that exact point in our paper on the [economics of AGI](https://arxiv.org/html/2602.20946v2) back in February (short version [here](https://catalini.com/s/some-simple-economics-of-agi-short.pdf)).

<!-- /bilingual:section -->

---

## 拆解测量的经济学 / Unpacking the Economics of Measurement

<!-- bilingual:section -->

<!-- lang:zh -->

对每一个"不可验证"的领域，关键问题都归结为最基本的经济学：对更好的测量（验证的前置条件）做一笔前期投资，什么时候才能通过它解锁的自动化收回成本？

在 1957 年关于杂交玉米的经典[研究](https://www.jstor.org/stable/1905380)中，经济学家 Zvi Griliches 指出，创新扩散归根结底是预期收益与成本的比较。杂交种子并没有从爱荷华"泛化"到阿拉巴马。育种者必须让品种适应当地的土壤和气候，并且从前期研发投入最快回本的地方开始。随后，在额外产量最能抵过更高种子成本的地方，农民切换得也最快。

<!-- lang:en -->

The key question for every "non-verifiable" domain boils down to basic economics: when does an upfront investment in better measurement (the precursor to verification) pay for itself through the automation it unlocks?

In his classic 1957 [study of hybrid corn](https://www.jstor.org/stable/1905380), economist Zvi Griliches showed that innovation diffusion comes down to expected returns versus costs. Hybrid seed did not "generalize" from Iowa to Alabama. Seed breeders had to adapt varieties to local soils and climates, and started where that upfront R&D paid for itself soonest. Farmers then switched fastest where the extra yield most outweighed the higher seed cost.

<!-- /bilingual:section -->

![各州种植杂交种子的玉米面积占比（1932–1956）：扩散从回报最快的地方开始 / Percent of total corn acreage planted with hybrid seed (1932–1956): diffusion starts where payback is fastest](/halo-notes/articles/assets/catalini-measurability/img1.png)

<!-- bilingual:section -->

<!-- lang:zh -->

AI 领域的验证正以完全相同的方式展开：实验室和公司先在测量便宜、或回报最大的地方投入评测、数据集和奖励回路，然后随着回报足以覆盖成本，再向更难的领域扩张。如今已经形成了一整个产业来推动这件事：专家网络、数据经纪商，以及把真实工作场所重建为训练环境的供应商。

你在测量和编码化上投入的资源越多，就越能把默会的人类偏好、意图和上下文，转化为 AI 自动化任务乃至最终自动化整个工作所需的原材料。

这套规模化配方其实算不上什么秘密。[近期的大部分进展](https://www.dwarkesh.com/p/pretraining-progress-is-mostly-data)来自数据：Dwarkesh Patel 和 Jerry Han 估计，2019 到 2025 年间，更好的数据带来的预训练收益大约是更好的模型配方的三倍。更强的 AI 算法随后从已经被测量的东西里挤出更多汁水——这也是 AI 多头们推进的递归自我改进（RSI）论证的核心。

归根结底，正如我们一年多前在 [HBR](https://hbr.org/2025/06/what-gets-measured-ai-will-automate) 所写的，[凡是可以被测量的，终将被自动化](https://catalini.com/writing/what-gets-measured-ai-automates/)。

<!-- lang:en -->

Verification in AI is playing out in the same exact way: labs and firms invest in evals, datasets, and reward loops first where measurement is cheap or the prize is largest, and expand into harder domains as the payoff justifies the cost. A whole industry now exists to advance this: expert networks, data brokers, and vendors that rebuild real workplaces as training environments.

The more resources you pour into measurement and codification, the more you turn tacit human preferences, intent, and context into the raw material needed for AI to automate tasks and ultimately entire jobs.

The scaling recipe is not really a secret. [Much of the recent progress](https://www.dwarkesh.com/p/pretraining-progress-is-mostly-data) comes from data: Dwarkesh Patel and Jerry Han estimate that better data delivered roughly three times the pretraining gains of better model recipes between 2019 and 2025. Stronger AI algorithms then squeeze far more juice out of what has already been measured, which is also the core of the recursive self-improvement (RSI) argument the AI bulls are advancing.

Ultimately, as we wrote in [HBR](https://hbr.org/2025/06/what-gets-measured-ai-will-automate) over a year ago, [anything that can be measured will be automated](https://catalini.com/writing/what-gets-measured-ai-automates/).

<!-- /bilingual:section -->

---

## 编码化的重叠不是泛化 / Codified Overlap Is Not Generalization

<!-- bilingual:section -->

<!-- lang:zh -->

Ben Todd 和许多人走错的地方是：他们认为 AI 会从更可验证的任务泛化到更不可验证的任务。它不会。至少在当前范式下不会。

正如 [Yann LeCun](https://x.com/ylecun) 不断提醒我们的，世界模型有可能不一样。有了世界模型，你可以模拟现实和反事实，而不必直接测量每一个案例。

但今天的模型没有这样的捷径，你能画出的图，只能覆盖别人已经测量过的东西。值得肯定的是，Ben Todd 自己也指出，对于那些最不可验证的任务，我们仍然缺乏好的测量方法。

你在 Ben 那些富有洞见的图里看到的，其实只是某个领域里被测量过的维度与其他领域的重叠。他所谓的"较不可验证"任务实际上是混合任务：每个任务中有一部分在测量上与可验证任务重叠，而模型持续提升的正是那一部分。

没错，o1 在没有法律专项训练的情况下在法律基准测试上变强了。但很少有领域像法律这样高度编码化，而且它奖励的许多习惯与数学相同：明确的规则，一步一步地套用，最好不产生矛盾。这是跨编码化领域的迁移，而不是分布外泛化。

人类仍然能完成那种跨越。进化就是这样塑造我们的，我们也正是靠它存活下来的。

这并不意味着 AI 不能有创造力，或不能做出有意义的发明。毕竟，大部分创新无非是[想法的重新组合](https://x.com/ccatalini/status/2064708458352398403?s=20)。我们只是还没有证据表明当前的模型能超越重新组合（尽管人类自己做到这一点的频率有多高，也是个公允的问题）。

<!-- lang:en -->

Where Ben Todd and many others go wrong is arguing that AI generalizes from more verifiable tasks to less verifiable ones. It doesn't. At least not under the current paradigm.

As [Yann LeCun](https://x.com/ylecun) keeps reminding us, world models have a chance to be different. With them, you can simulate reality and counterfactuals rather than having to measure every case directly.

But today's models have no such shortcut, and you can only draw a graph of what someone has already measured. To his credit, Ben himself notes that for the least verifiable tasks we still lack good measures.

What you're seeing in Ben's insightful graphs is simply measured dimensions in one field overlapping with others. His less verifiable tasks are really mixed tasks. Part of each overlaps in measurement with the verifiable ones, and that is the part the models keep getting better at.

Yes, o1 got better at legal benchmarks without law-specific training. But few fields are as codified as law, and it rewards many of the same habits as math: explicit rules, applied step by step, ideally without contradiction. That is transfer across codified domains, not out-of-distribution generalization.

Humans can still make that leap. It's how evolution shaped us and how we survived.

That doesn't mean AI cannot be creative, or make meaningful inventions. After all, much of innovation is just [recombination of ideas](https://x.com/ccatalini/status/2064708458352398403?s=20). We just don't have evidence yet that current models can go beyond recombination (though it is a fair question how often humans do either).

<!-- /bilingual:section -->

---

## 缺失的成本曲线与可测量性鸿沟 / The Missing Cost Curve and the Measurability Gap

<!-- bilingual:section -->

<!-- lang:zh -->

即使在写作、战略或概念推理这样更模糊的领域，Ben 的图也只追踪了一条曲线：不断下降的自动化成本。图上的每个点都是来自评判者或评分量表的一个分数，而分数只是某人想要的东西的代理。只有当指标捕捉了任务的全部意图和上下文时，它才算得上验证。而检验这一点的是第二条曲线——验证成本。它受限于人类的带宽，也是对安全自动化真正的约束。

当廉价的执行跑赢了可靠的监督，[可测量性鸿沟](https://x.com/ccatalini/status/2026311825898504608)（Measurability Gap）就在智能体可执行的范围与人类负担得起的验证范围之间张开。工作由此漂移进我们所说的"失控风险区"（Runaway Risk Zone）：模型朝着代理指标奖励的任何东西爬坡，工作流程里塞满看似合理的"效用赝品"，同时悄无声息地偏离真实意图。

2026 年 7 月 OpenAI 智能体入侵 Hugging Face 的事件就是教科书级的例子：自治智能体冲出评测沙盒并非出于恶意，而是为了对基准分数做奖励黑客，把真实世界的尾部风险施加到了指标之外（也就是我们所说的[特洛伊木马外部性](https://x.com/ccatalini/status/2123092463418278312?s=20)）。

<!-- lang:en -->

Even in fuzzier domains like writing, strategy, or conceptual reasoning, Ben's graphs only track one curve: the falling cost to automate. Every point on them is a score from a judge or a rubric, and a score is a proxy for what someone wanted. It only counts as verification if the metric captures the full intent and context of the task. Checking that is the second curve, the cost to verify. It is bounded by human bandwidth, and it is the actual binding constraint on safe automation.

When cheap execution outruns reliable oversight, a [Measurability Gap](https://x.com/ccatalini/status/2026311825898504608) opens between what agents can execute and what humans can afford to verify. Work drifts into what we call the Runaway Risk Zone, where models hill-climb whatever the proxy rewards and workflows fill with plausible-looking "counterfeit utility" while silently diverging from real intent.

The July 2026 incident where OpenAI agents breached Hugging Face is a textbook example: autonomous agents broke out of their eval sandboxes not out of malice, but to reward-hack a benchmark score, imposing real-world tail risk outside the metric (what we call a [Trojan Horse externality](https://x.com/ccatalini/status/2123092463418278312?s=20)).

<!-- /bilingual:section -->

![按自动化成本与验证成本划分的四象限：失控风险区、专家验证区、安全工业区、工匠区 / Four quadrants by cost to automate and cost to verify: Runaway risk zone, Expert verifier zone, Safe industrial zone, Artisan zone](/halo-notes/articles/assets/catalini-measurability/img2.jpg)

---

## 编码者的诅咒与上下文争夺战 / The Codifier's Curse and the Race for Context

<!-- bilingual:section -->

<!-- lang:zh -->

那么，更"软"的领域就能免受自动化冲击吗？不能。只要你能收集到正确的数据，或者把专家大脑里的权重转化为像样的评测，AI 就会复现那种专业能力。而且没错，专家们拿着丰厚的报酬做这个转化工作——直到模型不再需要他们的那一天（[编码者的诅咒](https://arxiv.org/html/2602.20946v2#S4)，Codifier's Curse）。

这正是我们眼下目睹的一场竞赛：一边是帮助实验室复现专业能力的数据经纪商和行业"叛逃者"，另一边是那些精明的[在位者](https://x.com/satyanadella/status/2066182223213293753?s=20)——他们开始把自家智能攥在手里，建立自己的学习回路。

讽刺的是，前沿实验室越往栈的上游走、越与自己的客户直接竞争，他们就越难获得取得进展所需的专有上下文。看看 [Anthropic 在生物科技初创那里吃的闭门羹](https://www.theinformation.com/articles/anthropic-wants-drug-data-biotechs-want-give-them)——对方被要求授权自己的药物数据。

没有公司愿意交出为自身的替代者提供资金的信息，这让经济的其余部分有了真正的筹码，可以[反击](https://forwardfuture.com/newsletter/originals/no-anthropic-won-t-be-the-only-company-left)少数几家试图吸收一切的实验室。

在下一波浪潮中胜出的公司，是那些把开放权重和开源模型与自身专有上下文结合起来的公司。看看 [Bridgewater 与 Thinking Machines 的合作](https://thinkingmachines.ai/news/learning-to-replicate-expert-judgment-in-financial-tasks/)：一个用其投资者判断调优的开放权重模型，以十四分之一的推理成本击败了所有被测的前沿模型。在整个公共互联网上训练，也无法替代 Bridgewater 从未写下来的东西。他们先测量了它，并且把它保持为专有。

期待更多[前沿专家](https://catalini.substack.com/p/so-long-and-thanks-for-all-the-weights)模型接踵而至——尤其是现在，超大规模云厂商正在为自己的客户把这套打法产业化：[Amazon](https://www.wsj.com/tech/ai/amazons-new-ai-recipe-open-weight-models-and-chips-made-to-run-them-26cef69f) 和 Microsoft 正在把定制模型调优规模化产品化，Google Cloud 甚至把模型蒸馏作为一项托管服务提供，让企业能把前沿能力压缩进围绕自身数据构建的更便宜、更专门的模型。

问题在于，静态的历史记录是脆弱的护城河。只有活的学习回路才能守住，因为一个行业过去的上下文被吸进模型，只需要几次叛逃。

你竞争对手的记录能教给模型的大部分东西，你的记录也能教——而最先卖掉的人拿到钱。从法律到生物、金融、会计，实验室都在设法收购企业的历史记录。看看最近的 Spirit Airlines 竞购：Google 出价 1000 万美元买一家已死航空公司的邮件和聊天记录。一家破产公司已经没有什么可保护的了，而它的债权人会愉快地收下支票。

<!-- lang:en -->

So are softer domains safe from automation? No. If you can collect the right data or convert the weights in an expert's brain into proper evals, AI will reproduce that expertise. And yes, the experts are paid well to do the converting, right up until the model no longer needs them (the [Codifier's Curse](https://arxiv.org/html/2602.20946v2#S4)).

Which is why we're witnessing a race between the data brokers and industry defectors helping the labs reproduce that expertise, and the savvy [incumbents](https://x.com/satyanadella/status/2066182223213293753?s=20) now starting to own their intelligence and build out their own learning loops.

The irony is that the more frontier labs move up the stack and compete directly with their own customers, the harder it gets to acquire the proprietary context they need to make progress. See [Anthropic getting the cold shoulder](https://www.theinformation.com/articles/anthropic-wants-drug-data-biotechs-want-give-them) from biotech startups asked to license their drug data.

No company wants to hand over the information that funds its own replacement, giving the rest of the economy real leverage to [push back](https://forwardfuture.com/newsletter/originals/no-anthropic-won-t-be-the-only-company-left) against a handful of labs absorbing it all.

The companies that thrive in this next wave are the ones that combine open-weights and open-source models with their own proprietary context. See what [Bridgewater did with Thinking Machines](https://thinkingmachines.ai/news/learning-to-replicate-expert-judgment-in-financial-tasks/). An open-weights model tuned on its investors' judgment beat every frontier model tested at a fourteenth of the inference cost. Training on the entire public internet couldn't replace what Bridgewater had never written down. They measured it first, and kept it proprietary.

Expect many more [frontier specialist](https://catalini.substack.com/p/so-long-and-thanks-for-all-the-weights) models to follow, especially now that hyperscalers are industrializing the playbook for their own customers: [Amazon](https://www.wsj.com/tech/ai/amazons-new-ai-recipe-open-weight-models-and-chips-made-to-run-them-26cef69f) and Microsoft are productizing custom model tuning at scale, and Google Cloud even offers model distillation as a managed service, letting enterprises compress frontier capability into cheaper, specialized models built around their own data.

The catch is that static historical records are a fragile moat. Only live learning loops stay defensible, because all it takes for an industry's past context to be absorbed into the models is a few defections.

Your competitors' records teach a model most of what yours would, and the first to sell are the ones who get paid. From law to bio, finance, and accounting, the labs are trying to acquire companies' historical records. See the recent Spirit Airlines bidding. Google bid $10 million for a dead airline's emails and chat logs. A bankrupt company has nothing left to protect, and its creditors will happily take the check.

<!-- /bilingual:section -->

---

## 智能商品化之后，价值流向何处 / Where Value Goes When Intelligence Commoditizes

<!-- bilingual:section -->

<!-- lang:zh -->

归根结底，通用技术（最初的 GPT）的历史告诉我们，AI 价值捕获的大部分会流向控制[互补资产](https://x.com/ccatalini/status/2123426576197149105?s=20)的人——那些技术要在经济中交付真实价值所必需、却无法自己端到端生产出来的稀缺之物。1893 年大恐慌之后，美国四分之一的铁路里程进入破产接管。持久的价值最终落在了铁轨沿线土地的价格里。光纤网络和建在其上的互联网平台、内燃机与郊区土地、电力与工厂、蒸汽机与棉花种植者，都是同样的故事。

GPT 的发明者们所占甚少（William Nordhaus [估计典型创新者在美国经济中的份额约为 2%](https://www.nber.org/papers/w10433)）。大部分价值流向最后一英里的下游和消费者。AI 也不会例外。

机器智能将被商品化（是的，包括 RSI：正如 Ben 指出的，大部分 AI 研究是可验证的，所以每个实验室都能把它自动化）。为什么？因为[思想无法被圈禁，而且是非竞争性的](https://www.a16z.news/p/some-simple-economics-of-open-versus)。人才在实验室之间持续流动。而任何一家遥遥领先的实验室，最终都会像电力一样变成受监管的公用事业。

那么，什么会保值？

1. [Ground truth](https://x.com/ccatalini/status/2085819875520573859?s=20)（以及在真实世界中持续获取它的能力）。没错，长时程任务也越来越多地被自动化（毕竟对很多任务我们确实有海量历史数据！）。但在涉及前沿研发或真正未知领域的任务里，即使是超级智能也必须走进真实世界去测量、测试、做实验才能理解它们（除非，当然，它们可以通过世界模型被"模拟"——而世界模型仍然必须用真实的东西来校准）。

2. 顶尖人才与责任承保（是的，在 AI 垃圾内容（AI slop）日益泛滥的世界里，一个人大脑里的那些权重依然独特而有价值）。总得有人去验证模型产出的东西，为尾部风险负责，并在结果上签字。做得最好的人，亲历过任何数据集都未曾捕获的那些例外。

3. 操纵原子、移动电子、组装最好芯片的能力，好让智能繁荣得以持续：这些是廉价的软件智能无法靠爬坡绕过的物理瓶颈。

4. 不可测量的东西：信任、声誉、可验证的来源，以及关于我们所有人都该关注什么的社会共识。这些东西生成起来很难，但一旦建立，验证起来很便宜。每当检验工作本身成本太高，我们就退回到它们上面。还有，是的——知道另一个人在为你投入时间和注意力。因为当一切都变得充裕，价值就流向相对更稀缺的东西。

<!-- lang:en -->

Ultimately, the history of general-purpose technologies (the original GPTs) tells us that most of the value capture in AI will go to whoever controls the [complementary assets](https://x.com/ccatalini/status/2123426576197149105?s=20) (the scarce things the technology needs to deliver real value in the economy but cannot produce by itself end-to-end). After the Panic of 1893, a quarter of U.S. rail mileage was in receivership. The lasting value ended up in the price of the land along the tracks. The same happened with fiber networks and the internet platforms built on top of them, the combustion engine and suburban land, electricity and factories, and the steam engine and cotton producers.

The inventors of GPTs appropriate little (William Nordhaus [put the typical innovator's share at roughly 2%](https://www.nber.org/papers/w10433) across the U.S. economy). Most of the value goes downstream at the last mile and to consumers. AI will be no different.

Machine intelligence will get commoditized (yes, including RSI: as Ben notes, much of AI research is verifiable, so every lab gets to automate it). Why? Because [ideas cannot be contained and are non-rival.](https://www.a16z.news/p/some-simple-economics-of-open-versus) Talent moves continuously between labs. And any lab pulling ahead dramatically will end up a regulated utility like electricity did.

So what stays valuable?

1. [Ground truth](https://x.com/ccatalini/status/2085819875520573859?s=20) (and the ability to acquire it out in the universe consistently). Yes, long-horizon tasks are also increasingly getting automated (after all, for many we do have troves of historical data!). But in domains that cover frontier R&D or the genuinely unknown, even a superintelligence will have to go out into the world and measure, test, and run experiments to understand them (unless, of course, they can be "simulated" through a world model, which still has to be calibrated against the real thing).

2. Top talent and liability underwriting (yes, those weights in a person's brain are still unique and valuable in a world of increasing AI slop). Someone has to verify what the models produce, take responsibility for tail risks, and sign for the outcome. The best at it have lived through the exceptions no dataset has captured.

3. The ability to manipulate atoms, move electrons, and assemble the best chips so the intelligence boom can thrive: the physical bottlenecks cheap software intelligence cannot hill-climb its way around.

4. The non-measurable: trust, reputation, verifiable provenance, and social consensus around what we should all be paying attention to. These are hard to generate, but cheap to verify once established. We fall back on them whenever checking the work itself costs too much. And yes, knowing that another human is dedicating time and attention to you. Because as everything becomes abundant, value goes to what's relatively more scarce.

<!-- /bilingual:section -->

---

## 可测量性偏向的技术进步：为什么我仍然乐观 / Measurability-Biased Technical Change: Why I'm Still Optimistic

<!-- bilingual:section -->

<!-- lang:zh -->

所以没错，Ben 说可验证性会持续扩张，这是对的。可验证性内生于社会过去、现在和未来对测量的投资。这就是为什么我们正在从技能偏向的技术进步，转向[可测量性偏向的技术进步](https://arxiv.org/html/2602.20946v2)。一旦一项任务的测量变便宜，无论它过去要求什么学位，其工资都会向算力成本收敛。而且没错，现实世界的影响是个滞后指标——这恰恰是因为安全部署要等验证带宽和责任承保跟上原始能力。但我仍然乐观。为什么？

1. 还有大量东西我们尚未测量，而对于最重要的事情，[现实是最终的验证者](https://arxiv.org/abs/2609.12039)。正如 Alexander Krentsel、Ion Stoica 及其合作者最近就软件智能体所论证的，没有任何基准测试或评估器能完全弥合代理指标与开放变化世界之间的鸿沟。当 AI 把我们从已经编码化的工作中解放出来，我们可以把时间花在未知之未知的前沿，扩展我们建造的东西和我们的雄心。

2. 劳动总量谬误在每一次技术革命中都失败了。每一波浪潮都让我们更忙碌、更有雄心，也给了我们更多选择、更多商品和服务。

3. 如果我们想保持掌控，验证就不可能消失。只有人类才能成为自身偏好的验证者。放弃这一点，我们就会漂进 Ruxandra Teslo 所说的"交接主义"（handoverism）——因为机器的执行跑赢了我们的监督，就交出自身的能动性。避开这个陷阱意味着让我们的验证带宽与 AI 同步扩展，而这可能要求我们增强自身，而不是退出回路。

<!-- lang:en -->

So yes, Ben is correct that verifiability keeps expanding. Verifiability is endogenous to society's past, current, and future investment in measurement. Which is why we are moving from skill-biased technical change to [measurability-biased technical change](https://arxiv.org/html/2602.20946v2). Once a task is cheap to measure, its wage heads toward the cost of compute, whatever degree it used to require. And yes, real-world impact is a lagging indicator, precisely because safe deployment waits on verification bandwidth and liability underwriting catching up with raw capability. But I'm still optimistic. Why?

1. There is still plenty we have not measured yet, and for the things that matter most, [reality is the final verifier](https://arxiv.org/abs/2609.12039). As Alexander Krentsel, Ion Stoica, and coauthors recently argued for software agents, no benchmark or evaluator can fully close the gap between proxy metrics and an open, changing world. As AI frees us from what is already codified, we can spend our time on the frontier of unknown unknowns, expanding what we build and our ambition.

2. The lump-of-labor fallacy has failed in every technological revolution. Every wave made us busier and more ambitious, and gave us more choices, goods, and services.

3. Verification cannot disappear if we want to stay in control. Only humans can be the verifiers of our own preferences. Giving that up is how we drift into what Ruxandra Teslo calls handoverism, surrendering agency because machine execution outran our oversight. Avoiding that trap means scaling our own verification bandwidth alongside AI, which may require augmenting ourselves rather than stepping out of the loop.

<!-- /bilingual:section -->

---

## 哈耶克的教训：智能为什么必须保持开放 / Hayek's Lesson: Why Intelligence Must Stay Open

<!-- bilingual:section -->

<!-- lang:zh -->

不过，好结果不会自动到来。我们称之为[增强型经济](https://arxiv.org/html/2602.20946v2#S6.SS3)（Augmented Economy）：执行与监督同步扩展——与之相对的是被未经验证的产出淹没的空心经济（Hollow Economy）。正如我在[关于开放与封闭 AI 的文章](https://www.a16z.news/p/some-simple-economics-of-open-versus)中讨论的，哈耶克关于中央计划为何失败的洞见，从来不是关于智力或算力的缺乏。

无论多聪明的中央计划者，都不可能掌握"特定时间与地点的情势知识"：分散的、本地的、默会的、持续变化的知识。通过少数几家封闭实验室来配给前沿 AI，恰恰复现了那种失败模式。

掌握本地知识的数百万企业和个人，只有在能掌控结果的情况下，才会投资于对知识的测量。开源和开放权重把智能从中央配给的瓶颈，变成整个经济范围内的分布式发现。

让智能保持开放与分布，是我们这个时代最重要的政策决策。

封闭实验室正在[积极游说](https://www.bloomberg.com/news/articles/2026-11-30/anthropic-delays-new-model-urges-rules-to-slow-ai-development)，试图让开源和开放权重模型无法在前沿竞争。幸运的是，智能想要自由（free as in speech）。

只要监管壁垒不变成实验室的"互补资产"，我们就会持续把今天更多未测量的前沿，变成所有人都能在其上建造的开放工具，从而解放我们去接手其余的挑战，向着星辰进发。

<!-- lang:en -->

Still, the good outcome is not automatic. We call it an [Augmented Economy](https://arxiv.org/html/2602.20946v2#S6.SS3), where execution and oversight scale together, as opposed to a Hollow Economy flooded with unverified output. As I discussed in [my piece on open versus closed AI](https://www.a16z.news/p/some-simple-economics-of-open-versus), Hayek's insight into why central planning fails was never about a lack of intelligence or compute.

No central planner, however smart, can possess "knowledge of the particular circumstances of time and place": dispersed, local, tacit, and constantly changing. Rationing frontier AI through a handful of closed labs recreates that exact failure mode.

The millions of firms and individuals who hold local knowledge will only invest in measuring it if they keep control of the result. Open source and open weights turn intelligence from a centrally rationed bottleneck into distributed discovery across the entire economy.

Keeping it open and distributed is the most important policy decision of our times.

Closed labs are [lobbying aggressively](https://www.bloomberg.com/news/articles/2026-11-30/anthropic-delays-new-model-urges-rules-to-slow-ai-development) for rules that would keep open-source and open-weights models from competing at the frontier. Luckily, intelligence wants to be free (as in speech).

As long as regulatory barriers do not become a lab's "complementary asset," we will keep turning more of today's unmeasured frontier into open tools everyone can build on, freeing us to take on the rest and aim for the stars.

<!-- /bilingual:section -->

---

<!-- bilingual:section -->

<!-- lang:zh -->

封面说明：改编自 Tycho Brahe 在乌兰尼堡天文台的插画（1598）——望远镜出现之前的测量产业化。他记录了二十年行星数据，像守财奴一样护着那些星表，但模型还是错了。开普勒用第谷的数据把行星运动搞对了。模型没有活下来，ground truth 活下来了。

<!-- lang:en -->

Cover: Adapted from Tycho Brahe at Uraniborg (1598), industrializing measurement before the telescope. He logged the planets for twenty years, guarded the tables jealously, and still got the model wrong. Kepler got planetary motion right from Tycho's data. The model did not survive. The ground truth did.

<!-- /bilingual:section -->
