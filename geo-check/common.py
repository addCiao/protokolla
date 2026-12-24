"""ページ取得とテキスト化、判定用LLM(JSONで返させる)の共通処理。"""
import html
import json
import os
import re
import sys
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from providers import _post  # noqa: E402

UA = "Mozilla/5.0 (compatible; protokolla-research/0.1)"


def fetch(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "ja"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read(3_000_000)
        enc = r.headers.get_content_charset() or "utf-8"
        return r.geturl(), raw.decode(enc, "replace")


def to_text(page):
    page = re.sub(r"(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", page)
    page = re.sub(r"(?i)<br\s*/?>|</(p|div|li|tr|h\d|td|th)>", "\n", page)
    page = re.sub(r"<[^>]+>", " ", page)
    page = html.unescape(page)
    page = re.sub(r"[ \t\u3000]+", " ", page)
    return re.sub(r"\n\s*\n+", "\n", page).strip()


def links(base, page):
    out = []
    for m in re.finditer(r'(?is)<a[^>]+href="([^"#]+)"[^>]*>(.*?)</a>', page):
        u = urllib.parse.urljoin(base, m.group(1))
        out.append((u, to_text(m.group(2))[:60]))
    return out


def llm_json(prompt, cfg=None):
    """判定用。Gemini(既定)にJSONで答えさせる。"""
    cfg = cfg or json.load(open(os.path.join(HERE, "config.json"), encoding="utf-8"))["judge"]
    if cfg["provider"] == "gemini":
        body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}],
                "generationConfig": {"responseMimeType": "application/json", "temperature": 0}}
        url = (f"https://generativelanguage.googleapis.com/v1beta/models/{cfg['model']}:generateContent"
               f"?key={os.environ['GEMINI_API_KEY']}")
        r = _post(url, body, {})
        txt = "".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"])
    elif cfg["provider"] == "openai":
        body = {"model": cfg["model"], "input": prompt, "text": {"format": {"type": "json_object"}}}
        r = _post("https://api.openai.com/v1/responses", body,
                  {"Authorization": "Bearer " + os.environ["OPENAI_API_KEY"]})
        txt = "".join(c.get("text", "") for it in r["output"] if it.get("type") == "message"
                      for c in it["content"])
    else:
        raise ValueError(cfg["provider"])
    txt = txt.strip()
    if txt.startswith("```"):
        txt = re.sub(r"^```\w*|```$", "", txt).strip()
    try:
        return json.loads(txt)
    except json.JSONDecodeError:
        # モデルがまれに壊れたエスケープ(\u の後が16進4桁でない等)を返すので、バックスラッシュを文字として扱い直す
        fixed = re.sub(r'\\(?!["\\/bfnrt]|u[0-9a-fA-F]{4})', r"\\\\", txt)
        return json.loads(fixed)
