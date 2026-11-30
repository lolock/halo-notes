# 用 Claude Code 交付的实战指南：PR 打开之后的工作 / A practical guide to shipping with Claude Code

- 原始链接：https://claude.dev/blog/the-work-after-you-open-a-pr/

- 作者：Addy Osmani

- 发布时间：2026-11-24

- X Article：https://x.com/i/article/2125456204969512961（2026-11-25 修订扩充版，含 14 张配图）

---
![图表展示了从开启PR到最终合并的流程，标出了CI失败、评审及冲突节点。 The diagram shows a PR timeline from opening to merge, highlighting CI failures, reviews, and conflicts.](/halo-notes/articles/assets/x-2125456204969512961/cover.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

我们刚刚发布了 [Claude Ship](https://claude.com/resources/articles/introducing-claude-ship)：它能评审你的 pull request、动手修改，并在团队策略允许的范围内批准。你也许已经有一套自定义技能或工作流来做这些事，但我们想提供另一种选择。这份指南按照我在 Claude Code 团队的经验，把这些流程走一遍。

<!-- lang:en -->

We just launched [Claude Ship](https://claude.com/resources/articles/introducing-claude-ship) which can review your pull requests, work on fixes and approve the ones your team's policy allows. You may have a custom skill or workflow for these steps, but we wanted to offer an alternative. This guide walks through them based on my experience on the Claude Code team.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

当你打开一个 pull request，通常还有一堆后续工作要做：

- CI 失败
- 评审回来了，带着六条意见
- main 合进来时制造了冲突

<!-- lang:en -->

When you open a pull request, there's usually a bunch of follow-up work to be done:

- CI fails
- A review comes back with six comments
- A main merge creates a conflict

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

这些都是极小的任务，但每一条都会把你从正在专注的工作上拽开。

在 Claude Code 团队，这类后续工作通常由 Agent 来完成。举例来说，它可以接手评审者发现的问题，这样当作者回来时，PR 已经被更新过一轮了。

以我的经验，这是一种更高效、也更有乐趣的编码方式。它把上下文切换降到最低，让我保持在心流状态。

<!-- lang:en -->

They're all tiny little tasks, but each one takes you off your focus work.

On our team an agent commonly does this follow-up work. For example, it can pick up an issue a reviewer found, so when the author gets back, the PR has already been updated once.

In my experience this is a more productive and enjoyable way to code. It minimizes context switching and keeps me in a flow state.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

我们之前[在这里](https://claude.dev/blog/solving-code-review-at-anthropic/)聊过 Claude Code 团队使用的代码评审流程，也[在这里](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)聊过支撑它的验证流程。

<!-- lang:en -->

We've talked about the process the Claude Code team uses for code review [here](https://claude.dev/blog/solving-code-review-at-anthropic/), and about the verification process underneath it [here](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/).

<!-- /bilingual:section -->

![展示了从审查、修复到合规审批直至就绪合并的 Claude Ship 工作流。 The Claude Ship workflow iteratively reviews code, pushes fixes, and approves pull requests for merging.](/halo-notes/articles/assets/x-2125456204969512961/fig1.png)

<!-- bilingual:section -->

<!-- lang:zh -->

Claude Ship 面向这样的开发者或技术负责人：团队在 GitHub 上协作，而你没有管理员权限。你现在就能自己动手，跑几条命令先试起来，把摸索出的经验写成仓库里的文件交给团队评审。只有当团队希望让 Agent 在团队的 PR 上自动做这些事时，才需要管理员介入。

流程的架构师仍然是你：你决定要构建什么、怎么构建，以及可合并的门槛在哪里。

<!-- lang:en -->

Claude Ship is for a developer or tech lead whose team works on GitHub and who doesn't have admin privileges. You can start on your own right now by running a few commands, and save what you learn to files in your repo for the team to review. Admins only need to get involved if your team wants agents doing this automatically on the team's PRs.

You're still the architect of the process, so you're defining what to build, how to build it, and what the bar for merging is.

<!-- /bilingual:section -->

![展示从执行命令、提交配置到启用Claude Ship智能体的PR工作流。 The diagram shows running commands, committing rule files, and enabling Claude Ship PR agents.](/halo-notes/articles/assets/x-2125456204969512961/fig2.jpg)

## PR 之后的流程 / The post-PR process

<!-- bilingual:section -->

<!-- lang:zh -->

打开 PR 之后，你要做三件事：发现问题、处理问题，最后判断这次改动能不能合并。

<!-- lang:en -->

After you've opened a PR, you want to find issues, address issues, and make a final decision on if the change can be merged.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

**Claude Ship 由三个 Agent 组成，专门处理这些工作：Code Review、PR Steward（beta）和 Claude Approvals（beta）。**

<!-- lang:en -->

**Claude Ship is three agents that tackle this work: Code Review, PR Steward (beta), and Claude Approvals (beta).**

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

Code Review 借助多个视角，对 pull request 与整个代码库做深度评审。它收集发现、对发现做对抗式验证、分类，然后把结果发布到 PR 上。

<!-- lang:en -->

Code Review does an in-depth review of pull requests against the codebase through multiple lenses. It collects findings, adversarially verifies them, categorizes them and posts them to a PR.

<!-- /bilingual:section -->

![Claude 代码审查机器人在拉取请求中指出重试机制的代码缺陷并提供修复建议。 Claude bot reviews a pull request diff and flags an issue with retry header parsing.](/halo-notes/articles/assets/x-2125456204969512961/fig3.png)

<!-- bilingual:section -->

<!-- lang:zh -->

PR Steward 的任务是让 PR 保持健康，但它的设计目标就是不批准、不合并 pull request。它会介入失败的 CI 检查、合并冲突，以及来自 Code Review、其他评审工具或团队成员的意见。每次推送之后，它都会评论说明改了什么、怎么撤回。

<!-- lang:en -->

PR Steward works to keep a PR green, but is designed not to approve or merge pull requests. It jumps in on failing CI checks, merge conflicts and review feedback from Code Review, other review tools, or team members. After every push, it comments with what it changed and how to undo it.

<!-- /bilingual:section -->

![展示 Claude 作为 PR 助手自动修复审查问题、提交代码并通过 CI 检查。 Claude Bot automatically resolves a code review finding in a pull request and passes CI checks.](/halo-notes/articles/assets/x-2125456204969512961/fig4.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

再往下，**Claude Approvals** 执行一套团队写成文件的审批策略。策略允许时，Claude 可以自行批准常规改动；某些场景下，它也可以要求更深的人工签署。它像一个更聪明的 CODEOWNERS 文件。团队可以让 Claude Approvals 在决策时参考多种信号，包括 Code Review 的发现，或自己写的分类器。

<!-- lang:en -->

From there, **Claude Approvals applies an** approval policy that the team writes as a file in the repository. Claude can approve routine changes on its own if the policy allows it, or can require deeper human sign-off for certain scenarios. It works like a smarter CODEOWNERS file. Teams can have Claude Approvals consider a variety of signals in its decision-making process, including Code Review findings or their own classifiers.

<!-- /bilingual:section -->

![用于定义代码审查规则与 Claude 自动审批策略的配置文件。 An approvals.yml configuration defining pull request review rules and Claude approval overrides.](/halo-notes/articles/assets/x-2125456204969512961/fig5.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

Code Review 已正式可用，另外两个还在 beta。`/ship` 是你在 Claude Code 里自己运行的命令，用来在自己的 pull request 上试用 Claude Ship。它随最新版本的 Claude Code 一起提供，即使管理员还没启用任何 Agent 也能用。

<!-- lang:en -->

Code Review is generally available, and the other two are in beta. /ship is a command you run yourself in Claude Code to try Claude Ship on your own pull requests. It comes with the latest version of Claude Code, and it works even before an admin has turned on any of the agents.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

今天你就能把前两步做成半自动。最后一步是决策，写在你的分支保护里（如果团队采用了策略文件，也写在策略文件里）。下面用 Claude Ship 的三个 Agent 拆解一下：

<!-- lang:en -->

You can partially automate the first two steps today. The last step is a decision that you set in your branch protections and (if your team adopts one) your policy file. Here is how it breaks down using the three agents that are part of Claude Ship:

<!-- /bilingual:section -->

![该图展示了不同PR阶段适用的Claude命令及其团队自动化代理。 A timeline mapping Claude commands and automated agents across different pull request stages.](/halo-notes/articles/assets/x-2125456204969512961/fig6.jpg)

![该表格展示了不同 PR 场景下适用的 Claude 命令及其运行环境。 A guide showing which Claude command to use for different PR tasks and where each runs.](/halo-notes/articles/assets/x-2125456204969512961/fig7.jpg)

## 在你自己的 PR 上 / On your own PRs

### 今天就上手：/code-review / Getting started today with /code-review

<!-- bilingual:section -->

<!-- lang:zh -->

如果你从这篇文章里只做一件事，那就是在推送分支之前先评审它。在这里抓到的 bug，不太会再以评审意见或失败检查的形式回来，把你从下一个任务上拽走。在 Claude Code 提示符下输入：

<!-- lang:en -->

If you only do one thing from this post, review your branch before you push it. Any bugs you catch at this point are less likely to come back later as review comments or failed checks that pull you off of your next task. At the Claude Code prompt, enter this command:

<!-- /bilingual:section -->

```text
/code-review
```

<!-- bilingual:section -->

<!-- lang:zh -->

它会检查你分支上的提交以及未提交的改动，寻找正确性 bug。有几个变体值得记住：

<!-- lang:en -->

It reviews the commits on your branch and your uncommitted changes for correctness bugs. A few variations to keep in mind:

<!-- /bilingual:section -->

```text
/code-review high 1234       # review PR 1234 at high effort
/code-review --fix           # apply the findings to your working tree
/code-review --comment 1234  # post the findings on the PR
/code-review ultra           # run a deeper review in the cloud
```

<!-- bilingual:section -->

<!-- lang:zh -->

努力程度从 low 到 max。选 low 时只会返回评审最有把握的那几个发现，往上调会给更宽的一组（包括它不那么确定的）。这条命令会记住你上次的档位，风险情况变了就重新设一个。

<!-- lang:en -->

The effort range goes from low to max, with low returning only the findings the review is most sure about and higher levels giving you a broader set (including some it's less sure about). The command remembers your last effort, so enter a new one if the risk level changes.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

有几点需要注意：

- `ultra` 档位要格外小心：它在云端运行、需要在 claude.ai 登录，而且可能与你的套餐分开计费。试用前先读一遍 [ultrareview 文档](https://code.claude.com/docs/en/ultrareview)。
- 后台评审期间由 `--fix` 做出的改动，可能不会被 `/rewind` 捕获。想留一条轻松的回退路径，就先提交。
- 本地的 `/code-review` 会读你的 `CLAUDE.md`，但不读 `REVIEW.md`。这一点后面很重要。

<!-- lang:en -->

A few caveats:

- You will want to take extra care when using the ultra setting, which runs in the cloud, needs a login at claude.ai, and can be billed separately from your plan. Read the [ultrareview docs](https://code.claude.com/docs/en/ultrareview) before trying it.
- Edits made by --fix during a background review may not be caught by /rewind. Commit first if you want an easy way back.
- Local /code-review reads your CLAUDE.md files, but not REVIEW.md. This matters later.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

第一件该做的事，是跑几次 `/code-review`，摸清它能抓到什么、又在哪些地方判断错。后面你会用上这些观察。

<!-- lang:en -->

The first thing you should do is run /code-review a few times to understand what it catches and where it gets things wrong. You'll use this later.

<!-- /bilingual:section -->

### 下一个 PR 就用 /ship / Run /ship for your next PR

<!-- bilingual:section -->

<!-- lang:zh -->

准备好之后，输入：

<!-- lang:en -->

Once you're ready, type:

<!-- /bilingual:section -->

```text
/ship
```

<!-- bilingual:section -->

<!-- lang:zh -->

如果你的分支还没有对应的 PR，`/ship` 会：

1. 提交你尚未提交的改动。它会像跑了 `git add -A` 一样，因此会遵守你的 `.gitignore`；必要时新建分支，并用当前会话写提交信息。提交前它会通知你，你可以按 Esc 中止。
2. 以你的身份推送并创建 PR。
3. 用 `/code-review` 做一次代码评审，除非这次提交已经被 Code Review 评审过。如果评审报出了问题，它会替你修掉判断为有效的那些。
4. 最多照看这个 PR 七天，处理失败的检查、冲突和评审意见；PR 被合并或关闭时就退出。

<!-- lang:en -->

If you don't have a PR for your branch yet, /ship will:

1. Commit your pending changes. It behaves as if you had run git add -A, so it will respect your .gitignore. It will create a branch if necessary, and it will use your session to write the commit message. You will be notified of this before the commit, and can abort by hitting Esc.
2. Push and create the PR as you.
3. Perform a code review using /code-review, unless the commit has already been reviewed by Code Review. If the code review reports any issues, it will fix the ones it judges as valid for you.
4. Watch the PR for up to seven days. It will work on failing checks, conflicts, and review comments, and will exit if the PR is merged or closed.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

第一步会让 `git add -A` 一样把未提交的改动一起提交，有时候会让人措手不及，所以运行 `/ship` 之前务必先跑 `git status`。

这条命令不会提交那些文件名看起来像凭证的文件，也不会提交设定规则的文件，比如 `CLAUDE.md`、`REVIEW.md`，以及 `.claude/` 或 `.github/` 目录下的任何文件。这些提交需要你事先手工完成。

另外，如果你在公开仓库里工作，这条命令不会替你提交任何改动。你需要先手工提交所有未提交的改动才能继续；而且如果 PR 已经存在，它不会包含你尚未提交的改动。

<!-- lang:en -->

The first step, where /ship commits your pending changes as if you had run git add -A, sometimes catches people by surprise, so be sure to run git status before running /ship.

The command will not commit changes that touch files with names that look like secrets, or files that set rules, like CLAUDE.md, REVIEW.md, or anything in the .claude/ or .github/ directories. You will need to make these commits manually beforehand.

Also, if you are working in a public repository, the command will not commit any changes for you. You will need to commit any pending changes manually before you can proceed, and if the PR already exists, it won't include your pending changes.

<!-- /bilingual:section -->

### 可选：指定 effort 档位、PR 或 bot / Optional: specifying effort level, PR, or bot

```text
/ship high            # run at high effort
/ship 41              # work on pull request #41
/ship +my-lint-bot    # also read comments from my-lint-bot
/ship stop            # end the watch
```

<!-- bilingual:section -->

<!-- lang:zh -->

默认情况下，这条命令会读取你自己、拥有写权限的人，以及 Claude GitHub App 的评论。你可以用 `+名字` 的形式指定额外的 bot。如果那个 bot 发表了评论，它会被当作一条针对代码的断言来核对。

<!-- lang:en -->

The command will by default read comments by you, people with write access, and the Claude GitHub App. You can specify additional bots in the form +name. If that bot comments, it will be treated as an assertion to check against the code.

<!-- /bilingual:section -->

![展示了使用 /ship 命令自动化创建、修复与管理 PR 的六步工作流程。 A six-step workflow showing the /ship command committing, testing, and managing a pull request.](/halo-notes/articles/assets/x-2125456204969512961/fig8.jpg)

### 让 Claude 盯着 PR / Letting Claude watch the PR

<!-- bilingual:section -->

<!-- lang:zh -->

Claude 以你的身份、在你的机器上照看 PR，并消耗你的额度。合上笔记本它就会停下，所以要保持会话开着、机器不休眠。你还需要登录 GitHub CLI（先运行 `gh auth login`），而且它只会照看你打开的 PR。

除了 [auto 模式](https://code.claude.com/docs/en/permission-modes)，[watch](https://code.claude.com/docs/en/ship-command#what-claude-does-during-a-watch) 在每个提示处都会停下，等你回应。它在 bypass-permissions 模式下不会照看。注意在 Windows 上，`/ship` 会打开 PR 并评审，但 watch 不会启动。

请确保 watch 有自己独占的检出目录。你需要让该分支保持检出状态。如果你打算马上开始下一个任务，那就为其中一个使用独立的 worktree。

如果 watch 启动失败，Claude 会解释原因，但仍会评审 PR。例如，如果你的仓库 `.claude/settings.json` 里对 Bash 设了 PreToolUse 或 PermissionRequest 钩子，就无法运行 watch。

另外，watch 会在你离开时消耗模型轮次，因此会计入你的套餐用量或 API 账单。第一次使用时，最好待在机器旁边，确认用量在你的预期之内。

<!-- lang:en -->

Claude watches the PR as you, on your machine, and uses your quota. Closing your laptop stops it, so keep the session open and the machine awake. You'll also need to be logged in to the GitHub CLI (run gh auth login first), and it only watches a PR that you opened.

For anything other than [auto mode](https://code.claude.com/docs/en/permission-modes), [the watch](https://code.claude.com/docs/en/ship-command#what-claude-does-during-a-watch) stops at every prompt and requires your response. It won't watch in bypass-permissions mode. Note that on Windows, /ship opens the PR and reviews, but the watch doesn't start.

Ensure that the watch has its own checkout. You need to leave the branch checked out. If you're just going to jump straight into your next task, then make sure to use a separate worktree for one of them.

If the watch fails to start, Claude will explain why but still review the PR. For example, you can't run a watch if you have a PreToolUse or PermissionRequest hook on Bash in the .claude/settings.json of your repo.

Additionally, the watch uses up model turns while you're away, so it counts against your plan usage or API bill. The first time you use it, it's a good idea to be near your machine to make sure usage is within your expectations.

<!-- /bilingual:section -->

### 只在你能信任的仓库上运行 watch / Only run the watch on repos you trust

<!-- bilingual:section -->

<!-- lang:zh -->

必要时 watch 会把基分支合并进你的分支，然后运行像测试这样的命令。换句话说，任何有权向基分支合入改动的人，也就有权在 watch 期间于你的机器上运行命令。只在这样的仓库里本地运行 watch：你能信任所有可以向基分支合入改动的人。

我们告诉 Claude 永远不要合并 PR，Claude Code 也会限制它在无人值守轮次里能运行的 `gh` 和 `git` 命令，防止直接合并或强推。watch 自己的提交同样不会包含那些设定规则的文件：`.github/`、CODEOWNERS、`CLAUDE.md`、`.claude/`、git hooks 等等。

但这并不能防住所有途径。比如测试脚本也是用你的凭证运行的；如果你在一个轮次中开口发消息，该轮次的限制就会被解除。此外，如果启用了 auto-merge，watch 的一个修复有可能正好成为 GitHub 允许合并的原因。

更进一步说，watch 期间 Claude 做的提交和推送不受你仓库里 git hooks 的影响，所以要确保必要的检查已经加到 CI 和分支规则里。

关于 watch 的完整条款，首次使用前请在产品里运行 `/ship terms`。

<!-- lang:en -->

The watch will merge the base branch into yours when necessary and then run commands like your tests. In other words, anyone who has the ability to land changes on the base branch has the ability to run commands on your machine during the watch. **Only run the watch locally on a repo where you trust everyone who can land changes on the base branch.**

Claude is told never to merge the PR, and Claude Code also constrains the gh and git commands it can run during an unattended turn, preventing direct merging or force-pushing. The watch's own commits also leave out the files that set the rules: .github/, CODEOWNERS, CLAUDE.md, .claude/, git hooks, etc.

However, this doesn't protect against all vectors. For example, the test script also runs under your credentials, and if you type a message during a turn, that will allow the constraints to be lifted for that turn. Additionally, if auto-merge is enabled, a fix from the watch could end up being what allows GitHub to merge.

Furthermore, the commits and pushes made by Claude during the watch are not affected by git hooks in your repo, so make sure any checks that need to be present are added to CI and branch rules.

For the full terms of the watch, run /ship terms in the product before your first time using it.

<!-- /bilingual:section -->

### 用 /steward 处理已有的 PR / /steward for existing PRs

<!-- bilingual:section -->

<!-- lang:zh -->

很多 PR 并不需要再来一次评审，而是需要有人一路盯到合并。如果你有这样的 PR，检出对应分支并运行：

<!-- lang:en -->

Many PRs don't need another review, but need someone to see them through to merge. If you have such a PR, check out the branch and run:

<!-- /bilingual:section -->

```text
/steward 41
```

<!-- bilingual:section -->

<!-- lang:zh -->

它只运行 `/ship` 里的 watch 组件。它会照看你打开的 PR，做修复失败检查、解决冲突、处理评论之类的事，但不会先做一次评审。

如果你不指定 PR 编号，它就会照看当前分支对应的 PR。它同样接受 `+名字` 形式的 bot，前面提到的注意事项一样适用。

不过，如果一个 PR 已经被标记为 Steward，它就不会运行本地 watch；如果它无法运行 watch，`/steward` 什么也不会做。

想停止 watch，可以用 `/steward stop` 或 `/ship stop`。由于一个会话同一时间只能跑一个 watch，启动新的会终止前一个。

不要把 `/steward` 和 PR Steward 搞混。后者是一项团队服务，由管理员启用后以 claude[bot] 的身份运行；而 `/steward` 命令是以你的身份、在你的会话里运行的。

检查标红的 PR 是个不错的起点，卡在冲突循环里的 PR 也是好候选。反过来，正处在设计争论中的 PR 就不适合，因为那场争论得由你来定。

<!-- lang:en -->

It will run just the watch component of /ship. It will watch the PR you opened and work on things like failing checks, conflicts, and comments, without reviewing it first.

If you don't specify a PR number, it will watch the PR for the current branch. It will take the same +name bots, and the same caveats as before apply.

However, if a PR is already labeled Steward, it will not run the local watch. And if it is unable to run a watch, /steward will not do anything.

If you want to stop the watch, you can use either /steward stop or /ship stop. Since a session can only run one watch at a time, starting a new one will terminate the previous one.

Don't confuse /steward with PR Steward, which is a team service that runs as claude[bot] after being enabled by an admin. The /steward command runs as you, in your session.

A PR that has red checks is a good place to start. A PR that gets stuck in a conflict loop is also a good candidate. On the flip side, a PR that's in the middle of a design debate is a bad one because that's your debate to settle.

<!-- /bilingual:section -->

### Claude 会把更大的决定交还给你 / Claude escalates bigger calls to you

<!-- bilingual:section -->

<!-- lang:zh -->

作为 watch 的一部分，Claude 被要求只做小改动，把更大的改动上呈给人类。比如：

- 要求重新设计某个东西，比如一个新 API，或更大的范围
- 它没能解决的安全问题

<!-- lang:en -->

As part of the watch, Claude is told to make small changes and elevate the bigger ones. Things like:

- A request to redesign something, like a new API or a bigger scope
- A security issue it wasn't able to resolve

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

它针对同一个问题最多推送 3 次，然后报告尝试过的方案。

这大致对应我们在验证那篇博文里的说法：如果我们反复运行同一个检查，三轮之后仍然失败，那很可能是思路不对。

这时，它会把问题上呈给代码的作者。

<!-- lang:en -->

It also pushes at most 3 times for a given issue, and then reports the attempted solutions.

That's roughly equivalent to our claim in the [verification blog post](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/): if we keep running the same check and it keeps failing after three rounds, then the approach is probably wrong.

At this point, it escalates to the author of the code.

<!-- /bilingual:section -->

![该图对比了不同PR命令在发现与解决代码问题上的覆盖范围。 The diagram compares how different PR commands cover finding and working through code problems.](/halo-notes/articles/assets/x-2125456204969512961/fig9.jpg)

## 在你的仓库里 / In your repo

<!-- bilingual:section -->

<!-- lang:zh -->

手上过几个 PR 之后，你会开始发现一些模式。比如：

- 同一位评审者反复说的同一条意见
- 需要 Claude 自己摸索的启动说明
- 一个时灵时不灵的检查

<!-- lang:en -->

As you get a few PRs under your belt, you'll start to notice patterns. For instance:

- The same comment from the same reviewer
- A setup instruction that Claude has to figure out
- A flaky check

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

你可以把这些写下来留给团队，具体写进哪个文件，取决于哪个工具需要读它：

<!-- lang:en -->

You can start to write these down for your team, in one of a few files, depending on which tool needs to read it:

<!-- /bilingual:section -->

![该表格展示了不同工作流规则应存放的配置文件及对应的 Claude 工具。 A table showing where to store workflow conventions and which Claude tools read them.](/halo-notes/articles/assets/x-2125456204969512961/fig10.jpg)

![图表展示了常见工作流反馈所对应的配置文件、读取对象及规则示例。 This diagram maps common workflow feedback to appropriate configuration files, readers, and example rules.](/halo-notes/articles/assets/x-2125456204969512961/fig11.jpg)

### 重复的意见变成评审规则 / Repeat comments become review rules

<!-- bilingual:section -->

<!-- lang:zh -->

假设同一位同事两次要求你确认新查询里带上了租户检查。如果你用的是本地评审，可以把它写进 `CLAUDE.md`，因为 `/ship` 是通过 `/code-review` 来评审的。如果你的仓库启用了 Code Review，可以把只与评审有关的规则写进根目录的 `REVIEW.md`：

<!-- lang:en -->

Let's say you get asked by a peer twice to make sure a new query contains a tenant check. If you use local review, you can write this down in CLAUDE.md, since /ship uses /code-review to review. And if you have Code Review on your repository, the review-only rules can go in the root REVIEW.md:

<!-- /bilingual:section -->

```text
# Review instructions

## What Important means here

Wrong results, leaked data or anything that blocks a rollback.
Style and naming are Nit at most.

## Always check
- Database queries are scoped to the caller's tenant.
- New API routes have an integration test.

## Keep it quiet
- Report at most five Nits.
- Skip generated files and lockfiles.
- Behavior claims need a file and line.
```

<!-- bilingual:section -->

<!-- lang:zh -->

Code Review 不会读取正在被评审的那个 PR 里的 `REVIEW.md`。而且只有在默认分支受保护时，它才会遵循一部分指令，比如排除路径、限制 nit 的数量。

并不是每条评论都值得上升为规则。在我们团队，原则是一个模式至少在 2 个 PR 上重复出现，才会被考虑写成规则；然后由一个人批准引入这条规则的那个 PR。这是个值得采用的标尺。同样，该删的规则也要及时删掉。

<!-- lang:en -->

Code Review won't read the REVIEW.md file from the PR being reviewed. It will also only respect some instructions, like excluding paths and limiting nits, when the default branch is protected.

Not every comment should be elevated. On our team, we have a principle that a pattern has to be repeated on at least 2 PRs to be considered for a rule. A person then approves the PR that adds the rule. That's a good bar to adopt. You should also be deleting rules as needed.

<!-- /bilingual:section -->

### 重复的启动步骤变成验证技能 / Repeat setup becomes verify skills

<!-- bilingual:section -->

<!-- lang:zh -->

如果你发现自己总在告诉 Claude 怎么启动应用、怎么导航到某些页面，那就干脆写下来。新建 `.claude/skills/verify/SKILL.md`，可以放在根目录，也可以放在对应代码的目录里。

<!-- lang:en -->

If you find yourself constantly telling Claude how to boot up the app and navigate to specific pages, you should just write it down. Create .claude/skills/verify/SKILL.md. This can be in the root or in the directory of the code.

<!-- /bilingual:section -->

```text
---
name: verify
description: Run the web app and exercise a change end to end. Use before committing.
---
```

<!-- bilingual:section -->

<!-- lang:zh -->

1. 用 `npm run dev:stack` 启动整套服务。

2. 等 3000 端口的 `/healthz` 返回 200。

3. 用预置的测试账号登录。

4. 在浏览器里把改动的流程走一遍，截个图。

5. 汇报你跑了哪些步骤、看到了什么。没有这些，不要报成功。

<!-- lang:en -->

1. Start the stack with npm run dev:stack.

2. Wait for /healthz on port 3000 to return 200.

3. Sign in with the seeded test account.

4. Exercise the changed flow in the browser and take a screenshot.

5. Report the steps you ran and what you saw. Don't report success without them.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

记得把里面的命令改成你自己的。

让 Claude 跑几次，把时灵时不灵的地方修掉。人们会忽略自己不相信的验证。

<!-- lang:en -->

Be sure to customize the commands.

Have Claude run it a few times, and fix any flaky behaviors. People ignore verification they don't trust.

<!-- /bilingual:section -->

### 重复的 PR 维护变成 steward 规则 / Repeat PR maintenance becomes steward rules

<!-- bilingual:section -->

<!-- lang:zh -->

这一条很容易被忽略。本地 watch 从你的工作目录读 `.claude/skills/steward/SKILL.md`，而在 Anthropic 云上运行的 PR Steward 读的是默认分支上的那一份。举个例子：

<!-- lang:en -->

This one can be easy to miss. The local watch reads the .claude/skills/steward/SKILL.md file from your working directory, whereas PR Steward, which runs in Anthropic's cloud, reads it from the default branch. Here's an example:

<!-- /bilingual:section -->

```text
---
name: steward
description: House rules for looking after PRs in this repository
user-invocable: false
disable-model-invocation: true
---
```

<!-- bilingual:section -->

<!-- lang:zh -->

- 用 `npm install` 重新生成 lockfile，不要手动编辑。

- `e2e-nightly` 时灵时不灵，先重跑一次再去找原因。

- 推送修复之前先跑 `npm test` 和 `npm run lint`。

- API 设计上的意见留给作者。

<!-- lang:en -->

- Regenerate the lockfile with npm install; don't edit it by hand.

- `e2e-nightly` is flaky. Re-run it once before looking for a cause.

- Run npm test and npm run lint before pushing a fix.

- Leave comments about API design to the author.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

在上面的例子里，那两个设置让它不出现在 `/` 菜单中，也不会被 Claude 自己挑中。

steward 文件无法改变 watch 的限制。不过，任何能向仓库合并的人都能编辑这个文件，所以审阅对它的改动时，要像审阅对 CI 的任何改动一样仔细。

如果团队之后启用了 PR Steward，这些规范一旦进入默认分支，就会在 Anthropic 的云上生效。

<!-- lang:en -->

In that example, the two settings at the top keep it out of the / menu and out of the skills that Claude picks on its own.

The steward file can't change the watch's restrictions. However, anyone who can merge to the repository can edit the file, so review changes to it as carefully as you would review any changes to CI.

If your team turns on PR Steward later, those guidelines will apply in Anthropic's cloud once they're on the default branch.

<!-- /bilingual:section -->

## 在团队的 PR 上 / Across your team's PRs

### 把 PR 之后的流程标准化 / Standardizing the post-PR process

<!-- bilingual:section -->

<!-- lang:zh -->

在你自己的几个 PR 上跑过 `/ship` 之后，你就会大致清楚 Claude Ship 能在团队的 PR 上做到什么。这篇文章剩下的部分，就是为了你和管理员的那场对话：该申请什么，以及如何安全地推开。

<!-- lang:en -->

Once you've run /ship on a few of your own PRs, you'll have a good sense of what Claude Ship could do across your team's PRs. The rest of this post is for when you have that conversation with your admins, so it covers what you should ask them for, and how to roll it out safely.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

要[开始](https://code.claude.com/docs/en/claude-ship#who-can-use-claude-ship)，你需要向管理员申请：一个仓库、几位志愿者，以及一段有限的时间，用来在你们自己的 pull request 上测试 Claude Ship。

1. **先就预算约束达成一致。**
2. **保护仓库的默认分支。**仓库管理员可以设这项要求：任何更新都必须通过 PR，且最新一次推送上有批准，同时 Claude GitHub App 不在豁免名单里。
3. **为这个仓库启用 Code Review。**Owner（Claude 组织里的管理员角色）可以启用 Code Review。
4. **以 Manual 模式启用 PR Steward。**同一位 Owner 可以启用 PR Steward：当有写权限的用户评论 `@claude steward`，或作者选择让它自动介入时生效。评论 `@claude stop` 可以停掉 Steward。
5. **创建一份 observe 模式的审批策略。**这个文件和别的文件一样，你可以在自己的 PR 里创建；但由于合并它会为整个仓库启用 Approvals，先跟 Owner 报备。

<!-- lang:en -->

To [get started](https://code.claude.com/docs/en/claude-ship#who-can-use-claude-ship), you'll need to ask your administrators for a single repository, a few volunteers, and a limited amount of time to test Claude Ship on your own pull requests.

1. **Agree on your budget constraints ahead of time.**
2. **Protect the default branch of the repository.** A repository admin can set up this requirement, ensuring that any updates require a PR with an approval on the latest push, and that the Claude GitHub App is not on the bypass list.
3. **Enable Code Review for this repository.** An Owner, the admin role in your Claude organization, can enable Code Review.
4. **Enable PR Steward in Manual mode.** The same Owner can enable PR Steward to kick in when a user with write access comments @claude steward, or when authors opt in for it to kick in automatically. Comment @claude stop to stop Steward.
5. **Create an observe mode approval policy.** This file acts like any other file; you can create it in your own PR, but since merging this file enables Approvals for the repository, clear it with an Owner first.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

PR Steward 的设计目标就是不批准、也不合并 pull request，所以请用分支保护来要求你想要的审批数量。

PR Steward 会读取评审者的评论，并据此执行一些动作。和任何解析文本的 Agent 一样，它会被人们说的话误导。请只在合作者可信任的仓库里使用它，并对不可信用户的评论所触发的改动做人工检查。

<!-- lang:en -->

PR Steward is designed not to approve or merge pull requests, so make sure you use branch protection to require the approvals you want before merging.

PR Steward reads the comments from reviewers and performs some actions based on them. Like any text-parsing agent, it can be fooled by what people say. Make sure you use it only in repositories with trusted collaborators, and check the changes made by PR Steward on comments from untrusted users.

<!-- /bilingual:section -->

### 配置第一份审批策略 / Configure your first approval policy

<!-- bilingual:section -->

<!-- lang:zh -->

在审批策略方面，Claude Approvals 读取默认分支上的 `.claude/approvals.yml`。一份简单的初始策略可以长这样：

<!-- lang:en -->

For approval policies, Claude Approvals reads from the .claude/approvals.yml file on the default branch. A simple first policy could be:

<!-- /bilingual:section -->

```text
# .claude/approvals.yml

version: 1
mode: observe

rules:
- purpose: "A change takes two people."
paths: ["**"]
verdict: { claude: comments, seats: 2 }
advisory: [claude/code_review]

- purpose: "A change to the review rules takes two people."
paths: ["**/.claude/**", "**/REVIEW.md", "**/CLAUDE.md", "**/CODEOWNERS", ".github/**"]
nested: inherit

verdict: { claude: comments, seats: 2 }
```

<!-- bilingual:section -->

<!-- lang:zh -->

`seats` 是必须审批的人数，作者可以占其中一席。

这里有个坑：watch 合并过基分支之后，最新的一次提交会是个 merge commit，没有人坐在作者那一席上。所以 PR 作者应该评论 `@claude approve`。

当一条规则的判决是 `claude: comments` 时，Claude 不会批准。如果有多条规则匹配，最严格的那条生效。在 observe 模式下，这项检查只是告诉你它本来会怎么判，Claude 不会批准任何东西。

别删掉 advisory 那行。一旦策略文件进入默认分支，Code Review 就只会在匹配到点名它的规则的 PR 上自动启动；少了那一行，你的自动评审就停了。advisory 评审不影响判决，按你现有的设置运行。一份点名 Code Review 的策略，可以在 Code Review 已关闭的地方也发起计费评审。

想看看一次通过的 Claude 评审能把某条路径的要求降到多低，就把 advisory 那行换成 override，并相应更新规则的 purpose，比如「当 Claude 的评审通过时，一个人就够，并由 Claude 批准」。

<!-- lang:en -->

seats is the number of people who have to approve, and the author can take one of those seats.

There's one catch here, which is that after the watch has merged the base branch, the most recent commit will be a merge commit, and nobody sits in the author's seat for it. So the PR author should comment @claude approve.

When a rule's verdict is claude: comments, Claude won't approve. If more than one rule matches, the strictest one wins. In observe mode, the check will print the outcome but not approve.

Make sure to keep the advisory line. Once the policy file is on the default branch, Code Review will only start automatically on PRs that match a rule that names it, so without that line your automatic reviews stop. Advisory reviews don't affect the verdict, and they run according to your existing settings. A policy that names Code Review can start billed reviews, even where Code Review is turned off.

To see where a passing Claude review could lower what a path needs, you can swap the advisory line for an override and update the rule's purpose to match (for example, "When Claude's review passes, one is enough and Claude approves.").

<!-- /bilingual:section -->

```text
 override:
      - { if: "claude/code_review = pass", verdict: { claude: approves, seats: 1 } }
```

<!-- bilingual:section -->

<!-- lang:zh -->

因为 override 也点名了 Code Review，这些 pull request 仍然会触发自动评审。评审通过时，override 会把规则的判决换成「一席 + Claude 的批准」。作者可以占这一席，于是检查就能报告 Claude 本来会批准。但 PR 里的文字会影响 Claude 的评审，一旦被影响，这个 override 就降低了该 PR 的要求。

如果有些路径必须始终由真人把关，就把它们放进一条没有 override 的规则（下一节第 1 步）。合并之前先告诉预算负责人：这样配置的策略会在你每次推送时开始计费 Code Review，即使在 observe 模式下，也与你的 Code Review 设置无关。

你也可以为自己的问题写分类器，比如「这个 PR 跟迁移有关吗？」[自定义分类器](https://code.claude.com/docs/en/approvals-classifiers#add-a-custom-classifier)放在默认分支的 `.claude/classifiers/<name>/def.yml`，每次运行都会计费，即使在 observe 模式下。一开始先聚焦路径和 Code Review 的结果。

<!-- lang:en -->

Because the override also names Code Review, automatic review will still be triggered for those pull requests. When the review passes, the override takes the rule's decision and replaces it with one seat plus Claude's approval. The author can fill that one seat, so the check can now report that Claude would have approved. But text in a pull request can sway Claude's review, and when it does, this override lowers what that pull request needs.

If there are some paths that need to always require a human, put them in a rule without an override (next section, step 1). Tell the budget owner before you merge this, as **a policy configured like this will start billed Code Reviews, even in observe mode, whenever you push, regardless of your Code Review settings.**

You can also build your own classifiers for questions like "is this PR related to a migration?" [Custom classifiers](https://code.claude.com/docs/en/approvals-classifiers#add-a-custom-classifier) live in .claude/classifiers/<name>/def.yml on the default branch, and each run is billed, even in observe mode. Start out by focusing on paths and the Code Review result.

<!-- /bilingual:section -->

### 监控，以及过渡到强制执行 / Monitoring and transitioning to enforcement

<!-- bilingual:section -->

<!-- lang:zh -->

我们团队自己的内部门禁，用的也是 observe 模式的同一套流程。它会记录在 observe 模式下本来会做出的决定，这样我们可以在把决定变成强制之前先分析误报。你会在 Claude Approvals 检查和相应评论里看到这些决定。

请记住：只有真的去观察，observe 模式才有价值。跑上一两周之后，回头看看那些已合并的 PR，把决定和你实际评审者的行为做个对比。

下面表格的前两行，要等你加上 override 之后才适用。

<!-- lang:en -->

Our team uses the same process as observe mode for our own internal commit gate. It logs the decisions it would have made in observe mode, so we can analyze false positives before making them mandatory. You will see the decisions in the Claude Approvals check and the associated comment.

Keep in mind that you only get the value of observe mode if you actually monitor it. After a week or two of having it in place, revisit the merged PRs and see how the decisions compare to your reviewers' behavior.

The first two rows apply once you've added the override.

<!-- /bilingual:section -->

![该表格指导团队如何根据实际的人工评审反馈来调整代码审查策略规则。 This table shows how to adjust code review policies based on observed human reviewer verdicts.](/halo-notes/articles/assets/x-2125456204969512961/fig12.jpg)

![展示在观察模式下通过示例 PR 评估 Claude 审批规则的判定逻辑。 Example PR evaluations showing how Claude Code approval rules determine verdicts in observe mode.](/halo-notes/articles/assets/x-2125456204969512961/fig13.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

找几个示例 PR 过一遍：换成你会怎么判？是哪条规则做的决定？你想改什么？重点看第二行，在放宽任何规则之前，先把这些问题修掉。

强制执行之前要先了解一件事：Claude 的批准在 GitHub 上算真实批准。如果一个 ruleset 只需要一个批准，Claude 的批准单独就够了。所以要把你的策略和分支规则放在一起读。

如果你用了 auto-merge，又存在只有作者才能满足的策略（比如上面的 override），就可能出现没人动手、PR 却自动合并的情况。对每条路径明确决定这样是否可以，并写下来。

<!-- lang:en -->

Go through a few example PRs. How would you have decided? Which rule made the decision? What would you change? Pay the most attention to the second row, and fix those before you relax any rules.

One thing to know before you enforce: Claude's approvals count as real approvals on GitHub. If a ruleset only needs one approval, Claude's can be enough on its own. So read your policy and your branch rules together.

If you use auto-merge, and have policies that only the author can fulfill (like the override above), you can have PRs that get merged without anyone doing anything. Decide explicitly whether that's OK for each path, and write it down.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

然后按这个顺序把它锁死：

1. 对必须始终有第二双眼睛的路径，用一条不带 if 或 override 的规则。任何分类器结果都无法覆盖它，`nested: inherit` 会把它带进有自己策略的子目录。

<!-- lang:en -->

Then lock it down in this order:

1. Use a rule without an if or override for paths where you always need a second set of eyes. No classifier result can override it, and nested: inherit carries it into subdirectories that have their own policies.

<!-- /bilingual:section -->

```text
- purpose: "Auth, billing and CI take a person who isn't an author."
    paths: ["src/auth/**", "src/billing/**", ".github/**"]
    nested: inherit
    verdict:
      claude: comments
      seats: [{ count: 1, from: [humans, "!pr/authors"] }]
```

<!-- bilingual:section -->

<!-- lang:zh -->

2. 去掉 `mode: observe` 并合并。现在只要规则说 Claude 可以批准，它就能批准。

3. 大约五分钟后，在还开着的 PR 上评论 `@claude approvals rerun`，把过期的结果清理掉。重跑会再次为分类器计费。

4. 请仓库管理员把 Claude Approvals 检查设为必需，并把 Claude App 选为它的来源。在完成这一步之前，无论这项检查说什么，你的 PR 都可能被合并。

<!-- lang:en -->

2. Remove mode: observe and merge. Now Claude can approve wherever the rules say it approves.

3. About five minutes later, comment @claude approvals rerun on open PRs, so any stale results get cleaned up. Reruns can charge for classifiers again.

4. Ask a repository admin to make the Claude Approvals check required, and to pick the Claude app as its source. Until then, your PR can get merged regardless of what the check says.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

Claude Ship 和这些本地命令都依赖 AI，它们会漏掉 bug、安全问题和其他问题，所以请保留你现有的全部测试、扫描器和评审者。

<!-- lang:en -->

Claude Ship and the local commands use AI, and they can miss bugs, security problems, and other issues, so keep all your existing tests, scanners, and reviewers.

<!-- /bilingual:section -->

## 本周可以试试的事 / Things to try this week

<!-- bilingual:section -->

<!-- lang:zh -->

我想说明一点：在 Claude Code 团队，调用 Agent 的人要对这次改动负责，就好像那些代码是他自己敲的一样。

团队依然要对 PR 的范围、设计、证据，以及何时可以合并的规则负责。带着这些原则，你可以从这里开始：

1. **今天：**在当前分支上跑 `/code-review`。记下它判断错了什么、漏掉了什么。
2. **下一个 PR：**在你能信任所有可合并者的仓库里试试 `/ship`，并且守在旁边。换一个终端和 git 检出，对已有的 PR 试试 `/steward`。
3. **本周五之前：**把你重复最多的那条规则做成一个小 PR，写进 `CLAUDE.md`、`REVIEW.md` 或某个技能里。提交要你自己做，因为 `/ship` 不会提交规则文件。把这个 PR 和那份 observe 模式的示例策略分享给团队。

<!-- lang:en -->

I'd like to make it clear that for the Claude Code team, the person who called the agent is responsible for a change. It's as if they typed it themselves.

Your team should still be responsible for the PR scope, design, evidence, and rules for when it can merge. With these principles in mind, here is where you can get started:

1. **Today:** Run /code-review on your current branch. Make a note of what it got wrong and what it missed.
2. **Next PR:** In a repository where you trust everyone who can merge, try /ship, and stick around. Try /steward on an existing PR, in a different terminal and git checkout.
3. **By Friday:** Create a small PR with the rule you repeated most, in your CLAUDE.md, REVIEW.md, or a skill. Do the commit yourself, since /ship will not commit rule files. Share the PR and the example observe-mode policy with your team.

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

如果你这么做了，我很想知道：哪个规则文件最有用，以及哪些事你选择继续自己做。

<!-- lang:en -->

If you do so, I would love to know which rule file was most impactful, and which tasks you chose to keep doing yourself.

<!-- /bilingual:section -->

![Pangram检测显示文本主要由人类撰写，人类占比84%、AI占比16%。 Pangram analysis indicates the text is mostly human-written, with 84% human and 16% AI generation.](/halo-notes/articles/assets/x-2125456204969512961/fig14.png)
