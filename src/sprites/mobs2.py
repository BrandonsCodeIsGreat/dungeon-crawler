from PIL import Image

SHARED = {'i': (20, 15, 11),      # outline
          't': (232, 226, 212),   # bone: tusks, teeth, claws
          'e': (232, 162, 58)}    # ember eye

# Each mob gets its own ramp. Warm and earth throughout, except the two called:
# rat is bone white, troll is purple.
PAL = {
  "rat":    {'h': (244, 241, 234), 'o': (214, 208, 196), 'O': (160, 152, 138), 'd': (104, 97, 85)},
  "kobold": {'h': (226, 180, 108), 'o': (198, 145, 70),  'O': (142, 98, 42),   'd': (94, 64, 27)},
  "goblin": {'h': (176, 176, 94),  'o': (134, 134, 60),  'O': (92, 92, 38),    'd': (58, 58, 24)},
  "orc":    {'h': (206, 120, 78),  'o': (168, 84, 50),   'O': (116, 55, 32),   'd': (74, 34, 20)},
  "troll":  {'h': (176, 140, 206), 'o': (134, 98, 170),  'O': (92, 64, 122),   'd': (58, 39, 78)},
  "ogre":   {'h': (150, 112, 72),  'o': (110, 78, 46),   'O': (74, 51, 29),    'd': (46, 31, 18)},
}

RAT = [  # low, long, dragging tail. The only horizontal silhouette.
    "................", "................", "................", "................",
    "................",
    ".......iiii.....",
    "......ihhhhi....",
    "....iiooeooei...",
    "..iioooooooooi..",
    ".ioooooooooooi..",
    "ioooooooooooi.ii",
    "iOoooooooooi.iOi",
    ".ioooooooooi.ii.",
    "..i.ii.ii.i.....",
    "...i.i.i.i......",
    "................",
]
KOBOLD = [  # narrow, tall straight ears, long snout
    "................",
    "...i........i...",
    "...io......oi...",
    "...iOo....oOi...",
    "...iooiiiiooi...",
    "....iohhhhoi....",
    "....ioeooeoi....",
    ".....iooooitt...",
    ".....ioooooi....",
    "....iooooooi....",
    "....iOooooOi....",
    "....iooooooi....",
    ".....iooooi.....",
    ".....ii..ii.....",
    ".....id..di.....",
    "......i..i......",
]
GOBLIN = [  # hunched, ears swept wide, toothy
    "................", "................",
    ".i............i.",
    ".ioi........ioi.",
    "..ioii....iioi..",
    "..iOooiiiiooOi..",
    "...iohhhhhhoi...",
    "...ioeoooeoi....",
    "...iotttttoi....",
    "..iooooooooi....",
    ".iooooooooooi...",
    ".iOooooooooOi...",
    "..iooooooooi....",
    "..iooi..iooi....",
    "..idi....idi....",
    "..ii......ii....",
]
ORC = [  # wide and flat; shoulders run past the head on both sides
    "................", "................",
    "......iiii......",
    ".....ihhhhi.....",
    ".....ieooei.....",
    ".....itoots.....".replace("s","t"),
    "..iiiioooiiiii..",
    ".iooooooooooooi.",
    "ioooooooooooooOi",
    "iOooooooooooooOi",
    "ioooooooooooooOi",
    ".iiooooooooooii.",
    "...iooi..iooi...",
    "...iooi..iooi...",
    "...iddi..iddi...",
    "...iiii..iiii...",
]
TROLL = [
    "................",
    ".....iiiii......",
    "....ihhhhhi.....",
    "....ieoooei.....",
    "....iotttoi.....",
    "..iiiooooiii....",
    ".iooiooooiooi...",
    "iOooiooooiooOi..",
    "ioooioooOiooOi..",
    "ioooiooooioooi..",
    "iOooiooooiooOi..",
    "iiooiiooiiooii..",
    ".iddi.ii.iddi...",
    ".iiii.oo.iiii...",
    "......idi.......",
    "......iii.......",
]
OGRE = [  # no neck, shoulders at the tile edge, enormous gut
    "......iiii......",
    ".....ieooei.....",
    "iiiiiittttiiiiii",
    "ioooooiiiiioooOi",
    "ioooooooooooooOi",
    "iooooooooooooooi",
    "iOOooooooooooOOi",
    "iooooooooooooooi",
    "ioooooooooooooOi",
    "ioooOOOOOOOOoooi",
    "iooooooooooooooi",
    ".iooooooooooooi.",
    "..iiooooooooii..",
    "...iooi..iooi...",
    "...iddi..iddi...",
    "...iiii..iiii...",
]

S = 16
for name, rows in [("rat", RAT), ("kobold", KOBOLD), ("goblin", GOBLIN),
                   ("orc", ORC), ("troll", TROLL), ("ogre", OGRE)]:
    C = dict(SHARED); C.update(PAL[name]); C['.'] = None
    assert len(rows) == S, f"{name}: {len(rows)} rows"
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    for y, row in enumerate(rows):
        assert len(row) == S, f"{name} row {y}: {len(row)}px -> {row!r}"
        assert all(ch in C for ch in row), f"{name} row {y}: unknown char in {row!r}"
        for x, ch in enumerate(row):
            if C[ch]:
                img.putpixel((x, y), C[ch] + (255,))
    img.save(f"mob_{name}.png")
    print(f"mob_{name}", "ok")
