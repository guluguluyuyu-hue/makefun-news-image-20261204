#!/usr/bin/env python3
"""Draw the 'world news of Friday 4 December 2026 in one image' entry picture.

Flat, vector-style scenes + bold newspaper typography, rendered with PIL at 2x
and downscaled to 1024x1024 for clean edges. Fully offline and deterministic:
the same bytes come out of every run (no randomness, no timestamps in the PNG).

    python3 tools/make_image.py            # writes ../entry.png
"""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

S = 2  # supersampling factor
W = H = 1024

PAPER = (246, 241, 231)
INK = (20, 28, 46)
RED = (178, 34, 43)
CARD = (255, 253, 247)
CARD_LINE = (203, 192, 165)
GREY = (74, 78, 88)
WHITE = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/liberation"
SERIF_B = f"{FONT_DIR}/LiberationSerif-Bold.ttf"
SANS = f"{FONT_DIR}/LiberationSans-Regular.ttf"
SANS_B = f"{FONT_DIR}/LiberationSans-Bold.ttf"

_cache = {}
def font(path, size):
    key = (path, size * S)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(path, size * S)
    return _cache[key]

img = Image.new("RGB", (W * S, H * S), PAPER)
d = ImageDraw.Draw(img, "RGBA")

def rect(draw, box, **kw):
    draw.rectangle([v * S for v in box], **kw)

def ellipse(draw, box, **kw):
    draw.ellipse([v * S for v in box], **kw)

def poly(draw, pts, **kw):
    draw.polygon([(x * S, y * S) for x, y in pts], **kw)

def line(draw, pts, **kw):
    if "width" in kw:
        kw["width"] = kw["width"] * S
    draw.line([(x * S, y * S) for x, y in pts], **kw)

def text(draw, pos, s, fnt, fill=INK, anchor="la"):
    draw.text((pos[0] * S, pos[1] * S), s, font=fnt, fill=fill, anchor=anchor)

def textw(s, fnt):
    return d.textlength(s, font=fnt) / S

def wrap(s, fnt, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = f"{cur} {w_}".strip()
        if textw(t, fnt) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

# ---------------------------------------------------------------- scenes
# Each scene draws on its own draw object inside a band (0, 0, w, h=70).

def scene_ukraine(d, w, h):
    rect(d, (0, 0, w, h), fill=(24, 30, 54))
    for bx, bw, bh in [(0, 60, 28), (66, 44, 38), (118, 70, 22), (300, 52, 34), (360, 64, 24), (430, 46, 32)]:
        rect(d, (bx, h - bh, bx + bw, h), fill=(10, 13, 26))
    rect(d, (196, h - 44, 292, h), fill=(13, 17, 34))
    for r in range(3):
        for c in range(5):
            rect(d, (204 + c * 17, h - 38 + r * 12, 213 + c * 17, h - 32 + r * 12), fill=(255, 196, 84))
    cx, cy = 244, 14
    pts = []
    for i in range(16):
        ang = math.pi * i / 8
        rad = 16 if i % 2 == 0 else 7
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    poly(d, pts, fill=(255, 122, 40))
    ellipse(d, (cx - 5, cy - 5, cx + 5, cy + 5), fill=(255, 214, 120))
    for dx, dy, r in [(16, -5, 6), (28, -8, 9), (42, -10, 12)]:
        ellipse(d, (cx + dx - r, cy + dy - r, cx + dx + r, cy + dy + r), fill=(120, 124, 140, 190))

def scene_hormuz(d, w, h):
    rect(d, (0, 0, w, 26), fill=(168, 205, 224))
    rect(d, (0, 26, w, h), fill=(23, 96, 128))
    poly(d, [(0, 0), (120, 0), (62, 36), (0, 40)], fill=(196, 164, 110))
    poly(d, [(w, 0), (w - 120, 0), (w - 62, 36), (w, 40)], fill=(196, 164, 110))
    tx, ty = w / 2, 36
    poly(d, [(tx - 88, ty), (tx + 88, ty), (tx + 70, ty + 13), (tx - 70, ty + 13)], fill=(22, 24, 30))
    rect(d, (tx - 62, ty - 9, tx + 40, ty), fill=(38, 42, 52))
    rect(d, (tx + 46, ty - 16, tx + 62, ty), fill=(38, 42, 52))
    for i in range(5):
        rect(d, (tx - 56 + i * 20, ty - 7, tx - 44 + i * 20, ty - 3), fill=(214, 84, 60))
    for mx, my in [(108, 54), (w - 108, 56), (w / 2 + 122, 58)]:
        for a in range(8):
            ang = math.pi * a / 4
            line(d, [(mx, my), (mx + 8 * math.cos(ang), my + 8 * math.sin(ang))], fill=(12, 14, 18), width=2)
        ellipse(d, (mx - 5, my - 5, mx + 5, my + 5), fill=(12, 14, 18))
    poly(d, [(tx + 52, ty - 26), (tx + 59, ty - 14), (tx + 67, ty - 26), (tx + 63, ty - 9), (tx + 56, ty - 9)], fill=(255, 122, 40))

def scene_nvidia(d, w, h):
    rect(d, (0, 0, w, h), fill=(16, 34, 30))
    cx, cy = 96, h / 2
    for i in range(-2, 3):
        line(d, [(cx - 42, cy + i * 12), (cx - 56, cy + i * 12)], fill=(212, 175, 55), width=4)
        line(d, [(cx + 42, cy + i * 12), (cx + 56, cy + i * 12)], fill=(212, 175, 55), width=4)
        line(d, [(cx + i * 12, cy - 28), (cx + i * 12, cy - 40)], fill=(212, 175, 55), width=4)
        line(d, [(cx + i * 12, cy + 28), (cx + i * 12, cy + 40)], fill=(212, 175, 55), width=4)
    rect(d, (cx - 42, cy - 28, cx + 42, cy + 28), fill=(118, 185, 0))
    rect(d, (cx - 28, cy - 17, cx + 28, cy + 17), fill=(10, 40, 24))
    text(d, (cx, cy), "AI", font(SANS_B, 24), fill=WHITE, anchor="mm")
    bx, by = w - 168, h
    rect(d, (bx, by - 24, bx + 128, by), fill=(226, 228, 232))
    for i in range(5):
        rect(d, (bx + 10 + i * 24, by - 22, bx + 17 + i * 24, by - 4), fill=(120, 128, 142))
    poly(d, [(bx + 4, by - 24), (bx + 124, by - 24), (bx + 64, by - 46)], fill=(240, 241, 244))
    ellipse(d, (bx + 56, by - 58, bx + 72, by - 44), fill=(240, 241, 244))
    line(d, [(bx + 64, by - 58), (bx + 64, by - 64)], fill=(240, 241, 244), width=3)
    text(d, (216, 10), "?", font(SERIF_B, 38), fill=(255, 205, 66), anchor="ma")
    text(d, (254, 22), "?", font(SERIF_B, 28), fill=(255, 205, 66), anchor="ma")

def scene_elnino(d, w, h):
    for i in range(h):
        t = i / h
        rect(d, (0, i, w, i + 1), fill=(255, int(168 - 74 * t), int(64 - 30 * t)))
    ellipse(d, (52, 8, 116, 64), fill=(255, 232, 120))
    ellipse(d, (63, 19, 105, 53), fill=(255, 244, 170))
    gx, gy, gr = 258, 36, 27
    ellipse(d, (gx - gr, gy - gr, gx + gr, gy + gr), fill=(52, 110, 168))
    ellipse(d, (gx - 4, gy - 14, gx + 24, gy + 12), fill=(230, 60, 40))
    poly(d, [(gx - 22, gy - 10), (gx - 7, gy - 17), (gx - 3, gy - 3), (gx - 18, gy + 2)], fill=(84, 150, 92))
    poly(d, [(gx - 16, gy + 10), (gx - 3, gy + 7), (gx - 1, gy + 19), (gx - 14, gy + 21)], fill=(84, 150, 92))
    tx = w - 72
    rect(d, (tx, 5, tx + 11, 42), fill=WHITE)
    rect(d, (tx + 2, 12, tx + 9, 42), fill=(214, 40, 32))
    ellipse(d, (tx - 5, 36, tx + 16, 57), fill=(214, 40, 32))
    for k, wx in enumerate([162, 188, 356, 384]):
        pts = [(wx + 5 * math.sin((yy / 8) + k), 54 - yy) for yy in range(0, 30, 3)]
        line(d, pts, fill=WHITE, width=3)

def scene_papua(d, w, h):
    rect(d, (0, 0, w, h), fill=(196, 226, 188))
    ellipse(d, (w - 104, 5, w - 62, 41), fill=(255, 214, 90))
    poly(d, [(0, h), (130, 14), (250, h)], fill=(74, 128, 74))
    poly(d, [(130, h), (300, 5), (w, h)], fill=(52, 104, 58))
    poly(d, [(272, 21), (300, 5), (328, 21), (313, 21), (300, 12), (287, 21)], fill=WHITE)
    for hx, hy in [(66, 44), (116, 50), (330, 48)]:
        rect(d, (hx, hy, hx + 25, hy + 13), fill=(122, 84, 50))
        poly(d, [(hx - 4, hy), (hx + 29, hy), (hx + 12, hy - 10)], fill=(84, 56, 32))
    for dx, dy in [(196, 52), (213, 56), (230, 52), (204, 60), (221, 60), (246, 56), (258, 52)]:
        ellipse(d, (dx - 4, dy - 4, dx + 4, dy + 4), fill=(30, 34, 40))

def scene_sarov(d, w, h):
    rect(d, (0, 0, w, h), fill=(148, 164, 182))
    rect(d, (0, h - 10, w, h), fill=(96, 108, 122))
    tx = 84
    poly(d, [(tx, 12), (tx + 50, 12), (tx + 41, h - 10), (tx + 9, h - 10)], fill=(208, 214, 220))
    ellipse(d, (tx - 2, 6, tx + 52, 17), fill=(228, 233, 238))
    cx, cy = tx + 25, 36
    for k in range(3):
        pts = [(cx, cy)] + [(cx + 10 * math.cos(math.radians(-90 + k * 120 + t)),
                             cy + 10 * math.sin(math.radians(-90 + k * 120 + t))) for t in range(-28, 29, 8)]
        poly(d, pts, fill=(30, 32, 36))
    ellipse(d, (cx - 3, cy - 3, cx + 3, cy + 3), fill=(30, 32, 36))
    rect(d, (188, 28, 326, h - 10), fill=(120, 132, 148))
    for c in range(5):
        rect(d, (198 + c * 25, 36, 211 + c * 25, 43), fill=(240, 220, 150))
    poly(d, [(352, h - 10), (361, 28), (372, 44), (378, h - 10)], fill=(255, 122, 40))
    poly(d, [(358, h - 10), (363, 42), (370, h - 10)], fill=(255, 196, 84))
    for dx, dy, r in [(388, 22, 7), (403, 15, 10), (421, 10, 13)]:
        ellipse(d, (dx - r, dy - r, dx + r, dy + r), fill=(70, 78, 92, 200))

def scene_venezuela(d, w, h):
    rect(d, (0, 0, w, h), fill=(120, 182, 226))
    for i, col in enumerate([(250, 201, 30), (38, 84, 160), (206, 44, 52)]):
        rect(d, (0, h - 11 - i * 7, w, h - 4 - i * 7), fill=col)
    px, py = 148, 26
    poly(d, [(px, py), (px + 90, py + 9), (px + 94, py + 16), (px + 8, py + 11)], fill=(245, 247, 250))
    poly(d, [(px + 30, py + 9), (px + 50, py - 8), (px + 62, py - 7), (px + 50, py + 10)], fill=(220, 226, 234))
    poly(d, [(px + 2, py + 1), (px - 12, py - 8), (px - 4, py + 11)], fill=(206, 44, 52))
    for i in range(6):
        ellipse(d, (px + 22 + i * 11, py + 5, px + 27 + i * 11, py + 9), fill=(70, 110, 160))
    for dx, dy in [(318, 44), (336, 48), (354, 44), (372, 48), (390, 44), (408, 48), (345, 53), (363, 53), (381, 53)]:
        ellipse(d, (dx - 4, dy - 8, dx + 4, dy), fill=(24, 30, 44))
        rect(d, (dx - 4, dy, dx + 4, dy + 7), fill=(24, 30, 44))

def scene_kim(d, w, h):
    rect(d, (0, 0, w, h), fill=(122, 26, 34))
    for fx in (58, 112):
        line(d, [(fx, 6), (fx, 34)], fill=(230, 230, 230), width=3)
        poly(d, [(fx, 6), (fx + 32, 11), (fx, 20)], fill=(216, 40, 48))
        ellipse(d, (fx + 9, 9, fx + 18, 16), fill=WHITE)
    for sx, sy in [(326, 13), (356, 8), (390, 15), (420, 10)]:
        ellipse(d, (sx - 3, sy - 3, sx + 3, sy + 3), fill=(250, 201, 30))
    ty = h - 24
    rect(d, (40, ty, w - 40, ty + 15), fill=(18, 20, 26))
    rect(d, (40, ty - 7, 82, ty), fill=(18, 20, 26))
    poly(d, [(w - 40, ty), (w - 17, ty + 5), (w - 40, ty + 15)], fill=(18, 20, 26))
    for i in range(9):
        rect(d, (94 + i * 36, ty + 3, 110 + i * 36, ty + 8), fill=(250, 201, 30))
    for i in range(6):
        ellipse(d, (68 + i * 62, ty + 13, 80 + i * 62, ty + 23), fill=(8, 9, 12))
    rect(d, (0, h - 3, w, h), fill=(60, 14, 18))

SCENES = [scene_ukraine, scene_hormuz, scene_nvidia, scene_elnino,
          scene_papua, scene_sarov, scene_venezuela, scene_kim]

STORIES = [
    ("UKRAINE · WAR", "Russia strikes a mall and sites across Ukraine",
     "Five civilians killed in the day's attacks, Ukrainian officials say."),
    ("STRAIT OF HORMUZ · MIDEAST", "Iran says 3 tankers struck mines in Hormuz",
     "Tehran's Revolutionary Guard says the tankers caught fire in the vital shipping strait."),
    ("UNITED STATES · TECH", "Nvidia chief grilled by senators over China",
     "Jensen Huang admits he believes PCs with Nvidia AI chips were smuggled into China."),
    ("CLIMATE · GLOBAL", "Strongest El Niño on record to last into 2027",
     "WMO: near-100% chance it persists to March 2027, driving heat, floods and drought."),
    ("INDONESIA · ASIA-PACIFIC", "Papua unrest death toll rises to 62",
     "Deaths climb in unrest after the independence anniversary in Indonesia's Papua region."),
    ("RUSSIA · NUCLEAR CENTRE", "Fire at Russian nuclear centre kills five",
     "Blast and fire at the Sarov research centre; officials say radiation levels are normal."),
    ("VENEZUELA · AMERICAS", "González returns home from exile in Spain",
     "Venezuela's election winner lands in Caracas to crowds after more than two years away."),
    ("NORTH KOREA · CHINA", "Kim Jong Un wraps up landmark China visit",
     "First North Korean state visit to China since 1982 ends; Xi pledges closer ties."),
]

# ---------------------------------------------------------------- header
rect(d, (26, 24, W - 26, H - 24), outline=INK, width=2)
rect(d, (40, 36, W - 40, 64), fill=RED)
text(d, (W / 2, 50), "W O R L D   N E W S   ·   O N E   D A Y   ·   O N E   P I C T U R E",
     font(SANS_B, 20), fill=WHITE, anchor="mm")
text(d, (W / 2, 102), "THE WORLD IN A DAY", font(SERIF_B, 58), fill=INK, anchor="mm")
line(d, [(64, 144), (296, 144)], fill=RED, width=3)
line(d, [(W - 296, 144), (W - 64, 144)], fill=RED, width=3)
text(d, (W / 2, 144), "FRIDAY · 4 DECEMBER 2026", font(SANS_B, 31), fill=RED, anchor="mm")

# ---------------------------------------------------------------- panels
MX, GAP, TOP = 40, 14, 160
PW = (W - 2 * MX - GAP) // 2          # 465
PH, RGAP, SCENE_H = 188, 10, 64
for i, (tag, head, cap) in enumerate(STORIES):
    col, row = i % 2, i // 2
    px, py = MX + col * (PW + GAP), TOP + row * (PH + RGAP)
    rect(d, (px, py, px + PW, py + PH), fill=CARD, outline=CARD_LINE, width=2)
    band = Image.new("RGB", (PW * S, SCENE_H * S), PAPER)
    bd = ImageDraw.Draw(band, "RGBA")
    SCENES[i](bd, PW, SCENE_H)
    img.paste(band, (px * S, py * S))
    line(d, [(px, py + SCENE_H), (px + PW, py + SCENE_H)], fill=CARD_LINE, width=2)
    tx = px + 14
    text(d, (tx, py + SCENE_H + 6), tag, font(SANS_B, 15), fill=RED)
    yy = py + SCENE_H + 26
    for ln in wrap(head, font(SANS_B, 24), PW - 28):
        text(d, (tx, yy), ln, font(SANS_B, 24), fill=INK)
        yy += 27
    for ln in wrap(cap, font(SANS, 17), PW - 28):
        text(d, (tx, yy + 3), ln, font(SANS, 17), fill=GREY)
        yy += 20

# ---------------------------------------------------------------- footer line
text(d, (W / 2, 950),
     "ALSO IN THE DAY'S NEWS — Canada: PM Carney unveils a new emissions plan",
     font(SANS_B, 16), fill=INK, anchor="ma")
text(d, (W / 2, 974),
     "Philippines: VP Duterte testifies in her impeachment trial   ·   Sources: Associated Press · Reuters · WMO · UN News",
     font(SANS, 14), fill=GREY, anchor="ma")

img = img.resize((W, H), Image.LANCZOS)
out = Path(__file__).resolve().parent.parent / "entry.png"
img.save(out, format="PNG", optimize=True)
print(f"wrote {out} ({out.stat().st_size} bytes, {img.size[0]}x{img.size[1]})")
