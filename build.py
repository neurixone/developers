"""Builds the NeurixOne developer site from content/*.md into _site/.

Usage: python3 build.py
Requires: pip install markdown
"""
import html
import re
import shutil
from pathlib import Path

import markdown

ROOT = Path(__file__).parent
CONTENT = ROOT / "content"
OUT = ROOT / "_site"
SITE_URL = "https://developers.neurixone.com"


def parse(path):
    text = path.read_text(encoding="utf-8")
    meta = {}
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if match:
        for line in match.group(1).splitlines():
            key, _, value = line.partition(":")
            meta[key.strip()] = value.strip()
        text = text[match.end():]
    return meta, text


def render_page(meta, body_html, rel, pages):
    depth = rel.count("/")
    up = "../" * depth
    nav = []
    current_section = None
    for p in pages:
        section = p["meta"].get("section")
        if section != current_section:
            if section:
                nav.append(f'<div class="nav-section">{html.escape(section)}</div>')
            current_section = section
        active = ' aria-current="page"' if p["rel"] == rel else ""
        nav.append(f'<a href="{up}{p["rel"]}"{active}>{html.escape(p["meta"].get("nav", p["meta"]["title"]))}</a>')
    title = meta["title"]
    full_title = title if title.startswith("NeurixOne") else f"{title} | NeurixOne Developers"
    description = html.escape(meta.get("description", ""))
    canonical = f"{SITE_URL}/{rel}".replace("/index.html", "/")
    body_html = re.sub(r'(src|href)="assets/', rf'\1="{up}assets/', body_html)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
<link rel="icon" href="{up}assets/icon.svg" type="image/svg+xml">
<meta property="og:title" content="{html.escape(full_title)}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="{SITE_URL}/assets/ograf-showcase.png">
<meta name="theme-color" content="#111111">
<link rel="stylesheet" href="{up}assets/site.css">
</head>
<body>
<header class="top">
  <a class="brand" href="{up}index.html"><img src="{up}assets/lockup.svg" alt="NeurixOne" height="28"><span>Developers</span></a>
  <nav class="links">
    <a href="https://github.com/neurixone">GitHub</a>
    <a href="https://neurixone.com">neurixone.com</a>
  </nav>
</header>
<div class="layout">
  <aside class="side"><nav>{''.join(nav)}</nav></aside>
  <main class="doc">{body_html}
    <footer class="foot">
      <span>Copyright 2026 Neurixmedia LLC</span>
      <a href="https://github.com/neurixone/developers/blob/main/content/{rel.replace('.html', '.md')}">Edit this page on GitHub</a>
    </footer>
  </main>
</div>
</body>
</html>
"""


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(ROOT / "assets", OUT / "assets")
    pages = []
    for path in sorted(CONTENT.rglob("*.md")):
        meta, text = parse(path)
        rel = path.relative_to(CONTENT).with_suffix(".html").as_posix()
        pages.append({"meta": meta, "text": text, "rel": rel})
    pages.sort(key=lambda p: int(p["meta"].get("order", 99)))
    for p in pages:
        body = markdown.markdown(p["text"], extensions=["tables", "fenced_code", "attr_list", "md_in_html"])
        body = body.replace('href="https://', 'rel="noopener" href="https://')
        target = OUT / p["rel"]
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(render_page(p["meta"], body, p["rel"], pages), encoding="utf-8")
    (OUT / "CNAME").write_text("developers.neurixone.com\n")
    (OUT / ".nojekyll").write_text("")
    urls = "".join(f"<url><loc>{SITE_URL}/{p['rel']}</loc></url>" for p in pages)
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
    print(f"Built {len(pages)} pages into {OUT}")


if __name__ == "__main__":
    main()
