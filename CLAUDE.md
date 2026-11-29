# このリポジトリについて

2つのプロジェクトが同居しています。返答は日本語で。

1. **ジャパンプラザ 販売進捗ダッシュボード**（リポジトリ直下：`src/`, `api/`, `index.html` など）
   Vite + React + TypeScript、Vercel にデプロイ。詳細は `README.md`。
2. **UZ NOW（@uznow_jp）ウズベキスタン SNS**（`uz-now/`）
   Instagram 投稿のテンプレート・素材・投稿メーカー。詳細は `uz-now/README.md`。
   ダッシュボードのビルドには含まれない独立フォルダ。

## uz-now で作業するとき
- 新しい投稿は `uz-now/templates/project/` に `P<投稿番号>S<枚目>.dc.html` で追加し、
  `canvas.json` の `boards` / `order` / `notes` も更新する。
- 画像は `uz-now/templates/blobs/` に置き、HTML では `/_blob/<id>` で参照（既存と同じ形）。
- 編集後は `python3 uz-now/tools/build_preview.py` でプレビューを作り直す。
- デザインとキャプションのルールは `uz-now/README.md` の「デザインのルール」に従う。
  事実（数字・価格・固有名詞）は創作しない。
