# MCPの2年史 第3回:2026年の今と、これから ── 最大の改訂、広がる「つなぐ規格」、残る課題

**ひとことで言うと:** 2026年は、MCPを大規模なサービスで運用するための仕様が整った年でした。7月には公開以来最大の改訂で、サーバーがやり取りの状態を管理する負担を大きく減らしました。開発キットのダウンロードは直近30日で7億回を超え、Googleは、外部のAIエージェントがWorkspaceのデータにアクセスする際、MCPサーバーか専用のコマンドラインツールを使うことを求めると発表しました。その周りには、エージェント同士をつなぐA2A、AIに買い物を任せるUCPやACPなど、新しい「つなぐ規格」が育っています。最終回では、この1年と、2027年に向けた論点を整理します。

---

[第1回:誕生](#)では2024年11月の公開から競合各社の対応まで、[第2回:標準になるまで](#)では2025年のリモート接続の普及、安全性の課題、財団への移管までをたどりました。最終回は2026年です。

## 2026年は、どんな幕開けだったのか?

1月26日、MCPに初めての「公式拡張」が生まれました。「MCP Apps」です([MCP公式ブログ](https://blog.modelcontextprotocol.io/posts/2026-01-26-mcp-apps/))。

MCP Appsを使うと、MCPサーバーのツールが、文字だけでなく画面を返せます。グラフの並んだダッシュボード、入力フォーム、地図などが、AIとの会話の中にそのまま表示され、その場で操作できます。

注目したいのは、その成り立ちです。MCP Appsは、有志のプロジェクト「MCP-UI」と、第2回で紹介したOpenAIの「Apps SDK」の取り組みをもとに、MCPのメンテナーがOpenAIやMCP-UIのチームと一緒に作った共通の規格です。公開と同時にClaude(ウェブ版とデスクトップ版)とgooseで使え、VS Codeは試験版で、ChatGPTも同じ週から対応を始めました(同)。

有志の開発者と複数の企業が別々に取り組んできた「AIの会話の中に画面を出す仕組み」に、共通の仕様ができたことになります。サービスを作る側は、同じ仕様に沿って作れば、対応した複数のAIアプリで画面を出せるようになりました。

## 2026年、MCPの運営はどう変わったのか?

3月9日、MCPは2026年のロードマップを公開しました。重点は4つです([MCP公式ブログ](https://blog.modelcontextprotocol.io/posts/2026-mcp-roadmap/))。

- **通信方式の進化と拡張性:** サーバーがやり取りの状態を持たなくても動き、台数を増やして負荷を分けやすくする
- **エージェント間のやり取り:** 時間のかかる作業を扱う「タスク」を、実際に使える形に仕上げる
- **運営の成熟:** 貢献者が段階的に役割を上げていける仕組みを作り、分野ごとの作業部会に提案の判断を任せる
- **企業での利用への備え:** 監査の記録、会社のログイン基盤との連携、ゲートウェイの振る舞いなど

4月8日にはメンテナーの体制が広げられました([MCP公式ブログ](https://blog.modelcontextprotocol.io/posts/2026-04-08-maintainer-update/))。MCPの公式ブログによると、4月にニューヨークで開かれた財団AAIF主催の「MCP Dev Summit North America」には、約1,200人が参加しました。その後、カンファレンスはベンガルール、ソウル、上海、東京、アムステルダム、トロントなど世界各地に広がっています([MCP公式ブログ](https://blog.modelcontextprotocol.io/posts/mcp-turns-two/)、[InfoQ](https://www.infoq.com/news/2026/04/aaif-mcp-summit/))。

6月18日には、第2回で紹介した2025年11月の企業向け認可の流れをくむ拡張「Enterprise-Managed Authorization」が、安定版になりました。会社のログイン基盤から、MCPサーバーへの接続をまとめて許可できる仕組みです。従業員が一つひとつのサービスでログインし直さなくても、管理者の設定でAIからの接続を許可できます。Anthropic、Microsoft、Oktaなどが採用を進めています([MCP公式ブログ](https://blog.modelcontextprotocol.io/posts/enterprise-managed-auth/))。

## 2026年7月の改訂は、なぜ「最大」なのか?

2026年7月28日、新しい仕様「2026-07-28」が正式に公開されました。5月21日に候補版が出され、6月29日には主要な開発キットの試験版がそろうという段取りを経ての公開です([候補版の発表](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)、[開発キット試験版の発表](https://blog.modelcontextprotocol.io/posts/sdk-betas-2026-07-28/)、[正式版の発表](https://blog.modelcontextprotocol.io/posts/2026-07-28/))。

いちばん大きな変更は、MCPの通信を「ステートレス(状態を持たない)」にしたことです。

これまでのMCPでは、AIアプリとサーバーが最初に「あいさつ」を交わし、使える機能などを確認して、その内容をその後のやり取りに引き継ぐ仕組みがありました。サーバー側でこの情報を管理する場合、「この利用者とのやり取りはあのサーバーが覚えている」という状態が生まれ、処理を何台ものサーバーに振り分けるのが難しくなります。大勢が使うサービスでは、これが負担になっていました。

新しい仕様では、最初のあいさつ(initialize)と、やり取りを識別する番号(Mcp-Session-Id)を廃止しました。代わりに、毎回の依頼に「どの版の仕様で、誰が、何ができるか」を書き添えます。これで、どの依頼をどのサーバーが受けても答えやすくなり、MCPの通信に伴う状態管理の負担が減って、複数のサーバーに処理を振り分けやすくなりました(同)。なお、買い物かごの中身のように、サービスそのものが覚えておくべき情報は、これまでどおりサービス側で管理します。

ほかにも、次のような変更が入りました(同)。

- **人への確認を、接続を保たずに行える:** サーバーが「入力が必要です」と返し、AIアプリが答えを添えて依頼し直す方式に
- **中継しやすく:** 依頼の種類と名前を通信の見出し(ヘッダー)に書くことにし、途中の中継装置が中身を開かずに振り分けや計測をできるように
- **認可の強化:** 許可を出したサーバーの確認や、アプリの登録方法の見直しなど
- **整理:** 「タスク」を本体から拡張に移し、使われ方の少なかった機能(Roots、Sampling、Logging)を非推奨に。古い通信方式HTTP+SSEも正式に非推奨とし、変更には最低12か月の移行期間を設ける決まりを作った

この改訂は、過去の版と完全には互換がありません。報道によると、古いAIアプリとつなぐには、サーバー側で互換のための仕組みが必要になる場合があります([The Register](https://www.theregister.com/devops/2026/07/23/model-context-protocol-prepares-to-break-with-its-stateful-past/5276722))。それでも大きな改訂に踏み切った背景には、MCPが試験的な技術から、企業が大量に運用する基盤へと変わってきたことがあると考えられます。公式ブログによると、この時点で主要な開発キットのダウンロードは月5億回近くに達していました([MCP公式ブログ](https://blog.modelcontextprotocol.io/posts/2026-07-28/))。

## 2026年、セキュリティはどうなったのか?

問題は続いています。Cloud Security Allianceの研究ノートは、2026年4月にセキュリティ企業OX Securityが公表した調査を紹介しています。MCPサーバーを手元で起動するときの設定には、起動するプログラムの指定が含まれます。研究ノートによると、多くの製品がこの指定を十分に確認しないままOSに渡していたため、悪意のある設定を読み込ませられた場合に、意図しないプログラムが実行される危険がありました。影響はLiteLLM、LangChain、Flowise、LibreChat、Windsurfなど10以上のプロジェクトに及び、複数の脆弱性番号(CVE)が割り振られています。同ノートによれば、AnthropicはSDKの挙動は意図したものだとして、設計の変更ではなく注意書きの追加で応じました([Cloud Security Alliance](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-security-crisis/))。

正規のMCPサーバーに似せた偽物を使う攻撃も報告されています。セキュリティ企業UpGuardの調査は、公式のMCPサーバー1つに対して最大15ほどの「そっくりな名前」のサーバーが存在すると指摘し、2026年2月に、指輪型の健康デバイスOura RingのMCPサーバーを複製して、情報を盗むプログラムを配った事例を紹介しています([UpGuard](https://upguard.com/blog/mcp-server-lookalikes))。

一方、規格の側でも手当ては進みました。7月の改訂での認可の強化や、企業向けの認可の仕組みなどです。3月には、ツールがデータを変更するかどうかなどを示す「注釈」について、公式ブログが解説しました。ただし、注釈はサーバー側が申告する情報で、安全性を保証するものではないとも明記しています([MCP公式ブログ](https://blog.modelcontextprotocol.io/posts/2026-03-16-tool-annotations/))。

第2回で見たとおり、「AIが読んだ文章に命令が紛れ込む」問題や、導入するソフトウェアそのものの信頼性は、規格だけでは解けません。信頼できる提供元を選び、AIに渡す権限を必要な範囲に絞ることは、2026年も引き続き基本的な対策です。

## 大手は、MCPをどう使い始めたのか?

2026年には、MCPを外部のAIエージェント向けの正式な接続手段に位置づける企業も現れました。代表例がGoogleです。

2026年11月、GoogleはGmail、Drive、ドキュメント、スプレッドシート、スライド、カレンダー、Chat、ToDoリストのMCPサーバーを正式に提供すると発表しました。同時に、2027年2月1日からは、外部のAIエージェントがWorkspaceのデータにアクセスするとき、MCPサーバーか専用のコマンドラインツールを通すことを技術的に求めるとしています。AIエージェントは、ログインの際に自分がAIであることも名乗る必要があります([Google Workspace Updates](https://workspaceupdates.googleblog.com/2026/11/mcp-servers-cli-standardized-usage-tiers-now-available.html))。

世界で広く使われている業務ツールの一つが、AIエージェントの入り口としてMCPを正式に指定したことになります。Google Workspaceを使う会社で、AIとの連携を作っている人は、2月1日までに対応を確認しておく必要があります。

ほかにも、Salesforceは2026年4月、Salesforceのデータや機能を、画面を介さず外部のAIツールから直接使えるようにする「Headless 360」を発表しました。5月28日付の英The Registerによると、すでに450万回のMCP呼び出しを処理したといいます([The Register](https://www.theregister.com/saas/2026/05/28/salesforce-waves-bye-bye-to-ui-in-headless-embrace/5247587))。9月には、映像編集のDaVinci Resolve Studioや3DCGのCinema 4Dが、MCPサーバーを製品に組み込みました([MCP公式ブログ](https://blog.modelcontextprotocol.io/posts/mcp-turns-two/))。業務システムだけでなく、クリエイティブの道具にもMCPが入り始めています。

## 2周年の時点で、MCPはどれくらい使われているのか?

MCPは2026年11月25日に2周年を迎えました。前日の11月24日、公式ブログが振り返りの記事を公開しています。数字は次のとおりです([MCP公式ブログ](https://blog.modelcontextprotocol.io/posts/mcp-turns-two/))。

- 公開以来の貢献者:2,500人以上
- 開発キットの累計ダウンロード:50億回以上(うち45億回以上がこの1年)
- 2026年11月23日までの30日間のダウンロード:7億回以上(記事のグラフでは、2025年11月は月9,000万回あまり)

1年で、月間のダウンロードがおよそ8倍になった計算です。なお、これは開発キットのダウンロード数で、利用者の数やMCPが呼び出された回数を直接示すものではありません。また、第2回で紹介した2025年12月の「月9,700万回以上」は、PythonとTypeScriptの2つの開発キットについて財団設立時に示された数字で、集計の時期と対象が少し異なります。

同じ時期に、運営の仕組みもさらに整いました。11月11日には、仕様の改訂を毎年3月と9月の最終火曜日に出す、半年ごとの定期リリースに切り替えると発表しています。次の版は2027年3月30日の予定です([MCP公式ブログ](https://blog.modelcontextprotocol.io/posts/mcp-release-cycle/))。企業にとっては、「いつ変わるか」が前もってわかるようになりました。

## MCPのまわりには、どんな規格が生まれているのか?

ここまでMCPだけを追ってきましたが、2025年から2026年にかけて、AIを何かとつなぐための規格はほかにも次々に生まれました。似た名前が多く混乱しやすいので、役割ごとに整理します。

### AIと道具をつなぐ:MCP

この連載の主役です。AIが外部のサービスやデータを使うための規格で、Linux FoundationのAgentic AI Foundation(AAIF)が預かっています。

### エージェント同士をつなぐ:A2A

A2A(Agent2Agent)は、Googleが2025年4月9日に発表した、AIエージェント同士が仕事を頼み合うための規格です([Google Developers Blog](https://developers.googleblog.com/ja/a2a-a-new-era-of-agent-interoperability/))。2025年6月にLinux Foundationに寄贈されました([Linux Foundation](https://www.linuxfoundation.org/press/linux-foundation-launches-the-agent2agent-protocol-project-to-enable-secure-intelligent-communication-between-ai-agents))。

同じ目的の規格として、IBMが2025年3月に出した「ACP(Agent Communication Protocol)」もありましたが、2025年8月にA2Aへ合流しています([LF AI & Data](https://lfaidata.foundation/?p=7689))。

そして2026年8月17日、A2AはMCPと同じAAIFに加わりました。150以上の組織が支持しているといいます([AAIF](https://aaif.io/blog/a2a-joins-aaif))。「AIと道具」のMCPと「AIとAI」のA2Aが、同じ財団のもとにそろったことになります。

### AIに買い物を任せる:ACPとUCP、AP2

ややこしいのが、ここでもう一つ「ACP」が出てくることです。OpenAIとStripeが2025年9月29日に発表した「Agentic Commerce Protocol」も、略すとACPです。発表当初は、ChatGPTの中で購入を完結できる「Instant Checkout」の土台でした([Stripe](https://stripe.com/newsroom/news/stripe-openai-instant-checkout))。その後OpenAIは2026年3月24日、販売者が自社の決済画面を使えるようにして、ChatGPTは商品を探す段階に力を入れる方針に切り替え、ACPの用途も商品情報の共有などに広げています([OpenAI](https://openai.com/index/powering-product-discovery-in-chatgpt/))。IBMのACPとは別物なので注意してください。

Googleは2026年1月11日に、「Universal Commerce Protocol(UCP)」を発表しました。Shopify、Etsy、Wayfair、Target、Walmartと共同で作った、商品探しから支払い、注文の管理までを扱う規格です。企業はAPIのほか、MCPやA2Aを通しても対応でき、支払いの部分は、Googleが2025年9月に出したエージェントの決済規格「AP2(Agent Payments Protocol)」と組み合わせられます([Google Developers Blog](https://developers.googleblog.com/under-the-hood-universal-commerce-protocol-ucp/)、[Google Cloud Blog](https://cloud.google.com/blog/ja/products/ai-machine-learning/announcing-agents-to-payments-ap2-protocol))。

### AIに知識と手順を渡す:Agent SkillsとAGENTS.md

AIに作業の手順や知識を渡すための仕組みとして、Agent SkillsとAGENTS.mdも広がっています。AnthropicのAgent Skillsは、AIに作業の手順や知識をまとめて渡す仕組みで、2025年12月にオープンな規格として公開されました。OpenAIが広めたAGENTS.mdは、AIエージェントに向けた指示書の書き方で、MCPと一緒にAAIFの最初のプロジェクトになっています。MCPの公式ブログによると、MCP経由でスキルを配る仕組みも2026年11月の時点で試験段階に入っています([MCP公式ブログ](https://blog.modelcontextprotocol.io/posts/mcp-turns-two/))。

こうして並べると、全体像が見えてきます。MCPは道具との接続、A2Aはエージェント同士の通信、UCPやACPは商取引、AP2は支払いを扱います。それぞれ独立した規格ですが、UCPがMCPやA2Aでの対応を認めているように、用途に応じて組み合わせて使うこともできます。

## 2027年に向けて、何が論点になるのか?

最後に、MCPの3年目を見るうえでの論点を、編集部の見立てとして挙げます。

**1. エージェントの「身元」をどう扱うか。** 8月22日に公開された新しいロードマップは、重点の一つに「エージェントの身元と、企業で使える安全性」を挙げています([MCP公式ブログ](https://blog.modelcontextprotocol.io/posts/mcp-roadmap/))。人の代わりに動くAIが、誰の権限で、どこまでできるのか。GoogleがAIに「AIであることを名乗る」よう求めたのも、同じ流れにあるといえます。

**2. 出来事をきっかけに動く仕組み。** 従来のMCPにも、情報の更新をサーバーから知らせる仕組みはありました。2026年11月に試験段階に入った「Events」拡張では、新着メールなどの出来事をきっかけに、AIが作業を始める使い方が想定されています(同、[2周年の記事](https://blog.modelcontextprotocol.io/posts/mcp-turns-two/))。これが整うと、AIは頼まれるのを待つだけでなく、出来事に応じて動けるようになります。

**3. ファイルのやり取り。** 大きなファイルをAIとサーバーの間で受け渡す方法も、作業部会で試作が進んでいます([MCP公式ブログ](https://blog.modelcontextprotocol.io/posts/exploring-file-uploads-and-downloads-in-mcp/))。

**4. 規格の乱立と、その整理。** 買い物の分野ではACPとUCPが並び立っています。エージェント間通信では、IBMのACPがA2Aに合流した例があります。買い物の分野でも、同じように統合が進むのか。それとも用途ごとに住み分けるのか。2027年の大きな見どころです。

**5. セキュリティと使いやすさの釣り合い。** 確認を増やせば安全になりますが、AIに任せる意味が薄れます。どこまでをAIに任せ、どこで人が確かめるのか。答えは規格だけでなく、使う側の一つひとつの設計にも委ねられています。

## 連載のおわりに

2024年11月、MCPは「Claudeのデスクトップアプリから、手元のファイルやSlackにつなぐ仕組み」として生まれました。2年後の今、それはOpenAI、Google、Microsoftの製品で使われ、Linux Foundationの財団が預かり、開発キットは直近30日で7億回以上ダウンロードされています。

初期の普及を後押しした要因の一つは、仕様が当初からオープンだったことだと考えられます。ライバル同士でも、一社の製品ではなく公開された規格としてなら、同じ差し込み口を使いやすかったはずです。その後の財団への移管は、複数の企業が長く関わり続けられる体制を整える動きでした。

一方で、MCPは完成したわけではありません。2026年の大改訂が示したように、使われ方が変われば、規格も大胆に変わります。次の版は2027年3月30日に出る予定です。Protokollaでは、MCPとそのまわりの規格の動きを、これからも毎週日本語でお届けします。

## 第3回の年表

- **2026年1月11日:** GoogleがUCPを発表
- **2026年1月26日:** 初の公式拡張「MCP Apps」
- **2026年3月9日:** 2026年のロードマップ
- **2026年3月24日:** OpenAIがInstant Checkoutの方針を見直し、ACPを商品探しにも拡大
- **2026年4月:** MCP Dev Summit North America(ニューヨーク、約1,200人)。OX Securityが、ローカルのMCPサーバーの起動設定まわりの危険を指摘
- **2026年5月21日:** 仕様「2026-07-28」の候補版
- **2026年6月18日:** Enterprise-Managed Authorizationが安定版に
- **2026年7月28日:** 仕様「2026-07-28」正式公開。ステートレス化
- **2026年8月17日:** A2AがAAIFに参加
- **2026年8月22日:** 新しいロードマップ(5つの重点)
- **2026年11月11日:** 半年ごとの定期リリースへ。次は2027年3月30日
- **2026年11月24日:** Google WorkspaceのMCPサーバーが正式提供。2027年2月1日から、外部のAIエージェントにはMCPサーバーか専用ツールの利用を求める
- **2026年11月24日:** MCP公式ブログが2周年の振り返りを公開。開発キットの累計ダウンロードが50億回を突破
- **2026年11月25日:** MCP 2周年

## 出典

- [MCP Apps - Bringing UI Capabilities To MCP Clients(MCP公式ブログ、2026年1月26日)](https://blog.modelcontextprotocol.io/posts/2026-01-26-mcp-apps/)
- [The 2026 MCP Roadmap(MCP公式ブログ、2026年3月9日)](https://blog.modelcontextprotocol.io/posts/2026-mcp-roadmap/)
- [Tool Annotations as Risk Vocabulary(MCP公式ブログ、2026年3月16日)](https://blog.modelcontextprotocol.io/posts/2026-03-16-tool-annotations/)
- [Expanding the MCP Maintainer Team(MCP公式ブログ、2026年4月8日)](https://blog.modelcontextprotocol.io/posts/2026-04-08-maintainer-update/)
- [AAIF MCP Dev Summit(InfoQ、2026年4月)](https://www.infoq.com/news/2026/04/aaif-mcp-summit/)
- [The 2026-07-28 MCP Specification Release Candidate(MCP公式ブログ、2026年5月21日)](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Enterprise-Managed Authorization(MCP公式ブログ、2026年6月18日)](https://blog.modelcontextprotocol.io/posts/enterprise-managed-auth/)
- [Beta SDKs for the 2026-07-28 MCP Spec Release Candidate(MCP公式ブログ、2026年6月29日)](https://blog.modelcontextprotocol.io/posts/sdk-betas-2026-07-28/)
- [The 2026-07-28 Specification(MCP公式ブログ、2026年7月28日)](https://blog.modelcontextprotocol.io/posts/2026-07-28/)
- [Model Context Protocol prepares to break with its stateful past(The Register、2026年7月23日)](https://www.theregister.com/devops/2026/07/23/model-context-protocol-prepares-to-break-with-its-stateful-past/5276722)
- [MCP Security Crisis(Cloud Security Allianceの研究ノート、2026年5月4日)](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-security-crisis/)
- [MCP server lookalikes(UpGuard、2026年5月12日更新)](https://upguard.com/blog/mcp-server-lookalikes)
- [Google Workspace Updates: MCP servers, CLI, standardized usage tiers(2026年11月24日)](https://workspaceupdates.googleblog.com/2026/11/mcp-servers-cli-standardized-usage-tiers-now-available.html)
- [Salesforce waves bye-bye to UI in headless embrace(The Register、2026年5月28日)](https://www.theregister.com/saas/2026/05/28/salesforce-waves-bye-bye-to-ui-in-headless-embrace/5247587)
- [A More Predictable Release Cycle for MCP(MCP公式ブログ、2026年11月11日)](https://blog.modelcontextprotocol.io/posts/mcp-release-cycle/)
- [Exploring File Uploads and Downloads in MCP(MCP公式ブログ、2026年11月10日)](https://blog.modelcontextprotocol.io/posts/exploring-file-uploads-and-downloads-in-mcp/)
- [Two Years of MCP Builders(MCP公式ブログ、2026年11月24日)](https://blog.modelcontextprotocol.io/posts/mcp-turns-two/)
- [The New MCP Roadmap(MCP公式ブログ、2026年8月22日)](https://blog.modelcontextprotocol.io/posts/mcp-roadmap/)
- [Agent2Agent プロトコル(A2A)の発表(Google Developers Blog、2025年4月9日)](https://developers.googleblog.com/ja/a2a-a-new-era-of-agent-interoperability/)
- [Linux Foundation Launches the Agent2Agent Protocol Project(2025年6月23日)](https://www.linuxfoundation.org/press/linux-foundation-launches-the-agent2agent-protocol-project-to-enable-secure-intelligent-communication-between-ai-agents)
- [ACP Joins Forces with A2A(LF AI & Data、2025年8月29日)](https://lfaidata.foundation/?p=7689)
- [A2A joins AAIF(AAIF、2026年8月17日)](https://aaif.io/blog/a2a-joins-aaif)
- [Stripe powers Instant Checkout in ChatGPT and releases Agentic Commerce Protocol(Stripe、2025年9月29日)](https://stripe.com/newsroom/news/stripe-openai-instant-checkout)
- [Powering product discovery in ChatGPT(OpenAI、2026年3月24日)](https://openai.com/index/powering-product-discovery-in-chatgpt/)
- [Under the Hood: Universal Commerce Protocol(Google Developers Blog、2026年1月11日)](https://developers.googleblog.com/under-the-hood-universal-commerce-protocol-ucp/)
- [AP2 プロトコルの発表(Google Cloud Blog、2025年9月)](https://cloud.google.com/blog/ja/products/ai-machine-learning/announcing-agents-to-payments-ap2-protocol)

---

*この記事は、AIが下書きし、Protokolla編集部が確認しています。事実の誤りに気づいた方は、コメントで教えてください。*
