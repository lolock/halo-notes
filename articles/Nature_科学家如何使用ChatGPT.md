# Nature｜科学家如何使用ChatGPT？
- 原始链接：https://x.com/drrabbitai/status/2130505760669053070
- 作者：Roxy（@DrRabbitAI）
- 发布时间：2026-12-09
- X Article：有

---

![Nature｜科学家如何使用ChatGPT？封面 Cover](/halo-notes/articles/assets/x-2130505760669053070/cover.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

上周三，有朋友给我推荐了一篇刚被《Nature》新闻专栏报道的研究报告，原题叫《Science at the Frontier: How Scientists Use ChatGPT》。

<!-- lang:en -->

Last Wednesday, a friend recommended a research report that had just been covered by Nature's news section, originally titled "Science at the Frontier: How Scientists Use ChatGPT."

<!-- /bilingual:section -->

![《Science at the Frontier: How Scientists Use ChatGPT》研究报告封面 / Cover of the report Science at the Frontier](/halo-notes/articles/assets/x-2130505760669053070/img1.png)

<!-- bilingual:section -->

<!-- lang:zh -->

拿到这篇论文的时候，我非常兴奋。我一直非常好奇，全球最一线的科学家们平时到底是怎么使用ChatGPT的？有没有值得我学习的地方？我的使用方法是否落后？

这篇论文我断断续续看了3天，没舍得发出来，担心自己写的不好，浪费了这个题目。

今天，在北京一个大雪纷飞的周末，再次阅读，并基于这篇论文写下这篇分享笔记。

<!-- lang:en -->

When I got my hands on this paper, I was thrilled. I had always been curious: how exactly do the world's most frontline scientists use ChatGPT in their daily work? Is there anything worth learning from them? Has my own way of using it fallen behind?

I read this paper on and off for three days, reluctant to publish anything about it, worried that I wouldn't write well enough and would waste such a great topic.

Today, on a snowy weekend in Beijing, I read it again and wrote this sharing note based on the paper.

<!-- /bilingual:section -->

![论文报告内页 / Inside page of the research report](/halo-notes/articles/assets/x-2130505760669053070/img2.jpg)

## 01｜读、写、算、编占走85% 而且科学家都在混用不同模型 / 01 | Reading, Writing, Analysis, and Coding Take Up 85% — and Scientists Are Mixing Different Models

<!-- bilingual:section -->

<!-- lang:zh -->

把这58万条真实科研消息摊开来看，科学家的使用场景非常集中。85%的科研消息落在阅读、写作、科学分析和写代码这四个环节里，仅阅读和写作两项就占走一半以上；而行政管理、同行评审和数据收集加起来还不到6%。

<!-- lang:en -->

Spreading out these 580,000 real research-related messages, scientists' usage scenarios are highly concentrated. 85% of research messages fall into four categories: reading, writing, scientific analysis, and coding — with reading and writing alone accounting for more than half. Meanwhile, administrative management, peer review, and data collection combined make up less than 6%.

<!-- /bilingual:section -->

![图3：跨科研工作流的AI使用占比（左）与科学家渗透率（右） / Fig. 3: AI use share across research workflows (left) and scientist penetration (right)](/halo-notes/articles/assets/x-2130505760669053070/img3.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

图3：跨科研工作流的AI使用占比（左）与科学家渗透率（右）。图源：Liao et al., 2026

再往下拆到40项具体科研任务，排在单项第一的是“解释科学概念”，占18.8%，近九成科学家都在用，排在后面的才是起草论文手稿（13.9%）、检索学术信息（5.3%）和实现科研软件（4.7%）。哪怕是高校教授和博士后，也在高频把AI当成跨学科的学习助手，用来降低进入陌生领域的门槛。

<!-- lang:en -->

Figure 3: The share of AI usage across research workflows (left) and scientist penetration rates (right). Source: Liao et al., 2026

Breaking it down further into 40 specific research tasks, the top single task is "explaining scientific concepts," accounting for 18.8%, used by nearly 90% of scientists. Following behind are drafting paper manuscripts (13.9%), retrieving academic information (5.3%), and implementing research software (4.7%). Even university professors and postdocs frequently use AI as a cross-disciplinary learning assistant to lower the barrier to entering unfamiliar fields.

<!-- /bilingual:section -->

![表3：按平均消息占比排名的前十项科研任务 / Table 3: Top ten research tasks ranked by average message share](/halo-notes/articles/assets/x-2130505760669053070/img4.png)

<!-- bilingual:section -->

<!-- lang:zh -->

表3：按平均消息占比排名的前十项科研任务。图源：Liao et al., 2026

报告里还有一个让我很感兴趣的对比。作者专门拿自家数据和Anthropic同月发布的Claude科研报告做了正面比较，发现在ChatGPT上，“阅读与知识获取”占27.7%，而在Claude上只有7.6%（Claude Code仅3.7%）；反过来，Claude在数据分析上的占比高得多。这说明全球一线学者早就不是只押一个工具了。这一点跟我自己平时的感受完全对得上，之前我在科研AI助手哪家强？Claude Code、YILA、Codex、WorkBuddy、Grok Bot万字测评里实测过五款主力Agent，没有哪一个模型能通吃所有科研环节，大家都在按具体场景给不同AI分工。

不同年龄和职业阶段的人，拿AI干的活也不一样。数学家把三分之一的科研消息花在了科学分析上；18到29岁的年轻学者每天发消息更多（中位数7.1条，40岁以上为4.6条），写代码的比例也几乎是资深学者的两倍（17.9%对9.8%）。而翻看附录数据会发现，“撰写基金申请陈述”在18到29岁只占1.6%，到了30到39岁和40岁以上直接升到6.2%和6.1%，刚好对应博士后、青年教师和教授们最头疼的报基金阶段。【全球科研人员都要申请项目啊！！！】

<!-- lang:en -->

Table 3: The top ten research tasks ranked by average message share. Source: Liao et al., 2026

There's another comparison in the report that fascinated me. The authors deliberately benchmarked their own data against the Claude research report released by Anthropic in the same month, and found that on ChatGPT, "reading and knowledge acquisition" accounts for 27.7%, while on Claude it's only 7.6% (Claude Code just 3.7%). Conversely, Claude's share in data analysis is much higher. This shows that frontline scholars worldwide long stopped betting on a single tool. This matches my own experience perfectly — in my earlier piece "Which research AI assistant is best? A 10,000-word review of Claude Code, YILA, Codex, WorkBuddy, and Grok Bot," I hands-on tested five major agents, and no single model can handle every part of research; everyone is assigning different AIs to different tasks based on specific scenarios.

People of different ages and career stages use AI for different things. Mathematicians spend a third of their research messages on scientific analysis. Young scholars aged 18 to 29 send more messages per day (median 7.1, versus 4.6 for those over 40), and their share of coding is nearly double that of senior scholars (17.9% versus 9.8%). Looking at the appendix data, "writing grant application statements" accounts for only 1.6% among those aged 18 to 29, but jumps to 6.2% and 6.1% for the 30–39 and 40+ groups — corresponding exactly to the grant-application stage that postdocs, young faculty, and professors find most painful. [Researchers all over the world have to apply for grants!!!]

<!-- /bilingual:section -->

![图4B：不同年龄段科学家在各科研工作流上的AI使用占比 / Fig. 4B: AI use share across workflows by age group](/halo-notes/articles/assets/x-2130505760669053070/img5.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

图4B：不同年龄段科学家在各科研工作流上的AI使用占比。图源：Liao et al., 2026

看到科学分析和写代码合计占了三成消息量，后面问卷还显示科研软件与代码开发是所有环节里提效最高的（平均2.83倍），我自己特别有感触。之前我也聊过，我在学校一直教Python和数据可视化分析这门课，以前人文社科的同学为了写课程报告、做实证论文，不得不花一整个学期背Python语法、学R语言、记SPSS的一堆操作，过程非常吃力。现在看下来，全球一线科学家也都在大规模把这数据分析工作交给AI。

对人文社科的同学来说，现在真的没有必要再把大量时间花在学Python、R、SPSS这些软件操作上了。把工具执行的活儿交给Agent去完成，把精力留给理解研究设计、看懂统计逻辑和提出好问题，效率会高得多。

<!-- lang:en -->

Figure 4B: The share of AI usage across research workflows among scientists of different age groups. Source: Liao et al., 2026

Seeing that scientific analysis and coding together account for 30% of message volume — and that the follow-up survey shows research software and code development delivers the highest efficiency gain of all categories (2.83x on average) — really resonated with me. As I've mentioned before, I teach a course on Python and data visualization analysis at my university. In the past, students in the humanities and social sciences had to spend an entire semester memorizing Python syntax, learning R, and remembering a pile of SPSS operations just to write course reports and empirical papers — an extremely painful process. Now it's clear that frontline scientists worldwide are also handing data analysis work over to AI at scale.

For students in the humanities and social sciences, there's really no need anymore to spend large amounts of time learning software operations like Python, R, and SPSS. Leave the tool-execution work to agents, and save your energy for understanding research design, grasping statistical logic, and asking good questions — you'll be far more efficient.

<!-- /bilingual:section -->

## 02｜同样拿到免费顶级额度 科学家内部也拉开了“使用鸿沟” / Same Free Top-Tier Access, Yet a Wide "Usage Divide" Opened Up Among Scientists

<!-- bilingual:section -->

<!-- lang:zh -->

论文开头有一张图很容易被略过，但我觉得它揭示了一个特别真实的现状。这1,819名科学家全都是主动申请免费高级额度的高校教授和博士后，按理说都是愿意拥抱AI的一群人，可他们内部的使用强度却极不均匀。

<!-- lang:en -->

At the very beginning of the paper there is a figure that is easy to skip over, but I think it reveals something very real about the current situation. All 1,819 scientists are university professors and postdocs who proactively applied for free premium access — in theory, a group willing to embrace AI. Yet the intensity of usage within this group is extremely uneven.

<!-- /bilingual:section -->

![图1：科研AI使用的集中度（左）与每日使用强度分布（右） / Fig. 1: Concentration of research AI use (left) and daily usage intensity (right)](/halo-notes/articles/assets/x-2130505760669053070/img6.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

图1：科研AI使用的集中度（左）与每日使用强度分布（右）。图源：Liao et al., 2026

看图1，最活跃的前10%科学家贡献了42%的全部科研消息。按单日来看，中位数科学家每天只发2条科研消息，后25%的人当天干脆是0条，而排在头部（97.5百分位）的重度使用者，每天能发出61条科研消息。

作者在文里顺势抛了一个很犀利的问题：这种巨大差距，究竟是因为不同学科能用到AI的地方不一样，还是因为很多低频使用者压根不知道AI还能帮自己干什么？如果低频使用者把AI用起来，整个科学界的产出还能再往前推多少？

我在学校带项目组、给同行老师做AI培训时，对这种“使用鸿沟”体会非常深。之前写斯坦福教授：我要用AI做一切研究时我也提到过，很多人嘴上说“AI不好用”，其实背后往往卡在两个地方，要么用的压根不是目前最好的模型，要么还停留在把AI当搜索引擎问两句，从来没真正把它嵌进自己查文献、洗数据、做PPT和写本子的日常流程里。同一个工具摆在桌面上，每天只问2句的人和每天深度协作60轮的人，在效率上的差距非常大。

<!-- lang:en -->

Figure 1: The concentration of scientific AI usage (left) and the distribution of daily usage intensity (right). Source: Liao et al., 2026

Look at Figure 1: the most active top 10% of scientists contributed 42% of all research-related messages. On a single-day basis, the median scientist sent only 2 research messages per day, the bottom 25% sent 0 on that day, while heavy users at the top (97.5th percentile) sent as many as 61 research messages per day.

The authors then pose a sharp question: does this huge gap exist because different disciplines have different opportunities to use AI, or because many low-frequency users simply don't know what AI can still help them with? If low-frequency users actually put AI to work, how much further could the output of the entire scientific community be pushed?

Having led project teams at my university and trained fellow teachers on AI, I feel this "usage divide" very deeply. In my earlier piece "Stanford Professor: I Want to Use AI for All My Research," I also mentioned that many people say "AI isn't useful," but behind that claim there are usually two sticking points: either they're simply not using the best models currently available, or they're still treating AI as a search engine for a quick question or two, never truly embedding it into their daily workflows of literature review, data cleaning, slide-making, and grant writing. With the same tool sitting on the table, the gap in efficiency between someone who asks 2 questions a day and someone who collaborates deeply across 60 rounds is enormous.

<!-- /bilingual:section -->

## 03｜近七成科学家在用AI选题 但论文敲响了两个“选题收窄”警钟 / Nearly 70% of Scientists Use AI to Choose Topics, but the Paper Sounds Two Alarms About "Topic Narrowing"

<!-- bilingual:section -->

<!-- lang:zh -->

“构思与假设生成”只占消息总量的5.3%，但使用面很广，67.6%的科学家都在用，其中42.7%平均每周发送超过两条构思消息。高频使用AI构思的科学家，大多是在多轮对话里把AI当成讨论伙伴，而不是问完一句就结束。

研究团队把选题构思拆成了前期的“想法探索”和后期的“问题发展”，两阶段的分工非常鲜明。前期找文献空白、做头脑风暴时，七八成消息是直接让AI提出候选方向；到了后期生成假设、细化研究问题和模型时，科学家就会拿回主导权，大多由自己提供初步想法，再让AI帮忙完善和重构。

<!-- lang:en -->

"Ideation and hypothesis generation" accounts for only 5.3% of total messages, but it is widely used — 67.6% of scientists use it, and of those, 42.7% send more than two ideation messages per week on average. Scientists who use AI for ideation at high frequency mostly treat AI as a discussion partner in multi-turn conversations, rather than ending after a single question.

The research team divided topic ideation into an early stage of "idea exploration" and a later stage of "problem development," and the division of labor between the two stages is strikingly clear. In the early stage — finding gaps in the literature and brainstorming — 70–80% of messages directly asked AI to propose candidate directions. In the later stage — generating hypotheses and refining research questions and models — scientists took back the initiative, mostly providing their own initial ideas and then asking AI to help refine and restructure them.

<!-- /bilingual:section -->

![图7：构思与假设生成各任务中AI被要求承担的角色分布 / Fig. 7: Roles assigned to AI across ideation and hypothesis-generation tasks](/halo-notes/articles/assets/x-2130505760669053070/img7.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

图7：构思与假设生成各任务中AI被要求承担的角色分布。图源：Liao et al., 2026

这里先要提一下论文专门指出的两个风险。第一个风险是“撞题”。如果前期找方向主要靠AI拟定，后期细化近一半也听AI修改，AI就会在很大程度上决定科学家能看到哪些选题。论文引用了2026年发表在《Nature》上的一项实证研究提醒，AI工具虽然扩大了科学家个人的产出影响力，但如果大家都去问同一个模型“这个领域还有什么空白”，整个学界的研究焦点可能会变窄，大家越来越容易扎堆撞题。

第二个风险藏在学科对比里，很少有人注意到。生物学和地球与行星科学用AI做“数据收集”的比例是其他学科的好几倍（2.5%对0.2%到1.0%），因为这两个领域有庞大的公共共享库（如测序数据库和卫星遥感档案）。作者提醒，AI降低了挖掘现成公共数据的技术门槛，虽然让这类研究变高效了，但也可能把科学家的注意力从“需要辛苦采集一手新数据”的重要问题上吸走，从另一个角度收窄了研究视野。

这一点我非常认同，之前我在Nature：如何找到顶刊级的论文选题里也反复强调过。用AI辅助选题，千万不要空手去问AI，不要让它从零帮你生选题。比较稳妥的做法，是先要做文献调研！

因此，如果你使用的是通用Agent，例如Codex。请务必接入论文搜索的API或者MCP，在讨论的论文搜索的基础上进行选题。或者是使用已经接入论文库的YILA，但是也必须让Agent先搜索论文。

除了论文的选题，项目申报的选题也是一个逻辑。我在过往的项目申报里，我个人的习惯是，我申报任何新的项目，我一定会先看看当年已经中标的选题。去感受一下整个命题的方式。然后在这些题目的基础上和AI进行讨论。以国自然申报为例，我会先问 Agent 「2026 年和**相关的国自然立项课题有哪些？」

<!-- lang:en -->

Figure 7: The distribution of roles AI was asked to play across ideation and hypothesis generation tasks. Source: Liao et al., 2026

Here I first need to mention two risks the paper specifically points out. The first risk is "topic collision." If finding directions in the early stage mainly relies on AI's proposals, and nearly half of the later-stage refinement also follows AI's revisions, then AI will, to a large extent, determine which topics scientists get to see. The paper cites an empirical study published in Nature in 2026 as a warning: although AI tools amplify the output and impact of individual scientists, if everyone asks the same model "what gaps remain in this field," the research focus of the entire academic community may narrow, and people will increasingly crowd into colliding topics.

The second risk hides in the cross-discipline comparison, and few people have noticed it. Biology and earth & planetary sciences use AI for "data collection" at rates several times higher than other disciplines (2.5% versus 0.2% to 1.0%), because these two fields have massive public shared repositories (such as sequencing databases and satellite remote-sensing archives). The authors warn that while AI lowers the technical barrier to mining ready-made public data — making this kind of research more efficient — it may also pull scientists' attention away from important questions that "require painstaking collection of new first-hand data," narrowing the research horizon from another angle.

I strongly agree with this point, and I have repeatedly emphasized it in my earlier piece "Nature: How to Find a Top-Journal-Level Paper Topic." When using AI to assist with topic selection, never go to AI empty-handed — don't let it generate topics for you from scratch. The safer approach is to do a literature review first!

Therefore, if you are using a general-purpose agent such as Codex, be sure to connect a paper-search API or MCP, and select topics on the basis of searching and discussing the literature. Or use YILA, which is already connected to a paper database — but even then, you must have the agent search papers first.

Beyond paper topics, the same logic applies to choosing topics for grant applications. In my past grant applications, my personal habit has been this: whenever I apply for any new project, I always first look at the topics that were funded that year, to get a feel for how the questions are framed. Then I discuss with AI on the basis of those topics. Taking NSFC applications as an example, I would first ask the agent: "What NSFC-funded projects related to ** were approved in 2026?"

<!-- /bilingual:section -->

## 04｜31.8%的请求需要人工纠偏 科研绘图介入率排第一 / 04 | 31.8% of Requests Require Human Correction — Scientific Plotting Tops the Intervention Rate

<!-- bilingual:section -->

<!-- lang:zh -->

把科研任务交给AI执行之后，科学家就能省心不管了吗？论文专门算了一个“科学家参与度”指标，统计发出初始科研请求后，7天内紧接着追问澄清、核查或要求修改的比例。

<!-- lang:en -->

Once a research task is handed to AI, can scientists just sit back and relax? The paper specifically computes a "scientist engagement" metric: the proportion of initial research requests that are followed up within 7 days by clarifying questions, verification, or revision requests.

<!-- /bilingual:section -->

![图9：跨科研工作流的科学家参与度（左）与澄清、核查、修改构成（右） / Fig. 9: Scientist engagement across workflows and composition of follow-ups](/halo-notes/articles/assets/x-2130505760669053070/img9.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

图9：跨科研工作流的科学家参与度（左）与澄清、核查、修改构成（右）。图源：Liao et al., 2026

<!-- lang:en -->

Figure 9: Scientist engagement across research workflows (left) and the composition of clarification, verification, and revision (right). Source: Liao et al., 2026

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

跨全部工作流算下来，平均有31.8%的请求之后，科学家会再次介入纠偏。而且人工盯得最紧的，正是写作、科学分析和代码开发这几个AI最常用的环节。写作的后续追问七成以上都在让AI重写修改；科学分析则有一半以上在追问解释和核查对错，哪怕数学证明跑通了，人还是得搞懂核心直觉、把它连回既有理论。

<!-- lang:en -->

Across all workflows, scientists re-engage to correct course after an average of 31.8% of requests. And the areas watched most closely are precisely the ones AI is used for most: writing, scientific analysis, and code development. Over 70% of follow-ups in writing ask the AI to rewrite or revise; in scientific analysis, more than half are requests for explanation or fact-checking — even when a mathematical proof checks out, researchers still need to grasp the core intuition and connect it back to existing theory.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

在同一项任务内部，论文把“需要高级或前沿专业知识”的请求和“基础级”请求做了对比，32项可比任务里有28项都是任务越专业、越前沿，科学家追问纠偏的比例越高，平均高出6.5个百分点。专业积累没有因为AI变廉价，你越懂行，越能一眼看出AI输出里的问题。

<!-- lang:en -->

Within the same task, the paper compares requests "requiring advanced or frontier expertise" with "basic-level" requests: in 28 of the 32 comparable tasks, the more specialized and frontier the task, the higher the rate of scientist follow-up and correction — by 6.5 percentage points on average. Expertise has not been cheapened by AI; the more you know, the faster you can spot the problems in AI output.

<!-- /bilingual:section -->

![图10：按所需专业度（左）与预期耗时（右）拆分的科学家参与度分布 / Fig. 10: Scientist engagement by required expertise (left) and expected duration (right)](/halo-notes/articles/assets/x-2130505760669053070/img10.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

图10：按所需专业度（左）与预期耗时（右）拆分的科学家参与度分布。图源：Liao et al., 2026

<!-- lang:en -->

Figure 10: Distribution of scientist engagement broken down by required expertise level (left) and expected time investment (right). Source: Liao et al., 2026

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

翻论文附录表A5时，有一个数字让我停了下来。在全部40项具体科研任务里，人工介入率排在第一的是“数据与结果可视化”（41.1%），写作环节里的“制作科研图表”也高达37.0%，有55.4%的科学家都在用。这说明在科研绘图这件事上，很多一线科学家其实也非常受困，花了大量时间和AI反复交互。

<!-- lang:en -->

While flipping through Table A5 in the appendix, one number stopped me. Among all 40 specific research tasks, the highest human intervention rate belongs to "data and results visualization" (41.1%), and "creating scientific figures" within the writing workflow also reaches 37.0%, used by 55.4% of scientists. This shows that when it comes to scientific plotting, many frontline researchers are genuinely struggling, spending a great deal of time in repeated back-and-forth with AI.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

科研绘图这块我之前也给大家分享过ChatGPT Images 2.6 做科研绘图：7 种玩法，提示词直接抄。想用AI做出更好的科研图，我的核心策略就两条。第一，先找到合适的顶刊参考图喂给AI，让它照着成熟的视觉结构去画；第二，把AI生成的图导出成PPT进行二次编辑，自己微调文字和细节。【建议导出到PPT进行二次编辑。比抽卡要效率高很多！】

<!-- lang:en -->

I've previously shared with you a piece on using ChatGPT Images 2.6 for scientific plotting: 7 approaches with ready-to-copy prompts. If you want AI to produce better scientific figures, my core strategy comes down to two points. First, find suitable reference figures from top journals to feed the AI, so it can follow mature visual structures; second, export the AI-generated figures into PowerPoint for secondary editing, fine-tuning the text and details yourself. [I recommend exporting to PPT for secondary editing — it's far more efficient than rolling the dice on regenerations!]

<!-- /bilingual:section -->

![科研绘图二次编辑示例 / Example of secondary editing for scientific figures](/halo-notes/articles/assets/x-2130505760669053070/img11.jpg)

## 05｜“全自动科研”仅占0.4% 不同学科的提速体感撕裂很大 / 05 | "Fully Automated Research" Accounts for Only 0.4% — The Speed-up Feels Very Different Across Disciplines

<!-- bilingual:section -->

<!-- lang:zh -->

这两年社交媒体上经常能看到各种声音，动不动就说“某某实验室已经实现科研完全自动化了”，让不少老师和同学感到很焦虑。但在这份58万条对话的真实数据里，情况完全不同。

<!-- lang:en -->

In the past couple of years, social media has been full of voices claiming that "some lab has already achieved fully automated research," leaving many professors and students anxious. But in the real data of these 580,000 conversations, the picture is entirely different.

<!-- /bilingual:section -->

![图12：端到端自主研究的科学家使用率（左）与科研消息占比（右） / Fig. 12: End-to-end autonomous research adoption (left) and message share (right)](/halo-notes/articles/assets/x-2130505760669053070/img12.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

图12：端到端自主研究的科学家使用率（左）与科研消息占比（右）。图源：Liao et al., 2026

<!-- lang:en -->

Figure 12: Scientist adoption rate of end-to-end autonomous research (left) and its share of research messages (right). Source: Liao et al., 2026

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

“端到端自主研究”（让AI智能体自主串联文献检索、假设生成、实验分析与写作）虽然有15.3%的科学家出于好奇试过，但它只占全部科研消息的0.4%，周留存率在所有工作流里最低。问卷里也只有2.2%的科学家认为加速发现要靠“全流程自动研究”。单步科研任务里就有31.8%需要人工纠偏，完整研究包含大量步骤，完全自动化只会让没人拦住的错误不断累积。

<!-- lang:en -->

"End-to-end autonomous research" — letting an AI agent independently chain together literature retrieval, hypothesis generation, experimental analysis, and writing — has been tried out of curiosity by 15.3% of scientists, yet it accounts for only 0.4% of all research messages, with the lowest weekly retention of any workflow. In the survey, only 2.2% of scientists believed accelerating discovery depends on "full-pipeline automated research." If 31.8% of single-step research tasks already require human correction, a complete study involves countless steps, and full automation would only let uncaught errors compound.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

从我自己平时使用各种AI工具的体验来看，真实科研环境里绝大多数关键环节都离不开人的判断和干预，离真正端到端自主完成还有很大的距离。我个人非常讨厌自媒体为了吹捧某个大模型的能力，鼓吹已经能很好的实现端到端自主研究。

<!-- lang:en -->

From my own day-to-day experience with various AI tools, the vast majority of critical steps in a real research environment cannot do without human judgment and intervention — true end-to-end autonomy is still a long way off. I personally detest how self-media outlets, in order to hype up some large model's capabilities, claim that end-to-end autonomous research is already well within reach.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

尽管如此，科学家对AI的整体预期依然非常乐观。在251份有效问卷里，97.6%的科学家预计AI会加快本领域的科学发现，72.0%认为原本需要10年的重要发现至少能提前3年，近一半把加速归因于更快的单任务完成；而且在8个工作流里，AI使用时间占比和自报生产力倍数高度正相关（相关系数0.96）。

<!-- lang:en -->

Even so, scientists' overall expectations for AI remain very optimistic. Of the 251 valid survey responses, 97.6% of scientists expect AI to accelerate scientific discovery in their field, 72.0% believe major discoveries that would have taken 10 years can be brought forward by at least 3 years, and nearly half attribute the acceleration to faster completion of individual tasks; moreover, across the 8 workflows, the share of time spent using AI is highly positively correlated with self-reported productivity multipliers (correlation coefficient 0.96).

<!-- /bilingual:section -->

![图15：各科研工作流主动使用AI时间占比与自报生产力倍数（r=0.96） / Fig. 15: Active AI use time share vs self-reported productivity multiplier (r=0.96)](/halo-notes/articles/assets/x-2130505760669053070/img13.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

图15：各科研工作流主动使用AI时间占比与自报生产力倍数（r=0.96）。图源：Liao et al., 2026

<!-- lang:en -->

Figure 15: Share of active AI-use time versus self-reported productivity multiplier across research workflows (r=0.96). Source: Liao et al., 2026

<!-- /bilingual:section -->

![图13：AI加速科学发现的总体预期（上）与各学科差异（下） / Fig. 13: Overall expectations of AI-accelerated discovery (top) and disciplinary differences (bottom)](/halo-notes/articles/assets/x-2130505760669053070/img14.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

图13：AI加速科学发现的总体预期（上）与各学科差异（下）。图源：Liao et al., 2026

<!-- lang:en -->

Figure 13: Overall expectations for AI-accelerated scientific discovery (top) and differences across disciplines (bottom). Source: Liao et al., 2026

<!-- /bilingual:section -->

![图16：科学家自报的当前主要科研制约因素 / Fig. 16: Self-reported main constraints on scientific research](/halo-notes/articles/assets/x-2130505760669053070/img15.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

但把预期按学科拆开看（图13），撕裂感非常明显。同样是问“原本10年的重要发现能否缩短到3年以内”，数学与统计学有31.0%的人认为可以，计算机科学也有28.3%，可到了需要进实验室做湿实验、跑材料表征的工程与材料科学，这个比例骤降到了9.8%。纯理论、代码类学科与实体实验学科，在AI时代的提速根本不是同一个节奏。

<!-- lang:en -->

But when expectations are broken down by discipline (Figure 13), the divide is stark. Asked the same question — "can a major discovery that would have taken 10 years be compressed to under 3?" — 31.0% in mathematics and statistics said yes, and computer science was close behind at 28.3%; yet in engineering and materials science, where researchers must run wet-lab experiments and materials characterization, the figure plummets to 9.8%. Purely theoretical, code-based disciplines and physical experimental disciplines are simply not accelerating at the same pace in the AI era.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

图16：科学家自报的当前主要科研制约因素。图源：Liao et al., 2026

<!-- lang:en -->

Figure 16: Scientists' self-reported current primary research constraints. Source: Liao et al., 2026

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

读完这份76页的报告，最大的感受是更加不焦虑的。

<!-- lang:en -->

After reading this 76-page report, my biggest takeaway is feeling less anxious.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

第一，从全球范围的调查来看，学术界AI的使用方法是非常相似的。主要就是文献搜索、写作、数据分析、科研绘图。没有看到什么「高级」用法。

<!-- lang:en -->

First, judging from this global survey, academics use AI in remarkably similar ways: mainly literature search, writing, data analysis, and scientific plotting. There is no sign of any "advanced" usage.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

第二，神秘的“全自动科研”并没有在科学界使用起来。或者说效果和预期有很大差异。科研全流程仍然需要「人」的介入和把控。

<!-- lang:en -->

Second, the mythical "fully automated research" has not actually taken hold in the scientific community — or rather, its results fall far short of expectations. The full research pipeline still requires human involvement and oversight.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

第三，数据分析在科研人员中的应用非常高。这更加印证了我前期的想法。学生应该学会如何用Agent进行数据分析，而不是继续学习Python、R语言。这些只是工具，不是目的。

<!-- lang:en -->

Third, data analysis sees very high adoption among researchers, which further confirms my earlier view: students should learn how to use agents for data analysis rather than continuing to learn Python or R. Those are just tools, not the goal.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

第四，AI直接选题非常不靠谱。不能和AI空对空的讨论。建议让AI在检索论文或者项目清单的基础上进行选题。

<!-- lang:en -->

Fourth, having AI directly propose research topics is very unreliable — you can't discuss with AI in a vacuum. I recommend letting AI select topics on the basis of retrieved papers or project lists.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

第五，全球科研人员使用ChatGPT用于写作的比例非常高。这是一个趋势。如果把在学术写作中使用了AI看做「学术不端」，是在阻碍技术的进步。大家应该关注如何更好的使用AI。

<!-- lang:en -->

Fifth, a very high proportion of researchers worldwide use ChatGPT for writing — this is a trend. If using AI in academic writing is treated as "academic misconduct," that only obstructs technological progress. We should focus on how to use AI better.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

第六，AI应该成为每个科研人员的标配，就像电脑一样。

<!-- lang:en -->

Sixth, AI should become standard equipment for every researcher, just like a computer.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

特别说明：

<!-- lang:en -->

Special note:

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

本篇文章由我和Antigravity的Gemini 4 Neon、YILA以及Gemini网页版共同完成。我负责口诉了整个论文的阅读感受,Gemini 4 Neon帮我整理了所有的文字。在阅读过程中使用了 YILA 的 Chat with PDF功能，完成了文献的阅读。为了保证案例的准确性，在成稿后使用了 Gemini 网页版进行了补充调研。

<!-- lang:en -->

This article was completed jointly by me, Antigravity's Gemini 4 Neon, YILA, and the Gemini web version. I dictated my reading impressions of the entire paper, and Gemini 4 Neon helped me organize all the text. During reading, I used YILA's Chat with PDF feature to work through the literature. To ensure the accuracy of the examples, I used the Gemini web version for supplementary research after the draft was completed.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

参考资料：
Liao, C., Shan, C., & Chatterji, A. (2026). Science at the Frontier: How Scientists Use ChatGPT. OpenAI.
Wild, S. (2026). What 580,000 ChatGPT messages reveal about how scientists use AI. Nature News, doi:10.1038/d41586-026-03898-z.

<!-- lang:en -->

References:
Liao, C., Shan, C., & Chatterji, A. (2026). Science at the Frontier: How Scientists Use ChatGPT. OpenAI.
Wild, S. (2026). What 580,000 ChatGPT messages reveal about how scientists use AI. Nature News, doi:10.1038/d41586-026-03898-z.

<!-- /bilingual:section -->
