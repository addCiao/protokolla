# geo-check: AIの記憶とサイトの差分・推薦ページの検証(10サイト・2週間)

計画: https://claude.ai/artifact/NkNDpKhxtk38mFYhrggToS

Python 3.10以上、標準ライブラリだけで動きます(pip install 不要)。

## 準備

リポジトリ直下(C:\dev\protokolla\.env)に3つのキーを書く。ひな形は .env.example。
.env は .gitignore に入っているのでコミットされません。スクリプトが起動時に自動で読みます。

```
OPENAI_API_KEY=sk-...
GEMINI_API_KEY=...
GROQ_API_KEY=gsk_...
```

## 手順

```
python measure.py --check                         # キーとモデル名の確認
python facts.py                                   # 事実カードの下書き → facts/*.draft.json
#   下書きを確認して facts/<id>.json として確定("as_of" を付ける)
python measure.py --mode memory --round r1 --limit 10   # 試運転
python measure.py --mode memory --round r1        # 記憶 (120問×3回×3社)
python measure.py --mode search --round r1        # 検索あり 第1回
python judge.py data/r1-memory.jsonl              # 照合
python judge.py data/r1-search.jsonl
python wayback.py data/r1-memory.judged.jsonl     # 時点判定
python recpages.py data/r1-search.jsonl           # 推薦ページと空白
python measure.py --mode search --round r2        # 検索あり 第2回(6日後)
python recpages.py data/r2-search.jsonl
```

どのコマンドも途中で止まったら同じコマンドで続きから再開します。

## ファイル

- sites.json: 対象サイト、公式URL、競合
- prompts.csv: 質問(1サイト12問: 指名6・カテゴリ4・比較2)
- config.json: 使うAIとモデル名、繰り返し回数、判定に使うモデル
- data/: 生の回答と判定結果(JSONL/CSV)
