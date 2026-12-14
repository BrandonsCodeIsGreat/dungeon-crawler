from PIL import Image

C = {'.': None,
     'm': (111, 214, 138),   # --moss
     'M': (72, 158, 100),    # moss shadow
     'h': (168, 232, 184),   # moss highlight
     'i': (18, 26, 20)}      # outline

# 16x16. Readable at 16px: solid torso, clear limb separation, dark outline
# so it holds up against both lit and dim floor.
PLAYER = [
    "................",
    "......iiii......",
    ".....ihhhhi.....",
    ".....immmmi.....",
    ".....imMMmi.....",
    "......immi......",
    "...iiimmmmiii...",
    "..ihmmmmmmmmhi..",
    "..immmmmmmmmmi..",
    "..iMmmmmmmmmMi..",
    "...iimmmmmmii...",
    ".....immmmi.....",
    ".....immimi.....",
    "....iMmi.imMi...",
    "....immi.immi...",
    "....iiii.iiii...",
]

S = 16
img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
assert len(PLAYER) == S
for y, row in enumerate(PLAYER):
    assert len(row) == S, f"row {y} is {len(row)}px"
    assert all(ch in C for ch in row), f"row {y} has an unknown pixel char"
    for x, ch in enumerate(row):
        if C[ch]:
            img.putpixel((x, y), C[ch] + (255,))
img.save("player.png")
print("player.png written", img.size, "opaque px:", sum(1 for x in range(S) for y in range(S) if img.getpixel((x,y))[3]))
