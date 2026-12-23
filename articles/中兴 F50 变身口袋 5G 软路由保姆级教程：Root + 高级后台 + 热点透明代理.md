# 中兴 F50 变身口袋 5G 软路由保姆级教程：Root + 高级后台 + 热点透明代理 / ZTE F50 as a Pocket 5G Soft Router: A Step-by-Step Guide to Root, Advanced Backend and Transparent Hotspot Proxy

- 原始链接：https://x.com/suversal/status/2135575782319935880
- 作者：苏码玩家（[@suversal](https://x.com/suversal)）
- 发布时间：2026-12-23

![中兴 F50 变身口袋 5G 软路由保姆级教程封面 / Cover: ZTE F50 turned into a pocket 5G soft router](/halo-notes/articles/assets/x-2135575782319935880/cover.jpg)

---

<!-- bilingual:section -->

<!-- lang:zh -->

> 不破坏原厂系统、不用买 TF 卡、全在 Mac 上完成：底层全量备份 → Magisk 持久 Root → UFI-TOOLS 高级后台 → Mihomo 热点透明代理。全文拆成三个独立模块，按需做到哪一步都可以随时停。

最近手机流量不够用，办了张大流量卡，奈何手机卡槽不够用，干脆又打算买一个随身 Wi-Fi。刚好刷 𝕏 看到不少朋友推荐中兴 F50——不仅便宜，关键是能刷机、可玩性高，二话不说搞了一台，今天这篇文章详细介绍一下 F50 的刷机步骤。

可能很多朋友买它回来就是插张流量卡、出门发个 5G 热点，但坦白说，只拿它当普通随身 Wi-Fi 真的太浪费硬件了——这巴掌大的小盒子里，塞着一颗 8 核紫光展锐 T760，底层跑的其实是 Android 13。

既然本质是一台“没有屏幕的 5G 安卓机”，能玩的花样就多了：

- 实时看温度和 5G 信号参数、锁频段/锁小区
- 把流量卡收到的短信自动转发到微信、Telegram 或邮箱
- 在设备底层跑起 Mihomo 透明代理，手机、电脑、iPad、Switch 只要连上它的 Wi-Fi 热点，不用开任何代理软件，直接国内直连、海外自动走节点

为了方便按需抄作业，全文拆成了三个独立模块，做到哪一步都可以随时停：

- 第一部分：刷入持久 Root（必做底座；如果你只打算 Root 完去刷 OpenWrt 双系统，做到这里即可）
- 第二部分：安装 UFI-TOOLS 高级后台（选装；想要温度/信号监控、锁频段、短信转发、插件商店做到这里）
- 第三部分：部署 Mihomo 热点透明代理（选装；想要连上 Wi-Fi 热点自动分流科学上网做到这里）

> ⚡ 太长不看 / 懒得自己敲命令？
> 直接滑到文末的「懒人彩蛋」，复制对应的 AI Agent 提示词让终端 Agent 一步步自动帮你跑完；
> 连 Prompt 都懒得复制？ 直接下载本文的纯 Markdown 导出文件 [suversal.com/blog/ys9klvr0tf/export](https://suversal.com/blog/ys9klvr0tf/export)，直接丢给你的 AI Agent 说一句「按这份教程帮我执行第 X 部分」即可，你只需要配合拔插两次 USB 线！

<!-- lang:en -->

> A full low-level backup → persistent Magisk Root → UFI-TOOLS advanced backend → Mihomo hotspot transparent proxy, all done on a Mac, without touching the stock system and without buying a TF card. The guide is split into three independent modules, so you can stop at whichever stage is enough for you.

My phone plan kept running short, so I got a big-data SIM — but the phone has no spare SIM slot, so I figured I may as well buy a portable Wi-Fi. Right around then I saw plenty of people on 𝕏 recommending the ZTE F50: cheap, and best of all, flashable and full of tinkering potential. I grabbed one without a second thought; this article walks through the F50 flashing steps in detail.

Many people buy it just to pop in a data SIM and share a 5G hotspot on the go. But honestly, using it as a plain portable Wi-Fi wastes the hardware: inside this palm-sized box sits an 8-core UNISOC T760, and what actually runs underneath is Android 13.

Since it is essentially a “5G Android phone without a screen”, there is a lot more you can do with it:

- Real-time temperature and 5G signal parameters, band and cell locking
- Automatic forwarding of SMS received on the data SIM to WeChat, Telegram or email
- Running a Mihomo transparent proxy at the device level: phones, computers, iPads and Switches that join its Wi-Fi hotspot need no proxy app at all — domestic traffic goes direct, overseas traffic automatically takes a node

To make it easy to follow on demand, the guide is split into three independent modules; you can stop at any stage:

- Part 1: flash persistent Root (the mandatory foundation; if you only want Root so you can go on to the OpenWrt dual-boot, this stage is enough)
- Part 2: install the UFI-TOOLS advanced backend (optional; for temperature and signal monitoring, band locking, SMS forwarding and the plugin store, do this one)
- Part 3: deploy the Mihomo hotspot transparent proxy (optional; for automatic split-routing proxy access the moment a device joins the hotspot, do this one)

> ⚡ TL;DR — too lazy to type the commands yourself?
> Jump straight to the “lazy bonus” at the end and copy the matching AI agent prompt, then let a terminal agent run it for you step by step;
> Too lazy even to copy a prompt? Download this guide's plain Markdown export at [suversal.com/blog/ys9klvr0tf/export](https://suversal.com/blog/ys9klvr0tf/export) and hand it to your AI agent with “follow this guide and run part X for me” — the only thing you have to do is unplug and replug the USB cable twice!

<!-- /bilingual:section -->

---

## 动手前先看懂：方案怎么选？原理是什么？ / Before you start: which route to pick, and how it works

## 1. 原厂安卓增强 vs OpenWrt 双系统，怎么选？ / 1. Stock Android enhanced vs OpenWrt dual-boot: which one?

| 对比项 / Item | 原厂安卓 + 高级后台 + 透明代理（本文方案） / Stock Android + advanced backend + transparent proxy (this guide) | OpenWrt 双系统（`mu300-linux`） / OpenWrt dual-boot (`mu300-linux`) |
| --- | --- | --- |
| **是否需要 TF 卡** / **Needs a TF card?** | **不需要**（32GB 机身直接装，占用不到 200MB） / **Not needed** (installs straight onto the 32GB storage, taking under 200 MB) | 32GB 版必须插 TF 卡，且运行中禁止热拔 / The 32GB model requires a TF card, and hot-unplugging it while running is forbidden |
| **原厂系统与 Wi-Fi** / **Stock system and Wi-Fi** | **完全保留**，原厂基带、双频 Wi-Fi、温控 100% 兼容 / **Fully preserved** — stock baseband, dual-band Wi-Fi and thermal control stay 100% compatible | Wi-Fi 仅支持单频（2.4G / 5G 二选一） / Wi-Fi is single-band only (pick either 2.4G or 5G) |
| **实用小功能** / **Handy extras** | 温度/信号监控、锁频段、短信转发、插件商店开箱即用 / Temperature and signal monitoring, band locking, SMS forwarding and a plugin store, ready out of the box | 有专属 LuCI 面板，偏软路由思维 / Has its own LuCI panel, closer to soft-router thinking |
| **代理与分流** / **Proxy and routing** | `box_for_root` + Mihomo，12 万+ 规则仅占 ~45MB 内存，日常够用 / `box_for_root` + Mihomo: 120k+ rules take only ~45 MB of RAM, plenty for daily use | 完整 OpenWrt 软路由生态，复杂组网/防火墙更强 / The full OpenWrt soft-router ecosystem; stronger for complex networking and firewalls |
| **还原成本** / **Cost of reverting** | **极低**：卸载 App + 删模块就行，几乎零风险 / **Very low**: uninstall the app and remove the module, almost zero risk | 涉及双槽切换与引导管理 / Involves dual-slot switching and boot management |

<!-- bilingual:section -->

<!-- lang:zh -->

而且两条路线完全不冲突：今天先把本文第一部分的 Root 搞定，以后买到 TF 卡随时可以继续刷 OpenWrt 双系统。

<!-- lang:en -->

And the two routes do not conflict at all: get Part 1's Root done today, and whenever you buy a TF card later you can go on to flash the OpenWrt dual-boot.

<!-- /bilingual:section -->

## 2. 整套方案的工作原理 / 2. How the whole setup works

![整套方案架构：UFI-TOOLS 管硬件与短信，Mihomo 通过 br0 网桥 TPROXY 接管热点流量实现国内外自动分流 / Architecture: UFI-TOOLS handles hardware and SMS while Mihomo takes over hotspot traffic via TPROXY on the br0 bridge, splitting domestic and overseas traffic automatically](/halo-notes/articles/assets/x-2135575782319935880/img1.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

整套方案架构：UFI-TOOLS 管硬件与短信，Mihomo 通过 br0 网桥 TPROXY 接管热点流量实现国内外自动分流

<!-- lang:en -->

Overall architecture: UFI-TOOLS manages the hardware and SMS, while Mihomo takes over the hotspot traffic through TPROXY on the br0 bridge to split domestic and overseas traffic automatically.

<!-- /bilingual:section -->

## 3. 四条保命红线（动手前必读） / 3. Four life-saving red lines (read before starting)

<!-- bilingual:section -->

<!-- lang:zh -->

> ⚠️ 红线提醒（务必遵守）
>
> 1.确认机型是普通版 F50（代号 MU300）：F50 Pro 是 MU3356，分区和基带完全不同，刷错包必变砖，千万别套用！
>
> 2.确认固件版本是 B09：本文基于 F50_FLYMODEM_ZYV1.0.0B09 实测（如果当前是 B13 / B15 / B16，需先降级到 B09 再继续）。
>
> 3.先备份再写入：用 spd_dump 备份出来的原始分区包含你的 IMEI 和射频校准，只存电脑本地，绝不上传；禁止盲跑全量刷机脚本，禁止覆盖 prodnv、nr_fixnv*、persist、calinv。
>
> 4.千万别点官方 OTA 升级：Root 后如果点了中兴原厂后台（192.168.0.1）的系统升级，Root 会直接失效。

<!-- lang:en -->

> ⚠️ Red-line reminders (must follow)
>
> 1. Confirm the model is the standard F50 (codename MU300): the F50 Pro is MU3356, with completely different partitions and baseband — flashing the wrong package bricks the device, never apply it!
>
> 2. Confirm the firmware version is B09: this guide was tested on F50_FLYMODEM_ZYV1.0.0B09 (if yours is B13 / B15 / B16, downgrade to B09 first).
>
> 3. Back up before writing: the raw partitions dumped by spd_dump contain your IMEI and RF calibration — keep them on your computer only, never upload them; never blindly run a full-flash script, and never overwrite prodnv, nr_fixnv*, persist or calinv.
>
> 4. Never click the official OTA upgrade: once rooted, running the system upgrade in ZTE's stock backend (192.168.0.1) wipes Root immediately.

<!-- /bilingual:section -->

---

## 第一部分：刷入持久 Magisk Root（全链路底座） / Part One: Flashing a Persistent Magisk Root (the full-stack foundation)

<!-- bilingual:section -->

<!-- lang:zh -->

> 本部分适用于所有想折腾 F50 的用户（无论你后面想装高级后台，还是打算插 TF 卡刷 OpenWrt 双系统，都需要先完成这一步）。

<!-- lang:en -->

> This part applies to anyone who wants to tinker with the F50 (whether you plan to install the advanced backend afterwards or to flash the OpenWrt dual-boot from a TF card, you need to finish this step first).

<!-- /bilingual:section -->

## 1.1 准备 Mac 环境 & 开启 USB 调试 / 1.1 Set up the Mac environment & enable USB debugging

<!-- bilingual:section -->

<!-- lang:zh -->

在 Mac 终端安装依赖工具：

<!-- lang:en -->

Install the required tools in a Mac terminal:

<!-- /bilingual:section -->

```bash
brew install --cask android-platform-tools
brew install libusb python git gh

export ADB="$(command -v adb || echo "$HOME/Library/Android/sdk/platform-tools/adb")"
"$ADB" version
```

<!-- bilingual:section -->

<!-- lang:zh -->

开启 F50 隐藏的 USB 调试页：

1. F50 插电开机，连上它的 Wi-Fi，浏览器打开 http://192.168.0.1 登录原厂后台（出厂密码在机身背面标签上）；
1. 保持登录状态，新标签页打开隐藏地址：http://192.168.0.1/index.html#usb_port；
1. 开启 USB 调试 并应用。

<!-- lang:en -->

Open the F50's hidden USB debugging page:

1. Power the F50 on, join its Wi-Fi, open http://192.168.0.1 in a browser and log in to the stock backend (the factory password is on the label on the back of the device);
2. Keeping the session logged in, open the hidden address in a new tab: http://192.168.0.1/index.html#usb_port;
3. Turn on USB debugging and apply.

<!-- /bilingual:section -->

![F50 原厂后台隐藏页开启 USB 调试：USB端口选「打开」后点「应用」 / Enabling USB debugging on the F50 stock backend's hidden page: set the USB port to On and click Apply](/halo-notes/articles/assets/x-2135575782319935880/img2.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

用 USB 线把 F50 直插 Mac 机身原生 Type-C 口（尽量别过扩展坞），执行只读检查：

<!-- lang:en -->

Plug the F50 straight into a native Type-C port on the Mac with a USB cable (avoid hubs if you can) and run a read-only check:

<!-- /bilingual:section -->

```bash
"$ADB" devices -l
"$ADB" -d shell 'for k in ro.product.device ro.build.display.id ro.boot.slot_suffix; do echo "$k=$(getprop "$k")"; done; id'
```

<!-- bilingual:section -->

<!-- lang:zh -->

核对输出结果中的三项关键信息：

- ro.product.device=MU300（设备硬件代号）：确认是普通版 F50（MU300），而不是 F50 Pro（MU3356）；
- ro.build.display.id=F50_FLYMODEM_ZYV1.0.0B09（固件版本）：尾号为 B09 说明无需降级，可直接刷 Root；
- ro.boot.slot_suffix=_a（当前活动启动槽位）：_a 代表当前跑在 A 槽，后续刷写对应写入 trustos_a 和 boot_a（若为 _b 则对应改写 B 槽）。

<!-- lang:en -->

Check three key facts in the output:

- ro.product.device=MU300 (hardware codename): confirms this is the standard F50 (MU300) and not an F50 Pro (MU3356);
- ro.build.display.id=F50_FLYMODEM_ZYV1.0.0B09 (firmware version): a B09 suffix means no downgrade is needed and you can flash Root directly;
- ro.boot.slot_suffix=_a (active boot slot): _a means it is running from slot A, so the writes go to trustos_a and boot_a (with _b, write to slot B instead).

<!-- /bilingual:section -->

![adb 只读检查输出：ro.product.device=MU300、固件尾号 B09、活动槽位 _a / Read-only adb check output: MU300, B09 firmware and active slot _a](/halo-notes/articles/assets/x-2135575782319935880/img3.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

> 💡 为什么不用 fastboot flashing unlock？
> 在展锐平台的 F50 上执行标准 Fastboot 解锁只会报 FAILED (remote: 'unknown cmd.')。正确路线是走**展锐下载模式（spd_dump）**备份底层分区，再刷入配套的 TrustOS 补丁与 Magisk Boot。

<!-- lang:en -->

> 💡 Why not fastboot flashing unlock?
> On the UNISOC-based F50, a standard Fastboot unlock only returns FAILED (remote: 'unknown cmd.') The correct route is to back up the low-level partitions through **UNISOC download mode (spd_dump)**, then flash the matching TrustOS patch and Magisk Boot.

<!-- /bilingual:section -->

## 1.2 下载并校验刷机工具包 / 1.2 Download and verify the flashing toolkit

```bash
mkdir -p ~/f50-root/downloads ~/f50-root/prepared
cd ~/f50-root

# 1. 克隆工具仓库（获取 Mac 原生 spd_dump）
git clone https://github.com/dikeckaan/zte-f50-toolkit.git ~/f50-root/zte-f50-toolkit

# 2. 下载 B09 Root 镜像包（约 975MB）
gh release download releasev1 -R dikeckaan/zte-f50-toolkit -D ~/f50-root/downloads

# 3. 下载与 B09 Magisk boot 配套的 Magisk Canary 28103 APK
gh release download canary-28103 -R topjohnwu/Magisk -p 'app-release.apk' -D ~/f50-root/downloads

# 4. 准备 Apple Silicon 原生 spd_dump（Intel Mac 请运行 mac-f50/install-mac.sh 编译）
cp ~/f50-root/zte-f50-toolkit/mac-f50/bin/spd_dump-arm64 ~/f50-root/zte-f50-toolkit/mac-f50/bin/spd_dump
chmod +x ~/f50-root/zte-f50-toolkit/mac-f50/bin/spd_dump
```

<!-- bilingual:section -->

<!-- lang:zh -->

校验 SHA256 并提取 bin/ 目录：

<!-- lang:en -->

Verify the SHA256 and extract the bin/ directory:

<!-- /bilingual:section -->

```bash
shasum -a 256 ~/f50-root/downloads/f50-downgrade-unlock-modempatch.zip
# 必须等于：33cfc91eb96f67f49d5b722aaf06c7ccb5ead534f38f896191a72e22c18c1af7

mkdir -p ~/f50-root/toolkit-releasev1
unzip -o ~/f50-root/downloads/f50-downgrade-unlock-modempatch.zip '*.bat' 'bin/*' -d ~/f50-root/toolkit-releasev1
```

## 1.3 底层原始分区全量备份（必做，约 5 分钟） / 1.3 Full backup of the raw low-level partitions (required, ~5 minutes)

<!-- bilingual:section -->

<!-- lang:zh -->

这步会把 GPT、A/B 两槽、NV/IMEI、persist、trustos、boot、misc 等 76 个关键分区（约 5.3 GB）全部完整拉到 Mac 本地：

<!-- lang:en -->

This step pulls all 76 key partitions — GPT, both A/B slots, NV/IMEI, persist, trustos, boot, misc and more (about 5.3 GB) — down to your Mac in full:

<!-- /bilingual:section -->

```bash
export BACKUP_DIR="$HOME/mu300-backups/F50-B09-spd-backup-$(date +%Y%m%d-%H%M%S)"
mkdir -p "$BACKUP_DIR" && chmod 700 "$BACKUP_DIR"
cd "$BACKUP_DIR"

~/f50-root/zte-f50-toolkit/mac-f50/bin/spd_dump \
  --wait 300 --verbose 1 --kickto 2 \
  path "$BACKUP_DIR" \
  partition_list "$BACKUP_DIR/partition_list.xml" \
  r all reset
```

<!-- bilingual:section -->

<!-- lang:zh -->

终端显示 Waiting for boot_diag/cali_diag/dl_diag connection (300s) 后，冷启动拔插：

1. 拔掉 F50 USB 线；
1. 等满 5 秒（确保灯彻底灭掉、完全断电，adb reboot 不算冷启动）；
1. 一次性插紧回 Mac，期间不要碰线，等它自动备份完成并重启。

<!-- lang:en -->

Once the terminal shows Waiting for boot_diag/cali_diag/dl_diag connection (300s), do a cold power cycle:

1. Unplug the F50's USB cable;
2. Wait a full 5 seconds (make sure the light goes out completely — a full power cut; adb reboot does not count as a cold boot);
3. Plug it firmly back into the Mac in one motion, don't touch the cable, and let the backup run to completion and the device reboot.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

> 💡 如遇 LIBUSB_ERROR_NO_DEVICE，属于 Mac 直连 --kickto 2 的常见握手竞态，重新跑命令再拔插一次即可。

<!-- lang:en -->

> 💡 If you hit LIBUSB_ERROR_NO_DEVICE, that is the usual handshake race when the Mac is connected directly with --kickto 2; just re-run the command and do the plug cycle once more.

<!-- /bilingual:section -->

## 1.4 拼接完整 6 MiB TrustOS 并刷入 Root / 1.4 Stitch a complete 6 MiB TrustOS and flash Root

<!-- bilingual:section -->

<!-- lang:zh -->

原厂 trustos_a 为 6 MiB，补丁 f50b09_t.bin 只有 5,178,856 字节，用本机原厂 trustos_a.bin 垫底拼成完整 6 MiB：

<!-- lang:en -->

The stock trustos_a is 6 MiB while the patch f50b09_t.bin is only 5,178,856 bytes, so pad it with your own stock trustos_a.bin to get a complete 6 MiB image:

<!-- /bilingual:section -->

```python
python3 - <<'PY'
import os
stock = open(os.path.join(os.environ["BACKUP_DIR"], "trustos_a.bin"), "rb").read()
patch = open(os.path.expanduser("~/f50-root/toolkit-releasev1/bin/f50b09_t.bin"), "rb").read()
assert len(stock) == 6 * 1024 * 1024 and len(patch) == 5178856
out = os.path.expanduser("~/f50-root/prepared/trustos_b09_patched_6m.bin")
open(out, "wb").write(patch + stock[len(patch):])
print("已生成 6 MiB 完整修补镜像:", out)
PY
```

<!-- bilingual:section -->

<!-- lang:zh -->

仅写入 trustos_a 和 boot_a 两个分区（总共 70 MB，十几秒写完）：

<!-- lang:en -->

Write only the two partitions trustos_a and boot_a (70 MB in total, done in a dozen seconds):

<!-- /bilingual:section -->

```bash
~/f50-root/zte-f50-toolkit/mac-f50/bin/spd_dump \
  --wait 300 --verbose 1 --kickto 2 \
  w trustos_a ~/f50-root/prepared/trustos_b09_patched_6m.bin \
  w boot_a ~/f50-root/toolkit-releasev1/bin/magiskf50b09.img \
  reset
```

<!-- bilingual:section -->

<!-- lang:zh -->

同样在看到等待提示后冷启动拔插一次，写完设备自动重启。

<!-- lang:en -->

Again, do one cold plug cycle when the waiting prompt appears; the device reboots by itself once the write finishes.

<!-- /bilingual:section -->

## 1.5 无屏幕操作 Magisk 修复环境并验收 Root / 1.5 Repair the Magisk environment without a screen and verify Root

<!-- bilingual:section -->

<!-- lang:zh -->

F50 没有实体屏幕，但内部有 480 × 854 的虚拟屏幕，用 「唤醒 + 截图 + 模拟点击」 即可完成环境修复（每次操作前必须发 KEYCODE_WAKEUP，否则截图全黑）：

<!-- lang:en -->

The F50 has no physical screen, but internally it has a 480 × 854 virtual one; “wake up + screenshot + simulated taps” is enough to repair the environment (send KEYCODE_WAKEUP before every action, otherwise screenshots come out all black):

<!-- /bilingual:section -->

```bash
# 1. 安装并启动 Magisk Canary 28103，截图看弹窗
"$ADB" wait-for-device
"$ADB" -d install -r ~/f50-root/downloads/app-release.apk
"$ADB" -d shell 'am start -n com.topjohnwu.magisk/.ui.MainActivity && sleep 4 && input keyevent KEYCODE_WAKEUP'
"$ADB" -d exec-out screencap -p > ~/f50-root/magisk-1.png
open ~/f50-root/magisk-1.png
```

![Magisk Canary 28103 激活后的主页状态（首次打开会弹出「需要修复运行环境」，点右下角确定自动重启） / Magisk Canary 28103's home screen after activation (on first launch it asks to repair the environment; tap OK at bottom right and it reboots itself)](/halo-notes/articles/assets/x-2135575782319935880/img4.png)

<!-- bilingual:section -->

<!-- lang:zh -->

Magisk Canary 28103 激活后的主页状态（首次打开时会弹出「需要修复运行环境」，点右下角确定自动重启）

<!-- lang:en -->

Magisk Canary 28103's home screen after activation (on first launch it shows “needs environment repair”; tap OK at the bottom right and the device reboots automatically).

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

看到弹窗后，点击右下角「确定」（480 × 854 参考坐标 390 508），等待设备自动重启：

<!-- lang:en -->

When the dialog appears, tap “OK” at the bottom right (390 508 in the 480 × 854 reference coordinates) and wait for the automatic reboot:

<!-- /bilingual:section -->

```bash
"$ADB" -d shell 'input keyevent KEYCODE_WAKEUP && sleep 1 && input tap 390 508'
```

<!-- bilingual:section -->

<!-- lang:zh -->

重启回来后触发一次 su 请求，再打开 Magisk 底部「超级用户」页（坐标 180 760），把 [SharedUID] Shell 右侧开关点开（坐标 405 220）：

<!-- lang:en -->

After it comes back up, trigger one su request, then open the “Superuser” page at the bottom of Magisk (coordinates 180 760) and flip the switch on the right of [SharedUID] Shell (coordinates 405 220):

<!-- /bilingual:section -->

```bash
"$ADB" wait-for-device
"$ADB" -d shell su -c id   # 首次可能超时拒绝，目的是让 Shell 进授权列表
"$ADB" -d shell 'input keyevent KEYCODE_WAKEUP && am start -n com.topjohnwu.magisk/.ui.MainActivity && sleep 2 && input tap 180 760 && sleep 1 && input tap 405 220 && sleep 1 && su -c id'
```

<!-- bilingual:section -->

<!-- lang:zh -->

看到 uid=0(root) gid=0(root) groups=0(root) context=u:r:magisk:s0 后，执行 "$ADB" -d reboot 重启再验一次 su -c id 仍为 uid=0(root)，第一部分彻底完工！

<!-- lang:en -->

Once you see uid=0(root) gid=0(root) groups=0(root) context=u:r:magisk:s0, run "$ADB" -d reboot, check su -c id once more after the restart and confirm it still returns uid=0(root) — Part One is completely done!

<!-- /bilingual:section -->

![在 Magisk「超级用户」页开启 SharedUID Shell 开关后，终端执行 su -c id 即可稳定返回 uid=0(root) / After enabling the SharedUID Shell switch on Magisk's Superuser page, su -c id in the terminal reliably returns uid=0(root)](/halo-notes/articles/assets/x-2135575782319935880/img5.png)

<!-- bilingual:section -->

<!-- lang:zh -->

在 Magisk「超级用户」页开启 [SharedUID] Shell 开关后，终端执行 su -c id 即可稳定返回 uid=0(root)

<!-- lang:en -->

After enabling the [SharedUID] Shell switch on Magisk's “Superuser” page, running su -c id in the terminal reliably returns uid=0(root).

<!-- /bilingual:section -->

---

## 第二部分：安装 UFI-TOOLS 高级后台（选装） / Part Two: Install the UFI-TOOLS Advanced Backend (optional)

<!-- bilingual:section -->

<!-- lang:zh -->

> 想要温度/信号实时监控、免重启锁频段/锁小区、短信自动转发（微信/TG/邮箱）、定时任务、插件商店的读者，接着做这一部分。本质是普通 Android App，随时可卸载。

<!-- lang:en -->

> If you want live temperature and signal monitoring, band or cell locking without a reboot, automatic SMS forwarding (WeChat/TG/email), scheduled tasks or the plugin store, carry on with this part. It is really just an ordinary Android app and can be uninstalled at any time.

<!-- /bilingual:section -->

## 2.1 下载、安装并授予权限 / 2.1 Download, install and grant permissions

```bash
mkdir -p ~/f50-root/ufi-tools
gh release download Release -R kanoqwq/UFI-TOOLS -D ~/f50-root/ufi-tools
"$ADB" -d install -r ~/f50-root/ufi-tools/UFI-TOOLS_WEB_*.apk

# 授予流量统计、短信和保活白名单，启动服务
"$ADB" -d shell 'su -c "
appops set com.minikano.f50_sms GET_USAGE_STATS allow
dumpsys deviceidle whitelist +com.minikano.f50_sms
for p in android.permission.READ_SMS android.permission.SEND_SMS android.permission.RECEIVE_SMS android.permission.POST_NOTIFICATIONS; do
  pm grant com.minikano.f50_sms \$p 2>/dev/null || true
done
"'
"$ADB" -d shell monkey -p com.minikano.f50_sms -c android.intent.category.LAUNCHER 1
```

## 2.2 访问后台与必做设置 / 2.2 Reach the backend and the settings you must not skip

<!-- bilingual:section -->

<!-- lang:zh -->

- 手机连 F50 热点访问：http://192.168.0.1:2333
- Mac 连着 USB 不想切 Wi-Fi：执行端口转发后打开 http://127.0.0.1:2333

<!-- lang:en -->

- From a phone on the F50 hotspot: http://192.168.0.1:2333
- On a Mac connected over USB that would rather not switch Wi-Fi: forward the ports and open http://127.0.0.1:2333

<!-- /bilingual:section -->

```bash
"$ADB" -d forward tcp:2333 tcp:2333
"$ADB" -d forward tcp:1146 tcp:1146   # 页面内嵌 TTYD 网页终端端口
```

<!-- bilingual:section -->

<!-- lang:zh -->

首次登录会要两个密码：UFI 口令默认是 admin，第二个填你原厂后台 192.168.0.1 的管理密码。

<!-- lang:en -->

The first login asks for two passwords: the UFI passcode defaults to admin, and the second is the admin password of your stock backend at 192.168.0.1.

<!-- /bilingual:section -->

![UFI-TOOLS 登录框要求填入口令与密码：UFI 口令默认 admin，第二个填原厂后台管理密码 / The UFI-TOOLS login dialog asks for a passcode and a password: the UFI passcode defaults to admin, the second is the stock backend admin password](/halo-notes/articles/assets/x-2135575782319935880/img6.jpg)

![UFI-TOOLS v4.1.6 F50 后台主页：设备监控、基本状态、信号参数与锁定频段 / The UFI-TOOLS v4.1.6 F50 home page: device monitoring, basic status, signal parameters and band locking](/halo-notes/articles/assets/x-2135575782319935880/img7.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

建议顺手设置的 3 件事：

1. 修改默认 UFI 口令 admin，开启「高级功能」和「USB 调试自动启用」；
2. 配置「短信转发」（F50 无内置电池，记得关掉「电源监测」减少打扰）；
3. 弹窗提示新版本是 UFI-TOOLS 自身更新，放心点「一键更新」，不影响 B09 和 Root。

<!-- lang:en -->

Three things worth setting while you are in there:

1. Change the default UFI passcode admin, and turn on “Advanced functions” and “auto-enable USB debugging”;
2. Configure “SMS forwarding” (the F50 has no built-in battery, so remember to turn off “power monitoring” to cut the noise);
3. When a popup announces a new version, it is an update of UFI-TOOLS itself — go ahead and tap “one-click update”; it does not affect B09 or Root.

<!-- /bilingual:section -->

---

## 第三部分：部署 Mihomo 热点透明代理（选装） / Part Three: Deploy the Mihomo Hotspot Transparent Proxy (optional)

<!-- bilingual:section -->

<!-- lang:zh -->

> 想要手机、电脑、iPad 连上 F50 Wi-Fi 热点免装代理软件、直接国内直连 + 海外自动分流的读者，接着做这一部分。

<!-- lang:en -->

> If you want phones, computers and iPads to join the F50's Wi-Fi hotspot with no proxy app installed — domestic traffic direct, overseas traffic split automatically — carry on with this part.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

动手前先把我亲测踩平的 3 个 F50 专属大坑 记好：

1. 热点网桥叫 br0：box_for_root 默认不拦截 br+，必须手动加 allow br+；
2. 9090 端口冲突：中兴原厂进程 com.zte.web 占了 9090，Mihomo 面板必须改用 9091；
3. DNS 首次拉订阅防死锁：不要在 fallback 里填 1.1.1.1 / 8.8.8.8，直接用国内 DNS + fake-ip 模式即可丝滑拉通。

<!-- lang:en -->

Before you start, memorise these three F50-specific traps I hit and worked through myself:

1. The hotspot bridge is called br0: box_for_root does not intercept br+ by default, so you must add allow br+ by hand;
2. Port 9090 conflict: ZTE's own process com.zte.web occupies 9090, so the Mihomo dashboard has to move to 9091;
3. DNS deadlock when first pulling the subscription: do not put 1.1.1.1 / 8.8.8.8 in fallback; use domestic DNS plus fake-ip mode and it pulls through smoothly.

<!-- /bilingual:section -->

## 3.1 下载组件并安装 box_for_root 模块 / 3.1 Download the components and install the box_for_root module

```bash
mkdir -p ~/f50-root/proxy
# 1. box_for_root Magisk 模块
gh release download v1.10.2 -R taamarin/box_for_magisk -p 'box_for_root-v1.10.2.zip' -D ~/f50-root/proxy
# 2. Mihomo Android arm64 最新内核
gh release download -R MetaCubeX/mihomo -p 'mihomo-android-arm64-v8-*.gz' -D ~/f50-root/proxy
gunzip -f ~/f50-root/proxy/mihomo-android-arm64-v8-*.gz
mv ~/f50-root/proxy/mihomo-android-arm64-v8-* ~/f50-root/proxy/mihomo
# 3. MetaCubeXD 网页控制台 + 轻量 GeoIP
gh release download -R MetaCubeX/metacubexd -p 'compressed-dist.tgz' -D ~/f50-root/proxy
curl -fsSL https://github.com/MetaCubeX/meta-rules-dat/releases/download/latest/country-lite.mmdb -o ~/f50-root/proxy/Country.mmdb
```

<!-- bilingual:section -->

<!-- lang:zh -->

推送安装并配置 allow br+（安装提示无音量键会自动 10 秒超时走默认选项）：

<!-- lang:en -->

Push, install and configure allow br+ (the installer warns there is no volume key, so it falls back to the default option after a 10-second timeout):

<!-- /bilingual:section -->

```bash
"$ADB" -d push ~/f50-root/proxy/box_for_root-v1.10.2.zip /data/local/tmp/box_for_root.zip
"$ADB" -d push ~/f50-root/proxy/mihomo /data/local/tmp/mihomo
"$ADB" -d push ~/f50-root/proxy/compressed-dist.tgz /data/local/tmp/ui.tgz
"$ADB" -d push ~/f50-root/proxy/Country.mmdb /data/local/tmp/Country.mmdb
"$ADB" -d shell 'su -c "magisk --install-module /data/local/tmp/box_for_root.zip"'

"$ADB" -d shell 'su -c "
mkdir -p /data/adb/box/bin/xclash /data/adb/box/clash/dashboard
mv /data/local/tmp/mihomo /data/adb/box/bin/xclash/mihomo
chmod 755 /data/adb/box/bin/xclash/mihomo
ln -sf /data/adb/box/bin/xclash/mihomo /data/adb/box/bin/clash
tar -xzf /data/local/tmp/ui.tgz -C /data/adb/box/clash/dashboard
mv /data/local/tmp/Country.mmdb /data/adb/box/clash/Country.mmdb
rm -f /data/local/tmp/ui.tgz /data/local/tmp/box_for_root.zip
grep -q \"^allow br+\" /data/adb/box/ap.list.cfg || sed -i \"/^allow ap+/a allow br+\" /data/adb/box/ap.list.cfg
"'
```

## 3.2 写入开箱即用的 config.yaml（12 万+ 常用规则，仅占 45MB 内存） / 3.2 Write a ready-to-use config.yaml (120k+ common rules, only 45 MB of RAM)

<!-- bilingual:section -->

<!-- lang:zh -->

新建 ~/f50-root/proxy/config.yaml，把 url: 换成你自己的 Clash 订阅地址（出门使用建议给 secret 设个密码）：

<!-- lang:en -->

Create ~/f50-root/proxy/config.yaml and swap url: for your own Clash subscription address (when using it on the go, it is worth setting a password for secret):

<!-- /bilingual:section -->

```yaml
mixed-port: 7890
redir-port: 9797
tproxy-port: 9898
allow-lan: true
bind-address: "*"
mode: rule
log-level: info
ipv6: false
unified-delay: true
tcp-concurrent: true
find-process-mode: strict

# 避开原厂占用的 9090
external-controller: 0.0.0.0:9091
external-ui: dashboard
secret: ""

profile:
  store-selected: true
  store-fake-ip: true

sniffer:
  enable: true
  force-dns-mapping: true
  parse-pure-ip: true
  sniff:
    HTTP: { ports: [80, 8080-8880], override-destination: true }
    TLS: { ports: [443, 8443] }
    QUIC: { ports: [443, 8443] }

dns:
  enable: true
  listen: 0.0.0.0:1053
  ipv6: false
  enhanced-mode: fake-ip
  fake-ip-range: 198.18.0.1/16
  fake-ip-filter:
    - "*.lan"
    - "*.local"
    - "localhost.ptlogin2.qq.com"
    - "+.msftconnecttest.com"
    - "+.msftncsi.com"
  default-nameserver: [223.5.5.5, 119.29.29.29]
  proxy-server-nameserver: [223.5.5.5, 119.29.29.29]
  nameserver:
    - https://dns.alidns.com/dns-query
    - https://doh.pub/dns-query
    - 223.5.5.5
    - 119.29.29.29

proxy-providers:
  my_sub:
    type: http
    url: "https://替换成你的Clash订阅链接"
    path: ./proxy_providers/my_sub.yaml
    interval: 86400
    health-check: { enable: true, url: https://www.gstatic.com/generate_204, interval: 300 }

proxy-groups:
  - { name: "🚀 节点选择", type: select, use: [my_sub], proxies: [DIRECT] }
  - { name: "🤖 AI 服务", type: select, use: [my_sub], proxies: ["🚀 节点选择", DIRECT] }
  - { name: "📺 海外媒体", type: select, use: [my_sub], proxies: ["🚀 节点选择", DIRECT] }
  - { name: "💬 电报推特", type: select, use: [my_sub], proxies: ["🚀 节点选择", DIRECT] }
  - { name: "🍎 苹果微软", type: select, proxies: [DIRECT, "🚀 节点选择"] }
  - { name: "🎯 全球直连", type: select, proxies: [DIRECT, "🚀 节点选择"] }
  - { name: "🐟 漏网之鱼", type: select, proxies: ["🚀 节点选择", DIRECT] }

rule-anchor:
  ip: &ip { type: http, interval: 86400, behavior: ipcidr, format: mrs }
  domain: &domain { type: http, interval: 86400, behavior: domain, format: mrs }

rule-providers:
  private_domain: { <<: *domain, url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/private.mrs", path: ./rule_providers/private_domain.mrs }
  cn_domain: { <<: *domain, url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/cn.mrs", path: ./rule_providers/cn_domain.mrs }
  apple_domain: { <<: *domain, url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/apple-cn.mrs", path: ./rule_providers/apple_domain.mrs }
  microsoft_domain: { <<: *domain, url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/microsoft@cn.mrs", path: ./rule_providers/microsoft_domain.mrs }
  ai_domain: { <<: *domain, url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/category-ai-!cn.mrs", path: ./rule_providers/ai_domain.mrs }
  youtube_domain: { <<: *domain, url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/youtube.mrs", path: ./rule_providers/youtube_domain.mrs }
  netflix_domain: { <<: *domain, url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/netflix.mrs", path: ./rule_providers/netflix_domain.mrs }
  telegram_domain: { <<: *domain, url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/telegram.mrs", path: ./rule_providers/telegram_domain.mrs }
  twitter_domain: { <<: *domain, url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/twitter.mrs", path: ./rule_providers/twitter_domain.mrs }
  gfw_domain: { <<: *domain, url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/gfw.mrs", path: ./rule_providers/gfw_domain.mrs }
  private_ip: { <<: *ip, url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geoip/private.mrs", path: ./rule_providers/private_ip.mrs }
  cn_ip: { <<: *ip, url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geoip/cn.mrs", path: ./rule_providers/cn_ip.mrs }
  telegram_ip: { <<: *ip, url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geoip/telegram.mrs", path: ./rule_providers/telegram_ip.mrs }

rules:
  - RULE-SET,private_domain,DIRECT
  - RULE-SET,private_ip,DIRECT,no-resolve
  - RULE-SET,ai_domain,🤖 AI 服务
  - RULE-SET,youtube_domain,📺 海外媒体
  - RULE-SET,netflix_domain,📺 海外媒体
  - RULE-SET,telegram_domain,💬 电报推特
  - RULE-SET,telegram_ip,💬 电报推特,no-resolve
  - RULE-SET,twitter_domain,💬 电报推特
  - RULE-SET,apple_domain,🍎 苹果微软
  - RULE-SET,microsoft_domain,🍎 苹果微软
  - RULE-SET,cn_domain,🎯 全球直连
  - RULE-SET,gfw_domain,🚀 节点选择
  - RULE-SET,cn_ip,🎯 全球直连
  - MATCH,🐟 漏网之鱼
```

## 3.3 启动服务、选节点并做重启自启验收 / 3.3 Start the services, pick a node and verify auto-start after reboot

```bash
"$ADB" -d push ~/f50-root/proxy/config.yaml /data/local/tmp/config.yaml
"$ADB" -d shell 'su -c "
/data/adb/box/bin/xclash/mihomo -t -d /data/adb/box/clash -f /data/local/tmp/config.yaml &&
mv /data/local/tmp/config.yaml /data/adb/box/clash/config.yaml &&
/data/adb/box/scripts/box.service start &&
/data/adb/box/scripts/box.iptables enable
"'
"$ADB" -d forward tcp:9091 tcp:9091
```

<!-- bilingual:section -->

<!-- lang:zh -->

打开代理控制台：

- 手机连热点：http://192.168.0.1:9091/ui/
- Mac 转发：http://127.0.0.1:9091/ui/（首次连接把 Endpoint URL 里的默认端口 9090 改成 9091）

<!-- lang:en -->

Open the proxy dashboard:

- From a phone on the hotspot: http://192.168.0.1:9091/ui/
- Via the Mac port forward: http://127.0.0.1:9091/ui/ (on first connect, change the default port 9090 in Endpoint URL to 9091)

<!-- /bilingual:section -->

![MetaCubeXD 首次连接页：Endpoint URL 填 http://127.0.0.1:9091 后点 Connect / MetaCubeXD first-run page: set Endpoint URL to http://127.0.0.1:9091 and click Connect](/halo-notes/articles/assets/x-2135575782319935880/img8.jpg)

![MetaCubeXD 代理页：8 个代理组、节点选择与延迟测速 / MetaCubeXD proxies page: eight proxy groups, node selection and latency results](/halo-notes/articles/assets/x-2135575782319935880/img9.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

最后执行一次 "$ADB" -d reboot 做重启验收：开机后 2333 和 9091 自动拉起，手机关蜂窝连 F50 热点，国内 App 直连、海外/AI 秒开，整套改造大功告成！

<!-- lang:en -->

Finally run "$ADB" -d reboot to verify auto-start: after boot, 2333 and 9091 come up by themselves; turn cellular off on your phone, join the F50 hotspot, and domestic apps connect directly while overseas/AI services open instantly — the whole conversion is done!

<!-- /bilingual:section -->

---

## 日常速查：三个后台入口 & 如何还原 / Daily cheat sheet: the three backend entry points & how to revert

| 后台名称 / Backend | 用途 / Purpose | 连 F50 Wi-Fi 热点 / On the F50 Wi-Fi hotspot | Mac USB 转发 / Mac USB forwarding |
| --- | --- | --- | --- |
| **中兴原厂后台** / **ZTE stock backend** | 改 Wi-Fi 密码、开 USB 调试 / Change the Wi-Fi password, enable USB debugging | `http://192.168.0.1` | — |
| **UFI-TOOLS 高级后台** / **UFI-TOOLS advanced backend** | 温度/信号监控、锁频段、短信转发、插件 / Temperature and signal monitoring, band locking, SMS forwarding, plugins | `http://192.168.0.1:2333` | `http://127.0.0.1:2333` |
| **Mihomo 代理面板** / **Mihomo proxy dashboard** | 切换节点、测速、看分流规则 / Switch nodes, run speed tests, inspect routing rules | `http://192.168.0.1:9091/ui/` | `http://127.0.0.1:9091/ui/` |

<!-- bilingual:section -->

<!-- lang:zh -->

不想用了怎么还原？

- 临时关代理：adb -d shell 'su -c "/data/adb/box/scripts/box.iptables disable && /data/adb/box/scripts/box.service stop"'
- 卸载高级后台：adb -d uninstall com.minikano.f50_sms
- 彻底恢复纯原厂 B09：卸载 box_for_root 模块，用 spd_dump 把第一部分备份的本机原厂 trustos_a.bin 和 boot_a.bin 写回去即可。

<!-- lang:en -->

Changed your mind and want to revert?

- Temporarily stop the proxy: adb -d shell 'su -c "/data/adb/box/scripts/box.iptables disable && /data/adb/box/scripts/box.service stop"'
- Uninstall the advanced backend: adb -d uninstall com.minikano.f50_sms
- Fully back to pure stock B09: remove the box_for_root module, then use spd_dump to write back the trustos_a.bin and boot_a.bin that Part One backed up from your own device.

<!-- /bilingual:section -->

---

## 懒人彩蛋：不想自己敲命令？直接丢给 AI Agent 帮你跑 / Lazy bonus: don't feel like typing commands? Hand the whole thing to an AI agent

<!-- bilingual:section -->

<!-- lang:zh -->

其实我自己这次全程就是让终端 AI Agent 帮我跑完的——我只负责拔插了两次 USB 线和填了下订阅链接。(实名吐槽一句：某些太保守的模型如ChatGPT，让它帮刷个 Root 都不肯，建议用听话点的终端 Agent 😂)

<!-- lang:en -->

In fact I let a terminal AI agent run this entire process for me — all I did was unplug and replug the USB cable twice and fill in the subscription link. (A candid grumble: some overly conservative models, ChatGPT among them, refuse even to help flash Root — better use a more obedient terminal agent 😂)

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

> 🚀 终极懒人法（连 Prompt 都懒得复制）
> 直接下载本文的完整 Markdown 版本：[https://suversal.com/blog/ys9klvr0tf/export](https://suversal.com/blog/ys9klvr0tf/export)
> 把这个 .md 文件（或链接）直接喂给你的终端 AI Agent，告诉它「按这篇文档帮我完成第一/二/三部分」即可全自动执行。

<!-- lang:en -->

> 🚀 The ultimate lazy route (too lazy even to copy a prompt)
> Download this guide's complete Markdown version: [https://suversal.com/blog/ys9klvr0tf/export](https://suversal.com/blog/ys9klvr0tf/export)
> Feed the .md file (or the link) straight to your terminal AI agent and tell it “follow this document and complete part one/two/three for me” — it runs fully automatically.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

如果你想更精准地分步控制，也可以直接复制下面三份独立提示词，想做到哪一步就只发哪一份：

<!-- lang:en -->

If you want finer step-by-step control, just copy one of the three standalone prompts below — send only the one for the stage you want:

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

Prompt 1：仅刷入持久 Magisk Root（适合后面想直接去刷 OpenWrt 的朋友）

<!-- lang:en -->

Prompt 1: flash persistent Magisk Root only (handy if you want to go straight on to OpenWrt afterwards)

<!-- /bilingual:section -->

```text
帮我在 macOS 上给已通过 USB 连接的中兴 F50（MU300，固件 B09）刷入持久 Magisk Root（不装 OpenWrt，不用 TF 卡）。需要我拔插设备或确认写入前请先停下通知我。

安全红线：
1. 先用 ADB 只读核对：ro.product.device 必须是 MU300、ro.build.display.id 尾号为 B09，并记下当前活动槽位 ro.boot.slot_suffix（通常为 _a）。不是 MU300 立即停止；不要试 fastboot flashing unlock（展锐平台不支持）。
2. 任何写入前必须先用 spd_dump --wait 300 --verbose 1 --kickto 2 做底层原始分区全量备份（partition_list + r all reset，存 ~/mu300-backups/，权限 700，绝不上传）。
3. 严禁跑全量刷机脚本、严禁 e userdata、严禁动 NV/IMEI/persist/calinv/userdata，不要混跑 unlock-bl；正式写入前先列目标分区、文件大小、SHA256 和完整命令等我确认。

执行要点：
1. 工具获取：确认 Mac 有 adb、libusb、python3；git clone dikeckaan/zte-f50-toolkit 获取 mac-f50/bin/spd_dump-arm64（Intel Mac 运行 mac-f50/install-mac.sh 编译）；另下载该仓库 releasev1 压缩包（校验大小 1022678668 字节、SHA256: 33cfc91eb96f67f49d5b722aaf06c7ccb5ead534f38f896191a72e22c18c1af7）提取 bin/f50b09_t.bin 和 bin/magiskf50b09.img；下载 topjohnwu/Magisk 的 canary-28103 app-release.apk。
2. 底层备份：启动 spd_dump 监听后提醒我断电冷启动拔插（拔线等 5 秒再插紧，adb reboot 无效；如遇 LIBUSB_ERROR_NO_DEVICE 重试即可），核对 pgpt/prodnv/persist/trustos/boot 等备份完整。
3. 拼接并刷入：用本机备份的原厂 trustos（6 MiB）垫底，把 f50b09_t.bin（5,178,856 字节）覆盖在前缀拼成完整 6 MiB 镜像；经我确认后，仅向当前活动槽（如 trustos_a 和 boot_a）写入拼好的 TrustOS 和 magiskf50b09.img 并 reset。
4. 修复环境并验收：重启回到安卓后安装 Magisk Canary 28103 APK 并启动；F50 无实体屏，操作前务必发 KEYCODE_WAKEUP，用 screencap 截图 + input tap 点击「需要修复运行环境 → 确定」待自动重启；重启后先触发一次 su -c id（允许首次超时）让 Shell 进列表，再打开 Magisk「超级用户」页打开 [SharedUID] Shell 开关；最后 adb reboot 重启复测 su -c id 返回 uid=0(root)。
```

<!-- bilingual:section -->

<!-- lang:zh -->

Prompt 2：在已 Root 的 F50 上安装 UFI-TOOLS 高级后台

<!-- lang:en -->

Prompt 2: install the UFI-TOOLS advanced backend on a rooted F50

<!-- /bilingual:section -->

```text
我的中兴 F50（MU300）已经在 macOS 上连好 USB 且拿到了 Magisk Root（adb shell su -c id 为 uid=0）。请帮我安装 kanoqwq/UFI-TOOLS 最新 Release APK（包名 com.minikano.f50_sms）：
1. 下载最新 Release 的 UFI-TOOLS_WEB_*.apk，通过 adb install 安装并用 monkey 启动应用；
2. 用 su 授予 appops GET_USAGE_STATS、短信相关权限以及 dumpsys deviceidle 电池优化白名单；
3. 用 adb forward 把 2333（Web 后台）和 1146（TTYD 网页终端）转发到 Mac，用 HTTP GET（不要用 HEAD）验证 http://127.0.0.1:2333/ 返回 200 后告诉我访问地址和默认登录方式（UFI 口令默认 admin + 原厂后台密码）。
```

<!-- bilingual:section -->

<!-- lang:zh -->

Prompt 3：在已 Root 的 F50 上部署 Mihomo 热点透明代理

<!-- lang:en -->

Prompt 3: deploy the Mihomo hotspot transparent proxy on a rooted F50

<!-- /bilingual:section -->

```text
我的中兴 F50（MU300）已经连好 Mac 且具备 Magisk Root。请帮我部署基于 box_for_root + Mihomo + MetaCubeXD 的 Wi-Fi 热点透明代理（TPROXY 模式）：
1. 在 Mac 下载 taamarin/box_for_magisk 的 box_for_root 模块、MetaCubeX/mihomo 最新 android-arm64-v8 内核、MetaCubeX/metacubexd（compressed-dist.tgz）面板和 MetaCubeX/meta-rules-dat 的 country-lite.mmdb 并推送到 F50；
2. 用 su -c "magisk --install-module ..." 安装模块（F50 无音量键，安装脚本会每项自动 10 秒超时走默认，耐心等它自然跑完不要强杀），随后把内核放到 /data/adb/box/bin/xclash/mihomo 并软链到 /data/adb/box/bin/clash，面板解压到 /data/adb/box/clash/dashboard，GeoIP 放到 /data/adb/box/clash/Country.mmdb；
3. 三个 F50 关键适配：
   - 热点网桥是 br0，必须在 /data/adb/box/ap.list.cfg 中添加 allow br+；
   - 中兴原厂占用 9090，Mihomo 的 external-controller 必须改为 0.0.0.0:9091，tproxy-port 设为 9898、redir-port 设为 9797、mixed-port 设为 7890；
   - DNS 使用国内直连（223.5.5.5 / 119.29.29.29 / alidns / doh.pub）+ fake-ip，不要在 fallback 填 1.1.1.1/8.8.8.8 防止首次拉订阅超时死锁；
4. 生成包含 13 个常用 .mrs 二进制规则集（AI、YouTube/Netflix、Telegram/Twitter、Apple/Microsoft、CN 域名/IP、GFW、Private）的本地 config.yaml 模板留好订阅占位符，推送前用 mihomo -t 校验语法，启动 box.service 和 box.iptables 并转发 9091 端口到 Mac；验证 http://127.0.0.1:9091/ui/ 返回 200 且 iptables BOX_EXTERNAL 含 br+ TPROXY 规则后，通知我填订阅链接（切勿在日志中打印我的订阅 URL），帮我推送重启并做一次整机重启自启验收。
```

---

## 参考项目与工具链接 / Reference projects and tool links

<!-- bilingual:section -->

<!-- lang:zh -->

本文用到的所有开源仓库、发布包与参考资料整理如下，方便直接查验和下载：

<!-- lang:en -->

All the open-source repositories, release packages and references used in this guide are collected below for direct inspection and download:

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

一、Root 与底层刷机

- zte-f50-toolkit（Mac 原生 spd_dump 与 B09 工具包）：[github.com/dikeckaan/zte-f50-toolkit](https://github.com/dikeckaan/zte-f50-toolkit)
- zte-f50-toolkit releasev1（f50b09_t.bin 与 magiskf50b09.img）：[github.com/dikeckaan/zte-f50-toolkit/releases/tag/releasev1](https://github.com/dikeckaan/zte-f50-toolkit/releases/tag/releasev1)
- Magisk Canary 28103（与 B09 Magisk Boot 配套的管理 App）：[github.com/topjohnwu/Magisk/releases/tag/canary-28103](https://github.com/topjohnwu/Magisk/releases/tag/canary-28103)

<!-- lang:en -->

I. Root and low-level flashing

- zte-f50-toolkit (Mac-native spd_dump and B09 toolkit): [github.com/dikeckaan/zte-f50-toolkit](https://github.com/dikeckaan/zte-f50-toolkit)
- zte-f50-toolkit releasev1 (f50b09_t.bin and magiskf50b09.img): [github.com/dikeckaan/zte-f50-toolkit/releases/tag/releasev1](https://github.com/dikeckaan/zte-f50-toolkit/releases/tag/releasev1)
- Magisk Canary 28103 (the management app matching the B09 Magisk boot): [github.com/topjohnwu/Magisk/releases/tag/canary-28103](https://github.com/topjohnwu/Magisk/releases/tag/canary-28103)

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

二、高级后台

- UFI-TOOLS（中兴 F50 / U30 Air 多功能高级后台）：[github.com/kanoqwq/UFI-TOOLS](https://github.com/kanoqwq/UFI-TOOLS)

<!-- lang:en -->

II. Advanced backend

- UFI-TOOLS (multi-purpose advanced backend for the ZTE F50 / U30 Air): [github.com/kanoqwq/UFI-TOOLS](https://github.com/kanoqwq/UFI-TOOLS)

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

三、热点透明代理

- box_for_root / box_for_magisk（Android Root 透明代理 Magisk 模块）：[github.com/taamarin/box_for_magisk](https://github.com/taamarin/box_for_magisk)
- Mihomo（Clash.Meta）（代理内核）：[github.com/MetaCubeX/mihomo](https://github.com/MetaCubeX/mihomo)
- MetaCubeXD（网页控制面板）：[github.com/MetaCubeX/metacubexd](https://github.com/MetaCubeX/metacubexd)
- meta-rules-dat（country-lite.mmdb 与 .mrs 二进制分流规则集）：[github.com/MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat)

<!-- lang:en -->

III. Hotspot transparent proxy

- box_for_root / box_for_magisk (Android Root transparent-proxy Magisk module): [github.com/taamarin/box_for_magisk](https://github.com/taamarin/box_for_magisk)
- Mihomo (Clash.Meta) (proxy core): [github.com/MetaCubeX/mihomo](https://github.com/MetaCubeX/mihomo)
- MetaCubeXD (web dashboard): [github.com/MetaCubeX/metacubexd](https://github.com/MetaCubeX/metacubexd)
- meta-rules-dat (country-lite.mmdb and .mrs binary routing rule sets): [github.com/MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat)

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

四、延伸参考（下篇 OpenWrt 双系统）

- mu300-linux（中兴 F50 OpenWrt / Linux 双系统项目）：[github.com/dikeckaan/mu300-linux](https://github.com/dikeckaan/mu300-linux)
- mu300-linux 官方中文安装指南：[kaandikec.com/mu300-linux/zh/install/](https://kaandikec.com/mu300-linux/zh/install/)
- 米米的博客《中兴 F50 从 B16 降级 B09 并刷入 OpenWrt》（Apple Silicon Mac 实操参考）：[zhangshuqiao.org](https://zhangshuqiao.org/2026-11/%E4%B8%AD%E5%85%B4F50%E4%BB%8EB16%E9%99%8D%E7%BA%A7B09%E5%B9%B6%E5%88%B7%E5%85%A5OpenWrt/)

<!-- lang:en -->

IV. Further reading (the upcoming OpenWrt dual-boot piece)

- mu300-linux (ZTE F50 OpenWrt / Linux dual-boot project): [github.com/dikeckaan/mu300-linux](https://github.com/dikeckaan/mu300-linux)
- mu300-linux official Chinese install guide: [kaandikec.com/mu300-linux/zh/install/](https://kaandikec.com/mu300-linux/zh/install/)
- Mimi's blog post “ZTE F50: downgrading from B16 to B09 and flashing OpenWrt” (an Apple Silicon Mac hands-on reference): [zhangshuqiao.org](https://zhangshuqiao.org/2026-11/%E4%B8%AD%E5%85%B4F50%E4%BB%8EB16%E9%99%8D%E7%BA%A7B09%E5%B9%B6%E5%88%B7%E5%85%A5OpenWrt/)

<!-- /bilingual:section -->

---

## 写在最后 / Final words

<!-- bilingual:section -->

<!-- lang:zh -->

整套流程走下来，三个阶段的核心动作与最容易踩的坑总结如下：

<!-- lang:en -->

After running through the whole flow, here is a summary of the core moves and the easiest pitfalls in each of the three stages:

<!-- /bilingual:section -->

| 模块 / Module | 做了什么 / What it does | 最容易踩的坑 / Easiest pitfall |
| --- | --- | --- |
| **第一部分：刷 Root** / **Part 1: Flash Root** | `spd_dump` 全量备份 + 拼接 6 MiB TrustOS + Magisk Boot / `spd_dump` full backup + stitching a 6 MiB TrustOS + Magisk Boot | 不要试 Fastboot 解锁；拔插必须断电冷启动；无屏截图前先发 `KEYCODE_WAKEUP` / Don't try Fastboot unlock; the plug cycle must be a cold-boot power cut; send `KEYCODE_WAKEUP` before a screenless screenshot |
| **第二部分：高级后台** / **Part 2: Advanced backend** | 安装 UFI-TOOLS APK，开温度/信号监控与短信转发 / Install the UFI-TOOLS APK; enable temperature/signal monitoring and SMS forwarding | 登录要填 UFI 口令（默认 `admin`）+ 原厂密码；无电池机型关掉电源推送 / Login needs the UFI passcode (default `admin`) plus the stock backend password; on the battery-less model turn off power alerts |
| **第三部分：热点代理** / **Part 3: Hotspot proxy** | 部署 `box_for_root` + Mihomo + MetaCubeXD + 13 个 `.mrs` 规则集 / Deploy `box_for_root` + Mihomo + MetaCubeXD + 13 `.mrs` rule sets | `ap.list.cfg` 必须加 `allow br+`；面板改 `9091` 避开原厂 `9090`；DNS 别写死锁 `fallback` / `ap.list.cfg` must add `allow br+`; move the dashboard to `9091` to dodge ZTE's `9090`; don't hard-wire `fallback` in DNS |

<!-- bilingual:section -->

<!-- lang:zh -->

> 至此，这台巴掌大的中兴 F50 已经正式升级为一台不用插 SD 卡、不破坏原厂系统的口袋 5G 软路由：原厂 Wi-Fi 稳如老狗、内存和发热控制得很好，出门手机、电脑、iPad 连上就能直接科学上网。

<!-- lang:en -->

> With that, this palm-sized ZTE F50 is officially a pocket 5G soft router that needs no SD card and leaves the stock system intact: the stock Wi-Fi is rock solid, memory use and heat are well controlled, and on the go your phone, computer and iPad can just join it and go straight past the firewall.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

至于很多朋友同样关心的 OpenWrt 双系统（mu300-linux），等我 TF 卡到货再实测一遍，跑通之后单独整理第二篇保姆级教程，带大家深度对比体验！

<!-- lang:en -->

As for the OpenWrt dual-boot (mu300-linux) that many of you are just as curious about, I will test it for real once my TF card arrives, and if it works I will write a second step-by-step guide with a deep hands-on comparison!

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

最后也特别感谢 dikeckaan、kanoqwq、taamarin、MetaCubeX 等各位开源社区大佬的维护与分享 🙏 没有大家在前面铺路，也就没有今天这么好玩的 F50 生态。

<!-- lang:en -->

Finally, special thanks to the open-source maintainers dikeckaan, kanoqwq, taamarin, MetaCubeX and the rest for their upkeep and sharing 🙏 without you paving the road ahead, there would be no F50 ecosystem this fun today.

<!-- /bilingual:section -->
