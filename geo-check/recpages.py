"""検索ありの回答が引用したページから、推薦・比較ページを集めて「推薦の空白」を出す。

  python recpages.py data/r1-search.jsonl

1. 引用URLを質問のサイトごとに集計(どのAIに何回引用されたか)
2. 各ページを取得し、ページの種類と掲載ブランドをAIで読み取る(cache/pages/ に保存)
3. サイトごとに「競合は載っているが対象は載っていない」ページを一覧にする
出力: data/<round>-recpages.json と data/<round>-gaps.csv と data/<round>-ranking.csv
"""
import collections
import csv
import hashlib
import json
import os
import sys
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import fetch, llm_json, to_text  # noqa: E402

CACHE = os.path.join(HERE, "cache", "pages")

PROMPT = """以下はWebページの本文です。カテゴリ「{category}」の観点で読んでください。
1. page_type: comparison(比較・おすすめ・ランキング記事) / review(個別レビュー・口コミ) / official(企業の公式ページ) / news / qa(Q&Aサイト・掲示板) / other
2. 公開元(媒体名・会社名)
3. ページ内で紹介・推薦されている製品/サービス/ブランド名をすべて(紹介順)
4. 次の名前がそれぞれ載っているか: {names}
JSONで返す: {{"page_type":"...","publisher":"...","brands":["..."],"listed":{{"名前":true}}}}
--- URL: {url}
{body}
"""


def read_page(url, category, names):
    os.makedirs(CACHE, exist_ok=True)
    p = os.path.join(CACHE, hashlib.sha1((url + "|" + category).encode()).hexdigest() + ".json")
    if os.path.exists(p):
        return json.load(open(p, encoding="utf-8"))
    try:
        final, page = fetch(url)
        info = llm_json(PROMPT.format(category=category, names="、".join(names), url=final,
                                      body=to_text(page)[:30000]))
        info["final_url"] = final
    except Exception as e:  # noqa: BLE001
        info = {"error": str(e)}
    json.dump(info, open(p, "w", encoding="utf-8"), ensure_ascii=False)
    return info


def main():
    src = sys.argv[1]
    rnd = os.path.basename(src).split("-")[0]
    sites = {s["id"]: s for s in json.load(open(os.path.join(HERE, "sites.json"), encoding="utf-8"))}
    cites = collections.defaultdict(lambda: collections.defaultdict(lambda: collections.Counter()))
    for line in open(src, encoding="utf-8"):
        r = json.loads(line)
        for c in r.get("citations", []):
            u = c["url"].split("#")[0]
            u = urllib.parse.urlunparse(urllib.parse.urlparse(u)._replace(query=""))  # utm等を落とす
            cites[r["site_id"]][u][r["provider"]] += 1

    result, gaps, ranking = {}, [], []
    for sid, urls in cites.items():
        s = sites[sid]
        names = [s["name"]] + s["competitors"]
        own_host = {urllib.parse.urlparse(u).netloc for u in s["urls"]}
        pages = []
        for u, cnt in sorted(urls.items(), key=lambda kv: -sum(kv[1].values())):
            info = read_page(u, s["category"], names)
            row = {"url": u, "cited": sum(cnt.values()), "by": dict(cnt),
                   "own": urllib.parse.urlparse(u).netloc in own_host, **info}
            pages.append(row)
            ranking.append([sid, s["category"], u, info.get("publisher"), info.get("page_type"),
                            row["cited"], json.dumps(dict(cnt), ensure_ascii=False)])
            listed = info.get("listed") or {}
            comp_on = [n for n in s["competitors"] if listed.get(n)]
            if (not row["own"] and info.get("page_type") in ("comparison", "review", "qa")
                    and comp_on and not listed.get(s["name"])):
                gaps.append([sid, s["name"], u, info.get("publisher"), info.get("page_type"),
                             row["cited"], "、".join(comp_on)])
        result[sid] = pages
        n_gap = sum(1 for g in gaps if g[0] == sid)
        print(f"[{sid}] 引用ページ {len(pages)} 件、推薦の空白 {n_gap} 件")

    d = os.path.dirname(src)
    json.dump(result, open(os.path.join(d, f"{rnd}-recpages.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    with open(os.path.join(d, f"{rnd}-gaps.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["site_id", "対象", "URL", "公開元", "種類", "引用回数", "載っている競合"])
        w.writerows(gaps)
    with open(os.path.join(d, f"{rnd}-ranking.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["site_id", "カテゴリ", "URL", "公開元", "種類", "引用回数", "AI別"])
        w.writerows(sorted(ranking, key=lambda x: (x[0], -x[5])))
    print("終了")


if __name__ == "__main__":
    main()
