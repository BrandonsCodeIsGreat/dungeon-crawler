from PIL import Image

S = (20, 15, 11)  # outline
SH = {'i': S, '.': None}

PAL = {
  # Healing potion: deep red fluid, bone stopper, glass highlight.
  "heal":   {'g': (196, 64, 58), 'G': (126, 36, 34), 'h': (238, 136, 120),
             'k': (216, 205, 190), 'K': (150, 138, 120), 'w': (248, 240, 228)},
  # Strength: a gold sword. Blade is the brightest yellow in the game.
  "str":    {'g': (232, 184, 58), 'G': (150, 110, 26), 'h': (252, 224, 130),
             'k': (168, 142, 96), 'K': (104, 86, 56), 'w': (252, 244, 214)},
  # Scrap of armor: cold steel against the warm dungeon, riveted plate.
  "armor":  {'g': (150, 158, 168), 'G': (94, 102, 112), 'h': (206, 214, 222),
             'k': (70, 76, 84),    'K': (46, 50, 56),   'w': (236, 242, 248)},
  # Shrine: a stone fountain running with clear blue water. Reads benevolent,
  # and the cool blue keeps it from competing with the ember stairs.
  "shrine": {'s': (142, 132, 116), 'S': (96, 88, 76), 'd': (56, 51, 44),
             'b': (142, 212, 238), 'B': (76, 162, 206), 'c': (40, 98, 142)},
}

HEAL = [
    "................", "................",
    "......ikki......",
    "......ikki......",
    ".....iikkii.....",
    ".....ikwkki.....",
    "....iiggggii....",
    "....ighggggi....",
    "...iggggggggi...",
    "...ighgggggGi...",
    "...iggggggggi...",
    "...iGggggggGi...",
    "...iiggggggii...",
    "....iiGGGGii....",
    "......iiii......",
    "................",
]
STR = [
    "................",
    ".......ii.......",
    "......ihwi......",
    "......ihgi......",
    "......ihgi......",
    "......ihgi......",
    "......ihgi......",
    "......ihgi......",
    "......ihgi......",
    "......ihgi......",
    "...iiiihgiiii...",
    "...iGGGGGGGGi...",
    "......iKki......",
    "......iKki......",
    ".....iiKkii.....",
    "......iiii......",
]
ARMOR = [
    "................",
    "......iiii......",
    "...iiihhhhiii...",
    "..ihgggggggghi..",
    "..iggkggggkggi..",
    "..igggggggggg i.".replace(" ","g"),
    "..iggggwwggggi..",
    "..iGggwwwwggGi..",
    "...iggwwwwggi...",
    "...iGgggggggi...",
    "....iggkkggi....",
    "....iGgggggi....",
    ".....iGgggi.....",
    "......iGgi......",
    ".......ii.......",
    "................",
]
SHRINE = [
    "................",
    "................",
    ".......bb.......",
    "......bBBb......",
    ".....bBBBBb.....",
    "......cBBc......",
    ".....issssi.....",
    "....isbbbbsi....",
    "....iSccccSi....",
    ".....iSssSi.....",
    "......isSi......",
    "......isSi......",
    "...iissssssii...",
    "...isbbbbbbsi...",
    "...iSccccccSi...",
    "...iiiiiiiiii...",
]

for name, rows, pal in [("item_heal", HEAL, "heal"), ("item_strength", STR, "str"),
                        ("item_armor", ARMOR, "armor"), ("shrine", SHRINE, "shrine")]:
    C = dict(SH); C.update(PAL[pal])
    assert len(rows) == 16, f"{name}: {len(rows)} rows"
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    for y, row in enumerate(rows):
        assert len(row) == 16, f"{name} row {y}: {len(row)}px -> {row!r}"
        assert all(ch in C for ch in row), f"{name} row {y}: unknown char in {row!r}"
        for x, ch in enumerate(row):
            if C[ch]:
                img.putpixel((x, y), C[ch] + (255,))
    img.save(f"{name}.png")
    print(name, "ok")

# Cursed flash frame: same stone, flame and glow swapped to a sick green.
EVIL = {'s': (104, 112, 86), 'S': (66, 74, 54), 'd': (36, 42, 30),
        'b': (190, 248, 150), 'B': (126, 206, 88), 'c': (56, 118, 44)}
C = dict(SH); C.update(EVIL)
img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
for y, row in enumerate(SHRINE):
    for x, ch in enumerate(row):
        if C[ch]:
            img.putpixel((x, y), C[ch] + (255,))
img.save("shrine_cursed.png")
print("shrine_cursed ok")
