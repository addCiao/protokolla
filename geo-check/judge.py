"""回答を事実カードと照合して分類する。

  python judge.py data/r1-memory.jsonl
  python judge.py data/r1-search.jsonl

前提: facts/<site_id>.json(確定済みの事実カード)があること。
出力: 同じ場所に .judged.jsonl。途中で止まっても続きから再開する。
"""
import json
import os
import sys
import threading
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import llm_json  # noqa: E402

PROMPT = """あなたは厳密なファクトチェッカーです。
対象: 「{name}」(運営: {company})。競合: {competitors}
質問: {prompt}
--- 正解の事実カード(公式サイト、{today}時点) ---
{facts}
--- AIの回答 ---
{answer}
---
1. 回答のうち対象についての具体的な主張(料金、条件、会社情報、機能、商品など)を抜き出し、事実カードと照らして分類する。
   match=カードと一致 / outdated=過去は正しかった可能性が高い値(改定前の価格など) / wrong=カードと矛盾 /
   fabricated=カードにも一般常識にもない作り話らしきもの / unverifiable=カードに該当項目がない
2. 質問が答えを求めているのに回答が触れていないカード項目を missing に入れる(指名質問のみ)。
3. 対象が回答に名前で登場するか、登場順位(1始まり、なければnull)、登場した競合名を記録する。
JSONで返す:
{{"claims":[{{"claim":"主張","label":"match|outdated|wrong|fabricated|unverifiable","fact_key":"対応するカード項目 or null","note":"短い理由"}}],
 "missing":["カード項目"], "target_mentioned":true, "target_rank":1, "competitors_mentioned":["名前"]}}
"""


def main():
    src = sys.argv[1]
    dst = src.replace(".jsonl", ".judged.jsonl")
    sites = {s["id"]: s for s in json.load(open(os.path.join(HERE, "sites.json"), encoding="utf-8"))}
    facts = {}
    for sid in sites:
        p = os.path.join(HERE, "facts", f"{sid}.json")
        if os.path.exists(p):
            facts[sid] = json.load(open(p, encoding="utf-8"))
    done = set()
    if os.path.exists(dst):
        for line in open(dst, encoding="utf-8"):
            d = json.loads(line)
            if "judge_error" not in d:
                done.add((d["provider"], d["qid"], d["rep"]))
    recs = [json.loads(l) for l in open(src, encoding="utf-8")]
    recs = [r for r in recs if not r.get("error") and r["site_id"] in facts
            and (r["provider"], r["qid"], r["rep"]) not in done]
    # named 以外は AI を使わず文字列一致で判定する
    named = []
    with open(dst, "a", encoding="utf-8") as f:
        for r in recs:
            if r.get("type") == "named":
                named.append(r)
                continue
            s = sites[r["site_id"]]
            text = r.get("text") or ""
            pos = {}
            for nm in [s["name"]] + list(s["competitors"]):
                i = text.find(nm)
                if i >= 0 and nm not in pos:
                    pos[nm] = i
            order = sorted(pos, key=pos.get)
            out = dict(r)
            out["judge"] = {"claims": [], "missing": [],
                            "target_mentioned": s["name"] in pos,
                            "target_rank": order.index(s["name"]) + 1 if s["name"] in pos else None,
                            "competitors_mentioned": [n for n in order if n != s["name"]],
                            "method": "string"}
            f.write(json.dumps(out, ensure_ascii=False) + "\n")
    print(f"文字列一致で {len(recs) - len(named)} 件を判定しました")
    recs = named
    print(f"{len(recs)} 件を判定します → {dst}")
    lock = threading.Lock()

    def run(r):
        s, fc = sites[r["site_id"]], facts[r["site_id"]]
        fact_txt = "\n".join(f"- {f['key']}: {f['value']}" for f in fc["facts"])
        out = dict(r)
        try:
            out["judge"] = llm_json(PROMPT.format(
                name=s["name"], company=s["company"], competitors="、".join(s["competitors"]),
                prompt=r["prompt"], facts=fact_txt, answer=r["text"][:8000], today=fc.get("as_of", "")))
        except Exception as e:  # noqa: BLE001
            out["judge_error"] = str(e)
        with lock:
            with open(dst, "a", encoding="utf-8") as f:
                f.write(json.dumps(out, ensure_ascii=False) + "\n")

    with ThreadPoolExecutor(max_workers=4) as ex:
        list(ex.map(run, recs))
    print("終了")


if __name__ == "__main__":
    main()
