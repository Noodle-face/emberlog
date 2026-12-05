#!/usr/bin/env python3
"""Build Emberlog.

Reads src/emberlog.html, embeds the Cinzel font, and writes docs/index.html:
one self-contained page with no data in it. Visitors load their own Ledger
folder, and everything stays in their browser. GitHub Pages serves docs/.

Usage: python3 build.py
"""
import base64
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "src", "emberlog.html")
FONT = os.path.join(HERE, "src", "fonts", "cinzel-latin.woff2")  # SIL Open Font License, see src/fonts/OFL.txt
OUT = os.path.join(HERE, "docs", "index.html")
FONT_PLACEHOLDER = "/*__FONT_CINZEL__*/"


def render(data_payload=None):
    """Return the page. data_payload (a JSON string) preloads Ledger data, for local use only."""
    with open(SRC, encoding="utf-8") as fh:
        page = fh.read()
    with open(FONT, "rb") as fh:
        page = page.replace(FONT_PLACEHOLDER, base64.b64encode(fh.read()).decode("ascii"))
    if data_payload is not None:
        placeholder = "/*__LEDGER_DATA__*/null"
        assert placeholder in page, "src/emberlog.html is missing the data placeholder"
        page = page.replace(placeholder, data_payload)
    return page


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path + ".tmp", "w", encoding="utf-8") as fh:
        fh.write(text)
    os.replace(path + ".tmp", path)


if __name__ == "__main__":
    write(OUT, render())
    print(f"Emberlog: docs/index.html ({os.path.getsize(OUT) // 1024} KB)")
