# Dungeon Crawler

A single-page mobile roguelike. Procedural floors, fog of war, six monster
tiers, minibosses, and six bosses with distinct mechanics. No build step, no
dependencies, no server required.

## Play

- Tileset version: https://brandonscodeisgreat.github.io/dungeon-crawler/
- ASCII version: https://brandonscodeisgreat.github.io/dungeon-crawler/legacy/index-ascii.html

Continuing this project with Claude Code? Read `CLAUDE.md`, then `HANDOFF.md`.

## Layout

```
CLAUDE.md                  start here if you are an agent picking this up
HANDOFF.md                 decisions, balance model, open items
index.html                 the game — edit this one
assets/sprites/*.png       16x16 pixel sprites (entities and items)
dist/dungeon-crawler.html  generated single-file build, everything inlined
scripts/bundle.py          index.html + sprites -> dist/dungeon-crawler.html
scripts/unbundle.py        one-off reverse of the above, kept for reference
src/sprites/*.py           the generators that drew every sprite
design/                    round-by-round preview pages and their screenshots
legacy/index-ascii.html    the pre-tileset glyph version, balance kept current
legacy/original/           earliest prototypes (browser + Python curses), not maintained
```

Terrain (floor, walls, stairs) is **SVG generated in JS at load** and baked to
data URIs. Entities and items are **PNG pixel sprites** in `assets/sprites/`.
The split is deliberate: terrain needs to stretch cleanly to any cell size,
sprites need hard pixel edges.

## Running it

Open `index.html` in a browser. Some browsers refuse `file://` sibling requests;
if sprites come up blank, serve the folder:

```sh
python3 -m http.server 8000     # then open http://localhost:8000
```

`dist/dungeon-crawler.html` has no such problem — every sprite is inlined, so
it opens straight off disk and can be emailed or dropped into a chat.

## After changing a sprite

```sh
python3 src/sprites/mobs2.py          # redraws the six trash mobs
cp mob_*.png assets/sprites/
python3 scripts/bundle.py             # refresh the single-file build
```

The generators write PNGs into the current directory. Each one is a grid of
single-character strings with a palette dict above it — edit the art in place,
rerun, look at it.

## GitHub Pages

`.nojekyll` is present, so Pages serves the folder as-is. Point Pages at the
repo root on the default branch and `index.html` is the live game. Every push
updates it.

## Controls

Arrow keys, WASD, or hjkl. Space, `.` or `5` waits. On touch, the d-pad; its
centre button waits. Holding any button repeats after a short delay.

Waiting is a real tactic: anything that attacks you while you wait takes a
counterattack, and that is the only way to hit a monster standing diagonally.
