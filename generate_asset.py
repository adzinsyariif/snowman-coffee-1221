#!/usr/bin/env python3
"""Generate asset.png: a snowman patiently queuing for a hot coffee.

Flat illustration drawn with PIL at 3x resolution, downscaled to
1024x1024 for clean edges. One clear joke: a creature made of snow
waiting in line for the hot drink that could melt him.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter

SS = 3                 # supersample factor
W = 1024 * SS          # canvas edge while drawing
OUT = 1024


def s(v):
    return v * SS


def box(x0, y0, x1, y1):
    return [s(x0), s(y0), s(x1), s(y1)]


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


img = Image.new("RGB", (W, W), (217, 232, 242))
d = ImageDraw.Draw(img, "RGBA")

# ---------------------------------------------------------------- background
# Cold blue on the left (snowman's world) warming to cafe cream on the right.
cold, warm = (196, 220, 238), (250, 231, 203)
for x in range(W):
    d.line([(x, 0), (x, s(800))], fill=lerp(cold, warm, x / W))

# Floor: warm wood with plank seams, slightly darker toward the viewer.
for y in range(int(s(800)), W):
    t = (y - s(800)) / (W - s(800))
    d.line([(0, y), (W, y)], fill=lerp((196, 152, 110), (150, 108, 72), t))
for i, y in enumerate((845, 895, 950)):
    d.line([(0, s(y)), (W, s(y))], fill=(128, 90, 58, 120), width=s(3))
for x in range(60, 1024, 170):
    d.line([(s(x), s(800)), (s(x - 40), s(1024))], fill=(128, 90, 58, 70), width=s(3))
d.rectangle(box(0, 792, 1024, 802), fill=(120, 84, 54))

# Arched window, top-left: snowy blue outside, where he came from.
# Interior painted on its own layer and clipped to the arch.
win = Image.new("RGBA", (W, W), (0, 0, 0, 0))
wd = ImageDraw.Draw(win)
wd.rectangle(box(72, 82, 256, 370), fill=(168, 205, 235))
wd.ellipse(box(52, 306, 212, 386), fill=(238, 246, 252))            # snow bank
wd.ellipse(box(140, 294, 282, 380), fill=(244, 250, 254))
random.seed(7)
for _ in range(46):
    fx, fy = random.uniform(86, 242), random.uniform(100, 300)
    r = random.uniform(2.5, 5.5)
    wd.ellipse(box(fx - r, fy - r, fx + r, fy + r), fill=(255, 255, 255, 220))
win_mask = Image.new("L", (W, W), 0)
ImageDraw.Draw(win_mask).rounded_rectangle(box(72, 82, 256, 370), radius=s(92), fill=255)
d.rounded_rectangle(box(56, 66, 272, 386), radius=s(108), fill=(120, 84, 54))
img.paste(win, (0, 0), Image.composite(win_mask, Image.new("L", (W, W), 0), win_mask))
d = ImageDraw.Draw(img, "RGBA")
d.line([(s(164), s(84)), (s(164), s(368))], fill=(120, 84, 54), width=s(9))
d.line([(s(74), s(232)), (s(254), s(232))], fill=(120, 84, 54), width=s(9))

# Hanging lamp over the counter, warm glow.
glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse(box(700, 30, 1024, 430), fill=(255, 196, 110, 90))
img.paste(Image.alpha_composite(img.convert("RGBA"), glow.filter(ImageFilter.GaussianBlur(s(60)))).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")
d.line([(s(880), 0), (s(880), s(96))], fill=(70, 50, 38), width=s(6))
d.polygon([(s(818), s(158)), (s(942), s(158)), (s(906), s(94)), (s(854), s(94))], fill=(214, 96, 64))
d.ellipse(box(862, 146, 898, 178), fill=(255, 224, 150))

# Wall clock, centre-top: he has been waiting a while. No numerals, just ticks.
ckx, cky = 508, 168
d.ellipse(box(ckx - 62, cky - 62, ckx + 62, cky + 62), fill=(120, 84, 54))
d.ellipse(box(ckx - 52, cky - 52, ckx + 52, cky + 52), fill=(252, 250, 244))
for ang in range(0, 360, 30):
    rad = math.radians(ang)
    d.line([(s(ckx + 42 * math.sin(rad)), s(cky - 42 * math.cos(rad))),
            (s(ckx + 48 * math.sin(rad)), s(cky - 48 * math.cos(rad)))],
           fill=(120, 100, 80), width=s(4))
d.line([(s(ckx), s(cky)), (s(ckx - 24), s(cky - 20))], fill=(70, 56, 44), width=s(8))   # hour hand
d.line([(s(ckx), s(cky)), (s(ckx + 10), s(cky - 40))], fill=(70, 56, 44), width=s(6))   # minute hand
d.ellipse(box(ckx - 6, cky - 6, ckx + 6, cky + 6), fill=(214, 96, 64))

# ------------------------------------------------------------- coffee counter
# Back shelf with simple cups (no text anywhere), below the lamp.
d.rounded_rectangle(box(742, 252, 1006, 270), radius=s(8), fill=(120, 84, 54))
for cx, col in ((790, (214, 96, 64)), (852, (66, 140, 150)), (914, (238, 183, 84))):
    d.rounded_rectangle(box(cx - 24, 214, cx + 24, 252), radius=s(7), fill=col)
    d.arc(box(cx + 14, 220, cx + 40, 246), start=-70, end=70, fill=col, width=s(7))

# Espresso machine on the counter.
d.rounded_rectangle(box(848, 330, 1004, 508), radius=s(22), fill=(96, 104, 116))
d.rounded_rectangle(box(848, 330, 1004, 372), radius=s(20), fill=(128, 138, 152))
d.rounded_rectangle(box(884, 396, 968, 436), radius=s(10), fill=(64, 70, 82))
d.rectangle(box(916, 436, 936, 456), fill=(52, 56, 66))
d.ellipse(box(970, 386, 992, 408), fill=(214, 96, 64))            # red knob
d.rounded_rectangle(box(902, 462, 950, 498), radius=s(6), fill=(250, 248, 244))
d.rectangle(box(902, 462, 950, 474), fill=(110, 66, 38))          # coffee in cup

# Counter body + top slab.
d.rectangle(box(726, 540, 1024, 884), fill=(146, 96, 62))
for x in range(762, 1024, 58):
    d.line([(s(x), s(556)), (s(x), s(868))], fill=(120, 76, 46), width=s(5))
d.rounded_rectangle(box(700, 500, 1030, 548), radius=s(14), fill=(92, 58, 36))
d.rounded_rectangle(box(700, 500, 1030, 520), radius=s(10), fill=(122, 80, 50))

# THE cup: big, steaming, on the counter edge nearest the snowman.
cup_x, cup_y = 772, 500                       # base centre of the cup
d.ellipse(box(cup_x - 62, cup_y - 8, cup_x + 62, cup_y + 10), fill=(240, 236, 228))  # saucer
d.polygon([(s(cup_x - 46), s(cup_y - 72)), (s(cup_x + 46), s(cup_y - 72)),
           (s(cup_x + 36), s(cup_y - 6)), (s(cup_x - 36), s(cup_y - 6))], fill=(252, 250, 246))
d.arc(box(cup_x + 30, cup_y - 64, cup_x + 78, cup_y - 16), start=-75, end=75,
      fill=(252, 250, 246), width=s(11))
d.ellipse(box(cup_x - 46, cup_y - 84, cup_x + 46, cup_y - 60), fill=(110, 66, 38))
d.ellipse(box(cup_x - 20, cup_y - 79, cup_x + 8, cup_y - 67), fill=(196, 140, 92))  # crema swirl
d.polygon([(s(cup_x - 41), s(cup_y - 46)), (s(cup_x + 41), s(cup_y - 46)),
           (s(cup_x + 38), s(cup_y - 22)), (s(cup_x - 38), s(cup_y - 22))], fill=(214, 96, 64))

# Steam curls rising from the cup — the dangerous, tempting part.
# Three parallel wisps on a softened layer so they read as vapour, not sticks.
steam = Image.new("RGBA", (W, W), (0, 0, 0, 0))
sd = ImageDraw.Draw(steam)
for dx, alpha in ((-26, 200), (0, 235), (26, 190)):
    pts = []
    for i in range(41):
        t = i / 40
        pts.append((s(cup_x + dx + 11 * math.sin(t * 4.2)),
                    s(cup_y - 92 - t * 118)))
    sd.line(pts, fill=(255, 255, 255, alpha), width=s(13), joint="curve")
img.paste(Image.alpha_composite(
    img.convert("RGBA"), steam.filter(ImageFilter.GaussianBlur(s(4)))).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

# ------------------------------------------------- customer ahead in the queue
# One simple person in front of him, back three-quarter view, facing counter.
px = 648
d.ellipse(box(px - 66, 884, px + 72, 916), fill=(90, 60, 38, 90))     # shadow
d.rounded_rectangle(box(px - 26, 760, px - 2, 884), radius=s(10), fill=(70, 74, 96))   # legs
d.rounded_rectangle(box(px + 8, 760, px + 34, 884), radius=s(10), fill=(60, 64, 86))
d.rounded_rectangle(box(px - 34, 876, px + 2, 896), radius=s(8), fill=(52, 44, 40))    # shoes
d.rounded_rectangle(box(px + 2, 876, px + 42, 896), radius=s(8), fill=(52, 44, 40))
d.polygon([(s(px - 58), s(782)), (s(px + 62), s(782)), (s(px + 46), s(556)),
           (s(px - 42), s(556))], fill=(232, 168, 66))                 # mustard coat
d.ellipse(box(px - 44, 522, px + 48, 584), fill=(232, 168, 66))        # rounded shoulders
d.polygon([(s(px - 58), s(782)), (s(px - 30), s(782)), (s(px - 34), s(548)),
           (s(px - 42), s(556))], fill=(222, 158, 58))                 # coat shading
d.line([(s(px + 38), s(574)), (s(px + 74), s(664))], fill=(214, 150, 52), width=s(30))  # arm
d.ellipse(box(px + 60, 650, px + 90, 682), fill=(244, 194, 160))       # hand
d.ellipse(box(px - 38, 434, px + 42, 522), fill=(244, 194, 160))       # head
d.pieslice(box(px - 44, 412, px + 48, 486), start=180, end=360, fill=(66, 140, 150))  # beanie
d.rounded_rectangle(box(px - 46, 446, px + 50, 470), radius=s(12), fill=(54, 120, 130))
d.ellipse(box(px - 13, 398, px + 17, 428), fill=(250, 246, 238))       # pompom
for ex in (px - 14, px + 18):                                          # eyes, glancing at counter
    d.ellipse(box(ex, 484, ex + 9, 497), fill=(52, 44, 40))
d.arc(box(px - 6, 494, px + 26, 518), start=20, end=140, fill=(150, 96, 70), width=s(5))
d.ellipse(box(px - 30, 496, px - 8, 512), fill=(248, 168, 160, 150))    # cheek

# ------------------------------------------------------------------- snowman
sx = 352                                       # centre x of the hero
# Melt puddle under him + wet footprints trailing back (he walked in).
d.ellipse(box(sx - 196, 862, sx + 210, 928), fill=(150, 196, 228, 200))
d.ellipse(box(sx - 150, 876, sx + 160, 918), fill=(178, 216, 242, 200))
for fx, fy, r in ((120, 918, 20), (176, 884, 17), (96, 862, 15)):
    d.ellipse(box(fx - r, fy - r // 2, fx + r, fy + r // 2), fill=(150, 196, 228, 150))
d.ellipse(box(sx - 180, 884, sx + 186, 922), fill=(90, 60, 38, 60))    # soft shadow

# Body: three stacked spheres with a soft cool shaded side, clipped
# to each sphere so the shading follows the curve instead of a chord.
def snowball(cx, cy, rx, ry):
    global img, d
    # Opaque white base so the blur below cannot drag transparent-black
    # into the rim and leave a grey halo.
    layer = Image.new("RGBA", (W, W), (250, 252, 255, 255))
    ld = ImageDraw.Draw(layer)
    ld.ellipse(box(cx - rx * 1.45, cy - ry * 0.55, cx + rx * 0.25, cy + ry * 1.35),
               fill=(210, 230, 246, 255))                              # cool shade, lower-left
    ld.ellipse(box(cx - rx * 0.62, cy - ry * 0.92, cx + rx * 0.30, cy - ry * 0.18),
               fill=(255, 255, 255, 255))                              # lit crown
    layer = layer.filter(ImageFilter.GaussianBlur(s(16)))              # soften shade edges
    mask = Image.new("L", (W, W), 0)
    ImageDraw.Draw(mask).ellipse(box(cx - rx, cy - ry, cx + rx, cy + ry), fill=255)
    img.paste(layer, (0, 0), mask)
    d = ImageDraw.Draw(img, "RGBA")

snowball(sx, 772, 172, 138)                    # base
snowball(sx, 592, 128, 112)                    # belly
snowball(sx + 6, 420, 98, 94)                  # head, nudged toward the coffee

# Twig arms: left one drooping patiently, right one holding up a coin to pay.
d.line([(s(sx - 112), s(566)), (s(sx - 196), s(636))], fill=(110, 74, 44), width=s(13))
for ex, ey in ((sx - 226, 612), (sx - 220, 652), (sx - 196, 672)):
    d.line([(s(sx - 196), s(636)), (s(ex), s(ey))], fill=(110, 74, 44), width=s(8))
d.line([(s(sx + 112), s(572)), (s(sx + 188), s(540))], fill=(110, 74, 44), width=s(13))
for ex, ey in ((sx + 206, 512), (sx + 218, 524)):
    d.line([(s(sx + 188), s(540)), (s(ex), s(ey))], fill=(110, 74, 44), width=s(8))
d.ellipse(box(sx + 182, 486, sx + 234, 538), fill=(246, 196, 66))      # gold coin, held ready
d.ellipse(box(sx + 192, 496, sx + 224, 528), outline=(206, 156, 40), width=s(5))

# Scarf: red wrap + tail hanging down his front.
d.rounded_rectangle(box(sx - 92, 478, sx + 104, 534), radius=s(28), fill=(206, 62, 58))
d.rounded_rectangle(box(sx - 92, 478, sx + 104, 502), radius=s(24), fill=(226, 84, 78))
d.polygon([(s(sx + 30), s(520)), (s(sx + 92), s(520)), (s(sx + 82), s(664)),
           (s(sx + 24), s(648))], fill=(206, 62, 58))
for i in range(4):
    fx = sx + 32 + i * 15
    d.line([(s(fx), s(656)), (s(fx - 2), s(682))], fill=(206, 62, 58), width=s(7))
d.rectangle(box(sx + 27, 586, sx + 88, 606), fill=(246, 196, 66))      # scarf stripe

# Coal buttons down the belly.
for by in (576, 630, 684):
    d.ellipse(box(sx - 13, by - 13, sx + 13, by + 13), fill=(44, 48, 60))

# Face: patient, hopeful, eyes fixed on the steaming cup.
hx, hy = sx + 6, 420
d.arc(box(hx - 58, hy - 62, hx - 14, hy - 26), start=195, end=330, fill=(90, 100, 116), width=s(7))  # brows, raised
d.arc(box(hx + 16, hy - 62, hx + 60, hy - 26), start=210, end=345, fill=(90, 100, 116), width=s(7))
for ex in (hx - 36, hx + 38):
    d.ellipse(box(ex - 13, hy - 34, ex + 13, hy + 2), fill=(44, 48, 60))          # coal eyes
    d.ellipse(box(ex + 3, hy - 28, ex + 11, hy - 18), fill=(255, 255, 255))       # sparkle, toward coffee
d.polygon([(s(hx + 2), s(hy - 2)), (s(hx + 104), s(hy + 16)), (s(hx + 0), s(hy + 26))],
          fill=(240, 122, 44))                                                    # carrot nose
d.line([(s(hx + 30), s(hy + 6)), (s(hx + 34), s(hy + 18))], fill=(206, 96, 30), width=s(5))
d.arc(box(hx - 34, hy + 18, hx + 38, hy + 66), start=18, end=140, fill=(90, 100, 116), width=s(7))  # small hopeful smile
d.ellipse(box(hx - 78, hy + 16, hx - 38, hy + 46), fill=(248, 168, 160, 170))     # rosy cheeks
d.ellipse(box(hx + 52, hy + 20, hx + 88, hy + 48), fill=(248, 168, 160, 170))
# Nervous melt drops falling clear of his silhouette, beside his head.
d.ellipse(box(hx - 122, hy + 18, hx - 112, hy + 32), fill=(150, 196, 228, 170))
d.polygon([(s(hx - 124), s(hy + 52)), (s(hx - 110), s(hy + 52)), (s(hx - 117), s(hy + 74))],
          fill=(140, 190, 226))
d.ellipse(box(hx - 126, hy + 68, hx - 108, hy + 92), fill=(140, 190, 226))

# ------------------------------------------------------------ queue rope line
# Two brass stanchions + sagging red rope across the front of BOTH
# queuers, running up to the counter: this is a line, and he is in it.
for gx in (108, 684):
    d.ellipse(box(gx - 42, 936, gx + 42, 962), fill=(150, 116, 52))
    d.rectangle(box(gx - 9, 824, gx + 9, 946), fill=(196, 156, 74))
    d.ellipse(box(gx - 17, 796, gx + 17, 830), fill=(222, 182, 92))
rope = []
for i in range(81):
    t = i / 80
    rope.append((s(108 + t * (684 - 108)), s(822 + 62 * math.sin(t * math.pi))))
d.line(rope, fill=(178, 48, 52), width=s(17), joint="curve")
d.line([(x, y - s(5)) for x, y in rope], fill=(206, 74, 78), width=s(6), joint="curve")

# A few drifting snowflakes near the window side for the cold/warm contrast.
random.seed(21)
for _ in range(26):
    fx, fy = random.uniform(20, 470), random.uniform(30, 700)
    r = random.uniform(3, 7)
    d.ellipse(box(fx - r, fy - r, fx + r, fy + r), fill=(255, 255, 255, 150))

out = img.resize((OUT, OUT), Image.LANCZOS)
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "asset.png")
out.save(path, optimize=True)
print(path, out.size, os.path.getsize(path), "bytes")
