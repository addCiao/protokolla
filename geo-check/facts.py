"""公式サイトを巡回して「事実カード」の下書きを作る。

  python facts.py            # 全サイト
  python facts.py kintone    # 1サイトだけ

出力: facts/<site_id>.draft.json(AIの抜き出し)。人が確認して facts/<site_id>.json として確定する。
"""
import json
import os
import sys
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import fetch, links, llm_json, to_text  # noqa: E402

KEYWORDS = ["price", "plan", "pricing", "料金", "価格", "プラン", "company", "about", "会社概要", "企業情報",
            "運営会社", "faq", "よくある", "送料", "定期", "subscription", "feature", "機能"]
MAX_PAGES = 10

PROMPT = """あなたは調査員です。以下は「{name}」({category})の公式サイトの本文です。
AIアシスタントの回答の正誤を確かめるための「事実カード」を作ります。
ページに書かれている事実だけを抜き出してください。推測や一般知識は入れないこと。
重視する項目: 料金・価格(プラン名、月額/年額、税込/税抜、最低契約数、送料、割引条件)、
運営会社名、設立年、所在地、主な機能・商品、対象顧客、改定日や「〜から」の適用日、無料プランの制限。
15〜25項目。金額は原文の表記のまま。

JSONで返す: {{"facts": [{{"key": "短い項目名", "value": "値", "url": "出典URL", "quote": "根拠の原文(60字以内)"}}]}}

--- 本文 ---
{body}
"""


def crawl(site):
    seen, pages, queue = set(), [], list(site["urls"])
    host = urllib.parse.urlparse(site["urls"][0]).netloc if site["urls"] else ""
    while queue and len(pages) < MAX_PAGES:
        u = queue.pop(0).split("#")[0]
        if u in seen:
            continue
        seen.add(u)
        try:
            final, page = fetch(u)
        except Exception as e:  # noqa: BLE001
            print(f"  [取得失敗] {u}: {e}")
            continue
        pages.append((final, to_text(page)[:12000]))
        for lu, label in links(final, page):
            p = urllib.parse.urlparse(lu)
            if p.netloc == host and lu not in seen and any(k in (lu + label).lower() for k in KEYWORDS):
                queue.append(lu)
    return pages


def main():
    sites = json.load(open(os.path.join(HERE, "sites.json"), encoding="utf-8"))
    only = sys.argv[1:]
    os.makedirs(os.path.join(HERE, "facts"), exist_ok=True)
    for s in sites:
        if (only and s["id"] not in only) or not s["urls"]:
            continue
        print(f"[{s['id']}] 巡回中")
        pages = crawl(s)
        body = "\n\n".join(f"### URL: {u}\n{t}" for u, t in pages)[:60000]
        card = llm_json(PROMPT.format(name=s["name"], category=s["category"], body=body))
        card["site_id"] = s["id"]
        card["pages"] = [u for u, _ in pages]
        path = os.path.join(HERE, "facts", f"{s['id']}.draft.json")
        json.dump(card, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print(f"  → {len(card.get('facts', []))} 項目 {path}")


if __name__ == "__main__":
    main()
