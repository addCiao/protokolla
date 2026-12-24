# Devin（swe-2-1-max）によるレビュー — 2026-12-24

（1回目は途中で応答が切れたため、2回目の結果です）

依頼書にはファイル出力とありますが、ご指示に従い、ファイルは作成・変更せずここに出します。前版との差分は、02では新章と出典追加、01では新章と導入・手順・出典の更新です。

## 指摘（重い順）

### 1. 「接続口」の定義と、紹介している実例が食い違っている

- **場所:** `01-what-is-mcp.md` 22行・53行  
  「MCPサーバー……この記事では『接続口』と呼びます」「公式の接続口でつなぎました」  
  [01-what-is-mcp.md:15-24](file:///C:/dev/protokolla/drafts/zukan-mcp/01-what-is-mcp.md#L15-L24) [01-what-is-mcp.md:47-63](file:///C:/dev/protokolla/drafts/zukan-mcp/01-what-is-mcp.md#L47-L63)
- **問題:** 記事内では「接続口＝MCPサーバー」と定義しているのに、FlowByteの例で出てくる「公式の接続口」は、Claudeに追加するXeroコネクタです。元記事たちは、Xeroコネクタ、Xero MCP、カスタム接続、Claude Coworkのブラウザ操作を別の方法として扱っています。このままだと、「読むだけのコネクタ」の話と、「書き込めるXero MCPサーバー」の話が混ざります。読者がXero MCPを読むだけだと誤解すると、安全上まずいです。
- **直し方の案:** 名称を分けてください。例:「ClaudeのXeroコネクタ（公式・読むだけ）」「Xero公式MCPサーバー（開発者向け。権限によって書き込める）」「FlowByteのカスタム接続」「Claude Coworkのブラウザ操作」。章の最初に「4つは接続方式が違うので、MCPだけの成績表ではない」と断るのが安全です。
- **根拠:** FlowByteは「In Claude, open Plugins and search for Xero」「The connector is built by Xero」「it is read-only」としたうえで、後半を「One step further: a custom connector」と分けています。The Rolloutは「1. The Claude connector」「2. The Xero MCP」「3. The built-in browser」と明確に三分割し、コネクタは「It can’t change a thing」、Xero MCPは「it can draft bills, invoices and journals」、ブラウザだけが「reconcile」できると書いています。

### 2. 「傾向は見えます」は、4篇から言える範囲を超えている

- **場所:** `01-what-is-mcp.md` 63行  
  「4つを並べると傾向は見えます。『読む、探す、一覧にする』は役に立ったという報告が多く、『書き込む』では間違いが起きています」  
  [01-what-is-mcp.md:61-64](file:///C:/dev/protokolla/drafts/zukan-mcp/01-what-is-mcp.md#L61-L64)
- **問題:** 4篇は接続方式も目的も違う、書き手の自己申告です。しかも、書き込みの成功例も入っています。FlowByteはカスタム接続で10件中9件の仕入請求書を登録し、重複を避け、記帳ミスを直したと書いています。The RolloutもXero MCPでの下書きや、ブラウザ操作での照合を成功例として出しています。Cimbaの失敗は重要ですが、「傾向」とまでは言えません。
- **直し方の案:** 例:「読む、探す、一覧にする用途の成功例は複数ありました。書き込みにも成功例はありますが、接続方式や製品で差が大きく、CimbaのQuickBooksの例では重大な誤記帳が起きています。だから、書き込みは小さく試し、人が確認できる形にしてください。」
- **根拠:** FlowByteは「My team built a custom connector…so Claude can read the books and write to them」「added and approved 9 of the 10 bills」「skipped the duplicate」と書き、家賃の移動、重複請求書の取消し、未送信請求書の承認も記しています。The Rolloutは冒頭で「one drafts, one reconciled my bank lines」と書いています。Cimbaは2,000ドルが全額Interest Expenseに入り、loanは25,000ドルのままだったとしています。

### 3. 本来の機能なら大丈夫、と読めてしまう。条件4・3・6の分け方が足りない

- **場所:** `02-seven-conditions.md` 53行  
  「本来の機能なら、その機能が自社に要るかを考えます。要らなければ使わない、が答えです」  
  [02-seven-conditions.md:44-53](file:///C:/dev/protokolla/drafts/zukan-mcp/02-seven-conditions.md#L44-L53)
- **問題:** 元記事は、本来の機能でも「危険な能力」になりうると書いています。画面取得、JavaScript実行、任意URLへの移動は、隠れた脆弱性ではなくても、AIに渡す権限としては重いものです。「必要か」だけでなく、誰に、どの範囲で渡すか、送信や削除の前に人が止められるかを見る必要があります。また、警告の意味を判断できるまでは、02冒頭の基準では「わからない」なので、実際の業務データを使わないはずです。その橋渡しが書かれていません。
- **直し方の案:** 例:「警告の意味が分かるまでは『わからない』として、実際の業務データをつなぎません。本来の機能でも、AIに渡してよい力かは別に考えます。要らなければ使わず、必要なら条件3のように範囲を絞り、条件6のように人が止められるかを確かめます。」
- **根拠:** AppSecSantaは、ブラウザ自動化の検出について「These are ‘risky capabilities’ — tools that are dangerous by design — not hidden vulnerabilities」とし、「whether you trust the AI agent enough to grant browser-level access」が問題だと書いています。02の冒頭では、条件2〜5が「いいえ」か「わからない」なら「実際の業務データを使わない」となっています [02-seven-conditions.md:17-24](file:///C:/dev/protokolla/drafts/zukan-mcp/02-seven-conditions.md#L17-L24)。

### 4. AppSecSantaの調査対象と範囲が抜けていて、一般化しすぎている

- **場所:** `02-seven-conditions.md` 48行  
  「公開されている33のMCPサーバーを検査ツールにかけました」  
  [02-seven-conditions.md:44-53](file:///C:/dev/protokolla/drafts/zukan-mcp/02-seven-conditions.md#L44-L53)
- **問題:** 27件・6件の数字は、ローカルで動く33件のMCPサーバーに対する、Cisco mcp-scannerのパターンマッチングの結果です。2026年4月の時点では2つのツールで調べ、3つ目のmcp-auditは後から足されています。「公開されている33のMCPサーバー」だけだと、リモートMCPや公式コネクタ一般にも当てはまるように読めます。
- **直し方の案:** 例:「Suphi Cankurt氏は2026年4月、ローカルで動く公開MCPサーバー33件を2つの検査ツールで調べました。うちCisco mcp-scannerのパターンマッチングが出した検出は27件で…」。そのうえで「少なくとも、この種のパターンマッチングでは」と範囲を限定してください。
- **根拠:** 元記事は「I analyzed 33 MCP servers with two open-source … tools … versions available at time of the April 2026 audit」「I ran the first two in April 2026 on 33 local servers」と書いています。27件については「the pattern-matching scanner flagged 27 patterns in 10 servers」、ツール比較表では「Cisco mcp-scanner … 27 detections on 33 servers」です。

### 5. 「残りは」の内訳が原文より単純化されすぎている。6件という数も著者の分類として書く方が安全

- **場所:** `02-seven-conditions.md` 48行  
  「残りは、『先にこの道具を使ってください』という普通の説明や、画面を撮る道具が画面を撮れる、といった本来の機能への警告でした」
- **問題:** 原文の内訳は、標準的な説明8件、本来の機能10件、明らかな誤検出3件、気にすべきもの6件です。今の文だと、残り21件すべてが「普通の説明」か「本来の機能」に見えます。また原文の詳細表には分類の揺れがあり、tool poisoningの行ではpostgres側もfalse positiveと書く一方、後の「Genuine concerns」ではpostgresの`pg_manage_query`を挙げています。6件は客観的に確定した数というより、著者の精査結果として書く方が安全です。
- **直し方の案:** 例:「残り21件は著者の分類で、標準的な説明8件、本来の機能10件、明らかな誤検出3件でした。なお、詳細表には分類の揺れがあるため、ここでは著者のまとめた数として扱います。」
- **根拠:** 元記事「How accurate is pattern-based scanning…」では「8 are standard MCP instructions, 10 are designed functionality, 3 are clear false positives, and 6 are genuine security concerns」としています。一方、「Detection breakdown」のTool Poisoning行では「Both are false positives … postgres query management」とあり、「Genuine concerns」では「henkey/postgres `pg_manage_query` … deserve more scrutiny」と書かれています。

### 6. 「確認が29秒で終わった」は、原文より強い

- **場所:** `01-what-is-mcp.md` 54行  
  「確認が29秒で終わった(The Rollout、2026年10月)」  
  [01-what-is-mcp.md:53-56](file:///C:/dev/protokolla/drafts/zukan-mcp/01-what-is-mcp.md#L53-L56)
- **問題:** 原文が言っているのは、24回の読み取り呼び出しで、銀行取引88件と請求書・売上請求書92件を29秒で読んだことです。確認が正しかったか、人が結果を検証したかまでは書いていません。「確認が終わった」は、正確さまで保証されたように聞こえます。
- **直し方の案:** 「90日分のGST確認で、180件近い記録を29秒で読んだ」または「読み取りは29秒だった」にしてください。
- **根拠:** The Rolloutは「24 read-only calls, 29 seconds, nothing changed」「Mine read 88 bank transactions and 92 bills and invoices in 29 seconds」と書いています。速度と読取件数の話で、正確性の検証ではありません。

### 7. 「人が押すボタン」だけでは、Cimbaの主張より弱い

- **場所:** `02-seven-conditions.md` 49行・53行  
  「AIの注意書きだけでは止まらない」「実行の前に人が押すボタンが要ります」  
  [02-seven-conditions.md:47-54](file:///C:/dev/protokolla/drafts/zukan-mcp/02-seven-conditions.md#L47-L54)
- **問題:** 条件6本文とは正面から矛盾しませんが、Cimbaが対置しているのは、警告文と「正確な内容を見せる確認ゲート」です。単なるボタンや「よろしいですか」なら、忙しい人が押し通す可能性があります。02の条件6には「相手と中身が表示され、取り消せる」とあるので、新章でもそこを落とさない方がよいです。また「注意書きだけでは止まらない」は原文の rhetoricalな表現に近く、証明されているのは「警告文は確実な防止策にならない」までです。
- **直し方の案:** 見出しは「AIの注意書きだけに頼れない」。案内は「何を登録・送信・削除するかを表示し、人が確認して取り消せる仕組みが要ります」。
- **根拠:** Cimbaは「Text does not stop a click」「A warning is a behavior. A gate is architecture」とし、自社側の例では「the exact journal entry previewed」「held it behind a Confirm gate」と書いています。条件6本文でも「送信、削除、支払いの前に、相手と中身が表示され、取り消せるか」となっています [02-seven-conditions.md:158-164](file:///C:/dev/protokolla/drafts/zukan-mcp/02-seven-conditions.md#L158-L164)。

### 8. 利害関係は書かれているが、Cimbaについては強さが足りない

- **場所:** `01-what-is-mcp.md` 61行、`02-seven-conditions.md` 49行  
  「Cimbaは、競合する会計AIを売る会社です」「競合する製品を売る会社の記事です」  
  [01-what-is-mcp.md:59-63](file:///C:/dev/protokolla/drafts/zukan-mcp/01-what-is-mcp.md#L59-L63)
- **問題:** 最低限の注意書きはあります。ただ、Cimbaの記事は単なる競合企業の感想ではなく、自社製品とClaudeを6つの作業で比較し、自社製品は全件成功、Claudeは2件だけという結論を出し、最後にデモへ誘導する記事です。宣伝色の強さが分かるように書いた方が、読者が証拠の重さを判断できます。
- **直し方の案:** 例:「Cimbaは、自社製品とClaudeを比較し、自社製品が6項目中6項目できたと述べてデモへ誘導している会社の記事です。」
- **根拠:** Cimbaは「On identical data, Claude completed two…Cimba completed all six」とし、末尾で「Cimba is proactive AI…」「book a demo」と案内しています。

### 9. FlowByteとThe Rolloutの利害も、もう少し具体的にした方がよい

- **場所:** `01-what-is-mcp.md` 61行  
  「FlowByteとThe Rolloutの書き手は、AIの導入を手伝う仕事をしています」
- **問題:** 方向は合っていますが、FlowByteはカスタム接続による請求書登録・修正の成功例を、そのまま自社の受託業務に誘導しています。The Rolloutも「Xero」と返信すればPhloでのやり方を教えるとし、設定業務の相談に誘導しています。成功例が営業資料を兼ねていることが分かる方が公平です。
- **直し方の案:** 例:「FlowByteはカスタム接続の構築を売る会社、The Rolloutの書き手は導入設定の相談に誘導しています。」
- **根拠:** FlowByteは「If you want the second part…that is what we build at FlowByte」「Book a free consultation」と書いています。The RolloutはPSで「Want this set up for your practice or business? Reply “Xero”…at Phlo」と書いています。

### 10. 専門用語・分かりにくい文

- **場所:** 複数
- **問題と直し方の案:**
  - `02-seven-conditions.md` 48行「パソコンの中の鍵」→「パソコン内の認証情報ファイル」が親切です。元記事が指すのは`.ssh/`や`.aws/`にある認証情報です。
  - `01-what-is-mcp.md` 54行「税の処理がおかしい4,500ドルの送金」→何がおかしいかが分かりにくいです。「貸し手からの送金なのに、409ドルのGST（日本の消費税に近い税）が計上されていた」程度にすると具体的です。
  - `01-what-is-mcp.md` 53行「家賃の付け間違い」→「厨房の家賃6,500ドルを広告費に記帳するミス」の方が分かりやすいです。
  - `01-what-is-mcp.md` 54行「本物の顧客」→「実際の顧客の帳簿」の方が自然です。
- **根拠:** AppSecSantaはcredential files in `.ssh/`, `.aws/`と書いています。The Rolloutは「$4,500 bank wire coded to Legal expenses with $409 of GST claimed…A wire from a lender has no GST」と書いています。FlowByteは「Kitchen rent of $6,500 booked to Advertising & Marketing」と書いています。

## 補足

開けた記事では、AppSecSantaの33件・27件・6件・2026年4月、Cimbaの2,000ドル・2,124.50ドル・4,187.02ドル、FlowByteの63,300ドル・49,400ドル、The Rolloutの88件・92件・29秒・約30分という主要数字は、原稿とおおむね一致していました。編集部が再検証していないことも、01の49行、02の51行で明記できています。

## 元記事を開けたか

**開けた記事**

- AppSecSanta: 開けました。最終更新は2026年7月2日、4月の調査部分と後から追加されたmcp-auditの部分があることを確認。
- Cimba: 開けました。2026年8月18日付を確認。
- FlowByte: 開けました。2026年11月25日付を確認。
- The Rollout: 開けました。本文ページには日付が見えにくかったため、同サイトのArchiveも開き、2026年10月3日付を確認。

**開けなかった記事**

- Medium: 開けませんでした。本文取得は403で拒否されました。検索結果の抜粋では、2026年2月11日付、「What was our margin in 2025?」「Thirty seconds later」、10分・1時間という記述は原稿と一致していましたが、全文を開けたとは扱いません。書き手の利害や限定事項の有無は確認できていません。
