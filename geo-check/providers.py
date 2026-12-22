"""各社APIの呼び出し。標準ライブラリだけで動く。

mode = "memory"  … 検索ツールなし(モデルの記憶だけ)
mode = "search"  … 検索ツールを渡す(使うかどうかはモデルに任せる)

戻り値は共通の辞書: {text, citations:[{url,title}], searched:bool, usage:{}, raw_model}
モデル名とツールの名前は config.json で変えられる。
"""
import json
import os
import time
import urllib.error
import urllib.request


def _load_dotenv():
    """リポジトリ直下か geo-check の .env を読み、未設定の環境変数だけ埋める。"""
    here = os.path.dirname(os.path.abspath(__file__))
    for path in (os.path.join(here, ".env"), os.path.join(os.path.dirname(here), ".env")):
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8-sig") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                k = k.strip().removeprefix("export ").strip()
                v = v.strip().strip('"').strip("'")
                if k and v and not os.environ.get(k):
                    os.environ[k] = v


_load_dotenv()


def _post(url, body, headers, timeout=180, retries=4):
    data = json.dumps(body).encode("utf-8")
    for i in range(retries):
        req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json", "User-Agent": "protokolla-geo-check/0.1", **headers})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            msg = e.read().decode("utf-8", "replace")[:500]
            if e.code in (429, 500, 502, 503, 529) and i < retries - 1:
                time.sleep(10 * (i + 1))
                continue
            raise RuntimeError(f"HTTP {e.code}: {msg}") from None
        except (urllib.error.URLError, TimeoutError):
            if i < retries - 1:
                time.sleep(10 * (i + 1))
                continue
            raise


def call_openai(prompt, mode, cfg):
    body = {"model": cfg["model"], "input": prompt}
    if mode == "search":
        body["tools"] = [{"type": cfg.get("search_tool", "web_search")}]
    r = _post("https://api.openai.com/v1/responses", body,
              {"Authorization": "Bearer " + os.environ["OPENAI_API_KEY"]})
    text, cites, searched = [], [], False
    for item in r.get("output", []):
        if item.get("type", "").startswith("web_search"):
            searched = True
        if item.get("type") == "message":
            for c in item.get("content", []):
                if c.get("type") == "output_text":
                    text.append(c.get("text", ""))
                    for a in c.get("annotations", []):
                        if a.get("type") == "url_citation":
                            cites.append({"url": a.get("url"), "title": a.get("title")})
    return {"text": "\n".join(text), "citations": cites, "searched": searched,
            "usage": r.get("usage", {}), "raw_model": r.get("model")}


def _resolve(url):
    """Geminiの引用は転送用URLなので、実際のURLに解決する。HEADが通らなければGETで開き直す。"""
    from common import UA
    opener = urllib.request.build_opener(urllib.request.HTTPRedirectHandler())
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, method=method, headers={"User-Agent": UA})
            with opener.open(req, timeout=20) as r:
                return r.geturl()
        except Exception:  # noqa: BLE001
            continue
    return url


def call_gemini(prompt, mode, cfg):
    body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}]}
    if mode == "search":
        body["tools"] = [{"google_search": {}}]
    url = (f"https://generativelanguage.googleapis.com/v1beta/models/{cfg['model']}:generateContent"
           f"?key={os.environ['GEMINI_API_KEY']}")
    r = _post(url, body, {})
    cand = (r.get("candidates") or [{}])[0]
    text = "".join(p.get("text", "") for p in cand.get("content", {}).get("parts", []))
    gm = cand.get("groundingMetadata") or {}
    cites = []
    for ch in gm.get("groundingChunks", []):
        w = ch.get("web") or {}
        if w.get("uri"):
            cites.append({"url": _resolve(w["uri"]), "title": w.get("title")})
    searched = bool(gm.get("webSearchQueries"))
    return {"text": text, "citations": cites, "searched": searched,
            "usage": r.get("usageMetadata", {}), "raw_model": r.get("modelVersion")}


def call_anthropic(prompt, mode, cfg):
    body = {"model": cfg["model"], "max_tokens": 2000,
            "messages": [{"role": "user", "content": prompt}]}
    if mode == "search":
        body["tools"] = [{"type": cfg.get("search_tool", "web_search_20250305"),
                          "name": "web_search", "max_uses": 3}]
    r = _post("https://api.anthropic.com/v1/messages", body,
              {"x-api-key": os.environ["ANTHROPIC_API_KEY"], "anthropic-version": "2023-06-01"})
    text, cites, searched = [], [], False
    for b in r.get("content", []):
        if b.get("type") == "server_tool_use":
            searched = True
        if b.get("type") == "text":
            text.append(b.get("text", ""))
            for c in b.get("citations") or []:
                if c.get("url"):
                    cites.append({"url": c["url"], "title": c.get("title")})
    return {"text": "".join(text), "citations": cites, "searched": searched,
            "usage": r.get("usage", {}), "raw_model": r.get("model")}


def call_xai(prompt, mode, cfg):
    body = {"model": cfg["model"], "input": [{"role": "user", "content": prompt}]}
    if mode == "search":
        body["tools"] = [{"type": "web_search"}]
    r = _post("https://api.x.ai/v1/responses", body,
              {"Authorization": "Bearer " + os.environ["XAI_API_KEY"]})
    text, cites, searched = [], [], False
    for item in r.get("output", []):
        if "search" in item.get("type", ""):
            searched = True
        if item.get("type") == "message":
            for c in item.get("content", []):
                if c.get("type") == "output_text":
                    text.append(c.get("text", ""))
                    for a in c.get("annotations", []) or []:
                        if a.get("url"):
                            cites.append({"url": a.get("url"), "title": a.get("title")})
    for u in r.get("citations", []) or []:
        url = u if isinstance(u, str) else u.get("url")
        if url and all(c["url"] != url for c in cites):
            cites.append({"url": url, "title": None})
    return {"text": "\n".join(text), "citations": cites, "searched": searched or bool(cites),
            "usage": r.get("usage", {}), "raw_model": r.get("model")}


def _find_urls(obj, out):
    """executed_tools の中身は形が変わりやすいので、url と title の組を再帰的に拾う。"""
    if isinstance(obj, dict):
        if isinstance(obj.get("url"), str) and obj["url"].startswith("http"):
            if all(c["url"] != obj["url"] for c in out):
                out.append({"url": obj["url"], "title": obj.get("title")})
        for v in obj.values():
            _find_urls(v, out)
    elif isinstance(obj, list):
        for v in obj:
            _find_urls(v, out)


def call_groq(prompt, mode, cfg):
    """Groq上のOpenAI gpt-oss。検索ありは組み込みの browser_search(使うかはモデル任せ)。"""
    body = {"model": cfg["model"], "messages": [{"role": "user", "content": prompt}]}
    if mode == "search":
        body["tools"] = [{"type": "browser_search"}]
        body["tool_choice"] = "auto"
    r = _post("https://api.groq.com/openai/v1/chat/completions", body,
              {"Authorization": "Bearer " + os.environ["GROQ_API_KEY"]})
    msg = (r.get("choices") or [{}])[0].get("message", {})
    tools = msg.get("executed_tools") or []
    cites = []
    _find_urls(tools, cites)
    return {"text": msg.get("content") or "", "citations": cites, "searched": bool(tools),
            "usage": r.get("usage", {}), "raw_model": r.get("model")}


CALLERS = {"openai": call_openai, "gemini": call_gemini, "groq": call_groq,
           "anthropic": call_anthropic, "xai": call_xai}
KEYS = {"openai": "OPENAI_API_KEY", "gemini": "GEMINI_API_KEY", "groq": "GROQ_API_KEY",
        "anthropic": "ANTHROPIC_API_KEY", "xai": "XAI_API_KEY"}
