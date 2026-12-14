from PIL import Image

SHARED = {'i': (12, 9, 6),        # heavier outline than trash
          't': (232, 226, 212),   # bone
          'e': (255, 206, 92),    # hot eye
          'g': (232, 162, 58),    # ember gold: crown, trophies, warpaint
          'G': (150, 96, 26),
          '.': None}

PAL = {
  # Same hues as the base mob, pushed darker and richer so they read as elder
  # versions of the same creature rather than a different species.
  "orc":  {'h': (214, 128, 82), 'o': (172, 82, 46), 'O': (108, 48, 26), 'd': (62, 26, 14)},
  "ogre": {'h': (158, 116, 72), 'o': (112, 78, 44), 'O': (70, 47, 25), 'd': (40, 26, 14)},
}

# Orc warchief: the orc's wide flat build, crowned, with a trophy mantle.
ORC = [  # horned warhelm breaking the tile edges, spiked pauldrons, hulking mass
    "ig..........gi..",
    "igg........ggi..",
    ".igg..gg..ggi...",
    "..iggihhiggi....",
    "...igehheji.....".replace("j","g"),
    "...iihhhhii.....",
    "..g.itttti.g....",
    ".igiioooooiigi..",
    "igiooooooooooigi",
    "iiooooooooooooii",
    ".iOoooooooooOi..",
    ".iooooooooooooi.",
    ".iiooooooooooii.",
    "..iooi....iooi..",
    "..iddi....iddi..",
    "..iiii....iiii..",
]
# Ogre tyrant: the ogre's tile-filling mass, iron-banded, with a gold gorget.
OGRE = [  # shoulder spikes punching out of the tile, head sunk, massive banded gut
    "g............g..",
    "gg..iiiiii..gg..",
    ".gg.ieooei.gg...",
    "..ggitttigg.....",
    "iiigiiiiiigiiii.",
    "iooogoooogooooi.",
    "iooooooooooooOi.",
    "iOOoooooooooOOi.",
    "iooooooooooooOi.",
    "ioooGGGGGGGGooi.",
    "iooooooooooooOi.",
    ".iooooooooooooi.",
    "..iiooooooooii..",
    "...iooi..iooi...",
    "...iddi..iddi...",
    "...iiii..iiii...",
]

S = 16
for name, rows, pal in [("mini_orc", ORC, "orc"), ("mini_ogre", OGRE, "ogre")]:
    C = dict(SHARED); C.update(PAL[pal])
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
