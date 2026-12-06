# Rex：为编码智能体而生的终端 / Rex: The Agent-Native Terminal

- 原始链接：https://blog.lai.so/2026-12-05/
- 作者：laiso（blog.lai.so）
- 发布时间：2026-12-05

---

![Rex 封面图](/halo-notes/articles/assets/lai-28-rex/cover.jpg)

<!-- bilingual:section -->

<!-- lang:zh -->

在上一篇 Orca Bots 的文章中稍有提到的、Ghostty 作者 Mitchell Hashimoto 等人的新公司 Superlogical 推出的终端/多路复用器 Rex，经过公开测试后现在任何人都可以试用了。不过目前只有 Mac 和 iOS 的客户端，Windows、Linux、Android 客户端仍是 alpha 版，需要通过 Discord 申请。

不过，笔者认为 Rex 的本质价值不在客户端应用，而在于包括服务器端在内的智能体运行基础设施。下面就围绕这一点展开。

[Rex. The magical, modern terminal.](https://www.superlogical.com/rex) —— 由 Ghostty 的制作者打造，让每台机器都如同本机一般。免费，支持 Mac、iPhone、iPad 和 Windows。

<!-- lang:en -->

前回のOrca Botsの記事で少し触れた、Ghostty 作者の Mitchell Hashimoto らの新会社 [Superlogical](https://www.superlogical.com/) が出した端末・マルチプレクサー [Rex](https://www.superlogical.com/rex) が、パブリックテストを経て誰でも試せるようになりました。ただし現在 Mac と iOS のアプリのみで、Windows や Linux、Android のクライアントアプリはまだアルファ版でDiscordから申し込みが必要です。

と言っても、筆者は Rex の本質的な価値はクライアントアプリではなくてサーバーサイド含めたエージェントが実行される基盤側だと認識しています。そのことについて書いてゆきます。

[Rex. The magical, modern terminal.](https://www.superlogical.com/rex) A terminal that makes every machine feel local, built by the makers of Ghostty. Free, on Mac, iPhone and iPad, and Windows.

<!-- /bilingual:section -->

## Rex 的架构 / Rexのアーキテクチャ

<!-- bilingual:section -->

<!-- lang:zh -->

Rex 采用经典的服务器-客户端架构。安装客户端应用时会附带服务器程序，两者运行在同一台机器上。也可以只把服务器部分分离出来，部署在远程 Linux 环境中再连接使用。连接方式除了 SSH，还内置了 Tailscale 连接功能。服务器部分并非邀请制，而是可以直接下载运行的程序，想玩的话建议直接折腾它，[官方文档](https://www.superlogical.com/rex/docs/)里有步骤。

后端的 Rex Server 是个什么样的东西呢？可以想象成 tmux 或 [Herdr](https://herdr.dev/)，它是一个在服务器端保持并管理终端中启动的 shell 进程状态的程序。最大的区别在于，它从一开始就是为在终端上运行智能体（CLI）而设计的。Mitchell Hashimoto 为此连通知机制和协议都准备好了。

正因为 Rex Server 预设了被智能体操作的场景，它的命令 API 非常完善。过去人类用键盘快捷键操作 UI 面板的那些动作，在 Rex 中则从一开始就被设计为可以由智能体无头自动操控。Herdr 和 Orca Bots 也有类似的机制（事实上它们之间似乎相互影响），但 Rex 拥有把这种思路推得更远的结构。

<!-- lang:en -->

Rex は古典的なサーバー・クライアントアーキテクチャをとっています。クライアントアプリをインストールするとサーバープログラムも同梱されており、同じマシンで動きます。このサーバー部分だけ分離してリモートの Linux 環境などで動かし、接続することなどもできます。接続方式は SSH のほか、標準で Tailscale の接続機能も含まれています。サーバーの部分は特に招待制ではなくダウンロードして実行可能なプログラムなので、遊ぶ場合はこいつを叩いてみるといいと思います。[公式ドキュメント](https://www.superlogical.com/rex/docs/)に手順があります。

バックエンドとなるRex Server がどういうものかというと、tmux や [Herdr](https://herdr.dev/) を想像してもらうとわかりやすいんですが、ターミナルで起動したシェルプロセスの状態をサーバーサイドで保持して管理しているプログラムです。大きな違いは最初からターミナル上のエージェント（CLI）を動かすように設計されていることです。そのための通知の仕組みやプロトコルまで Mitchell Hashimoto は用意しています。

Rex Server がエージェントに操作されることを想定しているので、コマンド API が充実しています。従来なら人間が UI のパネルをキーショートカットなどで操作していたところを、Rex の場合はエージェントがヘッドレスに自動操縦することまで最初から考えられていると思います。Herdr や Orca Bots にも近い仕組みがありますが(事実、お互いに影響を与え合っていそうです)、Rex はそれをさらに進めたような構造を持っています。

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

其代表性例子就是 [Native Program Status（OSC 7501）](https://www.superlogical.com/rex/docs/build/program-status)与 [Automatic Program Restarts（OSC 7577）](https://www.superlogical.com/rex/docs/build/program-resume) 的协议设计。传统的终端自动化操作靠的是解析屏幕上显示的面板文本，是相当蛮力的做法。而且既有工具会在安装和配置时往编码智能体的钩子里塞脚本，注入相当大的额外开销。

Rex 的 Native Program Status（OSC 7501）把这部分轻量化：只需从钩子向标准输出打印特定的转义序列即可与终端通信，规格非常紧凑。Rex 自己也开发客户端终端，因此可以按照该规格改变终端的行为——这就是一体化的优势。

[Program Status Protocol · Rex Docs](https://www.superlogical.com/rex/docs/build/program-status)：一种让程序告诉终端自己在做什么的终端转义序列——空闲、工作中、等待用户、已完成或失败，以及原因。

另一个协议 Automatic Program Restarts（OSC 7577）的思路是：把在终端会话内部运行的编码智能体的会话恢复机制纳入终端本身来联动。在传统的多路复用器中，当外层发生 OS 进程结束或重启时，内部 shell 中运行的编码智能体会话就被清空初始化了。而 Rex 把智能体的状态保存到恢复为止的过程作为自己的职责来运转，即使发生这样的中断。

<!-- lang:en -->

その代表例が [Native Program Status（OSC 7501）](https://www.superlogical.com/rex/docs/build/program-status)と [Automatic Program Restarts（OSC 7577）](https://www.superlogical.com/rex/docs/build/program-resume) のプロトコル設計です。従来のターミナル自動操作のアプローチは画面に表示されているパネルのテキストをパースするなどかなりの力技でした。また、既存ツールはインストール→セットアップ時にコーディングエージェントのフックへスクリプトを仕込み、結構大掛かりなオーバーヘッドを注入していました。

ここを Rex の Native Program Status（OSC 7501）では軽量化し、フックから特定のエスケープシーケンスを標準出力へ出すだけでターミナルとコミュニケーションするというコンパクトな仕様に収めています。Rex はクライアント側のターミナル自体も開発しているので、その仕様に従ってターミナルの振る舞いを変えるということが可能です。オールインワンのメリット。

[Program Status Protocol · Rex Docs](https://www.superlogical.com/rex/docs/build/program-status) A terminal escape sequence that lets a program tell the terminal what it is doing: idle, working, waiting on the user, finished, or failed, and why.

もう一つのプロトコルである Automatic Program Restarts（OSC 7577）は、ターミナルセッションの内部で動くコーディングエージェントのレジュームの仕組みをターミナルに含めて連動させるという考え方です。従来のマルチプレクサーでは、その外側のレイヤーで OS のプロセス終了や再起動などが発生したときに、内部で実行しているシェルのコーディングエージェントのセッションは空に初期化されていました。Rex はそのような中断が起こっても、コーディングエージェントの状態保存から復旧するまでを責務として動作します。

<!-- /bilingual:section -->
## 作为中间件的定位 / ミドルウェアとしてのポジショニング

<!-- bilingual:section -->

<!-- lang:zh -->

当下的编码智能体形成了由前沿模型开发方主导的、封闭在单一 API 平台内的开发者体验，因此难免被提供公司的自身利益所牵制。Rex 的聪明之处在于：它只提供编码智能体运行并进行输入输出的、真正处于中间位置的中间件层。就像 Terraform 一样，它恰好发现了执行环境与各家智能体之间的黏合层这块位置。

目前相近的玩家有前面提到的 Orca Bots、Herdr，以及 Theo 的 [T3 Code](https://t3.codes/) 等新兴工具。也就是说，它们都是提供在一定程度上独立于模型开发方的、第三方多智能体编排服务的人。

Rex 的目标与它们还稍有距离：只广泛提供基础设施机制，至于作为计算环境的沙箱、安全等能力，则打算在此之后以面向商业的形式提供。形象地说，可以想象成 [exe.dev](https://exe.dev/) 或 [HashiCorp Cloud](https://cloud.hashicorp.com/) 那样的模式。

<!-- lang:en -->

現在のコーディングエージェントはフロンティアモデル開発元が主導する単一のAPI プラットフォームに閉じた開発者体験が形成されているので、どうしても提供会社の都合に引っ張られがちです。Rex のうまいところはコーディングエージェントが動作して、入出力を行うという、本当に中間のミドルウェアのレイヤーだけを提供しようとしていることです。Terraform のように、実行環境と各社のエージェントのグルーとなる部分だけうまく発見したのだと思います。

現在近いプレイヤーは前述の Orca Bots や Herdr、ほかに Theo の [T3 Code](https://t3.codes/) など新興のツールが挙げられると思います。つまり、モデル開発元からある程度独立した、サードパーティーのエージェント複数間のオーケストレーションを提供する人たちです。

Rex の狙いはそれらとも少し距離を取り、基盤の仕組みだけを広く提供して、コンピューティング環境となるサンドボックスやセキュリティなどを後からビジネス向けに提供することだと思います。イメージとしては [exe.dev](https://exe.dev/) や [HashiCorp Cloud](https://cloud.hashicorp.com/) などを想像してもらうとわかりやすいかもしれません。

<!-- /bilingual:section -->

## Lua 扩展的插件系统 / Lua 拡張のプラグインシステム

<!-- bilingual:section -->

<!-- lang:zh -->

Rex 的插件机制也很有趣。使用 Lua 编写，把文件放到特定目录里，就能被动态加载，让用户自行扩展客户端应用的行为。笔者认为这接近 Vim 或 Emacs 的扩展方式。Rex 特有的有趣之处在于：Lua 的求值与执行不是在客户端终端，而是在服务器端进行，其输出结果再传回终端——这是一种松耦合的架构。

通过这个面向 Lua 的 API，除了画面操作之外，还可以插入对基础设施上运行的智能体动作事件触发做出响应的处理。

它还配备了类似命令面板的简易 UI 组件。在笔者确认的范围内，已有可以为编码智能体的输出在 Rex 上添加注解（备注）并发送给智能体的[插件（rex-annotate）](https://github.com/alecharmon/rex-annotate)。

[GitHub - alecharmon/rex-annotate](https://github.com/alecharmon/rex-annotate)：在 Rex 中注解终端输出并把笔记交给编码智能体。

<!-- lang:en -->

Rex のプラグイン機構も興味深いです。Lua を使って記述し、特定のディレクトリにファイルを配置しておくと、動的に読み込んでクライアントアプリの振る舞いをユーザー自身が拡張できます。筆者はこれを見て Vim や Emacs を拡張していくのに近いと思いました。Rex 固有で面白いところは、この Lua の評価・実行がクライアント端末ではなくてサーバーサイドで行われて、その出力結果がターミナルに伝わるという疎結合なアーキテクチャになっているところです。

この Lua 向けの API で画面操作はもちろん、基盤で実行されているエージェントが動作するときのイベントトリガーに反応した処理も挟み込むことができます。

コマンドパレットのような簡易的な UI ウィジェットも備えており、筆者が確認した中では、コーディングエージェントの出力に Rex 上でアノテーション（メモ）をつけ、エージェントに送信する[プラグイン（rex-annotate）](https://github.com/alecharmon/rex-annotate)などがありました。

[GitHub - alecharmon/rex-annotate: Annotate terminal output in Rex and hand the notes to a coding agent](https://github.com/alecharmon/rex-annotate)

<!-- /bilingual:section -->

<!-- bilingual:section -->

<!-- lang:zh -->

喜欢定制编辑器这类东西的朋友，可以去看看 [awesome-rex](https://github.com/beejmaxx/awesome-rex) 仓库，里面整理了各种社区示例，Discord 上也有用户们在热烈讨论。笔者很喜爱在其中找到的面向 Linux Omarchy 的专用客户端 [omarex](https://github.com/exdzy/omarex)。不过官方的 Linux 客户端也即将提供，等等它也许也不错。

[GitHub - beejmaxx/awesome-rex](https://github.com/beejmaxx/awesome-rex)：面向 Rex 终端工作区的工具、插件与集成精选列表。

<!-- lang:en -->

エディタのカスタマイズなど好きなタイプの方は [awesome-rex](https://github.com/beejmaxx/awesome-rex) リポジトリにいろいろなコミュニティのサンプルがまとまっていたり、Discord でユーザーたちがわいわい話しているのでチェックしてみてください。筆者はこの中で見つけた Linux の Omarchy 向けの [omarex](https://github.com/exdzy/omarex) という専用クライアントを愛用しています。ただ公式の Linux クライアントもまもなく提供されるので、それを待ってもいいかもしれません。

[GitHub - beejmaxx/awesome-rex: A curated list of tools, plugins and integrations for the Rex terminal workspace](https://github.com/beejmaxx/awesome-rex)

<!-- /bilingual:section -->

![用 omarex（面向 Linux/Omarchy 的非官方客户端）统一管理多台机器上的 Rex 会话 / omarex で複数マシンの Rex セッションを管理している画面](/halo-notes/articles/assets/lai-28-rex/omarex.png)

## 注意事项 / 留意事項

<!-- bilingual:section -->

<!-- lang:zh -->

Mitchell 已公开表示 Rex 本体将免费提供，但源代码尚未公开。

另外，如果把 Rex 看作是与智能体对话的 UI 应用（GUI 应用），与模型开发方公司各自提供的独有 UX 相比，像 Rex 这样以「一切都落到终端 TUI 上」为规则开发出来的工具，虽然能够对应多个模型，但与各家独有 GUI 那样的表现力之间存在取舍。

<!-- lang:en -->

Mitchell は Rex 本体は無料提供すると公式に言っていますが、まだソースコードは公開されていません。

あとは Rex をエージェントと対話する UI アプリ（GUI アプリ）として捉えたとき、モデル開発元企業が個別提供する独自の UX と比較して、ターミナル上の TUI にすべてを落とし込むというルールの中で開発されている Rex のようなツールは、複数のモデルに対応できている反面、各社独自の GUI のような表現力とはトレードオフがあります。

<!-- /bilingual:section -->

## 总结与感想 / まとめ・所感

<!-- bilingual:section -->

<!-- lang:zh -->

笔者的感想是：Rex 作为用户直接使用的终端据点已经相当不错，但真正强大之处在于可以无头地运行 Rex Server，用在多智能体、跨会话构成循环的云端机制上。

前几天 ISUCON 冠军的运行框架信息公开了。其中似乎用了 Herdr 来实现 Ralph Loop 长时间持续运转的机制，但如果是 Rex 这种「智能体使用智能体来延续」的循环概念，能做的事情应该更多。其根据正是笔者公开的 [laiso/tj-loop](https://github.com/laiso/tj-loop) 中那种「跨会话的消息传递设计」。关于这一点，改天再专门解说。

[GitHub - laiso/tj-loop](https://github.com/laiso/tj-loop)：Tom and Jerry（tj-loop）——面向长时间运行的编码智能体会话的监督者/工作者配对模式。

<!-- lang:en -->

筆者の所感としては、Rex はユーザーが直接使うターミナルの拠点としてもいい感じですが、真に強力なところは Rex Server をヘッドレスに運用して、マルチエージェント・クロスセッションでループを作り出すクラウド側の仕組みに使えることだと思います。

先日 ISUCON 優勝者のハーネスの情報が公開されました。そこでは Ralph Loop で長時間継続する仕組みに Herdr を使ったらしいですが、Rex のようにエージェントがエージェントを使って継続することも可能なループというコンセプトなら、もっといろいろできると思っています。その根拠になっているのが、筆者が公開している [laiso/tj-loop](https://github.com/laiso/tj-loop) にあるような「クロスセッションのメッセージング設計」です。これについては、またの機会に解説します。

[GitHub - laiso/tj-loop: Tom and Jerry (tj-loop): a supervisor/worker pair pattern for long-running coding-agent sessions](https://github.com/laiso/tj-loop)

<!-- /bilingual:section -->
