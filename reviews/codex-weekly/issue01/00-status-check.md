# Protokollaで追う規格の最新状況チェック(2026年12月21日時点)

各規格について「いまどこにいるか」と「直近1か月の動き」をまとめました。一次情報(公式ブログ、仕様、リリースノート)で確かめたものは【公式】、報道や第三者のまとめだけのものは【報道】【第三者】と付けています。直近の動きが見つからなかったものは「目立った動きなし」と書いています。

## 主役10規格

| 規格 | いまの位置 | 直近1か月の動き | 出典 |
| --- | --- | --- | --- |
| MCP | 現行仕様は2026-07-28版(ステートレス化、拡張の仕組み)。次の版は2027-03-30に固定。中身の締切は2027年1月15日ごろ | 11/11 仕様を年2回(3月・9月)の定期リリースにすると発表【公式】。12/8 TypeScript SDK 2.5.0(OpenTelemetry計測)。12/17 TypeScript SDK 2.6.0(Events・Tasks拡張、拡張経由のスキル配信)、Swift SDKがTier 1に【公式】。12/19 Python SDK 2.4.0(OAuthクライアント内蔵、Agent Skillsの暫定対応)【第三者のリリース一覧】 | [MCPブログ](https://blog.modelcontextprotocol.io/) / [リリース周期](https://blog.modelcontextprotocol.io/posts/mcp-release-cycle/) / [Releasebot](https://releasebot.io/updates/modelcontextprotocol) |
| MCP Apps | 2026年1月にMCP初の公式拡張として登場。2026-07-28版の拡張の枠組みに入る | 12/16 GitHub Copilotアプリが MCP Apps をパブリックプレビューで対応(Datadog、Excalidrawの例)【報道】。ChatGPTは12/15までにウィジェットの配信元をMCPサーバーURL由来に切り替え【公式】 | [OpenAI Apps SDK変更履歴](https://developers.openai.com/apps-sdk/changelog) / [Let's Data Science](https://letsdatascience.com/news/github-copilot-app-adds-interactive-mcp-apps-in-public-previ-0eee8cbc) |
| Agent Skills | 10/22 AnthropicがAgentic AI Foundation(AAIF、Linux Foundation傘下)に寄贈。70以上のエージェント製品が対応 | MCPのSDK側でスキルを扱う機能が入り始めた(TS 2.6.0、Python 2.4.0)。MCPとスキルの合流が進む | [Claude変更履歴](https://claude.com/changelog/agent-skills-agentic-ai-foundation) |
| A2A | v1.0は2026年3月。8/17にAAIFへ移管。150以上の組織が支持、Google Cloud・Azure AI Foundry・AWS Bedrock AgentCoreが対応 | 目立った動きなし | [AAIF](https://aaif.io/blog/a2a-joins-aaif) |
| ACP(OpenAI・Stripe) | 2025年9月にChatGPTのInstant Checkoutとともに登場。2026年3月、OpenAIは単独のInstant Checkoutから離れ、購入は各店のサイトで完了させる方針に【第三者のまとめ】 | 11/23 ShopifyがChatGPT内の「エージェント決済」を対象店舗で初期オンに。使う仕組みはUCPとWebMCPと説明されている【報道】。ACPそのものの今後についての公式発表は見当たらず | [BrandUp Factory](https://www.brandupfactory.com/guides/ai/shopify-chatgpt-checkout) / [onlinemarktplatz.de](https://onlinemarktplatz.de/296233/agentischer-chatgpt-checkout-shopify/) |
| UCP(Google・Shopify) | Google検索・AIモード・Geminiでの直接購入の土台 | 12/10 YouTube広告から直接買えるUCP決済を米国で一般提供(モバイルとテレビ、Google Pay)。Shopifyの直接決済は米・加・豪の対象店舗すべてに。PayPal・WooCommerceも近く対応【公式】 | [Google公式ブログ](https://blog.google/products-and-platforms/products/shopping/ucp-checkout-expansion/) |
| AP2(Google) | 署名つきの「委任状(マンデート)」で支払い権限を示す仕組み。2026年5月にMastercardのVerifiable Intentとともに FIDO Alliance に提供された | 目立った動きなし | [FIDO Alliance](https://fidoalliance.org/building-the-trust-layer-for-agentic-payments-with-ap2-and-verifiable-intent/) |
| x402(Coinbase) | HTTPの402を使い、エージェントがAPI利用料などをステーブルコインで払う仕組み | 12/17 CoinbaseのCEOが「Coinbaseはエージェント金融の会社だ」と宣言【報道】。第三者の集計では直近30日の実需の取引は約170万ドル、ただし売り手の収益の中央値は0.01ドルで上位10ウォレットが88%を占める【第三者】 | [The Block](https://www.theblock.co/news/business/2026-12-17-coinbase-ceo-brian-armstrong-declares-agentic-finance-456043) / [x402stats](https://x402stats.io/reports/2026-12) |
| WebMCP | W3CのWeb Machine Learning コミュニティグループの草案(11/13版)。標準ではない | ChromeはM149からオリジントライアル、Edgeも独自のオリジントライアル(2027年3月30日まで)。WebKitは反対の立場【第三者のまとめ】。Shopifyは9月に決済までWebMCPで扱えるようにした | [MissionGrowth](https://missiongrowth.io/blog/webmcp) / [The Paypers](https://thepaypers.com/payments/news/shopify-extends-webmcp-support-to-checkout-for-ai-agents) |
| llms.txt | 正式な標準ではない提案。上位10万サイトの15.3%が設置という個人の計測あり【第三者】 | 12/15 Google Cloudのブログが「AIクローラー向けにMarkdown版とllms.txtを用意しよう」と書いたが、12/21時点で記事が404に。削除の理由は発表なし【報道】 | [Relevant Audience](https://www.relevantaudience.com/geo/google-cloud-markdown-llms-txt-ai-crawlers/) |

## ウォッチ中の規格

| 規格 | いまの位置と直近の動き | 出典 |
| --- | --- | --- |
| AGENTS.md | AAIFの1プロジェクト。仕様の変更は見当たらず。「長い指示ファイルは成果を上げずにコストを増やす」というETHチューリッヒらの研究が話題に | [AAIF](https://aaif.io/blog/from-agents-md-to-shared-context-and-mcp-in-agenticos) |
| Open Responses(OpenAI) | 2026年1月公開の、各社共通のLLM API仕様。10月にAAIFへ寄贈。仕様の更新は4/24が最後 | [変更履歴](https://www.openresponses.org/changelog) / [The New Stack](https://thenewstack.io/openai-donates-open-responses/) |
| Agent Client Protocol(Zed) | エディタとコーディングエージェントをつなぐ規格。12/2 Zed 1.31.0でACPエージェントの計画表示・サブエージェント表示に対応 | [Releasebot(Zed)](https://releasebot.io/updates/zed) |
| ANP | IETFに個人ドラフト(発見・識別)が出ている段階。目立った動きなし | [IETF](https://datatracker.ietf.org/doc/draft-song-anp-adp/) |
| AG-UI | エージェントとアプリ画面をつなぐ規格。12/8、12/20に定期リリース(LangGraph連携の修正など。Python版0.2.0に互換性の変更あり) | [GitHub](https://github.com/ag-ui-protocol/ag-ui/releases/tag/release/2026-12-20) |
| A2UI(Google) | 12月に1.0。画面とエージェントが双方向に関数を呼べるように。Atlassian、Bloombergが採用【報道】 | [Machine Herald](https://machineherald.io/article/2026-12/16-googles-a2ui-protocol-reaches-10-adding-two-way-agent-to-ui-function-calls/) |
| Visa Intelligent Commerce / TAP | 11/17 加盟店側向け「Agentic Ready」を140以上の参加者で開始(Adyen、Stripe、PayPal、J.P. Morganなど)。日本の名前はなし | [Visa](https://usa.visa.com/about-visa/newsroom/press-releases.releaseId.22991.html) |
| Mastercard Agent Pay | 米国での提供は2025年末に完了。直近の公式発表は確認できず | [Shatale](https://shatale.com/blog/mastercard-agent-pay-visa-intelligent-commerce) |
| MPP(Stripe・Tempo) | 2026年3月18日開始。中心部分はIETFの個人ドラフト。直近の公式発表は確認できず | [Zinc](https://www.zinc.com/blog/what-is-mpp) |
| MCP認可・IETFのエージェント認証 | MCPのEnterprise-Managed Authorizationが10/23に安定版。IETFはWIMSEでエージェント認証(AIMS)を採択(9/9)、エージェント通信のagentproto WGを設立(10/8)。OpenID FoundationがAgent Auth(AAuth)WGを11/24に発表【第三者のまとめ】 | [AI Agent Interviews](https://aiagentinterviews.com/blog/agent-identity-late-2026-aims-aauth-web-bot-auth) |
| Web Bot Auth | 10/29にIETFのWG文書に。OpenAI、Google、AWSがエージェントの通信に署名。ChatGPTのクラウドブラウザも署名【第三者のまとめ】 | 同上 |
| NLWeb(Microsoft) | 参照実装として公開中。直近の目立った動きなし | [Presenc](https://presenc.ai/research/nlweb-adoption-2026) |
| IETF aipref / Content Signals | 語彙の草案が12/14に-09へ更新(標準化を目指す段階)。HTTPでの付け方は8月の-05のまま | [IETF aipref](https://datatracker.ietf.org/wg/aipref/) |
| RSL / Pay per crawl | 今回は直近の一次情報を確認できず(次回の調査で確認) | |
| OpenTelemetry 生成AI規約 | まだ安定版の項目はない【第三者】。MCPのTS SDKが計測に対応したことで、使う側は増えている | [DEV](https://dev.to/azena-ai/opentelemetrys-genai-semantic-conventions-are-not-stable-yet-heres-what-actually-shipped-in-2026-3mke) |
| OpenEnv / OpenSandbox | 12/17 OpenEnv 1.0.0(AAIF)。環境の検証コマンドと検索コマンドを追加。OpenSandboxは直近の動きを確認できず | [AAIF](https://aaif.io/blog/validated-rl-environments-with-openenv-1-0-0) |
| ERC-8004 | 2026年1月にイーサリアム本番環境で開始。直近の目立った動きなし | [The Block](https://www.theblock.co/news/ecosystems/2026-01-28-ethereum-ai-agentic-economy-mainnet-387345) |

## GEO・LLMOまわり

- 11/10 OpenAIが「Businesses in ChatGPT」をベータ公開。Business Hubで、自社がChatGPTで言及された回数とサイトへのクリック数(直近28日)が見られる。11/19に米国外のEC・オンラインサービス事業者にも拡大、12/7にBusiness Agentへの直接リンクを追加。日本で使えるかは公式に明記なし【公式】([OpenAI](https://openai.com/index/introducing-businesses-chatgpt/))
- 12月上旬、複数のSEOツール会社がGoogle検索のAI Overview表示率を80%超と報告【第三者】([GPO](https://gpo.com/blog/december-2026-state-of-search-ai/))
- Googleは一部のAIモード・AI Overviewで「公式サイト」欄をテスト中、AIモードの広告を10か国に拡大【第三者】(同上)
- 12/15 Google Cloudのllms.txt推奨記事が公開後に削除(上の表のとおり)

## 次回の調査で確かめたいこと

- RSL、Pay per crawl、Mastercard Agent Pay、MPPの12月の公式発表
- ACPの仕様リポジトリの更新状況(OpenAIとStripeが今後も更新するのか)
- Business Hubが日本の事業者で使えるか
