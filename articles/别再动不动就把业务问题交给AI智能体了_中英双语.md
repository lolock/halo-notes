# 别再动不动就把业务问题交给 AI 智能体了 / Stop Turning Every Business Problem Into an AI Agent

- 原始链接：https://x.com/jorgevayron/status/2130377153321505101
- 作者：Jorge Vayron（@jorgevayron）
- 发布时间：2026-12-08
- X Article：有

---

![别再动不动就把业务问题交给 AI 智能体了 / The Automation Decision Framework 封面](/halo-notes/articles/assets/bie-ba-yewu-wenti-dou-jiaogei-ai-agent/cover.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

我如何判断该构建一个 AI 智能体、一个自动化流程、一个技能、传统软件，还是干脆把活儿留给人来做。

如果你的智能体每次都执行同样的五个步骤、做出同样的决策，那你到底为什么要构建智能体？

你花更多的钱，维护的却是一个本应只是简单自动化流程的东西的更不可预测的版本。

作为 AI 运营者，我希望你培养一种判断力：知道什么时候不需要 AI。

在上一期中，我分享了如何在企业内部识别 AI 机会并排出优先级。

今天我们要聊的是我如何决定该构建什么。

我们将继续使用虚构的律师事务所 Morgan & Associates 作为案例。

<!-- lang:en -->

How I decide when to build an AI agent, an automation, a skill, traditional software or leave the work to a human.

If your agent executes the same five steps and makes the same decisions every time, why the hell did you build an agent?

You're paying more to maintain a less predictable version of what should've been a simple automation.

Something I want you to develop as an AI operator is the judgment to know when you don't need AI.

In the last episode, I shared how I identify and prioritize AI opportunities inside a business.

Today we're getting into how I decide what to build.

We'll continue working with our fictional law firm, Morgan & Associates.

<!-- /bilingual:section -->

---

## 1. 不是什么都配得上 AI 智能体 / Not everything deserves an AI agent

<!-- bilingual:section -->

<!-- lang:zh -->

我认为人们有一个根本性的误区：围绕整个业务流程来构建智能体。

我更倾向于先拆解流程，弄清楚每个单独的任务需要什么，然后再决定构建什么。

每次引入一个新的 AI 调用，我就引入了成本、延迟和不确定性。而我构建的每一个智能体，都是又一个需要我来维护的系统。

所以，要构建一个智能体，最好有个充分的理由。

<!-- lang:en -->

Something I think people get fundamentally wrong is building agents around entire business processes.

I prefer to break down the process and understand what each individual task requires before deciding what to build.

Every time I introduce another AI call, I introduce cost, latency and uncertainty. And every agent I build is another system I need to maintain.

So there better be a good reason for building one.

<!-- /bilingual:section -->

![任务类型与首选方案对照表：可预测执行→传统自动化，计算与结构化逻辑→传统软件，非结构化信息→AI 辅助工作流，动态规划执行→AI 智能体，专业判断→人类主导流程 / Task vs Preferred Solution table: Traditional automation, Traditional software, AI-assisted workflow, AI agent, Human-led process](/halo-notes/articles/assets/bie-ba-yewu-wenti-dou-jiaogei-ai-agent/img1.jpg)


![决策流程图：从 BUSINESS PROBLEM 到 TASK ANALYSIS，分流至 AUTOMATION / SOFTWARE / AI WORKFLOW / AI AGENT / HUMAN JUDGMENT 五条路径，最终汇向 BUSINESS OUTCOME / Flowchart: Business Problem → Task Analysis branches into Automation, Software, AI Workflow, AI Agent, Human Judgment → Business Outcome](/halo-notes/articles/assets/bie-ba-yewu-wenti-dou-jiaogei-ai-agent/img2.jpg)


---

## 2. 执行 vs. 智能 / Execution vs. intelligence

<!-- bilingual:section -->

<!-- lang:zh -->

假设我们的律师事务所想要自动化预约提醒。

以下是需要实现的功能：

- 在预约前 24 小时发送一次提醒。
- 在预约前两小时再发送一次。
- 如果预约被取消，就停止发送提醒。

我已经清楚知道在每种条件下需要发生什么。我没有任何理由引入 AI。

现在假设一位客户发来这样一封邮件。

"工作上临时有事。这周晚些时候还有空档吗？"

在这里，我需要一个模型来理解客户在询问什么，并提取出相关信息。

一旦模型解读了邮件，流程的其余部分就回到传统自动化。

这是我在构建几乎任何 AI 解决方案时都遵循的一条原则。

用 AI 处理模糊性，用代码处理确定性。

<!-- lang:en -->

Let's say our law firm wants to automate appointment reminders.

Here's what needs to happen.

- Send a reminder 24 hours before the appointment.
- Send another one two hours before.
- Stop sending reminders if the appointment gets canceled.

I already know what needs to happen under every condition. I have no reason to introduce AI.

Now let's say a client sends this email.

"Something came up at work. Is there any availability later this week?"

Here I need a model to understand what the client is asking for and extract the relevant information.

Once the model interprets the email, the rest of the process goes back to traditional automation.

And this is a principle I follow when building pretty much any AI solution.

Use AI for ambiguity. Use code for certainty.

<!-- /bilingual:section -->

![传统自动化示例流程图：CALENDAR EVENT 触发 CHECK APPOINTMENT STATUS，CONFIRMED 则 SEND REMINDER 并 RECORD STATUS，CANCELLED 则 STOP / Traditional automation flowchart: Calendar Event → Check Appointment Status → Confirmed: Send Reminder + Record Status / Cancelled: Stop](/halo-notes/articles/assets/bie-ba-yewu-wenti-dou-jiaogei-ai-agent/img3.jpg)


![AI 辅助工作流示例：INCOMING EMAIL 经 AI INTERPRETATION 拆出 INTENT / DATES / REQUEST，再交 TRADITIONAL AUTOMATION 完成 CHECK AVAILABILITY、OFFER APPROVED SLOTS、CLIENT CONFIRMATION、UPDATE CALENDAR / AI-assisted workflow: Incoming Email → AI Interpretation (Intent/Dates/Request) → Traditional Automation: Check Availability → Offer Approved Slots → Client Confirmation → Update Calendar](/halo-notes/articles/assets/bie-ba-yewu-wenti-dou-jiaogei-ai-agent/img4.jpg)


---

## 3. 自动化光谱 / The automation spectrum

<!-- bilingual:section -->

<!-- lang:zh -->

我思考自动化的方式，是看需要给系统多大的自主权。

一个每天可靠处理一万笔交易的简单自动化，对企业的价值可能超过一个完成 100 项复杂任务的自主智能体。

赋予系统更多自主权，企业能从中获得什么？

如果我没有一个好的答案，我就不会去做。

<!-- lang:en -->

The way I think about automation is in terms of how much autonomy I need to give the system.

A simple automation reliably processing 10,000 transactions a day might be worth more to a business than an autonomous agent completing 100 complex tasks.

What does the business gain from giving the system more autonomy?

If I don't have a good answer, I'm not doing it.

<!-- /bilingual:section -->

---

## 4. 自动化决策树 / The Automation Decision Tree

<!-- bilingual:section -->

<!-- lang:zh -->

我是这样判断每种实现该采用哪种架构的。

我希望你注意第一个问题。

> 这个流程真的需要存在吗？

想想看，有多少企业让员工花时间生成没人阅读的报表，或者遵循没人记得当初为何制定的程序。

既然某项工作本应被彻底取消，为什么还要把它自动化？

还要记住，无论我选择哪种架构，风险评估和审批都是独立的决策。

<!-- lang:en -->

Here's how I decide which architecture makes sense for each implementation.

Something I want you to pay attention to is the first question.

> Does this process even need to exist?

Think about how many businesses spend employee hours generating reports nobody reads or following procedures nobody remembers why they established in the first place.

Why automate something the business should eliminate altogether?

And remember, regardless of which architecture I choose, risk and approval are separate decisions.

<!-- /bilingual:section -->

![](/halo-notes/articles/assets/bie-ba-yewu-wenti-dou-jiaogei-ai-agent/img5.jpg)


---

## 5. 五种实现架构 / The five implementation architectures

### 传统自动化 / Traditional automation / Traditional automation

```text
TRIGGER
   ↓
CONDITION
   ↓
ACTION
   ↓
LOG
```

<!-- bilingual:section -->

<!-- lang:zh -->

我知道是什么触发这个流程、适用哪些规则，以及预期结果是什么。

预约提醒、CRM 更新、发票通知，以及在系统之间同步信息，都属于这一类。

<!-- lang:en -->

I know what triggers the process, what rules apply and what the expected outcome is.

Appointment reminders, CRM updates, invoice notifications and syncing information between systems.

<!-- /bilingual:section -->

---

### 传统软件 / Traditional software

```text
USER INPUT
   ↓
BUSINESS RULES
   ↓
APPLICATION LOGIC
   ↓
DATABASE
   ↓
OUTPUT
```

<!-- bilingual:section -->

<!-- lang:zh -->

在这种情况下，企业需要软件来执行既定的业务逻辑。

账单计算器、仪表板和内部员工门户都是例子。

这里有一个值得理解的区别。

我可以用 Codex 构建一整套软件，而应用程序内部甚至不需要运行任何 AI 模型。

<!-- lang:en -->

Here the business needs software to execute established business logic.

Billing calculators, dashboards and internal employee portals.

And there's a distinction worth understanding here.

I might build an entire piece of software with Codex without having a single AI model running inside the application.

<!-- /bilingual:section -->

---

### AI 辅助工作流 / AI-assisted workflows

<!-- bilingual:section -->

<!-- lang:zh -->

我已经知道事情需要按什么顺序发生，但流程中的某个环节需要模型来解释、提取、分类或生成信息。

我认为，许多企业最有价值的一些 AI 机会就会出现在这里。

模型负责处理需要智能的部分，其余流程则由我用代码控制。

<!-- lang:en -->

I already know the order in which things need to happen, but somewhere in the process I need a model to interpret, extract, classify or generate information.

I think this is where a lot of businesses will find some of their most valuable AI opportunities.

The model handles what requires intelligence. I control the rest of the process with code.

<!-- /bilingual:section -->

![结构化 AI 工作流流程图：Receive information → AI PROCESSING 分 Classification 与 Extraction → Validate structured output → Apply business rules → Human review if required → Execute action / Structured Workflow: AI Processing (Classification/Extraction) → Validate structured output → Apply business rules → Human review if required → Execute action](/halo-notes/articles/assets/bie-ba-yewu-wenti-dou-jiaogei-ai-agent/img6.jpg)


---

### AI 智能体 / AI agents

<!-- bilingual:section -->

<!-- lang:zh -->

当我事先不知道系统需要执行哪些行动才能达成目标时，我就会开始考虑使用智能体。

竞争对手研究、调查营销效果为何下降，或者跨多个系统查找信息，都是很好的例子。

智能体需要知道我们要完成什么、它被允许做什么、有多少可用资源，以及何时停止。

<!-- lang:en -->

I start considering an agent when I don't know in advance which actions the system will need to execute to achieve an objective.

Competitor research, investigating why marketing performance dropped or finding information across multiple systems are good examples.

The agent needs to know what we're trying to accomplish, what it's allowed to do, how many resources it has available and when to stop.

<!-- /bilingual:section -->

![AI 智能体自主循环流程图：OBJECTIVE → RETRIEVE CONTEXT → EVALUATE → SELECT ACTION → CHECK PERMISSIONS AND LIMITS → EXECUTE TOOL → EVALUATE RESULTS，GOAL REACHED 则 FINISH，否则 CONTINUE 回到 EVALUATE / AI agent loop: Objective → Retrieve Context → Evaluate → Select Action → Check Permissions and Limits → Execute Tool → Evaluate Results → Goal Reached: Finish / Continue loop](/halo-notes/articles/assets/bie-ba-yewu-wenti-dou-jiaogei-ai-agent/img7.jpg)


---

### 人类主导的 AI 系统 / Human-led AI systems

<!-- bilingual:section -->

<!-- lang:zh -->

在这种情况下，我用 AI 来改进人们的工作方式，而不把他们的专业判断或责任委托给模型。

在我们的律师事务所，这适用于法律策略、法律意见，以及决定是否代理某位客户。

人类参与并不默认意味着低效。有时，它是开展业务的必要条件。

<!-- lang:en -->

Here I use AI to improve how someone works without delegating their professional judgment or responsibility to a model.

In our law firm, this applies to legal strategy, legal advice and deciding whether to represent a client.

Human involvement isn't an inefficiency by default. Sometimes it's a requirement of doing business.

<!-- /bilingual:section -->

![人类主导、AI 辅助的流程图：HUMAN OBJECTIVE → AI ASSISTANCE 分 RESEARCH / ANALYSIS / DRAFTING → HUMAN VERIFICATION → PROFESSIONAL JUDGMENT → APPROVED ACTION / Human-led process: Human Objective → AI Assistance (Research/Analysis/Drafting) → Human Verification → Professional Judgment → Approved Action](/halo-notes/articles/assets/bie-ba-yewu-wenti-dou-jiaogei-ai-agent/img8.jpg)


---

## 6. 为什么工作流优于智能体 / Why I prefer workflows before agents

<!-- bilingual:section -->

<!-- lang:zh -->

让我们回到律师事务所的客户受理流程，看看构建同一个解决方案的两种方式。

方式 A：一个自主智能体。

我会选择第二种。

我确切知道模型会接收什么信息、我需要模型提供什么、之后需要发生什么，以及如果出了问题该去哪里排查。

更重要的是，事务所已经知道这套程序。

既然事务所在有人提交咨询时已经有明确程序，我为什么还要每次都付钱让模型去推算该怎么做？

<!-- lang:en -->

Let's go back to client intake at our law firm and look at two ways of building the same solution.

Approach A. An autonomous agent.

I'd go with the second.

I know exactly what information the model receives, what I need from the model, what needs to happen afterward and where to look if something goes wrong.

And more importantly, the firm already knows the procedure.

Why am I paying a model to figure out the procedure every time someone submits an inquiry?

<!-- /bilingual:section -->

![律所客户接待混合流程图：CLIENT INQUIRY → VALIDATE DATA ACCESS → AI EXTRACTS INFORMATION → VALIDATE REQUIRED FIELDS，COMPLETE 走 Human review，INCOMPLETE 补全 → APPROVED CRM UPDATE → ATTORNEY AND CONFLICT REVIEW → SCHEDULING AUTOMATION → CONFIRMATION / Client intake flow: AI extracts information, validate required fields, human review, approved CRM update, attorney and conflict review, scheduling automation](/halo-notes/articles/assets/bie-ba-yewu-wenti-dou-jiaogei-ai-agent/img9.jpg)


---

## 7. 先构建技能，再构建智能体 / Build the skill before the agent

<!-- bilingual:section -->

<!-- lang:zh -->

假设一家企业需要 AI 执行五种不同类型的工作。

人们很容易以为我们需要五个智能体。

这样一来，我就有五个需要维护、评估和更新的智能体。

我会先研究哪些能力应该构建成可复用的技能。

同一个文档提取技能，可能同时适用于法务、行政和财务。

我只需构建一次技能。而当我改进这个技能时，每一个获准使用该技能的系统都会受益于这项改进。

在下一期中，我们会更深入地探讨如何构建可复用的业务技能。

<!-- lang:en -->

Let's say a business needs AI to perform five different types of work.

It's easy to assume we need five agents.

Now I have five agents I need to maintain, evaluate and update.

I'd first look at which capabilities I should build as reusable skills.

The same document extraction skill might be useful across legal, administration and finance.

I build the skill once. And when I improve the skill, every approved system using the skill benefits from that improvement.

We'll get deeper into building reusable business skills in the next episode.

<!-- /bilingual:section -->

![组织架构图：BUSINESS 下挂五个专业智能体——Writing Agent、Data Agent、Review Agent、Document Agent、Reporting Agent / Org chart: one Business with five specialist agents — Writing Agent, Data Agent, Review Agent, Document Agent, Reporting Agent](/halo-notes/articles/assets/bie-ba-yewu-wenti-dou-jiaogei-ai-agent/img10.jpg)


![能力分层架构图：BUSINESS SECOND BRAIN → SHARED KNOWLEDGE → BUSINESS SKILLS LIBRARY 分 Writing / Analysis / Review / Extraction / Reporting 五项 Skill → 汇入 APPROVED WORKFLOWS AND AGENTS / Layered architecture: Business Second Brain → Shared Knowledge → Business Skills Library (Writing/Analysis/Review/Extraction/Reporting Skills) → Approved Workflows and Agents](/halo-notes/articles/assets/bie-ba-yewu-wenti-dou-jiaogei-ai-agent/img11.jpg)


![组件职责对照表：Second Brain=企业所知，Skill=如何执行任务，Tool=可用动作，Workflow=动作顺序，Agent=动作选择，Human=判断与问责 / Component vs Responsibility table: Second Brain=what the business knows, Skill=how to perform a task, Tool=what action is available, Workflow=order of actions, Agent=which actions to select, Human=judgment and accountability](/halo-notes/articles/assets/bie-ba-yewu-wenti-dou-jiaogei-ai-agent/img12.png)

---

## 8. 把框架应用到律师事务所 / Applying the framework to our law firm

<!-- bilingual:section -->

<!-- lang:zh -->

还记得我们在第一篇文章做审计时识别出的五个机会吗？

对于计费环节，我会用 AI 来对信息进行分类并识别缺失的文档。而计算本身应该用代码来完成。

法律研究是给智能体一些自主权开始讲得通的地方。智能体在研究过程中的发现决定了下一步要去哪里查找。

律师仍然要核实研究结果。

<!-- lang:en -->

Remember the five opportunities we identified during our audit in article 1?

For billing, I'd use AI to categorize information and identify missing documentation. The calculations themselves belong in code.

Legal research is where giving an agent some autonomy starts making more sense. What the agent discovers during its research determines where to look next.

The attorney still verifies the findings.

<!-- /bilingual:section -->

![业务机会与架构选型对照表：预约排期→传统自动化，客户接待→AI 辅助工作流，账单管理→软件+AI 工作流，文书起草→人类监督的 AI 工作流，法律检索→人类主导+受限智能体辅助 / Opportunity vs Architecture table: Appointment scheduling→Traditional automation, Client intake→AI-assisted workflow, Billing→Software and AI workflow, Document drafting→Human-supervised AI workflow, Legal research→Human-led process with bounded agent assistance](/halo-notes/articles/assets/bie-ba-yewu-wenti-dou-jiaogei-ai-agent/img13.jpg)


---

## 9. 系统该拥有多少自主权 / How much autonomy does a system deserve?

<!-- bilingual:section -->

<!-- lang:zh -->

我会在公司内部建立五个自主权等级。

我的默认做法是：从任务所需的最少自主权开始。

一个智能体能把邮件写得很好，并不意味着我就放心授予它发送这些邮件的权限。

如果我想给一个系统更多的自主权，我需要系统表现的证据、额外的评估以及业务方的批准。

而且有些任务永远不应该越过人工批准这一关。

<!-- lang:en -->

I'd establish five levels of autonomy inside the company.

My default is to start with as little autonomy as the task requires.

The fact an agent writes great emails doesn't mean I'm comfortable giving the agent permission to send those emails.

If I want to give a system more autonomy, I need evidence of how well the system performs, additional evaluations and approval from the business.

And some tasks should never move beyond human approval.

<!-- /bilingual:section -->

![AI 自主权五级量表（LEVEL 00–04）：从 Human execution 到 AI independently coordinates tasks，每级配白色进度条显示 AI 参与度递增 / Five levels of AI autonomy: from Human execution to AI independently coordinates tasks](/halo-notes/articles/assets/bie-ba-yewu-wenti-dou-jiaogei-ai-agent/img14.jpg)


---

## 10. 先设计权限，再构建智能体 / Design permissions before building agents

<!-- bilingual:section -->

<!-- lang:zh -->

在构建我们的客户接洽助手之前，我想确切地知道事务所允许这个系统做什么。

我在模型之外通过代码、访问控制和受限凭证来强制执行这些权限。

在系统提示里告诉你的智能体「永远不要访问机密信息」，这算不上什么安全架构。

<!-- lang:en -->

Before building our intake assistant, I want to know exactly what the firm is comfortable allowing the system to do.

I enforce these permissions outside the model through code, access controls and restricted credentials.

Telling your agent "never access confidential information" in a system prompt isn't a security architecture.

<!-- /bilingual:section -->

![权限对照表（Action / Permission）：列出读流程、提取信息、准备 CRM 记录等为 Allowed，创建 verified CRM record 需 Approval required，访问无关案卷、提供法律意见为 Prohibited / Action-permission table: Allowed, Approval required, Approved workflow only, Prohibited](/halo-notes/articles/assets/bie-ba-yewu-wenti-dou-jiaogei-ai-agent/img15.jpg)


![AI 系统权限校验流程图：PROPOSED ACTION 经 PERMISSION VALIDATION 分为 ALLOWED（Execute and log）、APPROVAL REQUIRED（Human review 后 Approved→Execute 或 Rejected→Stop）、BLOCKED（Reject and log）/ Permission validation flowchart: Allowed / Approval required / Blocked paths](/halo-notes/articles/assets/bie-ba-yewu-wenti-dou-jiaogei-ai-agent/img16.jpg)


---

## 11. 先想清楚失败，再考虑功能 / Think about failure before features

<!-- bilingual:section -->

<!-- lang:zh -->

在构建任何这些系统之前，我想知道的一件事是：当事情出错时，它们会如何表现。

如果模型生成了错误信息怎么办？如果 CRM 宕机了怎么办？如果智能体试图执行同一个操作两次怎么办？

我需要确定系统应该重试多少次、回退方案是什么、何时让人介入，以及如何防止重复操作。

我最不想看到的就是：因为一套 AI 系统宕机，整个部门停摆。

<!-- lang:en -->

Something I want to know before building any of these systems is how they're going to behave when things go wrong.

What happens if the model generates incorrect information? If the CRM goes down? If the agent tries to execute the same action twice?

I need to establish how many times the system should retry, what the fallback is, when to involve a human and how to prevent duplicate actions.

The last thing I want is for an entire department to stop working because an AI system went down.

<!-- /bilingual:section -->

![任务执行失败处理流程图：EXECUTE TASK → VALIDATE RESULT，FAILURE 经 CLASSIFY FAILURE 分为 TEMPORARY ERROR（Limited retry）、INVALID OUTPUT（Repair or human review）、PERMISSION VIOLATION（Block），最终 LOG AND MONITOR / Failure-handling flowchart: classify failure into temporary error, invalid output, permission violation](/halo-notes/articles/assets/bie-ba-yewu-wenti-dou-jiaogei-ai-agent/img17.jpg)


---

## 12. 不必要的智能的经济学 / The economics of unnecessary intelligence

<!-- bilingual:section -->

<!-- lang:zh -->

假设一家企业每月处理一万份文档。

一位开发者构建的智能体每份文档要进行八次模型调用。

另一位开发者构建的传统工作流只需要两次 AI 调用，分别用于理解和提取。

按平均每次调用 0.02 美元计算，数字是这样的。

仅模型费用一项，一年就相差 14,400 美元。

当然，这些都是假设的数字。我会用同一个数据集测试两种架构，比较可靠性、质量和总运营成本。

但如果两者给出的结果相同，我拿什么理由去多花公司这一万四千美元？

糟糕的架构决策会变成经常性的业务开支。

<!-- lang:en -->

Let's say a business processes 10,000 documents a month.

One developer builds an agent making eight model calls per document.

Another builds a traditional workflow with two AI calls for interpretation and extraction.

At an average cost of $0.02 per call, here's how the numbers look.

That's a $14,400 difference a year in model expenses alone.

Obviously, these are hypothetical numbers. I'd test both architectures against the same dataset and compare reliability, quality and total operating costs.

But if both give me the same results, how am I going to justify spending the company's extra $14K?

Bad architectural decisions become recurring business expenses.

<!-- /bilingual:section -->

![成本对比表（Metric / Agent / Hybrid workflow）：每月 10,000 份文档，Agent 每份 8 次调用、年花费 $19,200，Hybrid workflow 每份 2 次调用、年花费 $4,800 / Cost comparison table: Agent vs Hybrid workflow — $19,200 vs $4,800 annual expenses](/halo-notes/articles/assets/bie-ba-yewu-wenti-dou-jiaogei-ai-agent/img18.jpg)


![年度模型开支条形对比图：Agent architecture 为 $19,200（满条），Hybrid workflow 为 $4,800（约四分之一条）/ Annual model expenses bar chart: Agent architecture $19,200 vs Hybrid workflow $4,800](/halo-notes/articles/assets/bie-ba-yewu-wenti-dou-jiaogei-ai-agent/img19.jpg)


---

## 13. AI 赋能企业的架构 / The architecture of an AI-enabled business

<!-- bilingual:section -->

<!-- lang:zh -->

下面是我对公司 AI 基础设施中各项职责的划分方式。

我并不一定要构建六个不同的应用。我是在分离六项职责，而治理贯穿所有这些职责。

我喜欢这种架构的地方在于，我保留了多少可选余地。

如果明天我决定从 Claude 切换到 GPT，为什么我就得重建公司的知识基础设施、技能、集成或业务逻辑？

<!-- lang:en -->

Here's how I would separate the responsibilities across the company's AI infrastructure.

I'm not necessarily building six different applications. I'm separating six responsibilities, with governance applying across all of them.

What I like about this architecture is how much optionality I retain.

If tomorrow I decide to switch from Claude to GPT, why should I have to rebuild the company's knowledge infrastructure, skills, integrations or business logic?

<!-- /bilingual:section -->

![六层架构示意图：01. KNOWLEDGE LAYER（Business Second Brain）→ 02. CAPABILITY LAYER（Reusable skills, tools and APIs）→ 03. ORCHESTRATION LAYER（Workflows, triggers and routing）→ 04. INTELLIGENCE LAYER（AI models and bounded agents）→ 05. GOVERNANCE LAYER（Permissions, validation, approvals）→ 06. EXECUTION LAYER（CRM, ERP, databases）/ Six-layer architecture: Knowledge, Capability, Orchestration, Intelligence, Governance, Execution](/halo-notes/articles/assets/bie-ba-yewu-wenti-dou-jiaogei-ai-agent/img20.jpg)


---

## 14. 各归其位 / Where everything lives

<!-- bilingual:section -->

<!-- lang:zh -->

回到第 00 期的工作区架构，下面是我们今天所讲的一切各自的位置。

注意这个 Shared Infrastructure（共享基础设施）文件夹。

如果我已经构建好了一个 CRM 集成、一个提取技能或一套权限系统，我不希望在下一次实施时再重新构建一套。

我希望通过定义好的接口复用这些组件，让每个解决方案只能访问它被授权使用的东西。

还要记住，我架构决策背后的推理过程存放在 AI Consulting 里，而真正的实现存放在 AI Solutions 里。

<!-- lang:en -->

Going back to the workspace architecture from Episode 00, here's where everything we've covered today lives.

Notice the Shared Infrastructure folder.

If I've already built a CRM integration, an extraction skill or a permission system, I don't want to build another one for my next implementation.

I want to reuse those components through defined interfaces, giving each solution access to what it's authorized to use.

And remember, the reasoning behind my architectural decisions lives in AI Consulting. The actual implementations live in AI Solutions.

<!-- /bilingual:section -->

```text
📁 Morgan-and-Associates
│
├── 📁 01_AI_Consulting（AI 咨询）
│   │
│   └── 📁 04_Strategy（战略）
│       └── 📁 Architecture_Decisions（架构决策）
│           ├── Automation_Analysis.md
│           ├── Technology_Selection.md
│           ├── Autonomy_Assessment.md
│           ├── Risk_Assessment.md
│           └── Architecture_Decisions.md
│
├── 📁 02_Second_Brain（第二大脑）
│   ├── 📁 Company_Context（公司上下文）
│   ├── 📁 Business_Processes（业务流程）
│   └── 📁 Compliance（合规）
│
├── 📁 03_AI_Solutions（AI 解决方案）
│   │
│   ├── 📁 00_Shared_Infrastructure（共享基础设施）
│   │   ├── 📁 skills（技能）
│   │   ├── 📁 tools（工具）
│   │   ├── 📁 integrations（集成）
│   │   ├── 📁 permissions（权限）
│   │   └── 📁 evaluations（评估）
│   │
│   ├── 📁 01_Client_Intake（客户接收）
│   │   ├── Architecture.md
│   │   ├── Requirements.md
│   │   ├── 📁 workflows
│   │   ├── 📁 src
│   │   └── 📁 tests
│   │
│   └── 📁 02_Scheduling（排期）
│       ├── Architecture.md
│       ├── 📁 workflows
│       └── 📁 tests
│
└── 📁 04_Deliverables（交付物）
```

---

## 15. 记录你为什么选择这个架构 / Document why you chose an architecture

<!-- bilingual:section -->

<!-- lang:zh -->

每个项目我都会做的一件事是创建一份架构决策记录（ADR）。

下面是我的客户接洽 ADR 会长什么样。

<!-- lang:en -->

Something I would do for every project is create an Architecture Decision Record (ADR).

Here's what mine would look like for client intake.

<!-- /bilingual:section -->

```text
📄 ADR-001_Client_Intake.md

STATUS
Approved for development（已批准开发）

BUSINESS PROBLEM
Employees spend 150 hours per month
processing incoming client inquiries.
（员工每月花 150 小时处理客户咨询）

OPTIONS CONSIDERED

01. Traditional automation（传统自动化）
02. Autonomous AI agent（自主 AI 智能体）
03. AI-assisted deterministic workflow（AI 辅助的确定性工作流）

SELECTED ARCHITECTURE
AI-assisted deterministic workflow
（AI 辅助的确定性工作流）

REASONING
Incoming information requires AI
interpretation, but the execution
sequence follows established rules.
（传入信息需要 AI 解读，但执行顺序遵循既定规则）

AI RESPONSIBILITIES（AI 职责）
- Extract information（提取信息）
- Classify inquiries（分类咨询）
- Identify missing fields（识别缺失字段）

DETERMINISTIC RESPONSIBILITIES（确定性职责）
- Validate required information（校验必填信息）
- Route inquiries（分发咨询）
- Update approved records（更新已批准记录）
- Execute scheduling rules（执行排期规则）

HUMAN RESPONSIBILITIES（人类职责）
- Verify information（核实信息）
- Review potential conflicts（审查潜在冲突）
- Approve legal decisions（批准法律决策）

TRADE-OFFS（取舍）
Less autonomy in exchange for
greater control and predictability.
（以更低的自主性换取更强的控制力与可预测性）

REVIEW CONDITIONS（复核条件）
Reevaluate if volume, requirements,
economics or system capabilities change.
（若业务量、需求、经济性或系统能力变化，重新评估）
```

<!-- bilingual:section -->

<!-- lang:zh -->

假设六个月后另一位开发者想用一个自主智能体替换这个工作流。

他们会确切地知道我为什么决定不那样做。

我希望企业保留其技术决策背后的推理过程。

<!-- lang:en -->

Let's say six months from now another developer wants to replace this workflow with an autonomous agent.

They'll know exactly why I decided against building one.

I want the business to retain the reasoning behind its technical decisions.

<!-- /bilingual:section -->

---

## 16. 自动化决策模板 / The Automation Decision Template

<!-- bilingual:section -->

<!-- lang:zh -->

如果你在与客户合作，或者在自己的企业内部实施 AI，拿走这个模板。

<!-- lang:en -->

If you're working with clients or implementing AI inside your own business, steal this template.

<!-- /bilingual:section -->

```text
📄 Automation_Decision_Template.md

BUSINESS PROBLEM（业务问题）:
DEPARTMENT（部门）:
PROCESS OWNER（流程负责人）:
DESIRED OUTCOME（期望结果）:

PROCESS ANALYSIS（流程分析）
Is this process necessary?（流程是否必要？）
Is the process documented?（流程是否有文档？）
Are business rules established?（业务规则是否明确？）
Is the execution path predictable?（执行路径是否可预测？）

INTELLIGENCE REQUIREMENTS（智能需求）
Does the task require interpretation?（是否需要解读？）
Does the task require classification?（是否需要分类？）
Does the task require generation?（是否需要生成？）
Does the task require dynamic planning?（是否需要动态规划？）

ARCHITECTURE OPTIONS（架构选项）
[ ] Process elimination（流程消除）
[ ] Process redesign（流程重设计）
[ ] Traditional automation（传统自动化）
[ ] Traditional software（传统软件）
[ ] AI-assisted workflow（AI 辅助工作流）
[ ] Bounded AI agent（有界 AI 智能体）
[ ] Multi-agent system（多智能体系统）
[ ] Human-led process（人类主导流程）
[ ] Hybrid architecture（混合架构）

SELECTED ARCHITECTURE（选定架构）:

JUSTIFICATION（理由）:

REQUIRED COMPONENTS（所需组件）
Business knowledge（业务知识）:
Reusable skills（可复用技能）:
Tools（工具）:
Integrations（集成）:
Workflows（工作流）:
AI models（AI 模型）:

AUTONOMY（自治）
Level（等级）:
Allowed actions（允许的操作）:
Restricted actions（受限的操作）:
Approval requirements（审批要求）:

RELIABILITY（可靠性）
Validation rules（校验规则）:
Failure handling（失败处理）:
Retry limits（重试上限）:
Fallback procedure（回退预案）:
Monitoring requirements（监控要求）:

ECONOMICS（经济性）
Development costs（开发成本）:
Operating costs（运营成本）:
Maintenance costs（维护成本）:
Expected business value（预期业务价值）:

SUCCESS CRITERIA（成功标准）:

DECISION OWNER（决策负责人）:

REVIEW CONDITIONS（复核条件）:
```

<!-- bilingual:section -->

<!-- lang:zh -->

显然，我不会为了自动化预约提醒而走完整个流程。

我深入到什么程度，取决于实施的复杂度、经济性和风险。

但我永远都应该能够说明，我为什么选择以某种特定的方式构建某个东西。

<!-- lang:en -->

Obviously, I'm not going through this entire process to automate appointment reminders.

How deep I go depends on the complexity, economics and risk of the implementation.

But I should always be able to justify why I chose to build something a particular way.

<!-- /bilingual:section -->

---

## 17. 完整的自动化决策框架 / The complete Automation Decision Framework

<!-- bilingual:section -->

<!-- lang:zh -->

下面是我们今天所讲的一切如何拼合在一起。

有一点我希望你内化于心。

如果一个简单的自动化能以零头的成本带来同样的结果，那么经营生意的人根本不在乎你的 AI 基础设施有多精妙。

如果一个可复用的技能能解决问题，那就构建一个技能。

如果我在工作流中的某个地方只需要一次 AI 调用，那我就没有任何理由去构建一个要做十次调用的自主智能体。

我衡量的是：相对于我引入的复杂度，我为企业创造了多少价值。

而且我认为，这是评估一家企业 AI 实施水平的更好方式。

智能是一种资源。请相应地分配它。

（第 3/5 篇）

<!-- lang:en -->

Here's how everything we covered today fits together.

Something I want you to internalize.

Nobody running a business gives a shit about how sophisticated your AI infrastructure is if a simple automation gives them the same results for a fraction of the cost.

If a reusable skill solves the problem, build a skill.

If I need one AI call somewhere in a workflow, I have no business building an autonomous agent making ten.

I measure how much value I'm generating for the business relative to how much complexity I'm introducing.

And I think that's a much better way to evaluate how well a business is implementing AI.

Intelligence is a resource. Allocate accordingly.

(Article 3/5)

<!-- /bilingual:section -->

![自动化机会分析流程图：DISCOVER THE PROCESS → ELIMINATE UNNECESSARY TASKS → IDENTIFY BUSINESS RULES → IDENTIFY INTELLIGENCE REQUIREMENTS → SELECT ARCHITECTURE，分叉为 Automation、Software、AI Workflow、AI Agent、Human Process 五种路径后 COMPOSE SOLUTION / Decision flowchart: discover process, select architecture among Automation, Software, AI Workflow, AI Agent, Human Process](/halo-notes/articles/assets/bie-ba-yewu-wenti-dou-jiaogei-ai-agent/img21.jpg)


![方案落地步骤流程图：COMPOSE SOLUTION → DEFINE LEVEL OF AUTONOMY → ESTABLISH ACCESS CONTROLS → DESIGN FAILURE PATHS → VALIDATE THE ECONOMICS → BUILD MVP → APPROVE DEPLOYMENT / Implementation flowchart: define autonomy, access controls, failure paths, validate economics, build MVP, approve deployment](/halo-notes/articles/assets/bie-ba-yewu-wenti-dou-jiaogei-ai-agent/img22.jpg)
---

> **系列前篇**：[第 1 篇：The AI Consulting Playbook Nobody Is Teaching You](https://x.com/jorgevayron/status/2128233320651587604)（2026-12-02）
>
> [第 2 篇：Stop Building AI "Solutions" Nobody Needs.](https://x.com/jorgevayron/status/2128996086622658615)（2026-12-04）
