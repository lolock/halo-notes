# 别再让网站裸奔了！零成本接入 Cloudflare，访问提速 40% / Stop Letting Your Website Run Naked: Connect Cloudflare for Free and Speed Up Access by 40%

- 原始链接：https://x.com/ohmykkkkk/status/2133737032337997970
- 作者：MyNameIsK（@ohmykkkkk）
- 发布时间：2026-12-18

---

![Cloudflare 接入教程封面：零成本接入 CDN 让网站提速 / Cover: connect your site to Cloudflare CDN at zero cost](/halo-notes/articles/assets/cf-speedup/cover.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

大家好，我是专职做服务器运维11年的K，目前负责管理公司和客户的近500台Linux服务器。

Cloudflare 的 [Hack The Box 公开案例](https://www.cloudflare.com/case-studies/hack-the-box/)报告，CDN 和边缘缓存让 Hack The Box 的缓存资源加载耗时平均缩短了 30%–45%。像图片这样的文件，CDN 可以在离访客较近的节点存一份副本。已有域名和网站，可以用 [Cloudflare Free](https://www.cloudflare.com/plans/free/) 做本文的 DNS、网页代理和基础缓存接入，原有域名和主机费用照常。自己的网站能少等多久？先测首页和一张图片，接好后用同样的方法再测。

<!-- lang:en -->

Hello everyone, I'm K, a full-time server operations engineer with 11 years of experience, currently managing nearly 500 Linux servers for my company and its clients.

Cloudflare's public [Hack The Box case study](https://www.cloudflare.com/case-studies/hack-the-box/) reports that CDN and edge caching cut the loading time of Hack The Box's cached resources by an average of 30%–45%. For files like images, a CDN can keep a copy on a node closer to your visitors. If you already have a domain and a website, you can use [Cloudflare Free](https://www.cloudflare.com/plans/free/) for everything this article covers — DNS, web proxying, and basic caching — while your existing domain and hosting costs stay exactly as they are. How much less waiting can your own site get? Measure your homepage and one image first, then measure again after the migration using the same method.

<!-- /bilingual:section -->

## 第 1 步：先测首页和一张图片 / Step 1: Measure the Homepage and One Image First

<!-- bilingual:section -->

<!-- lang:zh -->

用平时的方式打开根域名和 www，记下首页最终停留的网址。再选一个常用内页、一张固定图片，记下它们的完整地址。网站有登录或表单，就先走一遍。用了域名邮箱，也先用外部邮箱发一封进来，再回一封，把正常的结果记下来。

测速用同一台电脑、同一个网络；用了 VPN，也保持同一个出口。接入期间先不换服务器、不改页面，也别换测试用的图片。

在 macOS、Linux 或 WSL 终端里，把下面第一行换成自己的首页：

<!-- lang:en -->

Open your root domain and the www subdomain the way you normally would, and note the final URL where the homepage ends up. Then pick one frequently used inner page and one fixed image, and note their full addresses too. If the site has a login or forms, walk through them once. If you use domain email, send a message in from an external mailbox and reply to it, and record what normal behavior looks like.

Use the same computer and the same network for speed tests; if you use a VPN, keep the same exit node. During the migration, don't switch servers, don't modify pages, and don't change the test image either.

In a macOS, Linux, or WSL terminal, replace the first line below with your own homepage:

<!-- /bilingual:section -->

```bash
cf_url='https://www.example.com/'
for cf_round in 1 2 3 4 5 6; do
  printf '第 %s 次 ' "$cf_round"
  curl -sS --max-time 30 -o /dev/null \
    -w 'status=%{http_code} ttfb=%{time_starttransfer}s total=%{time_total}s bytes=%{size_download}\n' \
    "$cf_url"
done
```

<!-- bilingual:section -->

<!-- lang:zh -->

先看 status。一般要测返回 200 的正常页面和图片。若出现 301 或 302，先在浏览器确认跳转后的地址，再用最终网址测。首页记 ttfb，也就是从请求开始到收到第一个字节的时间，包含连接过程；图片记 total，也就是请求开始到完整下载的时间。两项都以秒为单位。记下 bytes，前后字节数如果变了，先确认测到的内容是不是同一份。

首页和图片各跑一轮：第一条单独记，后五条正常结果从小到大排，取中间那个数。遇到请求超时或收到错误页，先排查，再补齐五条正常结果。测完图片，也可用第 6 步的命令查一次缓存状态；没看到对应响应头就记「无」。

想知道首页主要内容有没有更早显示，再用 Chrome 打开首页。在检查 → Lighthouse 里选 Navigation，选定手机或桌面模式，只勾 Performance。连跑三次，留好报告和 LCP 中位数。LCP 看的是主要内容何时出现在屏幕上，跟下载一张图片是两项不同的成绩。[Lighthouse 操作](https://developer.chrome.com/docs/lighthouse/overview/) · [LCP](https://web.dev/articles/lcp)

<!-- lang:en -->

Look at the status first. You generally want to measure normal pages and images that return 200. If you see a 301 or 302, confirm the redirect target in a browser first, then measure using the final URL. For the homepage, record ttfb — the time from the start of the request until the first byte arrives, connection setup included; for the image, record total — the time from the start of the request until the download completes. Both are in seconds. Also note bytes: if the byte count changes between rounds, first confirm whether you're actually measuring the same content.

Run one round for the homepage and one for the image: record the first request separately, sort the five subsequent normal results from small to large, and take the middle value. If a request times out or returns an error page, troubleshoot first, then top up until you have five normal results. After measuring the image, you can also use the command in Step 6 to check the cache status once; if you don't see the corresponding response header, record "none".

If you want to know whether the homepage's main content appears earlier, open the homepage in Chrome. In Inspect → Lighthouse, choose Navigation, select mobile or desktop mode, and check only Performance. Run it three times and keep the reports and the median LCP. LCP measures when the main content appears on screen — a different score from downloading one image. [Lighthouse usage](https://developer.chrome.com/docs/lighthouse/overview/) · [LCP](https://web.dev/articles/lcp)

<!-- /bilingual:section -->
## 第 2 步：把域名加到 Cloudflare，核对 DNS / Step 2: Add Your Domain to Cloudflare and Verify DNS

<!-- bilingual:section -->

<!-- lang:zh -->

准备好域名注册商和 Cloudflare 的登录方式。本文走整域切换 DNS 的路线，适合已经能公开直连、用浏览器正常打开 HTTPS 的网站。先确认注册商允许改名称服务器，托管商也允许使用外部 DNS 和网页代理。下面的截图已脱敏，示例用 example.com，实际填你自己的值。

**先备份，再添加**

打开现在管理 DNS 的后台，导出记录，不能导出就抄下来。DNS 负责回答「这个域名该去哪里找」，所以搬家时别只抄首页。把根域名、www、在用的子域名、MX 邮件记录、服务验证记录一并留好。顺手记下旧名称服务器和 DNSSEC 状态。迁移期间先保留旧 DNS 服务和记录，部分访客还会用到旧缓存。

登录 [Cloudflare 控制台](https://dash.cloudflare.com/)，选中正确的账号，打开 Domains → Add domain → Connect an existing domain。已经加过的域名，直接从列表点进去。

<!-- lang:en -->

Have your login credentials for both the domain registrar and Cloudflare ready. This article follows the full-zone DNS migration route, which suits websites that are already publicly reachable and serve HTTPS normally in a browser. First confirm that your registrar allows changing nameservers, and that your hosting provider allows external DNS and web proxying. The screenshots below have been redacted; the examples use example.com — fill in your own values in practice.

**Back up first, then add**

Open the panel where you currently manage DNS and export the records; if export isn't possible, copy them down by hand. DNS answers the question "where should this domain be found", so when moving house, don't copy only the homepage. Keep the root domain, www, all subdomains in use, MX mail records, and service verification records. Also note the old nameservers and DNSSEC status while you're at it. During the migration, keep the old DNS service and records in place — some visitors will still be hitting old caches.

Log in to the [Cloudflare dashboard](https://dash.cloudflare.com/), select the correct account, and open Domains → Add domain → Connect an existing domain. For domains you've already added, just click into them from the list.

<!-- /bilingual:section -->

![在 Domains 页打开 Add domain，选择 Connect an existing domain / On the Domains page, open Add domain and choose Connect an existing domain](/halo-notes/articles/assets/cf-speedup/img1.jpg)

<center><i>在 Domains 页打开 Add domain，选择 Connect an existing domain。 / On the Domains page, open Add domain and choose Connect an existing domain.</i></center>

<!-- bilingual:section -->

<!-- lang:zh -->

在 Domain name 填根域名，比如 example.com。不带 https://、www 或路径。Import DNS records 可先留在 Automatic，让 Cloudflare 扫描现有记录。点 Continue，在接下来的套餐页选 Free，继续到 DNS 核对页面。下方 Free 图是已接入站点的套餐参考。域名过不了校验，先查有没有多填协议、路径或空格。

<!-- lang:en -->

In Domain name, enter the root domain, e.g. example.com — without https://, www, or any path. Import DNS records can stay on Automatic, letting Cloudflare scan your existing records. Click Continue, choose Free on the plan page that follows, and proceed to the DNS verification page. The Free image below is a plan reference from a site already onboarded. If the domain fails validation, first check whether you accidentally included a protocol, path, or stray spaces.

<!-- /bilingual:section -->

![Domain name 填根域名，记录导入保持 Automatic / Enter the root domain in Domain name and keep record import on Automatic](/halo-notes/articles/assets/cf-speedup/img2.jpg)

<center><i>Domain name 填根域名，记录导入保持 Automatic 后点 Continue。 / Enter the root domain in Domain name, keep record import on Automatic, then click Continue.</i></center>

![已接入域名的 Free 套餐参考，Current 表示正在使用 / Free plan reference for an onboarded domain; Current marks the plan in use](/halo-notes/articles/assets/cf-speedup/img3.jpg)

<center><i>已接入域名的 Free 套餐参考，Current 表示这个站正在用该套餐。 / Free plan reference for an onboarded domain; Current means this site is using that plan.</i></center>

<!-- bilingual:section -->

<!-- lang:zh -->

**一条条核对，缺的才补**

把扫描结果和旧清单放在一起，逐条核对 Type、Name、Content。MX 还要核对优先级。缺了点 Add record；已有但值不对，点 Edit。之后也能在 DNS → Records 找到同样的入口。列表图只用来找按钮，值和代理状态按自己的迁移计划核对。

<!-- lang:en -->

**Verify entry by entry, only add what's missing**

Put the scan results side by side with your old list and check Type, Name, and Content line by line. For MX records, also check the priority. If something is missing, click Add record; if it exists but the value is wrong, click Edit. You can find the same entry points later under DNS → Records. The list screenshots are only for locating buttons — verify values and proxy status against your own migration plan.

<!-- /bilingual:section -->

![DNS Records 列表；右上角新增，右侧编辑 / DNS Records list; add at top right, edit existing records from the right](/halo-notes/articles/assets/cf-speedup/img4.jpg)

<center><i>DNS Records 列表；右上角新增，已有记录从右侧编辑。 / The DNS Records list; use the top-right to add, and edit existing records from the right side.</i></center>

<!-- bilingual:section -->

<!-- lang:zh -->

- 主机商给的是 IPv4： Type 选 A。根域名的 Name 填 @；www 这条填 www。IPv4 address 填旧面板正在用的值，或主机商给你的公网 IPv4。用 IPv6 的站保留原有 AAAA 记录。

- 主机商给的是主机名： Type 选 CNAME。Name 填原来用的名称，比如 www。Target 填托管商给的完整主机名，不带协议或路径。

- 本次迁移的网页记录先设灰云： 把 Proxy status 选成 DNS only。换好名称服务器后，Cloudflare 先只回答 DNS 查询，网站继续走原有访问路径。没有特殊 TTL 要求可先选 Auto，核对后点 Save。

<!-- lang:en -->

- If your host gave you an IPv4: choose Type A. For the root domain, fill Name with @; for the www record, fill www. For IPv4 address, use the value currently in use in the old panel, or the public IPv4 your host gave you. Sites using IPv6 should keep their existing AAAA records.

- If your host gave you a hostname: choose Type CNAME. Fill Name with the name you were using before, e.g. www. Fill Target with the full hostname the hosting provider gave you, without any protocol or path.

- Set the web records in this migration to the gray cloud first: set Proxy status to DNS only. After you switch nameservers, Cloudflare initially only answers DNS queries, and the website keeps using its original access path. If you have no special TTL requirements, you can pick Auto; after verifying, click Save.

<!-- /bilingual:section -->

![A 记录表单：填名称和 IPv4 地址，先用 DNS only / The A record form: fill in the name and IPv4 address, start with DNS only](/halo-notes/articles/assets/cf-speedup/img5.jpg)

<center><i>A 记录表单：填名称和 IPv4 地址，先用 DNS only。 / The A record form: fill in the name and IPv4 address, and start with DNS only.</i></center>

![CNAME 表单：Target 填主机名，不填整段网址 / The CNAME form: fill Target with the hostname, not a full URL](/halo-notes/articles/assets/cf-speedup/img6.jpg)

<center><i>CNAME 表单：Target 填主机名，不填整段网址。 / The CNAME form: fill Target with the hostname, not the entire URL.</i></center>

![已有记录的编辑界面：灰云显示 DNS only / The edit screen of an existing record: the gray cloud shows DNS only](/halo-notes/articles/assets/cf-speedup/img7.jpg)

<center><i>已有记录的编辑界面：灰云显示 DNS only。 / The edit screen of an existing record: the gray cloud shows DNS only.</i></center>

<!-- bilingual:section -->

<!-- lang:zh -->

根域名和 www 是两个名称，各自按原配置搬。保存时报冲突，先找同名的 A、AAAA 或 CNAME，按旧配置处理，不要硬加一条。地址填不进去，检查有没有混入端口或整段网址。

邮件和验证记录也要搬全。 MX 决定邮件交给哪台服务器。如果 MX 指向自己域名下的邮件主机，那条主机记录也要迁过来，并保持 DNS only。SPF、DKIM、DMARC 和服务验证用的 TXT 或 CNAME，按服务商给的原值保留；用于验证的 CNAME 也保持灰云。

回列表确认在用记录、邮件优先级都对，准备走网页代理的记录仍是灰云。缺项补全后点 Continue 进入名称服务器指引；此时还没有在注册商换名称服务器。[添加域名](https://developers.cloudflare.com/fundamentals/manage-domains/add-site/) · [邮件记录](https://developers.cloudflare.com/dns/manage-dns-records/how-to/email-records/)

<!-- lang:en -->

The root domain and www are two separate names — migrate each according to its original configuration. If saving reports a conflict, first look for an A, AAAA, or CNAME record with the same name and handle it according to the old configuration; don't force in an extra record. If an address won't go in, check whether a port number or a full URL snuck in.

Mail and verification records need to be migrated completely too. MX determines which server mail is handed to. If your MX points to a mail host under your own domain, that host record also needs migrating, and it must stay DNS only. Keep the TXT or CNAME records used for SPF, DKIM, DMARC, and service verification at the exact values the service provider gave you; CNAMEs used for verification also stay gray-clouded.

Go back to the list and confirm that in-use records and mail priorities are correct, and that the records you plan to proxy are still gray clouds. Once any missing items are filled in, click Continue to enter the nameserver instructions — at this point you have NOT yet changed nameservers at your registrar. [Adding a domain](https://developers.cloudflare.com/fundamentals/manage-domains/add-site/) · [Email records](https://developers.cloudflare.com/dns/manage-dns-records/how-to/email-records/)

<!-- /bilingual:section -->

## 第 3 步：回域名注册商换名称服务器 / Step 3: Switch Nameservers at Your Domain Registrar

<!-- bilingual:section -->

<!-- lang:zh -->

名称服务器也叫 NS，它决定谁负责回答整个域名的 DNS 查询。复制 Cloudflare 接入页给你的两条值。已经进入域名后台，也可以到 DNS → Settings → Cloudflare Nameservers 找。

<!-- lang:en -->

Nameservers, or NS for short, determine who is responsible for answering DNS queries for the entire domain. Copy the two values the Cloudflare onboarding page gives you. If you're already inside the domain's dashboard, you can also find them under DNS → Settings → Cloudflare Nameservers.

<!-- /bilingual:section -->

![DNS Settings 中的 Cloudflare Nameservers 和下方 DNSSEC 入口 / Cloudflare Nameservers in DNS Settings, with the DNSSEC entry below](/halo-notes/articles/assets/cf-speedup/img8.jpg)

<center><i>DNS Settings 中的 Cloudflare Nameservers 和下方 DNSSEC 入口。 / Cloudflare Nameservers in DNS Settings, with the DNSSEC entry below.</i></center>

<!-- bilingual:section -->

<!-- lang:zh -->

如果旧服务开了 DNSSEC（DNS 签名校验），普通迁移先在注册商撤掉旧 DS，让旧 DNS 服务继续响应。确认旧 DS 已从上级 DNS 移除、缓存也已过期，再换 NS。需要全程保留签名的站走 [DNSSEC 专门迁移流程](https://developers.cloudflare.com/dns/dnssec/dnssec-active-migration/)。新 DNS 稳定后，再按 [Cloudflare 指引](https://developers.cloudflare.com/dns/dnssec/)启用 DNSSEC，并把 Cloudflare 生成的新 DS填到注册商。

去买域名的那个平台改 NS。以阿里云为例：

1. 到域名列表，搜自己的根域名，点这一行的管理。

2. 打开 DNS 管理 → DNS修改 → 修改DNS服务器。

3. 选修改为自定义DNS。把 Cloudflare 分给这个域名的两条主机名分别填进去，不混填旧 NS。按页面提示去掉首尾空格和结尾点号，点确定并完成验证。

<!-- lang:en -->

If the old service had DNSSEC (DNS signature validation) enabled, a normal migration first removes the old DS record at the registrar while letting the old DNS service keep responding. Only switch the NS after confirming the old DS has been removed from the parent DNS and caches have expired. Sites that need signatures preserved throughout should follow the [dedicated DNSSEC migration process](https://developers.cloudflare.com/dns/dnssec/dnssec-active-migration/). After the new DNS is stable, enable DNSSEC per the [Cloudflare guide](https://developers.cloudflare.com/dns/dnssec/), and fill the new DS record Cloudflare generates into your registrar.

Change the NS at the platform where you bought the domain. Using Alibaba Cloud as an example:

1. Go to the domain list, search for your root domain, and click Manage on that row.

2. Open DNS 管理 (DNS Management) → DNS修改 (Modify DNS) → 修改DNS服务器 (Modify DNS Servers).

3. Choose "modify to custom DNS". Fill in the two hostnames Cloudflare assigned to this domain, one per field, without mixing in the old NS. Following the page prompts, remove leading/trailing spaces and trailing dots, click Confirm, and complete the verification.

<!-- /bilingual:section -->

![阿里云域名列表：找到目标域名，点右侧管理 / Alibaba Cloud domain list: find the target domain and click Manage on the right](/halo-notes/articles/assets/cf-speedup/img9.jpg)

<center><i>阿里云域名列表：找到目标域名，点右侧管理。 / Alibaba Cloud domain list: find the target domain and click Manage on the right.</i></center>

![阿里云 DNS修改页：点修改DNS服务器 / Alibaba Cloud Modify DNS page: click Modify DNS Servers](/halo-notes/articles/assets/cf-speedup/img10.jpg)

<center><i>阿里云 DNS修改页：点修改DNS服务器。 / Alibaba Cloud Modify DNS page: click Modify DNS Servers.</i></center>

![阿里云自定义 DNS 表单：填两条名称服务器 / Alibaba Cloud custom DNS form: fill in both nameservers](/halo-notes/articles/assets/cf-speedup/img11.jpg)

<center><i>阿里云自定义 DNS 表单：填两条名称服务器，点底部确定。 / Alibaba Cloud custom DNS form: fill in both nameservers and click Confirm at the bottom.</i></center>

<!-- bilingual:section -->

<!-- lang:zh -->

其他注册商找「名称服务器」「DNS 服务器」或 Nameservers。改的是注册商的域名设置，不是在 Cloudflare 的记录页新增两条 NS。保存后，注册商应显示你填的那一对。回 Cloudflare 的 Domains，等状态变成 Active。刚改完仍是 Pending，先核对注册商有没有保存、两条 NS 有没有填错；原来开过 DNSSEC，再查旧 DS。各地旧缓存会逐步刷新。

<!-- lang:en -->

At other registrars, look for "名称服务器", "DNS 服务器", or Nameservers. What you're changing is the registrar's domain settings — not adding two NS records on Cloudflare's records page. After saving, the registrar should display the pair you entered. Back in Cloudflare's Domains, wait for the status to become Active. Right after the change it will still be Pending: first verify the registrar actually saved and that you didn't mistype either NS; if DNSSEC was previously enabled, also check the old DS. Old caches around the world will refresh gradually.

<!-- /bilingual:section -->

![Cloudflare Domains 列表：查看域名是否为 Active / Cloudflare Domains list: check whether the domain is Active](/halo-notes/articles/assets/cf-speedup/img12.jpg)

<center><i>Cloudflare Domains 列表：查看域名是否为 Active。 / Cloudflare Domains list: check whether the domain is Active.</i></center>

<!-- bilingual:section -->

<!-- lang:zh -->

先在灰云状态下打开根域名、www 中原来在用的入口，再看选好的内页；有域名邮箱就做一次外部收发。 有一项不对，先补记录，再继续开代理。需要确认实际解析结果，可以在 DNS 查询工具里查 NS 和 MX：NS 对照 Cloudflare 分配的值，有域名邮箱的站对照旧 MX。灰云 A 记录还可以查 A，比对原来的 IPv4。[完整 DNS 接入](https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/)

<!-- lang:en -->

While still in the gray-cloud state, open the root domain and the previously used entry points under www, then look at the inner page you picked; if you have domain email, do one external send-and-receive test. If even one item is wrong, fix the records first before continuing to enable proxying. To confirm actual resolution results, you can query NS and MX in a DNS lookup tool: compare NS against the values Cloudflare assigned, and compare MX against the old values if the site has domain email. For gray-cloud A records you can also query A and compare against the original IPv4. [Full DNS setup](https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/)

<!-- /bilingual:section -->
## 第 4 步：两端 HTTPS 都准备好，再开橙云 / Step 4: Get HTTPS Ready on Both Ends Before Enabling the Orange Cloud

<!-- bilingual:section -->

<!-- lang:zh -->

**先看证书**

进 SSL/TLS → Edge Certificates。找到覆盖你要开代理的域名的证书，确认显示 Active。这张证书是给访客看的。完整接入时，通用证书通常覆盖根域名和一级子域名；像 a.b.example.com 这样的更深子域名，要单独查覆盖范围。还在签发，就先保持灰云，检查域名是否已经激活。[通用证书说明](https://developers.cloudflare.com/ssl/edge-certificates/universal-ssl/enable-universal-ssl/)

<!-- lang:en -->

**Check the certificates first**

Go to SSL/TLS → Edge Certificates. Find the certificate covering the domain you want to proxy and confirm it shows Active. This certificate is what visitors see. In a full setup, the Universal certificate usually covers the root domain and first-level subdomains; deeper subdomains like a.b.example.com need their coverage checked separately. If it's still being issued, keep the gray cloud for now and check whether the domain has activated. [Universal certificate documentation](https://developers.cloudflare.com/ssl/edge-certificates/universal-ssl/enable-universal-ssl/)

<!-- /bilingual:section -->

![Edge Certificates：检查要代理的域名是否被 Active 证书覆盖 / Edge Certificates: check whether the domain to proxy is covered by an Active certificate](/halo-notes/articles/assets/cf-speedup/img13.jpg)

<center><i>Edge Certificates：检查要代理的域名是否被 Active 证书覆盖。 / Edge Certificates: check whether the domain to proxy is covered by an Active certificate.</i></center>

<!-- bilingual:section -->

<!-- lang:zh -->

再确认原服务器也能用 HTTPS：它要能在 443 端口提供 HTTPS，证书在有效期内、覆盖相应域名，并能被 Cloudflare 信任。本文从可公开直连的站跟做，先用浏览器打开灰云网址确认页面和证书。若源站用 [Cloudflare Origin CA](https://developers.cloudflare.com/ssl/origin-configuration/origin-ca/)，浏览器通常不会信任直连证书，要按该方案检查，不能用灰云直连判断它是否有效。

两个条件都满足后，到 SSL/TLS → Overview → Configure，选 Full (Strict)，点 Save。访客用 HTTPS 访问时，它让 Cloudflare 也用 HTTPS 连接源站，并验证源站证书。回 Overview，看到模式为 Full (Strict) 才算保存成功。这个设置会影响该域名下的代理入口；已有其他入口在代理的，先确认那些源站也能通过检查。[Full (strict) 条件](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/full-strict/)

<!-- lang:en -->

Then confirm the origin server can also serve HTTPS: it must provide HTTPS on port 443, with a certificate that's within its validity period, covers the relevant domains, and is trusted by Cloudflare. This article follows along with a publicly reachable site — first open the gray-cloud URLs in a browser to confirm the pages and certificate. If your origin uses [Cloudflare Origin CA](https://developers.cloudflare.com/ssl/origin-configuration/origin-ca/), browsers generally won't trust the direct-connection certificate, so you must verify it according to that scheme — you cannot judge its validity through a gray-cloud direct connection.

Once both conditions are met, go to SSL/TLS → Overview → Configure, select Full (Strict), and click Save. When visitors access your site over HTTPS, this makes Cloudflare also connect to the origin over HTTPS and validate the origin certificate. Back in Overview, only seeing the mode as Full (Strict) means the save succeeded. This setting affects the proxied entry points under the domain; if other entries are already proxied, first confirm those origins can also pass validation. [Full (strict) requirements](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/full-strict/)

<!-- /bilingual:section -->

![SSL/TLS Overview：点右上角 Configure，图中旧模式为 Full / SSL/TLS Overview: click Configure at top right; the old mode shown is Full](/halo-notes/articles/assets/cf-speedup/img14.jpg)

<center><i>SSL/TLS Overview：点右上角 Configure。图中旧模式为 Full。 / SSL/TLS Overview: click Configure at the top right. The old mode shown in the image is Full.</i></center>

![Full (Strict) 选项及 Save 按钮位置 / The Full (Strict) option and the location of the Save button](/halo-notes/articles/assets/cf-speedup/img15.jpg)

<center><i>Full (Strict) 选项及 Save 按钮位置；图中仍选着 Full。 / The Full (Strict) option and Save button location; Full is still selected in the image.</i></center>

<!-- bilingual:section -->

<!-- lang:zh -->

**先给一个准备好的网页主机名开代理**

回 DNS → Records，找一个两端证书都准备好的网页主机名，点 Edit。把 Proxy status 切到 Proxied，检查地址没变，再点 Save，回列表确认橙云。若同名下有多条 A 或 AAAA，只要一条开代理，同名的这类记录就一起走代理；CNAME 指向的站名已在代理时，也要一起核对访问路径。

<!-- lang:en -->

**Enable proxying for one prepared web hostname first**

Go back to DNS → Records, find a web hostname whose certificates are ready on both ends, and click Edit. Switch Proxy status to Proxied, check that the address hasn't changed, then click Save, and return to the list to confirm the orange cloud. If multiple A or AAAA records share the same name, enabling proxying on one means all records of that type with the same name get proxied together; when a CNAME's target hostname is already proxied, verify the access path together as well.

<!-- /bilingual:section -->

![从 DNS only 切到 Proxied；图中是点 Save 之前的开关示范 / Switching from DNS only to Proxied; the image shows the toggle before clicking Save](/halo-notes/articles/assets/cf-speedup/img16.jpg)

<center><i>从 DNS only 切到 Proxied；图中是点 Save 之前的开关示范。 / Switching from DNS only to Proxied; the image demonstrates the toggle before clicking Save.</i></center>

<!-- bilingual:section -->

<!-- lang:zh -->

先按第 5 步验这个主机名和跳转目标，通过后再处理其他网页入口。邮件主机、SSH 入口和托管商要求保留灰云的记录不跟着切。[代理状态](https://developers.cloudflare.com/dns/proxy-status/) · [支持的网页端口](https://developers.cloudflare.com/fundamentals/reference/network-ports/)

<!-- lang:en -->

First validate this hostname and its redirect targets following Step 5, and only handle other web entry points after it passes. Mail hosts, SSH entry points, and records your hosting provider requires to stay gray-clouded don't switch along. [Proxy status](https://developers.cloudflare.com/dns/proxy-status/) · [Supported web ports](https://developers.cloudflare.com/fundamentals/reference/network-ports/)

<!-- /bilingual:section -->

## 第 5 步：确认网站走了代理，邮箱也正常 / Step 5: Confirm the Site Is Proxied and Email Still Works

<!-- bilingual:section -->

<!-- lang:zh -->

- 看解析和响应。 查询刚切换的网页主机名。对原本用 A 记录的入口，开启代理后应查到 Cloudflare 的入口地址；刚切完看到旧地址，先核对主机名和记录状态，再等旧 DNS 缓存刷新。用 Chrome 打开网页，按检查 → Network，刷新后点主文档，去 Headers 的响应头找 cf-ray。

- 看页面和操作。 打开原来记下的首页和内页，检查 HTTPS、跳转地址、图片以及登录或表单。原来有 HTTP 跳 HTTPS 的入口，也确认它照常跳转。返回 200 还不够，显示的内容也要对。

- 再试一次邮箱。 用外部邮箱发进来，再回一封。收不到先对照 MX 的值、优先级及邮件主机是不是保持灰云；发出去被判为可疑，再按邮件服务商要求核对 SPF、DKIM 和 DMARC。

网页开橙云才报错，浏览器如果直接报证书错误，先查访客侧证书；如果看到 526，优先查原服务器证书的有效期、信任和域名覆盖范围。若原站允许直连，且浏览器信任它的证书，可以先把刚改的网页主机名恢复灰云，再查原因。同名 A 和 AAAA 一起核对。域名全线异常且短时间补不齐记录，才考虑恢复旧 NS。先确认旧 DNS 仍能正确回答；如果已经加过 Cloudflare 的 DS，按第 3 步相同的顺序先撤掉它、等缓存过期，再切回旧 NS。[CF-Ray](https://developers.cloudflare.com/fundamentals/reference/http-headers/#cf-ray) · [526 排查](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-526/)

<!-- lang:en -->

- Check resolution and responses. Query the web hostname you just switched. For entry points that originally used A records, after enabling proxying you should resolve to Cloudflare's entry addresses; if you still see the old address right after switching, first verify the hostname and record status, then wait for old DNS caches to refresh. Open the webpage in Chrome, go to Inspect → Network, refresh and click the main document, then look for cf-ray in the response Headers.

- Check pages and interactions. Open the homepage and inner pages you recorded earlier, and check HTTPS, redirect addresses, images, and login or forms. For entry points that originally redirected HTTP to HTTPS, confirm they still redirect normally. Returning 200 is not enough — the displayed content must also be correct.

- Test email once more. Send a message in from an external mailbox, then reply to it. If you can't receive mail, first compare the MX values, priorities, and whether the mail host stayed gray-clouded; if outgoing mail gets flagged as suspicious, verify SPF, DKIM, and DMARC as your email provider requires.

If errors appear only after enabling the orange cloud: if the browser directly reports a certificate error, check the visitor-side certificate first; if you see a 526, prioritize checking the origin server certificate's validity, trust chain, and domain coverage. If the origin allows direct connections and browsers trust its certificate, you can temporarily restore the just-changed web hostname to the gray cloud while investigating. Check same-named A and AAAA records together. Only if the entire domain misbehaves and records can't be fixed quickly should you consider restoring the old NS. First confirm the old DNS still answers correctly; if you've already added Cloudflare's DS record, follow the same sequence as Step 3 — remove it first, wait for caches to expire, then switch back to the old NS. [CF-Ray](https://developers.cloudflare.com/fundamentals/reference/http-headers/#cf-ray) · [Troubleshooting 526](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-526/)

<!-- /bilingual:section -->

## 第 6 步：用原来的网址再测一遍 / Step 6: Measure Again with the Original URLs

<!-- bilingual:section -->

<!-- lang:zh -->

等第 5 步验收通过，再用原设备和网络，对同一个最终首页和同一张图片各跑一轮。第一条单独记，后五条正常结果取中位数，和前测的同一栏比。Lighthouse 也按原设置跑三次，取 LCP 中位数。

用 Chrome 的 Network → 图片请求 → Headers 看图片的响应头，或者把下面的地址换成刚才测的图片地址：

<!-- lang:en -->

Once Step 5's checks pass, use the original device and network to run one more round each on the same final homepage and the same image. Record the first request separately, take the median of the five subsequent normal results, and compare it with the same column from the pre-migration measurements. Also run Lighthouse three times with the original settings and take the median LCP.

Use Chrome's Network → image request → Headers to inspect the image's response headers, or replace the address below with the image URL you just tested:

<!-- /bilingual:section -->

```bash
curl -sS --max-time 30 -o /dev/null -D - \
  'https://www.example.com/your-image.jpg' | grep -i 'cf-cache-status\|cf-ray\|cache-control'
```

<!-- bilingual:section -->

<!-- lang:zh -->

找 CF-Cache-Status。HIT 表示这次拿到了缓存副本；MISS 表示这次没从缓存命中，可以再请求看后续状态。第一条请求也可能已经是 HIT，按实际响应头记录。DYNAMIC 或 BYPASS 时，先核对资源类型、响应里的缓存设置和站点规则。首页 HTML 默认不缓存，看到图片命中后，仍然要单独看首页测速。[缓存状态](https://developers.cloudflare.com/cache/concepts/cache-responses/) · [默认缓存](https://developers.cloudflare.com/cache/concepts/default-cache-behavior/)

<!-- lang:en -->

Look for CF-Cache-Status. HIT means this request was served a cached copy; MISS means it didn't hit the cache this time, and you can request again to watch the subsequent status. The first request may already be a HIT — record whatever the actual response header says. When you see DYNAMIC or BYPASS, first check the resource type, the cache settings in the response, and your site rules. Homepage HTML is not cached by default, so even after seeing images hit the cache, you still need to look at homepage speed separately. [Cache responses](https://developers.cloudflare.com/cache/concepts/cache-responses/) · [Default cache behavior](https://developers.cloudflare.com/cache/concepts/default-cache-behavior/)

<!-- /bilingual:section -->

![Chrome 开发者工具查看图片响应头中的 CF-Cache-Status / Inspecting CF-Cache-Status in the image response headers in Chrome DevTools](/halo-notes/articles/assets/cf-speedup/img17.jpg)

<center><i>在 Chrome Network 面板查看图片响应头中的 CF-Cache-Status 等缓存状态。 / Inspecting cache status headers like CF-Cache-Status in the image response in Chrome's Network panel.</i></center>

<!-- bilingual:section -->

<!-- lang:zh -->

想算图片少等了多少，用 （接入前耗时 − 接入后耗时）÷ 接入前耗时 × 100%。图片和首页各看各的数字。如果图片快了、首页变化不大，先看首字节仍要等多久，再去 Chrome 看主要内容是不是被图片或脚本拖住。如果图片已命中但没变快，换访客实际使用的网络和地区再比一次。

最后留下你自己的网站成绩：同一张图少等了多久，首页主要内容有没有更早出现，网站和邮箱是不是还像接入前那样正常。

<!-- lang:en -->

To calculate how much less waiting the image takes, use (pre-migration time − post-migration time) ÷ pre-migration time × 100%. Look at the image's and the homepage's numbers separately. If the image got faster but the homepage barely changed, first check how long the first byte still takes, then use Chrome to see whether the main content is being held up by images or scripts. If the image is hitting cache but didn't get faster, compare once more from the networks and regions your visitors actually use.

Finally, record your own website's results: how much less waiting the same image takes, whether the homepage's main content appears earlier, and whether the website and email still work as they did before the migration.

<!-- /bilingual:section -->
