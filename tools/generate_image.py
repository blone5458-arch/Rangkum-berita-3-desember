#!/usr/bin/env python3
"""Generate assets/entry.png — editorial front-page summing up 3 Dec 2026 world news.
Run locally (needs Pillow). The submitted program main.py does NOT need Pillow:
it only copies this pre-rendered asset, so it runs anywhere with stdlib only.
All headlines are grounded in news reports published on 3 Dec 2026 (see README.md).
"""
from PIL import Image, ImageDraw, ImageFont
import os, textwrap

W = H = 1024
BG = (247, 243, 232)
INK = (18, 18, 18)
RED = (178, 34, 34)
WHITE = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

BOLD = "DejaVuSans-Bold.ttf"
REG = "DejaVuSans.ttf"

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def wrap(text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def text_block(x, y, text, fnt, fill, max_w, leading):
    for line in wrap(text, fnt, max_w):
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y

# ---- Header ----
d.rectangle([0, 0, W, 168], fill=INK)
d.text((36, 22), "THE WORLD TODAY", font=font(BOLD, 62), fill=WHITE)
d.text((36, 98), "THURSDAY  •  3 DECEMBER 2026", font=font(BOLD, 34), fill=(255, 205, 60))
d.rectangle([0, 168, W, 178], fill=RED)
d.text((36, 186), "ONE DAY OF WORLD NEWS — IN ONE IMAGE", font=font(BOLD, 25), fill=RED)

# ---- Panels ----
panels = [
    ("WAR IN UKRAINE", (178, 34, 34), "Russian Strikes Kill 25 Across Ukraine",
     "Missiles and drones hit Kyiv and Kharkiv. The German embassy in Kyiv was damaged — Berlin summoned Russia's ambassador."),
    ("STRAIT OF HORMUZ", (0, 90, 140), "Tanker Explodes After Hitting a Sea Mine",
     "A tanker leaving the Strait of Hormuz under U.S. escort exploded and caught fire, Iran's Revolutionary Guards said."),
    ("NEPAL DISASTER", (0, 120, 90), "Flood Death Toll Jumps to 5,366",
     "Nearly 4,000 people missing since the August floods were declared dead, nearly doubling Nepal's toll."),
    ("WASHINGTON", (90, 60, 160), "Epstein Files Bill Clears Congress",
     "House voted 419-4 and the Senate passed it unanimously. The transparency act now goes to President Trump."),
    ("AI & CHIPS", (200, 120, 0), "Nvidia Chief Grilled Over China Chips",
     "CEO Jensen Huang testified publicly to the Senate Banking Committee as lawmakers probed AI chips reaching China."),
    ("MIDDLE EAST", (160, 60, 20), "Missile Debris Hits Riyadh Tower",
     "Debris from an intercepted Houthi missile hit an office tower in Riyadh, injuring 4. Israel's coalition race also tightened."),
]

x0, y0 = 32, 228
pw, ph, gap = 472, 218, 16
for i, (label, color, head, body) in enumerate(panels):
    col, row = i % 2, i // 2
    x, y = x0 + col * (pw + gap), y0 + row * (ph + gap)
    d.rounded_rectangle([x, y, x + pw, y + ph], radius=14, fill=WHITE, outline=(200, 195, 180), width=2)
    d.rounded_rectangle([x, y, x + pw, y + 52], radius=14, fill=color)
    d.rectangle([x, y + 26, x + pw, y + 52], fill=color)
    d.text((x + 16, y + 12), label, font=font(BOLD, 24), fill=WHITE)
    d.text((x + pw - 52, y + 8), str(i + 1), font=font(BOLD, 30), fill=WHITE)
    yy = text_block(x + 16, y + 64, head, font(BOLD, 27), INK, pw - 32, 32)
    text_block(x + 16, yy + 4, body, font(REG, 19), (55, 55, 55), pw - 32, 24)

# ---- Bottom ticker ----
ty = 228 + 3 * ph + 2 * gap + 14  # 928
d.rectangle([0, ty, W, H], fill=INK)
ticker = ("ALSO TODAY:  Ukraine strikes an oil refinery 1,000 km inside Russia in Tatarstan  •  "
          "100+ feared dead as a migrant boat sinks off Mauritania  •  "
          "Denmark & France sign a nuclear-deterrence pact  •  Nobel Peace Prize chair ousted in Norway")
text_block(36, ty + 14, ticker, font(BOLD, 20), (255, 225, 120), W - 72, 26)

out = os.path.join(os.path.dirname(__file__), "..", "assets", "entry.png")
os.makedirs(os.path.dirname(out), exist_ok=True)
img.save(out, format="PNG", optimize=True)
print("saved", os.path.abspath(out), os.path.getsize(out), "bytes", img.size)
