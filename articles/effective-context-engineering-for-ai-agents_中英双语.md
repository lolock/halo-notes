# AI 智能体的有效上下文工程 / Effective context engineering for AI agents

- 原始链接：https://www.anthropic.com/research/effective-context-engineering-for-ai-agents
- 作者：Anthropic Applied AI 团队
- 发布时间：2025-11-04

---

<!-- bilingual:section -->
<!-- lang:zh -->

在应用 AI 领域，「提示词工程」成为关注焦点已有数年，如今一个新的术语开始崭露头角：**上下文工程**。用语言模型构建系统，越来越不在于为你的提示词找到正确的措辞，而在于回答一个更宏观的问题："什么样的上下文配置最有可能让模型产生我们期望的行为？"

**上下文（Context）**指的是从大语言模型（LLM）中采样时包含的那组 token。摆在我们面前的**工程**问题，是在 LLM 固有约束下优化这些 token 的效用，从而稳定地获得期望的结果。要有效地驾驭 LLM，往往需要*在上下文中思考*——换句话说：考虑 LLM 在任意时刻可用的整体状态，以及该状态可能催生出哪些潜在行为。

在本文中，我们将探讨上下文工程这门新兴的艺术，并为构建可控、高效的智能体提供一个精炼的心智模型。

<!-- lang:en -->

After a few years of prompt engineering being the focus of attention in applied AI, a new term has come to prominence: **context engineering**. Building with language models is becoming less about finding the right words and phrases for your prompts, and more about answering the broader question of "what configuration of context is most likely to generate our model’s desired behavior?"

**Context** refers to the set of tokens included when sampling from a large-language model (LLM). The **engineering** problem at hand is optimizing the utility of those tokens against the inherent constraints of LLMs in order to consistently achieve a desired outcome. Effectively wrangling LLMs often requires *thinking in context* — in other words: considering the holistic state available to the LLM at any given time and what potential behaviors that state might yield.

In this post, we’ll explore the emerging art of context engineering and offer a refined mental model for building steerable, effective agents.

<!-- /bilingual:section -->

## 上下文工程 vs. 提示词工程 / Context engineering vs. prompt engineering

<!-- bilingual:section -->
<!-- lang:zh -->

在 Anthropic，我们把上下文工程视为提示词工程的自然演进。提示词工程指的是编写和组织 LLM 指令以获得最优结果的方法（综述和实用的提示词工程策略参见[我们的文档](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)）。**上下文工程**指的是在 LLM 推理过程中，策划并维持最优 token（信息）集合的一整套策略——包括提示词之外可能进入上下文的所有其他信息。

在 LLM 工程的早期，提示词是 AI 工程工作的最大组成部分，因为除了日常聊天交互之外，绝大多数用例都需要为一次性分类或文本生成任务优化提示词。顾名思义，提示词工程的主要关注点是如何写出有效的提示词，尤其是系统提示词。然而，随着我们转向构建更强大的智能体——它们要在多轮推理和更长的时间跨度上运行——我们需要的是管理整个上下文状态（系统指令、工具、[Model Context Protocol](https://modelcontextprotocol.io/docs/getting-started/intro)（MCP）、外部数据、消息历史等）的策略。

在循环中运行的智能体会产生越来越多*可能*与下一轮推理相关的数据，这些信息必须被周期性地精炼。上下文工程就是这样一门[艺术与科学](https://x.com/karpathy/status/1937902205765607626?lang=en)：从不断演化的、充满各种可能信息的宇宙中，挑选出该放进有限上下文窗口的内容。

<!-- lang:en -->

At Anthropic, we view context engineering as the natural progression of prompt engineering. Prompt engineering refers to methods for writing and organizing LLM instructions for optimal outcomes (see [our docs](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview) for an overview and useful prompt engineering strategies). **Context engineering** refers to the set of strategies for curating and maintaining the optimal set of tokens (information) during LLM inference, including all the other information that may land there outside of the prompts.

In the early days of engineering with LLMs, prompting was the biggest component of AI engineering work, as the majority of use cases outside of everyday chat interactions required prompts optimized for one-shot classification or text generation tasks. As the term implies, the primary focus of prompt engineering is how to write effective prompts, particularly system prompts. However, as we move towards engineering more capable agents that operate over multiple turns of inference and longer time horizons, we need strategies for managing the entire context state (system instructions, tools, [Model Context Protocol](https://modelcontextprotocol.io/docs/getting-started/intro) (MCP), external data, message history, etc).

An agent running in a loop generates more and more data that *could* be relevant for the next turn of inference, and this information must be cyclically refined. Context engineering is the [art and science](https://x.com/karpathy/status/1937902205765607626?lang=en) of curating what will go into the limited context window from that constantly evolving universe of possible information.

<!-- /bilingual:section -->

![提示词工程与上下文工程对比：左侧单轮查询的提示词工程只需组织系统提示词和用户消息，右侧智能体的上下文工程每一轮都要从文档、工具、记忆文件、指令、领域知识、消息历史等候选信息中动态策划上下文 / Prompt engineering vs. context engineering: the latter iteratively curates each turn’s context window from documents, tools, memory files, instructions, domain knowledge and message history](/halo-notes/articles/assets/anthropic-effective-context-engineering/cover.jpg)

<!-- bilingual:section -->
<!-- lang:zh -->

与写提示词这种一次性的任务不同，上下文工程是迭代式的，策划工作发生在我们每次决定把什么传给模型的时候。

<!-- lang:en -->

In contrast to the discrete task of writing a prompt, context engineering is iterative and the curation phase happens each time we decide what to pass to the model.

<!-- /bilingual:section -->

## 为什么上下文工程对构建强大的智能体至关重要 / Why context engineering is important to building capable agents

<!-- bilingual:section -->
<!-- lang:zh -->

尽管 LLM 速度快、能处理越来越大量的数据，但我们观察到，它们和人类一样，在某个时刻会失去焦点或陷入混乱。针对「大海捞针」式基准测试的研究揭示了[上下文腐烂（context rot）](https://research.trychroma.com/context-rot)这一概念：随着上下文窗口中的 token 数量增加，模型从上下文中准确召回信息的能力会下降。

虽然某些模型的退化比另一些更平缓，但这一特性在所有模型中都存在。因此，上下文必须被视为一种边际收益递减的有限资源。就像人类[工作记忆容量有限](https://journals.sagepub.com/doi/abs/10.1177/0963721409359277)一样，LLM 在解析大量上下文时也有一个可供消耗的「注意力预算」。每引入一个新 token，都会在一定程度上消耗这个预算，因此更需要精心策划提供给 LLM 的 token。

这种注意力稀缺源于 LLM 的架构约束。LLM 基于 [transformer 架构](https://arxiv.org/abs/1706.03762)，每个 token 都能[关注整个上下文中](https://huggingface.co/blog/Esmail-AGumaan/attention-is-all-you-need)的所有其他 token。这就产生了 n² 个成对关系（n 为 token 数）。

随着上下文长度增加，模型捕捉这些成对关系的能力会被摊薄，从而在上下文规模与注意力集中度之间形成天然张力。此外，模型的注意力模式来自训练数据分布，而其中较短的序列通常比长序列更常见。这意味着模型对全上下文范围的依赖关系经验更少，专门的参数也更少。

[位置编码插值](https://arxiv.org/pdf/2306.15595)等技术可以让模型通过适配最初训练时较小的上下文来处理更长序列，尽管这会以一定程度上降低对 token 位置的理解为代价。这些因素共同造成的是性能梯度，而不是硬性悬崖：模型在长上下文中仍然高度可用，但与短上下文上的表现相比，信息检索和长程推理的精度可能会下降。

这些现实意味着，要想构建强大的智能体，深思熟虑的上下文工程必不可少。

<!-- lang:en -->

Despite their speed and ability to manage larger and larger volumes of data, we’ve observed that LLMs, like humans, lose focus or experience confusion at a certain point. Studies on needle-in-a-haystack style benchmarking have uncovered the concept of [context rot](https://research.trychroma.com/context-rot): as the number of tokens in the context window increases, the model’s ability to accurately recall information from that context decreases.

While some models exhibit more gentle degradation than others, this characteristic emerges across all models. Context, therefore, must be treated as a finite resource with diminishing marginal returns. Like humans, who have [limited working memory capacity](https://journals.sagepub.com/doi/abs/10.1177/0963721409359277), LLMs have an "attention budget" that they draw on when parsing large volumes of context. Every new token introduced depletes this budget by some amount, increasing the need to carefully curate the tokens available to the LLM.

This attention scarcity stems from architectural constraints of LLMs. LLMs are based on the [transformer architecture](https://arxiv.org/abs/1706.03762), which enables every token to [attend to every other token](https://huggingface.co/blog/Esmail-AGumaan/attention-is-all-you-need) across the entire context. This results in n² pairwise relationships for n tokens.

As its context length increases, a model’s ability to capture these pairwise relationships gets stretched thin, creating a natural tension between context size and attention focus. Additionally, models develop their attention patterns from training data distributions where shorter sequences are typically more common than longer ones. This means models have less experience with, and fewer specialized parameters for, context-wide dependencies.

Techniques like [position encoding interpolation](https://arxiv.org/pdf/2306.15595) allow models to handle longer sequences by adapting them to the originally trained smaller context, though with some degradation in token position understanding. These factors create a performance gradient rather than a hard cliff: models remain highly capable at longer contexts but may show reduced precision for information retrieval and long-range reasoning compared to their performance on shorter contexts.

These realities mean that thoughtful context engineering is essential for building capable agents.

<!-- /bilingual:section -->

## 高效上下文的构造剖析 / The anatomy of effective context

<!-- bilingual:section -->
<!-- lang:zh -->

鉴于 LLM 受限于有限的注意力预算，*好的*上下文工程意味着找到**最小**的高信号 token 集合，让期望结果出现的可能性最大化。说起来容易做起来难，但在接下来的部分，我们将沿着上下文的不同组成部分，说明这一指导原则在实践中意味着什么。

**系统提示词**应该极其清晰，使用简单、直接的语言，以*恰当的高度*向智能体呈现想法。所谓恰当的高度，是两种常见失败模式之间的「金发姑娘区」（Goldilocks zone）。一个极端是，工程师在提示词中硬编码复杂而脆弱的逻辑来精确控制智能体行为——这种做法会造成脆弱性，并随时间推移增加维护复杂度。另一个极端是，工程师有时提供含糊、高层的指导，既无法给 LLM 提供产出期望结果的具体信号，又错误地假设存在共享上下文。最优的高度是在两者之间取得平衡：具体到足以有效引导行为，又灵活到足以为模型提供强有力的启发式规则。

<!-- lang:en -->

Given that LLMs are constrained by a finite attention budget, *good* context engineering means finding the *smallest possible* set of high-signal tokens that maximize the likelihood of some desired outcome. Implementing this practice is much easier said than done, but in the following section, we outline what this guiding principle means in practice across the different components of context.

**System prompts** should be extremely clear and use simple, direct language that presents ideas at the *right altitude* for the agent. The right altitude is the Goldilocks zone between two common failure modes. At one extreme, we see engineers hardcoding complex, brittle logic in their prompts to elicit exact agentic behavior. This approach creates fragility and increases maintenance complexity over time. At the other extreme, engineers sometimes provide vague, high-level guidance that fails to give the LLM concrete signals for desired outputs or falsely assumes shared context. The optimal altitude strikes a balance: specific enough to guide behavior effectively, yet flexible enough to provide the model with strong heuristics to guide behavior.

<!-- /bilingual:section -->

![校准系统提示词：光谱一端是脆弱的 if-else 硬编码提示词（Too specific），另一端是过于宽泛或错误假设共享上下文的提示词（Too vague），中间才是恰到好处（Just right）/ Calibrating the system prompt: at one end brittle if-else hardcoded prompts, at the other overly general ones that falsely assume shared context](/halo-notes/articles/assets/anthropic-effective-context-engineering/img2.jpg)

<!-- bilingual:section -->
<!-- lang:zh -->

在光谱的一端，我们看到脆弱的 if-else 硬编码提示词；在另一端，我们看到过于宽泛、或者错误地假设存在共享上下文的提示词。

我们建议把提示词组织成不同的区块（如 `<background_information>`、`<instructions>`、`## Tool guidance`、`## Output description` 等），并使用 XML 标签或 Markdown 标题之类的技术来划分这些区块——尽管随着模型能力越来越强，提示词的确切格式可能正变得不那么重要。

无论你决定如何组织系统提示词，都应该努力找出能完整勾勒期望行为的最小信息集合。（注意，最小不一定意味着短；你仍然需要预先给智能体足够的信息，确保它遵守期望的行为。）最好的做法是：先用可用的最强模型测试一个最小化提示词，看看它在你的任务上表现如何，然后根据初期测试中发现的失败模式，补充清晰的指令和示例来提升表现。

**工具**让智能体能与环境交互，并在工作过程中拉入新的、额外的上下文。因为工具定义了智能体与其信息/行动空间之间的契约，所以工具必须促进效率——既要返回 token 高效的信息，又要鼓励高效的智能体行为，这一点极为重要。

在[《为 AI 智能体编写工具——用 AI 智能体》](https://www.anthropic.com/engineering/writing-tools-for-agents)一文中，我们讨论了如何构建被 LLM 充分理解、功能重叠最小的工具。与精心设计的代码库中的函数类似，工具应该是自包含的、对错误有鲁棒性，并且在预期用途上极其明确。输入参数同样应该是描述性的、无歧义的，并能发挥模型的固有优势。

我们看到的最常见失败模式之一是臃肿的工具集：覆盖的功能太多，或者让人在选用哪个工具时产生模糊的决策点。如果人类工程师都无法明确说出在给定情况下该用哪个工具，就不能指望 AI 智能体做得更好。正如我们稍后会讨论的，为智能体策划一个最小可用的工具集，还能在长交互中更可靠地维护和修剪上下文。

提供示例——也就是所谓的 few-shot prompting——是我们继续强烈建议的经典最佳实践。然而，团队常常会往提示词里塞入一长串边缘案例清单，试图把 LLM 在特定任务上应遵循的每一条可能规则都表达出来。我们不推荐这种做法。相反，我们推荐努力策划一组多样化、有代表性的示例，有效地展现智能体的期望行为。对 LLM 来说，示例就是胜过千言万语的「图片」。

我们在上下文的不同组成部分（系统提示词、工具、示例、消息历史等）上的总体指导原则是：深思熟虑，让上下文信息充分但紧凑。接下来，让我们深入讨论在运行时动态检索上下文。

<!-- lang:en -->

At one end of the spectrum, we see brittle if-else hardcoded prompts, and at the other end we see prompts that are overly general or falsely assume shared context.

We recommend organizing prompts into distinct sections (like `<background_information>`, `<instructions>`, `## Tool guidance`, `## Output description`, etc) and using techniques like XML tagging or Markdown headers to delineate these sections, although the exact formatting of prompts is likely becoming less important as models become more capable.

Regardless of how you decide to structure your system prompt, you should be striving for the minimal set of information that fully outlines your expected behavior. (Note that minimal does not necessarily mean short; you still need to give the agent sufficient information up front to ensure it adheres to the desired behavior.) It’s best to start by testing a minimal prompt with the best model available to see how it performs on your task, and then add clear instructions and examples to improve performance based on failure modes found during initial testing.

**Tools** allow agents to operate with their environment and pull in new, additional context as they work. Because tools define the contract between agents and their information/action space, it’s extremely important that tools promote efficiency, both by returning information that is token efficient and by encouraging efficient agent behaviors.

In [Writing tools for AI agents – with AI agents](https://www.anthropic.com/engineering/writing-tools-for-agents), we discussed building tools that are well understood by LLMs and have minimal overlap in functionality. Similar to the functions of a well-designed codebase, tools should be self-contained, robust to error, and extremely clear with respect to their intended use. Input parameters should similarly be descriptive, unambiguous, and play to the inherent strengths of the model.

One of the most common failure modes we see is bloated tool sets that cover too much functionality or lead to ambiguous decision points about which tool to use. If a human engineer can’t definitively say which tool should be used in a given situation, an AI agent can’t be expected to do better. As we’ll discuss later, curating a minimal viable set of tools for the agent can also lead to more reliable maintenance and pruning of context over long interactions.

Providing examples, otherwise known as few-shot prompting, is a well known best practice that we continue to strongly advise. However, teams will often stuff a laundry list of edge cases into a prompt in an attempt to articulate every possible rule the LLM should follow for a particular task. We do not recommend this. Instead, we recommend working to curate a set of diverse, canonical examples that effectively portray the expected behavior of the agent. For an LLM, examples are the "pictures" worth a thousand words.

Our overall guidance across the different components of context (system prompts, tools, examples, message history, etc) is to be thoughtful and keep your context informative, yet tight. Now let’s dive into dynamically retrieving context at runtime.

<!-- /bilingual:section -->

## 上下文检索与智能体式搜索 / Context retrieval and agentic search

<!-- bilingual:section -->
<!-- lang:zh -->

在[《构建高效的 AI 智能体》](https://www.anthropic.com/research/building-effective-agents)一文中，我们曾强调基于 LLM 的工作流（workflow）与智能体（agent）之间的差异。自那篇文章以来，我们逐渐倾向一个[简单的定义](https://simonwillison.net/2025/Sep/18/agents/)：智能体就是在循环中自主使用工具的 LLM。

与客户并肩工作时，我们看到这个领域正在向这个简单的范式收敛。随着底层模型能力增强，智能体的自主程度可以扩展：更聪明的模型让智能体能独立应对细微的问题空间并从错误中恢复。

我们现在看到工程师思考智能体上下文设计的方式正在转变。今天，许多 AI 原生应用采用某种基于嵌入的、推理前检索的方式，把重要上下文浮现出来交给智能体推理。随着这个领域向更智能体化的方法过渡，我们越来越多地看到团队用「即时」（just in time）上下文策略来增强这些检索系统。

采用「即时」方法构建的智能体不会预先处理所有相关数据，而是维护轻量级的标识符（文件路径、存储的查询、网页链接等），并在运行时用工具把这些引用对应的数据动态加载进上下文。Anthropic 的智能体式编程方案 [Claude Code](https://www.anthropic.com/claude-code) 就用这种方式对大型数据库执行复杂的数据分析：模型可以编写有针对性的查询、存储结果，并利用 head、tail 之类的 Bash 命令分析大量数据，而无需把完整的数据对象加载进上下文。这种方法与人类认知如出一辙：我们通常不会背诵整个信息语料库，而是引入文件系统、收件箱、书签这样的外部组织与索引系统，按需检索相关信息。

除了存储效率之外，这些引用的元数据还提供了一种高效精炼行为的机制，无论这种机制是显式提供的还是直觉性的。对一个在文件系统中运行的智能体来说，`tests` 文件夹中名为 `test_utils.py` 的文件与位于 `src/core_logic/` 的同名文件，隐含的意义是不同的。文件夹层级、命名规范和时间戳都提供了重要信号，帮助人类和智能体理解如何以及何时利用信息。

让智能体自主导航和检索数据还能实现渐进式披露——换句话说，允许智能体通过探索逐步发现相关上下文。每次交互都会产生为下一步决策提供信息的上下文：文件大小暗示复杂度；命名规范暗示用途；时间戳可以作为相关性的代理。智能体可以逐层组装理解，只在工作记忆中保留必要的内容，并利用笔记策略实现额外的持久化。这种自我管理的上下文窗口让智能体聚焦于相关的子集，而不是淹没在详尽却可能无关的信息中。

当然，这是有代价的：运行时探索比检索预先计算好的数据更慢。不仅如此，还需要有主见且深思熟虑的工程设计，才能确保 LLM 拥有有效导航其信息版图的正确工具和启发式规则。没有适当的引导，智能体可能因滥用工具、追逐死胡同或未能识别关键信息而浪费上下文。

在某些场景下，最有效的智能体可能采用混合策略：为速度而预先检索一些数据，并根据自己的判断进行进一步的自主探索。「正确」自主程度的决策边界取决于任务。Claude Code 就是一个采用这种混合模式的智能体：[CLAUDE.md](http://claude.md) 文件会被直接放进前置上下文，而 glob、grep 这样的原语让它可以导航环境、即时检索文件，有效绕开索引陈旧和复杂语法树的问题。

对于内容不那么动态的上下文，比如法律或金融工作，混合策略可能更合适。随着模型能力增强，智能体设计将趋向于让聪明的模型聪明地行动，人工策划的成分逐渐减少。鉴于这个领域的进展速度，「做最简单的可行之事」很可能仍然是我们在 Claude 之上构建智能体的团队的最佳建议。

<!-- lang:en -->

In [Building effective AI agents](https://www.anthropic.com/research/building-effective-agents), we highlighted the differences between LLM-based workflows and agents. Since we wrote that post, we’ve gravitated towards a [simple definition](https://simonwillison.net/2025/Sep/18/agents/) for agents: LLMs autonomously using tools in a loop.

Working alongside our customers, we’ve seen the field converging on this simple paradigm. As the underlying models become more capable, the level of autonomy of agents can scale: smarter models allow agents to independently navigate nuanced problem spaces and recover from errors.

We’re now seeing a shift in how engineers think about designing context for agents. Today, many AI-native applications employ some form of embedding-based pre-inference time retrieval to surface important context for the agent to reason over. As the field transitions to more agentic approaches, we increasingly see teams augmenting these retrieval systems with "just in time" context strategies.

Rather than pre-processing all relevant data up front, agents built with the "just in time" approach maintain lightweight identifiers (file paths, stored queries, web links, etc.) and use these references to dynamically load data into context at runtime using tools. Anthropic’s agentic coding solution [Claude Code](https://www.anthropic.com/claude-code) uses this approach to perform complex data analysis over large databases. The model can write targeted queries, store results, and leverage Bash commands like head and tail to analyze large volumes of data without ever loading the full data objects into context. This approach mirrors human cognition: we generally don’t memorize entire corpuses of information, but rather introduce external organization and indexing systems like file systems, inboxes, and bookmarks to retrieve relevant information on demand.

Beyond storage efficiency, the metadata of these references provides a mechanism to efficiently refine behavior, whether explicitly provided or intuitive. To an agent operating in a file system, the presence of a file named `test_utils.py` in a `tests` folder implies a different purpose than a file with the same name located in `src/core_logic/` Folder hierarchies, naming conventions, and timestamps all provide important signals that help both humans and agents understand how and when to utilize information.

Letting agents navigate and retrieve data autonomously also enables progressive disclosure—in other words, allows agents to incrementally discover relevant context through exploration. Each interaction yields context that informs the next decision: file sizes suggest complexity; naming conventions hint at purpose; timestamps can be a proxy for relevance. Agents can assemble understanding layer by layer, maintaining only what’s necessary in working memory and leveraging note-taking strategies for additional persistence. This self-managed context window keeps the agent focused on relevant subsets rather than drowning in exhaustive but potentially irrelevant information.

Of course, there’s a trade-off: runtime exploration is slower than retrieving pre-computed data. Not only that, but opinionated and thoughtful engineering is required to ensure that an LLM has the right tools and heuristics for effectively navigating its information landscape. Without proper guidance, an agent can waste context by misusing tools, chasing dead-ends, or failing to identify key information.

In certain settings, the most effective agents might employ a hybrid strategy, retrieving some data up front for speed, and pursuing further autonomous exploration at its discretion. The decision boundary for the 'right' level of autonomy depends on the task. Claude Code is an agent that employs this hybrid model: [CLAUDE.md](http://claude.md) files are naively dropped into context up front, while primitives like glob and grep allow it to navigate its environment and retrieve files just-in-time, effectively bypassing the issues of stale indexing and complex syntax trees.

The hybrid strategy might be better suited for contexts with less dynamic content, such as legal or finance work. As model capabilities improve, agentic design will trend towards letting intelligent models act intelligently, with progressively less human curation. Given the rapid pace of progress in the field, "do the simplest thing that works" will likely remain our best advice for teams building agents on top of Claude.

<!-- /bilingual:section -->

## 长时程任务的上下文工程 / Context engineering for long-horizon tasks

<!-- bilingual:section -->
<!-- lang:zh -->

长时程任务要求智能体在一连串动作中保持连贯性、上下文和目标导向行为，而这些动作的 token 数量超过了 LLM 的上下文窗口。对于持续数十分钟到数小时连续工作的任务——比如大型代码库迁移或综合研究项目——智能体需要专门的技术来绕开上下文窗口大小的限制。

等待更大的上下文窗口似乎是个显而易见的策略。但在可预见的未来，各种尺寸的上下文窗口都很可能受到上下文污染和信息相关性问题的困扰——至少在追求最强智能体表现的场合是这样。为了让智能体能在延伸的时间跨度上有效工作，我们开发了几种直接应对这些上下文污染约束的技术：压缩（compaction）、结构化笔记和多智能体架构。

<!-- lang:en -->

Long-horizon tasks require agents to maintain coherence, context, and goal-directed behavior over sequences of actions where the token count exceeds the LLM’s context window. For tasks that span tens of minutes to multiple hours of continuous work, like large codebase migrations or comprehensive research projects, agents require specialized techniques to work around the context window size limitation.

Waiting for larger context windows might seem like an obvious tactic. But it’s likely that for the foreseeable future, context windows of all sizes will be subject to context pollution and information relevance concerns—at least for situations where the strongest agent performance is desired. To enable agents to work effectively across extended time horizons, we’ve developed a few techniques that address these context pollution constraints directly: compaction, structured note-taking, and multi-agent architectures.

<!-- /bilingual:section -->

## 压缩 / Compaction

<!-- bilingual:section -->
<!-- lang:zh -->

压缩是指当对话接近上下文窗口极限时，对其内容进行摘要，并用这份摘要重新开启一个新的上下文窗口。在上下文工程中，压缩通常是提升长期连贯性的第一个杠杆。其核心是以高保真方式提炼上下文窗口的内容，让智能体能够以最小的性能损失继续工作。

例如在 Claude Code 中，我们把消息历史传给模型，让它总结并压缩最关键的细节。模型保留架构决策、未解决的 bug 和实现细节，丢弃冗余的工具输出或消息。随后智能体可以带着这份压缩后的上下文加上最近访问的五个文件继续工作。用户获得连续性，而不必担心上下文窗口的限制。

压缩的艺术在于选择保留什么、丢弃什么，因为过于激进的压缩可能会丢失微妙但关键的上下文——其重要性往往要到后来才会显现。对于实现压缩系统的工程师，我们建议在复杂的智能体轨迹（trace）上仔细调优你的提示词。先把召回率拉到最高，确保压缩提示词捕捉到轨迹中的每一条相关信息，然后迭代提升精度，剔除多余的内容。

一个触手可得的冗余内容的例子是清理工具调用和结果——一旦某个工具在消息历史深处被调用过，智能体为什么还需要再看一次原始结果呢？最安全、最轻量的压缩形式之一就是工具结果清理，它最近已作为 [Claude 开发者平台的一项功能](https://www.anthropic.com/news/context-management)推出。

<!-- lang:en -->

Compaction is the practice of taking a conversation nearing the context window limit, summarizing its contents, and reinitiating a new context window with the summary. Compaction typically serves as the first lever in context engineering to drive better long-term coherence. At its core, compaction distills the contents of a context window in a high-fidelity manner, enabling the agent to continue with minimal performance degradation.

In Claude Code, for example, we implement this by passing the message history to the model to summarize and compress the most critical details. The model preserves architectural decisions, unresolved bugs, and implementation details while discarding redundant tool outputs or messages. The agent can then continue with this compressed context plus the five most recently accessed files. Users get continuity without worrying about context window limitations.

The art of compaction lies in the selection of what to keep versus what to discard, as overly aggressive compaction can result in the loss of subtle but critical context whose importance only becomes apparent later. For engineers implementing compaction systems, we recommend carefully tuning your prompt on complex agent traces. Start by maximizing recall to ensure your compaction prompt captures every relevant piece of information from the trace, then iterate to improve precision by eliminating superfluous content.

An example of low-hanging superfluous content is clearing tool calls and results – once a tool has been called deep in the message history, why would the agent need to see the raw result again? One of the safest lightest touch forms of compaction is tool result clearing, most recently launched as a [feature on the Claude Developer Platform](https://www.anthropic.com/news/context-management).

<!-- /bilingual:section -->

## 结构化笔记 / Structured note-taking

<!-- bilingual:section -->
<!-- lang:zh -->

结构化笔记，又称智能体记忆（agentic memory），是一种让智能体定期把笔记写入上下文窗口之外的持久化记忆的技术。这些笔记会在之后被重新拉回上下文窗口。

这个策略以最小的开销提供了持久记忆。就像 Claude Code 创建待办清单，或者你的自定义智能体维护一个 NOTES.md 文件，这个简单的模式让智能体能跨复杂任务跟踪进度，保住那些否则会在数十次工具调用中丢失的关键上下文和依赖关系。

[Claude 玩宝可梦](https://www.twitch.tv/claudeplayspokemon)展示了记忆如何在非编程领域改变智能体的能力。智能体在数千个游戏步骤中保持精确的计数——追踪诸如「过去 1,234 步我一直在 1 号道路训练我的宝可梦，皮卡丘已经向 10 级目标升了 8 级」这样的目标。没有任何关于记忆结构的提示，它自己发展出了探索区域的地图，记住解锁了哪些关键成就，还维护着战斗策略笔记，帮助它了解哪些攻击对不同对手最有效。

在上下文重置之后，智能体读自己的笔记，继续长达数小时的训练序列或迷宫探索。这种跨越摘要步骤的连贯性，使长时程策略成为可能——如果只把所有信息保存在 LLM 的上下文窗口里，这是做不到的。

作为 [Sonnet 4.5 发布](https://www.anthropic.com/effective-context-engineering-for-ai-agents)的一部分，我们在 Claude 开发者平台上以公开测试的形式发布了[一个记忆工具](http://anthropic.com/news/context-management)，通过基于文件的系统，让在上下文窗口之外存储和查阅信息变得更容易。这让智能体能随时间积累知识库、跨会话维护项目状态，并参考之前的工作，而不必把所有东西都留在上下文里。

<!-- lang:en -->

Structured note-taking, or agentic memory, is a technique where the agent regularly writes notes persisted to memory outside of the context window. These notes get pulled back into the context window at later times.

This strategy provides persistent memory with minimal overhead. Like Claude Code creating a to-do list, or your custom agent maintaining a NOTES.md file, this simple pattern allows the agent to track progress across complex tasks, maintaining critical context and dependencies that would otherwise be lost across dozens of tool calls.

[Claude playing Pokémon](https://www.twitch.tv/claudeplayspokemon) demonstrates how memory transforms agent capabilities in non-coding domains. The agent maintains precise tallies across thousands of game steps—tracking objectives like "for the last 1,234 steps I’ve been training my Pokémon in Route 1, Pikachu has gained 8 levels toward the target of 10." Without any prompting about memory structure, it develops maps of explored regions, remembers which key achievements it has unlocked, and maintains strategic notes of combat strategies that help it learn which attacks work best against different opponents.

After context resets, the agent reads its own notes and continues multi-hour training sequences or dungeon explorations. This coherence across summarization steps enables long-horizon strategies that would be impossible when keeping all the information in the LLM’s context window alone.

As part of our [Sonnet 4.5 launch](https://www.anthropic.com/effective-context-engineering-for-ai-agents), we released [a memory tool](http://anthropic.com/news/context-management) in public beta on the Claude Developer Platform that makes it easier to store and consult information outside the context window through a file-based system. This allows agents to build up knowledge bases over time, maintain project state across sessions, and reference previous work without keeping everything in context.

<!-- /bilingual:section -->

## 子智能体架构 / Sub-agent architectures

<!-- bilingual:section -->
<!-- lang:zh -->

子智能体架构提供了另一种绕开上下文限制的方式。与其让一个智能体试图在整个项目中维持状态，不如让专门的子智能体带着干净的上下文窗口处理聚焦的任务。主智能体用高层计划进行协调，子智能体则执行深入的技术工作或使用工具查找相关信息。每个子智能体可能会进行广泛的探索，用上数万甚至更多 token，但只返回一份浓缩、提炼过的工作摘要（通常 1,000-2,000 token）。

这种方法实现了清晰的关注点分离——详细的搜索上下文被隔离在子智能体内部，而主导智能体专注于综合和分析结果。[《我们如何构建多智能体研究系统》](https://www.anthropic.com/engineering/multi-agent-research-system)一文讨论过这种模式，它在复杂研究任务上比单智能体系统有显著的提升。

这些方法之间的选择取决于任务特征。例如：

1. 压缩适合需要大量来回交互的任务，能保持对话的连贯流动；
2. 笔记擅长有明确里程碑的迭代式开发；
3. 多智能体架构应对复杂研究与分析，并行探索能带来红利。

即使模型持续进步，在延伸的交互中保持连贯性这一挑战，仍将是构建更高效智能体的核心。

<!-- lang:en -->

Sub-agent architectures provide another way around context limitations. Rather than one agent attempting to maintain state across an entire project, specialized sub-agents can handle focused tasks with clean context windows. The main agent coordinates with a high-level plan while subagents perform deep technical work or use tools to find relevant information. Each subagent might explore extensively, using tens of thousands of tokens or more, but returns only a condensed, distilled summary of its work (often 1,000-2,000 tokens).

This approach achieves a clear separation of concerns—the detailed search context remains isolated within sub-agents, while the lead agent focuses on synthesizing and analyzing the results. This pattern, discussed in [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system), showed a substantial improvement over single-agent systems on complex research tasks.

The choice between these approaches depends on task characteristics. For example:

1. Compaction maintains conversational flow for tasks requiring extensive back-and-forth;
2. Note-taking excels for iterative development with clear milestones;
3. Multi-agent architectures handle complex research and analysis where parallel exploration pays dividends.

Even as models continue to improve, the challenge of maintaining coherence across extended interactions will remain central to building more effective agents.

<!-- /bilingual:section -->

## 结语 / Conclusion

<!-- bilingual:section -->
<!-- lang:zh -->

上下文工程代表着我们用 LLM 构建系统方式的一次根本转变。随着模型能力越来越强，挑战不再只是写出完美的提示词——而是深思熟虑地策划在每一步进入模型有限注意力预算的信息。无论你是在为长时程任务实现压缩、设计 token 高效的工具，还是让智能体能即时探索环境，指导原则都是一样的：找到最小的高信号 token 集合，最大化期望结果出现的可能性。

我们概述的这些技术将随着模型的进步持续演化。我们已经看到，更聪明的模型需要的规定性工程更少，让智能体能以更自主的方式运行。但即使能力不断扩展，把上下文当作宝贵而有限的资源来对待，仍将是构建可靠、高效智能体的核心。

今天就可以在 Claude 开发者平台上开始实践上下文工程，并通过我们的[记忆与上下文管理](https://platform.claude.com/cookbook/tool-use-memory-cookbook)手册获取实用的技巧和最佳实践。

<!-- lang:en -->

Context engineering represents a fundamental shift in how we build with LLMs. As models become more capable, the challenge isn’t just crafting the perfect prompt—it’s thoughtfully curating what information enters the model’s limited attention budget at each step. Whether you’re implementing compaction for long-horizon tasks, designing token-efficient tools, or enabling agents to explore their environment just-in-time, the guiding principle remains the same: find the smallest set of high-signal tokens that maximize the likelihood of your desired outcome.

The techniques we’ve outlined will continue evolving as models improve. We’re already seeing that smarter models require less prescriptive engineering, allowing agents to operate with more autonomy. But even as capabilities scale, treating context as a precious, finite resource will remain central to building reliable, effective agents.

Get started with context engineering in the Claude Developer Platform today, and access helpful tips and best practices via our [memory and context management](https://platform.claude.com/cookbook/tool-use-memory-cookbook) cookbook.

<!-- /bilingual:section -->

## 致谢 / Acknowledgments

<!-- bilingual:section -->
<!-- lang:zh -->

本文由 Anthropic 应用 AI 团队撰写：Prithvi Rajasekaran、Ethan Dixon、Carly Ryan 和 Jeremy Hadfield，团队成员 Rafi Ayub、Hannah Erikson、Barry Zhang 和 Maggie Vo 亦有贡献。特别感谢 David Hershey、Stuart Ritchie 和 Molly Vorwerck 的支持。

<!-- lang:en -->

Written by Anthropic’s Applied AI team: Prithvi Rajasekaran, Ethan Dixon, Carly Ryan, and Jeremy Hadfield, with contributions from team members Rafi Ayub, Hannah Erikson, Barry Zhang, and Maggie Vo. Special thanks to David Hershey, Stuart Ritchie, and Molly Vorwerck for their support.

<!-- /bilingual:section -->
