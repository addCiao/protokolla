# Codex（gpt-6.3-astra / reasoning high / read-only）によるレビュー — 2026-12-18

3本すべてを校閲しました。外部リンク55件のうち53件は本文を確認でき、2件は未確認です。原稿ファイルには一切変更を加えていません。  
最も重要なのは、Google Workspaceの方針、旧仕様の通信方式、セキュリティ事例の説明に関する修正です。  
観点番号は、①事実誤認・出典との不一致、②裏づけ・出典の書き分け、③非エンジニアへの分かりやすさ、④誇張・煽り表現です。

# 重要度A　公開前に修正したい箇所

## 1. Google WorkspaceはMCPに一本化されない

- **ファイル名**　03-now-and-next.md（3行目、65行目、143行目）
- **該当箇所**　「GoogleはWorkspaceへのAIのアクセスをMCPに一本化すると決めました。」
- **問題（①④）**　[Googleの公式発表](https://workspaceupdates.googleblog.com/2026/11/mcp-servers-cli-standardized-usage-tiers-now-available.html)では、Workspace MCPサーバーとWorkspace CLIの2つが認められています。対象も外部のAIエージェントなどに限定されています。63行目の本文は正確ですが、冒頭と結論、年表で意味が変わっています。
- **直し方の案**　「Googleは、外部のAIエージェントがWorkspaceのデータにアクセスする際、MCPサーバーか専用のコマンドラインツールを使うことを義務づけると発表しました。」

## 2. 2025年3月以前にもリモート接続は可能だった

- **ファイル名**　01-birth.md（92行目）
- **該当箇所**　「これで、MCPサーバーを自分のパソコンではなく、サービスを提供する会社の側に置けるようになりました。」
- **問題（①）**　[初版の通信仕様](https://modelcontextprotocol.io/specification/2024-11-05/basic/transports)には、すでにHTTPとSSEを使った通信方式があります。さらに、3月19日のMicrosoftの発表でもSSE対応が明記されています。3月26日に初めて可能になったという説明は誤りです。71行目の説明とも矛盾します。
- **直し方の案**　「ネットワーク越しの接続は初版から可能でした。3月の改訂では、通信方式が見直され、アクセスを許可する手続きも標準化されました。」

## 3. 旧仕様が常時接続を必須としていたという説明は不正確

- **ファイル名**　03-now-and-next.md（38行目）、02-standard.md（131行目）
- **該当箇所**　「一度つないだ回線を、用事が終わるまで切らずに持ち続けるイメージです。」
- **問題（①③）**　通信回線をつないでおくことと、過去のやり取りの状態を管理することが混同されています。[2025年11月版の通信仕様](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports)では、セッションIDの発行は任意です。通信が途中で切れることも想定されています。
- **直し方の案**　「従来のMCPでは、最初に使える機能などを確認し、その後のやり取りに引き継ぐ仕組みがありました。サーバー側でこの情報を管理する場合、処理を複数のサーバーに分散するのが難しくなります。」

## 4. セキュリティの3事例を同じ原因でまとめている

- **ファイル名**　02-standard.md（54行目）
- **該当箇所**　「3つに共通するのは、「AIは読んだ文章に影響される」「AIに渡した権限は、AIを操った人にも渡りうる」という点です。」
- **問題（①③）**　最初の2件はAIを文章で誘導する攻撃ですが、3件目は配布されたプログラム自体に不正な処理が組み込まれた事件です。AIが命令に従うかどうかに関係なく被害が生じます。[Postmark自身の声明](https://postmarkapp.com/blog/information-regarding-malicious-postmark-mcp-package)でも確認できます。
- **直し方の案**　「最初の2件では、AIが読む文章に悪意のある命令が紛れ込んでいました。3件目では、利用者が導入したプログラムそのものに不正な処理が仕込まれていました。AIに何を読ませるかと、どのソフトウェアを信頼するか。両方が問われます。」

## 5. ChatGPTでのMCP対応は2025年秋より前に始まっている

- **ファイル名**　02-standard.md（74行目）
- **該当箇所**　「OpenAIは2025年の秋、ChatGPTそのものでMCPを本格的に使い始めます。」
- **問題（①②）**　[OpenAIの公式リリースノート](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)によると、2025年6月4日にすでにMCPによるカスタムコネクタが提供されています。当初はDeep Research限定でした。この出来事を省くと、9月がChatGPTでの最初の対応だったように読めます。
- **直し方の案**　「ChatGPTでは、6月4日に調査機能『Deep Research』でMCPを使った独自の連携が可能になりました。秋には、その用途が読み取りから書き込み、さらに画面を備えたアプリへと広がります。」年表にも6月4日を追加する。

## 6. MCP以前のAIが社内情報を参照できなかったという断定

- **ファイル名**　01-birth.md（21行目）
- **該当箇所**　「AIは、社内のファイルも、チャットの履歴も、顧客データも見られなかったのです。」
- **問題（①④）**　2023年3月の[OpenAIのプラグイン発表](https://openai.com/index/chatgpt-plugins/)には、組織内の文書やメールなどを検索する仕組みがすでにあります。MCPが解決しようとした中心的な問題は、接続方法が統一されていなかったことです。
- **直し方の案**　「社内のファイルやチャットの履歴、顧客データをAIに参照させるには、多くの場合、サービスごとに連携の仕組みを用意する必要がありました。」

## 7. 周辺規格がすべてMCPの上に成り立つように読める

- **ファイル名**　03-now-and-next.md（107行目）
- **該当箇所**　「多くはMCPと組み合わせて使うことを前提にしています。」
- **問題（①③）**　A2Aは独立したエージェント間通信の規格です。[GoogleのUCP解説](https://developers.googleblog.com/under-the-hood-universal-commerce-protocol-ucp/)でも、API、MCP、A2Aが利用可能な方式として並列に挙げられています。MCPを共通の最下層とする説明は、規格同士の関係を誤解させます。
- **直し方の案**　「MCPは道具との接続、A2Aはエージェント同士の通信、UCPやACPは商取引を扱います。それぞれ独立した規格ですが、用途に応じて組み合わせることもできます。」

## 8. MCPに対応すればすべてのサービスにつながるという保証

- **ファイル名**　01-birth.md（41行目）
- **該当箇所**　「MCPで作られたすべてのサービスにつながる。」
- **問題（①③④）**　実際には、対応する通信方式、認可方式、仕様のバージョン、利用できる機能などが一致する必要があります。[MCP仕様](https://modelcontextprotocol.io/specification/2025-11-25)にも、利用可能な機能を確認する仕組みがあります。
- **直し方の案**　「AIアプリ側がMCPに対応すれば、同じ方式に対応した複数のサービスと、共通の仕組みで連携できます。サービスごとに連携を一から開発する負担が減ります。」

## 9. 2026年7月の改訂でサーバーの状態管理がすべて不要になるわけではない

- **ファイル名**　03-now-and-next.md（40行目）
- **該当箇所**　「台数を増やすだけで大量の利用をさばけます」
- **問題（①④）**　[正式版の発表](https://blog.modelcontextprotocol.io/posts/2026-07-28/)は、アプリケーション自体が状態を保持することは引き続き可能だと明記しています。買い物かごの内容や作業途中のデータなどは別途管理が必要です。サーバーの増設だけで性能が確保できるという保証もありません。
- **直し方の案**　「MCPの通信に伴う状態管理の負担が減り、複数のサーバーに処理を振り分けやすくなりました。」

## 10. 寄贈によって普及したという因果関係が時系列と合わない

- **ファイル名**　03-now-and-next.md（127行目）
- **該当箇所**　「一社のものではないからこそ、ライバル同士が同じ差し込み口を使えたのです。」
- **問題（①②）**　主要な競合各社が採用を表明したのは2025年3〜4月で、財団への寄贈は同年12月です。寄贈が初期の採用を可能にした、という因果関係は成立しません。
- **直し方の案**　「初期の普及を後押しした要因の一つは、仕様が当初から公開されていたことだと考えられます。その後の財団への移管は、複数の企業が長期的に関われる体制を整える動きでした。」

## 11. ツールの注釈が安全性を保証するように読める

- **ファイル名**　03-now-and-next.md（57行目）
- **該当箇所**　「「この操作は読むだけ」「これは取り消せない」といった性質を示す注釈」
- **問題（①③）**　[引用先の公式ブログ](https://blog.modelcontextprotocol.io/posts/2026-03-16-tool-annotations/)が説明しているのは、読み取り専用か、データを破壊的に変更する可能性があるか、といった自己申告の情報です。「取り消せない」とは意味が異なります。また、注釈の正しさは保証されません。記事の公開も7月ではなく3月です。
- **直し方の案**　「3月には、ツールがデータを変更するかどうかなどを示す注釈について、公式ブログが解説しました。ただし、注釈はサーバー側が申告する情報であり、安全性を保証するものではありません。」

## 12. 旧MCPにもサーバーからの通知は存在した

- **ファイル名**　03-now-and-next.md（115行目）
- **該当箇所**　「これまでのMCPは、AIが聞いて、サーバーが答える作りでした。」
- **問題（①③）**　[2025年11月版の仕様](https://modelcontextprotocol.io/specification/2025-11-25/server/resources)にも、情報の更新をサーバーから通知する仕組みがあります。2026年のEvents拡張の新しさが正確に説明されていません。見出しの「AIの側から動き出す」も、通知の起点と一致しません。
- **直し方の案**　「従来も、情報の更新を知らせる仕組みはありました。2026年11月に試験段階に入ったEvents拡張では、新着メールなどの出来事をきっかけに、AIが作業を始める使い方が想定されています。」

## 13. Windowsへの組み込みは提供段階を明記したい

- **ファイル名**　02-standard.md（3行目、21行目）
- **該当箇所**　「Windowsにも組み込まれ」
- **問題（①②）**　2025年5月は対応方針と初期プレビューの発表です。[Microsoftの11月18日の公式発表](https://blogs.windows.com/windowsdeveloper/2025/11/18/ignite-2025-furthering-windows-as-the-premier-platform-for-developers-governed-by-security/)で、WindowsのMCPネイティブサポートが公開プレビューになっています。現在の書き方では、一般提供まで完了した印象があります。
- **直し方の案**　「Microsoftは5月にWindows 11への組み込みを発表し、11月には公開プレビューを開始しました。」年表にも11月18日を追加する。

## 14. MCP Appsの成立を競合2社の仕組みの一本化とするのは不正確

- **ファイル名**　03-now-and-next.md（17行目）
- **該当箇所**　「競合2社がそれぞれ作っていた「AIの中で動くアプリ」の仕組みが、MCPの拡張として一本化されたことになります。」
- **問題（①②）**　[公式の提案文](https://blog.modelcontextprotocol.io/posts/2025-11-21-mcp-apps/)では、MCP-UIの開発者とOpenAI、Anthropicの関係者による共同作業と説明されています。MCP-UIはAnthropic独自の製品ではありません。また、両社の既存の仕組みが全面的に統合されたわけでもありません。
- **直し方の案**　「有志の開発者と複数の企業が取り組んできた画面表示の仕組みに、共通の仕様ができたことになります。」

## 15. 連載内のリンクが仮のまま

- **ファイル名**　02-standard.md（7行目）、03-now-and-next.md（7行目）
- **該当箇所**　`[第1回:誕生](#)`、`[第2回:標準になるまで](#)`
- **問題（①）**　3か所ともリンク先が`#`で、前の記事に移動できません。
- **直し方の案**　noteで各記事を公開した後、実際の記事URLに差し替える。第1回、第2回の次回予告からも後続記事に移動できるようにする。

# 重要度B　情報の信頼性を高める修正

## 16. 競合各社の採用と対応表明を区別する

- **ファイル名**　01-birth.md（3行目、108行目）、02-standard.md（7行目）
- **該当箇所**　「わずか4か月半でOpenAI、Microsoft、Googleが相次いで採用しました。」
- **問題（①②）**　Microsoftは限定的なプレビュー、OpenAIはAgents SDKでの提供開始、Googleは将来の対応表明という違いがあります。[TechCrunchのGoogleに関する記事](https://techcrunch.com/2025/04/09/google-says-itll-embrace-anthropics-standard-for-connecting-ai-models-to-data/)では、実装時期は示されていません。
- **直し方の案**　「公開から約4か月半の間に、Microsoft、OpenAI、Googleが相次いで対応を開始、あるいは対応方針を表明しました。」

## 17. Copilot Studioの「最初の大きな例」に根拠がない

- **ファイル名**　01-birth.md（83行目）
- **該当箇所**　「大手ITの業務向け製品が、他社発の規格を取り込んだ最初の大きな例です。」
- **問題（②④）**　[Microsoftの発表](https://www.microsoft.com/en-us/microsoft-copilot/blog/copilot-studio/introducing-model-context-protocol-mcp-in-copilot-studio-simplified-integration-with-ai-apps-and-agents/)で確認できるのは、Copilot Studioでの初回対応です。業界全体で最初だったという裏づけはありません。提供範囲もプレビュー対象の環境に限られていました。
- **直し方の案**　「大手IT企業の業務向け製品がMCPを取り込んだ、初期の代表例です。当初は一部の環境で利用できるプレビューでした。」

## 18. サム・アルトマン氏の発言の出典を明示する

- **ファイル名**　01-birth.md（96〜100行目）
- **該当箇所**　「みんなMCPが大好きだ。」
- **問題（②④）**　[TechCrunch](https://techcrunch.com/2025/03/26/openai-adopts-rival-anthropics-standard-for-connecting-ai-models-to-data/)の記事内で英語の発言は確認できましたが、Xの原投稿は直接確認できませんでした。「みんな」「大好きだ」は日本語の記事としてやや強い訳です。
- **直し方の案**　「TechCrunchによると、アルトマン氏はXで『MCPは多くの人に支持されています。私たちの製品全体で対応を進められることをうれしく思います』と述べました（編集部訳）。」

## 19. ハサビス氏のXの投稿は直接確認できない

- **ファイル名**　01-birth.md（106行目）
- **該当箇所**　「GeminiのモデルとSDKでMCPに対応するとXで表明しました」
- **問題（②）**　リンク先のXへの直接アクセスは失敗しました。[TechCrunch](https://techcrunch.com/2025/04/09/google-says-itll-embrace-anthropics-standard-for-connecting-ai-models-to-data/)では同じ投稿へのリンクと内容を確認できています。
- **直し方の案**　「TechCrunchによると、Google DeepMindのデミス・ハサビスCEOは4月9日、GeminiのモデルとSDKでMCPに対応する方針をXで表明しました。」

## 20. OpenAIの先行事例にWikipediaを使う必要がない

- **ファイル名**　01-birth.md（27行目）
- **該当箇所**　「Wikipediaにまとめがあります」
- **問題（②）**　記述の内容はWikipediaと一致しています。ただし、2023年の[プラグイン発表](https://openai.com/index/chatgpt-plugins/)と[関数呼び出しの発表](https://openai.com/index/function-calling-and-other-api-updates/)はどちらもOpenAIの一次情報で確認できます。一次情報を中心にたどるという連載方針にも合います。
- **直し方の案**　「OpenAIは2023年3月にChatGPTのプラグインを、6月に外部の機能を呼び出す仕組みを発表しました。」それぞれ公式発表にリンクする。

## 21. 初日のSDKが2言語だったことの出典が不足

- **ファイル名**　01-birth.md（47行目、131行目）
- **該当箇所**　「PythonとTypeScriptの2言語」
- **問題（②）**　[Anthropicの発表文](https://www.anthropic.com/news/model-context-protocol)はSDKの公開を明記していますが、本文では対応言語を列挙していません。誤りとは確認されていませんが、現状のリンクだけでは2言語という限定を裏づけられません。
- **直し方の案**　当時の公式リポジトリやリリース記録を出典に加える。追加できない場合は「MCPの仕様と、開発者向けの開発キット（SDK）」にとどめる。

## 22. 初期の利用実態を数量的に断定している

- **ファイル名**　01-birth.md（73行目）
- **該当箇所**　「発表時点で実際に使われたのは、ほぼ前者でした。」
- **問題（②）**　Anthropicの発表から分かるのは、Claude Desktopがローカル接続に対応していたことです。MCP全体の利用割合までは分かりません。
- **直し方の案**　「発表時にAnthropicが提供したClaudeのデスクトップアプリは、同じパソコンで動くMCPサーバーに対応していました。」

## 23. 偽MCPサーバーの「初」とダウンロード数の範囲

- **ファイル名**　02-standard.md（52行目、143行目）
- **該当箇所**　「削除されるまでに1,643回ダウンロードされていました」
- **問題（①②）**　[The Hacker News](https://thehackernews.com/2025/09/first-malicious-mcp-server-found.html)の1,643回はパッケージ全体の累計です。不正な処理が入った版だけの数字ではありません。また「初」は発見したKoi Security側の主張です。年表ではその留保が落ちています。
- **直し方の案**　「Koi Securityは、実際に配布された悪意あるMCPサーバーを確認した初の事例だとしています。このパッケージの累計ダウンロード数は、各バージョンを合わせて1,643回でした。」

## 24. 研究上の実証と実際の被害を区別する

- **ファイル名**　02-standard.md（46行目）
- **該当箇所**　「AIはその命令に従い、利用者の非公開リポジトリの中身を公開の場所に書き出してしまう」
- **問題（②③）**　[Invariant Labsの報告](https://invariantlabs.ai/blog/mcp-github-vulnerability)は、研究者による攻撃の実証です。必要なアクセス権限や、利用者による操作の許可といった条件があります。実際の被害事件や、必ず発生する現象のように読めます。
- **直し方の案**　「研究者は、AIが公開・非公開の両方の保管場所にアクセスできる条件で、非公開の情報を誤って公開させられることを実証しました。」

## 25. 書き込み時の確認を各社共通の仕様としている

- **ファイル名**　02-standard.md（54行目）
- **該当箇所**　「各社が「書き込みの操作は必ず人が確認する」といった設計を取るようになった」
- **問題（①②）**　[VentureBeatの記事](https://venturebeat.com/dev/openai-adds-powerful-but-dangerous-support-for-mcp-in-chatgpt-dev-mode)が確認しているのは、ChatGPTの開発者モードの初期設定です。同記事には確認の選択を記憶する機能も記載されています。「各社」「必ず」は広げすぎです。
- **直し方の案**　「たとえばChatGPTの開発者モードでは、初期設定で、データを書き換える操作の前に利用者の確認を求める仕組みが採用されました。」

## 26. 財団への寄贈と技術的な意思決定の関係

- **ファイル名**　02-standard.md（111〜113行目）
- **該当箇所**　「中立の場所に移せば、その心配がなくなり、各社が安心して投資できます。」
- **問題（②④）**　[MCP公式ブログ](https://blog.modelcontextprotocol.io/posts/2025-12-09-mcp-joins-agentic-ai-foundation/)では、移管後も技術面の意思決定や日常の運営は従来のメンテナーが担うと明記されています。投資への不安が解消されたことまでは確認できません。
- **直し方の案**　「財団は予算や新規プロジェクトの承認などを担い、仕様を決める仕組みは従来どおり維持されました。特定の企業に左右されにくい運営を目指したものです。」

## 27. Agent Skillsには公式発表が存在する

- **ファイル名**　02-standard.md（115行目、147行目）、03-now-and-next.md（105行目）
- **該当箇所**　「オープンな規格として公開したと報じられています」
- **問題（②）**　2025年12月18日の[Anthropic公式発表](https://claude.com/resources/articles/organization-skills-and-directory)で確認できます。SiliconANGLEの記事だけに依存する必要はありません。
- **直し方の案**　「12月18日、AnthropicはAgent Skillsをオープンな規格として公開しました。」公式発表を出典にし、年表の「（報道）」も削除する。

## 28. 企業向け認可の登場と安定版公開を区別する

- **ファイル名**　03-now-and-next.md（30行目、138行目）
- **該当箇所**　「Enterprise-Managed Authorization」が公開されました。
- **問題（①③）**　[2026年6月18日の発表](https://blog.modelcontextprotocol.io/posts/enterprise-managed-auth/)は安定版になったという発表です。関連する認可拡張は[2025年11月の公式記事](https://blog.modelcontextprotocol.io/posts/2025-11-25-first-mcp-anniversary/)ですでに紹介されており、第2回の94行目にも登場しています。
- **直し方の案**　「2025年11月に紹介された企業向けの認可拡張は、2026年6月18日に安定版となりました。」

## 29. OX Securityの調査結果が成立する条件を補う

- **ファイル名**　03-now-and-next.md（53行目）
- **該当箇所**　「多くの製品で外部から任意のプログラムを実行される入り口になりうる」
- **問題（②③）**　[Cloud Security Allianceの研究ノート](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-security-crisis/)では、攻撃者が設定内容に影響を与えられることが重要な条件です。標準入出力を使うだけで外部から侵入されると誤読される恐れがあります。また、引用先はOX Security自身の発表ではありません。
- **直し方の案**　「Cloud Security Allianceが紹介したOX Securityの調査によると、外部から受け取った設定を十分に確認せずに使う一部の製品では、意図しないプログラムが実行される危険がありました。」

## 30. OECDのページはAI生成の要約

- **ファイル名**　03-now-and-next.md（55行目）
- **該当箇所**　「似た名前の偽MCPサーバーを配る手口も報告され続けています」
- **問題（②）**　[OECD AI Incidents Monitorの該当ページ](https://oecd.ai/en/incidents/2026-04-29-8e04)には、要約がAI生成であること、OECDや加盟国の公式見解ではないことが明記されています。単一の収録事例で「報告され続けています」とするのも強い表現です。
- **直し方の案**　「2026年4月には、正規のMCPサーバーに似せた偽物を使う攻撃も報告されています。」可能なら収録元の調査報告を直接引用する。

## 31. セキュリティ対策の効果を順位づけしている

- **ファイル名**　03-now-and-next.md（57行目）
- **該当箇所**　「2026年も変わらず最も効く対策です。」
- **問題（②④）**　対策を比較したデータがありません。信頼できるサーバーを使用しても問題が生じることは、第2回のGitHubの事例でも示されています。
- **直し方の案**　「信頼できる提供元を選び、AIに渡す権限を必要な範囲に絞ることは、引き続き基本的な対策です。」

## 32. ダウンロード数と実際の利用規模の区別

- **ファイル名**　03-now-and-next.md（69〜77行目、125行目）
- **該当箇所**　「月に7億回ダウンロードされています。」
- **問題（①③）**　[公式の2周年記事](https://blog.modelcontextprotocol.io/posts/mcp-turns-two/)で数字自体は確認できました。対象はSDKであり、2026年11月23日時点の直近30日間の集計です。利用者数やMCPの呼び出し回数ではありません。集計対象の言語にも注記があります。
- **直し方の案**　「2026年11月23日までの30日間に、主要な開発キットのダウンロード数は合計7億回を超えました。これは利用者数を直接示す数字ではありません。」

## 33. Instant Checkoutのその後の方針変更が抜けている

- **ファイル名**　03-now-and-next.md（99行目）
- **該当箇所**　「ChatGPTの中で商品をそのまま買える「Instant Checkout」の土台になっています。」
- **問題（①②）**　[Stripeの2025年9月の発表](https://stripe.com/newsroom/news/stripe-openai-instant-checkout)としては正確です。ただし、[OpenAIは2026年3月24日](https://openai.com/index/powering-product-discovery-in-chatgpt/)に、初期のInstant Checkoutを見直し、販売者自身の決済体験を認め、商品発見に重点を置く方針を発表しています。2026年の現状を扱う記事としては補足が必要です。
- **直し方の案**　「発表当初は、ChatGPT内で購入を完結できるInstant Checkoutの基盤でした。2026年3月には、商品を探す段階にもACPの用途が広げられています。」

## 34. 2周年の記事公開日と記念日が混同されている

- **ファイル名**　03-now-and-next.md（144行目）
- **該当箇所**　「2026年11月24日:** MCP 2周年。」
- **問題（①）**　MCPの公開日は2024年11月25日なので、2周年は2026年11月25日です。24日は[振り返り記事の公開日](https://blog.modelcontextprotocol.io/posts/mcp-turns-two/)です。
- **直し方の案**　「2026年11月24日：MCPの公式ブログが2周年の振り返りを公開。SDKの累計ダウンロード数が50億回を突破」

# 重要度C　読みやすさと記事の品位を高める修正

## 35. 日本語の記事がほとんど存在しないという主張

- **ファイル名**　01-birth.md（9行目）
- **該当箇所**　「通しで説明した日本語の記事はほとんどありません。」
- **問題（②④）**　調査範囲が示されていないため、他媒体との比較を根拠に自記事の価値を主張しているように見えます。王道の技術記事としては不要です。
- **直し方の案**　「では、MCPはいつ、誰が、どんな課題を解決するために作ったのでしょうか。この連載では、その歩みを公開当初からたどります。」

## 36. MCPの発表文の翻訳が非エンジニアには難しい

- **ファイル名**　01-birth.md（23行目）
- **該当箇所**　「情報のサイロやレガシーシステムの奥に閉じ込められている」
- **問題（③）**　サイロとレガシーシステムという、説明を必要とする言葉が導入の段階で重なっています。何が閉じ込められているのかも曖昧です。
- **直し方の案**　「Anthropicは発表文で、企業のデータが部署ごとに分散していたり、古い業務システムの中にあったりするため、高性能なAIでも十分に活用できないと指摘しました。」要約として扱い、かぎ括弧を外す。

## 37. N×M問題の解決を具体的な数字で示したい

- **ファイル名**　01-birth.md（41行目）
- **該当箇所**　「N×Mの組み合わせが、N+Mの対応で済むようになります。」
- **問題（③）**　前段で5つと20個という分かりやすい例を出しているのに、解決後が数式だけになっています。
- **直し方の案**　「先ほどの例なら、5つのAIアプリと20のサービスが、それぞれ共通規格に対応すればよいことになります。単純化すると、100通りの個別開発を25の対応に減らせるという考え方です。」

## 38. MCPサーバーがどこにあるのか分かりにくい

- **ファイル名**　01-birth.md（63行目）
- **該当箇所**　「つなぎたいサービスの側に置く窓口」
- **問題（③）**　直後に自分のパソコンで動かす例が登場するため、サービス提供会社が必ず設置するものなのか、利用者が設置するものなのか分かりにくくなっています。
- **直し方の案**　「AIアプリからの依頼を受け取り、外部サービスやファイルに取り次ぐプログラム。自分のパソコンで動くものも、サービス提供会社が運営するものもあります。」

## 39. 技術用語が一文に集中している

- **ファイル名**　01-birth.md（71行目）
- **該当箇所**　「JSON-RPC 2.0という、昔からある簡素な形式」
- **問題（③）**　JSON-RPC、stdio、HTTP、SSEが短い範囲に登場します。「昔からある簡素な形式」では、それぞれの役割が伝わりません。
- **直し方の案**　「依頼や返答の書き方には、JSON-RPC 2.0という共通の書式を採用しました。そのメッセージを届ける方法として、同じパソコン内で通信する方式と、ネットワークを通じて通信する方式が用意されました。」正式名称は補足に回す。

## 40. エージェントの定義が登場するのが遅い

- **ファイル名**　01-birth.md（83行目、124行目）
- **該当箇所**　「業務用のAIエージェントを作るサービス」
- **問題（③）**　エージェントという言葉の説明が124行目まで出てきません。後半2記事を理解するうえでも重要な概念です。
- **直し方の案**　初出で「与えられた目的に沿って、必要な情報を調べたり、外部のサービスを操作したりするAIを、ここでは『AIエージェント』と呼びます」と説明する。

## 41. 開発者の反応を一律に決めつけている

- **ファイル名**　01-birth.md（120〜124行目）
- **該当箇所**　「開発者は週末に自分用のMCPサーバーを作れました。」
- **問題（②④）**　「週末に」「説明しなくても伝わる」「需要が爆発する直前」という表現が連続します。編集部の見立てと明記されていても、具体的な実例のない断定が続くと説得力が落ちます。
- **直し方の案**　「見本のサーバーや開発キットが初日から公開されていたため、開発者が小規模な連携を試しやすい環境が整っていました。」

## 42. 第2回のタイトルと冒頭がやや扇情的

- **ファイル名**　02-standard.md（1行目、3行目）
- **該当箇所**　「セキュリティの洗礼」「誰もがAIアプリから使うもの」
- **問題（④）**　「洗礼」は読み物的な演出が強く、「誰もが」は利用実態を超えています。「当たり前になり」も同様です。
- **直し方の案**　タイトルは「MCPの2年史 第2回：標準になるまで ── リモート接続の普及、安全性の課題、財団への移管」。冒頭は「2025年、MCPは開発者向けの仕組みから、一般の利用者がAIアプリを通じて使える仕組みへと広がりました。」

## 43. 10社と10サービスは区別したい

- **ファイル名**　02-standard.md（13行目）
- **該当箇所**　「最初の連携先は10社です。」
- **問題（①）**　[Anthropicの公式発表](https://claude.com/blog/integrations)は10のサービスと表現しています。Squareのようにサービス名・ブランド名で列挙されているものもあります。
- **直し方の案**　「当初用意された連携先は10種類です。」

## 44. 認可の説明が専門用語の言い換えにとどまっている

- **ファイル名**　02-standard.md（31行目）
- **該当箇所**　「OAuthの考え方でいう「リソースサーバー」として明確に位置づけた。」
- **問題（③）**　OAuth、リソースサーバー、トークン、RFC 8707が続き、一般読者には何が改善されたのか分かりにくい箇所です。
- **直し方の案**　「あるサービスへのアクセスを許可するために発行された許可証が、別のサービスで使われるのを防ぐ仕組みが強化されました。」RFC番号は注記に回す。

## 45. 標準になったという評価の基準が曖昧

- **ファイル名**　02-standard.md（121〜127行目）
- **該当箇所**　「2025年のMCPは、3つの意味で「標準」になりました。」
- **問題（②④）**　公開規格、事実上の業界標準、財団による運営が混在しています。特に「運営の標準」は何をもって標準と呼ぶのか分かりません。主要企業が一様に技術運営に参加したという説明も、財団への支援と区別する必要があります。
- **直し方の案**　「2025年には、MCPが事実上の共通規格として定着するための条件が整いました。」続く3項目は「仕様の充実」「主要企業による採用」「運営体制の整備」とする。

## 46. 第3回の冒頭で時制が混在している

- **ファイル名**　03-now-and-next.md（3行目）
- **該当箇所**　「2026年のMCPは、「みんなが使う規格」から「大規模に運用できる規格」に作り変えられた1年でした。」
- **問題（③④）**　「MCPは〜1年でした」という主語と述語の対応が不自然です。「みんなが使う」も口語的で誇張があります。
- **直し方の案**　「2026年は、MCPを大規模なサービスで運用するための仕様が整った年でした。」

## 47. 約1,200人の参加者数は公式情報でも裏づけられる

- **ファイル名**　03-now-and-next.md（28行目）
- **該当箇所**　「約1,200人が集まりました」
- **問題（②）**　数字は正確です。ただし、直接付いている出典はInfoQの報道です。[MCPの2周年記事](https://blog.modelcontextprotocol.io/posts/mcp-turns-two/)にも約1,200人と記載されています。また、最初のサミット自体は2025年5月にサンフランシスコで開かれています。
- **直し方の案**　「MCP公式ブログによると、4月にニューヨークで開催されたMCP Dev Summit North Americaには、約1,200人が参加しました。」初開催の範囲が曖昧な「初の」は外す。

## 48. Salesforceの数字は集計時点を明確にする

- **ファイル名**　03-now-and-next.md（67行目）
- **該当箇所**　「5月末までに450万回のMCP呼び出しを処理したとしています」
- **問題（①②）**　[The Registerの記事](https://www.theregister.com/saas/2026/05/28/salesforce-waves-bye-bye-to-ui-in-headless-embrace/5247587)は5月28日付です。5月末締めの集計結果としては確認できません。
- **直し方の案**　「5月28日付の英The Registerによると、すでに450万回のMCP呼び出しを処理したといいます。」

## 49. Googleを「いちばん大きい」とする基準がない

- **ファイル名**　03-now-and-next.md（61〜65行目）
- **該当箇所**　「正面玄関」「いちばん大きいのはGoogleです。」
- **問題（②④）**　「入り口」「正面玄関」「いちばん大きい」と強い表現が重なっています。Googleの決定は具体的な事実だけで十分に重要性が伝わります。
- **直し方の案**　「2026年には、MCPを外部のAIエージェント向けの正式な接続手段に位置づける企業も現れました。代表例がGoogleです。」

## 50. 「規格と呼ぶには小さい」は公式な位置づけと食い違う

- **ファイル名**　03-now-and-next.md（105行目）
- **該当箇所**　「規格と呼ぶには小さいものの」
- **問題（①④）**　AnthropicはAgent Skillsを明確にオープン標準と呼んでいます。規模の小ささを理由に規格としての位置づけを留保する必要はありません。
- **直し方の案**　「AIに作業の手順や知識を渡すための仕組みとして、Agent SkillsとAGENTS.mdも広がっています。」

## 51. エージェント間通信がA2Aに収れんしたと断定している

- **ファイル名**　03-now-and-next.md（119行目）
- **該当箇所**　「エージェント間通信がA2Aに収れんしたように」
- **問題（②④）**　[AAIFの発表](https://aaif.io/blog/a2a-joins-aaif)ではIBMのACPとの統合や150以上の参加組織を確認できますが、業界全体の収れんが完了したことまでは示していません。
- **直し方の案**　「エージェント間通信では、IBMのACPがA2Aに合流した例があります。買い物の分野でも、同じように規格の統合が進むのでしょうか。」

---

# リンク確認結果

2026年12月18日時点。本文と出典欄の重複URLは1件として集計しました。転送先で記事本文を読めたものは確認済みとしています。確認済みは、原稿中のすべての主張を支持しているという意味ではありません。

| 区分 | 件数 |
|---|---:|
| 本文を確認できた外部リンク | 53 |
| 未確認の外部リンク | 2 |
| 外部リンク合計 | 55 |
| 未設定の連載内リンク | 3か所 |

## 確認できたリンク

### 01-birth.md（13件）

| No. | リンク | 確認内容 |
|---:|---|---|
| 1 | [Anthropic — Introducing the Model Context Protocol](https://www.anthropic.com/news/model-context-protocol) | 公開日、開発者2人、初期協力企業、公開内容 |
| 2 | [Wikipedia — Model Context Protocol](https://en.wikipedia.org/wiki/Model_Context_Protocol) | OpenAIの先行事例。二次資料 |
| 3 | [MCP公式 — Two Years of MCP Builders](https://blog.modelcontextprotocol.io/posts/mcp-turns-two/) | 2024年夏の発案経緯、2周年の数字 |
| 4 | [MCP仕様 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25) | LSPからの着想 |
| 5 | [MCP仕様 2024-11-05](https://modelcontextprotocol.io/specification/2024-11-05) | 初版の構成、機能 |
| 6 | [Microsoft — Copilot Studio](https://www.microsoft.com/en-us/microsoft-copilot/blog/copilot-studio/introducing-model-context-protocol-mcp-in-copilot-studio-simplified-integration-with-ai-apps-and-agents/) | 3月19日、プレビュー対応 |
| 7 | [MCP仕様 2025-03-26 変更履歴](https://modelcontextprotocol.io/specification/2025-03-26/changelog) | OAuth 2.1、Streamable HTTP |
| 8 | [TechCrunch — OpenAIの採用](https://techcrunch.com/2025/03/26/openai-adopts-rival-anthropics-standard-for-connecting-ai-models-to-data/) | 3月26日、アルトマン氏の発言 |
| 9 | [OpenAI Agents SDK — MCP](https://openai.github.io/openai-agents-python/mcp/) | SDKのMCP対応。提供開始日の根拠には不十分 |
| 10 | [TechCrunch — Googleの対応表明](https://techcrunch.com/2025/04/09/google-says-itll-embrace-anthropics-standard-for-connecting-ai-models-to-data/) | 4月9日、Gemini対応方針 |
| 11 | [MCP公式サイト — What is MCP?](https://modelcontextprotocol.io/docs/getting-started/intro) | USB-Cの比喩 |
| 12 | [Ars Technica — MCP: The new USB-C for AI](https://arstechnica.com/information-technology/2025/04/mcp-the-new-usb-c-for-ai-thats-bringing-fierce-rivals-together/) | 2025年4月1日付の見出し |
| 13 | [Google Developers Blog — A2Aの発表](https://developers.googleblog.com/ja/a2a-a-new-era-of-agent-interoperability/) | 2025年4月9日、A2Aの目的 |

### 02-standard.md（18件）

| No. | リンク | 確認内容 |
|---:|---|---|
| 14 | [Anthropic — Integrations](https://claude.com/blog/integrations) | 5月1日、10サービス、6月3日の拡大 |
| 15 | [OpenAI — Responses API](https://openai.com/index/new-tools-and-features-in-the-responses-api/) | 5月21日、リモートMCP、運営委員会参加 |
| 16 | [Microsoft Build 2025](https://blogs.microsoft.com/blog/2025/05/19/microsoft-build-2025-the-age-of-ai-agents-and-building-the-open-agentic-web/) | 5月19日、Windows対応方針、委員会参加 |
| 17 | [＠IT — Windows 11のMCP対応](https://atmarkit.itmedia.co.jp/ait/articles/2505/23/news080.html) | 5月23日付の報道 |
| 18 | [MCP仕様 2025-06-18 変更履歴](https://modelcontextprotocol.io/specification/2025-06-18/changelog) | 構造化出力、認可、追加情報の要求 |
| 19 | [Invariant Labs — Tool Poisoning](https://invariantlabs.ai/blog/mcp-security-notification) | 4月1日の研究報告 |
| 20 | [Invariant Labs — GitHub MCP](https://invariantlabs.ai/blog/mcp-github-vulnerability) | 5月26日の実証、権限管理の必要性 |
| 21 | [The Hacker News — 偽Postmark MCP](https://thehackernews.com/2025/09/first-malicious-mcp-server-found.html) | 9月17日の版、累計1,643回、9月29日付報道 |
| 22 | [MCP公式 — Governance](https://blog.modelcontextprotocol.io/posts/2025-07-31-governance-for-mcp/) | 7月31日、役割、審査手続き |
| 23 | [MCP公式 — Registry](https://blog.modelcontextprotocol.io/posts/2025-09-08-mcp-registry-preview/) | 9月8日の公開 |
| 24 | [MCP公式 — One Year of MCP](https://blog.modelcontextprotocol.io/posts/2025-11-25-first-mcp-anniversary/) | 登録約2,000件、9人と58人の体制、仕様変更 |
| 25 | [VentureBeat — ChatGPT開発者モード](https://venturebeat.com/dev/openai-adds-powerful-but-dangerous-support-for-mcp-in-chatgpt-dev-mode) | 9月11日付、書き込み確認の初期設定 |
| 26 | [OpenAI — Apps in ChatGPT](https://openai.com/index/introducing-apps-in-chatgpt/) | 10月6日、Apps SDK、提携先7社 |
| 27 | [MCP公式 — MCP Apps提案](https://blog.modelcontextprotocol.io/posts/2025-11-21-mcp-apps/) | 11月21日、共同開発の経緯 |
| 28 | [Anthropic — AAIFへの寄贈](https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation) | 12月9日、設立企業、1万・9,700万・75の各数字 |
| 29 | [MCP公式 — AAIF参加](https://blog.modelcontextprotocol.io/posts/2025-12-09-mcp-joins-agentic-ai-foundation/) | 財団の役割、既存の運営体制の維持 |
| 30 | [ITPro — 財団への寄贈](https://www.itpro.com/software/open-source/anthropic-says-mcp-will-stay-open-neutral-and-community-driven-after-donating-project-to-linux-foundation) | 12月10日付の報道 |
| 31 | [SiliconANGLE — Agent Skills](https://siliconangle.com/2025/12/18/anthropic-makes-agent-skills-open-standard/) | 12月18日付の報道 |

### 03-now-and-next.md（新規22件）

第1回と重複する「Two Years of MCP Builders」「A2Aの発表」は上記No.3、13に掲載しています。

| No. | リンク | 確認内容 |
|---:|---|---|
| 32 | [MCP公式 — MCP Apps](https://blog.modelcontextprotocol.io/posts/2026-01-26-mcp-apps/) | 1月26日、初の公式拡張、各製品の対応状況 |
| 33 | [MCP公式 — 2026 Roadmap](https://blog.modelcontextprotocol.io/posts/2026-mcp-roadmap/) | 3月9日、4つの重点 |
| 34 | [MCP公式 — Maintainer Team](https://blog.modelcontextprotocol.io/posts/2026-04-08-maintainer-update/) | 4月8日の体制拡大 |
| 35 | [InfoQ — MCP Dev Summit](https://www.infoq.com/news/2026/04/aaif-mcp-summit/) | 4月2〜3日、ニューヨーク、約1,200人 |
| 36 | [MCP公式 — Enterprise-Managed Authorization](https://blog.modelcontextprotocol.io/posts/enterprise-managed-auth/) | 6月18日の安定版発表 |
| 37 | [MCP公式 — 2026-07-28候補版](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/) | 5月21日、公開以来最大の改訂 |
| 38 | [MCP公式 — SDK試験版](https://blog.modelcontextprotocol.io/posts/sdk-betas-2026-07-28/) | 6月29日、主要4言語 |
| 39 | [MCP公式 — 2026-07-28正式版](https://blog.modelcontextprotocol.io/posts/2026-07-28/) | 7月28日、ステートレス化、非推奨化、月約5億回 |
| 40 | [The Register — ステートレス化](https://www.theregister.com/devops/2026/07/23/model-context-protocol-prepares-to-break-with-its-stateful-past/5276722) | 7月23日付、旧仕様との互換性 |
| 41 | [Cloud Security Alliance — MCP Security Crisis](https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-security-crisis/) | 5月4日、OX Securityの調査内容と影響範囲 |
| 42 | [OECD AI Incidents Monitor](https://oecd.ai/en/incidents/2026-04-29-8e04) | 偽サーバーの事例。要約はAI生成 |
| 43 | [MCP公式 — Tool Annotations](https://blog.modelcontextprotocol.io/posts/2026-03-16-tool-annotations/) | 3月16日、注釈の意味と限界 |
| 44 | [Google Workspace Updates](https://workspaceupdates.googleblog.com/2026/11/mcp-servers-cli-standardized-usage-tiers-now-available.html) | MCPとCLIの正式提供、2027年2月1日の適用 |
| 45 | [The Register — Salesforce](https://www.theregister.com/saas/2026/05/28/salesforce-waves-bye-bye-to-ui-in-headless-embrace/5247587) | 5月28日付、450万回 |
| 46 | [MCP公式 — Release Cycle](https://blog.modelcontextprotocol.io/posts/mcp-release-cycle/) | 11月11日、半年ごとの改訂、次回予定日 |
| 47 | [Linux Foundation — A2A](https://www.linuxfoundation.org/press/linux-foundation-launches-the-agent2agent-protocol-project-to-enable-secure-intelligent-communication-between-ai-agents) | 2025年6月23日の発表 |
| 48 | [LF AI & Data — ACPとA2Aの合流](https://lfaidata.foundation/?p=7689) | 2025年8月29日、IBMのACP |
| 49 | [AAIF — A2A参加](https://aaif.io/blog/a2a-joins-aaif) | 2026年8月17日、150以上の組織 |
| 50 | [Stripe — Instant Checkout・ACP](https://stripe.com/newsroom/news/stripe-openai-instant-checkout) | 2025年9月29日、OpenAIとの共同開発 |
| 51 | [Google Developers Blog — UCP](https://developers.googleblog.com/under-the-hood-universal-commerce-protocol-ucp/) | 2026年1月11日、共同開発企業、対応方式 |
| 52 | [MCP公式 — The New MCP Roadmap](https://blog.modelcontextprotocol.io/posts/mcp-roadmap/) | 8月22日、5つの重点 |
| 53 | [MCP公式 — File Uploads and Downloads](https://blog.modelcontextprotocol.io/posts/exploring-file-uploads-and-downloads-in-mcp/) | 11月10日、拡張の試作段階 |

## 確認できなかったリンク

| ファイル名 | リンク | 確認状況 |
|---|---|---|
| 01-birth.md | [デミス・ハサビス氏のX投稿](https://x.com/demishassabis/status/1910107859041271977) | **未確認**。直接アクセス不可。TechCrunchの記事から同一投稿へのリンクと発言内容を確認 |
| 03-now-and-next.md | [Google Cloud Blog英語版 — AP2](https://cloud.google.com/blog/products/ai-machine-learning/announcing-agents-to-payments-ap2-protocol) | **未確認**。指定URLの直接アクセス不可。[Google Cloud公式日本語版](https://cloud.google.com/blog/ja/products/ai-machine-learning/announcing-agents-to-payments-ap2-protocol?e=0&hl=ja)は開け、2025年9月の発表と規格の内容を確認 |

## 未設定の連載内リンク

| ファイル名 | 該当箇所 | 確認状況 |
|---|---|---|
| 02-standard.md | `[第1回:誕生](#)` | 未設定 |
| 03-now-and-next.md | `[第1回:誕生](#)` | 未設定 |
| 03-now-and-next.md | `[第2回:標準になるまで](#)` | 未設定 |
