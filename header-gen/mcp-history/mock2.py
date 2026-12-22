import sys
n, img = sys.argv[1], sys.argv[2]
T = {
"01": ("MCPの2年史 第1回:誕生 ── AIが「つながらなかった」時代と、2024年11月25日",
 "MCP(Model Context Protocol)は、AIとアプリやデータをつなぐ方法を、ひとつの共通ルールにまとめた規格です。2024年11月25日にAnthropicが公開し、それから約4か月半の間に、Microsoft、OpenAI、Googleが相次いで対応を始めるか、対応の方針を表明しました。"),
"02": ("MCPの2年史 第2回:標準になるまで ── リモート接続の普及、安全性の課題、財団への移管",
 "2025年、MCPは開発者向けの仕組みから、一般の利用者がAIアプリを通じて使える仕組みへと広がりました。その一方で、セキュリティの問題が次々に見つかり、規格の運営も作り直されます。そして12月9日、AnthropicはMCPをLinux Foundation傘下の新しい財団に移しました。"),
"03": ("MCPの2年史 第3回:2026年の今と、これから ── 最大の改訂、広がる「つなぐ規格」、残る課題",
 "2026年は、MCPを大規模なサービスで運用するための仕様が整った年でした。その周りには、エージェント同士をつなぐA2A、AIに買い物を任せるUCPやACPなど、新しい「つなぐ規格」が育っています。"),
}
title, lead = T[n]
html = f"""<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>
body{{margin:0;background:#fff;font-family:"Hiragino Sans","Yu Gothic UI","Meiryo",sans-serif;color:#08131a}}
.bar{{height:56px;border-bottom:1px solid #e6e6e6;background:#fff}}
.hero{{max-width:960px;margin:24px auto 0}} .hero img{{width:100%;display:block;border-radius:4px}}
.body{{max-width:620px;margin:32px auto;padding:0 16px}}
h1{{font-size:28px;line-height:1.5;font-weight:700;margin:0 0 16px}}
.by{{font-size:13px;color:#666;margin-bottom:24px}} p{{font-size:16px;line-height:2}}
@media(max-width:600px){{.hero{{margin:0}} .hero img{{border-radius:0}} h1{{font-size:22px}}}}
</style></head><body><div class="bar"></div><div class="hero"><img src="{img}"></div>
<div class="body"><h1>{title}</h1><div class="by">Protokolla(プロトコラ)</div><p>{lead}</p></div></body></html>"""
open(f"mock-{n}-v2.html","w",encoding="utf-8").write(html)
