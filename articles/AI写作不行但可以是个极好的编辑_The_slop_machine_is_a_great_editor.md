# AI 写作不行，但可以是个极好的编辑 / The slop machine is a great editor
- 原始链接：https://felixrieseberg.com/the-slop-machine-is-a-great-editor/
- 作者：Felix Rieseberg（@felixrieseberg）
- 发布时间：2026-12-04

---

![封面：Carl Spitzweg《穷诗人》（Der arme Poet，1839）——诗人躺在阁楼床上，打着伞构思诗句 / Cover: Carl Spitzweg, "Der arme Poet" (1839) — a poor poet composing verse in his attic bed under an umbrella](/halo-notes/articles/assets/slop-machine-editor/cover.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

在加入 Anthropic、投身于 Claude 的工作之前，我学的是德国文学，日复一日地攀登德语这座大山，与它的散文和诗歌搏斗。在另一个平行宇宙里，我大概会在诗歌工厂上班，而不是在做真正有用的人工智能软件。

我们正在目睹 AI 继彻底改变了编程之后，又在数学上迅速超越人类——但即便如此，我们仍然可以说：还没有哪家 AI 实验室解决了写作。我亲眼看到 Claude 在一个又一个领域里突飞猛进，而那些批评 AI 和大模型的人曾反复告诉我这些领域永远不会被攻克。所以我也不敢断言，写作——无论是创作性的还是技术性的——会永远由人类领先。但今天，纯粹的 AI 产出仍然令人沮丧：我们总算走出了「你说得太对了！」的密室，但你不太可能一次就生成一篇让我愿意读下去的长文。很多 AI 写出来的东西，听起来就像电梯音乐的文字版。

对于在 AI 矿山里干活的人来说，这并不奇怪。很难代表所有人发言，但如果说这里存在一个集体的话，我们普遍认为 AI 会先拿诺贝尔奖，后拿普利策奖。这不是因为大家没有努力——你可能会好奇，为什么我宁可写一整篇博客，也不直接在产品里把这个问题修掉。文章的结尾我会谈到这一点。

目前的情况是：即便用户愿意投入时间和资源换取更好的文字，用大语言模型生成一片望不到边的劣质内容海洋依然太容易了。我们很多人都希望 AI 写东西能像写代码一样好。没有人想对用户说「是你用法不对」。

**话虽如此，我确实认为很多人就是用错了。** 我相信你*可以*用 AI 来提升你的写作。问题的根源，我认为是一个被误导的信念：人们以为艺术创作靠的是某种神启——仿佛艺术家坐下来，伟大的散文、诗歌、绘画或音乐就会自然流淌出来。这对极少数天纵之才或许成立，但绝大多数优秀的写作者都在刻苦工作，通常依靠打磨多年的流程。他们有自己的工具和工作流，有方法和实践。好的写作不是才华撞大运的意外产物。你读过的大多数伟大文本，都是被人一句一句苦心经营出来的。暗示这些匠人没有为此付出艰苦努力，是对他们赤裸裸的侮辱。

这是需要内化的核心观念：写作是有工具和工作流的，而 Claude 可以成为练习这些工具的出色伙伴。所以在这篇文章里，我给几条提升写作的建议。这些建议与具体模型无关。

<!-- lang:en -->

Long before joining Anthropic and working on Claude, I studied German literature, engaging the mountain that is the German language and wrestling with its prose and poetry. In a different universe, I'd be working at the poetry factory rather than on really helpful AI software.

While we're watching AI become superhuman in math shortly after having already transformed coding, we can still say that no AI lab has solved writing. I have watched Claude become dramatically better in a number of domains AI and LLM critics have repeatedly told me would never be conquered, so I'm hesitant to predict that writing, both creative and technical, will forever see humans in the lead. Today, pure AI output is still frustrating: We managed to escape the "You're absolutely right!" backrooms, but you're unlikely to one-shot a long document I will gladly read. A lot of AI writing sounds like the textual manifestations of elevator music.

This isn't particularly surprising to people working in the AI mines. It's hard to speak for everyone else, but if there's such a thing as a collective here, we generally believe that AI will win Nobel Prizes before it wins a Pulitzer. It's not for lack of trying — you might be wondering why I don't just fix this problem in the product instead of writing a whole blog post about it. I'll get to that at the end.

For now, it's still too easy to have LLMs generate a never-ending sea of slop, even for users who are willing to invest time and resources in exchange for better text. Many of us would like for AI to be as good at writing as it is at coding. Nobody wants to tell a user they're holding it wrong.

**That said, I do think many people are holding it wrong.** I believe that you *can* use AI to improve your writing. At the root of the problem is, I think, a misguided belief that art is created through something like divine intervention, as if the artist sits down and the great prose, poetry, painting, or music simply flows out of them. That might be true for a few exceptional geniuses, but the vast majority of excellent writers work hard, often using processes they've refined for many years. They have tools and workflows, methods and practices. Good writing isn't just some lucky accident of talent. Most great text you've read was carefully labored over. It's outright insulting to those craftspeople to suggest that they didn't work hard for it.

This is the central idea to internalize: There are tools and workflows here, and Claude can be an excellent partner in exercising them. So, in this post, a few tips on how to improve your writing. This advice is model-agnostic.

<!-- /bilingual:section -->
## 真的要言之有物 / Actually have something to say

<!-- bilingual:section -->

<!-- lang:zh -->

我常常惊讶于有那么多笔墨被挥霍，却看不出任何目的。动笔之前，你首先需要思考：无论你是在费力地给身处困境的朋友写信，还是被公司流程逼着写一份「产品需求文档」，都请帮自己一个忙——先把想法理清楚。

我很少一开始就知道自己到底想说什么。我的写作，无论是工作文档还是像这样的博客文章，都始于一些粗糙的、难以表达清楚的想法。大多数人都是如此。作为 staff+ 工程师的管理者，我工作中很重要的一部分，就是帮助聪明人把他们的想法表达清楚。为此，我会把他们的想法按我理解的方式复述回去，问他们是否考虑过某些可能遗漏的视角，并挑战其中较弱的部分。除了想法本身，还要问：谁应该读这篇东西，我们希望他们读完后做什么？是想让他们改变行为、调整自己的思考方式，还是仅仅知道有这么回事？

问出所有这些问题，帮助同事更好地理解他们想说的事、想说给谁听、为什么而写，是我能帮上的最大的忙。我确实也会帮着改文案，这一点后面会谈到，但没有什么比思考这一步对最终成品质量的影响更大。

在我看来，很多模型作为思考伙伴已经超越了人类。它们拥有横跨各种领域的海量知识，能以犀利的清晰度对论点做红队测试，还有无穷的耐心陪你探索想法。

我和 Claude 对话的方式，就像和一位编辑聊天。刚起步的时候，我的想法通常是脑子里一团乱糟糟的词语沙拉。大语言模型会耐心地读完口述的意识流，这让整个过程快了不少。如果你想要一个简单的起手提示词，可以用这个：

> 我想写一篇关于 \[主题\] 的文章，但我还不确定自己到底想说什么。帮我理清我自己的思路、信念和观点。定期用你自己的话向我解释我的想法，好让我看清自己真正想表达什么。提出我可能遗漏的视角，并像一个持怀疑态度的读者那样质疑我。务必帮我们确定：读者是谁，我们为什么希望他们读这篇文章，我们希望他们读完之后做什么。目前，先不要替我写任何成文。
>
> 下面是我的想法：\[词语沙拉\]

<!-- lang:en -->

I'm often surprised by how much ink is spilled without discernible purpose. Before you write, you first need to think: Whether you're laboring over a letter to a friend in a difficult situation or being forced to come up with a "Product Requirements Document" because some corporate process requires one, do yourself the favor of clarifying your thinking.

I rarely know what I'm actually trying to say. My writing, both for documents at work and for blog posts like this one, starts with rough ideas that I have trouble articulating well. This is the case for most people. As a manager of staff+ engineers, a good part of my job is helping smart people communicate their ideas. To do that, I play their ideas back to them the way I understood them, ask them if they considered specific perspectives they may have missed, and challenge weaker parts. Beyond the idea, who's supposed to read it, and what do we want them to do? Do we want them to change behavior, adapt their own thinking, or merely take notice?

Asking all of these questions and helping my colleagues get a better understanding of what they're trying to say, to whom, and for what purpose, is the most helpful I can be. I do help with actual copy, too, as we'll get to later, but nothing influences the quality of the final product as much as the thinking step.

Many models are, in my opinion, already superhuman at being a thought partner. They have vast knowledge of all kinds of domains, can red-team arguments with piercing clarity, and have infinite patience to explore thoughts.

I engage Claude in a conversation the way I'd chat with an editor. When I'm just getting started, my ideas are usually a messy word salad in my head. LLMs will patiently read a dictated stream of consciousness, which speeds things up. If you'd like a simple starting prompt, you could use this one:

> I want to write about \[topic\], but I don't know exactly what I'm trying to say. Help me understand my own thoughts, beliefs, and opinions. Regularly explain my own thoughts to me in your own words so I gain perspective on what I'm actually trying to say. Bring up perspectives I may have missed, and challenge me the way a skeptical reader would. Make sure we pin down who the audience is, why we want them to read our text, and what we'd like them to do. For now, don't write any prose for me.
>
> Here's what I'm thinking: \[word salad\]

<!-- /bilingual:section -->

## 先搭一个大纲 / Create an outline

<!-- bilingual:section -->

<!-- lang:zh -->

普利策奖得主 John McPhee 在普林斯顿教了四十年写作。他那篇《[结构](https://www.newyorker.com/magazine/2013/01/14/structure?ref=felixrieseberg.com)》本身就非常值得一读，不过可以概括为：无论你写的是虚构还是非虚构，文本的骨架都将在很大程度上决定你的文章是否容易读懂——更重要的是，读者到底愿不愿意读下去。

关于结构，有出人意料多的研究。你可能听说过著名的「倒金字塔」结构：报纸文章的读者应该能在任何地方停下，错过的只是较不重要的信息。这类体系数不胜数。好消息是：任何好用的前沿模型都知道如何运用它们。

如果你之前已经把想法和意图理清楚了，模型大概率能出色地提出大纲。我个人更偏好在请教 Claude 之前自己先写一个大纲，确保先形成不带偏见的自己的判断。但无论一个模型的创意写作有多糟，它在提出出色结构方面可能非常优秀。

如果你想看看有哪些选择，可以从这个提示词开始：

> 我想表达 \[我的核心论点\]。请为这篇文章提出三到四种结构方案，每种采用不同的方法，比如倒金字塔、叙事结构、或问题—解决方案。每个方案，请按章节给我一行大纲，并告诉我读者在读完这一节时应该已经知道或感受到什么。先不要写任何成文。

<!-- lang:en -->

Pulitzer Prize–winning John McPhee has taught writing at Princeton for four decades. His essay "[Structure](https://www.newyorker.com/magazine/2013/01/14/structure?ref=felixrieseberg.com)" is an excellent read on its own, but to summarize: Whether you're writing fiction or non-fiction, your text's skeleton will play a star role in determining whether your text is easy to follow and, more importantly, whether people even want to.

There's a surprising amount of science about structure. You may have previously heard of the famous inverted pyramid, dictating that for newspaper pieces, a reader should be able to stop reading at any point, having missed out only on less important information. There are countless more systems here. Good news: Any good frontier model will know how to apply all of them.

If you've previously done a good job of clarifying your thinking and intent, the model will likely do an excellent job proposing an outline. I prefer to write an outline myself, before engaging Claude, to make sure I form my own opinion without bias. But as bad as a model might be at creative writing, it might be excellent at proposing a great structure.

If you want to see some options, start with this prompt:

> I'm trying to articulate \[my broader points\]. Propose three to four structure options for this piece, each built on a different approach, like an inverted pyramid, a narrative, or problem and solution. For each one, give me a one-line outline per section and tell me what the reader should know or feel at the end of it. Don't write any prose yet.

<!-- /bilingual:section -->
## 先写一版（注定扔掉的）草稿 / Write a (throwaway) draft

<!-- bilingual:section -->

<!-- lang:zh -->

我们很多人都在闪烁的光标前盯着看半天，才勉强进入心流。如果你让打字的手指去写一版你笃定要扔掉的草稿，让它们动起来就容易多了。《纽约客》前特约撰稿人 [Adam Davidson](https://adamdavidson.com/?ref=felixrieseberg.com) 曾告诉我他的方法：把第一稿命名为「去你的，\[编辑的名字\]」——压力瞬间就没了，因为你显然不会把这样的东西发给编辑。

你也应该写一版脏草稿。到这一步，所有的苦活都已经做完了。现在可以让思绪流淌成文字，只管写出一篇垃圾就好。我不建议把这一步交给模型。对我来说，写作是对手头话题进行批判性思考的练习。即使有一天我们真的生活在 Claude 写得比我好的世界里，我也不想错过这份好处——更好地理解自己的立场和想法。

<!-- lang:en -->

Many of us stare at the blinking cursor for a while before we manage to get into a flow. It's easier to get the typing fingers moving if you ask them to write a draft you're certain you'll throw away. Former New Yorker staff writer [Adam Davidson](https://adamdavidson.com/?ref=felixrieseberg.com) told me about his method of titling the first draft "Screw you, \[name of editor\]", which took the pressure off, because you obviously wouldn't send that to your editor.

You too should write a dirty draft. You've done all the hard work at this point. Now you can let the thoughts flow into words. Just write a garbage piece. I recommend against giving this part to the model. For me, writing is an exercise in critically thinking about the topic at hand, and even once we live in a world where Claude will write better than me, I wouldn't want to miss out on the benefit of understanding my own positions and thoughts better.

<!-- /bilingual:section -->

## 让模型当你的编辑 / Employ the model as an editor

<!-- bilingual:section -->

<!-- lang:zh -->

有了这版注定扔掉的草稿之后，你就可以雇一个你选的模型来当文字编辑了。具体来说，我会让 Claude 像第一位读者那样读我的草稿：你在哪里读丢了？你觉得我在主张什么？哪个段落你会跳过？哪里的语法奇怪、比喻用滥了、或者节奏就是不对？我建议把这个任务交给一个全新的会话——一个没有参与过文本创作的会话。

Claude 很擅长把言之有物的部分和那些不那么有趣、有用、甚至不那么必要的部分区分开。Stephen King 在《写作这回事》（*On Writing*）里有个公式：第二稿 = 第一稿 − 10%，我认为这是条好规矩。标记出每一个含糊其辞、每一个「非常」、每一句仅仅是在预告下一句的句子。

这也是我进入「读、改、再读」循环的好时机。我在一篇文字上花多少时间，取决于它对我有多重要；越重要，我就越少让 Claude 替我重写。话虽如此，看看 Claude 改写的个别句子和段落对我很有帮助。「我不喜欢这里的节奏，你能给我五个更好的变体吗？」是我常用的一个很有用的提示词。

<!-- lang:en -->

Once you have your throwaway draft, you can employ a model of your choosing as a copy editor. Concretely, this means that I ask Claude to read my draft the way a first reader would: Where did you get lost? What do you think I'm claiming? Which paragraph would you skip? Where is the grammar odd, metaphors overused, or the flow just bad? I recommend giving this task to a new session, one that was not involved in crafting the text itself.

Claude is good at separating the pieces that have something to say from less interesting, useful, or even necessary parts. Stephen King's formula in *On Writing* is that the second draft equals the first draft minus 10%, which I believe is a good rule. Flag every hedge, every "very", every sentence that merely announces the next one.

This is also a good point for me to engage in a "read, fix, read again" loop. How much time I spend on the text is based on how important it is to me, and the more it matters, the less I'll ask Claude to rewrite it for me. That said, it helps me to see Claude's versions of individual sentences and paragraphs. "I don't like the flow here, can you give me five variations that are better?" is a helpful prompt I employ often.

<!-- /bilingual:section -->

## 玩弄语言 / Play with language

<!-- bilingual:section -->

<!-- lang:zh -->

最后，给不无聊的写作一条通用建议：别把一切看得太严肃。你可能听说过，我们德国人热衷于造词，把语言零件拼装成前所未见、前所未闻的新组合：*Schadenfreude*（幸灾乐祸）、*Fernweh*（远方乡愁）、*Waldeinsamkeit*（林中孤寂）。考虑到德国人整体的性情，德语竟是我所知道的最具游戏精神的语言，这很令人意外。如果我们德国人都能不把它看得太重，你也可以。

我不认为写好文章需要特别的天赋，也不认为靠才华。我认为这是一项技能，可以像学写 JavaScript 或学攀岩一样习得。对我来说，最重要的部分是玩各种讲故事和写作的工具，弄清哪些适合自己。也许你更像叔本华，喜欢用寻常的词语说有趣的事。又或者你偏爱什克洛夫斯基的[陌生化](https://en.wikipedia.org/wiki/Defamiliarization?ref=felixrieseberg.com)（ostranenie）路子，重新引入事物的陌生感，让人们获得新的视角。

你不必知道自己想追随哪位大师。仅仅知道这些模型能帮你运用写作的工具与流程，就足以帮助除了最顶尖的人类作家之外的所有人改进自己的文字。

<!-- lang:en -->

Lastly, a bit of general advice for writing text that isn't boring: Don't take it all too seriously. You may have heard that we Germans have an affinity for creating words, arranging their linguistic pieces into new combinations never seen or heard before: *Schadenfreude*, *Fernweh*, *Waldeinsamkeit.* Given the general disposition of Germans, it's surprising that it's the most playful language I know. If we can take it not too seriously, so can you.

I don't think it takes a particular genius to write well. I don't think it's talent, either. I think it's a skill that can be learned no less than one can learn to write JavaScript or to pick up rock climbing. The most important part is, to me, playing with various storytelling and writing tools, figuring out which ones work well for you. Maybe you're more of a Schopenhauer, preferring to say interesting things with ordinary words. Or maybe you like the Shklovsky approach of [ostranenie](https://en.wikipedia.org/wiki/Defamiliarization?ref=felixrieseberg.com), reintroducing the strangeness of things so that people gain new perspectives.

You don't have to know which of the old masters you'd like to follow. Merely knowing that the models can help you employ tools and processes for writing will help all but our best human writers improve their texts.

<!-- /bilingual:section -->
# 为什么这件事这么难？/ Why is this so hard?

<!-- bilingual:section -->

<!-- lang:zh -->

这当然是一个被大量研究的课题，所以请原谅下面的总结既不精确又很粗略。话虽如此，我相信粗略了解大语言模型在不同领域会有什么样的进展是有用的，因为它应该决定你在何时、以何种方式期待 AI 的帮助。

有很多人正在努力从模型层面解决「写作问题」。训练模型去擅长一件容易验证和测试的事情——比如编程或数学——总体上是更容易的：证明非对即错。虽然两者都涉及品味与优雅，但对计算机来说，在没有人类参与的情况下测试某个答案是否「正确」要容易得多。

好的段落没有代码那样的测试套件，所以模型只能根据人类给文本打的分数来学习。如果你想知道这是怎么运作的，可以看看我的项目 [Language Model Builder](https://languagemodelbuilder.com/?ref=felixrieseberg.com)，它让你亲手把玩直接偏好优化（DPO）的过程。在文本这件事上，多项研究发现，人类评分者会稳定地把[熟悉的](https://arxiv.org/abs/2510.01171?ref=felixrieseberg.com)、[顺耳的](https://arxiv.org/abs/2310.13548?ref=felixrieseberg.com)那团文字打得比更[有创意、更令人意外的](https://arxiv.org/abs/2505.00047?ref=felixrieseberg.com)文本更高。于是就有了第一个问题：计算机是高品味文本的糟糕裁判，而大规模的人类又不擅长给出高质量的反馈。

还有第二个问题：评分一次只评判一个答案。「你说得太对了」单独拎出来并不算糟糕，但如果你每隔三条消息就要读一遍，那就真的很烦人。AI 文本之所以给人电梯音乐的感觉，那种千篇一律，只有在许多文本并排时才看得出来。

我相信，我们终会拥有能写出机智、令人意外、且风格足够多样、不会让我们人类翻白眼的大语言模型。就目前而言，模型似乎是比作者出色得多的编辑——而你手边随时有一位编辑，你的写作多半会变得更好。

本文配图是 Carl Spitzweg 的《[穷诗人](https://en.wikipedia.org/wiki/The_Poor_Poet?ref=felixrieseberg.com)》（Der arme Poet，1839）。

<!-- lang:en -->

This is, of course, the subject of much research, so forgive me for how imprecise and broad the following summary is. That said, I believe having a rough understanding of what kind of progress to expect in different domains from large language models is helpful, because it should inform how and when you expect AI to be most helpful.

Plenty of people are working hard to fix the "writing problem" at the model layer. It's generally easier to train models to excel at something that is easy to verify and test, like coding or math: A proof is right or wrong, and while there is certainly taste and elegance involved in both, it's much easier for a computer to test without a human in the loop whether any given answer is "correct".

There's no code-like test suite for a good paragraph, so models learn from how humans rate text. If you'd like to see how this works, please check out my project [Language Model Builder](https://languagemodelbuilder.com/?ref=felixrieseberg.com), which lets you play with the process of direct preference optimization (DPO). When it comes to text, multiple studies have found that humans reliably rate the [familiar](https://arxiv.org/abs/2510.01171?ref=felixrieseberg.com), [agreeable](https://arxiv.org/abs/2310.13548?ref=felixrieseberg.com) blob of text higher than something more [creative and surprising](https://arxiv.org/abs/2505.00047?ref=felixrieseberg.com). So, the first problem: Computers are terrible judges of high-taste text, and humans at scale aren't great at giving high-quality feedback.

There's a second problem: Ratings judge one answer at a time. "You're absolutely right" on its own isn't exactly terrible, but it sure is annoying if you keep reading it in every third message. The sameness that makes AI text feel like elevator music only shows up across many texts.

I'm confident that we'll eventually get large language models capable of writing witty, surprising text in enough styles that we humans won't roll our eyes at it. For now, models seem to be much better editors than authors, and your writing will probably get better with an editor at your disposal.

The image for this post is by Carl Spitzweg, "[Der arme Poet](https://en.wikipedia.org/wiki/The%5FPoor%5FPoet?ref=felixrieseberg.com)" (1839)

<!-- /bilingual:section -->
