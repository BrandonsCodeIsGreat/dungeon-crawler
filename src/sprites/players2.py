from PIL import Image

C = {'.': None,
     'm': (111, 214, 138), 'M': (66, 150, 94), 'h': (176, 238, 190),
     'g': (232, 162, 58),  'G': (122, 90, 38), 'w': (216, 205, 190),
     'i': (16, 24, 18)}

# C1 -- C with the arms removed. Shoulders taper straight into the torso.
C1 = [
    "................",
    "......iiii......",
    ".....ihhhhi.....",
    ".....immmmi.....",
    ".....imMMmi.....",
    "......iiii......",
    "....iimmmmii....",
    "...immmmmmmmi...",
    "...immmmmmmmi...",
    "...iMmmmmmmMi...",
    "...immmmmmmmi...",
    "....immmmmmi....",
    "....imm..mmi....",
    "...iMmi..imMi...",
    "...immi..immi...",
    "...iiii..iiii...",
]
# C2 -- blade held upright and centred, tip above the head. The head sits left
# of centre so the sword can run the full height without overlapping the face.
C2 = [
    "................",
    "........ww......",
    "...iiii.gg......",
    "..ihhhhigg......",
    "..immmmigg......",
    "..imMMmigg......",
    "...iiii.gg......",
    "..iimmmmgg.ii...",
    ".immmmGGGGGGmi..",
    ".immmmmGGGGmmi..",
    ".iMmmmmmGGmmmi..",
    ".immmmmmGGmmmi..",
    "..immmmmmmmmi...",
    "..iMmi....imMi..",
    "..immi....immi..",
    "..iiii....iiii..",
]
# C3 -- same idea, short blade at chest height, head stays centred.
C3 = [
    "................",
    "......iiii......",
    ".....ihhhhi.....",
    ".....immmmi.....",
    ".....imMMmi.....",
    "......iiii......",
    ".......ww.......",
    "....iiigghii....",
    "...immmggmmmi...",
    "...immmggmmmi...",
    "...iMGGGGGGMi...",
    "...immmGGmmmi...",
    "....imm..mmi....",
    "...iMmi..imMi...",
    "...immi..immi...",
    "...iiii..iiii...",
]

S = 16
for name, rows in [("player_c1", C1), ("player_c2", C2), ("player_c3", C3)]:
    assert len(rows) == S, f"{name}: {len(rows)} rows"
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    for y, row in enumerate(rows):
        assert len(row) == S, f"{name} row {y}: {len(row)}px"
        assert all(ch in C for ch in row), f"{name} row {y}: unknown char"
        for x, ch in enumerate(row):
            if C[ch]:
                img.putpixel((x, y), C[ch] + (255,))
    img.save(f"{name}.png")
    print(name, "ok")
