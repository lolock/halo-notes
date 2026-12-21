# 怎么让 Gemini 4 Neon 做出苹果风的 UI 动效 / How to Make Gemini 4 Neon Produce Apple-Style UI Motion

- 原始链接：https://x.com/vaneailab/status/2130228591401251178
- 作者：不叫韦恩（[@VaneAILab](https://x.com/VaneAILab)）
- 发布时间：2026-12-08
- X Article：https://x.com/i/article/2129993990032195586

---

![封面：如何用 Gemini 4 Neon 做出苹果风 UI 动效，5 步流程加 3 条可直接复制的提示词 / Cover: How to make Apple-style UI motion with Gemini 4 Neon, 5-step workflow plus 3 copy-paste prompts](/halo-notes/articles/assets/x-2130228591401251178/cover.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

我昨晚用 Gemini 4 Neon 做了一条苹果风格的 UI 动效视频

第一版很难看。第二版我直接拿来用了。

两版用的是同一个模型、同一套渲染工具，差别全在我怎么跟它说话。下面是整个过程，包括我踩的坑和能直接复制的提示词。

<!-- lang:en -->

Last night I used Gemini 4 Neon to make an Apple-style UI motion video.

The first version looked awful. The second version I just used as-is.

Both versions used the same model and the same rendering tools; the difference was entirely in how I talked to it. Below is the whole process, including the pitfalls I hit and prompts you can copy directly.

<!-- /bilingual:section -->

---

## 一、先说第一版为什么难看 / 1. Why the First Version Looked Bad

![第一版 6 格动效：深黑底、霓虹光晕与 HUD 式技术读数 / First version: six cells of dark neon and HUD-style readouts](/halo-notes/articles/assets/x-2130228591401251178/img1.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

它交出来的东西技术上没毛病：WebGL2 着色器、玻璃折射、RGB 色散、液滴融合，全都做出来了。但画面是这样的：

- 黑格子里加了霓虹蓝紫绿的光晕
- 每格背后铺了网格线、四角十字准星
- 每格角落都有等宽字体的技术读数，比如STRETCH 116%、GAP 0PX
- 按钮背后塞了彩色斜条纹，就为了证明看，折射是真的

一句话：它在炫技。每一格都在喊我很复杂。

苹果的东西不是这样的。苹果是删到不能再删。

问题出在我身上，我没告诉它不要什么。

<!-- lang:en -->

Technically what it delivered had nothing wrong with it: WebGL2 shaders, glass refraction, RGB dispersion, liquid-drop merging — it built all of them. But the picture looked like this:

- Neon blue, purple and green glows added inside black cells
- Grid lines and four-corner crosshairs laid behind every cell
- Monospace technical readouts in every corner, like STRETCH 116%, GAP 0PX
- Colorful diagonal stripes stuffed behind the buttons, just to prove that the refraction was real

In a word: it was showing off. Every cell was shouting how complex it was.

Apple's stuff isn't like that. Apple is about cutting until there is nothing left to cut.

The problem was mine: I never told it what not to do.

<!-- /bilingual:section -->

---

## 二、第二版我只改了三句话 / 2. I Changed Only Three Sentences in the Second Version

![第一版（左，黑白炫技）与第二版（右，纯白与苹果灰）逐格对比 / Side-by-side comparison: first version on the left, black-and-white showmanship; second version on the right, pure white and Apple gray](/halo-notes/articles/assets/x-2130228591401251178/img2.png)

<!-- bilingual:section -->

<!-- lang:zh -->

关键是三个变化：

1. 纯白 #FFFFFF 和 iOS 系统浅灰 #EFEFF4 交替。深色一去掉，霓虹光晕就没地方放了。
2. 这个词让它主动删掉了网格线、准星、读数和装饰条纹。
3. 它换成了真正的 iOS 控件：开关、分段选项卡、音量滑块、Continue 按钮、Get Started、搜索栏。不再是自己发明的抽象形状。

结果每一格就只剩一个控件，放在正中间，周围全是空白。看起来反而更贵。

教训：做苹果风，告诉模型删什么比告诉它加什么更重要。

<!-- lang:en -->

Three changes were the key:

1. Alternate pure white #FFFFFF with iOS system light gray #EFEFF4. Once the dark background is gone, the neon glow has nowhere to sit.
2. This word made it delete the grid lines, crosshairs, readouts and decorative stripes on its own.
3. It switched to real iOS controls: switches, a segmented tab bar, a volume slider, a Continue button, Get Started, and a search bar. No more abstract shapes it invented itself.

As a result, each cell had just one control, placed dead center, with blank space all around. It somehow looked more expensive.

Lesson: for an Apple look, telling the model what to remove matters more than telling it what to add.

<!-- /bilingual:section -->

---

## 三、真正起作用的是前面的准备 / 3. What Really Mattered Was the Preparation Up Front

<!-- bilingual:section -->

<!-- lang:zh -->

第二版能一句话改对，是因为前面我做了一件事：先让它学，再让它做。

<!-- lang:en -->

The second version could be corrected in one sentence because I had done one thing earlier: let it learn first, then let it make.

<!-- /bilingual:section -->

## 1. 别给形容词，给一个参考 / 1. Don't Give Adjectives, Give a Reference

<!-- bilingual:section -->

<!-- lang:zh -->

我没跟它说做得高级一点要有苹果感。这种词它听不懂，或者说每次理解都不一样。

我给的是苹果手机液态玻璃组件的截图，然后说：

> 我特别喜欢的苹果液态玻璃 UI，你可以学习一下吗？

它派了一个浏览器去看了截图。回来给我一份拆解：材质怎么分、阴影怎么算、弹簧参数是多少、每个组件的动作是什么。

参考找什么都行：苹果官网、你喜欢的 App、别人做好的组件库。

懒得找的话，直接拿我 dinggao.design 里的动效当参考也行。

<!-- lang:en -->

I didn't tell it to make it look more premium, to have an Apple feel. It doesn't understand words like that — or rather, it understands them differently every time.

What I gave it was screenshots of Apple’s iPhone Liquid Glass components, and then I said:

> I really like this Apple Liquid Glass UI — could you study it?

It sent a browser to look at the screenshots and came back with a breakdown: how the materials are layered, how the shadows are calculated, what the spring parameters are, and what motion each component performs.

Any reference works: Apple's website, an app you like, a component library someone else has built.

If you can't be bothered to look, you can just use the motion effects at my dinggao.design as the reference.

<!-- /bilingual:section -->

## 2. 让它把感觉写成数字 / 2. Make It Write the Feelings as Numbers

<!-- bilingual:section -->

<!-- lang:zh -->

接着我让它把学到的东西整理成一份设计规范。这一步是整件事里最值钱的。

整理出来的东西长这样：

- 控件高度只有三档：32 / 40 / 48 px
- 两个玻璃按钮之间至少 8px，不然会粘在一起
- 主色是苹果系统蓝 #3291FF，正文色 #1D1D1F
- 按压弹簧：ω=16, ζ=0.6
- 悬停时 X 轴 ω=17, ζ=0.42，Y 轴 ω=12, ζ=0.34

最后这条特别有意思。两个轴的弹簧频率故意不一样，所以按钮被碰到时，横向和纵向的晃动对不上拍，看起来就像液体在晃，而不是一块橡皮在弹。

这种细节，你用要有液体感是说不出来的。但写成数字，模型每次都能做对。

<!-- lang:en -->

Then I had it organize what it had learned into a design specification. This step was the most valuable part of the whole thing.

What it came out looking like:

- Control heights come in only three tiers: 32 / 40 / 48 px
- Leave at least 8px between two glass buttons, otherwise they stick together
- Primary color is Apple system blue #3291FF; body text color is #1D1D1F
- Press spring: ω=16, ζ=0.6
- On hover, X axis ω=17, ζ=0.42; Y axis ω=12, ζ=0.34

That last one is especially interesting. The spring frequency on the two axes is deliberately different, so when the button is touched, the horizontal and vertical wobble fall out of phase with each other — it looks like liquid sloshing rather than a piece of rubber bouncing.

You can't get this detail across by saying it should feel liquid. But written as numbers, the model gets it right every time.

<!-- /bilingual:section -->

![规范示意：同频弹簧像硬橡皮，X/Y 异频弹簧像液体；按钮间距至少 8px 时彼此独立，低于 6px 会粘连 / Spec diagram: a uniform spring feels like hard rubber, an anisotropic X/Y spring feels like liquid; buttons stay independent at 8px or more and merge below 6px](/halo-notes/articles/assets/x-2130228591401251178/img3.png)

## 3. 一个组件只做一个动作 / 3. One Component, One Motion

<!-- bilingual:section -->

<!-- lang:zh -->

那个库有个原则我很喜欢：每个组件只配一个动词。

- 按钮：按下去
- 选项卡：滑过去
- 开关：翻过去
- 滑块：按住时放大成透镜
- 搜索框：有字时「捏」出一个清除按钮

第二版的 6 格就是照这个来的，每格只演一件事。动作少，眼睛才跟得上。

<!-- lang:en -->

There is one principle in that library I really like: each component gets exactly one verb.

- Button: press down
- Tab: slide across
- Switch: flip over
- Slider: enlarge into a lens while held
- Search field: when there’s text, "pinch" out a clear button

The six cells of the second version follow exactly this — each cell performs only one thing. With fewer motions, the eyes can keep up.

<!-- /bilingual:section -->

![第二版局部：开关「翻过去」与音量滑块「放大透镜」 / Second-version close-ups: the flip toggle and the magnifying-lens slider](/halo-notes/articles/assets/x-2130228591401251178/img4.png)

![第二版局部：确认按钮「融回去」与搜索框「提出清除」 / Second-version close-ups: the Done button that melts back and the search field that pinches out a clear button](/halo-notes/articles/assets/x-2130228591401251178/img5.png)

---

## 四、可以直接复制的提示词 / 4. Prompts You Can Copy Directly

## 第一步：学习参考 / Step 1: Study the Reference

```
我特别喜欢这个网站的 UI：[网址]
请你去看它的文档和组件演示，拆解出：
1. 视觉语言（材质、颜色、圆角、阴影）
2. 每个组件的核心交互动作
3. 动画的具体参数（时长、缓动、弹簧刚度和阻尼）
4. 布局规则（尺寸档位、间距）
```

## 第二步：沉淀规范 / Step 2: Distill the Spec

```
把刚才学到的整理成一份设计与动效规范文档，保存成 markdown。
要求：所有「感觉」都写成具体数字，比如颜色写色值、动画写毫秒或弹簧参数、间距写像素。
```

## 第三步：生成视频 / Step 3: Generate the Video

```
按照这份规范，生成一个动效演示视频：
- 布局：[几行 × 几列]，每格 [宽 × 高]
- 背景：纯白 #FFFFFF 和苹果浅灰 #EFEFF4 交替
- 帧率：60fps，[几] 秒无缝循环
- 内容：每格放一个 iOS 原生控件，只演示一个交互动作
- 不要：网格线、装饰线条、技术读数、霓虹光晕、深色背景、多余文字
- 渲染前先截几帧给我看
```

<!-- bilingual:section -->

<!-- lang:zh -->

注意最后两行。「不要」那一行能省掉你一轮返工。「先截几帧」能让它在花时间渲染之前自己先检查一遍。

<!-- lang:en -->

Note the last two lines. The "不要" (don't) line can save you a round of rework. "Render a few frames first" makes it inspect itself before spending time on rendering.

<!-- /bilingual:section -->

---

## 五、几个小坑 / 5. A Few Pitfalls

<!-- bilingual:section -->

<!-- lang:zh -->

数字要自己算一遍。 我第二版说的是分辨率 1080×1620，每格 1080×720。其实这两个数对不上：2 列 × 1080 宽、3 行 × 720 高，总尺寸应该是 2160×2160。模型发现了，按每格尺寸优先处理，并在交付时说明了。但如果它没发现，你就会拿到一个比例不对的视频。

让它先截图，再渲染。 Gemini 4 Neon 在这次流程里每次都会先抓 5～6 个关键帧自己看，发现问题先改，比如第一版选项卡边缘有重影、开关落地状态不够干净，都是它在截图里看到后主动修的。你在提示词里明确要求这一步，结果会稳很多。

<!-- lang:en -->

Do the math yourself. In my second version I asked for a resolution of 1080×1620 with each cell at 1080×720. In fact the two numbers don't agree: 2 columns × 1080 wide, 3 rows × 720 high, so the total size should be 2160×2160. The model caught it, prioritized the per-cell dimensions, and said so on delivery. But if it hadn't caught it, you would have shipped a video with the wrong aspect ratio.

Have it take screenshots first, then render. In this workflow Gemini 4 Neon every time grabbed 5–6 keyframes and looked at them itself, fixing problems before going further — for example, the ghosting on the tab edges in the first version and the insufficiently clean resting state of the switch were both fixed proactively after it saw them in the screenshots. If you explicitly require this step in the prompt, the result is much more stable.

<!-- /bilingual:section -->

![先看截图：AI 在渲染前自己发现并修掉选项卡边缘重影，左侧 Before 为重影，右侧 After 已修清晰 / Look at the screenshot first: the AI catches and fixes tab-edge ghosting before rendering, Before on the left and After on the right](/halo-notes/articles/assets/x-2130228591401251178/img6.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

反馈越短越好。 都不太好看+ 三个具体修改，比写一大段审美描述有用。模型需要的是方向，不是散文。

<!-- lang:en -->

The shorter the feedback, the better. "None of it looks good" plus three concrete changes is more useful than a long paragraph of aesthetic description. What the model needs is direction, not prose.

<!-- /bilingual:section -->

---

## 最后 / Final Thoughts

<!-- bilingual:section -->

<!-- lang:zh -->

整个过程大概一个小时：学参考、写规范、做第一版、被我否掉、做第二版、定稿。

真正让结果变好的不是某一句神奇提示词，而是这个顺序：

给参考 → 写成数字 → 说清楚不要什么 → 先看截图 → 短反馈迭代。

<!-- lang:en -->

The whole process took about an hour: study the reference, write the spec, make the first version, have me reject it, make the second version, finalize.

What actually made the result better wasn't any single magic prompt — it was this order:

Give a reference → write it as numbers → spell out what not to do → look at screenshots first → iterate with short feedback.

<!-- /bilingual:section -->

![五步流程总览：给参考、写成数字、说不要什么、先看截图、短反馈迭代 / Five-step overview: give references, write as numbers, say what not to do, look at screenshots first, iterate with short feedback](/halo-notes/articles/assets/x-2130228591401251178/img7.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

模型的执行能力已经够了。缺的通常是你脑子里那个苹果风到底长什么样，得先把它变成它能读懂的东西。

<!-- lang:en -->

The model's execution capability is already enough. What is usually missing is what that Apple look in your head actually looks like — you have to turn it into something it can read first.

<!-- /bilingual:section -->
