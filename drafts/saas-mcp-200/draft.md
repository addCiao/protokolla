# 国内SaaS 200のMCP対応を調べた。「提供中」は43、出していても見つけにくいサービスも|2026年12月版

*調査日:2026年12月23日。毎月調べ直し、変わったところをお知らせします。*

**ひとことで言うと:** 会社で使っているサービスを、ClaudeやChatGPTなど自分のAIから直接使えるようにする。その公式の接続口(MCPサーバー)を提供しているのは、編集部が選んだ国内SaaS 200のうち43でした。一方で、公式の接続口を出しているのに、検索ではすぐに見つからないサービスもありました。

**先に、この記事の要点です。**

- **「提供中」は200のうち43。** 135は、公式の情報が見つかりませんでした。「対応していない」と確かめたわけではありません
- **専門知識がなくても試しやすい形だと確かめられたのは14。** 8は自分のパソコンでの設定が必要な形だけで、残りの21は公式の説明からは分かりませんでした
- **見つけにくいサービスがある。** 公式の接続口か予告を確認できた62のうち、サービス名で検索してすぐ見つかったのは40でした

自社で使っているサービスの名前を、下の一覧から探してみてください。

---

## そもそも、MCPに対応すると何ができるのか?

MCPは、AIと外部のサービスをつなぐ共通ルールです。サービス側が公式の接続口を用意していれば、自分が使っているAIに「今月の未入金を一覧にして」「この件をタスクに登録して」と頼むだけで、AIがそのサービスのデータを見たり、操作したりできます。どこまでできるかは、サービスによって違います。

この記事で「提供中」と数えたのは、**サービスの提供元が自ら接続口を公開し、利用者が使えるもの**だけです。個人や別の会社が作った接続口や、Zapierなどの中継サービスを通すものは数えていません。

## 200の内訳は?

- **提供中:** 43
- **試験提供(β版、先行トライアルなど):** 9
- **一部だけ(同じシリーズの別製品や一部の機能だけ):** 5
- **準備中(予告や開発中の記載がある):** 5
- **つなぐ側だけ(製品の中のAIが外につながる。自分のAIからはつなげない):** 1
- **確認しきれず(手がかりはあるが、利用者が使えるのか判断できない):** 2
- **見つからず:** 135

合計200です。200は、10の分野から20ずつ、編集部が選びました。選び方に私たちの判断が入っているので、「日本のSaaSの2割が対応している」という意味にはなりません。

![分野別に見た、公式MCPが「提供中」のサービス数の棒グラフ。業務管理・情報共有9、ネットショップ・店舗7、グループウェア・連絡6、契約・情報システム6、営業・顧客管理4、会計・経費・請求3、人事・労務・勤怠3、集客・サイト2、業種特化・データ2、問い合わせ対応1](img/by-field.png)

*図:分野ごとに20ずつ調べたうちの「提供中」の数*

いちばん多いのは業務管理・情報共有で、20のうち9でした。問い合わせ対応は1です。提供中の43のうち、始まった時期か発表の時期が分かったのは31で、そのうち29は2026年でした。

## 「提供中」の43はどれか?

名前のリンクは、確認に使ったページです。発表文の転載や報道の記事もあります。

- **会計・経費・請求(3):** [freee](https://support.freee.co.jp/hc/ja/articles/56390747520537)、[マネーフォワード クラウド](https://biz.moneyforward.com/accounting/smb/function/mcp/)、[TOKIUM](https://corp.tokium.jp/news/aqoebx399tg0/)
- **人事・労務・勤怠(3):** [タレントパレット](https://www.pa-consul.co.jp/talentpalette/function/ai-feature/mcp.html)、[TeamSpirit](https://corp.teamspirit.com/news/release/2026/10/mcp/)、[One人事](https://onehr.jp/news/2026102911/)
- **グループウェア・連絡(6):** [kintone](https://cybozu.dev/ja/kintone/ai/kintone-mcp-server/)、[Garoon](https://cybozu.dev/ja/garoon/ai/garoon-mcp-server/)、[Chatwork](https://github.com/chatwork/chatwork-mcp-server)、[LINE WORKS](https://line-works.com/line-works/appdirectory/works-mcp/)、[Talknote](https://talknote.com/news/18034/)、[Jicoo](https://www.jicoo.com/changelog/released-mcp-server-for-ai-powered-scheduling)
- **業務管理・情報共有(9):** [Backlog](https://help-center.backlog.com/--6a1d4d7e9d0d1f0251da1ba7)、[Jooto](https://prtimes.jp/main/html/rd/p/000001668.000000112.html)、[esa](https://docs.esa.io/posts/586)、[Kibela](https://github.com/kibela/kibela-mcp-server)、[NotePM](https://prtimes.jp/main/html/rd/p/000000264.000032205.html)、[kickflow](https://github.com/kickflow/kickflow-mcp-server)、[DocBase](https://help.docbase.io/posts/3925317)、[プリザンター](https://www.pleasanter.org/downloads/pleasanter-mcp-guide.pdf)、[Questetra BPM Suite](https://questetra.com/ja/info/mcp-ai-workflow-20260209/)
- **営業・顧客管理(4):** [Mazrica Sales](https://help-sales.mazrica.com/ja/articles/17597275-mcp%E3%82%B5%E3%83%BC%E3%83%90%E3%83%BC%E3%81%AE%E3%81%94%E5%88%A9%E7%94%A8%E6%89%8B%E5%BC%95%E3%81%8D)、[SalesNow](https://salesnow.jp/mcp/)、[スピーダ](https://jp.ub-speeda.com/news/20260910/)、[ナレッジワーク](https://prtimes.jp/main/html/rd/p/000000127.000063428.html)
- **集客・サイト(2):** [b→dash](https://prtimes.jp/main/html/rd/p/000000185.000013454.html)、[microCMS](https://github.com/microcmsio/microcms-mcp-server)
- **問い合わせ対応(1):** [yaritori](https://yaritori.jp/function/)
- **契約・情報システム(6):** [GMOサイン](https://group.gmo/news/article/10253/)、[ContractS CLM](https://prtimes.jp/main/html/rd/p/000000112.000029225.html)、[ジョーシス](https://www.josys.com/jp/news/start-mcpserver)、[契約大臣](https://support.keiyaku-daijin.com/api/mcp/)、[LAWGUE](https://lawgue.com/news/6_lzegp9ph/)、[OLGA](https://olga-legal.com/20669/)
- **ネットショップ・店舗(7):** [カラーミーショップ](https://netshop.impress.co.jp/n/2026/03/09/15713)、[makeshop](https://www.makeshop.co.jp/news/info/2026-05-11/)、[ネクストエンジン](https://ne-inc.jp/news/article/nextengine_nestudio_mcp_press_202612/)、[zaico](https://prtimes.jp/main/html/rd/p/000000105.000038326.html)、[ecforce](https://prtimes.jp/main/html/rd/p/000000310.000016245.html)、[EC-CUBE](https://www.ec-cube.net/event/detail.php?event_id=434)、[ロジクラ](https://prtimes.jp/main/html/rd/p/000000085.000021747.html)
- **業種特化・データ(2):** [KANNA](https://lp.kanna4u.com/news/jtw9ljx_b3/)、[Mackerel](https://mackerel.io/ja/blog/entry/tech/mackerel-with-ai-1)

提供中でも、使えるプランや機能が限られるものがあります。たとえば[One人事](https://onehr.jp/news/2026102911/)が対応するAIはChatGPTだけで、データを見ることはできても、書き換えはできません。[TOKIUM](https://corp.tokium.jp/news/aqoebx399tg0/)で使えるのは、申請の作成から提出までです。契約中のプランで使えるかは、リンク先で確かめてください。

### 試験提供と一部だけ、準備中など

- **試験提供(9):** [Sansan](https://jp.corp-sansan.com/news/2025/1121_01.html)、[MiiTel](https://digitalpr.jp/r/136868)、[KARTE](https://karte.io/feature/karte-ai/)、[ferret One](https://prtimes.jp/main/html/rd/p/000000683.000006585.html)、[Hubble](https://hubble-docs.com/news/mcp-server)、[GMOトラスト・ログイン](https://group.gmo/pdf/news/gmo_news_10009.pdf)、[ZAC](https://zac.go.oro.com/news/news-2220.html)、[アドエビス](https://yrglm.co.jp/release/11650/)、[DirectCloud](https://directcloud.jp/notice/newsView?index=1178)
- **一部だけ(5):** [弥生](https://support.yayoi-kk.co.jp/subcontents.html?page_id=31438)、[HENNGE One](https://hennge.com/jp/info/press/20260715_tadrillmcp/)、[TROCCO](https://documents.trocco.io/cometa/docs/release-notes.md)、[サスケ](https://works.saaske.com/information/p0797.htm)、[Studio](https://drop.studio.design/ja/whats-new/261201-official-release)
- **準備中(5):** [オフィスステーション](https://prtimes.jp/main/html/rd/p/000000158.000029825.html)、[futureshop](https://www.future-shop.jp/function/featureInDevelopment.html)、[HRBrain](https://prtimes.jp/main/html/rd/p/000000234.000023143.html)、[メルカート](https://mercart.jp/ai/)、[W2 Commerce(旧W2 Unified)](https://www.w2solution.co.jp/news/pr0174/)
- **つなぐ側だけ(1):** [Re:lation](https://prtimes.jp/main/html/rd/p/000000336.000029485.html)
- **確認しきれず(2):** [X-point Cloud](https://www.atled.jp/seminarinfo/20261008-01/)、[Sprocket](https://www.sprocket.bz/release/20261027-damcp.html)

発表の題だけでは、いま使えるのか分からないこともあります。[HRBrainの発表](https://prtimes.jp/main/html/rd/p/000000234.000023143.html)は、題に「提供開始」とありますが、本文には「2027年以降順次提供開始」と書かれています。

## エンジニアでなくても使えるのか?

つなぎ方には、大きく2つの形があります。

- **AIの設定画面からつなぐ形(リモート):** 接続先を登録し、そのサービスを使う許可を出します。確認できたのは14です。freee、マネーフォワード クラウド、LINE WORKS、esa、NotePM、Mazrica Sales、SalesNow、microCMS、GMOサイン、カラーミーショップ、zaico、DocBase、契約大臣、ロジクラ
- **自分のパソコンで動かす形(ローカル):** ソフトの導入や設定ファイルの編集が必要です。この形だけなのは8です。kintone、Garoon、Chatwork、Backlog、Jooto、Kibela、kickflow、Mackerel

残りの21は、公式の説明や発表を読んでも、どちらの形か分かりませんでした。問い合わせるなら、まず「AIの設定画面から登録するだけで使えますか」と聞くのが早道です。

ローカルの形だけでも、待てば状況が変わるものがあります。[kintone](https://cybozu.dev/ja/kintone/ai/kintone-mcp-server/)は、リモート版を2027年春に提供する予定だと公式に書いています。

会社で使うときは、つなぐ前に管理者へ確認してください。AIが社内のデータを見たり、書き換えたりできるようになるからです。提供中の43のうち32は、見るだけでなく、登録や更新もできます。

## 出しているのに、なぜ見つからないのか?

今回は、公式の接続口がどれくらい見つけやすいかも記録しました。接続口か予告を確認できた62を、見つかった段階で分けると次のとおりです。

- **検索ですぐ見つかった:** 40。「サービス名 MCP サーバー」と検索した1ページ目に、公式のページか、公式の発表を伝える記事が出たもの
- **公式サイトの中などを探して見つかった:** 18。オフィスステーション、kintone、Talknote、Jooto、esa、NotePM、Mazrica Sales、スピーダ、b→dash、Hubble、KANNA、TROCCO、Questetra BPM Suite、サスケ、Studio、LAWGUE、DirectCloud、W2 Commerce(旧W2 Unified)
- **公式ページの本文を読んで、初めて分かった:** 4。KARTE、futureshop、yaritori、メルカート

**この結果は、1種類の検索サービスで、1回ずつ調べたものです。** 別の検索サービスや別の日なら、結果は変わりえます。ChatGPTやGeminiに直接聞いた結果でもありません。

検索結果を見ると、見つけにくさには少なくとも3つの形がありました。

- **第三者が作ったものが上に並ぶ。** kintoneとesaには公式の接続口がありますが、1ページ目に並んだのは、公式ではない人が作った同じ名前のものでした
- **同じ名前の別のサービスに埋もれる。** 契約管理のHubbleを探すと、名前が同じ別のサービスが並びました
- **機能一覧に1行だけ書かれている。** メール共有のyaritoriは、公式の機能ページに「MCP連携」とありますが、検索では見つかりませんでした。始め方の説明も見つけられていません

ここからは編集部の見立てです。サービスを選ぶ人がAIや検索で候補を探すようになるほど、「対応したのに、知られていない」ことの損は大きくなります。サービスを提供する側は、自社名とMCPで一度検索してみてください。1ページ目に公式のページが出なければ、始め方まで書いた独立したページを用意するところから始められます。

利用者の側も、検索で出てこないだけで「対応していない」と決めないほうが安全です。第三者が作った接続口を、公式のものと取り違えないことも大切です。作った人の名前と、公式サイトからのリンクがあるかを確かめてください。

## 使っているサービスが「見つからず」だったら?

「見つからず」には、まだ提供していない場合と、提供しているのに私たちが見つけられなかった場合の両方がありえます。135のうち120は、公式のページなどを1つ以上読みましたが、サイトのすべてのページを読んだわけではありません。

**残りの15は、公式ページを読めておらず、検索だけの結果です。** Qast、Onboarding、Commune、LANSCOPE エンドポイントマネージャー、invoiceAgent、AKASHI、COMPANY、Talentio、NI Collabo 360、InCircle、ペライチ、OfficeBot、ショップサーブ、Photoruction、ダンドリワーク

公式ページなどを読んでも見つからなかった120は、次のとおりです。

- **会計・経費・請求(14):** 奉行クラウド、PCAクラウド、楽楽精算、楽楽明細、バクラク、Bill One、invox、BtoBプラットフォーム 請求書、請求管理ロボ、MakeLeaps、INVOY、Staple、Loglass、DIGGLE
- **人事・労務・勤怠(12):** SmartHR、カオナビ、HRMOS、ジョブカン、KING OF TIME、ジンジャー、HERP Hire、CYDAS、sonar ATS、採用一括かんりくん、Wevox、AirCourse
- **グループウェア・連絡(12):** サイボウズ Office、desknet's NEO、rakumo、TUNAG、direct、J-MOTTO、WowTalk、elgana、ovice、Unipos、TimeRex、Spir
- **業務管理・情報共有(9):** Stock、コラボフロー、Cosense、Qiita Team、SmartDB、JUST.DB、Teachme Biz、クラウドログ、Yoom
- **営業・顧客管理(13):** eセールスマネージャー、board、ネクストSFA、bellFace・bellSalesAI、GENIEE SFA/CRM、ホットプロファイル、Sales Marker、Musubu、amptalk、ailead、UPWARD、cyzen、楽楽販売
- **集客・サイト(12):** SATORI、BowNow、Repro、Yappli、ミエルカSEO、Lステップ、Kairos3、List Finder、Movable Type、Liny、SocialDog、PR TIMES
- **問い合わせ対応(15):** 楽楽自動応対、Helpfeel、PKSHA AIヘルプデスク、テックタッチ、formrun、カイクラ、アイブリー、メールワイズ、Tayori、チャットプラス、sinclo、MOBI AGENT、BIZTEL、COLLABOS PHONE、PKSHA FAQ(旧OKBIZ.)
- **契約・情報システム(9):** クラウドサイン、LegalOn、MNTSQ、WAN-Sign、SKYSEA Client View、ISM CloudOne、SS1、CloudGate UNO、yamory
- **ネットショップ・店舗(9):** BASE、STORES、ロジレス、スマレジ、Airレジ、CROSS MALL、ユビレジ、TableCheck、RESERVA
- **業種特化・データ(15):** ANDPAD、SPIDERPLUS、カミナシ、カイポケ、CLINICS、CADDi、MOVO、i-Reporter、tebiki、いえらぶCLOUD、ITANDI BB、エムスリーデジカル、Musubi、コドモン、MotionBoard

使っているサービスがここにあれば、提供元に「自社のAIからMCPでつなげますか。予定はありますか」と聞いてみてください。急がないなら、来月の更新を待つ手もあります。

## どうやって調べたのか?

- **選び方:** 日本の会社が作り、日本の企業に売っている業務用のクラウドサービスから、名前がよく挙がるものを編集部が選びました。売上や利用社数の順位ではありません
- **調べ方:** 「サービス名 MCP サーバー」で検索し、出なければ公式サイトの中や公式の発表に絞って検索しました。それでも出なければ、AI機能の紹介や更新情報のページを読みました。発表文や報道を根拠にしたものもあります
- **確かめていないこと:** 実際につないで動かす試験はしていません。公式の説明にもとづく結果です
- **似た調査:** KanseiLinkが2026年4月に、[日本のSaaS 100社の調査](https://zenn.dev/kanseilink/articles/a316f473d8d506)を公開しています。選んだサービスも基準も違うので、数字は比べられません

次回は2027年1月下旬に、同じ200を同じ基準で調べ直します。掲載されたサービスの提供元の方で、公式の接続口をすでに出している場合は、公式ページのURLをコメントで教えてください。確認して反映します。

---

あなたの会社で、最初にAIとつなぎたいサービスはどれですか?コメントで教えてください。

毎月の更新は、フォローしていただくと届きます。

*この記事は、AIが下書きし、Protokolla編集部が確認しています。事実の誤りに気づいた方は、コメントで教えてください。*
