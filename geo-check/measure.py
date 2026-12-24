"""質問を各社APIに投げ、回答をJSONLに追記する。

使い方:
  python measure.py --mode memory --round r1
  python measure.py --mode search --round r1
  python measure.py --mode search --round r1 --limit 10   # 試運転(先頭10問・1回ずつ)
  python measure.py --check                               # キーとモデル名の確認だけ

途中で止まっても、同じコマンドをもう一度実行すれば済んだ分は飛ばして続きから回る。
結果: data/<round>-<mode>.jsonl
"""
import argparse
import csv
import json
import os
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from providers import CALLERS, KEYS  # noqa: E402


def load(prompts_file="prompts.csv"):
    with open(os.path.join(HERE, "config.json"), encoding="utf-8") as f:
        cfg = json.load(f)
    with open(os.path.join(HERE, prompts_file), encoding="utf-8") as f:
        prompts = list(csv.DictReader(f))
    return cfg, prompts


def enabled(cfg):
    out = {}
    for name, p in cfg["providers"].items():
        if not p.get("enabled"):
            continue
        if not os.environ.get(KEYS[name]):
            print(f"[skip] {name}: 環境変数 {KEYS[name]} がありません")
            continue
        out[name] = p
    return out


def check(cfg):
    ok = True
    for name, p in enabled(cfg).items():
        for mode in ("memory", "search"):
            try:
                r = CALLERS[name]("日本の首都はどこ?一言で。", mode, p)
                print(f"[ok] {name} {mode} model={r['raw_model']} searched={r['searched']} text={r['text'][:40]!r}")
            except Exception as e:  # noqa: BLE001
                ok = False
                print(f"[NG] {name} {mode}: {e}")
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["memory", "search"])
    ap.add_argument("--round", default="r1")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--reps", type=int, default=0)
    ap.add_argument("--only", default="", help="カンマ区切りのプロバイダ名に限定")
    ap.add_argument("--types", default="", help="質問の型に限定(例: category,compare)")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--prompts", default="prompts.csv", help="質問のCSV(geo-check からの相対パス)")
    a = ap.parse_args()
    cfg, prompts = load(a.prompts)
    if a.check:
        sys.exit(0 if check(cfg) else 1)
    if not a.mode:
        ap.error("--mode が必要です")
    provs = enabled(cfg)
    if a.only:
        provs = {k: v for k, v in provs.items() if k in a.only.split(",")}
    reps = a.reps or (1 if a.limit else cfg["reps"])
    if a.types:
        prompts = [q for q in prompts if q["type"] in a.types.split(",")]
    if a.limit:
        prompts = prompts[: a.limit]

    os.makedirs(os.path.join(HERE, "data"), exist_ok=True)
    out = os.path.join(HERE, "data", f"{a.round}-{a.mode}.jsonl")
    done = set()
    if os.path.exists(out):
        with open(out, encoding="utf-8") as f:
            for line in f:
                d = json.loads(line)
                if not d.get("error"):
                    done.add((d["provider"], d["qid"], d["rep"]))

    jobs = [(n, p, q, r) for n, p in provs.items() for q in prompts for r in range(1, reps + 1)
            if (n, q["qid"], r) not in done]
    print(f"{len(jobs)} 件を実行します(済み {len(done)} 件) → {out}")
    lock = threading.Lock()

    def run(job):
        name, p, q, rep = job
        t0 = time.time()
        rec = {"round": a.round, "mode": a.mode, "provider": name, "model": p["model"],
               "site_id": q["site_id"], "qid": q["qid"], "type": q["type"], "prompt": q["text"], "rep": rep,
               "at": datetime.now(timezone.utc).isoformat()}
        try:
            rec.update(CALLERS[name](q["text"], a.mode, p))
        except Exception as e:  # noqa: BLE001
            rec["error"] = str(e)
        rec["sec"] = round(time.time() - t0, 1)
        with lock:
            with open(out, "a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        return rec

    n_err = 0
    with ThreadPoolExecutor(max_workers=cfg.get("parallel", 4)) as ex:
        futs = [ex.submit(run, j) for j in jobs]
        for i, fu in enumerate(as_completed(futs), 1):
            r = fu.result()
            if r.get("error"):
                n_err += 1
                print(f"[err] {r['provider']} {r['qid']}#{r['rep']}: {r['error'][:200]}")
            if i % 50 == 0:
                print(f"{i}/{len(jobs)} 完了(エラー {n_err})")
    print(f"終了: {len(jobs)} 件、エラー {n_err} 件。エラー分はもう一度実行すれば再試行します。")


if __name__ == "__main__":
    main()
