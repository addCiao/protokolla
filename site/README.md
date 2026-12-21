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

## 公開(未実施・要確認)

Cloudflare Pages の設定案: Framework preset `None`、Build command `exit 0`、Build output directory `site`、Custom domain `protokolla.net`。
