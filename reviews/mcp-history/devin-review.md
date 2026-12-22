# Devin（swe-2-1-max）によるレビュー — 2026-12-18

全体として事実の正確さは高く、出典のほぼすべてが本文と一致していました。明確な食い違いはごく少数で、大半は表現の精度と読みやすさの改善点です。トーンは全体的に王道で落ち着いており、誇張表現の問題はほとんどありませんでした。

## 指摘一覧(重要度順)

**1.**
- ファイル名: 01-birth.md
- 引用: 「大きな変更は2つです」
- 問題(観点1): リンク先の変更履歴には「Major changes」として **4つ** 並んでいます(OAuth 2.1の認可、Streamable HTTP、JSON-RPCバッチ処理、ツール注釈)。本文とリンク先が食い違っています
- 直し方の案: 「主な変更は4つあります」として4つ目まで触れるか、「特に流れを変えたのは次の2つです」に修正。なおツール注釈は第3回(2026-03-16の記事)で再登場するので、ここで一言触れると連載内のつながりも良くなります

**2.**
- ファイル名: 03-now-and-next.md
- 引用: 「顧客やエージェントとのやり取りをMCP経由で行う『Headless 360』を発表し」
- 問題(観点1・3): The Registerの記事が説明するHeadless 360は「Salesforceのデータや機能を、画面(UI)を介さずCursorやChatGPT、Claude、ターミナルなど外部から使えるようにする」もので、「顧客やエージェントとのやり取りをMCP経由で行う」という説明とはズレがあります。誰の「顧客」なのかも読者には分かりません
- 直し方の案: 「Salesforceのデータや機能を、画面を介さず外部のAIツールから直接使えるようにする『Headless 360』」のように修正

**3.**
- ファイル名: 03-now-and-next.md
- 引用: 「GoogleはWorkspaceへのAIのアクセスをMCPに一本化すると決めました」(冒頭の要約)
- 問題(観点1): 本文では「MCPサーバーか専用のコマンドラインツールを通すことを技術的に求める」と2経路あり、年表でも「MCPなどに一本化」となっていて、冒頭の要約だけ不正確です
- 直し方の案: 冒頭も「MCPなどに一本化」または「MCPか専用ツールに一本化」に揃える

**4.**
- ファイル名: 03-now-and-next.md
- 引用: 「『Enterprise-Managed Authorization』が公開されました」
- 問題(観点1): リンク先の公式ブログは「now stable(安定版になった)」と伝えており、拡張そのものはそれ以前から実験的に存在しました(第2回で触れた2025年11月仕様の企業向け認可拡張の流れでもあります)。「公開」だと初出に読め、連載内で矛盾した印象を与えます
- 直し方の案: 「安定版(stable)として正式に公開」「実験段階だったものが安定版になり」等に修正し、2025年11月の拡張の仕上がりであることを一言添える

**5.**
- ファイル名: 03-now-and-next.md
- 引用: 「ローカルのMCPサーバーを起動する仕組み(標準入出力)の設定が、多くの製品で外部から任意のプログラムを実行される入り口になりうると指摘しました」
- 問題(観点3): 一文に要素が詰め込まれ、何の設定が・誰に・どう悪用されるのかが非エンジニアどころかエンジニアにも取りにくい。実際の問題は「サーバー起動のコマンドをOSのシェルに無消毒で渡すため、設定に紛れ込んだ命令で任意のプログラムが動いてしまう」という筋です
- 直し方の案: 例「MCPサーバーを手元で起動するときの設定には、起動するプログラムの指定が含まれます。この指定が多くの製品で無检查にOSへそのまま渡されるため、悪意ある設定を読み込ませられると、任意のプログラムを実行される入り口になりうると指摘しました」のように因果の順で書き分ける

**6.**
- ファイル名: 01-birth.md
- 引用: 「大手ITの業務向け製品が、他社発の規格を取り込んだ最初の大きな例です」
- 問題(観点2): 「最初」を裏づける出典がなく、断定調で書かれています。この記事は他の部分では編集部の見立てを明示する丁寧な作りなので、ここだけが浮いています
- 直し方の案: 「大きな例の一つです」に留めるか、「編集部の見立て」枠に移す

**7.**
- ファイル名: 01-birth.md
- 引用: 「([Wikipedia](…)にまとめがあります)」
- 問題(観点2・1): function callingとChatGPTプラグインの出典がWikipediaで、連載の方針「日付と数字にはできるかぎり公式の発表へのリンク」と矛盾。また今回Wikipediaはアクセスブロックで開けず内容未確認です(本文の主張自体はOpenAIの公式発表どおり正しい)
- 直し方の案: OpenAI公式の発表(2023年3月のChatGPT plugins、同年6月のfunction calling)にリンクを差し替える

**8.**
- ファイル名: 03-now-and-next.md
- 引用: 「似た名前の偽MCPサーバーを配る手口も報告され続けています([OECD AI Incidents Monitor](…))」
- 問題(観点2): OECD AI Incidents Monitorは一次情報ではなく収集・監視サイトで、この個別ページもUpGuardの調査(「15個に1個のMCPサーバーが酷似サーバー」)をもとにした転載的な記事です。「報告され続けている」の裏づけとしては弱い
- 直し方の案: 一次の調査(UpGuardのレポート)に直接リンクするのが望ましい。少なくとも「セキュリティ企業UpGuardの調査によると」と出所を本文に明記する

**9.**
- ファイル名: 03-now-and-next.md
- 引用: 「それでも踏み切ったのは、MCPがもう『試すもの』ではなく、企業が大量に運用する基盤になったからです」
- 問題(観点2): 改訂に踏み切った動機を地の文で断定しています(直後の月5億回ダウンロードは規模の証拠になるものの、動機そのものを公式は明言していない)
- 直し方の案: 「背景には…と考えられます」のように推量にするか、編集部の見立て枠に移す

**10.**
- ファイル名: 03-now-and-next.md(02-standard.mdとの関係)
- 引用: 「1年前の2025年11月は月9,000万回ほど」
- 問題(観点1): 第2回では発表時の数字として「月9,700万回以上」(PythonとTypeScriptのSDK)と書いてあり、ほぼ同時期の数値として並べると読者が混乱する可能性。いずれも出典どおり正確ですが、測定の時期や対象が異なります
- 直し方の案: 第3回の括弧内を「1年前の発表時点では月9,000万〜9,700万回ほどと伝えられていた」など、幅を持たせるか対象の違いを一言添える

**11.**
- ファイル名: 02-standard.md
- 引用: 「エリシテーション(elicitation):」
- 問題(観点3): カタカナ語+英語の併記で、機能を説明する前に専門用語が先に立つ構造。本文中の機能説明(「追加の情報を尋ねられる」)自体は分かりやすいので、それを主役にすべきです
- 直し方の案: 「途中確認の仕組み(elicitation):」など機能名を先に。なお「RFC 8707」「Client ID Metadata Documents」も同様で、現状の機能説明はあるものの、非エンジニアにはここがいちばん読みにくい段落です

**12.**
- ファイル名: 02-standard.md
- 引用: 「セキュリティの洗礼」(タイトル)、「大きな試練を迎えていました」
- 問題(観点4): ごく軽微ですが「洗礼」「試練」はやや扇情の修辞で、「奇をてらわない」目標からすると外れる可能性。ただし連載全体のトーンは非常に落ち着いており、指摘できる誇張表現は実質これくらいです
- 直し方の案: 修正は任意。変えるなら「セキュリティの問題と、その対応」程度で十分内容を表せます

**補足(観点外だが実務上必要):** 02-standard.mdと03-now-and-next.mdの相互リンクが `[第1回:誕生](#)` のようにプレースホルダ(`#`)のままです。公開前に実際のURLへの差し替えが必要です。

## 確認できたリンク(46件)

内容も本文と照合済みです。

**01-birth.md**
- anthropic.com/news/model-context-protocol
- blog.modelcontextprotocol.io/posts/mcp-turns-two/
- modelcontextprotocol.io/specification/2024-11-05
- modelcontextprotocol.io/specification/2025-03-26/changelog(※指摘1の食い違いあり)
- modelcontextprotocol.io/specification/2025-11-25
- microsoft.com のCopilot Studioブログ(2025年3月19日付を確認)
- openai.github.io/openai-agents-python/mcp/
- x.com/demishassabis/status/1910107859041271977(2025年4月9日の投稿を確認)
- developers.googleblog.com/ja/a2a-a-new-era-of-agent-interoperability/

**02-standard.md**
- claude.com/blog/integrations(5月1日発表・6月3日Pro拡大を確認)
- openai.com/index/new-tools-and-features-in-the-responses-api/(運営委員会への参加言及も確認)
- atmarkit.itmedia.co.jp の記事
- modelcontextprotocol.io/specification/2025-06-18/changelog
- invariantlabs.ai/blog/mcp-security-notification(4月1日)
- invariantlabs.ai/blog/mcp-github-vulnerability(5月26日)
- blog.modelcontextprotocol.io/posts/2025-07-31-governance-for-mcp/
- blog.modelcontextprotocol.io/posts/2025-09-08-mcp-registry-preview/
- openai.com/index/introducing-apps-in-chatgpt/(10月6日・提携先7社・MCP基盤の明記を確認)
- blog.modelcontextprotocol.io/posts/2025-11-21-mcp-apps/
- blog.modelcontextprotocol.io/posts/2025-11-25-first-mcp-anniversary/(レジストリ約2,000件、メンテナー9人/58人を確認)
- anthropic.com/news/donating-the-model-context-protocol-…(10,000サーバー・月9,700万DL・コネクタ75以上を確認)
- blog.modelcontextprotocol.io/posts/2025-12-09-mcp-joins-agentic-ai-foundation/
- itpro.com の記事(12月10日付、Krieger氏のコメントを確認)
- siliconangle.com/2025/12/18/anthropic-makes-agent-skills-open-standard/

**03-now-and-next.md**
- blog.modelcontextprotocol.io/posts/2026-01-26-mcp-apps/(初の公式拡張・各クライアント対応時期を確認)
- blog.modelcontextprotocol.io/posts/2026-mcp-roadmap/(重点4つを確認)
- blog.modelcontextprotocol.io/posts/2026-03-16-tool-annotations/
- blog.modelcontextprotocol.io/posts/2026-04-08-maintainer-update/
- infoq.com/news/2026/04/aaif-mcp-summit/(約1,200人を確認)
- blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/(5月21日)
- blog.modelcontextprotocol.io/posts/enterprise-managed-auth/(6月18日、※指摘4参照)
- blog.modelcontextprotocol.io/posts/sdk-betas-2026-07-28/(6月29日)
- blog.modelcontextprotocol.io/posts/2026-07-28/
- theregister.com のstateful過去との決別の記事(7月23日)
- labs.cloudsecurityalliance.org のCSA研究ノート(5月4日)
- oecd.ai/en/incidents/2026-04-29-8e04(※指摘8参照)
- workspaceupdates.googleblog.com の投稿(2026年11月24日付。出典欄の「2026年11月」で問題なし)
- theregister.com のSalesforce記事(5月28日、※指摘2参照)
- blog.modelcontextprotocol.io/posts/mcp-release-cycle/(11月11日・次回2027年3月30日を確認)
- blog.modelcontextprotocol.io/posts/exploring-file-uploads-and-downloads-in-mcp/(11月10日)
- blog.modelcontextprotocol.io/posts/mcp-roadmap/(8月22日・重点5つを確認)
- linuxfoundation.org のA2Aプレスリリース(2025年6月23日)
- lfaidata.foundation/?p=7689(8月29日、ACPのA2A合流)
- aaif.io/blog/a2a-joins-aaif(2026年8月17日・150以上の組織)
- stripe.com/newsroom/news/stripe-openai-instant-checkout(2025年9月29日)
- developers.googleblog.com/under-the-hood-universal-commerce-protocol-ucp/(2026年1月11日)
- cloud.google.com のAP2記事(2025年9月17日)

## 開けなかったリンク(6件)

アクセスブロック(HTTP 403/429)で直接開けませんでした。うち5件は検索経由で内容を確認でき、**本文との一致を検証済み**です。

- techcrunch.com の2件(3月26日OpenAI・4月9日Google)—— 検索経由で日付・アルトマン氏の引用ともに本文と一致を確認
- arstechnica.com —— 検索経由で確認。記事は**2025年4月1日付**で、本文の「2025年4月」表記は正しい
- blogs.microsoft.com(Build 2025)—— 検索経由で「運営委員会への参加」「Windows 11での対応」ともに本文どおり確認
- venturebeat.com —— 検索経由で9月11日付・「powerful but dangerous」・請求書の例など本文どおり確認
- thehackernews.com —— 検索経由で確認。**「1,643回ダウンロード」「9月17日に出た版(1.0.16)」はいずれもThe Hacker Newsの記載どおり正確でした**(他メディアに「約1,500回」の表記もありますが、引用元としては一致しています)
- en.wikipedia.org/wiki/Model_Context_Protocol —— **未確認**(開けず、内容も未検証。指摘7のとおり差し替えを推奨)
