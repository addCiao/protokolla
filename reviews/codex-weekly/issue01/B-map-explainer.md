<!-- 案B: やさしい解説・地図型。創刊号なので「全体の地図」を見せ、今週の動きを地図の上に置く。非エンジニアやマーケ担当者向け。少し語りかける文体 -->
# 週刊Protokolla 創刊号 AIの「つながり」の地図(2026年12月版)と、今週動いた場所

はじめまして、Protokolla編集部です。このニュースレターは、AIが何とどうつながったかを毎週日本語でお届けします。創刊号なので、まず全体の地図を1枚お見せして、そのうえで今週どこが動いたかを書きます。

> **編集部メモ①** 勢いに乗ってきた規格も、まだ勢いに乗れていない規格も、これから出てくる規格も。その今と行方を追っていきます。

## 1枚でわかる、AIのつながりの地図

AIの「つながり」の規格は、つなぐ相手で4つに分けると見通しがよくなります。

![AIの「つながり」の地図](img/connection-map.png)

<!-- 画像の代わりに文字で載せる場合の表
| つなぐ相手 | 規格 | ひとことで |
| --- | --- | --- |
| 道具・データ | MCP、MCP Apps、Agent Skills | AIに道具を持たせ、画面を出させ、仕事の手順を教える |
| ほかのAI | A2A | AI同士が仕事を頼み合う |
| お店・お金 | ACP、UCP、AP2、x402 | AIが買い物をし、支払う |
| ウェブサイト | WebMCP、llms.txt | サイトがAIに「ここはこう使って」と伝える |
-->

今週、いちばん動いたのは「お店・お金」の段でした。

## お店・お金:AIの買い物は、広告とECの中から始まった

12月10日、GoogleはYouTube広告から直接買える決済を米国で一般提供しました([Google公式ブログ](https://blog.google/products-and-platforms/products/shopping/ucp-checkout-expansion/))。11月23日にはShopifyが、ChatGPTの中で買い物を完了できる機能を対象店舗で初期設定オンにしています([onlinemarktplatz.de](https://onlinemarktplatz.de/296233/agentischer-chatgpt-checkout-shopify/))。

どちらも、裏で使われているのはUCPです。「AIで買い物」と聞くとChatGPTの中で完結する姿を想像しがちですが、実際には広告やECの仕組みの中から先に広がっています。日本ではまだ使えませんが、商品データ(Merchant CenterやShopifyのカタログ)を整えておくことが、そのまま準備になります。

## 道具・データ:MCPとスキルが合流しはじめた

MCPの開発キット(SDK)が12月中旬に一斉に更新されました。注目は、MCPのサーバーから「スキル」(AIに仕事の手順を教えるフォルダ)を配る仕組みが入り始めたことです([MCP公式ブログ](https://blog.modelcontextprotocol.io/)、[Releasebot](https://releasebot.io/updates/modelcontextprotocol))。

たとえるなら、これまでは「道具箱(MCP)」と「マニュアル(スキル)」を別々に渡していたのが、道具箱にマニュアルが同梱されるようになる、という変化です。また、GitHub CopilotアプリがMCP Apps(会話の中に操作できる画面を出す仕組み)に対応し、Excalidrawの図などを会話の中で直接触れるようになりました([Let's Data Science](https://letsdatascience.com/news/github-copilot-app-adds-interactive-mcp-apps-in-public-previ-0eee8cbc))。

次のMCPの仕様は2027年3月30日に出ると決まっています([MCP公式ブログ](https://blog.modelcontextprotocol.io/posts/mcp-release-cycle/))。

> **編集部メモ②** MCPは業界標準として定着を進め、一気に進化のスピードを上げていくフェーズに入ったような気がします。次の仕様まで3か月。この3か月で大きな進化がありそうです。

## ウェブサイト:Googleの中でも、llms.txtの扱いは割れている

llms.txtは、サイトのトップに置く「AI向けの案内文」です。2024年9月にAnswer.AIのJeremy Howard氏が提案したもので、どこかの団体が決めた標準ではありません。

今週、このllms.txtをめぐって小さな騒ぎがありました。12月15日、Google Cloudの公式ブログが「AIクローラーにも読めるサイトにしよう」という記事を出し、ページごとにMarkdown版を用意することと、llms.txtを置くことを勧めました。理由は、多くのAIクローラーはJavaScriptを動かさないため、見た目は立派なサイトでも中身がほとんど読めていない、というものです。ただ、記事自身も「AIに引用される回数が増えるという公開データはまだない」と認めていました([Relevant Audience](https://www.relevantaudience.com/geo/google-cloud-markdown-llms-txt-ai-crawlers/)、[Z Media](https://zmedia.co/news/google-cloud-urges-markdown-and-llmstxt-for-ai-bots-with-no-proof-of/))。

この記事は12月20日に海外のSEOメディアで取り上げられ、12月21日には削除されていました。Googleは削除の理由を説明していません。

---

**【編集部の推測】Googleはなぜ引っ込めたのか**

Googleは理由を説明していないため、ここからは編集部の推測です。考えられるのは2つです。

1. **Google検索の公式見解と食い違っていた。** Google検索の公式ガイドは、12月2日の更新でも「AI Overviewsなどに載るために、llms.txtやMarkdown版のような新しいファイルは要らない。Google検索は使っていない」と明記しています([Google検索セントラル](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide))。同じGoogleの中で、Cloudの部門だけが逆のことを勧めた形でした。
2. **「クリックが減っている」と書いてしまった。** 記事には「出典をクリックして見に行く人はずっと少ない」という一文があり、海外メディアはここを見出しにしました。Googleは、AI Overviewsが出てもクリックは安定していると説明してきたため、公式の説明とぶつかります。

---

Google社内の足並みのずれは、今回が初めてではありません。検索担当のJohn Mueller氏は2026年6月に、llms.txtを「今のところ完全に推測の段階」「昔のkeywordsメタタグのようなもの」と評しました。一方で、Chromeの検査ツールLighthouseは、試験的な項目としてllms.txtの有無をチェックしています([Search Engine Journal](https://searchenginejournal.com/googles-llms-txt-guidance-depends-on-which-product-you-ask/575431/)、[TechWyse](https://www.techwyse.com/news/ai-search/google-john-mueller-llms-txt-speculative-webmcp-ai-agents))。

では、llms.txtは誰が読んでいるのか。いま確かに使われているのは、開発者向けドキュメントを読むAIのコーディング道具です。ドキュメントサービスの中には、llms.txtを自動で作るものもあります。逆に、主要なAI検索がよそのサイトのllms.txtを読んで順位に使う、と公式に約束した例はありません。ちなみにMueller氏は、同じ発言の中でWebMCP(サイトの操作をAIに開く規格)については「目的と手順がはっきりしている」と前向きに評価しています。

**結論:** 開発者向けのドキュメントを持つ会社なら、llms.txtを置く意味はあります。それ以外のサイトは、置いても損はないものの、慌てて対応するものではありません。先にやるべきなのは、JavaScriptを動かさなくても本文が読めるページにしておくことです。

## ほかのAI:今週は静か

A2Aは8月にAgentic AI Foundation(Linux Foundation傘下の中立団体)に移ってから、大きな発表はありません。

## 番外:AIでの「見え方」を、ChatGPTが数字で出しはじめた

OpenAIのBusiness Hubでは、自社がChatGPTで言及された回数とクリック数が見られます。11月19日には米国外のEC事業者にも対象が広がりました([OpenAI](https://openai.com/index/introducing-businesses-chatgpt/))。GEO(AIの回答に載るための工夫)に取り組む人にとっては、初めての「公式の物差し」です。

> **編集部メモ③** OpenAIのBusiness Hubで、GEO(日本ではLLMOと呼ばれたりもします)に関する具体的な提供物が出始めたという印象です。AI各社がそれぞれ独自の物差しを出し、標準化されない可能性もありますね。

## 来週までに見ておくといいもの

- 自社の商品データが、Google Merchant CenterやShopifyのカタログに正しく載っているか
- ChatGPTのBusiness Hubから、自社を申請できるか

---
この記事はAIが下書きし、編集部が確認・コメントしています。
