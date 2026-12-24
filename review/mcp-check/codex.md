## 1. 【高】本番に仮の認可部品が残っていても合格できる

**該当箇所**  
`02-checklist.md` D「残っていない。残るなら場所と直す日を示せる」

**問題点**  
認可を省略するデモ用の部品が本番で動作する状態でも、修正予定日を示せば合格できてしまいます。今回の編集部の検証から得られる重要な教訓とも食い違います。

**修正案**

> 本番では、ログインや権限の確認を省略するテスト用の仕組みが動作しない。残っている場合は不合格とし、修正後に再確認する。

また、質問1〜3に加え、認可の迂回や許可証の流出につながる重大な不備も、本番接続を見送る条件にすることを勧めます。

**根拠URL**  
[MCP仕様・Access Token Privilege Restriction](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations)  
本番接続を見送る条件は、編集部の検証事実を踏まえた検収基準の提案です。

## 2. 【高】質問1が公開用のMCPや正常な認証方式まで不合格にする

**該当箇所**  
`01-questions.md` 質問1「ログインしていない人が道具を使おうとしたら、断られますか?」  
`02-checklist.md` 質問1「一覧の表示だけでなく、実行も断られる」

**問題点**  
MCPの認可機能は任意です。公開情報を提供する道具や、一覧だけを公開する設計もあります。また、人がログインせず、アプリ自身の資格情報で接続する方式もあります。

現状は、適切に保護された実装まで最優先項目で不合格にするおそれがあります。

**修正案**

> **質問**　利用資格を示せない人やアプリが、保護対象のデータや操作を使おうとしたら、断られますか？  
> **合格の目安**　公開してよいものが明確で、それ以外の情報は取得できず、操作も実行できない。

基本情報欄に「誰にでも公開する機能」「利用資格が必要な機能」を追加します。

**根拠URL**  
[MCP仕様・Authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)  
[MCP仕様・Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## 3. 【高】質問3の「他の人のデータ」と「1人しか使わない」の判定が不適切

**該当箇所**  
`01-questions.md` 質問3「1人しか使わないMCPなら、当てはまりません」  
`02-checklist.md` 質問3「2人目のデータの中身が、1人目には出ない」

**問題点**  
他人のデータでも、共有された資料や担当者が閲覧できる顧客情報なら、見えて正常です。一方、利用者が1人でも、複数の取引先や部署のデータを扱うなら権限の確認が必要です。

また、個別のデータを開けなくても、検索結果や一覧から情報が漏れる場合があります。

**修正案**

> **質問**　その人に閲覧を認めていないデータは、検索・一覧・詳細表示のどこからも見えませんか？  
> **合格の目安**　閲覧を認めたデータは見え、認めていないデータは見えない。変更や削除も権限の範囲内に限られる。

対象外にする条件を「利用者やデータごとにアクセスを分ける必要がない場合」に変更します。

**根拠URL**  
[MCP仕様・Access Token Privilege Restriction](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations)  
[MCP仕様・Tools のアクセス制御](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## 4. 【高】編集部の検証結果で、認可コードと利用許可の取得を混同している

**該当箇所**  
`01-questions.md` 40行目「登録していない宛先にも許可を渡しました」  
同42行目「ログイン画面を出さずに許可を渡しました」

**問題点**  
編集部が確認したのは認可コードの送付・発行です。認可コードを受け取っただけで、実際にサービスを利用できるとは限りません。質問11で説明する「引換券」と「許可証」の区別が、検証結果では失われています。

また、「ログインの部分」「作りかけの部品」という表現も、作者が認可部分をデモ用に模擬していると明記した事実より踏み込んでいます。

**修正案**

> 中継役では、「読むだけ」の許可で書き込みができました。また、ログイン画面が表示されず、登録していない宛先に認可コード（許可証と交換するための引換券）が送られました。ただし、作者は認可の部分について、デモ用に動作を模擬していると明記しています。

ライブラリの見本についても「ログイン画面を表示せずに認可コードを発行しました」とします。11項目とは別の確認である旨は残してください。

**根拠URL**  
[MCP仕様・Authorization Code Protection](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations)  
検証結果自体は根拠URLなし：提示された編集部の検証事実に基づきます。

## 5. 【高】質問10が仕様上認められたアプリ登録方式を除外している

**該当箇所**  
`01-questions.md` 質問10「登録していないアプリからの申し込みは、断られますか?」  
`02-checklist.md` 質問10「断られる」

**問題点**  
2026-07-28版では、事前登録のほか、アプリが公開する登録情報を接続時に確認する方式（Client ID Metadata Documents）が推奨されています。動的登録も非推奨になりましたが、引き続き利用できます。

事前登録されていないアプリを受け付けたという事実だけでは、不備と判定できません。

**修正案**

> **質問**　接続を申し込んだアプリが、採用している登録方式の条件を満たしているか確認しますか？  
> **合格の目安**　必要な登録情報を確認できないアプリや、自社の利用ルールで認めていないアプリには、利用を許可しない。

事前承認制を求める場合は、自社の調達条件として明示します。

**根拠URL**  
[MCP仕様・Client Registration](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)

## 6. 【高】質問11だけでは認可コードの横取り対策を確認できない

**該当箇所**  
`01-questions.md` 質問11「その引換券を横取りされても使えないことを確かめます」  
`02-checklist.md` 質問11「別のアプリで使った結果」

**問題点**  
別のアプリからの交換を断ることと、横取りされた認可コードを使えなくすることは別の確認です。

MCP仕様では、認可を申し込んだときの秘密情報を使って交換時に照合する仕組み（PKCE）が必須です。認可コードの再利用防止も確認表から抜けています。

**修正案**

質問11の合格条件を次の3点に分けます。

- 別のアプリでは引換券を使えない。
- 最初に申し込んだときの秘密情報がなければ交換できない。
- 一度交換した引換券は再利用できない。

開発会社向けの補足には、PKCEへの対応確認と、対応を確認できない場合の処理も記載します。

**根拠URL**  
[MCP仕様・Authorization Code Protection](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations)  
[OAuth 2.1 草案第13版・4.1節](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-v2-1-13#section-4.1)

## 7. 【高】許可証の発行元の判定が狭すぎる一方、外部への転送禁止が抜けている

**該当箇所**  
`02-checklist.md` D「別のサービス向けの許可証と、別の発行元の許可証は断られますか」  
`01-questions.md` 「許可証の宛先」

**問題点**  
MCP仕様は、複数の認可サーバーを利用する構成を認めています。「別の発行元」をすべて断るという基準では、信頼済みの複数の発行元を使う実装まで不合格になります。

一方で、受け取った許可証を接続先の業務サービスへそのまま転送することは、仕様で明確に禁止されています。この確認がありません。

**修正案**

確認表を2行に分けます。

- このMCP向けに、信頼を認めた発行元が出した許可証だけを受け付けるか。
- 外部サービスに接続するとき、AI側から受け取った許可証をそのまま渡していないか。

後者は中継役を含む構成で特に重要です。

**根拠URL**  
[MCP仕様・Authorization Server Discovery](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)  
[MCP仕様・Access Token Privilege Restriction](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations)

## 8. 【高】利用停止・許可の取り消し・更新用の秘密情報の確認がない

**該当箇所**  
`01-questions.md` 質問5〜7「許可を更新するとき」「許可証は何分で切れますか」  
`02-checklist.md` D「連絡先と、止める手順が決まっている」

**問題点**  
許可証の期限が短くても、更新用の秘密情報（リフレッシュトークン）が有効なら、新しい許可証を取得できる場合があります。退職、異動、連携解除、情報流出の際に、実際にいつ利用できなくなるかが重要です。

MCP仕様は、秘密情報を安全に保持できない種類のアプリに対して、更新用トークンの交換を必須としています。

**修正案**

> **質問**　利用者の権限を取り消したとき、発行済みの許可証と、自動更新の仕組みはそれぞれいつ使えなくなりますか？  
> **合格の目安**　取り消し後の利用可能時間が社内基準内で、新たな許可証を取得できないことを記録で示せる。

該当する方式では、更新に使った古い秘密情報を再利用できないことも確認します。

**根拠URL**  
[MCP仕様・Token Theft](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations)  
[OAuth 2.1 草案第13版・4.3節](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-v2-1-13#section-4.3)

## 9. 【高】「断られた記録」だけでは正しい理由で拒否されたか分からない

**該当箇所**  
`01-questions.md` 50行目「質問7以外は、どれも『はい、断られます』がよい答えです」  
`02-checklist.md` 冒頭「質問7以外は、『断られる』ことを確かめます」

**問題点**  
サービス停止、入力ミス、テストデータの不備でも操作は失敗します。権限の確認が機能している証拠にはなりません。

さらに、質問4は発行範囲の比較、質問5は更新後の範囲の確認なので、拒否される必要がない場合があります。

**修正案**

> 同じ操作について、許可された条件では成功し、許可されていない条件では実行できないことを、両方見せてもらいます。許可の範囲を確認する質問では、申請内容と結果を比較します。

確認表には「成功した場合の記録」「拒否された理由」を追加します。HTTP方式では、開発会社に認証エラー（401）と権限不足（403）の区別も記録してもらいます。

**根拠URL**  
[MCP仕様・Error Handling](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

## 10. 【中】質問4・5の比較対象が曖昧で、正当な権限変更も不合格になる

**該当箇所**  
`02-checklist.md` 質問4「頼んだ範囲を超えない」  
同質問5「断られるか、元の範囲のまま」

**問題点**  
OAuthでは、申請した範囲と実際の発行範囲が異なることがあります。また、直前の許可証より広くても、当初承認された範囲内であれば正常な更新になり得ます。

MCP仕様も、必要な追加権限を改めて取得する仕組みを認めています。逆に、権限が縮小された正常な更新は、現在の合格条件から漏れています。

**修正案**

- 質問4は「自社が承認した範囲を超える権限が、意図せず付いていませんか」とする。
- 質問5は「追加の承認なしに、自動更新で当初の承認範囲を超える権限を取得できませんか」とする。
- 記録には「申請した範囲・承認した範囲・実際に発行された範囲」を並べる。

申請した範囲を絶対に超えないことを求めるなら、編集部独自の厳しい基準と明記します。

**根拠URL**  
[MCP仕様・Step-Up Authorization Flow](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)  
[OAuth 2.1 草案第13版・1.4.1節、4.3節](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-v2-1-13)

## 11. 【中】ログイン画面が出ることを合格条件にしている

**該当箇所**  
`01-questions.md` 「ログインと同意の画面」  
`02-checklist.md` D「つなぐとき、ログインと同意の画面が出ますか」

**問題点**  
会社の共通ログインを利用している場合や、適切な事前承認がある場合など、毎回画面が表示されない正常な構成があります。

一方、画面が表示されても、どのアプリに何を許すのかが不明確なら十分とはいえません。

**修正案**

> **質問**　誰が、どのアプリに、どの範囲の利用を認めたか確認できますか？  
> **合格の目安**　必要な本人確認と承認が行われる。画面を省略する場合は、その根拠を説明できる。

中継役が外部サービスに接続する構成では、接続するアプリごとに必要な同意を取得していることも確認します。

**根拠URL**  
[MCP仕様・Confused Deputy Problem](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations)  
[OAuth 2.1 草案第13版・4.1節](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-v2-1-13#section-4.1)

## 12. 【中】検査ツールの検証結果から言える範囲を超えている

**該当箇所**  
`01-questions.md` 31〜33行目「入口や設定の不備をよく見つけました」「A評価になる見本もありました」「ツールが見ていない場所がある」

**問題点**  
提示された検証事実から確認できるのは、権限範囲に関する5種類の穴を4つのツールがいずれも不合格にしなかったことです。

「不合格にしなかった」だけでは、検査対象外だったのか、検出できなかったのか、警告は出したものの合格扱いにしたのかを区別できません。「よく見つけた」「A評価」についても、今回提示された事実だけでは裏付けられません。

**修正案**

> 今回用意した25種類のうち、許可の範囲に関する5種類では、4つの検査ツールのいずれも不合格と判定しませんでした。検査結果が合格でも、こうした問題が残る場合があります。

A評価や入口の検出傾向は、元の記録で確認できた場合に限り掲載します。穴の選び方に関する現在の注意書きは残してください。

**根拠URLなし**：編集部から提示された検証事実と、そこから導ける結論の範囲に基づきます。

## 13. 【中】PC内で動くMCPを一括りにしている

**該当箇所**  
`01-questions.md` 96行目「自分のPCの中だけで動くMCPなら」  
`02-checklist.md` 62行目「1と4〜11は対象外になることがあります」

**問題点**  
PC内で動く場合でも、アプリと直接通信する方式（STDIO）と、PC上でWeb通信を受け付ける方式（HTTP）では必要な対策が異なります。

特に後者では、同じネットワーク上の別の端末や、不正なWebページ経由で利用されないための対策が必要です。

**修正案**

基本情報欄に「接続方式」を追加して、確認を分けます。

- **アプリと直接通信する方式**　実行権限、秘密情報の保管、アクセス可能なファイル、配布元を確認する。
- **PC上でWeb通信を受け付ける方式**　自分のPC以外から接続できない設定と、許可していないWebページからの接続を拒否する仕組みも確認する。

**根拠URL**  
[MCP仕様・Protocol Requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)  
[MCP仕様・Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

## 14. 【中】AIによる意図しない送信・削除などの確認が抜けている

**該当箇所**  
`01-questions.md` 「11問に入らない、大事な確認は?」  
`02-checklist.md` D「11問のほかに聞くこと」

**問題点**  
利用者が正式な権限を持っていても、AIが誤った相手にメールを送信したり、意図しないデータを削除したりする問題は残ります。現在の11問だけでは確認できません。

MCPのTools仕様でも、重要な操作に対する利用者の確認と、実行前の入力内容の提示が推奨されています。

**修正案**

Dに次の項目を追加します。

> **質問**　AIが送信・削除・決済などを行う前に、内容を確認して取り消せますか？  
> **合格の目安**　重要な操作では、対象・送信先・金額などを実行前に確認でき、取り消した場合は実行されない。自動実行を認める場合は、その範囲が明確になっている。

MCPサーバーと、実際に利用するAIアプリを組み合わせた状態で確認します。

**根拠URL**  
[MCP仕様・Tools のSecurity Considerations](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## 15. 【低】論文の数字は正しいが、「ログインなし」の表現を正確にしたい

**該当箇所**  
`01-questions.md` 46行目「7,973件のうち、40.55%がログインなしで道具を使える状態」

**問題点**  
7,973件、40.55%という数字は原論文と一致しています。試験用・実演用が多かったこと、顧客管理の実データを参照できた事例が1件あったことも本文で確認できました。

ただし、論文ではAPIキーなどによる認証も区別しています。「ログインなし」では、ログイン画面がなくても認証されている仕組みと混同されます。また、調査対象がインターネット上のMCP全体を代表するとは限りません。

**修正案**

> 研究者がインターネット上で見つけ、稼働を確認したMCPサーバー7,973件のうち、3,233件（40.55%）は、ログインやAPIキーなどによる認証なしで道具を使える状態だったと報告されています。この中から無作為に選んで調べた事例の多くは、試験用や実演用でした。

**根拠URL**  
[論文本文4ページ・表2、Finding 1.1〜1.2](https://arxiv.org/pdf/2605.22333#page=4)

---

## 実際に開いて確認した資料

- [MCP仕様 2026-07-28版・Authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [同・Authorization Security Considerations](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations)
- 関連仕様の[Client Registration](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)、[Authorization Server Discovery](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)、[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)、[Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [MCP公式・Security Best Practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [MCP仕様が参照するOAuth 2.1草案第13版](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-v2-1-13)
- [指定論文のarXiv概要](https://arxiv.org/abs/2605.22333)と[論文PDF本文](https://arxiv.org/pdf/2605.22333)

## 確かめられなかったこと

- 指定された3つのURLはすべて開けました。記憶だけに基づく仕様・論文の指摘はありません。
- 論文の査読通過状況は未確認です。2026年5月21日のarXivへの投稿は確認できました。
- 編集部の検査ログ、各ツールの採点結果、公開プログラムのソースコードは未確認です。編集部の検証については、依頼文で提示された事実を基準にレビューしました。