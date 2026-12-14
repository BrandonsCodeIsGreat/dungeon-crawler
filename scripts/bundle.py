#!/usr/bin/env python3
"""Inline every sprite into one self-contained file.

    python3 scripts/bundle.py

Reads index.html, writes dist/dungeon-crawler.html. The bundled file needs no
server and no sibling assets, so it can be emailed, dropped in a chat, or
opened straight off disk. index.html is the version to edit and commit.
"""
import base64, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
html = (ROOT / "index.html").read_text()
missing = []

def repl(m):
    rel = m.group(1)
    p = ROOT / rel
    if not p.exists():
        missing.append(rel)
        return m.group(0)
    b64 = base64.b64encode(p.read_bytes()).decode()
    return f'"data:image/png;base64,{b64}"'

html, n = re.subn(r'"(assets/sprites/[A-Za-z0-9_\-]+\.png)"', repl, html)
if missing:
    raise SystemExit("missing sprite files:\n  " + "\n  ".join(sorted(set(missing))))
dist = ROOT / "dist"
dist.mkdir(exist_ok=True)
(dist / "dungeon-crawler.html").write_text(html)
kb = len(html.encode()) // 1024
print(f"inlined {n} sprites -> dist/dungeon-crawler.html ({kb} KB)")
