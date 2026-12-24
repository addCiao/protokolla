# MCPを検査するMCP: 検証一式(2026-12-23)
企画Doc: https://claude.ai/artifact/JpaMUkLtf7wAdkZ5D7GCxC
- testbed/bed.mjs: 正しい見本と25個の穴(HOLES=穴の名前 node bed.mjs ポート)。ループバック専用。公開環境に置かない
- testbed/truth.mjs, check.mjs: 穴が本当に開いているかの確認
- testbed/proto.mjs: 既存ツールが見逃した穴の検査の試作
- testbed/one.sh, p1.sh, ns.sh, nsrun.py: 外部と切り離して各ツールを動かす。ツールの置き場所は作業時のもの(../ap, ../jam, ../vsh, ../cf)なので、使うときは入れ直す
- results/: existing-tools.txt(4ツール)、prototype.jsonl(試作)
- 使った版: mcp-authprobe 0.13.0 / @mcpjam/cli 7.7.0 / shriramkv/mcp-auth-probe 61903ac / caliberfoundry/mcp-oauth-security-auditor b33d4de
- 注意: oauth-security-auditorの「認証なし」はno-auth,origin-uncheckedの組で発見と数えた。MCPJamはSOFT=1の2回目も合わせて数えた
