#!/usr/bin/env python3
"""Generate 10 pure-graphic (no writings) companion JPGs for the Chrome disclosure."""
import os
import math
from PIL import Image, ImageDraw

OUT = "/mnt/d/k/internetworking/owlman/Chrome/other_images"
os.makedirs(OUT, exist_ok=True)

W, H = 1200, 675
BG = (13, 15, 20)
PANEL = (24, 28, 40)
PANEL2 = (32, 37, 54)
GRID = (28, 33, 47)
BLUE = (96, 165, 250)
VIOLET = (139, 124, 246)
CYAN = (80, 200, 230)
RED = (240, 72, 62)
AMBER = (245, 184, 61)
GREEN = (74, 222, 128)
GREY = (150, 158, 178)


def new():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    for x in range(0, W, 40):
        d.line([(x, 0), (x, H)], fill=GRID, width=1)
    for y in range(0, H, 40):
        d.line([(0, y), (W, y)], fill=GRID, width=1)
    d.rectangle([0, 0, W, 12], fill=(20, 22, 30))
    d.rectangle([0, H - 12, W, H], fill=(20, 22, 30))
    return img, d


def panel(d, x, y, w, h, fill=PANEL, outline=(52, 60, 84), width=2, radius=16):
    d.rounded_rectangle([x, y, x + w, y + h], radius=radius, fill=fill,
                        outline=outline, width=width)


def arrow(d, x1, y1, x2, y2, col=BLUE, w=4, size=12):
    d.line([(x1, y1), (x2, y2)], fill=col, width=w)
    ang = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - size * math.cos(ang - math.pi / 6),
          y2 - size * math.sin(ang - math.pi / 6))
    p2 = (x2 - size * math.cos(ang + math.pi / 6),
          y2 - size * math.sin(ang + math.pi / 6))
    d.polygon([p1, (x2, y2), p2], fill=col)


def browser(d, x, y, w, h, col=BLUE):
    panel(d, x, y, w, h, fill=PANEL2, outline=col, width=4)
    d.rounded_rectangle([x, y, x + w, y + 32], radius=14, fill=(18, 20, 28))
    d.rectangle([x, y + 20, x + w, y + 32], fill=(18, 20, 28))
    for i in range(3):
        d.ellipse([x + 16 + i * 20, y + 11, x + 27 + i * 20, y + 22],
                  fill=[RED, AMBER, GREEN][i])


def gear(d, cx, cy, r, col=VIOLET, teeth=8):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=4)
    for i in range(teeth):
        a = i * 2 * math.pi / teeth
        d.line([(cx + (r - 2) * math.cos(a), cy + (r - 2) * math.sin(a)),
                (cx + (r + 8) * math.cos(a), cy + (r + 8) * math.sin(a))],
               fill=col, width=4)
    d.ellipse([cx - r * 0.3, cy - r * 0.3, cx + r * 0.3, cy + r * 0.3],
              outline=col, width=4)


def globe(d, cx, cy, r, col=CYAN):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=3)
    d.ellipse([cx - r, cy - r * 0.45, cx + r, cy + r * 0.45], outline=col, width=2)
    d.line([(cx, cy - r), (cx, cy + r)], fill=col, width=2)


def shield(d, cx, cy, w, h, col=GREEN):
    pts = [(cx, cy - h / 2), (cx + w / 2, cy - h / 2 + 12),
           (cx + w / 2, cy + h / 6), (cx, cy + h / 2),
           (cx - w / 2, cy + h / 6), (cx - w / 2, cy - h / 2 + 12)]
    d.polygon(pts, outline=col, fill=PANEL2)
    d.line(pts + [pts[0]], fill=col, width=4)


def save(img, name):
    img.save(os.path.join(OUT, name), quality=92)


# P1 — browser window + three engine gears + globe
img, d = new()
panel(d, 60, 100, 1080, 470, PANEL)
browser(d, 120, 170, 560, 340, BLUE)
gear(d, 250, 370, 52, CYAN)
gear(d, 400, 370, 52, VIOLET)
gear(d, 550, 370, 52, GREEN)
globe(d, 880, 300, 120, CYAN)
d.line([(700, 340), (750, 340)], fill=GREY, width=3)
save(img, "part1.jpg")

# P2 — workstation with window and four session tiles
img, d = new()
panel(d, 60, 100, 1080, 470, PANEL)
browser(d, 90, 160, 470, 350, BLUE)
for i, cl in enumerate([AMBER, RED, CYAN, GREEN]):
    x = 120 + (i % 2) * 210
    y = 220 + (i // 2) * 130
    panel(d, x, y, 180, 100, fill=PANEL2, outline=cl, width=4)
    d.ellipse([x + 70, y + 30, x + 110, y + 70], outline=cl, width=4)
# desk silhouette
d.rectangle([620, 420, 1080, 440], fill=PANEL2, outline=GREY, width=3)
d.rectangle([700, 250, 1000, 420], fill=(18, 20, 28), outline=CYAN, width=4)
d.rectangle([740, 290, 960, 380], fill=PANEL2, outline=GREY, width=2)
save(img, "part2.jpg")

# P3 — parent box, children, one caged
img, d = new()
panel(d, 60, 100, 1080, 470, PANEL)
panel(d, 400, 140, 400, 90, fill=PANEL2, outline=BLUE, width=4)
for i, (x, cl) in enumerate([(140, RED), (470, VIOLET), (800, CYAN)]):
    panel(d, x, 300, 260, 110, fill=PANEL2, outline=cl, width=4)
    d.ellipse([x + 95, 330, x + 165, 380], outline=cl, width=4)
arrow(d, 520, 232, 270, 298, GREY, 3)
arrow(d, 600, 232, 600, 298, GREY, 3)
arrow(d, 690, 232, 930, 298, GREY, 3)
# cage on the first child
for k in range(4):
    d.line([(150 + k * 60, 300), (150 + k * 60, 410)], fill=AMBER, width=2)
d.line([(140, 300), (400, 300)], fill=AMBER, width=3)
d.line([(140, 410), (400, 410)], fill=AMBER, width=3)
save(img, "part3.jpg")

# P4 — five browser shapes, three linked by a common engine ring, two separate
img, d = new()
panel(d, 60, 100, 1080, 470, PANEL)
cols = [BLUE, BLUE, BLUE, VIOLET, VIOLET]
for i in range(5):
    x = 90 + i * 210
    browser(d, x, 180, 170, 130, cols[i])
    gear(d, x + 85, 260, 26, cols[i], 6)
for grp, col in [((90, 600), BLUE), ((720, 1100), VIOLET)]:
    x1, x2 = grp
    y = 332
    d.line([(x1, y), (x2, y)], fill=col, width=4)
    d.line([(x1, y - 12), (x1, y + 8)], fill=col, width=4)
    d.line([(x2, y - 12), (x2, y + 8)], fill=col, width=4)
save(img, "part4.jpg")

# P5 — pipeline of five shapes + element cells
img, d = new()
panel(d, 60, 100, 1080, 470, PANEL)
for i in range(5):
    x = 100 + i * 210
    cl = [GREY, CYAN, BLUE, VIOLET, AMBER][i]
    d.polygon([(x, 180), (x + 140, 220), (x, 260)], outline=cl, fill=PANEL2, width=3)
    if i:
        arrow(d, x - 45, 220, x - 10, 220, GREY, 3)
for i, cl in enumerate([GREEN, CYAN, AMBER]):
    x = 140 + i * 200
    panel(d, x, 340, 150, 100, fill=PANEL2, outline=cl, width=3)
    for k in range(2):
        d.rectangle([x + 20, 365 + k * 35, x + 60, 385 + k * 35], fill=cl)
save(img, "part5.jpg")

# P6 — array cells changing form, broken check ring
img, d = new()
panel(d, 60, 100, 1080, 470, PANEL)
for i in range(4):
    x = 130 + i * 230
    cl = GREEN if i < 2 else AMBER
    panel(d, x, 200, 170, 110, fill=PANEL2, outline=cl, width=4)
    if i < 2:
        for k in range(3):
            d.rectangle([x + 20 + k * 45, 240, x + 50 + k * 45, 270], fill=PANEL2, outline=cl, width=2)
    else:
        for k in range(3):
            d.ellipse([x + 30 + k * 45, 245, x + 50 + k * 45, 265], fill=cl)
# broken check ring over the transition
d.arc([560, 330, 700, 470], 200, 340, fill=RED, width=6)
d.line([(690, 400), (730, 440)], fill=RED, width=6)
save(img, "part6.jpg")

# P7 — two memory rows, raw numbers vs pointers, swap arrow
img, d = new()
panel(d, 60, 100, 1080, 470, PANEL)
for k in range(4):
    d.rectangle([120 + k * 120, 180, 220 + k * 120, 260], fill=PANEL2, outline=GREEN, width=4)
    d.rectangle([120 + k * 120, 380, 220 + k * 120, 460], fill=PANEL2, outline=AMBER, width=4)
    if k % 2:
        d.ellipse([150 + k * 120, 405, 190 + k * 120, 435], fill=AMBER)
    else:
        d.rectangle([150 + k * 120, 405, 190 + k * 120, 435], fill=GREEN)
arrow(d, 300, 280, 700, 370, RED, 6)
d.line([(700, 280), (300, 370)], fill=BLUE, width=4)
save(img, "part7.jpg")

# P8 — timeline with three markers and a widening gap
img, d = new()
panel(d, 60, 100, 1080, 470, PANEL)
d.line([(100, 300), (1100, 300)], fill=GREY, width=4)
marks = [(260, GREEN), (520, AMBER), (860, RED)]
for x, cl in marks:
    d.ellipse([x - 14, 286, x + 14, 314], fill=cl)
d.line([(520, 360), (860, 360)], fill=RED, width=5)
d.line([(520, 345), (520, 375)], fill=RED, width=4)
d.line([(860, 345), (860, 375)], fill=RED, width=4)
arrow(d, 520, 390, 860, 390, RED, 4)
for i in range(3):
    d.rectangle([980, 180 + i * 60, 1060, 220 + i * 60], fill=PANEL2, outline=GREY, width=2)
save(img, "part8.jpg")

# P9 — six links, barrier line, broken last link
img, d = new()
panel(d, 60, 100, 1080, 470, PANEL)
for i in range(6):
    x = 90 + i * 180
    cl = GREEN if i < 5 else RED
    panel(d, x, 220, 150, 100, fill=PANEL2, outline=cl, width=4)
    if i:
        arrow(d, x - 30, 270, x - 6, 270, GREY, 3)
d.line([(975, 170), (975, 430)], fill=AMBER, width=5)
save(img, "part9.jpg")

# P10 — ladder with five rungs and a shield
img, d = new()
panel(d, 60, 100, 1080, 470, PANEL)
for i in range(5):
    x = 120 + i * 40
    y = 480 - i * 75
    cl = [GREEN, GREEN, AMBER, BLUE, GREY][i]
    panel(d, x, y, 620 - i * 30, 55, fill=PANEL2, outline=cl, width=4)
shield(d, 930, 300, 200, 190, GREEN)
save(img, "part10.jpg")

print("done: 10 images ->", OUT)