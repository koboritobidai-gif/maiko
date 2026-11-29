# UZ NOW（@uznow_jp）— ウズベキスタン SNS

ウズベキスタン情報の Instagram アカウント **@uznow_jp** の投稿素材一式です。
claude.ai のアーティファクトで作っていたものを、ここ（GitHub リポジトリ）に移しました。
今後はこのフォルダで作業します。

> このフォルダはダッシュボード（リポジトリ直下の Vite アプリ）とは独立しています。
> ビルドや Vercel デプロイには含まれません。

## 中身

| フォルダ | 内容 | 元のアーティファクト |
|---|---|---|
| `templates/` | 投稿テンプレート（投稿1〜6＋旧版、各6〜7枚・1080×1350） | [ウズベキスタンNOW 投稿テンプレート](https://claude.ai/artifact/TtEyUTcSV5gN4gLbERgAqJ) |
| `instagram-set/` | 投稿10本（53枚）とプロフィール表示イメージ、写真・PDF | [ウズベキスタンInstagram投稿セット](https://claude.ai/artifact/G3qeYEHPTPznuhUKHWj9CB) |
| `post-maker/` | 投稿メーカー（文言 → スライド画像＋キャプション生成ツール） | [UZ NOW 投稿メーカー](https://claude.ai/artifact/1eHz1zTRd3y4UYSwnUVuui) |
| `preview/` | ブラウザでそのまま見られるプレビュー（自動生成） | — |
| `tools/build_preview.py` | `preview/` を作り直すスクリプト | — |

### templates/
- `project/canvas.json` … キャンバスの並び順・投稿タイトル
- `project/*.dc.html` … 1枚＝1ファイル
  - `Main`, `P1S2`〜`P1S6` … 投稿1「ウズベキスタンってどこ？」
  - `P2S1`〜`P2S6` … 投稿2「日本人はビザが要らない」
  - `P3S*` 治安 / `P4S*` 物価 / `P5S*` 旅の予算 / `P6S*` ごはん代
  - `S2`〜`S6` … 旧版（使わない）
- `blobs/<id>.jpg` … スライドの背景写真。HTML 内の `/_blob/<id>` と対応

### instagram-set/project/
- `ウズベキスタン投稿10本.dc.html` … 10本分のスライド
- `プロフィール投稿イメージ.dc.html` … 9投稿を並べたプロフィール画面イメージ
- `images/`, `assets/`, `uploads/` … 写真と元PDF
- `support.js`, `doc-page.js`, `image-slot.js` … Claude Design の実行用ファイル（編集不要）

### post-maker/
`index.html` は claude.ai 上で動かす前提のツールです（AI 生成・下書き保存・画像保存は
claude.ai の機能を使うため、ローカルで開いても文章生成は動きません）。
コードの修正はここで行い、反映は claude.ai のアーティファクトに再公開します。

## デザインのルール（共通）
- サイズ: 1080×1350（4:5 カルーセル）
- 色: 濃いティール `#0E3B49` / `#0F4A5F`、金 `#F2C14E`（`#EFB73C`）、白文字
- フォント: Noto Sans JP（テンプレート）、Zen Kaku Gothic New / Zen Maru Gothic（投稿セット）
- 1枚目: 英字の小見出し（UZBEKISTAN / SAFETY / PRICES など）＋大見出し＋金の補足
- 中の枚: 左上に金の丸番号、下に見出し＋金の補足、`@uznow_jp` と `→`
- 最後の枚: 「UZ NOW」＋保存アイコン、保存・フォローをうながす
- キャプション: 改行前に「、」「。」を置かない／1文字だけの行を作らない／
  ハッシュタグは `#uzbekistantravel` 固定＋4つまで／最後に「保存して」の一言
- 事実の創作はしない（数字・固有名詞は確認できたものだけ）

## プレビューの見方

```bash
python3 uz-now/tools/build_preview.py
```

`uz-now/preview/index.html` をブラウザで開くと全投稿が一覧で見られます。
テンプレートを編集したら上のコマンドでプレビューを作り直してください。
