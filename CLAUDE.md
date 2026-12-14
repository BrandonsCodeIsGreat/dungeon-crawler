# CLAUDE.md

Read `HANDOFF.md` before changing anything. It carries the balance model, the
decisions already settled, and the things deliberately left as they are. Most
of what looks like a bug in this project was argued about and kept.

## Orientation

- `index.html` is the game and the only file to edit. Everything else is
  generated from it, copied from it, or supporting material.
- `dist/dungeon-crawler.html` is **generated**. Never edit it by hand; your
  change will be overwritten by the next bundle.
- `legacy/index-ascii.html` is a second, independent copy of the game that
  renders glyphs instead of sprites. It is kept balanced identically.
- The game is one file with inline `<style>` and `<script>`. There is no
  framework, no bundler, no package.json, no test suite.

## After every change

```sh
python3 scripts/bundle.py        # regenerate the single-file build
```

If you changed a balance number, a spawn formula, or anything in the combat
loop, make the same change in `legacy/index-ascii.html`. The two builds share
no code — they are parallel copies, and they have drifted before. Grep both
for the constant you touched and confirm the counts match.

## Verifying

There is no test suite, so verify by running the thing. Chromium and Playwright
are available in this environment.

```sh
# syntax: extract the script block and parse it
sed -n '/<script>/,$p' index.html | sed '1d;$d' > /tmp/check.js && node --check /tmp/check.js

# behaviour: serve, drive it, screenshot, read the console
python3 -m http.server 8731 &
```

Then a short Playwright script: `chromium.launch({ executablePath:
'/usr/bin/google-chrome' })`, open `http://localhost:8731/index.html`, press
arrow keys, screenshot, and collect `console` and `pageerror` events. Serve
over HTTP rather than `file://` — sibling sprite requests are blocked on some
browsers under `file://`.

For balance changes, write a throwaway simulation rather than reasoning about
the numbers. The existing balance was set that way: model the player's power
curve from the XP and item formulas, run it turn by turn against the monster
being changed, and report damage taken as a share of player HP. State plainly
that results are modelled, not playtested.

## Sprites

16x16 PNGs in `assets/sprites/`, drawn by the generators in `src/sprites/`.
Each generator is a palette dict plus a grid of single-character strings.

```sh
python3 src/sprites/mobs2.py     # writes PNGs into the current directory
cp mob_*.png assets/sprites/     # note: generators use mob_ prefixes,
                                 # assets/sprites/ does not — rename on copy
python3 scripts/bundle.py
```

Look at what you drew before showing it to the user. Render it in a page at
64px, 28px and 16px over the real floor tile, screenshot it, and check it at
all three. Several sprites in this project read as the wrong creature entirely
on the first attempt and had to be redrawn.

## House rules from the original chat

- Verify before asserting. Say which command, log, or file a claim came from.
- Label guesses as guesses. "I don't know" is fine.
- Own mistakes directly: lead with what went wrong, no external blame.
- Do not attribute an observation to the user that they did not make.
- The user picks the direction. Surface trade-offs and open problems, then let
  them decide — several deliberate choices here look like flaws without the
  context in `HANDOFF.md`.
