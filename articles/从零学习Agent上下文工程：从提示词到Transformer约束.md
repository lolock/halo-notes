# 从零学习 Agent 上下文工程：从提示词到 Transformer 约束 / Learning Agent Context Engineering from Scratch: From Prompting to Transformer Constraints

- 原始链接：https://x.com/antiaivo/status/2133895635560771866
- 作者：纳米AI（@antiaivo）
- 发布时间：2026-12-18

---

![系列封面：Agent Context（上下文工程）原理与实践 / Series cover: Agent Context Engineering — Principles and Practice](/halo-notes/articles/assets/x-2133895635560771866/cover.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

过去几年做大模型应用，大家聊得最多的是提示词工程（Prompt Engineering）：怎么把一句指令写清楚、怎么给角色设定、怎么规范输出格式。

只要还是“一问一答”的单轮交互，把提示词打磨好通常就能拿到不错的结果。但当我们真正开始构建多轮自主运行的 AI Agent 时，情况很快就会发生变化。模型要连续调用工具、读取文件、检索外部数据、根据结果不断修正判断，一次任务跑下来往往涉及十几甚至几十轮循环。

在这个阶段，决定 Agent 表现上限的已经不再只是开局那段提示词，而是上下文工程（Context Engineering）。

最近我对照 Anthropic 工程团队发布的《[Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)》前半段，把这几天拆解出来的几个底层问题重新串了一遍。很有意思的是，在一步步追问“为什么不能把所有资料全塞给大模型”的过程中，竟然把以前学过的 Transformer 底层机制（自注意力、Softmax、权重矩阵、位置编码）全部和工程实践巧妙地关联在了一起。

作为这个专题的第一篇，我按“从直觉问题出发，一路反推到 Transformer 底层约束”的顺序，把上下文工程为什么必不可少讲透。

<!-- lang:en -->

Over the past few years of building LLM applications, prompt engineering has dominated the conversation: how to write a clear instruction, how to assign a role, how to constrain the output format.

As long as interaction stays single-turn — one question, one answer — polishing the prompt usually gets you decent results. But once we start building AI agents that run autonomously across many turns, things change quickly. The model has to call tools in sequence, read files, retrieve external data, and keep revising its judgment based on the results. A single task often involves a dozen or even dozens of loops.

At this stage, what determines the ceiling of an agent's performance is no longer just the opening prompt, but context engineering.

Recently I worked through the first half of "[Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)" published by Anthropic's engineering team, and re-strung the fundamental questions I had dissected over the past few days. Interestingly, as I kept asking "why can't we just stuff everything into the model?", the Transformer mechanisms I learned long ago — self-attention, Softmax, weight matrices, positional encoding — all ended up connecting neatly to engineering practice.

As the first piece in this series, I follow the order of "starting from the intuitive question and reasoning backward all the way to the Transformer's underlying constraints," to thoroughly explain why context engineering is indispensable.

<!-- /bilingual:section -->
## 一、从提示词工程到上下文工程 / 1. From Prompt Engineering to Context Engineering

![从提示词工程到上下文工程：面包店客服案例对比 / From prompt engineering to context engineering: the bakery customer-service case comparison](/halo-notes/articles/assets/x-2133895635560771866/img1.jpg)

### 1. 一个具体例子：面包店客服的两种形态 / 1. A concrete example: the two forms of a bakery customer-service assistant

<!-- bilingual:section -->

<!-- lang:zh -->

提示词工程解决的是单次推理的指令设计问题。借用“面包店客服”这个场景，就能很直观地看出它和上下文工程的分水岭。

如果一开始你只需要一个单轮问答机器人，你会给模型写一段非常清晰的静态提示词：

> 你是一家面包店的客服助手，请用礼貌、简洁的语气回答顾客关于营业时间、门店地址和常见商品价格的咨询。

顾客问“你们周末几点开门？”，模型结合这段提示词一轮答完，任务就结束了。这种场景输入固定、上下文极短，核心就是把措辞和格式调顺。

但如果我们把它升级成真正能处理业务的多轮客服 Agent，情况立刻就变了。比如顾客发来一串诉求：

1. 早上订的生日蛋糕到现在还没送到；
2. 小孩对花生过敏，需要确认配方里有没有坚果；
3. 如果来不及送达，能不能按门店政策退差价。

这时候，开局那两句提示词远远不够。为了解决这一个问题，Agent 必须进入多轮循环：

1. 调用订单工具，拿回一大段包含物流轨迹和商品明细的 JSON；
2. 调用目录工具，拉取蛋糕的完整配料表和过敏原说明；
3. 调用政策工具，翻出门店的迟到赔付和退款条款全文；
4. 综合多轮工具返回的结果，决定是直接给出处理方案，还是因为涉及儿童过敏风险而转接人工。

顺着这个多轮循环，其实也能想明白平时用 Agent 的一个真实感受：为什么你只发了一句短短的话，Agent 却要思考好半天？因为句子里每个关键词背后，它都得顺着去查、去溯源一大堆外部信息，只有把这些信息全拿到手，它才能综合判断当前订单到底符不符合要求。

<!-- lang:en -->

Prompt engineering solves the instruction-design problem of a single inference. The bakery customer-service scenario makes the dividing line between it and context engineering vivid.

If all you need at first is a single-turn Q&A bot, you write the model a very clear static prompt:

> You are the customer-service assistant of a bakery. Please answer customers' questions about opening hours, store address and the prices of common items in a polite and concise tone.

A customer asks "What time do you open on weekends?", the model answers in one pass with this prompt, and the task is done. In this scenario the input is fixed and the context extremely short; the core work is just tuning the wording and format.

But the moment we upgrade it into a multi-turn customer-service agent that actually handles business, everything changes. Suppose a customer sends a string of requests:

1. The birthday cake ordered this morning still hasn't been delivered;
2. Their child is allergic to peanuts, so they need to confirm whether the recipe contains nuts;
3. If delivery can't make it in time, can they get a partial refund under store policy?

Now the two opening lines of the prompt are nowhere near enough. To solve this one problem, the agent must enter a multi-turn loop:

1. Call the order tool and get back a long JSON with logistics tracking and item details;
2. Call the catalog tool and pull the cake's full ingredient list and allergen information;
3. Call the policy tool and dig out the full text of the store's late-delivery compensation and refund terms;
4. Combine the results returned across multiple tool rounds and decide whether to give a resolution directly or escalate to a human because a child allergy risk is involved.

Following this multi-turn loop also explains a familiar feeling when using agents: why does the agent think for so long when you only sent one short sentence? Because behind every keyword in that sentence, it has to look up and trace back a pile of external information — only with all of it in hand can it judge whether the current order actually meets the requirements.

<!-- /bilingual:section -->
### 2. 核心难题：持续迭代的动态筛选 / 2. The core challenge: continuously iterating dynamic curation

<!-- bilingual:section -->

<!-- lang:zh -->

跑到这一步，每一轮送进模型窗口里的东西，早就不是当初那两句静态提示词了，而是混杂了系统指令、工具定义、多轮对话历史、冗长的工具返回数据以及中间状态的完整空间。而且这些数据还会随着循环一轮轮写回窗口，越滚越多。

把所有进入模型窗口的信息统称为上下文（Context）。上下文工程管的事情，不再是怎么写好一句静态指令，而是：在每一次推理前，怎么从庞大的备选信息池里持续做筛选（Curation），只把最关键的高信噪比信息交到模型手里。

<!-- lang:en -->

By this point, what goes into the model's window each round is no longer those two static prompt lines, but a complete space mixing system instructions, tool definitions, multi-turn conversation history, verbose tool-return data and intermediate state. And this data keeps being written back into the window round after round, snowballing.

Everything that enters the model's window is collectively called the context. What context engineering manages is no longer how to write a good static instruction, but: before every inference, how to keep curating from the huge pool of candidate information and hand only the most critical, high-signal information to the model.

<!-- /bilingual:section -->
## 二、第一道约束：Transformer 的 n² 成对计算 / 2. The first constraint: the Transformer's n² pairwise computation

![Transformer 自注意力：从“猫吃鱼”看 n² 成对计算 / Transformer self-attention: pairwise n² computation through the cat-eats-fish example](/halo-notes/articles/assets/x-2133895635560771866/img2.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

没接触过上下文工程时，人最直接的直觉其实很简单：现在大模型动不动几百上千亿参数，窗口还支持 200K 甚至 1M，既然要查订单、配料表和门店条款，干嘛不把所有资料一次性全塞进去，让它自己算完给答案？

光看 Transformer 最核心的自注意力机制（Self-Attention），就能明白为什么这个最直接的办法行不通。

<!-- lang:en -->

Before encountering context engineering, the most natural intuition is simple: today's LLMs have tens or hundreds of billions of parameters and support 200K or even 1M context windows. Since we need orders, ingredient lists and store policies, why not just stuff all the material in at once and let the model compute the answer itself?

Looking only at the Transformer's core self-attention mechanism is enough to see why this most direct approach doesn't work.

<!-- /bilingual:section -->
### 1. 为什么非得两两算一遍？ / 1. Why does every pair have to be computed?

<!-- bilingual:section -->

<!-- lang:zh -->

以前学 Transformer 时我只推过公式，最近在思考上下文工程时，反而想通了一个底层设计问题：为什么自注意力看起来这么像“暴力枚举”？

大模型的本质，是根据前面输入的一句话去预测下一个词。假设现在没有 Transformer，让我们自己从头设计这套算法：输入进来的每个词，对计算机来说本来都是彼此独立的字符串。想把下一个词预测准，起码得把前面所有词都看一遍，搞清楚每个词和其他所有词之间有什么关系。

放在写字符串匹配的常规思路里，最直接能想到的就是暴力枚举：把每个词拿出来，跟句子里的其余所有词两两对照一遍。就像 10 个人排成一排，要了解全部人的信息才能决定下一步，队里每个人都得跟其他所有人见一面、记住名字；只要少见了一个人，手里掌握的信息就不全了。

所以 Transformer 让每个词两两配对，并不是设计得偷懒，而是为了无遗漏地建立全局关联，最直接的一步。

<!-- lang:en -->

When I first learned the Transformer, I only derived the formulas. It was while thinking about context engineering recently that I finally understood an underlying design question: why does self-attention look so much like "brute-force enumeration"?

The essence of a large language model is predicting the next word from the preceding input. Suppose there were no Transformer and we had to design this algorithm from scratch: every incoming word is, to the computer, an independent string. To predict the next word accurately, you at least need to look at all the preceding words and figure out how each word relates to every other word.

In the usual mindset of string matching, the most direct idea is brute-force enumeration: take each word and compare it pairwise against every other word in the sentence. It's like 10 people standing in a row — to know everyone's information before deciding the next move, each person in line has to meet everyone else and remember their names; miss even one person and your information is incomplete.

So the Transformer's pairing of every word with every other word is not lazy design — it is the most direct step toward building global associations without omission.

<!-- /bilingual:section -->
### 2. 从“猫吃鱼”到 100 亿次关联 / 2. From the cat-eats-fish example to 10 billion associations

<!-- bilingual:section -->

<!-- lang:zh -->

拿最简单的“猫吃鱼”举例，假设它被拆成 3 个 token（n = 3），每个词用 4 维特征表示（d = 4），输入就是一张 3 × 4 的特征矩阵 X。

经过线性投影得到 Q（3 × 4）和 Kᵀ（4 × 3）后，两两做矩阵乘法 Q × Kᵀ，特征维度 4 在相乘中消去，最后得到一张 3 × 3 的注意力分数矩阵。“猫”要跟猫、吃、鱼分别算关联，“吃”和“鱼”也一样，一共要算 9 次。

放到 n 个 token 上，就是 n × n，也就是 n² 组成对关系。拿具体数字算一下就直观了：

- 只有 100 个 token 时，两两配对不过 1 万次；
- 但把整本门店条款和海量订单全塞进去，拉到 10 万个 token 时，输入长度只涨了 1000 倍，两两计算却按平方暴涨到了 100 亿次。

一方面计算开销会急剧放大，另一方面面对上百亿组关系，模型根本没法像处理短文本那样精准盯住每一组关键关联。光是这一道 n² 的架构限制，就决定了不能无脑把资料全塞进去。

<!-- lang:en -->

Take the simplest example, "cat eats fish" (猫吃鱼): suppose it is split into 3 tokens (n = 3) and each word is represented by a 4-dimensional feature (d = 4). The input is then a 3 × 4 feature matrix X.

After linear projection we get Q (3 × 4) and Kᵀ (4 × 3). Multiplying pairwise, Q × Kᵀ, the feature dimension 4 cancels out and we end up with a 3 × 3 attention score matrix. "Cat" has to compute associations with cat, eats and fish respectively, and so do "eats" and "fish" — 9 computations in total.

Generalized to n tokens, that is n × n, i.e. n² pairwise relations. Concrete numbers make it vivid:

- With only 100 tokens, pairwise matching is a mere 10,000 computations;
- But stuff in the entire store policy plus massive order history and stretch it to 100,000 tokens: the input length grows only 1,000-fold, while the pairwise computation explodes quadratically to 10 billion.

On the one hand the compute cost balloons dramatically; on the other hand, facing tens of billions of relations, the model simply cannot track every key association as precisely as it does with short text. This single n² architectural limitation alone decides that you cannot mindlessly stuff everything in.

<!-- /bilingual:section -->
## 三、第二道约束：Softmax 归一化与注意力稀释 / 3. The second constraint: Softmax normalization and attention dilution

![Agent 上下文工程：为什么会产生注意力稀释？ / Agent context engineering: why does attention dilution happen?](/halo-notes/articles/assets/x-2133895635560771866/img3.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

顺着上一节往下想，很容易冒出第二个问题：只要显卡够强、算力扛得住 100 亿次计算，把所有资料全塞进去不就行了吗？

依然不行，问题出在算出相关性分数后的下一步：Softmax 归一化。

<!-- lang:en -->

Following on from the previous section, a second question naturally arises: as long as the GPU is strong enough and the compute can handle 10 billion operations, can't we just stuff everything in?

Still no. The problem lies in the next step after the relevance scores are computed: Softmax normalization.

<!-- /bilingual:section -->
### 1. 每行总和卡死在 1，列数越多分得越少 / 1. Each row is locked at a sum of 1 — the more columns, the less each gets

<!-- bilingual:section -->

<!-- lang:zh -->

自注意力算出原始相关性分数后，会对每一行做一次 Softmax：

<!-- lang:en -->

After self-attention computes the raw relevance scores, a Softmax is applied to each row:

<!-- /bilingual:section -->

```text
wᵢ = e^(sᵢ) / (e^(s₁) + e^(s₂) + ... + e^(sₙ))
```

<!-- bilingual:section -->

<!-- lang:zh -->

比如“猫吃鱼”里“猫”这一行的原始分数是 [1.0, 2.0, 1.5]，各自取指数 eˣ 得到 [2.72, 7.39, 4.48]（总和 14.59），再各自除以总和，就得到归一化后的权重 [0.19, 0.51, 0.30]。

这个公式带来了两条硬性质：

1. 分子 e^(sᵢ) 永远大于 0，哪怕某个无关词分数极低，也绝不会真正归零；
2. 每一行的所有权重加起来，严格等于 1。

你可以把总和为 1 看成一份固定的注意力预算（Attention Budget）。拿最简单的平均分来感受一下：

- 3 个词占 3 列，每列能分到 0.33；
- 变成 4 列，每列只剩 0.25；
- 变成 5 列，每列只剩 0.20。

列数越多，每个词能分到的份额就越少。

<!-- lang:en -->

For example, in "cat eats fish" the raw scores of the "cat" row are [1.0, 2.0, 1.5]. Taking the exponential eˣ of each gives [2.72, 7.39, 4.48] (sum 14.59), and dividing each by the sum yields the normalized weights [0.19, 0.51, 0.30].

This formula imposes two hard properties:

1. The numerator e^(sᵢ) is always greater than 0 — even if some irrelevant word scores extremely low, it never truly goes to zero;
2. All weights in each row add up to exactly 1.

You can think of the sum of 1 as a fixed attention budget. Feel it with the simplest even split:

- 3 words in 3 columns, each column gets 0.33;
- With 4 columns, each is left with only 0.25;
- With 5 columns, each is left with only 0.20.

The more columns, the smaller the share each word can receive.

<!-- /bilingual:section -->
### 2. 进阶追问：那 1M 窗口为什么没被稀释到 0？ / 2. A deeper question: why isn't the 1M window diluted to zero?

<!-- bilingual:section -->

<!-- lang:zh -->

聊到这里，其实还会冒出一个很关键的反问：现在很多模型支持 1M（100 万 token）窗口，如果每行总和等于 1，那每个词岂不是被稀释到无穷小、模型早就没法用了吗？

算两笔账就能想通，也正好能看懂 Softmax 为什么非要用指数函数 eˣ：

第一笔账：为什么 1M 窗口还能用？ 因为 eˣ 能把不算大的分差指数级放大，把低分项压到接近 0。假设关键信息“小孩花生过敏”得 20 分，e²⁰ 接近 4.85 亿；哪怕窗口里塞进 100 万个 0 分纯噪音，分母合起来也才 100 万。算完 Softmax，关键信息照样稳拿 99.8% 的注意力，每个无关词趋近于 0。这就是用 eˣ 的妙处：哪怕在超长上下文里，也能把重点明显摘出来。

第二笔账：那为什么 1M 窗口还是会出现注意力稀释？ 真正让长上下文失效的，不是 0 分纯噪音，而是真实业务里大量“长得像、半相关”的干扰信息。比如塞进 1000 条旧订单，里面全带着蛋糕、过敏、退款这些词。

假设真正的关键信息得 14 分（e¹⁴ 约 120 万），每个半相关干扰词得 10 分（e¹⁰ 约 2.2 万）：

- 只有 1 个干扰词时，重点还能稳稳拿走 98.2% 的注意力；
- 一旦堆进 1000 个干扰词，干扰总和飙到 2200 万，重点分到的权重瞬间暴跌到只剩 5.2%。

单个干扰词看权重确实很小，但数量堆起来一样能把分母撑爆，把好不容易摘出来的重点重新淹没掉。

其实这跟人的注意力机制特别像，精力总额同样是有限的。工作里手头只有两三件事时，重心很稳，每件都能盯紧；一旦同时压上来十几件事，精力一分散，很多重要细节就会被忽略。放在感情里也一样，对每个人都想顾及、精力到处分散，到头来往往反而忽略了身边那些真正重要的人。

<!-- lang:en -->

At this point a crucial counter-question comes up: many models now support a 1M (one million token) window. If each row sums to 1, wouldn't every word be diluted to infinitesimal, making the model useless long ago?

Two quick calculations resolve it, and they also show why Softmax must use the exponential function eˣ:

First calculation: why does the 1M window still work? Because eˣ amplifies even modest score differences exponentially, compressing low-scoring items toward 0. Suppose the key information "child allergic to peanuts" scores 20 points — e²⁰ is close to 485 million. Even if the window is stuffed with a million zero-scoring pieces of pure noise, the denominator sums to only a million. After Softmax, the key information still firmly takes 99.8% of the attention, and each irrelevant word approaches 0. That is the magic of eˣ: even in ultra-long contexts, the important parts can still clearly stand out.

Second calculation: then why does attention dilution still occur in the 1M window? What really breaks long contexts is not zero-scoring pure noise, but the large amounts of "look-alike, semi-relevant" interference in real business. For example, stuff in 1,000 old orders, all carrying words like cake, allergy and refund.

Suppose the truly key information scores 14 (e¹⁴ ≈ 1.2 million) and each semi-relevant interfering word scores 10 (e¹⁰ ≈ 22,000):

- With only 1 interfering word, the key information still firmly takes 98.2% of the attention;
- Once 1,000 interfering words pile in, the interference total soars to 22 million, and the weight going to the key information instantly crashes to just 5.2%.

A single interfering word indeed carries little weight, but stack enough of them and they can still blow up the denominator, re-drowning the key information you worked so hard to surface.

This is actually very similar to human attention, whose total budget is likewise limited. At work, when you only have two or three things at hand, your focus is steady and you can watch each one closely; once a dozen things press down on you at once, your energy scatters and many important details get overlooked. The same holds in relationships: trying to care for everyone and spreading your energy everywhere often ends up neglecting the people right beside you who truly matter.

<!-- /bilingual:section -->
## 四、第三道约束：为什么窗口越长，模型越“钝”？ / 4. The third constraint: why does the model get "duller" as the window grows?

![Agent 上下文工程：为什么窗口越长，模型越“钝”？ / Agent context engineering: why does the model get duller with longer windows?](/halo-notes/articles/assets/x-2133895635560771866/img4.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

除了 n² 算力和注意力稀释，平时用长上下文模型还有一个非常明显的体感：明明标着支持 200K 窗口，塞几千字时反应特别敏锐，但拉到十几万字后，模型既不报错也不乱码，却明显变“钝”了。

顺着参数矩阵去推，本质上是训练和推理两边“对不太上”（分布偏移）。

<!-- lang:en -->

Beyond n² compute and attention dilution, there is another very palpable experience when using long-context models: though nominally supporting a 200K window, the model responds sharply when you feed it a few thousand characters, but once stretched past a hundred thousand characters it neither errors nor garbles — it just gets noticeably "duller".

Reasoning along the parameter matrices, the essence is a mismatch between the training and inference sides (distribution shift).

<!-- /bilingual:section -->
### 1. 训练分布偏差：WQ、WK、WV 天生偏好短文本 / 1. Training distribution bias: WQ, WK, WV are born preferring short text

<!-- bilingual:section -->

<!-- lang:zh -->

模型训练阶段反向传播真正学出来并冻住的，是 WQ、WK、WV（以及 FFN）这些权重矩阵里的数值。

但现实里绝大多数高质量语料都是几百到几千字的短文本，加上长序列按 n² 训练极度烧卡，模型绝大部分算力和数据都是在短窗口（比如 4K、8K）上训完的，只是在收尾阶段才拿少量长文本突击扩窗。

也就是说，这套冻结在模型里的权重矩阵，天生就是按短文本的跨度和关联习惯磨合出来的，对跨十几万字的长程推理缺乏足够的训练经验。

<!-- lang:en -->

What backpropagation actually learns and freezes during training are the numbers inside the weight matrices WQ, WK, WV (and the FFN).

But in reality the vast majority of high-quality corpus is short text of a few hundred to a few thousand characters. Combined with the fact that training long sequences at n² cost burns GPUs ferociously, most of the model's compute and data go into short windows (say 4K, 8K); only at the finishing stage is a small amount of long text used for a crash window extension.

In other words, this set of weight matrices frozen into the model is innately honed for the span and association habits of short text, lacking sufficient training experience for long-range reasoning across hundreds of thousands of characters.

<!-- /bilingual:section -->
### 2. 位置编码插值：刻度挤密，位置分辨率变糊 / 2. Positional encoding interpolation: compressed gradations, blurred positional resolution

<!-- bilingual:section -->

<!-- lang:zh -->

现代主流模型大多用 RoPE（旋转位置编码）来感知词序：先由输入乘 WQ、WK 投影出 Q 和 K，再对它们施加按位置递增的旋转角度，靠角度差判断两个词离得有多远。

如果模型最初是在 4K 长度上训的，工程上要把窗口扩到 128K（拉长 32 倍），常用手段是位置编码插值（Position Encoding Interpolation）：把原本每词的旋转步长缩小 32 倍，硬把十几万个词全部塞进模型原本熟悉的 4K 角度区间里。

就像拿一把 10 厘米的尺子强行等比拉长去量 1 米，虽然能硬量完，但刻度被挤密了 32 倍，分辨率大幅下降。相邻词之间的距离感变得模糊，经过投影和位置编码后的数据，跟 WQ、WK、WV 训练时习惯的分布偏差越来越大，算出来的注意力分数自然越容易失准。

所以把这几道约束放在一起，有一个非常关键的工程结论：长窗口不是到了上限突然崩溃的断崖，而是一种渐进式的性能退化梯度（越长越钝）。 业内在“大海捞针”评测里反复观察到的上下文腐烂（Context Rot），背后正是这些机制共同作用的结果。

<!-- lang:en -->

Most modern mainstream models use RoPE (rotary positional encoding) to perceive word order: the input is first multiplied by WQ and WK to project Q and K, then rotation angles increasing with position are applied to them, and the distance between two words is judged by their angular difference.

If the model was originally trained at 4K length and engineering needs to stretch the window to 128K (32× longer), the common method is position encoding interpolation: shrink the per-word rotation step by 32×, forcibly squeezing over a hundred thousand words into the 4K angular range the model originally knew.

It is like taking a 10-centimeter ruler and forcibly stretching it proportionally to measure 1 meter: you can just barely finish the measurement, but the gradations are compressed 32× and the resolution drops sharply. The sense of distance between adjacent words blurs, and the data after projection and positional encoding deviates further and further from the distribution WQ, WK and WV were trained to expect, so the computed attention scores naturally lose accuracy.

Putting these constraints together yields a crucial engineering conclusion: the long window is not a cliff that suddenly collapses at its limit, but a gradual performance-degradation gradient (the longer, the duller). The context rot repeatedly observed in the industry's "needle in a haystack" evaluations is precisely the result of these mechanisms acting together.

<!-- /bilingual:section -->
## 五、回到第一性原理：上下文工程的核心目标 / 5. Back to first principles: the core goal of context engineering

<!-- bilingual:section -->

<!-- lang:zh -->

从面包店客服的多轮循环出发，一路拆完 Transformer 的 n² 成对计算、Softmax 注意力稀释、训练分布偏差与位置编码插值，上下文工程的核心目标就非常清晰了，直接用 Anthropic 原文里的那句话来收束最准确：

找到能最大化预期行为概率的、最小的高信噪比 token 集合（the smallest possible set of high-signal tokens）。

这句话定下了后面所有上下文工程手段的基调。无论是系统提示词设计、工具返回裁剪、按需检索、历史摘要压缩，还是子代理隔离，本质上都不是花哨的技巧，而是在 Transformer 底层约束短期内无法彻底改掉的前提下，守住有限的注意力预算，在每一轮推理前只把当下真正必要、高信噪比的信息交到模型手里。

<!-- lang:en -->

Starting from the bakery customer-service multi-turn loop and dissecting all the way through the Transformer's n² pairwise computation, Softmax attention dilution, training distribution bias and positional encoding interpolation, the core goal of context engineering becomes crystal clear — Anthropic's own words close it most precisely:

Find the smallest possible set of high-signal tokens that maximizes the probability of the desired behavior.

This sentence sets the tone for every context-engineering technique that follows. Whether it is system-prompt design, trimming tool returns, on-demand retrieval, compressing history into summaries, or sub-agent isolation — none of these are fancy tricks in essence. They are all about holding the line on the limited attention budget under the premise that the Transformer's underlying constraints cannot be fundamentally changed any time soon: before every inference, hand the model only the information that is truly necessary and high-signal right now.

<!-- /bilingual:section -->

*原文参考：Anthropic Engineering，《[Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)》 / Reference: Anthropic Engineering, "Effective context engineering for AI agents"*

<!-- bilingual:section -->

<!-- lang:zh -->

这一篇把“为什么必须做上下文工程”的底层逻辑彻底立住了。下一篇正式进入解法部分：一个高信噪比的上下文应该由哪些部分构成，以及系统提示词的“合适高度（Right Altitude）”和工具接口到底该怎么设计。

<!-- lang:en -->

This piece firmly establishes the underlying logic of why context engineering is necessary. The next piece formally enters the solution part: what components a high-signal context should consist of, and how exactly the "right altitude" of the system prompt and the tool interfaces should be designed.

<!-- /bilingual:section -->
