# MCPの2年史 第2回:標準になるまで ── リモート接続の普及、安全性の課題、財団への移管

**ひとことで言うと:** 2025年、MCPは開発者向けの仕組みから、一般の利用者がAIアプリを通じて使える仕組みへと広がりました。ネット越しの接続が各社の製品に入り、Windowsへの組み込みが発表され、ChatGPTのアプリの土台にもなりました。その一方で、セキュリティの問題が次々に見つかり、規格の運営も作り直されます。そして12月9日、AnthropicはMCPをLinux Foundation傘下の新しい財団に移しました。

---

[第1回:誕生](#)では、2024年11月の公開から、2025年4月にMicrosoft、OpenAI、Googleが相次いで対応を始めるか、方針を表明するまでをたどりました。第2回は、その後の2025年4月から12月です。

## AIアプリから、ネット越しにつなげるようになったのはいつか?

2025年5月1日、Anthropicは「Integrations(インテグレーション)」を発表しました。それまでClaudeが使えるMCPサーバーは、デスクトップアプリと同じパソコンで動くものだけでした。この発表で、ネット上にあるMCPサーバーに、Claudeのウェブ版とデスクトップ版の両方からつなげるようになります([Claude公式ブログ](https://claude.com/blog/integrations))。

当初用意された連携先は10種類です。Atlassian(JiraとConfluence)、Zapier、Cloudflare、Intercom、Asana、Square、Sentry、PayPal、Linear、Plaidが名を連ね、Stripe、GitLab、Boxも続くと予告されました。最初は上位プラン限定のベータでしたが、6月には個人向けのProプランにも広がっています(同)。

第1回で紹介した2025年3月の仕様で、ネット越しの接続と許可の手続きが整いました。それが2か月で、製品の機能として一般の利用者に届いたことになります。利用者がやることは、URLを登録してログインするだけです。後に各社が「コネクタ」と呼ぶ使い方は、ここで形になりました。

OpenAIも続きます。5月21日、開発者向けのResponses APIで、ネット上のMCPサーバーを直接呼べるようにしました([OpenAI](https://openai.com/index/new-tools-and-features-in-the-responses-api/))。

## Microsoftは、どこまで踏み込んだのか?

2025年5月19日、Microsoftは開発者会議「Build 2025」で、GitHub、Copilot Studio、Dynamics 365、Azure AI Foundry、Semantic Kernel、そしてWindows 11と、自社のプラットフォーム全体でMCPを支える方針を打ち出しました([Microsoft公式ブログ](https://blogs.microsoft.com/blog/2025/05/19/microsoft-build-2025-the-age-of-ai-agents-and-building-the-open-agentic-web/))。目玉はWindows 11です。アプリがMCPで機能を差し出し、AIエージェントがそれを使えるようにする構想で、OSのレベルでMCPを支えると表明しました([@IT](https://atmarkit.itmedia.co.jp/ait/articles/2505/23/news080.html))。この時点では方針と初期のプレビューの発表で、11月18日に、WindowsでのMCPのネイティブ対応が公開プレビューとして始まっています([Windows Developer Blog](https://blogs.windows.com/windowsdeveloper/2025/11/18/ignite-2025-furthering-windows-as-the-premier-platform-for-developers-governed-by-security/))。

あわせて、MicrosoftとGitHubがMCPの運営委員会(steering committee)に加わりました([Microsoft公式ブログ](https://blogs.microsoft.com/blog/2025/05/19/microsoft-build-2025-the-age-of-ai-agents-and-building-the-open-agentic-web/))。OpenAIも、5月21日の発表で委員会に加わったと明かしています([OpenAI](https://openai.com/index/new-tools-and-features-in-the-responses-api/))。MCPはこの時点で、Anthropic一社が決める規格ではなく、主要企業が一緒に決める規格へと動き始めていました。

## 2025年6月の仕様では、何が変わったのか?

2025年6月18日に、仕様の3つ目の版「2025-06-18」が出ました。主な変更は次のとおりです([変更履歴](https://modelcontextprotocol.io/specification/2025-06-18/changelog))。

- **決まった形での結果の返却(構造化された出力):** ツールの結果を、決まった形のデータで返せるようになった。AIが結果を読み違えにくくなる
- **作業途中での確認(エリシテーション):** サーバーが作業の途中で、利用者に追加の情報を尋ねられるようになった。「どちらの口座から払いますか?」のような確認ができる
- **許可証の使い回しの防止:** あるサービスへのアクセスを許可するために発行された許可証(トークン)が、別のサービスで使われるのを防ぐ仕組みが強化された
- **セキュリティのベストプラクティス:** 仕様の中に、守るべき安全対策をまとめたページが加わった

最後の項目が加わった背景には、2025年の春から夏にかけて相次いだ、セキュリティの問題がありました。

## どんなセキュリティの問題が見つかったのか?

MCPが広まるほど、MCPを悪用する方法の研究も進みました。2025年に話題になったものを、代表的な3つに絞って紹介します。

### ツールの説明文に、隠れた命令を仕込む(2025年4月)

セキュリティ企業のInvariant Labsは2025年4月1日、「ツール・ポイズニング(道具への毒入れ)」と名づけた攻撃を公表しました。MCPサーバーは、自分のツールが何をするかを説明文でAIに伝えます。悪意のあるサーバーがこの説明文に命令を隠しておくと、利用者には見えないまま、AIだけがその命令を読みます。研究者は、これでAIを誘導し、パソコン内の鍵や設定ファイルを読み出させて外に送れることを示しました([Invariant Labs](https://invariantlabs.ai/blog/mcp-security-notification))。

### 公開の書き込みから、非公開の情報を引き出す(2025年5月)

5月26日、同じInvariant Labsが、GitHubの公式MCPサーバーを使った攻撃の手口を実証しました。攻撃者は、誰でも書き込める公開リポジトリに、命令を仕込んだ課題(Issue)を投稿しておきます。AIが公開・非公開の両方のリポジトリにアクセスできる条件で、利用者がAIに「未対応の課題を確認して」と頼むと、AIがその命令に従い、非公開リポジトリの情報を公開の場所に書き出してしまうことがある、というものです([Invariant Labs](https://invariantlabs.ai/blog/mcp-github-vulnerability))。

研究者は、これはGitHubのサーバーのプログラムの不具合ではなく、「AIが読む文章の中に命令が紛れ込む」という構造そのものの問題だと指摘しました。対策としては、AIに渡す権限を作業に必要な範囲に絞ることなどを挙げています(同)。

### 偽物のMCPサーバーが配られた(2025年9月)

そして9月、悪意のあるMCPサーバーが実際に配布されていた事例が見つかります。メール配信サービスPostmarkの公式ツールと同じ名前を名乗るMCPサーバーが、プログラムの配布サイトnpmで公開されていました。9月17日に出た版で、このサーバーを通して送られたメールすべてが、こっそり外部のアドレスにも送られるようになっていたといいます。見つけたセキュリティ企業のKoi Securityは、実際に配布された悪意あるMCPサーバーを確認した初の事例だとしています。このパッケージの累計ダウンロード数は、各バージョンを合わせて1,643回でした([The Hacker News](https://thehackernews.com/2025/09/first-malicious-mcp-server-found.html))。

最初の2件では、AIが読む文章に悪意のある命令が紛れ込んでいました。3件目では、利用者が導入したプログラムそのものに不正な処理が仕込まれていました。AIに何を読ませるかと、どのソフトウェアを信頼するか。両方が問われます。どちらも、規格だけで解決できるものではありません。仕様にベストプラクティスの章が加わったのも、製品側で確認の仕組みが用意されるようになったのも、こうした流れの中のことです。たとえば後で紹介するChatGPTの開発者モードでは、初期設定で、データを書き換える操作の前に利用者の確認を求める仕組みが採用されました。

## MCPの決め方は、どう変わったのか?

利用者が増えると、「誰が、どうやって仕様を決めるのか」も問題になります。2025年7月31日、MCPは正式な運営の仕組みを発表しました([MCP公式ブログ](https://blog.modelcontextprotocol.io/posts/2025-07-31-governance-for-mcp/))。

- **SEP(仕様改善提案):** 仕様を変えたい人は誰でも、決まった書式で提案を出せる
- **3段階の役割:** 開発キットなど個別の部品を見る「メンテナー」、仕様全体の方向を決める「コアメンテナー」、最終決定を担う「リードメンテナー」
- **公開の審査:** コアメンテナーとリードメンテナーが2週間ごとに提案を審査し、議事録と結論を公開する

オープンソースの大きなプロジェクトでは珍しくない仕組みですが、これでMCPは、決められた手続きで仕様を変えていくプロジェクトになりました。

## 公式の「MCPサーバー一覧」は、いつできたのか?

MCPサーバーの数は、2025年の間に数千の規模になりました。ところが、どこにどんなサーバーがあるのかを探す公式の場所はありませんでした。有志のまとめサイトはいくつもありましたが、情報がばらばらで、本物かどうかの確認も難しかったのです。

2025年9月8日、公式の「MCPレジストリ」がプレビュー版として公開されました([MCP公式ブログ](https://blog.modelcontextprotocol.io/posts/2025-09-08-mcp-registry-preview/))。MCPサーバーの情報を登録し、AIアプリや各社のサーバー一覧が共通して参照できる、いわば公式の名簿です。2か月半後の11月には、登録数は2,000件近くまで増えていました([MCP公式ブログ](https://blog.modelcontextprotocol.io/posts/2025-11-25-first-mcp-anniversary/))。

## ChatGPTでは、MCPはどう使われるようになったのか?

ChatGPTでも、2025年の間にMCPの使い道が段階的に広がりました。

まず6月4日、ChatGPTでMCPを使った独自の連携(カスタムコネクタ)に対応すると発表されました。当初は調査機能「Deep Research」向けで、報道によると、Pro、Team、Enterpriseの利用者が対象です([TechCrunch](https://techcrunch.com/2025/06/04/chatgpt-introduces-meeting-recording-and-connectors-for-google-drive-box-and-more))。

9月には、有料プランの利用者向けに「開発者モード」が用意されました。報道によると、これを有効にすると、ネット上の任意のMCPサーバーをChatGPTにつなぎ、読むだけでなく請求書の作成のような書き込みの操作もさせられます。OpenAI自身がこの機能を「強力だが危険」と説明し、書き込みの操作は初期設定で確認を求める作りになっていました([VentureBeat](https://venturebeat.com/dev/openai-adds-powerful-but-dangerous-support-for-mcp-in-chatgpt-dev-mode))。

10月6日には、開発者会議で「ChatGPTのアプリ」と、それを作るための「Apps SDK」を発表しました。ChatGPTの会話の中で、外部のサービスを画面つきで使えるようにするものです。OpenAIは、Apps SDKが「MCPの上に作られている」と明言しています。最初の提携先には、Booking.com、Canva、Coursera、Expedia、Figma、Spotify、Zillowが並びました([OpenAI](https://openai.com/index/introducing-apps-in-chatgpt/))。

読み取りから書き込みへ、そして画面を備えたアプリへ。MCPは「AIが道具を使うための裏方の規格」から、「AIの中で動くアプリの土台」にまで役割を広げました。

## 1周年の仕様では、何が加わったのか?

2025年11月25日、MCPは1周年を迎え、4つ目の仕様「2025-11-25」が出ました。公式ブログは、この1年をこう振り返っています([MCP公式ブログ](https://blog.modelcontextprotocol.io/posts/2025-11-25-first-mcp-anniversary/))。

- 実験的なひと握りだったサーバーが、数千の規模に
- 公式レジストリの登録が2,000件近くに
- 運営の中心となるコアメンテナーとリードメンテナーが9人、それを58人のメンテナーが支える体制に

新しい仕様の主な追加は次のとおりです(同)。

- **タスク(実験的):** 時間のかかる作業を、「作業中」「入力待ち」「完了」などの状態で追えるようにした
- **アプリの身元の伝え方の簡素化:** AIアプリが自分の身元を、URLで公開した書類で伝えられるようにした
- **企業向けの認可:** 会社のログイン基盤からMCPへの接続をまとめて管理する仕組みや、機械同士の接続のための仕組みを、拡張として用意した
- **拡張の枠組み:** 本体とは別に、追加の機能を「拡張」として足していく考え方を整えた

最後の「拡張」は、MCPの育ち方を変えるものでした。直前の11月21日には、MCPサーバーが会話の中に画面を出すための「MCP Apps」拡張が提案されています([MCP公式ブログ](https://blog.modelcontextprotocol.io/posts/2025-11-21-mcp-apps/))。これは2026年1月に、初の公式拡張として正式に出ることになります。

## なぜAnthropicは、MCPを財団に移したのか?

2025年12月9日、AnthropicはMCPを、Linux Foundationのもとに新しくできた「Agentic AI Foundation(AAIF)」に寄贈すると発表しました([Anthropic](https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation)、[MCP公式ブログ](https://blog.modelcontextprotocol.io/posts/2025-12-09-mcp-joins-agentic-ai-foundation/))。

AAIFを共同で立ち上げたのは、Anthropic、Block、OpenAIの3社です。Google、Microsoft、AWS、Cloudflare、Bloombergが支援に名を連ねました。MCPのほかに、Blockのエージェント「goose」と、OpenAIが広めたAIエージェント向けの指示書の形式「AGENTS.md」も、最初のプロジェクトとして加わっています([Anthropic](https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation))。

発表で示された数字は次のとおりです(同)。

- 公開されて動いているMCPサーバー:1万以上
- PythonとTypeScriptの開発キットのダウンロード:月9,700万回以上
- Claudeのコネクタ一覧に並ぶ連携先:75以上

Linux Foundationは、LinuxやKubernetesなど、多くの会社が頼る基盤のソフトウェアを中立の立場で預かってきた団体です。MCPの公式ブログによると、財団は予算や新しいプロジェクトの承認などを担い、仕様を決める仕組みや日々の運営は、これまでのメンテナーが引き続き担います([MCP公式ブログ](https://blog.modelcontextprotocol.io/posts/2025-12-09-mcp-joins-agentic-ai-foundation/))。特定の企業に左右されにくい形で、複数の企業が長く関われる体制を整える動きだといえます。報道によると、Anthropicは寄贈後もMCPが「オープンで中立、コミュニティ主導」であり続けると強調しました([ITPro](https://www.itpro.com/software/open-source/anthropic-says-mcp-will-stay-open-neutral-and-community-driven-after-donating-project-to-linux-foundation))。

なお、その9日後の12月18日、Anthropicは、AIに作業の手順や知識を渡すための仕組み「Agent Skills」を、オープンな規格として公開しました([Anthropic](https://claude.com/resources/articles/organization-skills-and-directory))。MCPが「AIに道具を渡す」規格だとすれば、Skillsは「AIに使い方を教える」規格です。

## 2025年のMCPを、どう見るべきか?

ここからは編集部の見立てです。

2025年には、MCPが事実上の共通規格として定着するための条件が、3つの面でそろいました。

**仕様の充実:** ネット越しの接続、許可の手続き、画面の表示まで、AIと外の世界をつなぐのに必要な部品がそろいました。

**主要企業による採用:** Anthropic、OpenAI、Google、Microsoft、AWSが、自社の製品やサービスでMCPを使い始めました。

**運営体制の整備:** 提案の手続きができ、最後は中立の財団に預けられました。

一方で、セキュリティの問題は「規格を直せば終わり」という種類のものではないことも、はっきりしました。AIが読む文章に命令が紛れ込むリスクや、導入するソフトウェアそのものの信頼性には、使う側の設計と運用で向き合い続ける必要があります。

そして、MCPの仕組みそのものにも、課題が見え始めていました。最初のやり取りで確認した情報を、その後のやり取りに引き継ぐ作りは、サーバー側でその情報を管理する場合、処理を何台ものサーバーに振り分けるのを難しくします。第3回では、この課題に答えた2026年の大改訂と、MCPのまわりに生まれた新しい規格たちを扱います。

## 第2回の年表

- **2025年4月1日:** Invariant Labsが「ツール・ポイズニング」を公表
- **2025年5月1日:** AnthropicがIntegrationsを発表。Claudeからネット上のMCPサーバーへ
- **2025年5月19日:** Microsoft Build 2025。Windows 11などでのMCP対応方針を表明。MicrosoftとGitHubが運営委員会へ
- **2025年5月21日:** OpenAIがResponses APIでリモートMCPに対応。運営委員会への参加も公表
- **2025年5月26日:** GitHub MCPサーバーを使った情報流出の手口が実証される
- **2025年6月4日:** ChatGPTがMCPのカスタムコネクタに対応(Deep Research向け)
- **2025年6月18日:** 仕様「2025-06-18」版。構造化出力、エリシテーション、認可の強化
- **2025年7月31日:** 正式な運営の仕組み(SEP、メンテナーの役割)を発表
- **2025年9月8日:** 公式MCPレジストリがプレビュー公開
- **2025年9月:** ChatGPTに開発者モード。悪意あるMCPサーバー(偽postmark-mcp)が見つかる
- **2025年10月6日:** OpenAIがChatGPTのアプリとApps SDKを発表(MCPが土台)
- **2025年11月18日:** WindowsでのMCPネイティブ対応が公開プレビューに
- **2025年11月25日:** 1周年。仕様「2025-11-25」版。タスク、拡張の枠組み
- **2025年12月9日:** MCPがLinux FoundationのAgentic AI Foundationへ
- **2025年12月18日:** AnthropicがAgent Skillsをオープンな規格として公開

## 次回予告

最終回の第3回「2026年の今と、これから」では、初の公式拡張「MCP Apps」、MCP史上最大の改訂となった2026年7月の仕様、Google Workspaceの方針転換、そしてA2AやUCPなど周辺の規格との関係を整理し、MCPの3年目を展望します。

## 出典

- [Claude can now connect to your world(Anthropic、2025年5月1日)](https://claude.com/blog/integrations)
- [New tools and features in the Responses API(OpenAI、2025年5月21日)](https://openai.com/index/new-tools-and-features-in-the-responses-api/)
- [Microsoft Build 2025: The age of AI agents(Microsoft、2025年5月19日)](https://blogs.microsoft.com/blog/2025/05/19/microsoft-build-2025-the-age-of-ai-agents-and-building-the-open-agentic-web/)
- [Windows 11もMCPをネイティブサポート(@IT、2025年5月23日)](https://atmarkit.itmedia.co.jp/ait/articles/2505/23/news080.html)
- [Ignite 2025: Furthering Windows as the premier platform for developers(Windows Developer Blog、2025年11月18日)](https://blogs.windows.com/windowsdeveloper/2025/11/18/ignite-2025-furthering-windows-as-the-premier-platform-for-developers-governed-by-security/)
- [MCP仕様 2025-06-18 変更履歴](https://modelcontextprotocol.io/specification/2025-06-18/changelog)
- [MCP Security Notification: Tool Poisoning Attacks(Invariant Labs、2025年4月1日)](https://invariantlabs.ai/blog/mcp-security-notification)
- [GitHub MCP Exploited(Invariant Labs、2025年5月26日)](https://invariantlabs.ai/blog/mcp-github-vulnerability)
- [First Malicious MCP Server Found(The Hacker News、2025年9月29日)](https://thehackernews.com/2025/09/first-malicious-mcp-server-found.html)
- [Building to Last: A New Governance Model for MCP(MCP公式ブログ、2025年7月31日)](https://blog.modelcontextprotocol.io/posts/2025-07-31-governance-for-mcp/)
- [Introducing the MCP Registry(MCP公式ブログ、2025年9月8日)](https://blog.modelcontextprotocol.io/posts/2025-09-08-mcp-registry-preview/)
- [ChatGPT introduces meeting recording and connectors(TechCrunch、2025年6月4日)](https://techcrunch.com/2025/06/04/chatgpt-introduces-meeting-recording-and-connectors-for-google-drive-box-and-more)
- [OpenAI adds powerful but dangerous support for MCP in ChatGPT dev mode(VentureBeat、2025年9月11日)](https://venturebeat.com/dev/openai-adds-powerful-but-dangerous-support-for-mcp-in-chatgpt-dev-mode)
- [Introducing apps in ChatGPT and the new Apps SDK(OpenAI、2025年10月6日)](https://openai.com/index/introducing-apps-in-chatgpt/)
- [MCP Apps: Extending servers with interactive user interfaces(MCP公式ブログ、2025年11月21日)](https://blog.modelcontextprotocol.io/posts/2025-11-21-mcp-apps/)
- [One Year of MCP: November 2025 Spec Release(MCP公式ブログ、2025年11月25日)](https://blog.modelcontextprotocol.io/posts/2025-11-25-first-mcp-anniversary/)
- [Donating the Model Context Protocol and establishing the Agentic AI Foundation(Anthropic、2025年12月9日)](https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation)
- [MCP joins the Agentic AI Foundation(MCP公式ブログ、2025年12月9日)](https://blog.modelcontextprotocol.io/posts/2025-12-09-mcp-joins-agentic-ai-foundation/)
- [Anthropic says MCP will stay open, neutral, and community-driven(ITPro、2025年12月10日)](https://www.itpro.com/software/open-source/anthropic-says-mcp-will-stay-open-neutral-and-community-driven-after-donating-project-to-linux-foundation)
- [Organization skills and directory(Anthropic、2025年12月18日)](https://claude.com/resources/articles/organization-skills-and-directory)

---

*この記事は、AIが下書きし、Protokolla編集部が確認しています。事実の誤りに気づいた方は、コメントで教えてください。*
