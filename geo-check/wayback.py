"""「古い」「誤り」と判定された主張が、公式サイトの過去のどの時点と一致するかを調べる。

  python wayback.py data/r1-memory.judged.jsonl

やり方: 事実カードの出典URLについて、Wayback Machineの保存版を半年ごとに取得し、
主張に含まれる数字や語句が本文にあるかを見る。一致した最も新しい時点を「記憶の時点」とする。
出力: data/<...>.wayback.json(主張ごとの一致時点)と cache/wayback/ の保存版キャッシュ。
"""
import hashlib
import json
import os
import re
import sys
import time
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import fetch, to_text  # noqa: E402

CACHE = os.path.join(HERE, "cache", "wayback")
POINTS = ["20230101", "20230701", "20240101", "20240701", "20250101", "20250701", "20260101", "20260701"]


def snapshot(url, ts):
    """ts に最も近い保存版の本文を返す(キャッシュあり)。"""
    os.makedirs(CACHE, exist_ok=True)
    key = hashlib.sha1(f"{url}|{ts}".encode()).hexdigest()
    p = os.path.join(CACHE, key + ".json")
    if os.path.exists(p):
        return json.load(open(p, encoding="utf-8"))
    api = "https://archive.org/wayback/available?url=" + urllib.parse.quote(url, safe="") + "&timestamp=" + ts
    res = {"ts": None, "text": ""}
    try:
        _, body = fetch(api)
        snap = json.loads(body).get("archived_snapshots", {}).get("closest")
        if snap and snap.get("available"):
            _, page = fetch(snap["url"])
            res = {"ts": snap["timestamp"], "text": to_text(page)}
        time.sleep(1.5)
    except Exception as e:  # noqa: BLE001
        res["error"] = str(e)
    json.dump(res, open(p, "w", encoding="utf-8"), ensure_ascii=False)
    return res


def tokens(claim):
    """主張から照合に使う数字(価格など)を取り出す。"""
    nums = re.findall(r"\d[\d,]*(?:\.\d+)?", claim)
    return [n.replace(",", "") for n in nums if len(n.replace(",", "")) >= 3]


def main():
    src = sys.argv[1]
    facts_dir = os.path.join(HERE, "facts")
    out = []
    for line in open(src, encoding="utf-8"):
        r = json.loads(line)
        j = r.get("judge") or {}
        fc_path = os.path.join(facts_dir, f"{r['site_id']}.json")
        if not os.path.exists(fc_path):
            continue
        fc = json.load(open(fc_path, encoding="utf-8"))
        urls = sorted({f.get("url") for f in fc["facts"] if f.get("url")})
        for c in j.get("claims", []):
            if c.get("label") not in ("outdated", "wrong"):
                continue
            toks = tokens(c["claim"])
            if not toks:
                continue
            hits = []
            for u in urls:
                for ts in POINTS:
                    s = snapshot(u, ts)
                    flat = s.get("text", "").replace(",", "")
                    if s.get("ts") and all(t in flat for t in toks):
                        hits.append({"url": u, "snapshot": s["ts"]})
            out.append({"provider": r["provider"], "mode": r["mode"], "qid": r["qid"], "rep": r["rep"],
                        "site_id": r["site_id"], "claim": c["claim"], "label": c["label"], "tokens": toks,
                        "matched_snapshots": hits,
                        "latest_match": max((h["snapshot"] for h in hits), default=None)})
    dst = src.replace(".judged.jsonl", ".wayback.json")
    json.dump(out, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    n = sum(1 for o in out if o["latest_match"])
    print(f"{len(out)} 件の主張のうち {n} 件で過去のページと一致 → {dst}")


if __name__ == "__main__":
    main()
