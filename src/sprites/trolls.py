from PIL import Image

SHARED = {'i': (20, 15, 11), 't': (232, 226, 212), 'e': (232, 162, 58)}
P = {'h': (176, 140, 206), 'o': (134, 98, 170), 'O': (92, 64, 122), 'd': (58, 39, 78)}

# A -- hunched brute. Head sunk between huge shoulders, arms to the floor.
A = [
    "................",
    "....iiiiii......",
    "...ioooooOi.....",
    "..iiiiiiiiii....",
    ".iooihhhhioOi...",
    ".iooieooeiooi...",
    ".iooiotto ooi...".replace(" ","i"),
    ".iooiiiiiiooi...",
    ".ioooooooooOi...",
    ".iOoooooooooi...",
    ".iooooooooooi...",
    ".iioooooooOii...",
    "..iiooooooii....",
    "...iooiiooi.....",
    "...iddi.iddi....",
    "...iiii.iiii....",
]
# B -- knuckle-dragger. Massive top, stubby legs, fists planted on the ground.
B = [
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
# C -- lumpy giant. Stooped, pot-bellied, heavy brow and a bulbous nose.
C = [
    "................",
    "....iiiiii......",
    "...ihhhhhhi.....",
    "...ieoiioei.....",
    "...ioittioi.....",
    "...iooooooi.....",
    "..iiooooooii....",
    ".iooooooooooi...",
    "ioOoooooooooOi..",
    "iooooooooooooi..",
    "ioooOOOOOOoooi..",
    "iOooooooooooOi..",
    ".ioooooooooOi...",
    "..iooi..iooi....",
    "..iddi..iddi....",
    "..iiii..iiii....",
]

S = 16
for name, rows in [("troll_a", A), ("troll_b", B), ("troll_c", C)]:
    C_ = dict(SHARED); C_.update(P); C_['.'] = None
    assert len(rows) == S, f"{name}: {len(rows)} rows"
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    for y, row in enumerate(rows):
        assert len(row) == S, f"{name} row {y}: {len(row)}px -> {row!r}"
        assert all(ch in C_ for ch in row), f"{name} row {y}: unknown char in {row!r}"
        for x, ch in enumerate(row):
            if C_[ch]:
                img.putpixel((x, y), C_[ch] + (255,))
    img.save(f"mob_{name}.png")
    print(f"mob_{name}", "ok")
