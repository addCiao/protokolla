# MCPの2年史 第1回:誕生 ── AIが「つながらなかった」時代と、2024年11月25日

**ひとことで言うと:** MCP(Model Context Protocol)は、AIとアプリやデータをつなぐ方法を、ひとつの共通ルールにまとめた規格です。2024年11月25日にAnthropicが公開し、それから約4か月半の間に、Microsoft、OpenAI、Googleが相次いで対応を始めるか、対応の方針を表明しました。第1回では、MCPが生まれる前に何が問題だったのか、どうやって生まれ、なぜ競合まで乗ってきたのかを、一次情報をもとにたどります。

---

## この連載について

「MCP」という言葉を目にする機会が、この1年で一気に増えました。ClaudeやChatGPTの「コネクタ」、GoogleやMicrosoftの発表、企業のAI導入の資料。では、MCPはいつ、誰が、どんな課題を解決するために作ったのでしょうか。

Protokolla編集部では、公式の発表、仕様書、各社のブログをもとに、MCPの最初の2年を3回に分けてまとめました。

- **第1回 誕生(2024年夏〜2025年4月):** なぜ必要だったのか。発表と、競合が対応するまで(この記事)
- **第2回 標準になるまで(2025年4月〜12月):** リモート接続の普及、安全性の課題、公式レジストリ、中立な財団への移管
- **第3回 2026年の今と、これから:** 最大の仕様変更、A2Aや買い物の規格など周辺の動き、残っている課題

日付と数字には、できるかぎり公式の発表へのリンクをつけています。報道だけが出典のものは「報道によると」と書き分けました。

なお、この連載では、与えられた目的に沿って、必要な情報を調べたり外部のサービスを操作したりするAIを「AIエージェント」と呼びます。

## MCPが生まれる前、AIは何に困っていたのか?

2023年から2024年にかけて、AIの「頭のよさ」は急速に上がりました。ところが、仕事で使おうとすると、すぐに壁にぶつかります。社内のファイルやチャットの履歴、顧客データをAIに参照させるには、多くの場合、サービスごとに連携の仕組みを用意する必要があったのです。

AnthropicはMCPの発表文で、企業のデータが部署ごとに分かれていたり、古い業務システムの中にあったりするため、最も高性能なAIでさえデータから切り離されている、と指摘しました。新しいデータ源をつなぐたびに個別の開発が必要で、つながったシステムを広げていくのが難しい、というのです([Anthropic](https://www.anthropic.com/news/model-context-protocol))。

これはよく「N×M問題」と呼ばれます。AIアプリがN個、つなぎたいサービスがM個あると、組み合わせの数だけ連携を作らなければなりません。たとえばAIアプリが5つ、サービスが20個なら、最大で100通りです。

解決しようとした先行例はありました。OpenAIは2023年3月にChatGPTのプラグインを([OpenAI](https://openai.com/index/chatgpt-plugins/))、同年6月にAIが外部の機能を呼び出せる「関数呼び出し(function calling)」を発表しています([OpenAI](https://openai.com/index/function-calling-and-other-api-updates/))。ただ、これらはOpenAIの製品のための仕組みで、ほかの会社のAIでそのまま使えるものではありませんでした。

必要だったのは、どのAIからでも、どのサービスにでも同じ方法でつなげる「共通の差し込み口」でした。

## 誰が、どうやってMCPを作ったのか?

MCPを作ったのは、Anthropicのエンジニアであるデビッド・ソリア・パラ(David Soria Parra)さんと、ジャスティン・スパー=サマーズ(Justin Spahr-Summers)さんの2人です([Anthropic](https://www.anthropic.com/news/model-context-protocol))。

MCPの公式ブログによると、始まりは2024年の夏でした。ソリア・パラさんがスパー=サマーズさんにプロトコルの案を持ちかけたのが最初だといいます([MCP公式ブログ「Two Years of MCP Builders」](https://blog.modelcontextprotocol.io/posts/mcp-turns-two/))。

発想のもとになったのは、ソフトウェア開発の世界にあった前例です。MCPの仕様書は、「Language Server Protocol(LSP)から一部着想を得ている」と書いています([MCP仕様](https://modelcontextprotocol.io/specification/2025-11-25))。

LSPは、プログラムを書くためのエディタ(VS Codeなど)と、プログラミング言語ごとの補完やエラー表示の機能をつなぐ共通ルールです。LSPが広まる前は、「エディタの数 × 言語の数」だけ対応を作る必要がありました。共通ルールができたことで、言語側は一度作れば多くのエディタで動き、エディタ側も一度対応すれば多くの言語を扱えるようになりました。

MCPがやろうとしたのは、これをAIの世界でやることです。AIアプリ側がMCPに対応すれば、同じ方式に対応した多くのサービスと、共通の仕組みで連携できます。サービス側も一度MCPで作れば、MCPに対応した複数のAIから使ってもらえます。先ほどの例なら、5つのAIアプリと20のサービスがそれぞれ共通の規格に対応すればよいので、単純化すると100通りの個別開発が25の対応で済む、という考え方です。

## 2024年11月25日に、何が発表されたのか?

2024年11月25日、AnthropicはMCPをオープンソースとして公開しました([Anthropic](https://www.anthropic.com/news/model-context-protocol))。公開されたのは3つです。

1. **MCPの仕様と、開発者向けの開発キット(SDK)**
2. **Claudeのデスクトップアプリでの対応:** 自分のパソコンで動かすMCPサーバーに、Claudeからつなげるようになった
3. **MCPサーバーの見本集:** Google Drive、Slack、GitHub、Git、Postgres(データベース)、Puppeteer(ブラウザ操作)など、よく使われるサービス向けのものをオープンソースで公開

最初から協力企業もいました。決済のBlockと、営業データのApolloはすでにMCPを組み込んでおり、開発ツールのZed、Replit、Codeium、Sourcegraphも対応を進めていると発表されています。BlockのCTO、ダンジ・R・プラサンナ(Dhanji R. Prasanna)さんは「MCPのようなオープンな技術は、AIを現実のアプリケーションにつなぐ橋だ」とコメントしました([Anthropic](https://www.anthropic.com/news/model-context-protocol))。

ちなみに、仕様の最初の版は「2024-11-05」という名前です([MCP仕様 2024-11-05](https://modelcontextprotocol.io/specification/2024-11-05))。MCPの仕様は、バージョン番号ではなく日付で呼ぶ決まりになっていて、このあと「2025-03-26」「2025-06-18」と続いていきます。

## 最初のMCPは、どんな仕組みだったのか?

技術の細部に入りすぎない範囲で、骨格だけ押さえておきます。

MCPには3つの登場人物がいます。

- **ホスト:** 人が使うAIアプリ(Claudeのデスクトップアプリなど)
- **クライアント:** ホストの中で、MCPサーバーとのやり取りを受け持つ部分
- **サーバー:** AIアプリからの依頼を受け取り、外部のサービスやファイルに取り次ぐプログラム(「Slack用のMCPサーバー」など)。自分のパソコンで動くものも、サービスを提供する会社が運営するものもあります

サーバーがAIに差し出せるものは、大きく3種類と決められました。

- **ツール:** AIが実行できる操作。「メールを送る」「表に1行足す」など
- **リソース:** AIが読める情報。ファイルの中身やデータベースの記録など
- **プロンプト:** よく使う指示のひな形

依頼や返答の書き方には、JSON-RPC 2.0という以前からある共通の書式が採用されました。そのメッセージを届ける方法として、同じパソコンの中でやり取りする方式と、ネットワークを通じてやり取りする方式の2つが用意されています([MCP仕様 2024-11-05](https://modelcontextprotocol.io/specification/2024-11-05))。

発表時にAnthropicが提供したClaudeのデスクトップアプリが対応していたのは、前者、つまり同じパソコンで動くMCPサーバーにつなぐ使い方でした。発表文でも、企業が本番で使えるリモートのサーバーを作るための道具は「これから」とされていました([Anthropic](https://www.anthropic.com/news/model-context-protocol))。

つまり最初のMCPは、開発者が自分のパソコンで試すところから始まった、まだ小さな仕組みだったのです。

## 2025年3月、なぜ流れが一気に変わったのか?

発表からしばらくは、使い手の中心は開発者でした。風向きが変わったのは2025年3月です。この月に、3つの出来事が重なりました。

### 1つ目:Microsoftが業務向け製品で対応した(3月19日)

Microsoftは、業務用のAIエージェントを作るサービス「Copilot Studio」でMCPに対応したと発表しました([Microsoft Copilot Blog](https://www.microsoft.com/en-us/microsoft-copilot/blog/copilot-studio/introducing-model-context-protocol-mcp-in-copilot-studio-simplified-integration-with-ai-apps-and-agents/))。当初は一部の環境で使えるプレビューでしたが、大手IT企業の業務向け製品がMCPを取り込んだ、初期の代表例です。

### 2つ目:ネット越しの接続と許可の手続きが整った(3月26日)

仕様の2つ目の版「2025-03-26」が出ました。主な変更は4つあります([変更履歴](https://modelcontextprotocol.io/specification/2025-03-26/changelog))。

- **OAuth 2.1にもとづく認可の仕組み:** 「このAIに、私のアカウントのこの範囲だけ触らせる」という許可を、標準的な方法で出せるようになった
- **Streamable HTTPという新しい通信方式:** 最初の版のネットワーク越しの方式を置き換え、より柔軟にした
- **複数の依頼をまとめて送る機能(JSON-RPCのバッチ):** ただし、次の版で取り除かれる
- **ツールの注釈:** そのツールが「読むだけ」なのか「データを壊しうる」のかなど、性質を書き添えられるようにした

ネットワーク越しの接続そのものは、初版から可能でした。この改訂で通信方式が見直され、アクセスを許可する手続きも標準化されたことで、MCPサーバーをサービスを提供する会社の側に置き、利用者はURLを登録してログインするだけでつなぐ、という使い方がしやすくなりました。のちに各社の「コネクタ」として広まる使い方の土台は、この版で整ったといえます。ツールの注釈は、第3回で安全性の話としてもう一度登場します。

### 3つ目:OpenAIが採用した(3月26日)

そして同じ日、OpenAIのサム・アルトマン(Sam Altman)CEOがXに投稿しました。TechCrunchによると、アルトマン氏は次のように述べています。

> 「MCPは多くの人に支持されています。私たちの製品全体で対応を進められることをうれしく思います」(People love MCP and we are excited to add support across our products. 編集部訳)

報道によると、MCPはこの日からOpenAIのエージェント開発キット(Agents SDK)で使えるようになり、ChatGPTのデスクトップアプリとResponses APIへの対応も予告されました([TechCrunch](https://techcrunch.com/2025/03/26/openai-adopts-rival-anthropics-standard-for-connecting-ai-models-to-data/)、[OpenAI Agents SDKのドキュメント](https://openai.github.io/openai-agents-python/mcp/))。

AIの開発で激しく競っている2社のうち一方が、もう一方の作った規格を採用したのです。ここで、MCPは「Anthropicの規格」から「業界の共通語の候補」に変わりました。

## Googleまで加わったのは、いつか?

2週間後の2025年4月9日、TechCrunchによると、Google DeepMindのデミス・ハサビス(Demis Hassabis)CEOが、GeminiのモデルとSDKでMCPに対応する方針をXで表明しました。具体的な時期は示されませんでした([TechCrunch](https://techcrunch.com/2025/04/09/google-says-itll-embrace-anthropics-standard-for-connecting-ai-models-to-data/)、[デミス・ハサビス氏の投稿](https://x.com/demishassabis/status/1910107859041271977))。

これで、Anthropic、OpenAI、Google、Microsoftという、主要なAIの作り手がそろってMCPに乗ることになりました。発表から約4か月半のことです。

この頃、MCPはよく「AIのUSB-C」にたとえられるようになります。公式サイトも、MCPを「AIアプリのためのUSB-Cポートのようなもの」と説明しています([MCP公式サイト](https://modelcontextprotocol.io/docs/getting-started/intro))。米Ars Technicaは2025年4月1日、「激しく競うライバル同士をまとめつつある、AIの新しいUSB-C」と見出しをつけました([Ars Technica](https://arstechnica.com/information-technology/2025/04/mcp-the-new-usb-c-for-ai-thats-bringing-fierce-rivals-together/))。

なお、ハサビス氏の表明と同じ4月9日、Google Cloudは「A2A(Agent2Agent)」という別のプロトコルも発表しています([Google Developers Blog](https://developers.googleblog.com/ja/a2a-a-new-era-of-agent-interoperability/))。MCPが「AIと道具」をつなぐのに対し、A2Aは「AIエージェント同士」をつなぐための規格です。両者の関係は、第3回で詳しく扱います。

## なぜMCPは、ここまで速く広がったのか?

ここからは、事実をふまえた編集部の見立てです。

**1. 最初からオープンだった。** MCPは公開初日から仕様も開発キットもオープンソースで、誰でも使え、誰でも提案できました。競合他社にとって「Anthropicの製品に乗る」のではなく、「公開された規格に乗る」と説明できたことは大きかったと考えられます。

**2. 小さく、すぐ試せた。** 仕組みは、ツール・リソース・プロンプトの3種類と、以前からある書式の組み合わせです。見本のサーバーや開発キットが初日から公開されていたため、開発者が小規模な連携を試しやすい環境が整っていました。

**3. 前例があった。** LSPが、同じ考え方で「組み合わせの爆発」を解いた実績がありました。開発者にとって、MCPの狙いは理解しやすいものだったはずです。

**4. タイミングが合った。** 2025年は、AIが答えるだけでなく作業もする「AIエージェント」が本格的に使われ始めた年です。エージェントには道具が要ります。MCPは、その需要が高まる時期に、ちょうど使える形で置かれていました。

一方で、この時点のMCPには大きな宿題も残っていました。ネット越しにつなぐなら、誰に何を許すのか。悪意のあるサーバーが混ざったらどうするのか。Anthropic一社が持つ規格のままでいいのか。第2回は、こうした宿題に向き合った2025年の後半を追います。

## 第1回の年表

- **2024年夏:** ソリア・パラさんとスパー=サマーズさんがプロトコルの構想を始める
- **2024年11月25日:** AnthropicがMCPをオープンソースで公開(仕様は「2024-11-05」版)。開発キット、Claudeデスクトップ対応、見本サーバー集
- **2025年3月19日:** MicrosoftがCopilot StudioでMCPに対応(プレビュー)
- **2025年3月26日:** 仕様「2025-03-26」版。OAuth 2.1の認可、Streamable HTTP、ツールの注釈など
- **2025年3月26日:** OpenAIがMCP採用を表明。Agents SDKで提供開始
- **2025年4月9日:** Google DeepMindがGeminiでのMCP対応方針を表明。同日、Google CloudがA2Aを発表

## 次回予告

第2回「標準になるまで」では、2025年4月から12月を扱います。Claudeの「インテグレーション」とリモート接続の普及、Windowsへの組み込みの発表、相次いだセキュリティの問題、公式レジストリの誕生、ChatGPTのアプリ、そしてAnthropicがMCPをLinux Foundation傘下の財団に移した12月9日の発表までをたどります。

## 出典

- [Introducing the Model Context Protocol(Anthropic、2024年11月25日)](https://www.anthropic.com/news/model-context-protocol)
- [Two Years of MCP Builders(MCP公式ブログ、2026年11月24日)](https://blog.modelcontextprotocol.io/posts/mcp-turns-two/)
- [ChatGPT plugins(OpenAI、2023年3月23日)](https://openai.com/index/chatgpt-plugins/)
- [Function calling and other API updates(OpenAI、2023年6月13日)](https://openai.com/index/function-calling-and-other-api-updates/)
- [MCP仕様 2024-11-05](https://modelcontextprotocol.io/specification/2024-11-05)
- [MCP仕様 2025-03-26 変更履歴](https://modelcontextprotocol.io/specification/2025-03-26/changelog)
- [MCP仕様 2025-11-25(LSPへの言及)](https://modelcontextprotocol.io/specification/2025-11-25)
- [Introducing Model Context Protocol in Copilot Studio(Microsoft、2025年3月19日)](https://www.microsoft.com/en-us/microsoft-copilot/blog/copilot-studio/introducing-model-context-protocol-mcp-in-copilot-studio-simplified-integration-with-ai-apps-and-agents/)
- [OpenAI adopts rival Anthropic's standard(TechCrunch、2025年3月26日)](https://techcrunch.com/2025/03/26/openai-adopts-rival-anthropics-standard-for-connecting-ai-models-to-data/)
- [OpenAI Agents SDK: MCP](https://openai.github.io/openai-agents-python/mcp/)
- [Google says it'll embrace Anthropic's standard(TechCrunch、2025年4月9日)](https://techcrunch.com/2025/04/09/google-says-itll-embrace-anthropics-standard-for-connecting-ai-models-to-data/)
- [デミス・ハサビス氏の投稿(2025年4月9日)](https://x.com/demishassabis/status/1910107859041271977)
- [What is the Model Context Protocol (MCP)?(MCP公式サイト)](https://modelcontextprotocol.io/docs/getting-started/intro)
- [MCP: The new "USB-C for AI"(Ars Technica、2025年4月1日)](https://arstechnica.com/information-technology/2025/04/mcp-the-new-usb-c-for-ai-thats-bringing-fierce-rivals-together/)
- [Agent2Agent プロトコル(A2A)の発表(Google Developers Blog、2025年4月9日)](https://developers.googleblog.com/ja/a2a-a-new-era-of-agent-interoperability/)

---

*この記事は、AIが下書きし、Protokolla編集部が確認しています。事実の誤りに気づいた方は、コメントで教えてください。*
