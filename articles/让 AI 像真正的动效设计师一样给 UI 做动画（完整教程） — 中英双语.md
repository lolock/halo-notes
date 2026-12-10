# 让 AI 像真正的动效设计师一样给 UI 做动画（完整教程） / How to Make AI Animate UI Like a Real Motion Designer (Full Course)

- 原始链接：https://x.com/heyyashd/status/2130575302044827696
- 作者：Yash（[@heyyashd](https://x.com/heyyashd)）
- 发布时间：2026-12-09
- X Article：https://x.com/i/article/2130545837252190208

![封面图：Make AI Animate UI Like a Studio——弹簧物理、同心几何与确定性 60/120 FPS 小部件，纯 HTML 构建 / Cover: Make AI Animate UI Like a Studio — spring physics, concentric geometry and deterministic 60/120 FPS widgets built in pure HTML](/halo-notes/articles/assets/x-2130575302044827696/cover.jpg)

---

<!-- bilingual:section -->

<!-- lang:zh -->

你的 UI 动画全是套路垃圾，原因在于你用错了向 AI 要动效的方式。

用对方法、配上正确的技能之后，每一张卡片、每一个小部件、每一处微交互，都会像是真正的工作室做出来的一样……

向 AI 要「一张带动效的定价卡片」或者「一个连胜打卡小部件」，你得到的就是一个圆角盒子，配一个淡入和一个悬停放大。

问题在于，每次你拿到的都是同一套动作：每个按钮上同样千篇一律的 ease-in-out；同样的紫色辉光和脉动的「new」徽章；同样的 CSS keyframes，一录屏就漂移、掉帧；同样在 50% 进度处生硬切换而不是交叉淡化的文本替换；以及同样的、出现在不该弹跳的元素上的弹跳回弹。

<!-- lang:en -->

your UI animations are slop, and it's because you prompt AI for motion in the wrong way.

use it properly with the right skill and every card, widget, and micro-interaction feels like a real studio built it...

ask an AI for "an animated pricing card" or "a streak widget" and you get a rounded box with a fade-in and a hover scale.

the catch is you get the same motion every time: -> same generic ease-in-out on every button. -> same purple glow and pulsing "new" badge. -> same CSS keyframes that drift and drop frames when you record them. -> same instant text swaps that snap at 50% instead of crossfading. -> same bouncy overshoot on things that shouldn't bounce.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

这就是一句普通提示词要「一个现代风动效小部件」会得到的结果。它没坏，只是所有动效选择都留在默认值上，背后没有任何物理。把卡片换成任何一个别的模板，也没人看得出区别。

<!-- lang:en -->

this is what a normal prompt gives you when you ask for "a modern animated widget". it isn't broken. it's just every motion choice left on the default, with no physics behind it. swap the card for any other template and nobody would notice.

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/x-2130575302044827696/video1.mp4" poster="/halo-notes/articles/assets/x-2130575302044827696/video1-poster.jpg" controls preload="metadata" playsinline></video>

<center><i>前后对比：左侧是朴素提示词产出的默认渐变卡片（ease-in-out 淡入、紫色辉光、脉动徽章），右侧是 D3 Motion Pro 产出的弹簧物理卡片（同心圆角、表格化里程表数字、引导光标） / Before vs after: the plain-prompt default gradient card (ease-in-out fade, purple glow, pulsing badge) vs the D3 Motion Pro output (spring physics, concentric radii, tabular odometer digits, guided cursor)</i></center>

<!-- bilingual:section -->

<!-- lang:zh -->

动效设计师不会从 CSS keyframes 出发。所以我回过头去研究：优秀的交互式 UI 到底是怎么动的。

<!-- lang:en -->

a motion designer doesn't start from CSS keyframes. so i went back to how great interactive UI actually moves.

<!-- /bilingual:section -->

---

## 一、优秀的 UI 动效到底是什么 / What Great UI Motion Actually Is

<!-- bilingual:section -->

<!-- lang:zh -->

想想你用过最好的那些界面——iOS 的灵动岛、Stripe 的结账卡片、Tactile 的钱包抽屉。

没有人会记得一次淡入。让这些界面感觉昂贵的，是万物都像真实物理对象一样，在一套严格规则里运行：

<!-- lang:en -->

think about the best interfaces you've ever touched—the iOS dynamic island, stripe's checkout cards, tactile wallet drawers.

nobody remembers a fade-in. what makes those interfaces feel expensive is that everything behaves like a real physical object living inside a strict set of rules.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

这是大家错过的部分。动效不是最后随手撒上去的装饰。它是物理、几何和时序协同工作，让十个不同的小部件看起来都出自同一家工作室：

- 表面质感：中性工作室色调，零蓝紫色渐变垃圾，只有一个主角强调色
- 几何关系：同心圆角，内部小块的圆角与卡片内边距严丝合缝
- 数字排版：表格化数字和滚动里程表，永远不引起布局跳动
- 物理参数：带刚度和阻尼的弹簧，而不是随手写的毫秒曲线
- 编舞设计：引导光标、错落入场、分层交叉淡化
- 导出方式：确定性的逐帧数学，以 60 或 120fps 干净渲染

<!-- lang:en -->

that's the part people miss. motion isn't decoration you sprinkle on at the end. it's physics, geometry, and timing working together so ten different widgets feel like they came from one studio:

- the surface: neutral studio tones, zero blue-tint slop, and one hero accent
- the geometry: concentric radii where inner tiles match the card's padding
- the numbers: tabular figures and rolling odometers that never jump layout
- the physics: springs with stiffness and damping, not arbitrary millisecond curves
- the choreography: a guided cursor, staggered entries, and layered crossfades
- the export: deterministic frame-by-frame math that renders clean at 60 or 120fps

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

让 AI「给这张卡片做动画」，你得到的是 opacity 从 0 到 1。而动效设计师交给你的东西是有重量的。

<!-- lang:en -->

ask AI to "animate this card" and you get opacity: 0 to 1. a motion designer hands you something with weight.

<!-- /bilingual:section -->

---

## 二、它是什么 / What It Is

<!-- bilingual:section -->

<!-- lang:zh -->

所以我为它构建了一个技能，叫 d3motion-pro。你描述一张卡片、一个小部件或者一段完整的产品演示，它会还给你：

- 交互式弹簧 UI：按钮、滑块、卡片和小部件，在浏览器里对悬停、按压和拖拽做出自然的响应
- 全周期编舞：引导光标扫过、点击涟漪、滚动计数器和平滑的状态切换
- 确定性 60/120fps 导出：内置 window.d3Motion.renderAt(t) 钩子，任何 HTML 动画都能在 d3motion.pro 上按帧精确导出为 MP4

<!-- lang:en -->

so i built a skill for it. it's called d3motion-pro. you describe a card, widget, or full product demo and it comes back with:

- interactive spring UI: buttons, sliders, cards, and widgets that respond naturally to hover, press, and drag in the browser
- a full-cycle choreography: guided cursor sweeps, click ripples, rolling counters, and smooth state swaps
- deterministic 60/120fps export: a built-in window.d3Motion.renderAt(t) hook so any HTML animation exports frame-accurately to MP4 on d3motion.pro

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/x-2130575302044827696/video2.mp4" poster="/halo-notes/articles/assets/x-2130575302044827696/video2-poster.jpg" controls preload="metadata" playsinline></video>

<center><i>系统产出的十个完全不同的小部件：付款小票、皮质货币钱包、每日活动记录、连胜追踪、家庭能耗曲线、悬挂订阅卡等 / The system producing ten completely different widgets — a payment ticket, a leather currency wallet, a daily activity log, a streak tracker, a home energy graph, a hanging subscription card</i></center>

<!-- bilingual:section -->

<!-- lang:zh -->

对于订阅卡片，它不用模态淡入，而是吊在一根天花板垂下的线上——然后一把剪刀「咔嚓」剪断绳子，卡片带着真实的物理坠落。

对于多币种钱包，卡片在缝线口袋里扇形展开、滑动，弹簧跟随指针。

对于每日活动或步数小部件，数字像里程表一样滚动，条形和圆环落定后布局零抖动。

<!-- lang:en -->

this is what the system produces across ten completely different widgets—a payment ticket, a leather currency wallet, a daily activity log, a streak tracker, a home energy graph, a hanging subscription card.

for a subscription card, instead of a modal fade, it hangs from a ceiling thread—and a pair of scissors snips it so the card drops with real physics.

for a multi-currency wallet, cards fan and slide inside a stitched pocket with a pointer-following spring.

for a daily activity or steps widget, numbers roll like an odometer while bars and rings settle with zero layout jitter.

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/x-2130575302044827696/video3.mp4" poster="/halo-notes/articles/assets/x-2130575302044827696/video3-poster.jpg" controls preload="metadata" playsinline></video>

<center><i>特写演示：皮质钱袋指针跟随弹簧、月桂叶连胜弹出、饼干咬痕形变——全部纯 HTML、CSS 和 canvas 数学 / Close-ups: the leather wallet pocket with pointer-following spring, the laurel streak pop and the cookie bite morph — all pure HTML, CSS and canvas math</i></center>

<!-- bilingual:section -->

<!-- lang:zh -->

一切都是纯 HTML、CSS 和 canvas 数学。没有 After Effects，没有笨重的 Lottie 导出，掉帧数为零。

<!-- lang:en -->

everything is pure HTML, CSS, and canvas math. no After Effects, no heavy Lottie exports, and zero dropped frames.

<!-- /bilingual:section -->

---

## 三、真正重要的部分 / The Part That Actually Matters

<!-- bilingual:section -->

<!-- lang:zh -->

这个技能帮你省下的是时间，而方法才是让 AI 像动效设计师一样做动画的东西。即使你永远不安装它，这五条规则也值得偷走：

1. 在物理 UI 上杀死 ease-in-out。真实物体不按对称贝塞尔曲线运动。用带刚度和阻尼的弹簧——跟随指针时紧致无滞后，落定那一次给一个轻微的回弹，移动大面板时放软。
2. 永远不要让状态切换硬切。如果按钮从「按月」切到「终身」，或者从「领取」切到「已领取」，永远不要在 50% 进度处直接换文本。把两个状态叠起来，交叉淡化它们的透明度。
3. 在动任何一个像素之前，先修好几何。如果卡片的内部小块不与外壳共享同心圆角，或者数字在计数时宽度跳动，再多缓动也救不回干净感。
4. 记住 AI 动效的四个破绽。生成的 UI 动画几乎总落在其中之一：translateY(20px) 淡入、脉动的霓虹辉光、漂移的 CSS @keyframes 循环、让布局跳动的计数器。如果你的小部件中了两个，砍回去重做。
5. 测试乱序拖拽。直接跳到 t = 3.2s，再跳回 t = 0.4s。如果两帧不能每次都渲染得一模一样，你的动画就是被定时器驱动的，而不是数学——导出时它就会卡顿。

<!-- lang:en -->

the skill saves you the hours. the method is what makes AI animate like a motion designer. five rules worth stealing even if you never install it:

1. kill ease-in-out on physical UI. real objects don't move on symmetric bezier curves. use springs with stiffness and damping—tight and lag-free when tracking a pointer, one subtle overshoot when landing, and soft when moving large panels.
2. never snap a state change. if a button switches from "monthly" to "lifetime" or "claim" to "claimed", never swap the text at 50% progress. layer both states and crossfade their opacity.
3. fix the geometry before you animate a pixel. if a card's inner tiles don't share concentric radii with the outer shell, or numbers jump width as they count up, no amount of easing will make it look clean.
4. know the four AI motion tells. generated UI animations almost always fall into one of them: the translateY(20px) fade-in, the pulsing neon glow, the drifting CSS @keyframes loop, and the layout-jumping counter. if your widget has two of them, strip it back.
5. test out-of-order scrubbing. jump straight to t = 3.2s, then back to t = 0.4s. if both frames don't render identically every single time, your animation is driven by timers, not math—and it will stutter when you export it.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

也要警惕过度动画。你跟模型说一句「让它动感一点」，所有元素就会同时弹起来。目标是物理上的克制。每个节拍只有一个清晰的焦点动作，看起来会贵十倍。

<!-- lang:en -->

watch for over-animating too. tell a model "make it dynamic" and every element bounces at once. aim for physical restraint. one clear focal action per beat feels ten times more expensive.

<!-- /bilingual:section -->

---

## 四、如何开始 / How To Start

<!-- bilingual:section -->

<!-- lang:zh -->

用两三行描述你想要的卡片或小部件——它展示什么、用户点击或拖拽什么、最终落在什么状态。用 d3motion-pro 跑起来，在浏览器里预览动效，然后在 d3motion.pro 上以 60 或 120fps 干净导出。

大多数人读完这篇文章，还是会继续写「帮我做一个酷炫的动画卡片」。

而那些用真实弹簧和确定性时间去构建的人，才是作品被称作「精心打造」而不是「生成出来」的人。这就是动效设计师和一句提示词之间的全部区别。

<!-- lang:en -->

describe the card or widget you want in two or three lines—what it shows, what the user clicks or drags, and what state it lands on. run it with d3motion-pro, preview the motion in the browser, and export cleanly at 60 or 120fps on d3motion.pro.

most people will read this and still prompt "make a cool animated card".

the ones who build with real springs and deterministic time are the ones whose work gets called crafted, not generated. that is the whole difference between a motion designer and a prompt.

<!-- /bilingual:section -->
