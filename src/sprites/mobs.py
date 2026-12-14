from PIL import Image

# Ochre / earthtone band. Mobs separate by silhouette and value, not hue.
C = {'.': None,
     'h': (217, 181, 116),   # pale ochre highlight
     'o': (184, 137, 63),    # mid ochre
     'O': (125, 90, 40),     # deep ochre shadow
     'd': (92, 66, 32),      # darkest ochre
     't': (216, 205, 190),   # bone: tusks, teeth, claws
     'e': (232, 162, 58),    # ember eye
     'i': (22, 17, 12)}      # outline

RAT = [  # low, long, tail. Reads as "small and fast".
    "................", "................", "................", "................",
    "................",
    "........iiii....",
    ".......ihhhhi...",
    "....iiiooeoei...",
    "..iioooooooooi..",
    ".iooooooooooooi.",
    "ioOooooooooooi.i",
    "iooooooooooooiOi",
    ".iooooooooooi.i.",
    "..i.ii..ii.i....",
    "...i.i..i.i.....",
    "................",
]
KOBOLD = [  # narrow and upright: tall straight ears, long snout, small frame
    "................",
    "...i........i...",
    "...io......oi...",
    "...io......oi...",
    "...ioi....ioi...",
    "....ioiiiioi....",
    "....ioeooeoi....",
    ".....ioooitt....",
    ".....ioooi......",
    "....iooooooi....",
    "....ioOooOoi....",
    "....iooooooi....",
    ".....ioooi......",
    ".....ii.ii......",
    ".....i...i......",
    "................",
]
GOBLIN = [  # hunched, wide pointed ears
    "................", "................",
    "..i..........i..",
    "..ii........ii..",
    "..ioii....iioi..",
    "..iooiiiiiiooi..",
    "...ioohhhhooi...",
    "...ioeooooeoi...",
    "...ioottttooi...",
    "..iooooooooooi..",
    "..ioOoooooooOi..",
    "..iooooooooooi..",
    "...iooi..iooi...",
    "...ioi....ioi...",
    "...ii......ii...",
    "................",
]
ORC = [  # wide, flat and square: shoulders far past the head, heavy tusks
    "................", "................", "................",
    "......iiii......",
    ".....ihhhhi.....",
    ".....ieooei.....",
    ".....itoot i....".replace(" i","i."),
    "iiiiiioooiiiiii.",
    "ioooooooooooooi.",
    "ioOooooooooooOi.",
    "iooooooooooooOi.",
    "iiiooooooooiiii.",
    "...iooi..iooi...",
    "...iddi..iddi...",
    "...iiii..iiii...",
    "................",
]
TROLL = [  # very tall, very thin: small head, arms hanging to the ankles
    "....iiii........",
    "...ihhhhi.......",
    "...ieooei.......",
    "...iooooi.......",
    "..iiooooii......",
    ".ioiooooioi.....",
    ".ioiooooioi.....",
    ".ioiooooioi.....",
    ".iOiooooiOi.....",
    ".ioiooooioi.....",
    ".ioiooooioi.....",
    ".iOiiooiiOi.....",
    ".iii.ii.iii.....",
    "....iooi........",
    "....iddi........",
    "....iiii........",
]
OGRE = [  # bursts the tile: no neck, shoulders at the top edge, enormous gut
    "......iiii......",
    "iiiiiioeeoiiiiii",
    "ioooooitti ooooi".replace(" o","oo")[:16],
    "iooooooiiooooooi",
    "ioooooooooooooOi",
    "iooooooooooooooi",
    "ioOOoooooooOOooi",
    "iooooooooooooooi",
    "iooooooooooooooi",
    "ioooOOOOOOOOoooi",
    "iooooooooooooooi",
    "iiooooooooooooii",
    ".iiooooooooooii.",
    "...iooi..iooi...",
    "...iddi..iddi...",
    "...iiii..iiii...",
]

S = 16
for name, rows in [("mob_rat", RAT), ("mob_kobold", KOBOLD), ("mob_goblin", GOBLIN),
                   ("mob_orc", ORC), ("mob_troll", TROLL), ("mob_ogre", OGRE)]:
    assert len(rows) == S, f"{name}: {len(rows)} rows"
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    for y, row in enumerate(rows):
        assert len(row) == S, f"{name} row {y}: {len(row)}px -> {row!r}"
        assert all(ch in C for ch in row), f"{name} row {y}: unknown char in {row!r}"
        for x, ch in enumerate(row):
            if C[ch]:
                img.putpixel((x, y), C[ch] + (255,))
    img.save(f"{name}.png")
    print(name, "ok")
