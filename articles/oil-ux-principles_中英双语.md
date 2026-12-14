# 一些 UX 设计的常用原则 / Essential Principles of UX Design

- 原始链接：https://x.com/i_am_oil_oil/status/2132346343452704791
- 作者：oil-oil（@i_am_oil_oil）
- 发布时间：2026-12-14

---

![文章封面：「UX 设计的常用原则——心智模型·费茨·峰终」 / Article cover: Essential Principles of UX Design — mental models, Fitts's Law, peak-end rule](/halo-notes/articles/assets/oil-ux-principles/cover.jpg)

## 前言 / Introduction

<!-- bilingual:section -->
<!-- lang:zh -->
哈喽大家好，我是欧呦。今天想跟大家分享的是关于 UX 设计的一些心得。这里先给大家讲讲 UX 是什么，再结合具体的界面案例，一起看看怎么判断一个产品好不好用。

大家平时在用各种软件或者网站时，会不会有一种感受：有些产品的使用流程特别流畅，操作很符合直觉，哪怕 UI 并没有想象中那么精致，用起来也很顺手。但有些网站看着像是拼尽全力把 UI 做好了，真正用的时候，却经常找不到功能在哪里。

<!-- lang:en -->
Hello everyone, I'm Ouyou. Today I'd like to share some lessons about UX design. Let me start by explaining what UX is, and then walk through concrete interface examples to see how to judge whether a product is easy to use.

When you use all kinds of software or websites, do you ever get this feeling: some products have an exceptionally smooth workflow, the interactions feel intuitive, and even if the UI isn't as polished as you'd imagined, they're still a pleasure to use. Yet some websites look like they poured everything into their UI, and when you actually use them, you often can't find where the features are.

<!-- /bilingual:section -->

![两扇门的对比：朴素的门一推就开，华丽的门却找不到门把手 / Two doors compared: a plain door that opens with one push vs. an ornate door with no visible handle](/halo-notes/articles/assets/oil-ux-principles/img1.jpg)

<!-- bilingual:section -->
<!-- lang:zh -->
这两种感受，对应的是产品设计的两个层面。UI（User Interface，用户界面） 管的是界面长什么样，比如配色、字体、排版和图标。这部分我之前在 [《如何使用 AI 做出有高级感的设计》](https://book.oiloil.org/articles/ai-ui-design) 里聊过。UX（User Experience，用户体验） 管的是产品好不好用：能不能一眼看懂、是不是几步就能把事办完、误操作了能不能撤回。

UX 这个词是认知科学家 唐·诺曼 带进科技行业的。他是《设计心理学》的作者，1993 年加入苹果时，给自己起的头衔就叫「用户体验架构师」（User Experience Architect）。1998 年，他和网页可用性学者 雅各布·尼尔森 一起创办了研究机构 Nielsen Norman Group（简称 NN/g）。想了解 UX 具体包括哪些范围的话，可以看 NN/g 写的 [UX 定义](https://www.nngroup.com/articles/definition-user-experience/)。

我自己做产品时，最在乎的是它符不符合使用直觉。直觉听起来像是一种主观感受，但如果把一次操作按先后顺序拆开，从第一眼看懂界面、做选择和点击，到等待系统处理或者出错，再到最后完成，每一步背后其实都有前人总结好的原则。下面我们就按这个顺序来讲，每一步都配了一个可以动手试试的例子。

<!-- lang:en -->
These two feelings correspond to two layers of product design. UI (User Interface) governs what the interface looks like — colors, fonts, layout, and icons. I talked about that part before in ["How to Use AI to Create High-End Design"](https://book.oiloil.org/articles/ai-ui-design). UX (User Experience) governs whether a product is easy to use: whether you can understand it at a glance, whether you can get things done in a few steps, and whether a mistaken action can be undone.

The term UX was brought into the tech industry by cognitive scientist Don Norman. He is the author of The Design of Everyday Things, and when he joined Apple in 1993, he gave himself the title "User Experience Architect." In 1998, together with web usability researcher Jakob Nielsen, he founded the research institution Nielsen Norman Group (NN/g for short). If you want to know exactly what UX covers, you can read the [definition of UX](https://www.nngroup.com/articles/definition-user-experience/) written by NN/g.

When I build products myself, what I care about most is whether they fit the user's intuition. Intuition sounds like a subjective feeling, but if you break a single operation down in sequence — from understanding the interface at first glance, making a choice and clicking, to waiting for the system to process or hitting an error, and finally to completion — every step actually rests on principles that predecessors have already worked out. Below we'll go through them in that order, and each step comes with an example you can try hands-on.

<!-- /bilingual:section -->

## 第一眼看懂界面 / Understanding the Interface at First Glance

<!-- bilingual:section -->
<!-- lang:zh -->
打开一个没用过的软件，我们一般不会去看使用文档，而是直接上手使用。之所以我们会直接就开始使用，是因为脑子里已经有一套「这类软件一般怎么用」的预期。

<!-- lang:en -->
When we open a piece of software we've never used before, we generally don't read the manual — we just dive in and start using it. The reason we can start right away is that our minds already carry a set of expectations about "how this kind of software usually works."

<!-- /bilingual:section -->

## 心智模型 / Mental Models

<!-- bilingual:section -->
<!-- lang:zh -->
这套预期，在 UX 里叫做 心智模型（Mental Model）。NN/g 在 [介绍心智模型的文章](https://www.nngroup.com/articles/mental-models/) 里强调：心智模型指的是用户「以为」软件会怎么工作，而不是软件实际上怎么运行。一旦界面的反应和这套预期对不上，人就会卡住、点错，甚至以为软件坏了。

这套预期主要来自我们平时用过的其他产品。尼尔森把这一点总结成了以他名字命名的 [雅各布定律（Jakob's Law）](https://lawsofux.com/jakobs-law/)，原话是：

> 用户绝大部分时间都花在别的网站上。（[出处](https://www.nngroup.com/videos/jakobs-law-internet-ux/)）

所以用户自然会希望，你的网站和他们熟悉的那些网站用法一样。点左上角的 Logo 回到首页、按 Esc 关掉弹窗，都是这样慢慢形成的共识。

举个例子，设置页里常见的拨动开关（Toggle Switch），大家对它的用法也早有共识：它就像墙上的电灯开关，拨过去就该立刻生效。macOS 系统设置、飞书和 Notion 都是这么做的；[NN/g 的拨动开关设计指南](https://www.nngroup.com/articles/toggle-switch-guidelines/) 也要求拨动开关即时生效。但有些网站的设置页用了拨动开关，底部却又放了一个「保存修改」按钮。用户按习惯拨完开关直接切去别的栏目，结果刚才改好的设置就全没了。

下面是一个桌面设置窗口。你可以先把两个开关拨开，不点保存，直接切到「通知提醒」再切回来；然后切到顶部的「符合直觉」模式，再试一次。

<!-- lang:en -->
This set of expectations is called a mental model in UX. In their [article introducing mental models](https://www.nngroup.com/articles/mental-models/), NN/g emphasizes: a mental model is what the user *believes* about how the software works, not how it actually runs. Once the interface's response fails to match those expectations, people get stuck, click the wrong thing, or even assume the software is broken.

These expectations mainly come from other products we use every day. Nielsen summed this up in the law named after him, [Jakob's Law](https://lawsofux.com/jakobs-law/), which in his own words says:

> Users spend most of their time on other sites. ([source](https://www.nngroup.com/videos/jakobs-law-internet-ux/))

So users naturally expect your website to work the same way as the ones they already know. Clicking the logo in the top-left corner to return to the homepage, pressing Esc to close a popup — these are all conventions that formed gradually this way.

Take the toggle switch commonly found on settings pages as an example: people long ago reached a consensus on how it works. It's like the light switch on a wall — flip it and it should take effect immediately. macOS System Settings, Feishu, and Notion all do it this way, and [NN/g's toggle-switch design guidelines](https://www.nngroup.com/articles/toggle-switch-guidelines/) also require toggle switches to take effect instantly. But some websites use toggle switches on their settings pages while also placing a "Save Changes" button at the bottom. Out of habit, users flip the switches and then navigate straight to another tab — and the settings they just changed are gone.

Below is a desktop settings window. You can first flip both switches on, don't click save, switch directly to "Notifications" and then back; then switch to the "intuitive" mode at the top and try again.

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/oil-ux-principles/video1.mp4" poster="/halo-notes/articles/assets/oil-ux-principles/video1-poster.jpg" controls preload="metadata" playsinline></video>

<center><i>桌面设置窗口演示：拨动开关还需点保存 vs. 开关即拨即生效 / Desktop settings demo: toggles that require a save button vs. toggles that take effect immediately</i></center>

<!-- bilingual:section -->
<!-- lang:zh -->
所以我们做产品时，基础组件的用法尽量顺着大家的习惯来，把创意花在核心功能和视觉风格上，除非你的新用法明显强过用户重新学习的成本。比如你推出了一个很颠覆性的新组件，用起来比以前所有的组件效果都更好，那么后续这个设计也有可能成为一个经典。

<!-- lang:en -->
So when we build products, the behavior of basic components should follow people's habits as much as possible — save your creativity for the core features and visual style, unless your new interaction clearly outweighs the cost of users relearning it. For example, if you launch a genuinely disruptive new component that works better in practice than everything before it, then that design may well go on to become a classic in its own right.

<!-- /bilingual:section -->

## 意符与反馈 / Signifiers and Feedback

<!-- bilingual:section -->
<!-- lang:zh -->
习惯能让人知道一类组件该怎么用，但用户面对一个具体的页面时，还有两件事得在页面上直接看明白：

1. 哪里可以操作？

2. 我的操作成功了没有？

唐·诺曼在《设计心理学》里，把这两件事分别叫做 意符（Signifier） 和 反馈（Feedback）。

意符是提示「这里可以怎么操作」的线索。比如门上装了竖着的拉手，人自然会去拉；如果装的是一块平板，像肯德基那种门，人就会去推。屏幕上的按钮有边框和底色、链接用了不同颜色，起的都是同样的作用。[NN/g 关于扁平化设计的研究](https://www.nngroup.com/articles/flat-ui-less-attention-cause-uncertainty/) 发现，把按钮做得和普通文字一样时，用户就很难分清哪里能点。

反馈是操作之后的回应。点下按钮后，界面要马上有变化，让人知道系统已经收到了。

拿手机上买会员来举个例子。几档套餐横向排成一排时，Apple 官网和小红书的做法是让下一张卡片在屏幕右边露出一截（大约 15%），这样大家一看就知道能往左滑；如果第一张卡片正好占满屏幕，大部分人不会发现右边还有别的套餐。

选好套餐后，点下「确认支付 ¥199」。如果按钮没有任何变化，很多人会以为没按上，忍不住再点两三下，结果重复下单；但如果按钮一按下就变灰锁住、显示「正在支付…」，大家就能安心等着。

下面这个手机收银台，可以先左右滑一下套餐卡片，再点支付按钮，对比两种做法。

<!-- lang:en -->
Habits tell people how a category of component works, but when users face a concrete page, there are two more things they need to see directly on the page itself:

1. Where can I take action?

2. Did my action succeed?

In The Design of Everyday Things, Don Norman calls these two things the signifier and feedback, respectively.

A signifier is a clue indicating "what actions are possible here." For example, when a door has a vertical handle, people naturally pull it; if what is mounted is a flat plate — like the doors at KFC — people will push. On screen, buttons have borders and background colors, and links use a different color; these all serve the same purpose. [NN/g's research on flat design](https://www.nngroup.com/articles/flat-ui-less-attention-cause-uncertainty/) found that when buttons are styled to look like ordinary text, users can hardly tell where they can click.

Feedback is the response after an action. When a button is pressed, the interface must change immediately so people know the system has received their input.

Take buying a membership on a phone as an example. When several pricing tiers are lined up horizontally, the Apple website and Xiaohongshu let the next card peek out at the right edge of the screen (about 15%), so everyone can tell at a glance that they can swipe left; if the first card exactly fills the screen, most people never realize there are other tiers to its right.

After choosing a tier, you tap "Confirm payment ¥199." If the button doesn't change at all, many people assume the tap didn't register, can't help tapping it two or three more times, and end up placing duplicate orders; but if the button turns gray and locks the moment it's pressed, displaying "Processing payment…", everyone can wait with peace of mind.

Below is a mobile checkout. You can first swipe the tier cards left and right, then tap the payment button to compare the two approaches.

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/oil-ux-principles/video2.mp4" poster="/halo-notes/articles/assets/oil-ux-principles/video2-poster.jpg" controls preload="metadata" playsinline></video>

<center><i>手机收银台演示：满屏藏卡片加支付零反馈 vs. 露出 15% 意符加支付即时反馈 / Mobile checkout demo: full-width hidden cards with zero payment feedback vs. 15% peek signifier with instant payment feedback</i></center>

<!-- bilingual:section -->
<!-- lang:zh -->
只要能看出哪里可以操作，点完又能马上看到变化，新用户不看使用文档也能顺利用下去。

<!-- lang:en -->
As long as users can see where they can act, and can immediately see a change after tapping, even first-time users can keep going smoothly without ever reading a manual.

<!-- /bilingual:section -->

## 选择和点击 / Choosing and Clicking

<!-- bilingual:section -->
<!-- lang:zh -->
在用户能够看懂页面之后，接下来就要做选择和点击了。而我们做的产品功能一多，同一个页面里往往会展示好几档套餐、一排参数和一堆按钮。这时候用户就会遇到两个问题。一个是选项太多，不知道该选哪个；另一个是按钮不好点，容易误操作。

<!-- lang:en -->
Once users can understand the page, the next step is making choices and clicking. But as our products accumulate features, a single page often ends up displaying several tiers of plans, a row of parameters, and a pile of buttons. At that point users run into two problems. One is too many options — they don't know which to pick; the other is buttons that are hard to click, making mis-clicks likely.

<!-- /bilingual:section -->

## 希克定律 / Hick's Law

<!-- bilingual:section -->
<!-- lang:zh -->
1952 到 1953 年，实验心理学家 威廉·希克 和 雷·海曼 测量了人在面对不同数量选项时的反应时间，总结出了 [希克定律（Hick's Law）](https://lawsofux.com/hicks-law/)，也叫希克-海曼定律：

> 选项越多、越复杂，做出决定所花的时间就越长。

这件事我们现在可能觉得很符合直觉，但当时是经过研究之后才有了这个结论。生活里最直观的例子是电视遥控器。老式遥控器有五六十个按键，换个信号源都要低头找半天；Apple TV 和小米的遥控器只留了方向键和几个常用键，不用低头看也能按准。但它们的功能其实没有阉割，只是放进了不同的层级里。

<!-- lang:en -->
In 1952 and 1953, experimental psychologists William Hick and Ray Hyman measured people's reaction times when facing different numbers of options, and summarized what became known as [Hick's Law](https://lawsofux.com/hicks-law/), also called the Hick–Hyman Law:

> The more options there are, and the more complex they are, the longer it takes to make a decision.

This may strike us as obvious today, but back then the conclusion only emerged through research. The most intuitive real-life example is the TV remote. Old-fashioned remotes have fifty or sixty buttons — switching the input source means bending your head and hunting for ages. The Apple TV and Xiaomi remotes keep only a directional pad and a few common keys, so you can press accurately without even looking down. Yet their functions were never actually cut — they were simply moved into different layers.

<!-- /bilingual:section -->

![按键数量与选择成本：传统遥控器（50+ 按键）对比极简遥控器（方向键 + 高频键） / Button count vs. choice cost: a traditional 50+ button remote vs. a minimalist remote with only directional and high-frequency keys](/halo-notes/articles/assets/oil-ux-principles/img2.jpg)

<!-- bilingual:section -->
<!-- lang:zh -->
放到软件里，最常见的是会员定价页。如果一次展示 6 档名字差不多、参数密密麻麻的套餐，用户得一行一行去比，比到一半就可能直接关掉网页。但如果精简成 3 档、拉开差距，再标出「大多数人选择」，用户做决定就会快得多。被推荐的一般是一个中间档的套餐，也就是品牌方认为大家下单几率最高的那一个。

下面的桌面定价页，可以按提示在两种排法里各选一次，看看用时差多少。

<!-- lang:en -->
In software, the most common case is the subscription pricing page. If you present six tiers with similar names and densely packed parameters all at once, users have to compare them line by line — and may simply close the page halfway through. But if you trim it down to three tiers with clear gaps between them, and mark one as the "most popular choice," users decide much faster. The recommended one is usually a middle tier — the one the brand believes people are most likely to buy.

In the desktop pricing page below, follow the prompts and make a selection in each of the two layouts, and see how much the time differs.

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/oil-ux-principles/video3.mp4" poster="/halo-notes/articles/assets/oil-ux-principles/video3-poster.jpg" controls preload="metadata" playsinline></video>

<center><i>桌面定价页演示：6 档雷同套餐平铺 vs. 精简为 3 档并标出推荐项 / Desktop pricing page demo: six near-identical tiers vs. a streamlined three-tier layout with a recommended pick</i></center>

## 渐进式披露 / Progressive Disclosure

<!-- bilingual:section -->
<!-- lang:zh -->
不过，我们减少选项时也会遇到一个问题：很多工具既有新手常用的基础功能，也有老手才用得上的专业参数。全删掉，老手不够用；全展示出来，新手一打开就不知道从哪里下手。

常用的解决办法叫 [渐进式披露（Progressive Disclosure）](https://www.nngroup.com/articles/progressive-disclosure/)：第一屏只放最常用的操作，把不常用的专业参数收进下一层，需要的时候再展开。

iPhone 相机就是这样做的。主界面只有快门和 0.5x / 1x / 2x 焦段切换，抬手就能拍；想精细调整时往上滑，才会出现曝光补偿和滤镜。手机上不少 AI 生图工具正好相反，一打开就展示了 CFG、采样步数、Seed、LoRA、VAE 等 12 个参数滑块，把真正要填的画面描述挤到了最下面。

下面的手机 AI 生图页可以上下滑动，对比「12 个滑块全放在第一屏」和「先填描述、选比例，高级参数按需展开」的差别。

<!-- lang:en -->
However, reducing options brings its own problem: many tools have basic features that beginners use all the time, plus professional parameters only veterans ever need. Delete everything advanced, and veterans can't get their work done; show everything, and beginners don't know where to start the moment they open it.

The common solution is called [Progressive Disclosure](https://www.nngroup.com/articles/progressive-disclosure/): the first screen holds only the most frequently used operations, while the rarely used professional parameters are tucked into a deeper layer and expanded only when needed.

The iPhone camera does exactly this. The main interface has only the shutter and the 0.5x / 1x / 2x lens switcher — you can shoot the moment you raise your hand. When you want finer control, you swipe up, and only then do exposure compensation and filters appear. Many mobile AI image-generation tools do exactly the opposite: the moment you open them, they present 12 parameter sliders — CFG, sampling steps, Seed, LoRA, VAE — squeezing the image description you actually need to fill in all the way to the bottom.

In the mobile AI image-generation page below, you can scroll up and down to compare "all 12 sliders on the first screen" with "fill in the description and pick an aspect ratio first, with advanced parameters expanded on demand."

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/oil-ux-principles/video4.mp4" poster="/halo-notes/articles/assets/oil-ux-principles/video4-poster.jpg" controls preload="metadata" playsinline></video>

<center><i>手机 AI 生图页演示：全部参数默认展开 vs. 高级参数默认折叠的渐进式披露 / Mobile AI image generator demo: all parameters expanded by default vs. progressive disclosure with advanced parameters collapsed</i></center>

<!-- bilingual:section -->
<!-- lang:zh -->
这样新手写一句描述、选个比例就能出图，老手点开「高级参数」也照样能调细节。

这些例子相对来说比较极端，但落实到我们自己做产品的时候，很多选项也要考虑：大多数用户会不会用得到？能不能作为高级参数，把它折起来？不过，折叠一般不要超过两层，不然为了找一个开关，还得一层层翻菜单。

<!-- lang:en -->
This way, beginners can generate an image just by writing one description and picking an aspect ratio, while veterans can still tune the details by opening the "advanced parameters."

These examples are relatively extreme, but when it comes to building our own products, many options deserve the same questions: will most users actually use this? Can it be folded away as an advanced parameter? That said, folding should generally not exceed two levels — otherwise users have to dig through layer after layer of menus just to find a single switch.

<!-- /bilingual:section -->

## 费茨定律 / Fitts's Law

<!-- bilingual:section -->
<!-- lang:zh -->
用户做好选择之后，还要把鼠标移过去，或者用手指按下去。1954 年，心理学家 保罗·费茨 在研究人的瞄准动作时，提出了 [费茨定律（Fitts's Law）](https://www.nngroup.com/articles/fitts-law/)：

> 点中一个目标所需的时间，取决于目标有多远、有多大：越近、越大，就越快点中。

所以手机上按钮实际响应点击的区域（点击热区），一般建议不小于 44 × 44 点（pt），哪怕图标本身画得小一点也没关系。

比如设置页里的勾选框，如果只有前面的白色小方框能点，区域很小，很难点到。用鼠标还好，在手机上用手指就更难点了。比较好的做法是让整个选项，包括右边的文字都可以点击勾选，因为我点在这一行的时候，操作就是为了勾选这个选项。也就是说，要让用户需要操作的地方更容易点到。

这条定律还有两种很巧的用法。第一种是借用屏幕边缘：macOS 的顶部菜单栏紧贴着屏幕上沿，鼠标往上甩过头也会被屏幕边框挡住，正好停在菜单上；这相当于菜单无限高，不用特意减速瞄准。但如果菜单栏和屏幕顶边之间留了一道缝，鼠标甩快了反而容易点空。

第二种是反过来用，故意让危险操作变难。iPhone 的「滑动来关机」没有做成一个按钮，而是要按住滑块从左滑到右，这样手机放在兜里被碰一下，也不会误关机。这个操作相对来说比较重，但对关机这种不常用的操作来说，是可以接受的。

所以我们可以给一些比较危险的操作做二次确认，或者像滑动关机这样做成比较重的多步操作，让用户在意识清晰的情况下去执行。

下面的演示分两部分：先在两个看起来一样的设置页里各勾选 5 个选项，看看可点区域不同时用起来差多少；再切到「滑动来关机」，对比点一下就关机和滑到底才关机。

<!-- lang:en -->
After making a choice, users still have to move the cursor over — or press down with a finger. In 1954, the psychologist Paul Fitts, while studying human aimed movements, proposed [Fitts's Law](https://www.nngroup.com/articles/fitts-law/):

> The time required to hit a target depends on how far away it is and how large it is: the closer and bigger it is, the faster you hit it.

That's why on mobile, the area of a button that actually responds to taps (the tap target) is generally recommended to be no smaller than 44 × 44 points (pt) — even if the icon itself is drawn smaller.

Take the checkboxes on a settings page: if only the little white square at the front is clickable, the area is tiny and hard to hit. With a mouse it's manageable, but on a phone, using a finger makes it even harder. The better practice is to make the entire option — including the text on the right — tappable for toggling, because when I tap anywhere in that row, my intent is to check that option. In other words, the places users need to interact with should be easier to hit.

This law also has two clever applications. The first borrows the screen edge: the macOS top menu bar sits flush against the screen's top edge, so even if you overshoot while flicking the mouse upward, the screen border stops it — landing it right on the menu. This effectively makes the menu infinitely tall, with no need to deliberately slow down and aim. But if a gap is left between the menu bar and the top edge of the screen, a fast flick can easily hit nothing at all.

The second application inverts the principle: deliberately making dangerous operations harder. The iPhone's "slide to power off" is not a button — you have to press the slider and drag it all the way from left to right, so a bump while the phone sits in your pocket won't shut it down by accident. This gesture is relatively heavy, but for an operation as infrequent as powering off, that's acceptable.

So we can add secondary confirmations to some of the more dangerous operations, or make them heavier multi-step operations like slide-to-power-off, so that users execute them in a clear-headed state.

The demo below has two parts: first, check five options in each of two settings pages that look identical, and see how much the experience differs when the clickable areas are different sizes; then switch to "slide to power off" to compare powering off with a single tap versus sliding all the way to the end.

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/oil-ux-principles/video5.mp4" poster="/halo-notes/articles/assets/oil-ux-principles/video5-poster.jpg" controls preload="metadata" playsinline></video>

<center><i>可点区域与滑动来关机演示：小勾选框 vs. 整行可点，以及重操作防误触 / Click-target and slide-to-power-off demo: tiny checkboxes vs. full-row tap targets, and heavier gestures against accidental activation</i></center>

## 等待和误操作 / Waiting and Misoperations

<!-- bilingual:section -->
<!-- lang:zh -->
点下按钮之后，系统开始处理。这段时间里，用户最在意两件事：要等多久，以及误操作了还能不能挽回。

<!-- lang:en -->
Once the button is pressed, the system starts processing. During this time, users care most about two things: how long they have to wait, and whether a misoperation can still be undone.

<!-- /bilingual:section -->

## 多尔蒂阈值 / The Doherty Threshold

<!-- bilingual:section -->
<!-- lang:zh -->
1982 年，IBM 工程师 沃尔特·多尔蒂 和 阿文德·塔达尼 分析了开发者使用电脑终端的数据，提出了 [多尔蒂阈值（Doherty Threshold）](https://lawsofux.com/doherty-threshold/)：

> 系统的响应时间保持在 400 毫秒以内时，人的操作节奏就不会被等待打断。

不过很多操作本来就快不了，比如上传大文件、等 AI 生成回答。这时候要做的，是让人尽早看到点东西。生活里也有类似的做法：早年有些高楼的电梯运行慢，经常被住户投诉。物业后来在电梯厅装了整面镜子，让大家等电梯时有事可做，抱怨就少了很多。物业其实没有提升电梯上下的速度，只是缓解了大家的焦虑。放到软件里，常用的办法有两种：

- 乐观更新：先默认这次操作会成功，让界面立刻变化，后台再去同步。比如在微信里发图片，一点发送，图片马上就出现在聊天框里，后台再慢慢发给对方；万一发送失败，旁边会出现一个红色感叹号，让你重新发送。

- 流式输出：AI 生成回答需要好几秒时，先在 0.4 秒内显示出第一批字，再逐字往下输出。

下面两个桌面 AI 问答框共用一块秒表，总耗时都是 5.0 秒：左边一直转圈等满 5 秒，再一次性弹出全文；右边第 0.4 秒就开始逐字输出。点击「同时发送提问」，感受一下两边的差别。

<!-- lang:en -->
In 1982, IBM engineers Walter Doherty and Arvind Thadani analyzed data on developers using computer terminals and proposed the [Doherty Threshold](https://lawsofux.com/doherty-threshold/):

> When a system's response time stays within 400 milliseconds, a person's rhythm of operation is not interrupted by waiting.

But many operations simply cannot be fast, such as uploading large files or waiting for an AI to generate an answer. What you need to do then is let people see something as early as possible. Everyday life has similar tricks: in the early days, some high-rise buildings had slow elevators and residents complained constantly. The property management later installed full-wall mirrors in the elevator lobby so people had something to do while waiting, and the complaints dropped sharply. The management never actually made the elevator faster; they only eased people's anxiety. In software, there are two common approaches:

- Optimistic update: assume the operation will succeed, change the interface immediately, and sync in the background. For example, when sending a photo in WeChat, the moment you tap send, the photo appears in the chat box right away while it is slowly delivered in the background; if the send fails, a red exclamation mark appears next to it so you can resend.

- Streaming output: when the AI needs several seconds to generate an answer, show the first batch of characters within 0.4 seconds, then keep outputting character by character.

The two desktop AI chat boxes below share one stopwatch, and both take 5.0 seconds in total: the left one spins for the full 5 seconds and then pops out the whole text at once; the right one starts streaming character by character at 0.4 seconds. Click "send the question simultaneously" and feel the difference between the two sides.

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/oil-ux-principles/video6.mp4" poster="/halo-notes/articles/assets/oil-ux-principles/video6-poster.jpg" controls preload="metadata" playsinline></video>

<center><i>AI 问答流式输出对比：白屏转圈干等 5 秒 vs. 0.4 秒首字流式输出 / AI chat streaming comparison: a blank spinner for 5 seconds vs. first tokens streaming in at 0.4 seconds</i></center>

<!-- bilingual:section -->
<!-- lang:zh -->
总耗时一样，但看左边时每一秒都在干等；看右边时，刚读完前两行，后面的内容就已经生成好了。

<!-- lang:en -->
The total time is the same, but watching the left side, every second is pure waiting; watching the right side, by the time you finish reading the first two lines, the rest of the content has already been generated.

<!-- /bilingual:section -->

## 用户控制与自由 / User Control and Freedom

<!-- bilingual:section -->
<!-- lang:zh -->
除了等待，另一件让人担心的事是误操作。尼尔森在 1994 年总结过一套 [可用性十原则（10 Usability Heuristics）](https://www.nngroup.com/articles/ten-usability-heuristics/)，其中一条叫「用户控制与自由」：谁都有手滑的时候，所以要提前给用户留好退路。比如微信消息发错了可以撤回，浏览器误关了网页可以按 Cmd + Shift + T（Windows 是 Ctrl + Shift + T）恢复。

那你会说，留退路不是已经有确认弹窗了嘛，比如「确定要发送吗？」但是很多时候，我们点确认已经是下意识的行为了，基本上不会去思考。桌面版 Gmail 的「撤销发送」换了一种做法：点击发送后不弹窗，直接在左下角提示「邮件已发送」，同时显示一个 5 秒的「撤销」按钮。它并不是把发出去的邮件追回来，而是在后台故意多等了 5 秒才真正发出。

下面的写信窗口还原了这个场景：一封忘了挂 PDF 附件的邮件，可以分别用两种方式发一次试试。

<!-- lang:en -->
Besides waiting, the other thing people worry about is misoperation. In 1994 Nielsen summarized a set of [10 Usability Heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/), one of which is called "user control and freedom": everyone's finger slips sometimes, so you need to leave users a way out in advance. For example, a mistakenly sent WeChat message can be recalled, and a browser tab closed by accident can be restored with Cmd + Shift + T (Ctrl + Shift + T on Windows).

You might say, isn't the confirmation dialog already the way out, like "Are you sure you want to send?" But very often, clicking confirm has become a subconscious act that we barely think about. Desktop Gmail's "Undo Send" takes a different approach: after you click send, no dialog pops up; instead, a "Message sent" notice appears directly in the lower-left corner along with a 5-second "Undo" button. It does not actually chase back a sent email — it deliberately waits an extra 5 seconds in the background before really sending it.

The compose window below recreates this scenario: an email whose PDF attachment was forgotten — try sending it in both ways.

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/oil-ux-principles/video7.mp4" poster="/halo-notes/articles/assets/oil-ux-principles/video7-poster.jpg" controls preload="metadata" playsinline></video>

<center><i>写信窗口演示：每次发信前弹窗确认 vs. Gmail 式延迟 5 秒发送可撤销 / Email compose demo: a confirm dialog before every send vs. Gmail-style undo with a 5-second delayed send</i></center>

<!-- bilingual:section -->
<!-- lang:zh -->
点完发送才想起漏了附件，通常就是那几秒钟的事。延迟几秒再发，既不用每次都多点一下弹窗，又能在人最容易反应过来的那几秒里把邮件撤回来。

这也是在告诉我们，在一些比较高危的操作那里，要给用户留一些容错的机会。比如删除文件是先删到回收站里，避免误删；很多软件的删除其实是软删除，数据只是被标记成已删除，误删之后去找他们的管理员，还是可以恢复的。再一个，删除操作也可以和前面讲的滑动关机一样做得重一点，比如让用户再输入一遍这个资源的名称。

<!-- lang:en -->
Realizing you forgot the attachment right after clicking send usually happens within those few seconds. Delaying the actual send by a few seconds both spares you an extra dialog click every time and lets you recall the email within the very seconds when people are most likely to notice the mistake.

This also tells us that for high-risk operations, users should be given some room for error. For example, deleting a file first moves it to the recycle bin to avoid accidental deletion; in many apps deletion is actually a soft delete — the data is merely marked as deleted, and after an accidental deletion you can still ask their administrator to recover it. Furthermore, a delete action can also be made heavier, like the slide-to-power-off gesture discussed earlier — for instance, by asking the user to type the resource's name once more.

<!-- /bilingual:section -->

## 最后一步 / The Final Step

<!-- bilingual:section -->
<!-- lang:zh -->
一次操作走到最后一步，往往决定了用户怎么记住这个产品。2002 年诺贝尔经济学奖得主、《思考，快与慢》的作者 丹尼尔·卡尼曼 和合作者提出过 [峰终定律（Peak-End Rule）](https://www.nngroup.com/articles/peak-end-rule/)：

> 人们回忆一段经历时，主要记住的是情绪最强烈的那一刻和结束时的感受，而不是整个过程的平均感受。

宜家就是一个正面的例子。很多人在里面逛了两三个小时，腿都走酸了，但在出口买上一支 1 块钱的甜筒，离开时心情就不错，回想起来也会觉得这趟挺值。

软件里的反面例子，大家多半都遇到过：在网页上花 20 分钟填完一份求职简历，点「提交」时却弹出「登录已过期，请重新登录」；重新登录后页面一刷新，刚才填的内容全没了。这时候你会觉得非常浪费时间，可能对这个网站再也没什么好感，甚至都不会再去填一次。前面的体验再好，这一下也全抵消了。

下面的简历投递页，可以点一次提交，对比「刷新后整张表清空」和「原地弹小窗重新登录，内容保留并继续提交」。

<!-- lang:en -->
How an operation ends often determines how the user remembers the product. Daniel Kahneman, winner of the 2002 Nobel Prize in Economics and author of "Thinking, Fast and Slow," together with his collaborators proposed the [Peak-End Rule](https://www.nngroup.com/articles/peak-end-rule/):

> When people recall an experience, what they mainly remember is the moment of peak emotional intensity and how it felt at the end, rather than the average of the whole process.

IKEA is a positive example. Many people wander inside for two or three hours until their legs ache, but buying a 1-yuan ice cream cone at the exit leaves them in a good mood, and looking back they feel the trip was worth it.

Most of us have run into the negative example in software: you spend 20 minutes filling out a job application form on a webpage, click "Submit," and a dialog pops up saying "Your login has expired, please log in again"; after logging back in, the page refreshes and everything you just filled in is gone. At that moment you feel your time was utterly wasted, you may never feel goodwill toward the site again, and you might not even bother filling it out a second time. However good the earlier experience was, this one blow cancels it all out.

On the job application page below, click submit once and compare "the whole form is wiped after a refresh" with "a small in-place login window appears, content is preserved and submission continues."

<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/oil-ux-principles/video8.mp4" poster="/halo-notes/articles/assets/oil-ux-principles/video8-poster.jpg" controls preload="metadata" playsinline></video>

<center><i>简历投递页演示：重登刷新清空整张表 vs. 原地登录不丢内容 / Job application form demo: session expiry wiping the whole form vs. in-place re-login preserving all input</i></center>

<!-- bilingual:section -->
<!-- lang:zh -->
所以在快要完成、或者最容易出错的那一步，要优先保住用户已经填好的内容：比如自动保存草稿，登录过期时原地弹窗重新登录，别让人在最后一步白忙一场。

落实到我们自己的产品里，比如一些比较繁重的分步骤表单，可以每一步都帮用户存一下。不论是存到数据库，还是存到浏览器的缓存里都可以，只要让用户下一次进来的时候，不会丢失这些要花很长时间填写的信息就行。

再一个，很多软件更新之后，最好能让用户没有什么更新的感觉。像 ChatGPT 这一类的 AI 产品，更新之后再打开，所有话题都还在那里转圈，就像这个产品没有更新过一样。我觉得以前的产品很少会想到这样去做。要做的其实就是在重新启动之前记录下所有状态，等用户重新打开软件之后，再把这些状态恢复回去。

<!-- lang:en -->
So at the step closest to completion — or the most error-prone one — prioritize preserving what the user has already filled in: auto-save drafts, and when the login expires, show an in-place login dialog instead. Never let someone's effort at the final step go to waste.

Applied to our own products: for heavy multi-step forms, save the user's progress at every step. Whether you store it in the database or in the browser's cache does not matter, as long as the next time the user comes back, the information that took so long to enter is not lost.

One more thing: after many apps update, it is best if the user barely feels anything was updated. For AI products like ChatGPT, when you reopen them after an update, all your conversations are still right there loading away, as if the product had never been updated at all. I think products in the past rarely thought of doing this. What it actually takes is recording all the state before restarting, then restoring that state after the user reopens the software.

<!-- /bilingual:section -->

## 检查自己的页面 / Checking Your Own Pages

<!-- bilingual:section -->
<!-- lang:zh -->
前面讲到的很多做法，其实在尼尔森的可用性十原则里都能找到对应。平时检查自己做的页面时，可以对照这张表从头过一遍：

- 系统状态可见：操作后或处理中，界面有没有显示当前的状态。例子：支付按钮变灰显示「正在支付」、AI 回答流式输出

- 贴合真实世界：界面用的是用户熟悉的说法，而不是内部技术词。例子：写「回收站」，不写「软删除列表」

- 用户控制与自由：误操作了能不能撤回。例子：Gmail 撤销发送

- 一致性与标准：用法和同类产品、站内其他页面保持一致。例子：拨动开关拨了就生效

- 防错设计：能不能在出错之前给出提醒。例子：正文写了「见附件」却没传文件时，发信前提醒一句

- 识别优于回忆：把选项和填过的信息直接显示出来，不用自己去记。例子：点开搜索框直接列出最近搜过的词

- 灵活高效：新手有按钮可点，熟手有快捷键可用。例子：高频操作同时配上快捷键

- 简洁美观：去掉和当前任务无关的信息。例子：定价页只留 3 档

- 帮助识别和恢复错误：报错时说清楚原因和解决办法。例子：标出具体哪一栏格式不对，不只写「参数错误」

- 帮助与说明：说明尽量简短，直接放在需要的地方。例子：复杂字段旁边放一句提示

<!-- lang:en -->
Many of the practices discussed above can in fact all be found in Nielsen's ten usability heuristics. When checking your own pages in daily work, you can go through them one by one against this list:

- Visibility of system status: after an action or while processing, does the interface show the current state? Examples: the pay button grays out showing "Processing payment"; AI answers stream out

- Match with the real world: the interface uses wording familiar to users rather than internal technical terms. Example: write "Recycle Bin," not "soft-deleted items list"

- User control and freedom: can a misoperation be undone? Example: Gmail's Undo Send

- Consistency and standards: behavior stays consistent with similar products and with other pages on the same site. Example: a toggle switch takes effect the moment it is flipped

- Error prevention: can you warn before an error happens? Example: when the body says "see attachment" but no file is attached, remind before sending

- Recognition rather than recall: show options and previously entered information directly so users don't have to memorize them. Example: opening the search box directly lists recently searched terms

- Flexibility and efficiency: beginners have buttons to click, experts have shortcuts to use. Example: high-frequency actions also come with keyboard shortcuts

- Aesthetic and minimalist design: remove information irrelevant to the current task. Example: the pricing page keeps only 3 tiers

- Help users recognize and recover from errors: when reporting errors, state the cause and the fix clearly. Example: point out exactly which field has the wrong format, rather than only writing "parameter error"

- Help and documentation: keep instructions as brief as possible, placed right where they are needed. Example: put a one-line hint next to a complex field

<!-- /bilingual:section -->

## 总结 / Summary

<!-- bilingual:section -->
<!-- lang:zh -->
判断一个产品好不好用，不需要死记概念，顺着一次操作的先后顺序看下来就够了：

1. 第一眼看懂：基础组件顺着大家熟悉的用法来做；界面上给出能操作的线索，操作之后马上给反馈。

2. 选得快、点得准：别一次展示太多选项，把不常用的参数收进下一层；常用按钮做大、放近，危险操作故意多加一步。

3. 等待和误操作时让人放心：尽早给出回应，容易后悔的操作留出几秒撤销时间，最后一步保住用户已经填好的内容。

做完页面后，再拿尼尔森十原则对照检查一遍，大部分常见问题都能提前发现。

这篇的网页版在 Oil Book 上，里面的演示都可以直接上手点：[https://book.oiloil.org/articles/ux-fundamentals-and-principles](https://book.oiloil.org/articles/ux-fundamentals-and-principles)

<!-- lang:en -->
To judge whether a product is easy to use, you don't need to memorize concepts — just follow the order of a single operation from start to finish:

1. Understandable at first glance: build basic components the way people already know; give visible clues about what can be operated on the interface, and give feedback immediately after each operation.

2. Quick to choose, accurate to click: don't show too many options at once — tuck infrequently used parameters one level deeper; make common buttons big and close, and deliberately add an extra step to dangerous operations.

3. Reassuring while waiting and when mistakes happen: respond as early as possible, leave a few seconds of undo time for regret-prone operations, and preserve what the user has already filled in at the final step.

After finishing a page, go through it once more against Nielsen's ten heuristics — most common problems can be caught in advance.

The web version of this piece is on Oil Book, where every demo can be clicked hands-on: [https://book.oiloil.org/articles/ux-fundamentals-and-principles](https://book.oiloil.org/articles/ux-fundamentals-and-principles)

<!-- /bilingual:section -->
