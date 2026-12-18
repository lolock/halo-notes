# 如何用Codex绘制可编辑科研绘图？/ How to Draw Editable Scientific Figures with Codex?

- 原始链接：https://x.com/drrabbitai/status/2133952259818135959
- 作者：DrRabbitAI Roxy（@drrabbitai）
- 发布时间：2026-12-18

---

![如何用Codex绘制可编辑科研绘图——封面图 / Cover: editable scientific figure drawing with Codex](/halo-notes/articles/assets/codex-editable-science-figures/cover.jpg)

<!-- bilingual:section -->
<!-- lang:zh -->
最近经常有同事和同学问我，用Codex能不能直接画论文配图，而且画完之后还能自己修改。今天这篇文章，我就给大家分享用Codex绘制可编辑科研图的两种方法：第一种是安装Skill，第二种是配置MCP。

这两种方法我都从头实际操作了一遍，下面按“怎么配置、怎么画图、能不能编辑、收不收费、各自优缺点”的顺序，一步步给大家讲清楚。

提示：全文比较长，大家可以直接把文章转发给自己的Agent，让它进行实操两种方法。是的，让你的AI学会。
<!-- lang:en -->
Lately colleagues and classmates keep asking me whether Codex can draw paper figures directly — and whether you can still edit them yourself afterward. In this article I'll share two methods for drawing editable scientific figures with Codex: the first is installing a Skill, the second is configuring an MCP.

I ran both methods end to end myself. Below I'll walk you through them step by step in this order: how to set them up, how to draw, whether the output is editable, whether they cost anything, and the pros and cons of each.

A heads-up: this article is fairly long, so you can simply forward it to your own Agent and have it carry out both methods hands-on. Yes — let your AI learn it.
<!-- /bilingual:section -->

## 01｜方法一：安装Skill / Method 1: Installing a Skill

<!-- bilingual:section -->
<!-- lang:zh -->
前两天我在某书上搜科研绘图Skill，排在最前面的是下面这个叫FigGenie-Skill的开源项目。我就拿它做了一次完整实测，顺便告诉大家怎么在Codex里安装和使用Skill。
<!-- lang:en -->
A couple of days ago I searched for scientific-figure Skills on Xiaohongshu, and the top result was an open-source project called FigGenie-Skill shown below. I used it for a complete hands-on test, and along the way I'll show you how to install and use Skills in Codex.
<!-- /bilingual:section -->

![图1｜在某书刷到的高赞开源论文绘图FigGenie-Skill介绍 / The top-liked open-source FigGenie-Skill paper-figure project found on Xiaohongshu](/halo-notes/articles/assets/codex-editable-science-figures/img1.jpg)

<!-- bilingual:section -->
<!-- lang:zh -->
图1｜在某书刷到的高赞开源论文绘图FigGenie-Skill介绍（评论区个人头像已打码）

◈01　怎么安装Skill

现在用Codex（或者WorkBuddy）安装开源Skill非常简单，不需要自己打开终端敲命令。

以Codex桌面端为例，新建一个对话，直接跟它说一句“帮我安装这个Skill到本地技能目录，并配置好依赖”，再把开源项目的仓库地址贴进去。

装好并配完依赖之后，在新对话里（如未显示可重启一次客户端）就能直接调用。如果你手里是别人打包好的完整Skill文件夹，直接放进电脑受支持的skills目录里也可以。
<!-- lang:en -->
Figure 1 | The top-liked open-source paper-figure FigGenie-Skill introduction I came across on Xiaohongshu (personal avatars in the comment section are blurred)

◈01　How to install a Skill

Installing an open-source Skill with Codex (or WorkBuddy) is now very simple — you don't need to open a terminal and type commands yourself.

Take the Codex desktop app as an example: start a new conversation, say directly to it "install this Skill into my local skills directory and set up its dependencies," then paste in the open-source project's repository URL.

Once it's installed and the dependencies are configured, you can invoke it directly in a new conversation (restart the client once if it doesn't show up). And if what you have is a complete Skill folder packaged by someone else, dropping it into a supported skills directory on your computer works too.
<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/codex-editable-science-figures/video1.mp4" poster="/halo-notes/articles/assets/codex-editable-science-figures/video1-poster.jpg" loop autoplay muted playsinline></video>

<!-- bilingual:section -->
<!-- lang:zh -->
图2｜在Codex桌面端发一句话自动安装FigGenie-Skill并完成依赖配置与导出自检，全程耗时4分50秒（外部地址已打码，GIF动图）

◈02　画图过程与是否可编辑

装好之后怎么画图？不需要写复杂指令，“说人话”就行。我在对话框里让Codex调用FigGenie Paper Diagram，分别画两张不同学科的英文论文图：一张是计算机常见的多模态方法框架图，另一张是生物医学常见的LNP递送mRNA细胞机制图，并要求导出SVG、PNG、PDF和可编辑PPTX。

发送要求后，Codex会先去翻阅Skill自带的顶会范例库，写完SVG矢量代码再运行排版lint自检并查看渲染预览，检查文字重叠、连线和对齐问题，确认0个错误后按需导出四种格式的文件，还顺手附上了英文图注草稿。

大家最关心的是，导出来的文件到底能不能编辑？我把生成的multimodal_framework.pptx直接放进WPS里打开试了一下。这一页共有13个顶层对象（其中6个模块已按名字分好组，外加连接线和底框），并不是贴了一张截图。点选图里的方框、文字或连接线，顶部都会激活“绘图工具”，改文字、换填充颜色、挪动模块位置都能在WPS或PowerPoint里直接操作。
<!-- lang:en -->
Figure 2 | Sending a single sentence in the Codex desktop app automatically installs FigGenie-Skill, completes dependency setup and export self-checks — 4 minutes 50 seconds in total (external addresses blurred, GIF)

◈02　The drawing process — and is it editable?

Once installed, how do you draw? No complex instructions needed — plain language is enough. In the chat box I asked Codex to invoke FigGenie Paper Diagram to draw two English paper figures from different disciplines: a multimodal method framework diagram common in computer science, and an LNP-delivered-mRNA cell mechanism diagram common in biomedicine — and to export SVG, PNG, PDF and an editable PPTX.

After sending the request, Codex first leafs through the Skill's built-in library of top-conference exemplars, writes the SVG vector code, then runs a layout lint self-check and inspects the rendered preview for text overlap, connector and alignment problems. Once it confirms zero errors it exports the four file formats as requested, and even throws in a draft English figure caption.

What everyone cares about most: are the exported files actually editable? I opened the generated multimodal_framework.pptx directly in WPS to try it. The slide contains 13 top-level objects (6 modules already grouped by name, plus connectors and the base frame) — it's not a pasted screenshot. Clicking a box, a piece of text or a connector in the figure activates the "Drawing Tools" tab at the top; editing text, changing fill colors and moving modules around can all be done directly in WPS or PowerPoint.
<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/codex-editable-science-figures/video2.mp4" poster="/halo-notes/articles/assets/codex-editable-science-figures/video2-poster.jpg" loop autoplay muted playsinline></video>

<!-- bilingual:section -->
<!-- lang:zh -->
图3｜调用FigGenie-Skill生成AI方法框架图，并在WPS中验证方框、文字与连线均为原生可编辑对象（GIF动图）

◈03　是否收费

像FigGenie-Skill、还有GitHub上1.1万多星的drawio-skill这类开源代码型Skill本身免费，不需要购买或配置第三方生图API密钥。画图靠的是Codex直接写矢量代码，只计入你原本的Codex账号用量。

这里也顺带说明一下，Codex本身可以通过系统自带的imagegen技能调用内置image_gen工具直接生成和编辑图片，同样按原本的账号套餐额度计入，不需要另设OPENAI_API_KEY（只有主动改走随附的备用命令行脚本时才需要配密钥，本机脚本默认使用gpt-image-2）。至于其他第三方开源Skill是否需要额外凭证，以各项目说明为准。
<!-- lang:en -->
Figure 3 | Invoking FigGenie-Skill to generate an AI method framework diagram, and verifying in WPS that the boxes, text and connectors are all native editable objects (GIF)

◈03　Does it cost anything?

Open-source code-type Skills like FigGenie-Skill — or the drawio-skill with over 11k stars on GitHub — are free in themselves, with no need to buy or configure a third-party image-generation API key. The drawing relies on Codex writing vector code directly, and only counts against your existing Codex account usage.

A side note: Codex itself can also generate and edit images directly through the built-in imagegen skill invoking the internal image_gen tool, likewise billed to your existing plan quota without setting a separate OPENAI_API_KEY (a key is only needed if you deliberately switch to the bundled fallback command-line script, which defaults to gpt-image-2 on this machine). Whether other third-party open-source Skills need extra credentials depends on each project's documentation.
<!-- /bilingual:section -->

<!-- bilingual:section -->
<!-- lang:zh -->
◈04　优缺点总结

实际测下来，安装FigGenie-Skill这类代码型Skill的优点很实在：Skill本身开源无额外开销，不用配第三方API密钥；画模型架构图、模块流程图和结构示意图时排版很干净，交付SVG源文件和供投稿排版的PDF，也能按需另导可编辑PPTX。

它的局限主要有三个，结合下面这张实测图一眼就能看明白：
<!-- lang:en -->
◈04　Pros and cons

In actual testing, the advantages of installing a code-type Skill like FigGenie-Skill are very tangible: the Skill itself is open source with no extra cost, and no third-party API key is needed; for model architecture diagrams, module flowcharts and structural schematics the layout comes out clean, delivering SVG source files and a PDF suitable for submission typesetting, plus an editable PPTX exported on demand.

Its limitations fall mainly into three points, all visible at a glance in the test figure below:
<!-- /bilingual:section -->

![图4｜实测本地路线在“可编辑复杂科研图”上的边界 / Testing the limits of the local route on editable complex scientific figures](/halo-notes/articles/assets/codex-editable-science-figures/img2.jpg)

<!-- bilingual:section -->
<!-- lang:zh -->
图4｜实测本地路线在“可编辑复杂科研图”上的边界，上为代码型Skill（未调生图模型）生成的几何示意图，下为同一张LNP合成位图经普通脚本去背后的效果

第一，纯靠编写SVG几何代码时，细致描绘复杂科研实物外观并非它的强项。这里要特别说明，并不是Codex画不了复杂科研图，FigGenie-Skill也支持复用内置符号或嵌入本地位图素材，但如果不额外准备实物素材、只让它手写矢量代码出图，复杂实物就会偏简笔示意。看上图上半部分它纯代码生成的LNP细胞机制图，流程顺序是对的，细胞边界是带内陷的双线圆角框，红框内用两块闭合曲线示意核糖体的大小亚基，蛋白质是一条弯曲曲线。

第二，写代码加多轮排版自检耗时较长，这次画两张图加自检跑了近6分钟；自检生成的HTML调试预览页虽然支持缩放、网格和悬停查看坐标，但不能直接在网页上拖拽图形或双击改字，微调布局仍要继续打字让Codex改代码，或者导进WPS里手动调。另外实测还发现一个小细节，本机仅装了WPS、导出脚本未找到mathml2omml.xsl转换文件时，数学公式会以普通文本写入PPTX。

第三，如果直接调用Codex内置的image_gen工具来画复杂机制图，虽然不用另设API密钥就能画出精细底图，但生成的是合成位图，里面的文字、箭头和细胞器没有独立的PPT或SVG对象。想把这类合成位图拆成可逐元素编辑的PPT图层，只靠普通Python脚本按阈值去背，很容易出现文字、引线与囊泡粘连，以及破裂内体内部浅色区被误去背挖空的问题（见上图下半部分）；如果自己去本地搭深度学习分割、OCR定位文字擦除与背景修补环境，配置又比较重。
<!-- lang:en -->
Figure 4 | Testing the limits of the local route on "editable complex scientific figures": the top half is a geometric schematic generated by the code-type Skill (no image-generation model invoked); the bottom half shows the same LNP composite bitmap after background removal with an ordinary script

First, when relying purely on hand-written SVG geometry code, finely rendering the appearance of complex real-world scientific objects is not its strong suit. To be clear, this doesn't mean Codex can't draw complex scientific figures — FigGenie-Skill also supports reusing built-in symbols or embedding local bitmap assets — but if you don't prepare real-object material and only let it hand-write vector code, complex objects come out as simplified sketches. Look at the purely code-generated LNP cell mechanism diagram in the top half of the figure above: the process order is correct, the cell boundary is a double-line rounded frame with an indentation, the red box uses two closed curves to suggest the large and small ribosomal subunits, and a protein is a single curved line.

Second, writing code plus multiple rounds of layout self-checks takes a long time — drawing these two figures with self-checks ran for nearly 6 minutes; and while the HTML debug preview page generated by the self-check supports zooming, grids and hovering to inspect coordinates, you can't drag shapes or double-click to edit text directly on the page. Fine-tuning a layout still means typing more instructions for Codex to change the code, or exporting into WPS and adjusting manually. One more small detail found in testing: when the machine only has WPS installed and the export script can't find the mathml2omml.xsl conversion file, mathematical formulas get written into the PPTX as plain text.

Third, if you invoke Codex's built-in image_gen tool directly to draw complex mechanism diagrams, you can indeed produce a finely detailed base image without setting up another API key — but what you get is a composite bitmap in which the text, arrows and organelles are not independent PPT or SVG objects. If you want to break such a composite bitmap into element-by-element editable PPT layers, a plain Python script doing threshold-based background removal will easily glue text, leader lines and vesicles together, and mistakenly hollow out the light-colored interior of ruptured endosomes (see the bottom half of the figure above); and setting up your own local environment for deep-learning segmentation, OCR-guided text erasure and background inpainting is a fairly heavy configuration burden.
<!-- /bilingual:section -->

## 02｜方法二：配置MCP / Method 2: Configuring an MCP

<!-- bilingual:section -->
<!-- lang:zh -->
如果你平时要画包含细胞、分子通路、实验动物或者材料多层结构的复杂科研图，既想要细致的实物画面，又希望画完能直接改文字、拆成独立图层导进PPT，同时不想自己折腾本地分割与擦字环境，就可以用第二种方法：给Codex配置科研绘图MCP。

本文的评测，实测了[YILA](https://yila.ai/)的MCP.先把刚才方法一用代码型Skill（FigGenie-Skill）画出来的LNP细胞机制图，和同一套提示词下配置YILA的MCP画出来的可拆层机制图放在一起对比一下，再带大家一步步实操。
<!-- lang:en -->
If the complex scientific figures you usually draw involve cells, molecular pathways, lab animals or multi-layer material structures — and you want finely detailed renderings of real objects, the ability to edit text directly afterward and split everything into independent layers for import into PowerPoint, without wrangling a local segmentation and text-erasure environment yourself — then you can use the second method: configuring a scientific-figure MCP for Codex.

For this review I tested the MCP from [YILA](https://yila.ai/). First, let's put the LNP cell mechanism diagram drawn with Method 1's code-type Skill (FigGenie-Skill) side by side with the layer-separable mechanism diagram drawn with YILA's MCP under the same prompt, and then walk through the hands-on steps one by one.
<!-- /bilingual:section -->

![图5｜同一LNP递送mRNA提示词下两种方法实测出图对比 / Side-by-side output of both methods under the same LNP mRNA-delivery prompt](/halo-notes/articles/assets/codex-editable-science-figures/img3.jpg)

<!-- bilingual:section -->
<!-- lang:zh -->
图5｜同一LNP递送mRNA提示词下，方法一（安装FigGenie代码型Skill）与方法二（配置YILA科研绘图MCP）实测出图对比

◈01　怎么配置MCP

整个配置过程同样不用自己敲终端命令，也不用填外部API密钥，按下面三张动图操作，两分钟左右就能连好。

首先打开[YILA网页端](https://yila.ai/)，在顶部菜单“资源”里点“MCP”（或者在左下角点“连接YILA到AI”），进入页面后选择“Codex”，找到第一条“推荐：让Codex自动安装”，点右侧的复制按钮。
<!-- lang:en -->
Figure 5 | Tested output comparison under the same LNP-delivered-mRNA prompt: Method 1 (installing the FigGenie code-type Skill) vs. Method 2 (configuring the YILA scientific-figure MCP)

◈01　How to configure the MCP

The whole configuration process likewise requires no terminal commands of your own and no external API keys — just follow the three animations below and you'll be connected in about two minutes.

First open the [YILA web app](https://yila.ai/), click "MCP" in the "Resources" section of the top menu (or click "Connect YILA to AI" at the bottom left). After entering the page, select "Codex", find the first entry "Recommended: let Codex install automatically", and click the copy button on its right.
<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/codex-editable-science-figures/video3.mp4" poster="/halo-notes/articles/assets/codex-editable-science-figures/video3-poster.jpg" loop autoplay muted playsinline></video>

<!-- bilingual:section -->
<!-- lang:zh -->
图6｜在YILA网页端MCP页面选择Codex，点击复制自动安装命令（外部地址已打码，GIF动图）

接着回到Codex桌面端新建一个对话，把刚才复制的安装提示直接粘贴进去发送。首次连接时按提示在浏览器登录YILA并点“允许”授权，Codex就会自动完成MCP配置与连接验证。
<!-- lang:en -->
Figure 6 | On the YILA web MCP page, select Codex and click to copy the automatic installation command (external addresses blurred, GIF)

Then go back to the Codex desktop app, start a new conversation, paste in the installation prompt you just copied and send it. On first connection, follow the prompts to log in to YILA in your browser and click "Allow" to authorize; Codex then completes the MCP configuration and connection verification automatically.
<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/codex-editable-science-figures/video4.mp4" poster="/halo-notes/articles/assets/codex-editable-science-figures/video4-poster.jpg" loop autoplay muted playsinline></video>

<!-- bilingual:section -->
<!-- lang:zh -->
图7｜在Codex对话框粘贴命令发送，授权后自动完成MCP配置与连接测试（GIF动图）

看到“YILA已安装并成功连接”的提示后，推荐安装流程还会在Codex左侧栏创建一条Connect to Yila验证对话。点进去就能看到当前连接状态，除了画科研图并导出可编辑PPTX或SVG，平时查中英文文献也能直接在这里调用。
<!-- lang:en -->
Figure 7 | Paste the command into the Codex chat box and send it; after authorization the MCP configuration and connection test complete automatically (GIF)

Once you see the "YILA installed and successfully connected" notice, the recommended installation flow also creates a "Connect to Yila" verification conversation in the Codex left sidebar. Click into it to see the current connection status — besides drawing scientific figures and exporting editable PPTX or SVG, you can also look up Chinese and English literature directly here in daily use.
<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/codex-editable-science-figures/video5.mp4" poster="/halo-notes/articles/assets/codex-editable-science-figures/video5-poster.jpg" loop autoplay muted playsinline></video>

<!-- bilingual:section -->
<!-- lang:zh -->
图8｜点开左侧Connect to Yila对话确认连接状态与可用功能（GIF动图）

◈02　画图过程与是否可编辑

配置好以后，直接在对话里发绘图要求，生成后可以在Codex旁打开YILA画布，也可以通过返回的画布链接进入工作区：左边是对话栏，右边是一块可以自由缩放的无限画布。
<!-- lang:en -->
Figure 8 | Opening the "Connect to Yila" conversation in the left sidebar to confirm connection status and available features (GIF)

◈02　The drawing process — and is it editable?

Once configured, just send your drawing request in the conversation. After generation you can open the YILA canvas next to Codex, or enter the workspace through the returned canvas link: on the left is the chat panel, on the right an infinite canvas you can zoom freely.
<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/codex-editable-science-figures/video6.mp4" poster="/halo-notes/articles/assets/codex-editable-science-figures/video6-poster.jpg" loop autoplay muted playsinline></video>

<!-- bilingual:section -->
<!-- lang:zh -->
图9｜左边对话栏输入提示词，右边无限画布同步出图并弹出顶部编辑工具栏（GIF动图）

生成的复杂科研图到底能不能编辑？用鼠标选中画布上的图片，上方会直接弹出编辑工具栏，平时改论文图最常用的四种操作都能在画布里直接完成。

第一种是编辑文字。比如图的主体已经满意了，导师只让改两个英文缩写，点“编辑文字”后可勾选系统识别出的英文标签填上新词，点应用就能完成局部文字替换，保持周围图形结构不变。
<!-- lang:en -->
Figure 9 | Enter the prompt in the chat panel on the left; the infinite canvas on the right draws in sync and pops up the editing toolbar on top (GIF)

So can the generated complex scientific figure actually be edited? Select the image on the canvas with your mouse and an editing toolbar pops up right above it — the four operations most commonly used when revising paper figures can all be done directly in the canvas.

The first is editing text. Say you're happy with the figure overall but your advisor only wants two English abbreviations changed: click "Edit Text", tick the English labels the system has recognized, type in the new words, hit apply — and the local text replacement is done while the surrounding graphic structure stays untouched.
<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/codex-editable-science-figures/video7.mp4" poster="/halo-notes/articles/assets/codex-editable-science-figures/video7-poster.jpg" loop autoplay muted playsinline></video>

<!-- bilingual:section -->
<!-- lang:zh -->
图10｜点“编辑文字”识别图中英文标签，勾选词条即可局部替换文字（GIF动图）

第二种是图层拆分。想挪动某个细胞器或者调整模块间距时，点“图层拆分”就行。只想动一两个分子可以手动框选抠图，想整张重排就点“自动拆分”。
<!-- lang:en -->
Figure 10 | Click "Edit Text" to recognize the English labels in the figure; tick the entries to replace text locally (GIF)

The second is layer splitting. When you want to move an organelle or adjust the spacing between modules, just click "Split Layers". If you only need to move one or two molecules you can lasso them manually; if you want to rearrange the whole figure, click "Auto Split".
<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/codex-editable-science-figures/video8.mp4" poster="/halo-notes/articles/assets/codex-editable-science-figures/video8-poster.jpg" loop autoplay muted playsinline></video>

<!-- bilingual:section -->
<!-- lang:zh -->
图11｜“图层拆分”支持整图自动拆分与手动框选提取单个分子模块（GIF动图）

这次演示的LNP递送mRNA机制图跑了一次自动拆分，一分多钟拆出了8个独立透明图层加1张底图。对照前面普通脚本去背出现的粘连和挖空问题，这里单独拖动破裂囊泡、游离mRNA或核糖体时，囊泡内部填色完整，底图上的黑色流程箭头也保留完好，文字和细胞器互不粘连。
<!-- lang:en -->
Figure 11 | "Split Layers" supports whole-image auto-splitting as well as manual lasso extraction of individual molecular modules (GIF)

The LNP-delivered-mRNA mechanism diagram in this demo went through one auto-split, producing 8 independent transparent layers plus 1 base image in just over a minute. Compared with the sticking and hollowing problems of the ordinary-script background removal earlier, here when you drag a ruptured vesicle, a free-floating mRNA or a ribosome individually, the vesicle interior fill stays complete, the black process arrows on the base image remain intact, and text and organelles don't stick to each other.
<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/codex-editable-science-figures/video9.mp4" poster="/halo-notes/articles/assets/codex-editable-science-figures/video9-poster.jpg" loop autoplay muted playsinline></video>

<!-- bilingual:section -->
<!-- lang:zh -->
图12｜本次LNP样例自动拆出8个独立透明图层与1张底图，破裂囊泡内部完整，拖动细胞器时底图箭头保留（GIF动图）

第三种是编辑SVG。如果画的是动物实验路线图或多组学分析流程图，不用等位图拆层，直接点“编辑SVG”就能一键转成矢量画板，放大没有锯齿，双击方框里的字就能原地改字号和字体。
<!-- lang:en -->
Figure 12 | The LNP sample auto-split into 8 independent transparent layers plus 1 base image; the ruptured vesicle interior is complete and the base-image arrows survive when organelles are dragged (GIF)

The third is editing SVG. If what you drew is an animal-experiment roadmap or a multi-omics analysis flowchart, you don't need to wait for bitmap layer splitting at all — clicking "Edit SVG" converts it into a vector artboard in one step, with no jagged edges when zoomed in, and double-clicking the text inside a box lets you change font size and typeface in place.
<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/codex-editable-science-figures/video10.mp4" poster="/halo-notes/articles/assets/codex-editable-science-figures/video10-poster.jpg" loop autoplay muted playsinline></video>

<!-- bilingual:section -->
<!-- lang:zh -->
图13｜流程图点击“编辑SVG”一键转为矢量对象，放大清晰并支持双击改字（GIF动图）

第四种是导出可编辑PPT。点击画布右上角的“导出”，下拉菜单里一共有6种格式，需要进Illustrator精修的选SVG，想在幻灯片里改字或做组会动画的选最下面的Editable PPT。
<!-- lang:en -->
Figure 13 | Clicking "Edit SVG" on a flowchart converts it into vector objects in one step — crisp when zoomed, with double-click text editing (GIF)

The fourth is exporting an editable PPT. Click "Export" at the top right of the canvas and the dropdown offers 6 formats in total: choose SVG if you need fine-tuning in Illustrator, or the bottom entry "Editable PPT" if you want to edit text in slides or build group-meeting animations.
<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/codex-editable-science-figures/video11.mp4" poster="/halo-notes/articles/assets/codex-editable-science-figures/video11-poster.jpg" loop autoplay muted playsinline></video>

<!-- bilingual:section -->
<!-- lang:zh -->
图14｜右上角“导出”菜单支持PNG、JPG、PDF、TIFF、SVG与Editable PPT共6种格式（GIF动图）

在导出的这份LNP样例PPTX演示里，整页幻灯片一共标出了18个独立的文本框（含多行标签拆分出的独立行框），双击标签就能直接改词、换字体字号，拆分出的细胞器图层也能单独移动位置。
<!-- lang:en -->
Figure 14 | The "Export" menu at the top right supports 6 formats: PNG, JPG, PDF, TIFF, SVG and Editable PPT (GIF)

In the exported LNP sample PPTX demo, the whole slide is marked up with 18 independent text boxes (including separate line boxes split out of multi-line labels). Double-clicking a label lets you change words, fonts and sizes directly, and the split-out organelle layers can be moved individually too.
<!-- /bilingual:section -->

<video src="/halo-notes/articles/assets/codex-editable-science-figures/video12.mp4" poster="/halo-notes/articles/assets/codex-editable-science-figures/video12-poster.jpg" loop autoplay muted playsinline></video>

<!-- bilingual:section -->
<!-- lang:zh -->
图15｜导出的LNP样例PPTX实测演示，全图标出18个独立可编辑文本框（GIF动图）

◈03　是否收费

这种方法是按量计费的，需要消耗YILA账号里的积分。按YILA官方积分规则，生成底图、局部编辑文字、图层拆分以及导出SVG和Editable PPT会按操作扣除积分，导出常规PNG、JPG、PDF和TIFF免费（各项具体扣费以实际界面或账单记录为准）。

这里分享一个省积分的小窍门：编辑文字面板支持一次勾选多处标签合并提交（如图右下角“应用2处修改”），拿到初稿后不要改一个错别字就提交一次，先把全图的专业词汇和大小写一口气检查完，一次勾选所有要改的词统一提交最划算。
<!-- lang:en -->
Figure 15 | Hands-on demo of the exported LNP sample PPTX, with 18 independent editable text boxes marked across the figure (GIF)

◈03　Does it cost anything?

This method is pay-per-use, consuming credits in your YILA account. According to YILA's official credit rules, generating the base image, local text editing, layer splitting, and exporting SVG and Editable PPT each deduct credits per operation, while exporting regular PNG, JPG, PDF and TIFF is free (refer to the actual interface or billing records for exact charges).

Here's a credit-saving tip: the Edit Text panel supports ticking multiple labels at once and submitting them in one batch (see "Apply 2 changes" at the bottom right of the figure). After getting your first draft, don't submit once per typo — first proofread the whole figure for terminology and capitalization in one pass, then tick all the words to change and submit them together for the best value.
<!-- /bilingual:section -->

![图16｜编辑文字面板支持一次勾选多处标签合并提交 / The Edit Text panel supports batch-submitting multiple labels at once](/halo-notes/articles/assets/codex-editable-science-figures/img4.jpg)

<!-- bilingual:section -->
<!-- lang:zh -->
图16｜编辑文字面板支持一次勾选多处标签合并提交（右下角“应用2处修改”），通查全图拼写后统一提交更省积分

◈04　优缺点总结

配置MCP这种方法的优点是免配本地Python环境，复制安装提示并登录授权后两分钟就能连上；不只是画简单的方框流程图，像细胞机制、动物实验和材料截面这类需要细致实物的复杂科研图也能生成，而且右边自带无限画布，识别改字、拆图层和导可编辑PPT点点鼠标就能完成，对不写代码的老师和学生非常友好。

它的缺点也很明确：有使用成本且需联网登录授权，生图、拆层和导可编辑PPT都要消耗账号积分，不像方法一装开源代码Skill那样只用Codex自身额度就能反复重跑。
<!-- lang:en -->
Figure 16 | The Edit Text panel supports batch-submitting multiple labels at once ("Apply 2 changes" at bottom right); proofreading the whole figure before a single submission saves more credits

◈04　Pros and cons

The advantages of the MCP approach: no local Python environment to configure — copy the installation prompt, log in and authorize, and you're connected in two minutes. It's not limited to simple box-and-arrow flowcharts: complex scientific figures requiring fine real-world detail — cell mechanisms, animal experiments, material cross-sections — can all be generated, and the infinite canvas on the right means recognized text editing, layer splitting and editable-PPT export are all mouse clicks away. It's very friendly to teachers and students who don't write code.

Its drawbacks are equally clear: it has usage costs and requires online login and authorization — image generation, layer splitting and editable-PPT export all consume account credits, unlike Method 1 where an open-source code Skill runs repeatedly on nothing but your existing Codex quota.
<!-- /bilingual:section -->

## 03｜总结：两种方法怎么选？/ Summary: How to Choose Between the Two Methods?

<!-- bilingual:section -->
<!-- lang:zh -->
为了方便大家一眼看清区别，我把这两种方法的配置、收费、可编辑方式以及各自的优势和缺点汇总成了下面这张表：
<!-- lang:en -->
To make the differences clear at a glance, I've summarized the setup, cost, editing methods, strengths and weaknesses of both methods in the table below:
<!-- /bilingual:section -->

| 对比维度 / Dimension | 方法一：安装代码型Skill（以FigGenie为例） / Method 1: install a code-type Skill (FigGenie) | 方法二：配置MCP（以YILA为例） / Method 2: configure an MCP (YILA) |
| --- | --- | --- |
| 配置与耗时 / Setup & time | 发仓库地址自动装，首次配依赖与自检约5分钟 / Send the repo URL for auto-install; first-time dependency setup and self-check ~5 min | 粘贴安装提示并浏览器登录授权，约2分钟配好 / Paste the install prompt and authorize via browser login; ready in ~2 min |
| 是否收费 / Cost | Skill开源免费，免第三方密钥（计入Codex用量） / Skill is open-source and free, no third-party key (counts against Codex usage) | 按YILA账号积分规则计费（具体以实际扣费为准） / Billed by YILA account credit rules (actual charges apply) |
| 可编辑方式 / Editing | 编辑SVG源文件，按需导出原生对象PPTX，可另导PDF / Edit SVG source, export native-object PPTX on demand, PDF optional | 画布支持识别改字、自动或手动拆层，导出SVG与可编辑PPTX / Canvas offers text recognition editing, auto/manual layer splitting, SVG and editable PPTX export |
| 核心优势 / Key strength | 无额外接口费用；架构图与流程图是原生对象，对齐准 / No extra API cost; architecture diagrams and flowcharts are native, well-aligned objects | 免配本地Python环境；复杂实物科研图也能在画布改字拆层 / No local Python setup; complex real-object figures can be edited and split right in the canvas |
| 主要缺点 / Main drawback | 纯代码画复杂实物偏简笔（嵌位图则图标内非矢量），生成与自检较慢，预览页不支持直接拖拽改字 / Pure-code complex objects look sketchy (embedded bitmaps aren't vector), generation and self-checks are slow, no drag-to-edit in preview | 生图、改字拆层与导可编辑PPT需耗积分，需联网授权，复杂图PPT底层为拆层位图加文本框（大改版式需重画） / Generation, editing/splitting and editable-PPT export cost credits, requires online authorization; complex-figure PPTs are split bitmaps plus text boxes (major layout changes need a redraw) |
| 适合场景 / Best for | 架构图、流程图、结构示意图（全由方框、箭头与简洁符号组成） / Architecture diagrams, flowcharts, structural schematics (all boxes, arrows and simple symbols) | 需细致呈现细胞、实验动物、器材或材料截面的复杂科研图 / Complex figures needing detailed rendering of cells, lab animals, equipment or material cross-sections |

<!-- bilingual:section -->
<!-- lang:zh -->
另外补充一句：如果既不装代码型Skill、也不配MCP，直接调用Codex内置的image_gen工具，也能画出复杂的科研位图，只是生成的合成位图没有独立的文字和图形对象，逐元素编辑仍需要额外做分割与文字修补后处理。

具体怎么判断哪一类图装个代码型Skill就够用了，哪一类图更适合配MCP？大家不用按专业去硬分，只要看这张图的结构能不能用简洁几何符号表达，还是必须细致画出科研实物外观就行，我把两类代表性的实测图拼在了一起方便大家对照。
<!-- lang:en -->
One additional note: if you neither install a code-type Skill nor configure an MCP, invoking Codex's built-in image_gen tool directly can also produce complex scientific bitmaps — but the resulting composite bitmap has no independent text and graphic objects, so element-by-element editing still requires extra segmentation and text-repair post-processing.

How exactly do you decide which kind of figure a code-type Skill is enough for, and which is better suited to an MCP? You don't need to split hairs by discipline — just look at whether the figure's structure can be expressed with simple geometric symbols or must render the appearance of real scientific objects in detail. I've stitched two representative test figures together below for easy comparison.
<!-- /bilingual:section -->

![图17｜按画面元素区分适用范围 / Distinguishing the applicable scope by visual elements](/halo-notes/articles/assets/codex-editable-science-figures/img5.jpg)

<!-- bilingual:section -->
<!-- lang:zh -->
图17｜按画面元素区分适用范围，纯方框箭头与简洁符号图装代码型Skill就够用，需细致呈现细胞、动物或器材外观的图更适合配MCP

如果整张图靠方框、线条、箭头和文字就能讲清楚，也不介意花几分钟配一下本地依赖，装一个FigGenie-Skill或者drawio-skill就足够用了。比如计算机和工科论文里的神经网络架构图、算法模块管线图，文社科与管理学常用的理论假设框图、中介调节概念模型图，还有临床医学和综述里的PRISMA文献筛选流程图、受试者入组排除框图，用第一种方法画出来本身就是对齐工整的原生形状（至于柱状图、折线图这类数据统计图表，直接让Codex调用Python数据绘图库生成即可）。

反过来，只要你的图里需要细致呈现具体的科研实物外观，比如生物医学里的线粒体、核糖体、磷脂双分子层和DNA双螺旋，实验技术路线图里要放大小鼠、器官组织和离心管，或者化学材料论文里要画多层器件截面和界面微观反应，手写矢量代码去画细节会比较耗时且偏简笔，直接生图又缺独立图层，这类图配MCP在画布里生成和拆层就会顺手很多。

就我自己和课题组学生来说，我使用MCP比较多。连接一个YILA的MCP服务，就能同时调用科研画图和论文搜索等多个工具接口。我在写这篇公众号的时候，也问了项目组的学生，看了一下学生的视角。学生也反馈偏向MCP比skill方便。
<!-- lang:en -->
Figure 17 | Distinguishing the applicable scope by visual elements: figures of pure boxes, arrows and simple symbols are well served by a code-type Skill, while figures that must render cells, animals or equipment in detail are better suited to an MCP

If the whole figure can be explained with boxes, lines, arrows and text — and you don't mind spending a few minutes setting up local dependencies — installing a FigGenie-Skill or drawio-skill is quite enough. Examples include neural network architecture diagrams and algorithm module pipeline diagrams in computer science and engineering papers, theoretical-hypothesis block diagrams and mediation/moderation conceptual model diagrams common in humanities, social sciences and management, plus PRISMA literature-screening flowcharts and subject inclusion/exclusion block diagrams in clinical medicine and reviews. Drawn with the first method, these come out as neatly aligned native shapes (as for statistical charts like bar or line plots, just have Codex call Python data-plotting libraries to generate them).

Conversely, whenever your figure needs to render the appearance of concrete scientific objects in detail — mitochondria, ribosomes, phospholipid bilayers and DNA double helices in biomedicine; enlarged mice, organ tissue and centrifuge tubes in experimental technique roadmaps; or multi-layer device cross-sections and interfacial microscopic reactions in chemistry and materials papers — hand-writing vector code for the details is time-consuming and ends up sketchy, while direct image generation lacks independent layers. For this kind of figure, pairing with an MCP to generate and split layers in the canvas is far smoother.

For myself and the students in my group, I use the MCP more. Connecting one YILA MCP service gives access to multiple tool interfaces for scientific drawing and literature search at once. While writing this piece for my WeChat official account I also asked the students in the project team for their perspective — and they likewise reported that the MCP feels more convenient than the Skill.
<!-- /bilingual:section -->

![课题组学生反馈MCP比Skill更省事：无需挑Skill、直接对话上手 / A student's feedback in chat: MCP is less hassle than Skills — no need to pick a Skill, just start chatting](/halo-notes/articles/assets/codex-editable-science-figures/img6.jpg)

## 04｜附：三套常用绘图提示词 / Appendix: Three Ready-to-Use Drawing Prompt Templates

<!-- bilingual:section -->
<!-- lang:zh -->
不管你用上面哪一种方法，提示词写清楚了，初稿一次达标的概率都会高很多。像我在[《GPTImage2做科研绘图：如何写提示词？》](https://mp.weixin.qq.com/s?__biz=MzkzNjY4NTE0OA==&mid=2247484166&idx=1&sn=c636c86344b4f762160bb79cfb2a657b&scene=21#wechat_redirect)和[《Nature、Cell等顶刊编辑更喜欢什么样的科研绘图？》](https://mp.weixin.qq.com/s?__biz=MzkzNjY4NTE0OA==&mid=2247485059&idx=1&sn=9ae16e9a6349c39452ef8c036e8e7379&scene=21#wechat_redirect)里分享过的经验，不要把整段论文摘要直接复制进去，而是按“画面流向、分阶段模块、箭头关系、配色风格”四句话交代清楚。下面这三套模板可以直接复制，把中括号里的词换成你自己的课题就能用（模板里的“矢量风格”指视觉画风，如需直接交付SVG或逐对象可编辑PPTX，记得在对话末尾一并注明导出格式要求）。

第一套适合生物医学细胞信号通路与药物机制图。
<!-- lang:en -->
Whichever method you use, a clearly written prompt greatly raises the odds of the first draft passing muster. As I shared in ["GPTImage2 for Scientific Figures: How to Write Prompts?"](https://mp.weixin.qq.com/s?__biz=MzkzNjY4NTE0OA==&mid=2247484166&idx=1&sn=c636c86344b4f762160bb79cfb2a657b&scene=21#wechat_redirect) and ["What Kind of Scientific Figures Do Editors at Nature, Cell and Other Top Journals Prefer?"](https://mp.weixin.qq.com/s?__biz=MzkzNjY4NTE0OA==&mid=2247485059&idx=1&sn=9ae16e9a6349c39452ef8c036e8e7379&scene=21#wechat_redirect), don't paste the entire paper abstract in — instead lay it out in four sentences covering visual flow, staged modules, arrow relationships and color style. The three templates below can be copied directly; just replace the bracketed words with your own topic (the "vector style" in the templates refers to the visual art style — if you want SVG delivered directly or an object-by-object editable PPTX, remember to state the export format requirements at the end of the conversation).

The first template suits biomedical cell signaling pathway and drug mechanism diagrams.
<!-- /bilingual:section -->

```
请画一张适合放进论文的【细胞/分子机制】示意图，纯白背景，扁平学术矢量插画风格，英文标注。
画面按从左到右逻辑布局：
1. 左侧展示【起始细胞外刺激或线粒体代谢模块】，用黑色实线箭头连接转运路径，并用红色虚线（末端带T形抑制符号）标注【抑制剂名称】的阻断作用；
2. 中间展示【胞质信号传递或囊泡内体逃逸环节】，清楚标注关键蛋白与中间产物缩写；
3. 右侧展示【细胞核内转录调控或核糖体翻译产物】，箭头指向最终表型或核心基因列表。
要求：低饱和学术配色（蓝灰、浅棕与暖橙点缀），避免夸张3D渲染与海报质感，所有英文标签拼写准确且留白充足。
```

<!-- bilingual:section -->
<!-- lang:zh -->
第二套适合材料科学、新能源催化与半导体多层剖面图。
<!-- lang:en -->
The second template suits materials science, new-energy catalysis and semiconductor multi-layer cross-section diagrams.
<!-- /bilingual:section -->

```
请生成一张用于论文发表的【多层器件/材料截面】传输机制示意图，纯白背景，简洁2D剖面矢量风，英文标注。
结构从上到下依次展示：【顶层电极/保护层】、【传输层A】、【核心活性层】、【传输层B】、【基底与背电极】。
重点在界面处绘制清晰的【离子迁移或电子传导】箭头路径，并在局部加入圆形放大视窗展示微观界面反应。
要求：用低饱和蓝、灰、暖绿区分不同功能层，各层边界平直对齐，标签置于层内或引线外侧，不遮挡箭头路径。
```

<!-- bilingual:section -->
<!-- lang:zh -->
第三套适合动物实验、多组学整合与算法技术路线流程图。
<!-- lang:en -->
The third template suits animal experiments, multi-omics integration and algorithm technique-roadmap flowcharts.
<!-- /bilingual:section -->

```
请画一张横向科研实验技术路线流程图，纯白背景，扁平学术矢量风，圆角矩形模块化排版，英文标注。
流程从左到右分为四个阶段：
阶段一：【样本分组与给药处理，如 Aged mice, vehicle vs. treatment】；
阶段二：【组织取样与预处理，配简洁实验器材小图标】；
阶段三：分叉展示并行检测通路（上支为【测序/表征方法A】，下支为【测序/表征方法B】）；
阶段四：两路汇合进入【多组学整合分析与下游验证，配聚类散点与热图缩略示意】。
要求：方框间距均匀，连接箭头清晰，留白充足，方便后续编辑SVG或导出PPT微调文字。
```

<!-- bilingual:section -->
<!-- lang:zh -->
最后提醒一句，不管是用Skill代码生成的矢量图，还是通过MCP画布导出的PPT，放进正式论文或申报书之前，里面的英文专业术语拼写、箭头因果方向和比例逻辑，一定要自己逐字再核对一遍。
<!-- lang:en -->
One final reminder: whether it's a vector figure generated by Skill code or a PPT exported from the MCP canvas, before putting it into a formal paper or grant application you must personally double-check the English terminology spelling, the causal direction of arrows and the proportional logic, word by word.
<!-- /bilingual:section -->
