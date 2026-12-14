# Handoff

Context for continuing this project in a fresh session. Written at the end of
the chat that produced it, so a new assistant does not re-derive decisions or
re-litigate ones already settled.

## What this is

A mobile-first browser roguelike that started as an ASCII glyph game and gained
a full pixel tileset. Both builds are kept working and balanced identically.

## Combat model

The core of the balance work. Read this before changing any number.

**Damage** = `max(ceil(ATK * minDamageFrac), ATK - DEF)`.

`minDamageFrac` is the share of a raw hit that armour can never absorb:

| Rank | frac | Effect |
|---|---|---|
| trash | 0 | fully blockable — armour can reduce them to zero damage |
| miniboss | 0.25 | always lands something |
| boss | 0.30–0.50, Grondar 0 | stays lethal at any DEF |

This exists because armour was outscaling monster attack. Armour items spawn at
`2 + floor(depth/2)` per level with a 1-in-3 chance of being armour, so DEF
climbs ~2–3 per level while trash attack climbs ~0.5. By depth 12 everything
was doing 1 damage; by 15, zero. The frac floor keeps bosses dangerous while
**deliberately** letting trash become an XP faucet — that outcome is intended,
not a bug to fix.

**Grondar is frac 0 on purpose.** The player asked for it; he was unkillable
otherwise. Known consequence: boss types cycle every 30 depths, so Grondar
returns at depth 35 where he will be completely harmless. Unresolved.

**Waiting and counterattacks.** The centre d-pad button waits. Anything that
attacks you while you waited takes a counterattack. Monsters use 8-way
adjacency but the player moves 4-way, so waiting is the *only* way to hit a
diagonal attacker. Deliberate.

**`moveTowards` still moves on both axes in one turn**, so monsters close
diagonally at ~1.41x the player's speed. This means you cannot retreat
mid-fight; positioning is a pre-fight decision. The player was told and said
that's the game they want. A single-axis version was proposed and declined.

## Monster scaling

Per-type growth via `hpGrow` / `atkGrow` on `MONSTER_TYPES`. Lower tiers grow
2 HP / 0.5 ATK per depth; troll 3.5 / 0.85; ogre 5 / 1.15. Troll and ogre base
stats were raised (28/8 and 42/12) so the top tiers sit well clear of the tier
below.

**Watch this trap:** minibosses and bosses derive their stats from the
highest-HP monster type available at that depth. Buffing the ogre silently
buffs every miniboss from depth 6 on and every boss from depth 10 on. When the
ogre was buffed, the miniboss and boss multipliers were damped to compensate
(miniboss HP x3 -> x2, ATK x2 -> x1.2; boss HP x4 -> x2.5, ATK x2 -> x1.4).
Change a base stat and you must re-check the derived tiers.

Side effect of that damping, known and accepted for now: the depth-3 orc
miniboss dropped from 36/7 to 26/5. A depth-scaled term would fix it without
re-inflating the late ones.

## Bosses

Six types cycling by `depth / 5`, each with a trait implemented in
`bossUpkeep` (per-turn) and `bossOnHit` (on a damaging hit):

| Depth | Boss | Trait |
|---|---|---|
| 5 | Grondar the Ravager | brute — no special |
| 10 | Skarn, Bane of Delvers | summons 2 trash every 4 engaged turns |
| 15 | The Hollow Warden | strips 1 DEF per damaging hit, permanently |
| 20 | Ur-Moloch | heals 3% max HP per turn |
| 25 | Xiphara the Undying | heals 50% of damage dealt |
| 30 | The Rot King | 5 turns of decay, ignores armour entirely |

**Skarn's summons are inert** and this was never fixed. The adds spawn as
ordinary trash with frac 0, so at depth 10 (DEF ~21) they do literally zero
damage — free XP delivered to the player. Fixing it means giving the adds a
nonzero frac or summoning something above trash tier.

Balance was checked with a turn-by-turn simulation, not playtesting. The model
assumes no healing potions, no retreating, and a completionist player who
clears 70% of monsters and collects 100% of items. A player who clears half and
collects 60% dies to four of the six bosses. The player saw those numbers and
said that is the intended difficulty: success should depend on thorough
looting and good positioning.

## Art

Six rounds, all approved. `design/` holds the preview page and screenshot for
each.

- **Terrain** is SVG, generated in JS, baked to data URIs with literal colours.
  It cannot read page CSS variables — a data-URI SVG is its own document. A
  palette change means regenerating the URIs, not editing `:root`.
- **Walls** keep a lit cap only where the tile above is open floor. A fuller
  connected-wall set (16 neighbour variants with base shadows and side edges)
  was built and **rejected** — it made grey horizontal bands. Do not rebuild it.
- **Sprites** are 16x16 PNGs filling the whole cell. They are *not* snapped to
  multiples of 16; `image-rendering: pixelated` is nearest-neighbour, so a
  fractional scale gives slightly uneven pixel widths, not blur. An earlier
  version capped them at 32px for this reason and the player asked for bigger.
- **Palette**: trash mobs each have their own warm/earth ramp, except the rat
  (bone white) and troll (purple), both chosen explicitly. Bosses have their
  own palettes. The fountain shrine is the only blue in the game.
- **The shrine flashes green** on a bad `prayAtShrine` roll — three beats via a
  CSS class, detected by checking whether HP dropped, ATK dropped, or monsters
  appeared.

## Published link

A playable copy is hosted as a private Claude artifact:
https://claude.ai/artifact/TeYnk4NK7xbtvvjfhGjSSf — it is a snapshot of the
bundled build from before the boss sprites were wired in, so republish from
`dist/dungeon-crawler.html` to refresh it. GitHub Pages is the better long-term
home: `.nojekyll` is present and the repo root is Pages-ready.

## Open items

1. Skarn's summons do nothing (above).
2. Grondar harmless on his depth-35 return (above).
3. Depth-3 miniboss softer than before (above).
4. Troll's planted fists merge into its body at 16px cells.
5. Rot persists across a descent; clearing it in `newLevel` is a one-liner if
   that is unwanted.
6. Minibosses only ever spawn as orc (depth 3) or ogre (depth 6+). Troll, rat,
   goblin and kobold minibosses are unreachable under current spawn rules, so
   only those two sprites exist.

## Working agreements from the chat

- Verify before asserting. Balance claims came from running a simulation;
  layout claims came from screenshotting in headless Chromium. Both are set up
  and worth continuing — `playwright` and Chromium are available.
- Say plainly when something is a guess, and label unverified numbers.
- When a mistake is made, lead with what went wrong, and do not attribute an
  observation to the player that they did not make.
