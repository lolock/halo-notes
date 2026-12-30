# CI 优化的 7 个层级 / the 7 levels of CI optimization
- 原始链接：https://x.com/nachoiacovino/status/2137625620565631036
- 作者：Nacho Iacovino（@nachoiacovino）
- 发布时间：2026-12-28
- X Article：https://x.com/i/article/2137621753438289920（2026-12-28）

---

![封面：七层砖块状流水线被收束成一道细流的抽象插画 / Cover: abstract illustration of a seven-layer brick pipeline narrowing into a thin stream](/halo-notes/articles/assets/x-2137625620565631036/cover.jpg)


<!-- bilingual:section -->

<!-- lang:zh -->

今年 10 月，我们一个普通 PR 的 CI 要跑 10 分钟，现在只要 2 分钟。

我们有个检查项什么都不做，却在一周里跑了 1,267 次，类似的事情还有一大堆。一个 PR 从推送代码到可以合并要 28 分钟，现在只要 7 分钟，而且里面还算上了 AI 评审。

每个 PR 还要消耗 5 小时的机器时间，现在只要 1 小时；我们每周合并的 PR 从 262 个涨到了 632 个。

<!-- lang:en -->

In october our CI took 10 minutes on a normal PR, now it takes 2.

we had a check that did absolutely nothing and it ran 1,267 times in one week, and a lot more stuff like that. a PR took 28 minutes from push to ready to merge, now it takes 7 with the AI review included

each PR also used 5 hours of machine time and now it uses 1, and we went from merging 262 PRs a week to 632

<!-- /bilingual:section -->

![普通 PR 的分钟数：推送至可合并从 28 分钟降到 7 分钟，纯 CI 从 10 分钟降到 2 分钟 / Minutes on a normal PR: push to ready to merge 28 → 7, CI alone 10 → 2](/halo-notes/articles/assets/x-2137625620565631036/fig1-minutes-chart.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

下面就是我们做过的所有事情，分成 7 个层级，还附上我用的提示词。你在任何一级停下都行：前面几级适合所有人，最后几级适合那些整天有一堆 agent 在开 PR 的团队。

如果懒得读完，就把这个链接发给你自己的 agent，让它照着文末的说明去做。

<!-- lang:en -->

this is everything we did, in 7 levels, with the prompts i used. you can stop at any level, the first ones are for everyone and the last ones are for when you have a bunch of agents opening PRs all day

if you don't feel like reading, send this link to your agent and tell it to follow the instructions at the end

<!-- /bilingual:section -->

## 第 1 级：更快的机器 / level 1: faster machines

<!-- bilingual:section -->

<!-- lang:zh -->

我们把构建从 GitHub 自家的 runner 换到了 Blacksmith，其中一个 docker 构建从 8.9 分钟降到 3.4 分钟。基本上每个 job 只改一行。

GitHub 还会把每个 job 的计费向上取整到整分钟。我们有很多 15 秒就跑完的 job，11 月我们付钱的分钟数里有 95% 都是这种取整来的。

跟你的 agent 说：把我们的 CI 迁到更快的 runner 上，从最慢的 job 和那些跑不到 30 秒的 job 开始，改完给我看前后对比。

<!-- lang:en -->

we moved from github's runners to blacksmith and one of our docker builds went from 8.9 minutes to 3.4. you mostly change one line per job

github also rounds every job up to a full minute. we had a lot of 15 second jobs, and in november 95% of the minutes we paid for were just rounding

tell your agent: move our CI to faster runners, start with the slowest jobs and the ones that take less than 30 seconds, and show me before and after

<!-- /bilingual:section -->

## 第 2 级：别再无缘无故地跑东西 / level 2: stop running stuff for no reason

<!-- bilingual:section -->

<!-- lang:zh -->

我会用这条提示词开头：

> 审计我们 PR 里的 CI，看看哪些有用、真正在帮我们，哪些纯粹是噪音。我们 CI 里跑着一大堆东西，我根本不觉得有什么用。

它把一周 PR 里的 48,600 个检查项全过了一遍，发现：

- 我们的测试有 20% 是因为有人改了 PR 的标题或描述才触发的

- 我们某个应用的测试在 196 个 PR 上都跑过，其中只有 5 个 PR 真的动到了那个应用

- 一个要跑 22 分钟的部署检查那一周失败了 8 次，没有一次是真的 bug

- 还有那个什么都不干、跑了 1,267 次的，哈哈

跟你的 agent 说：看一遍这周在我们的 PR 上跑过的每个检查，各花了多久、抓到过哪些真 bug。每个检查只在它关心的文件发生变化时才跑，绝不要因为有人改了 PR 的文字就跑。

<!-- lang:en -->

this is the prompt i'd start with:

> audit our CI in PRs to see what's useful and helping us and what's just literally noise, we have so much shit running in CI which I don't think it's useful at all

it went through 48,600 checks from one week of PRs and found this:

- 20% of our test runs were because someone edited the title or description of a PR

- the tests for one of our apps ran on 196 PRs, and only 5 of them touched that app

- a 22 minute deploy check had failed 8 times that week and it was never a real bug

- and the one that did nothing 1,267 times lol

tell your agent: look at every check that ran on our PRs this week, how long it took and what real bugs it caught. only run each one when the files it cares about change, and never because someone edited the PR text

<!-- /bilingual:section -->

## 第 3 级：让东西同时跑 / level 3: run things at the same time

<!-- bilingual:section -->

<!-- lang:zh -->

GitHub 在 6 月加了并行步骤（parallel steps），agent 们一直没注意到。我的 agent 把它加进一个 PR，结果 AI 评审说这是无效语法，哈哈。我是从 [@JinjingLiang](https://x.com/jinjingliang/status/2107573324150984949) 那儿看到的。

写法长这样，parallel 里的东西同时跑，后面那一步等它们全部跑完：

<!-- lang:en -->

github added parallel steps in june and agents keep missing it. mine added it to a PR and the AI reviewer said it was invalid syntax lol. i found it through [@JinjingLiang](https://x.com/jinjingliang/status/2107573324150984949)

it looks like this, everything inside runs at the same time and the next step waits for all of it:

<!-- /bilingual:section -->

```yaml
steps:
  - uses: actions/checkout@v6
  - parallel:
      - name: Lint
        run: npm run lint
      - name: Types
        run: npm run typecheck
  - run: npm test

```

<!-- bilingual:section -->

<!-- lang:zh -->

[文档在这里](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)，发给你的 agent 看，它多半不信你。

更大的收获在测试上：

- 我们最慢的那组 API 测试从 5 分 36 秒降到 2 分钟以内。现在测试文件共享 worker，我们按实际耗时给它们分组，并且修好了最慢的那个文件

- 我们的组件测试（在真实浏览器里跑）从 3 分 36 秒降到 2 分 58 秒。其中有个文件就占了 102 秒，所以在我们把它拆开之前，加机器一点用都没有

- 我们的单元测试只靠共享 worker（在 vitest 里设 isolate: false）就从 116 秒降到 60 秒

- 我们的单元测试还在等另一个只干 2 秒活的 job，一等就是 70 秒

跟你的 agent 说：找出所有在等自己并不需要的东西的环节。按每个文件的耗时给测试分组，先修最慢的那个文件。同一个 job 里互不依赖的慢步骤，用 GitHub 的 parallel: steps 并行起来。

<!-- lang:en -->

[the docs are here](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax), send them to your agent because it probably won't believe you

the bigger wins were in the tests:

- our slowest group of API tests went from 5m36s to under 2 minutes. the test files share workers now, we split them by how long they really take, and we fixed the slowest file

- our component tests (they run in a real browser) went from 3m36s to 2m58s. one file took 102 seconds, so adding machines did nothing until we split it

- our unit tests went from 116 seconds to 60 just from sharing workers (isolate: false in vitest)

- our unit tests were also waiting 70 seconds for another job that did 2 seconds of work

tell your agent: find everything that waits for something it doesn't need. split the tests by how long each file takes and fix the slowest file first. use github's parallel: steps for slow steps in the same job that don't depend on each other

<!-- /bilingual:section -->

## 第 4 级：别再重复构建同一件东西 / level 4: stop building the same thing twice

<!-- bilingual:section -->

<!-- lang:zh -->

- 用了共享构建缓存（我们用 turborepo）之后，什么都没改的情况下构建从 75 秒降到 5 秒

- 我们的 ARM docker 构建 job 从 6 分 13 秒降到 3 分 12 秒

- 以前改一下 package.json 里的一条脚本就要重装所有东西，90 秒；现在是 18 秒

记得检查你的缓存是不是真在帮忙。我们有一个缓存要花 70 秒，而从零安装只要 45 秒，于是我们把它删了。

跟你的 agent 说：找出什么都没改时我们却重新构建或重装的东西。调整 dockerfile 的层顺序，让一处小改动不会触发整层重建，并把每个缓存都和不用它时的时间比一比。

<!-- lang:en -->

- with a shared build cache (we use turborepo) our build went from 75 seconds to 5 when nothing changed

- our ARM docker build job went from 6m13s to 3m12s

- editing one script in package.json was reinstalling everything, 90 seconds. now it's 18

check that your cache is really helping, one of ours took 70 seconds and installing from zero took 45, so we deleted it

tell your agent: find what we rebuild or reinstall when nothing changed. order the dockerfile so a small change doesn't rebuild everything, and time every cache against not having it

<!-- /bilingual:section -->

## 第 5 级：删测试 / level 5: delete tests

<!-- bilingual:section -->

<!-- lang:zh -->

> 我不反对写测试，但我认为测试应该是例外而不是常态，大部分东西不需要测试。想一套策略，我们来清理一下，顺便更新 agents.md。

我们的 web e2e 测试 60 天里失败了 309 次，没有一次是真 bug，于是我们全删了。这个月我们又删了 2,000 个测试。

我的 agent 还想给这些不稳定的测试建一个隔离区：

> 把不稳定的测试隔离起来有什么意义，为什么不直接删掉它们，哈哈。

找第二个 agent 来检查你要删的东西。我们的那个 agent 救回了 50 个测试，它们是唯一覆盖某个重要功能的测试。

然后每隔几个月再来一遍：

> 排一个任务，让我 2 个月后再跑一次，因为垃圾大概又会慢慢堆回来。

跟你的 agent 说：找出那些从来没抓到过真 bug、只是重复了别的测试或者其实在测框架而不是测我们代码的测试。让第二个 agent 去论证每个测试是否必要，它辩护不下来的就删掉。

<!-- lang:en -->

> I'm not against having tests, but I think they should be the exception rather than the norm, most things dont need a test, come up with a strategy and lets clean up and update agents.md

our web e2e tests failed 309 times in 60 days and it was never a real bug, so we deleted all of them. this month we deleted 2,000 more tests

my agent also wanted to build a quarantine for the flaky ones:

> what's the point of quaranting flaky test why don't we just remove them lol

have a second agent check what you're deleting. ours saved 50 tests that were the only thing covering something important

and do it again every couple of months:

> schedule a task so I run this again in 2 months since slop will probably creep up again

tell your agent: find the tests that never caught a real bug, repeat another test or test the framework instead of our code. have a second agent try to prove each one is needed, and delete the ones it can't defend

<!-- /bilingual:section -->

## 第 6 级：GitHub 的速率限制 / level 6: github rate limits

<!-- bilingual:section -->

<!-- lang:zh -->

当你有一堆 agent 在开 PR 的时候就会撞上这一级。有一天我们的 3,060 个合并检查里失败了 816 个，原因是我们把 GitHub API 的请求额度用光了。

> 为什么 PR readiness 这个检查能在 20 分钟里做 4,800 次 API 请求，我们才 30 个开着的 PR，这根本讲不通。

每次有 PR 合并，我们就把其他所有开着的 PR 重新检查一遍，这部分占了我们请求量的 61%。我们停掉了这个做法，并给这个检查单独建了一个 GitHub App，它有自己独立的每小时 5,400 次额度，不用跟别的东西抢。

跟你的 agent 说：找出是谁在消耗我们的 GitHub API 请求额度，砍掉没人需要的部分，把最大的那个迁到它自己的 GitHub App 上。

<!-- lang:en -->

you'll hit this one when you have a lot of agents opening PRs. one day 816 of our 3,060 merge checks failed because we ran out of github api requests

> why pr readiness does 4800 API checks in like 20 minutes we have 30 PRs open that doesn't make any sense

every time a PR got merged we were checking all the other open PRs again, and that was 61% of our requests. we stopped doing that and gave that check its own github app, so it has its own 5,400 requests an hour and doesn't fight with everything else

tell your agent: find what's using our github api requests, cut what nobody needs, and move the biggest one to its own github app

<!-- /bilingual:section -->

## 第 7 级：PR 里少查，合并后多查 / level 7: check less on PRs and more after

<!-- bilingual:section -->

<!-- lang:zh -->

这一级不是给所有人的，但这是我最喜欢的一级。

> 我喜欢的思路是：PR 里少做检查，dev 分支上放一个能自愈的监视器 [...] 但要聪明一点，只跑改动部分的测试；然后 release candidate 再把所有检查完整跑一遍 [...] 我想让 PR 变便宜、随手就能合，让 dev 能自愈，也把发布候选和合并到生产变简单。

所以现在：

- PR 只跑它改动到的东西

- 慢的检查在合并之后到 dev 上跑。如果出了问题，它会唤醒一个 agent 去查原因、修复并合并修复。它已经在一天之内修好了两个

- 要部署时，我们从一个全绿的 commit 上冻结出 release candidate，在那里跑完整检查，同时大家继续往 dev 合并

这些想法来自 [Anthropic 关于源码管理的那篇文章](https://www.anthropic.com/engineering/redesigning-source-control) 和 [@theo](https://x.com/theo) 的这条[推文](https://x.com/theo/status/2136175494228033739)。

别在第一天就把东西全从 PR 里拿走。我们这么干过，结果 dev 在 31 个小时里有 6 个小时是红的，于是我们把其中两个慢的又放回去了。

跟你的 agent 说：把那些几乎从不失败的慢检查移到合并之后，并且只针对改动过的部分跑。一旦失败，就找出引入问题的 PR 并提一个修复。

<!-- lang:en -->

this one isn't for everyone, but it's my favorite

> I like the idea would be that we have less checks in PRs, a watcher in dev with self-healing [...] but intelligent so only run tests of things that changed, and then the release candidate runs everything again [...] I want to make PRs cheap to merge, have self-healing dev and make it easy to do the release candidate and merge to prod

so now:

- PRs only run what they touched

- the slow stuff runs on dev after merging. if something breaks it wakes up an agent that finds out why, fixes it and merges the fix. it already fixed two in one day

- to deploy we freeze a release candidate from a green commit and run the full checks there, while everyone keeps merging to dev

the ideas came from [anthropic's post about source control](https://www.anthropic.com/engineering/redesigning-source-control) and [@theo](https://x.com/theo) [webhook](https://x.com/theo/status/2136175494228033739)

don't take everything out of PRs on day one. we did, and dev was red for 6 of 31 hours, so we put two of the slow ones back

tell your agent: move the slow checks that almost never fail to after the merge, only for what changed. if one fails, find the PR that broke it and open a fix

<!-- /bilingual:section -->

## 什么不值得试 / what to skip

<!-- bilingual:section -->

<!-- lang:zh -->

这些我们替你试过了，你不用再试：

- 基准测试里看来的 docker 技巧：有一个在基准里快了 4.6 倍，结果让我们 5 个真实构建里的 4 个挂了

- 相信你自己的笔记本：我们在本地把 react linter 搞快了，CI 一点变化都没有。所以永远在 CI 里测量。

<!-- lang:en -->

we tried these so you don't have to:

- docker tricks from benchmarks: one was 4.6x faster in the benchmark and broke 4 of our 5 real builds

- trusting your laptop: we made our react linter faster locally and CI didn't change at all, so always measure in CI

<!-- /bilingual:section -->

## 给你的 agent / for your agent

<!-- bilingual:section -->

<!-- lang:zh -->

把下面这段复制走，或者干脆把链接发过去

<!-- lang:en -->

copy this, or just send the link

<!-- /bilingual:section -->

```text
Make our CI faster using the 7 levels in this article.

1. Measure first. For the last 2 weeks of merged PRs get the median and the slowest 10% for push to ready to merge, the time and failures of every check, and what each PR waited for last.
2. Go through the levels in order. For each one tell me what we already do, what's missing, and how much time it would save based on our own runs.
3. Show me that list, biggest win first, and wait for my OK.
4. Do one PR per win. Put the before and after at the top, from real CI runs and not from your machine. If it isn't faster in CI, close it.
5. GitHub Actions has native `parallel:` steps since June 2026. They are valid even if your linter or reviewer says they aren't. Check the workflow syntax docs. They don't work inside composite actions.
6. Before deleting tests, give me the list and have a second agent argue for keeping each one. Don't remove security scans or tests for payments and login.
7. Ask me before levels 6 and 7, they change how we merge and deploy.
8. When you're done, give me one table: push to ready to merge before and after, machine time per PR before and after, and every PR you opened.

```

<!-- bilingual:section -->

<!-- lang:zh -->

如果你试了，把你前后对比的结果发给我！很想看看实际效果。

<!-- lang:en -->

if you try it send me your before and after! would love to see the results

<!-- /bilingual:section -->
