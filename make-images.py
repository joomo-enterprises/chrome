#!/usr/bin/env python3
"""Generate 10 labeled hero JPGs + cover banner for the Chrome OwlMan disclosure."""
import os
import math
from PIL import Image, ImageDraw, ImageFont

OUT = "/mnt/d/k/internetworking/owlman/Chrome/images"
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
WHITE = (240, 242, 248)
GREY = (150, 158, 178)
DIM = (100, 108, 130)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
def F(size, bold=True):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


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


def panel(d, x, y, w, h, fill=PANEL, outline=(52, 60, 84), width=2, radius=14):
    d.rounded_rectangle([x, y, x + w, y + h], radius=radius, fill=fill,
                        outline=outline, width=width)


def header(d, title_text, sub_text, title_size=36, sub_size=18):
    f = F(title_size)
    lines = []
    for para in title_text.split("\n"):
        words, line = para.split(), ""
        for w_ in words:
            cand = (line + " " + w_).strip()
            if d.textlength(cand, font=f) <= 1080:
                line = cand
            else:
                lines.append(line)
                line = w_
        lines.append(line)
    y = 26
    for line in lines:
        d.text((60, y), line, font=f, fill=WHITE)
        y += title_size + 6
    if sub_text:
        d.text((60, y + 2), sub_text, font=F(sub_size, False), fill=GREY)
        y += sub_size + 10
    return y + 8


def foot(d, text):
    d.text((60, H - 40), text, font=F(15, False), fill=DIM)


def ctext(d, cx, y, text, size, color, bold=True):
    f = F(size, bold)
    tw = d.textlength(text, font=f)
    d.text((cx - tw / 2, y), text, font=f, fill=color)


def wrap(d, text, font, maxw):
    out, line = [], ""
    for w_ in text.split():
        cand = (line + " " + w_).strip()
        if d.textlength(cand, font=font) <= maxw:
            line = cand
        else:
            out.append(line)
            line = w_
    if line:
        out.append(line)
    return out


def arrow(d, x1, y1, x2, y2, col=BLUE, w=3, size=11):
    d.line([(x1, y1), (x2, y2)], fill=col, width=w)
    ang = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - size * math.cos(ang - math.pi / 6),
          y2 - size * math.sin(ang - math.pi / 6))
    p2 = (x2 - size * math.cos(ang + math.pi / 6),
          y2 - size * math.sin(ang + math.pi / 6))
    d.polygon([p1, (x2, y2), p2], fill=col)


def browser(d, x, y, w, h, col=BLUE, title_bar=True):
    panel(d, x, y, w, h, fill=PANEL2, outline=col, width=3)
    if title_bar:
        d.rounded_rectangle([x, y, x + w, y + 30], radius=12, fill=(18, 20, 28))
        d.rectangle([x, y + 18, x + w, y + 30], fill=(18, 20, 28))
        for i in range(3):
            d.ellipse([x + 14 + i * 18, y + 10, x + 24 + i * 18, y + 20],
                      fill=[RED, AMBER, GREEN][i])


def gear(d, cx, cy, r, col=VIOLET, teeth=8):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=3)
    for i in range(teeth):
        a = i * 2 * math.pi / teeth
        x1 = cx + (r - 2) * math.cos(a)
        y1 = cy + (r - 2) * math.sin(a)
        x2 = cx + (r + 7) * math.cos(a)
        y2 = cy + (r + 7) * math.sin(a)
        d.line([(x1, y1), (x2, y2)], fill=col, width=3)
    d.ellipse([cx - r * 0.32, cy - r * 0.32, cx + r * 0.32, cy + r * 0.32],
              outline=col, width=3)


def shield(d, cx, cy, w, h, col=GREEN):
    pts = [(cx, cy - h / 2), (cx + w / 2, cy - h / 2 + 10),
           (cx + w / 2, cy + h / 6), (cx, cy + h / 2),
           (cx - w / 2, cy + h / 6), (cx - w / 2, cy - h / 2 + 10)]
    d.polygon(pts, outline=col, fill=PANEL2)
    d.line(pts + [pts[0]], fill=col, width=3)


def box(d, x, y, w, h, label, col=BLUE, fill=PANEL2, size=18):
    panel(d, x, y, w, h, fill=fill, outline=col, width=3)
    lines = []
    for chunk in str(label).split("\n"):
        lines.extend(wrap(d, chunk, F(size), w - 24))
    total = len(lines) * (size + 4)
    ty = y + (h - total) / 2
    for line in lines:
        ctext(d, x + w / 2, ty, line, size, WHITE)
        ty += size + 4


def save(img, name):
    img.save(os.path.join(OUT, name), quality=90)


# ---------------------------------------------------------------- P1
img, d = new()
y0 = header(d, "The browser that runs the network", "68.79% of the market · ~3.5 billion users · 66.98% of desktop")
browser(d, 90, 150, 470, 330, BLUE)
for i, (nm, cl) in enumerate([("Blink", CYAN), ("V8", VIOLET), ("Sandbox", GREEN)]):
    gear(d, 190 + i * 130, 315, 38, cl)
    ctext(d, 190 + i * 130, 370, nm, 18, cl)
d.text((620, 165), "Market share", font=F(22), fill=WHITE)
for i, (name, pct, cl) in enumerate([("Chrome", 68.79, BLUE), ("Others", 31.21, GREY)]):
    bx, by, bw = 620, 210 + i * 95, int(4.6 * pct) + 10
    d.rectangle([bx, by, bx + 460, by + 26], fill=PANEL2, outline=(52, 60, 84))
    d.rectangle([bx, by, bx + bw, by + 26], fill=cl)
    d.text((bx, by + 38), f"{name} {pct:.2f}%", font=F(18, False), fill=GREY)
panel(d, 620, 415, 500, 95, PANEL)
lines = wrap(d, "One engine, one bug class, most of the internet at once.", F(20), 450)
ty = 435
for line in lines:
    d.text((645, ty), line, font=F(20), fill=AMBER)
    ty += 26
foot(d, "OwlMan · Chrome CVE-2026-85046 · part 1")
save(img, "part1-browser.jpg")

# ---------------------------------------------------------------- P2
img, d = new()
y0 = header(d, "Every admin's second window", "Authenticated sessions held in tabs — the estate behind one window")
browser(d, 70, 150, 560, 360, BLUE)
labels = [("Router", AMBER), ("Firewall", RED), ("Cloud console", CYAN), ("SSO", GREEN)]
for i, (lab, cl) in enumerate(labels):
    x = 110 + (i % 2) * 260
    yy = 200 + (i // 2) * 135
    box(d, x, yy, 220, 105, lab, col=cl, size=19)
d.text((690, 160), "The same machine also:", font=F(21), fill=WHITE)
for i, t in enumerate(["opens vendor docs", "follows chat links", "reads email", "runs no EDR?"]):
    yy = 205 + i * 62
    d.ellipse([700, yy + 4, 716, yy + 20], fill=RED if i == 3 else GREY)
    d.text((730, yy), t, font=F(19, False), fill=WHITE if i < 3 else RED)
panel(d, 690, 470, 440, 70, PANEL)
d.text((710, 488), "A jump host with a browser bar.", font=F(20), fill=AMBER)
foot(d, "OwlMan · Chrome CVE-2026-85046 · part 2")
save(img, "part2-workstation.jpg")

# ---------------------------------------------------------------- P3
img, d = new()
y0 = header(d, "The most privileged unprivileged process", "Renderer = untrusted code, native speed, session access")
box(d, 420, 140, 360, 80, "Browser process (policy, profile, network)", col=BLUE, size=17)
box(d, 120, 270, 260, 90, "Renderer\nsandbox", col=RED, size=18)
box(d, 470, 270, 260, 90, "GPU process", col=VIOLET, size=18)
box(d, 820, 270, 260, 90, "Network service", col=CYAN, size=18)
arrow(d, 600, 220, 250, 268, GREY, 3)
arrow(d, 600, 220, 600, 268, GREY, 3)
arrow(d, 600, 220, 950, 268, GREY, 3)
panel(d, 120, 400, 960, 130, PANEL)
d.text((150, 420), "Inside the renderer, without escaping:", font=F(20), fill=WHITE)
for i, t in enumerate(["run page JavaScript", "read session cookies", "same-origin requests", "read DOM tokens"]):
    d.text((150 + (i % 2) * 470, 458 + (i // 2) * 30), "• " + t, font=F(18, False), fill=GREY)
foot(d, "OwlMan · Chrome CVE-2026-85046 · part 3")
save(img, "part3-process.jpg")

# ---------------------------------------------------------------- P4
img, d = new()
y0 = header(d, "The price of being the default", "Same engine = same bug. Only Firefox and Safari are independent.")
cards = [("Chrome", "Blink + V8", BLUE), ("Edge", "Chromium + V8", BLUE),
         ("Brave", "Chromium + V8", BLUE), ("Firefox", "Gecko + SpiderMonkey", VIOLET),
         ("Safari", "WebKit + JSC", VIOLET)]
for i, (nm, eng, cl) in enumerate(cards):
    x = 60 + i * 216
    panel(d, x, 160, 200, 190, fill=PANEL2, outline=cl, width=3)
    ctext(d, x + 100, 190, nm, 24, WHITE)
    lines = wrap(d, eng, F(16, False), 180)
    ty = 235
    for line in lines:
        ctext(d, x + 100, ty, line, 16, GREY)
        ty += 21
    badge = "same bug" if cl == BLUE else "independent"
    ctext(d, x + 100, 310, badge, 17, RED if cl == BLUE else GREEN)
panel(d, 60, 390, 1080, 130, PANEL)
d.text((90, 412), "Chromium derivatives inherit the fix — on someone else's schedule.", font=F(21), fill=WHITE)
d.text((90, 450), "Firefox and Safari do not run V8; they are not exposed to this CVE.", font=F(19, False), fill=GREY)
d.text((90, 482), "A different logo is not a different engine.", font=F(19, False), fill=AMBER)
foot(d, "OwlMan · Chrome CVE-2026-85046 · part 4")
save(img, "part4-alternatives.jpg")

# ---------------------------------------------------------------- P5
img, d = new()
y0 = header(d, "Inside V8: the engine that bets on shapes", "Ignition → Maglev → Turbofan: speculation at every tier")
stages = ["Source", "Parser", "Ignition\nbytecode", "Maglev\nmid-tier", "Turbofan\ntop-tier"]
for i, s in enumerate(stages):
    x = 60 + i * 200
    box(d, x, 170, 170, 90, s, col=[GREY, CYAN, BLUE, VIOLET, AMBER][i], size=17)
    if i:
        arrow(d, x - 30, 215, x - 4, 215, GREY, 3)
panel(d, 60, 310, 500, 220, PANEL)
d.text((85, 330), "Element kinds", font=F(21), fill=WHITE)
kinds = [("PACKED_SMI", GREEN), ("PACKED_DOUBLE", CYAN), ("PACKED_ELEMENTS", AMBER)]
for i, (k, cl) in enumerate(kinds):
    yy = 370 + i * 45
    d.rectangle([85, yy, 125, yy + 26], fill=cl)
    d.text((140, yy), k, font=F(17, False), fill=GREY)
panel(d, 600, 310, 540, 220, PANEL)
d.text((625, 330), "The bet", font=F(21), fill=WHITE)
lines = wrap(d, "Code compiled for SMI reads raw integers. If the array becomes objects, "
                "those integers are now tagged pointers — a type confusion.",
             F(18, False), 490)
ty = 370
for line in lines:
    d.text((625, ty), line, font=F(18, False), fill=GREY)
    ty += 24
foot(d, "OwlMan · Chrome CVE-2026-85046 · part 5")
save(img, "part5-v8.jpg")

# ---------------------------------------------------------------- P6
img, d = new()
y0 = header(d, "The small failures first", "A map changes, a cache misses, a deopt does not happen")
panel(d, 60, 150, 1080, 120, PANEL)
steps = ["Map change", "Cache miss", "Deopt", "Callback mutates", "Missed re-check"]
for i, s in enumerate(steps):
    x = 80 + i * 210
    d.rounded_rectangle([x, 185, x + 180, 240], radius=10, fill=PANEL2,
                        outline=GREEN if i < 3 else RED, width=3)
    ctext(d, x + 90, 200, s, 16, WHITE)
    if i < 4:
        arrow(d, x + 182, 212, x + 206, 212, GREY, 3)
panel(d, 60, 300, 520, 230, PANEL)
d.text((85, 320), "Ordinary failure", font=F(20), fill=GREEN)
lines = wrap(d, "The engine notices the change, deoptimises, and takes the slow path. "
                "Performance lost, correctness kept.", F(18, False), 470)
ty = 360
for line in lines:
    d.text((85, ty), line, font=F(18, False), fill=GREY)
    ty += 24
panel(d, 620, 300, 520, 230, PANEL)
d.text((645, 320), "CVE failure", font=F(20), fill=RED)
lines = wrap(d, "The callback mutates the element kind and the optimised code keeps the "
                "entry assumption. No deopt fires. Two types become one.", F(18, False), 470)
ty = 360
for line in lines:
    d.text((645, ty), line, font=F(18, False), fill=GREY)
    ty += 24
foot(d, "OwlMan · Chrome CVE-2026-85046 · part 6")
save(img, "part6-jit.jpg")

# ---------------------------------------------------------------- P7
img, d = new()
y0 = header(d, "The first and most fundamental flaw: CVE-2026-85046", "CWE-843 · CVSS 8.8 · fixed 152.0.7977.82 · CISA KEV")
panel(d, 60, 150, 500, 250, PANEL)
d.text((85, 170), "SMI array (number)", font=F(20), fill=GREEN)
for i in range(4):
    d.rectangle([85 + i * 115, 210, 180 + i * 115, 270], fill=PANEL2, outline=GREEN, width=3)
    ctext(d, 132 + i * 115, 228, str(7 + i), 20, WHITE)
d.text((85, 290), "read as raw 64-bit integers", font=F(17, False), fill=GREY)
panel(d, 640, 150, 500, 250, PANEL)
d.text((665, 170), "Object array (pointer)", font=F(20), fill=AMBER)
for i in range(4):
    d.rectangle([665 + i * 115, 210, 760 + i * 115, 270], fill=PANEL2, outline=AMBER, width=3)
    d.ellipse([700 + i * 115, 225, 720 + i * 115, 255], fill=AMBER)
d.text((665, 290), "same bits, now a heap pointer", font=F(17, False), fill=GREY)
arrow(d, 420, 275, 630, 275, RED, 5)
ctext(d, 525, 292, "no re-check", 16, RED)
panel(d, 60, 425, 1080, 95, PANEL)
d.text((90, 445), "addrof + fakeobj → arbitrary read/write in the renderer → code execution inside the sandbox.",
       font=F(19), fill=WHITE)
d.text((90, 478), "UI:R · remote · crafted HTML page · no credentials required.", font=F(17, False), fill=GREY)
foot(d, "OwlMan · Chrome CVE-2026-85046 · part 7")
save(img, "part7-confusion.jpg")

# ---------------------------------------------------------------- P8
img, d = new()
y0 = header(d, "Patched, exploited, and still behind", "Fix shipped 2026-09-03 · KEV 2026-09-04 · deadline 2026-09-18")
d.line([(80, 300), (1120, 300)], fill=GREY, width=3)
marks = [("2026-09-03", "fix 152.0.7977.82", GREEN, 220),
         ("2026-09-04", "CISA KEV", AMBER, 480),
         ("2026-09-18", "KEV deadline", RED, 760)]
for date, lab, cl, x in marks:
    d.ellipse([x - 9, 291, x + 9, 309], fill=cl)
    ctext(d, x, 250, date, 18, cl)
    ctext(d, x, 325, lab, 16, GREY)
panel(d, 80, 380, 1040, 120, PANEL)
d.text((105, 400), "The only variable left: fleet lag", font=F(21), fill=WHITE)
d.text((105, 440), "Last endpoint updated − 2026-09-04 = exposure. 7 Chrome zero-days in 2026.",
       font=F(18, False), fill=GREY)
d.text((105, 472), "EPSS 1.16% at record time — early, not small.", font=F(17, False), fill=DIM)
foot(d, "OwlMan · Chrome CVE-2026-85046 · part 8")
save(img, "part8-versions.jpg")

# ---------------------------------------------------------------- P9
img, d = new()
y0 = header(d, "From a click to a shell", "Six steps; the sandbox line is between 5 and 6")
steps = ["link", "JS", "JIT", "confusion", "renderer\nexec", "sandbox escape"]
for i, s in enumerate(steps):
    x = 60 + i * 183
    cl = GREEN if i < 5 else RED
    box(d, x, 180, 160, 90, s, col=cl, size=16)
    if i:
        arrow(d, x - 23, 225, x - 2, 225, GREY, 3)
# sandbox line
d.line([(963, 160), (963, 420)], fill=AMBER, width=4)
ctext(d, 963, 430, "sandbox line", 17, AMBER)
panel(d, 60, 330, 800, 120, PANEL)
lines = wrap(d, "Steps 1-5 need no escape: cookies, DOM, same-origin requests. "
                "One admin workstation is a jump host.", F(18, False), 750)
ty = 355
for line in lines:
    d.text((85, ty), line, font=F(18, False), fill=GREY)
    ty += 25
foot(d, "OwlMan · Chrome CVE-2026-85046 · part 9")
save(img, "part9-chain.jpg")

# ---------------------------------------------------------------- P10
img, d = new()
y0 = header(d, "The way out: patch, isolate, stop browsing as root", "Update first; architecture last")
rungs = [("Update 152.0.7977.82+", GREEN), ("Force-update policy", GREEN),
         ("Chromium derivatives", AMBER), ("Privileged access workstation", BLUE),
         ("EDR backstop (detect only)", GREY)]
for i, (label, cl) in enumerate(rungs):
    x = 80 + i * 40
    y = 500 - i * 70
    panel(d, x, y, 700 - i * 40, 52, fill=PANEL2, outline=cl, width=3)
    d.text((x + 20, y + 14), label, font=F(19), fill=WHITE)
d.text((820, 170), "The rung that changes", font=F(21), fill=WHITE)
d.text((820, 202), "the shape of the risk:", font=F(21), fill=WHITE)
lines = wrap(d, "No open web on the machine that holds router credentials.",
             F(19, False), 300)
ty = 250
for line in lines:
    d.text((820, ty), line, font=F(19, False), fill=AMBER)
    ty += 26
shield(d, 970, 400, 160, 150, GREEN)
foot(d, "OwlMan · Chrome CVE-2026-85046 · part 10")
save(img, "part10-wayout.jpg")

# ---------------------------------------------------------------- cover
img, d = new()
header(d, "Chrome: The Browser That Runs the Network", "CVE-2026-85046 · V8 type confusion · 10-part OwlMan disclosure", 42, 20)
browser(d, 60, 200, 520, 340, BLUE)
gear(d, 190, 370, 44, CYAN)
gear(d, 320, 370, 44, VIOLET)
gear(d, 450, 370, 44, GREEN)
box(d, 640, 210, 480, 70, "CWE-843 · CVSS 8.8", col=RED, size=18)
box(d, 640, 300, 480, 70, "fixed 152.0.7977.82", col=GREEN, size=18)
box(d, 640, 390, 480, 70, "CISA KEV · deadline 2026-09-18", col=AMBER, size=17)
foot(d, "OwlMan disclosures · endpoints · owlman.info")
save(img, "cover-banner.jpg")

print("done: 11 images ->", OUT)