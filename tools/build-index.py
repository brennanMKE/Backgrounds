#!/usr/bin/env python3
"""Build site/index.html, the gallery page, from site/catalog.json.

    python3 -I tools/build-index.py [--check]

Every set becomes a section of thumbnails linking to the full-size images.
--check writes nothing and exits 1 when site/index.html is out of date.
Standard library only.
"""

import argparse
import html
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
CATALOG_URL = "https://backgrounds.sstools.co/catalog.json"

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Backgrounds for Batty</title>
<meta name="description" content="Extra background image sets for Batty, the macOS terminal multiplexer.">
<style>
  :root {{ color-scheme: dark; }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; background: #0d0e11; color: #c9ccd3;
    font: 16px/1.55 -apple-system, BlinkMacSystemFont, "Helvetica Neue", sans-serif;
  }}
  main {{ max-width: 1120px; margin: 0 auto; padding: 56px 24px 72px; }}
  h1 {{ font-size: 2rem; font-weight: 600; color: #eef0f4; margin: 0 0 8px; }}
  h2 {{ font-size: 1.25rem; font-weight: 600; color: #eef0f4; margin: 56px 0 16px; }}
  p {{ margin: 0 0 12px; max-width: 46em; }}
  a {{ color: #8fb4ff; }}
  code {{
    font: 0.92em ui-monospace, SFMono-Regular, Menlo, monospace;
    background: #1a1c22; padding: 2px 6px; border-radius: 4px; color: #e3e6ec;
    user-select: all;
  }}
  ol {{ padding-left: 1.3em; max-width: 46em; }}
  .grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; }}
  @media (max-width: 860px) {{ .grid {{ grid-template-columns: repeat(2, 1fr); }} }}
  figure {{ margin: 0; }}
  figure a {{ display: block; border-radius: 6px; overflow: hidden; background: #000; }}
  figure img {{ display: block; width: 100%; aspect-ratio: 16 / 10; object-fit: cover; transition: opacity .15s; }}
  figure a:hover img {{ opacity: .85; }}
  figcaption {{ font-size: .85rem; color: #9da1ab; margin-top: 6px; }}
  footer {{ margin-top: 64px; font-size: .85rem; color: #7d818b; }}
</style>
</head>
<body>
<main>
<h1>Backgrounds for Batty</h1>
<p>Extra background image sets for <a href="https://batty.sstools.co">Batty</a>, the macOS
terminal multiplexer. Every image is 3840 &times; 2400, dark and calm, with its subject toward
the lower right so terminal text stays readable over it.</p>
<ol>
  <li>Open Batty's <strong>Settings</strong> and find the background catalog URL field.</li>
  <li>Enter <code>{catalog_url}</code>.</li>
  <li>These sets appear next to the built-in ones. Pick an image to download and apply it.</li>
</ol>
{sets}
<footer>
<p>Images are licensed under
<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>: credit
&ldquo;Backgrounds by Brennan Stehling, https://backgrounds.sstools.co&rdquo;.
Source and prompts: <a href="https://github.com/brennanMKE/Backgrounds">github.com/brennanMKE/Backgrounds</a>.</p>
</footer>
</main>
</body>
</html>
"""


def build():
    cat = json.loads((SITE / "catalog.json").read_text(encoding="utf-8"))
    parts = []
    for s in cat["sets"]:
        figs = []
        for im in s["images"]:
            t = html.escape(im["title"])
            figs.append(
                f'  <figure><a href="{html.escape(im["full"])}">'
                f'<img src="{html.escape(im["thumbnail"])}" alt="{t}" width="480" height="300" loading="lazy">'
                f"</a><figcaption>{t}</figcaption></figure>"
            )
        parts.append(f'<h2>{html.escape(s["name"])}</h2>\n<div class="grid">\n' + "\n".join(figs) + "\n</div>")
    return PAGE.format(catalog_url=CATALOG_URL, sets="\n".join(parts))


def main(argv):
    ap = argparse.ArgumentParser(description="Build site/index.html from site/catalog.json.")
    ap.add_argument("--check", action="store_true", help="exit 1 if index.html is out of date")
    args = ap.parse_args(argv)
    page = build()
    out = SITE / "index.html"
    if args.check:
        current = out.read_text(encoding="utf-8") if out.exists() else ""
        if current != page:
            print("site/index.html is out of date; run tools/build-index.py")
            return 1
        print("OK: site/index.html is up to date")
        return 0
    out.write_text(page, encoding="utf-8")
    os.chmod(out, 0o644)
    print(f"wrote {out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
