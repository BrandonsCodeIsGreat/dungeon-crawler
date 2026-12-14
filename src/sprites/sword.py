from PIL import Image

# Drawn on the diagonal rather than rotated in CSS: a rotated pixel sprite
# resamples and goes soft, a redrawn one keeps hard pixel edges.
G  = (232, 184, 58)    # blade
H  = (252, 224, 130)   # blade edge highlight
W  = (252, 244, 214)   # tip glint
GD = (150, 110, 26)    # crossguard
K  = (168, 142, 96)    # grip
KD = (104, 86, 56)     # pommel
I  = (20, 15, 11)      # outline

img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
px = {}
def put(x, y, c):
    if 0 <= x < 16 and 0 <= y < 16:
        px[(x, y)] = c

# Blade: lower-left to upper-right, two pixels thick, lit on the upper edge.
for n in range(10):
    x, y = 4 + n, 11 - n
    put(x, y, G)
    put(x, y - 1, H)
put(13, 2, H); put(14, 1, W)          # tip

# Crossguard: perpendicular, through the base of the blade.
for n in range(-3, 4):
    put(4 + n, 12 + n, GD)

# Grip and pommel continue the blade line down-left.
for n in range(1, 4):
    put(4 - n, 11 + n, K)
put(0, 15, KD); put(1, 15, KD); put(0, 14, KD)

# Outline every lit pixel's empty neighbours so it reads against any floor.
for (x, y) in list(px):
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            nx, ny = x + dx, y + dy
            if 0 <= nx < 16 and 0 <= ny < 16 and (nx, ny) not in px:
                px[(nx, ny)] = I

for (x, y), c in px.items():
    img.putpixel((x, y), c + (255,))
img.save("item_strength.png")
print("diagonal sword written, opaque px:", len(px))
