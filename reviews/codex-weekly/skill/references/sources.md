# 情報源

上から順に当たる。URLやリポジトリ名は変わることがあるので、見つからなければ検索で探し直し、このファイルを更新する。

## 1. 公式(一次情報)

| 対象 | 見る場所 | 何がわかるか |
| --- | --- | --- |
| MCP | 公式MCPレジストリAPI `https://registry.modelcontextprotocol.io/v0.1/servers?updated_since=...` | 新しく公開・更新されたMCPサーバー |
| MCP | modelcontextprotocol.io のブログ、仕様の変更履歴、SDKのリリース | 仕様変更、SDKの更新 |
| A2A | Linux Foundation の A2A プロジェクトのサイトとGitHub | エージェント同士の連携規格の更新 |
| ACP(買い物) | OpenAIとStripeの Agentic Commerce Protocol の仕様ページ | ChatGPT内の購入の仕組み |
| UCP | Google と Shopify の Universal Commerce Protocol の仕様ページ | AI経由の購入の仕組み |
| スキル | Anthropic の Agent Skills の仕様と公式スキル集 | スキルの規格と新しい公式スキル |
| 各社のつなぎ口 | Anthropic、OpenAI、Google、Microsoftの公式ニュースと開発者向け変更履歴 | コネクタ、アプリ、プラグインの追加 |

## 2. 報道とまとめ

- 海外のニュースレター(PulseMCPなど。購読メールが届く受信箱があればそこから読む)
- テック系メディア(The Register、TechCrunch、VentureBeat、SiliconANGLEなど)で「MCP」「A2A」「agentic commerce」「agent skills」を検索

## 3. 論文(「論文から」の段に使う)

- arXivの新着: cs.AI、cs.CL、cs.IR(検索・推薦)、cs.CR(安全性)、cs.MA(マルチエージェント)。APIは `http://export.arxiv.org/api/query?search_query=...&sortBy=submittedDate`
- 検索語: `generative engine optimization` / `LLM citation` / `brand bias LLM recommendation` / `Model Context Protocol security` / `tool poisoning` / `agent payments` / `agentic commerce` / `agent benchmark`
- Hugging Face Papers(話題の論文)、Semantic Scholar(引用数の確認)
- 選ぶ基準: 実務の示唆が3文で書けること。査読前が多いので、数字は「論文によると」と書く

## 4. 開発者の反応

- Hacker News、Redditの r/mcp などで話題度を見る(採点の「話題度」に使う)
- GitHubでスターが急に伸びているMCPやスキル

## 検索語の例

`Model Context Protocol` / `MCP server launch` / `A2A protocol` / `agentic commerce protocol` / `Universal Commerce Protocol` / `agent skills` / `Claude connector` / `ChatGPT apps SDK` / `MCP 対応`(日本語の動きも拾う)
