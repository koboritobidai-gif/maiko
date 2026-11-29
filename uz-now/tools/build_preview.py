#!/usr/bin/env python3
"""uz-now/ の .dc.html（Claude の Design 形式）を、ブラウザでそのまま開ける
普通の HTML に変換して uz-now/preview/ に書き出します。

使い方:  python3 uz-now/tools/build_preview.py
出力:    uz-now/preview/index.html をブラウザで開く

- templates/project/*.dc.html  … /_blob/<id> を ../templates/blobs/<id>.jpg に置換
- instagram-set/project/*.dc.html … <image-slot> を <img> に、{{ handle }} 等を既定値に置換
元ファイル（project/ 配下）は一切書き換えません。
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "preview"


def props_defaults(src: str) -> dict:
    m = re.search(r"data-props=(['\"])(.*?)\1", src, re.S)
    if not m:
        return {}
    try:
        props = json.loads(html.unescape(m.group(2)))
    except json.JSONDecodeError:
        return {}
    return {k: v.get("default") for k, v in props.items()
            if isinstance(v, dict) and "default" in v}


def convert(src: str, asset_prefix: str, blob_dir: str | None) -> str:
    defaults = props_defaults(src)
    helmet = re.search(r"<helmet>(.*?)</helmet>", src, re.S)
    head = helmet.group(1) if helmet else ""
    head = re.sub(r"<script[^>]*src=\"\./[^\"]*\"[^>]*></script>", "", head)
    body = re.search(r"<x-dc>(.*?)</x-dc>", src, re.S).group(1)
    body = re.sub(r"<helmet>.*?</helmet>", "", body, flags=re.S)

    # {{ key }} → 既定値
    body = re.sub(r"\{\{\s*([\w.]+)\s*\}\}",
                  lambda m: html.escape(str(defaults.get(m.group(1), ""))), body)

    # <image-slot src="a" ...></image-slot> → <img>（最初の src を採用）
    def slot(m):
        s = re.search(r'src="([^"]*)"', m.group(0))
        alt = re.search(r'placeholder="([^"]*)"', m.group(0))
        if not s:
            return '<div style="width:100%;height:100%;background:#0F4A5F"></div>'
        return (f'<img src="{asset_prefix}{s.group(1)}" alt="{alt.group(1) if alt else ""}" '
                'style="width:100%;height:100%;object-fit:cover;display:block">')
    body = re.sub(r"<image-slot\b[^>]*>(?:</image-slot>)?", slot, body)

    # <doc-page width="1080px" height="1350px"> → 縦に並べる
    dp = re.search(r'<doc-page[^>]*width="([^"]+)"[^>]*height="([^"]+)"', body)
    if dp:
        w, h = dp.groups()
        head += (f"<style>.page{{width:{w};height:{h};margin:0 auto 40px;"
                 "box-shadow:0 4px 24px rgba(0,0,0,.15)}}body{background:#E9E6DF;padding:40px 0}</style>")
        body = re.sub(r"</?doc-page[^>]*>", "", body)

    if blob_dir:
        body = re.sub(r"/_blob/([0-9a-f]{32})", rf"{blob_dir}\1.jpg", body)

    title = re.search(r"<title>(.*?)</title>", src, re.S)
    return ("<!doctype html>\n<html lang=\"ja\">\n<head>\n<meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">\n"
            f"<title>{title.group(1) if title else ''}</title>\n{head}\n</head>\n<body>\n{body}\n</body>\n</html>\n")


def build_templates(cards: list):
    proj = ROOT / "templates" / "project"
    canvas = json.loads((proj / "canvas.json").read_text())
    out = OUT / "templates"
    out.mkdir(parents=True, exist_ok=True)
    # ファイル名の頭（P1, P2 … / S=旧版）で投稿ごとにまとめる。タイトルは notes の title1
    titles = {}
    for n in canvas.get("notes", {}).values():
        if n.get("kind") == "title1":
            m = re.match(r"投稿(\d+)", n["text"])
            titles["P" + m.group(1) if m else "S"] = n["text"]
    titles.setdefault("P1", "投稿1　ウズベキスタンってどこ？")
    titles.setdefault("P2", "投稿2　日本人はビザが要らない")
    groups = {}
    for name, b in canvas["boards"].items():
        key = "P1" if name.startswith("Main") else re.match(r"(P\d+|S)", name).group(1)
        groups.setdefault(key, []).append((b["x"], name, b.get("title", "")))
    for key in sorted(groups, key=lambda k: (k == "S", int(k[1:]) if k != "S" else 0)):
        group = []
        for _, name, label in sorted(groups[key]):
            src = (proj / name).read_text()
            dst = out / name.replace(".dc.html", ".html")
            dst.write_text(convert(src, "", "../../templates/blobs/"))
            group.append((f"templates/{dst.name}", label or name.replace(".dc.html", "")))
        cards.append((titles.get(key, key), group))


def build_instagram(cards: list):
    proj = ROOT / "instagram-set" / "project"
    out = OUT / "instagram-set"
    out.mkdir(parents=True, exist_ok=True)
    group = []
    for f in sorted(proj.glob("*.dc.html")):
        dst = out / (f.name.replace(".dc.html", ".html"))
        dst.write_text(convert(f.read_text(), "../../instagram-set/project/", None))
        group.append((f"instagram-set/{dst.name}", f.name.replace(".dc.html", "")))
    cards.append(("ウズベキスタンInstagram投稿セット（10本・プロフィール）", group))


def main():
    cards = []
    build_templates(cards)
    build_instagram(cards)
    sections = []
    for title, items in cards:
        links = "".join(
            f'<a class="card" href="{html.escape(href)}">'
            + (f'<iframe src="{html.escape(href)}" loading="lazy" tabindex="-1"></iframe>'
               if href.startswith("templates/") else "")
            + f"<span>{html.escape(label)}</span></a>"
            for href, label in items)
        sections.append(f"<h2>{html.escape(title)}</h2><div class=\"grid\">{links}</div>")
    (OUT / "index.html").write_text(f"""<!doctype html>
<html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>UZ NOW プレビュー</title>
<style>
body{{margin:0;padding:24px 16px 64px;font-family:"Noto Sans JP",system-ui,sans-serif;background:#F5F9FA;color:#16323C}}
h1{{font-size:20px;color:#0E3B49;letter-spacing:.1em}}
h2{{font-size:15px;margin:32px 0 12px;color:#0E3B49}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:12px}}
.card{{display:block;background:#fff;border:1px solid #DBE6E9;border-radius:12px;overflow:hidden;text-decoration:none;color:inherit}}
.card iframe{{width:1080px;height:1350px;border:0;transform:scale(.148);transform-origin:0 0;pointer-events:none;display:block;margin-bottom:calc(-1350px*.852)}}
.card span{{display:block;padding:8px 10px;font-size:12px}}
</style></head><body>
<h1>UZ NOW 投稿プレビュー</h1>
<p>tools/build_preview.py で自動生成。元データは templates/ と instagram-set/ です。</p>
{''.join(sections)}
</body></html>
""")
    print("wrote", OUT / "index.html")


if __name__ == "__main__":
    main()
