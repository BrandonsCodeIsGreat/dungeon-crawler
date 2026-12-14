#!/usr/bin/env python3
"""One-off: split the inlined build into index.html + assets/sprites/*.png.

Kept for reference. Day to day you edit index.html and run bundle.py.
"""
import base64, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
src = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "dist" / "dungeon-crawler.html")
html = src.read_text()

KEY_TO_FILE = {
    "@": "player", "r": "rat", "k": "kobold", "g": "goblin", "o": "orc", "t": "troll", "O": "ogre",
    "MINI_ORC": "mini_orc", "MINI_OGRE": "mini_ogre",
    "!": "item_heal", "/": "item_strength", "[": "item_armor",
    "SHRINE": "shrine", "SHRINE_CURSED": "shrine_cursed",
    "BOSS_GRONDAR": "boss_grondar", "BOSS_SKARN": "boss_skarn", "BOSS_WARDEN": "boss_warden",
    "BOSS_MOLOCH": "boss_moloch", "BOSS_XIPHARA": "boss_xiphara", "BOSS_ROTKING": "boss_rotking",
}
out = ROOT / "assets" / "sprites"
out.mkdir(parents=True, exist_ok=True)

def repl(m):
    key, b64 = m.group(1), m.group(2)
    name = KEY_TO_FILE.get(key)
    if not name:
        return m.group(0)
    (out / f"{name}.png").write_bytes(base64.b64decode(b64))
    return f'"{key}": "assets/sprites/{name}.png"'

html, n = re.subn(r'"([^"]+)":\s*"data:image/png;base64,([A-Za-z0-9+/=]+)"', repl, html)
(ROOT / "index.html").write_text(html)
print(f"extracted {n} sprites -> assets/sprites/, wrote index.html")
