from PIL import Image

C = {'.': None,
     'm': (111, 214, 138), 'M': (66, 150, 94), 'h': (176, 238, 190),
     'g': (232, 162, 58),  'G': (122, 90, 38),
     'i': (16, 24, 18)}

# A -- adventurer with a drawn sword. Asymmetric silhouette, gold blade for a
# second read; the weapon is the thing that says "this one is me".
A = [
    "................",
    "....iiiii.......",
    "...ihhhhhi......",
    "...immmmmi..g...",
    "...imMiiMi..g...",
    "....iiiii...g...",
    "...iimmmii..g...",
    "..ihmmmmmhi.g...",
    "..immmmmmmiGG...",
    "..immmmmmmmi....",
    "..iimmmmmmii....",
    "....immmmi......",
    "....immmmi......",
    "...iMmi.imMi....",
    "...immi.immi....",
    "...iiii.iiii....",
]
# B -- hooded delver. Cloak gives a wide stable base, hood shadow reads as a
# face without needing eye pixels to survive downscaling.
B = [
    "................",
    ".....iiiii......",
    "....ihhhhhi.....",
    "...immmmmmmi....",
    "...imiiiiimi....",
    "...imMiiiMmi....",
    "....immmmmi.....",
    "...immmmmmmi....",
    "..immmmmmmmmi...",
    "..imMmmmmmMmi...",
    "..immmmmmmmmi...",
    "..iMmmmmmmmMi...",
    "...immmmmmmi....",
    "...immmmmmmi....",
    "...iMMi.iMMi....",
    "...iiii.iiii....",
]
# C -- plain hero. Clear neck gap, arms held clear of the torso, wide leg gap.
# The most legible at 16px, the least characterful.
C_ = [
    "................",
    "......iiii......",
    ".....ihhhhi.....",
    ".....immmmi.....",
    ".....imMMmi.....",
    "......iiii......",
    "...iimmmmmmii...",
    "..ihmmmmmmmmhi..",
    "..immmmmmmmmmi..",
    "...iimmmmmmii...",
    ".....immmmi.....",
    "....immmmmmi....",
    "....imm..mmi....",
    "...iMmi..imMi...",
    "...immi..immi...",
    "...iiii..iiii...",
]

S = 16
for name, rows in [("player_a", A), ("player_b", B), ("player_c", C_)]:
    assert len(rows) == S, f"{name}: {len(rows)} rows"
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    for y, row in enumerate(rows):
        assert len(row) == S, f"{name} row {y}: {len(row)}px"
        assert all(ch in C for ch in row), f"{name} row {y}: unknown char"
        for x, ch in enumerate(row):
            if C[ch]:
                img.putpixel((x, y), C[ch] + (255,))
    img.save(f"{name}.png")
    print(name, "ok, opaque px:", sum(1 for x in range(S) for y in range(S) if img.getpixel((x,y))[3]))
