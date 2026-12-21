# Protokolla 紹介サイト

`protokolla.net` の静的サイト(日本語)。構成は rallyho-studio-web と同じく、ビルドなしの HTML/CSS を Cloudflare Pages でそのまま配信する。

- `index.html`: トップ(取り組み、追いかける規格、記事、ツール、名前の由来)
- `404.html`: 存在しないパスに 404 を返すためのページ(これがないと Pages は SPA 扱いで `/` を返す)
- `assets/`: ライブラリ protokolla/icon/ の正式版。正方形アイコン `protokolla-icon.png`(生成り地)と `protokolla-icon-dark.png`(黒地)、横組みロゴ `protokolla-logo-v2-light.png` / `protokolla-logo-v2-dark.png`(1/3に縮小)。ファビコン、`icon-*.png`、OG 画像はこれらから生成
- 運営名義は「Protokolla編集部」。個人名や顔写真は載せない。

## ローカル確認

```powershell
python -m http.server 8788 -d site
```

## 公開

2026-12-21 から Cloudflare Workers の静的アセットで配信している(Pages は新規作成が Workers に統合されたため)。設定はリポジトリ直下の `wrangler.jsonc`。

- アカウント: `Rallyho Studio`、Worker 名: `protokolla`、独自ドメイン: `protokolla.net`
- トップページだけは `src/worker.js` を通り、note の RSS(https://note.com/protokolla/rss)から最新5件を「新着記事」に差し込む。RSS は15分キャッシュ。取得に失敗したときは index.html に書いてある一覧がそのまま出る
- 存在しないパスは `404.html` を 404 で返す(`not_found_handling: 404-page`)
- `site/.assetsignore` でこの README を配信対象から外している

デプロイはリポジトリ直下で:

```powershell
npx wrangler deploy
```

`www.protokolla.net` は別の小さな Worker `protokolla-www-redirect`(`www-redirect/`)が `https://protokolla.net` の同じパスへ 301 で転送する。変更したら `npx wrangler deploy -c www-redirect/wrangler.jsonc`。

確認: `https://protokolla.net/` が 200、`https://protokolla.net/nope` が 404 になること。
