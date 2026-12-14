from PIL import Image

BASE = {'i': (10, 8, 6), '.': None}

PAL = {
  # Grondar: iron plate and old blood. Pure physical threat.
  "grondar": {'o': (150, 60, 44), 'O': (96, 36, 28), 'h': (198, 96, 74), 'd': (56, 20, 16),
              'm': (142, 148, 156), 'M': (84, 90, 98), 'e': (255, 196, 92), 'g': (232, 162, 58)},
  # Skarn: sickly bone-yellow, with brood clinging to it.
  "skarn":   {'o': (198, 182, 108), 'O': (138, 124, 66), 'h': (236, 226, 164), 'd': (78, 70, 36),
              'm': (120, 150, 86), 'M': (74, 96, 52), 'e': (168, 255, 120), 'g': (232, 162, 58)},
  # Hollow Warden: cold steel around an empty void. No flesh anywhere.
  "warden":  {'o': (132, 146, 164), 'O': (82, 94, 110), 'h': (196, 210, 226), 'd': (26, 30, 38),
              'm': (16, 18, 24), 'M': (10, 11, 15), 'e': (94, 201, 224), 'g': (232, 162, 58)},
  # Ur-Moloch: raw regenerating meat around a hot core.
  "moloch":  {'o': (188, 72, 92), 'O': (124, 42, 60), 'h': (228, 122, 136), 'd': (70, 22, 34),
              'm': (238, 160, 170), 'M': (150, 60, 78), 'e': (255, 214, 120), 'g': (255, 180, 70)},
  # Xiphara: violet and pale, tall and draining.
  "xiphara": {'o': (138, 96, 178), 'O': (90, 58, 124), 'h': (196, 162, 228), 'd': (52, 32, 74),
              'm': (232, 226, 240), 'M': (158, 150, 178), 'e': (236, 128, 255), 'g': (232, 162, 58)},
  # Rot King: blackened green with a gold crown that outlasts him.
  "rotking": {'o': (104, 134, 76), 'O': (64, 86, 44), 'h': (158, 194, 112), 'd': (34, 46, 24),
              'm': (214, 222, 196), 'M': (132, 142, 112), 'e': (190, 255, 120), 'g': (232, 162, 58)},
}

# Wide, armoured, cleaver raised over one shoulder. Reads as a wall of muscle.
GRONDAR = [  # upright and squat, cleaver hoisted on one side, legs planted centre
    ".........immmi..",
    "........immmmmi.",
    "...iiii.immmmmi.",
    "..imMMmi.immmi..",
    "..ieooei..iMi...",
    "..iommoi..iMi...",
    ".iiooooii.iMi...",
    "iooooooooiiMii..",
    "ioOooooooooooi..",
    "iooooooooooooi..",
    "iooooooooooOi...",
    "iiooooooooooi...",
    ".iiooooooooii...",
    "...iooiiooi.....",
    "...iddiiddi.....",
    "...iiiiiiii.....",
]
# Arms thrown wide, brood swarming off its body. Asymmetric and busy.
SKARN = [
    "i..............i",
    "ii..iiiiiiii..ii",
    "idi.ioooooooi.id",
    ".idiioeooeoiiid.",
    "..idioooooooidi.",
    "...iioooooooii..",
    "..imiioooooiimi.",
    "..iMmiiooiiimMi.",
    "...iooooooooi...",
    "..imoooooooomi..",
    "..iMiooooooiMi..",
    "...iiooooooii...",
    "..imi.iooi.imi..",
    "..iMi.iddi.iMi..",
    "..iii.iiii.iii..",
    "................",
]
# A standing suit of plate with nothing inside: void body, two cold eyes.
WARDEN = [
    "......iiii......",
    ".....ihhhhi.....",
    ".....iomoi......",
    ".....ieme i.....".replace(" ","e"),
    "....iiommii.....",
    "..iiiommmoiii...",
    ".ihoiommmmoioh..",
    ".iooiommmmoiooi.",
    ".iOoiommmmoioOi.",
    ".ihoiommmmoioh..",
    "..iiiommmmoiii..",
    "....iommmmoi....",
    "....iomMMmoi....",
    "....ioMiiMoi....",
    "....iddiidd i...".replace(" i","i."),
    "....iiii.iii....",
]
# A tumorous mass: no limbs, splitting lobes, a hot core that knits it back.
MOLOCH = [
    "....iii..iii....",
    "..iiomoiiomoii..",
    ".iooooooooooooi.",
    "ioooooooooooooi.",
    "ioomoooooooomooi",
    "ioooooogooooooOi",
    "iooooogegooooooi",
    "iooooogegoooooOi",
    "ioooooogooooooOi",
    "ioomooooooomoooi",
    "iooooooooooooooi",
    ".ioOoooooooooOi.",
    "..iomoiiiiomoi..",
    "...iiii..iiii...",
    "................",
    "................",
]
# Tall and narrow, cloaked, with long draining arms and a lifted chalice.
XIPHARA = [  # tall, arms spread wide and draining, cloak flaring to a wide hem
    "ig....iiii....gi",
    "igi..ihhhhi..igi",
    ".igi.ioeeoi.igi.",
    "..igi.iooi.igi..",
    "..iMiiioiiiiMi..",
    "..iooooooooooi..",
    "...ioooooooi....",
    "...iommmmoi.....",
    "...ioommooi.....",
    "...iooooooi.....",
    "..iOoooooooi....",
    "..iooooooooi....",
    ".iOooooooooOi...",
    ".ioooooooooooi..",
    "iMMMMMMMMMMMMMi.",
    "iiiiiiiiiiiiii..",
]
# Crowned skeleton slumped on a throne of its own rot, dripping.
ROTKING = [
    "...g.g.g.g.g....",
    "...iggggggggi...",
    "....ihhhhhhi....",
    "....ieooooei....",
    "....iommmoi.....",
    "..iiiiooiiiii...",
    ".imoooooooooMi..",
    ".ioooooooooooi..",
    ".ioomoooooomoi..",
    ".iooooooooooOi..",
    "..ioooooooooi...",
    "..iimoooooMii...",
    "...ioi.i.ioi....",
    "..imi..d..imi...",
    "..idi..d..idi...",
    "...i...d...i....",
]

S = 16
for name, rows, pal in [("boss_grondar", GRONDAR, "grondar"), ("boss_skarn", SKARN, "skarn"),
                        ("boss_warden", WARDEN, "warden"), ("boss_moloch", MOLOCH, "moloch"),
                        ("boss_xiphara", XIPHARA, "xiphara"), ("boss_rotking", ROTKING, "rotking")]:
    C = dict(BASE); C.update(PAL[pal])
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
