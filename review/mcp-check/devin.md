> 未完了:10分の上限で打ち切り。最終回答の1件目の途中までしか出力されていない(2026-12-23、swe-2-1-max)。

### 1. 【高】「未登録アプリは断られる」は、仕様に正しいMCPまで不合格にしかねない

- **該当:** `01-questions.md`「登録していないアプリからの申し込みは、断られますか?」、 `02-checklist.md`「断られる。認めるアプリの決め方も説明できる」[01-questions.md:85-86](file:///C:/dev/protokolla/review/mcp-check/01-questions.md#L85-L86)
- **問題:** MCP 2026-07-28版は、事前登録だけでなく Client ID Metadata Documents(CIMD) と Dynamic Client Registration(DCR) も認めています。CIMDは「事前の関係がない」場面を想定しており、DCRも非推奨とはいえ後方互換のため仕様内に残っています。したがって、事前登録されていないクライア
