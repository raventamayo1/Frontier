"""
FRONTIER logo: concept directions for comparison (LS-D19, LS-D33, LS-D40 to LS-D44).

Every concept keeps the decided fundamentals:
  - classical serif Roman capitals (LS-D40);
  - a simplified compass star with a shortened vertical needle and thin horizontal lines (LS-D41);
  - a softer, warmer brushed silver: warm highlights from the left, cool blue-grey shadows,
    and a soft dark shadow for readability (LS-D42, LS-D33);
  - placement: centred near the top, lettering about 38% of the screen width, everything
    inside the middle 75% (LS-D43).
They differ in direction: layout of the emblem, typeface, spacing and character.

Each concept is placed on a live Studio capture of the loading screen (logo hidden) at the planned
size and position. Fonts: Accanthis ADF, Balthazar and Merriweather ship with Roblox under open
licences; Felix Titling is a Windows (Monotype) font used here only to show an inscription look.
Run: python -I logo_concepts.py          the five first concepts
     python -I logo_concepts.py crest    the Crest variations
     python -I logo_concepts.py classic  refinements of Crest A Classic
     python -I logo_concepts.py final    the upload image of the chosen logo (A3 Fine detail)
(needs Pillow and numpy)
"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(sys.argv[0]))
OUT = os.path.join(HERE, "Concepts")
ROBLOX_FONTS = "C:/Users/raven/AppData/Local/Roblox/Versions/version-0a30a5217602482e/content/fonts/"
WIN_FONTS = "C:/Windows/Fonts/"

SCREEN = (1920, 1080)
SS = 2                                  # drawn at 2x, then reduced
CANVAS = (SCREEN[0] * SS, 460 * SS)     # the top part of the screen
LETTER_WIDTH = 0.38                     # LS-D43: lettering 35-40% of the screen width
LETTER_CENTRE_Y = 0.2                   # centre of the capitals, share of the screen height
SAFE = (0.125, 0.875)                   # LS-D43: inside the middle 75%

SILVER = [(0.0, (246, 241, 230)), (0.42, (222, 224, 228)), (0.55, (170, 180, 195)), (0.8, (150, 162, 180)), (1.0, (200, 206, 216))]
WARM = np.array((243, 226, 196), np.float32)   # morning light from the left
SHADOW = (20, 26, 40)

CONCEPTS = {
    "1 Crest": dict(
        font=ROBLOX_FONTS + "AccanthisADFStd-Regular.otf", tracking=0.06, big_ends=1.22,
        note="Closest to the concept: larger F and R, the compass star with its ring behind the middle, a line at the letter tops with diamond tips, a needle down through the word"),
    "2 Inscription": dict(
        font=WIN_FONTS + "FELIXTI.TTF", tracking=0.16, big_ends=1.0,
        note="Monumental and quiet: wide, even carved capitals; a small star above with fine rules; a short needle below"),
    "3 Horizon": dict(
        font=ROBLOX_FONTS + "Balthazar-Regular.ttf", tracking=0.08, big_ends=1.0,
        note="The word stands on a horizon line; the compass star sits on the line below the word, its needle pointing down"),
    "4 Compass Seal": dict(
        font=ROBLOX_FONTS + "Merriweather-Regular.ttf", tracking=0.05, big_ends=1.0,
        note="Emblem-forward: a large, faint compass rose behind the whole word; sturdier letters for phones"),
    "5 Celestial": dict(
        font=ROBLOX_FONTS + "AccanthisADFStd-Regular.otf", tracking=0.1, big_ends=1.0,
        note="Echoes the Radiant rune in silver: a burst star above, side lines with sparkles and star dots flanking the word"),
}


# ---------------------------------------------------------------------------
# Lettering
# ---------------------------------------------------------------------------
def lettering(spec, target_width):
    """FRONTIER as a mask, scaled so the whole word is target_width wide. Returns mask and cap box."""
    def build(size):
        font = ImageFont.truetype(spec["font"], size)
        big = ImageFont.truetype(spec["font"], int(size * spec["big_ends"]))
        word = "FRONTIER"
        glyphs = []
        for i, ch in enumerate(word):
            f = big if (i in (0, len(word) - 1) and spec["big_ends"] != 1.0) else font
            glyphs.append((ch, f))
        cap = font.getbbox("H")
        cap_h = cap[3] - cap[1]
        x, positions = 0.0, []
        for i, (ch, f) in enumerate(glyphs):
            b = f.getbbox(ch)
            positions.append((x - b[0], ch, f))
            x += (b[2] - b[0]) + (spec["tracking"] * size if i < len(glyphs) - 1 else 0)
        return positions, x, cap_h, font

    positions, width, cap_h, font = build(200)
    size = int(200 * target_width / width)
    positions, width, cap_h, font = build(size)
    ascent = font.getbbox("H")[1]
    pad = int(cap_h * 0.8)
    mask = Image.new("L", (int(width) + 2 * pad, int(cap_h * 1.6) + 2 * pad), 0)
    d = ImageDraw.Draw(mask)
    baseline = pad + cap_h * 1.3            # room above for bigger end letters
    for x, ch, f in positions:
        top = f.getbbox("H")[1]
        d.text((pad + x, baseline - cap_h * (f.size / font.size) - top), ch, font=f, fill=255)
    return mask, dict(left=pad, right=pad + width, cap_top=baseline - cap_h, baseline=baseline, cap_h=cap_h)


# ---------------------------------------------------------------------------
# Shapes (canvas pixels)
# ---------------------------------------------------------------------------
def taper(x0, y0, x1, y1, t0, t1=0.0):
    dx, dy = x1 - x0, y1 - y0
    n = (dx * dx + dy * dy) ** 0.5
    nx, ny = -dy / n, dx / n
    return [(x0 + nx * t0 / 2, y0 + ny * t0 / 2), (x1 + nx * t1 / 2, y1 + ny * t1 / 2),
            (x1 - nx * t1 / 2, y1 - ny * t1 / 2), (x0 - nx * t0 / 2, y0 - ny * t0 / 2)]


def star(cx, cy, up, side, waist, down=None, rot=0.0):
    """Four-pointed star; up/side/down are point lengths (down defaults to up)."""
    down = up if down is None else down
    pts = []
    for i in range(8):
        ang = np.pi / 2 + rot - i * np.pi / 4
        if i % 2:
            r = waist
        else:
            r = (up, side, down, side)[i // 2]
        pts.append((cx + r * np.cos(ang), cy - r * np.sin(ang)))
    return pts


def diamond(cx, cy, rx, ry):
    return [(cx, cy - ry), (cx + rx, cy), (cx, cy + ry), (cx - rx, cy)]


def ring(draw, cx, cy, r, width, fill=255):
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), outline=fill, width=max(1, int(width)))


# ---------------------------------------------------------------------------
# Each concept's emblem (behind the lettering). L = cap height, (cx, top, base) from the lettering.
# ---------------------------------------------------------------------------
def emblem(name, d, cx, top, base, half, L):
    t = max(4, L * 0.06)                       # line weight
    if name == "1 Crest":
        sy = top - L * 0.12
        d.polygon(star(cx, sy, L * 0.85, L * 0.55, L * 0.09, down=L * 0.4), fill=255)
        for a in (np.pi / 4, 3 * np.pi / 4, 5 * np.pi / 4, 7 * np.pi / 4):
            d.polygon(taper(cx, sy, cx + np.cos(a) * L * 0.5, sy - np.sin(a) * L * 0.5, t * 1.2), fill=200)
        ring(d, cx, sy, L * 0.42, t * 0.9, 220)
        for s in (1, -1):
            d.polygon(taper(cx + s * L * 0.5, sy, cx + s * (half + L * 0.55), sy, t * 1.1), fill=255)
            d.polygon(diamond(cx + s * (half + L * 0.2), sy, L * 0.07, L * 0.045), fill=255)
        d.polygon(taper(cx, sy, cx, base + L * 0.75, t * 1.6), fill=230)          # needle, shortened
    elif name == "2 Inscription":
        sy = top - L * 0.55
        d.polygon(star(cx, sy, L * 0.32, L * 0.24, L * 0.05), fill=255)
        for s in (1, -1):
            d.polygon(taper(cx + s * L * 0.3, sy, cx + s * half * 0.72, sy, t * 0.8), fill=255)
            d.ellipse((cx + s * half * 0.75 - t, sy - t, cx + s * half * 0.75 + t, sy + t), fill=255)
        d.polygon(taper(cx, base + L * 0.3, cx, base + L * 1.0, t * 1.5), fill=255)
        d.polygon(diamond(cx, base + L * 0.24, L * 0.05, L * 0.05), fill=255)
    elif name == "3 Horizon":
        hy = base + L * 0.34
        for s in (1, -1):
            d.polygon(taper(cx + s * L * 0.3, hy, cx + s * (half + L * 0.7), hy, t * 1.2), fill=255)
            d.polygon(diamond(cx + s * half * 0.55, hy, L * 0.06, L * 0.06), fill=255)
        d.polygon(star(cx, hy, L * 0.42, L * 0.48, L * 0.08, down=L * 1.0), fill=255)
        ring(d, cx, hy, L * 0.26, t * 0.8, 210)
    elif name == "4 Compass Seal":
        cy = (top + base) / 2
        ring(d, cx, cy, L * 1.12, t * 1.0, 150)
        ring(d, cx, cy, L * 0.95, t * 0.6, 110)
        d.polygon(star(cx, cy, L * 1.55, L * 1.35, L * 0.14, down=L * 1.25), fill=120)
        d.polygon(star(cx, cy, L * 0.8, L * 0.8, L * 0.1, rot=np.pi / 4), fill=90)
        for s in (1, -1):
            d.polygon(taper(cx + s * L * 1.2, cy, cx + s * (half + L * 0.6), cy, t), fill=170)
    elif name == "5 Celestial":
        sy = top - L * 0.62
        d.polygon(star(cx, sy, L * 0.5, L * 0.36, L * 0.06, down=L * 0.3), fill=255)
        d.polygon(star(cx, sy, L * 0.22, L * 0.22, L * 0.04, rot=np.pi / 4), fill=255)
        my = (top + base) / 2
        for s in (1, -1):
            x0, x1 = cx + s * (half + L * 0.25), cx + s * (half + L * 1.45)
            d.polygon(taper(x0, my, x1, my, t * 1.3, t * 0.5), fill=255)
            d.polygon(star(x1 + s * L * 0.12, my, L * 0.2, L * 0.2, L * 0.04), fill=255)
            for fx, fy, r in ((0.55, -0.2, 0.04), (0.95, 0.18, 0.032), (1.3, -0.17, 0.028)):
                x = cx + s * (half + L * fx)
                d.ellipse((x - L * r, my + L * fy - L * r, x + L * r, my + L * fy + L * r), fill=255)
        d.polygon(taper(cx, base + L * 0.3, cx, base + L * 0.95, t * 1.4), fill=230)



# ---------------------------------------------------------------------------
# Crest variations (the user chose concept 1 Crest, 2026-12-12).
# Kept in all: serif capitals, larger F and R, compass star with a ring behind the middle,
# a horizontal line and a vertical needle, warm brushed silver.
# ---------------------------------------------------------------------------
ACCANTHIS = ROBLOX_FONTS + "AccanthisADFStd-Regular.otf"
CREST = {
    "A Classic": dict(
        font=ACCANTHIS, tracking=0.06, big_ends=1.22,
        crest=dict(line_y=-0.12, star=(0.85, 0.55, 0.09, 0.4), diag=0.5, diag_style="ray",
                   rings=((0.42, 0.9, 220),), ticks=0, ring_dots=False,
                   line=dict(reach=0.55, weight=1.1, end="diamond", gap=False, double=0, beads=()),
                   needle=(0.75, 1.6, "point")),
        note="The concept cleaned up: one ring, eight rays, a line along the letter tops with diamond tips, a needle through the word"),
    "B Royal": dict(
        font=ROBLOX_FONTS + "Balthazar-Regular.ttf", tracking=0.08, big_ends=1.3,
        crest=dict(line_y=-0.1, star=(0.95, 0.6, 0.1, 0.45), diag=0.55, diag_style="ray",
                   rings=((0.46, 1.0, 230), (0.36, 0.6, 170)), ticks=16, ring_dots=False,
                   line=dict(reach=0.7, weight=1.3, end="spear", gap=True, double=0, beads=()),
                   needle=(0.85, 1.8, "crossbar")),
        note="Grander: sharper lettering, much larger F and R, a double ring with compass ticks, spear-tipped lines, a needle with a crossbar"),
    "C Sleek": dict(
        font=ACCANTHIS, tracking=0.11, big_ends=1.14,
        crest=dict(line_y=-0.2, star=(1.0, 0.42, 0.06, 0.5), diag=0, diag_style="ray",
                   rings=((0.36, 0.6, 200),), ticks=0, ring_dots=False,
                   line=dict(reach=0.95, weight=0.8, end="fine", gap=False, double=0, beads=()),
                   needle=(0.6, 1.1, "point")),
        note="Lighter and airier: wider spacing, a tall slender star with no diagonals, a thin ring, long lines that fade to fine points"),
    "D Sturdy": dict(
        font=ROBLOX_FONTS + "Merriweather-Regular.ttf", tracking=0.05, big_ends=1.25,
        crest=dict(line_y=-0.1, star=(0.85, 0.6, 0.13, 0.45), diag=0.42, diag_style="star",
                   rings=((0.44, 1.4, 235),), ticks=0, ring_dots=False,
                   line=dict(reach=0.5, weight=0.9, end="star", gap=False, double=0.09, beads=()),
                   needle=(0.7, 2.2, "diamond")),
        note="Built for phones: heavier letters, a layered eight-point star, a thick ring, twin lines ending in small stars"),
    "E Starlit": dict(
        font=ACCANTHIS, tracking=0.07, big_ends=1.3,
        crest=dict(line_y=-0.12, star=(0.9, 0.55, 0.08, 0.4), diag=0.35, diag_style="ray",
                   rings=((0.42, 0.8, 220),), ticks=0, ring_dots=True,
                   line=dict(reach=0.75, weight=1.0, end="star", gap=False, double=0, beads=(0.3, 0.55)),
                   needle=(0.8, 1.4, "point")),
        note="A nod to Radiant: dots on the ring, small star dots along the lines, sparkle tips"),
}


# Refinements of Crest A Classic (the user chose A, 2026-12-12). Same font and silhouette.
def _classic(**changes):
    v = dict(CREST["A Classic"]["crest"]); v["line"] = dict(v["line"])
    big = changes.pop("big_ends", 1.22)
    for k, val in changes.items():
        if k.startswith("line_") and k != "line_y":
            v["line"][k[5:]] = val
        else:
            v[k] = val
    return dict(font=ACCANTHIS, tracking=0.06, big_ends=big, crest=v)


CLASSIC = {
    "A Classic (current)": CREST["A Classic"],
    "A1 Stronger": _classic(needle_solid=True, needle=(0.8, 2.4, "point"), line_weight=1.45, rings=((0.42, 1.25, 230),)),
    "A2 Balanced": _classic(needle_solid=True, big_ends=1.28, star=(0.95, 0.6, 0.1, 0.42), diag=0.56, rings=((0.46, 1.1, 225),),
                            needle=(0.8, 2.0, "point"), line_weight=1.25),
    "A3 Fine detail": _classic(needle_solid=True, rings=((0.44, 1.05, 225), (0.34, 0.55, 160)), diag=0.46, line_gap=True,
                               needle=(0.85, 2.0, "point"), line_weight=1.25, line_reach=0.62),
}


FINAL = "A3 Fine detail"   # chosen by the user, 2026-12-12


def export_final():
    """The upload image: the chosen logo alone, transparent, longest side 1024 px (Roblox's limit, L15).
    Also prints its box as shares of a 1920 x 1080 screen, for placing it in the loading screen."""
    global SS, CANVAS
    SS, CANVAS = 3, (SCREEN[0] * 3, 460 * 3)          # draw finer for the export
    up = 1.5                                         # export drawn at 1.5x a 1080p screen
    logo, _ = render(FINAL, CLASSIC[FINAL], out_w=int(SCREEN[0] * up))
    a = np.asarray(logo)[..., 3]
    ys, xs = np.where(a > 2)
    pad = 6
    box = (xs.min() - pad, ys.min() - pad, xs.max() + 1 + pad, ys.max() + 1 + pad)
    crop = logo.crop(box)
    k = 1024 / max(crop.size)
    crop = crop.resize((round(crop.width * k), round(crop.height * k)), Image.LANCZOS)
    path = os.path.join(HERE, "FRONTIER LS Logo.png")
    crop.save(path, optimize=True)
    x0, y0, x1, y1 = (v / up for v in box)
    print(f"saved {path}: {crop.size[0]} x {crop.size[1]} px, aspect {crop.width / crop.height:.4f}")
    print(f"on 1920 x 1080: left {x0 / SCREEN[0]:.4f}, right {x1 / SCREEN[0]:.4f}, width {(x1 - x0) / SCREEN[0]:.4f}; "
          f"top {y0 / SCREEN[1]:.4f}, bottom {y1 / SCREEN[1]:.4f}, height {(y1 - y0) / SCREEN[1]:.4f}; "
          f"shown {x1 - x0:.0f} px wide")
    # preview: the exported image put back at that box on the live capture
    bg = Image.open(os.path.join(OUT, "Live background 16-9 (logo hidden).jpg")).convert("RGBA")
    placed = crop.resize((round(x1 - x0), round(y1 - y0)), Image.LANCZOS)
    bg.alpha_composite(placed, (round(x0), round(y0)))
    bg.convert("RGB").save(os.path.join(OUT, "Final A3 - exported image placed on 16-9.jpg"), quality=92)


def crest_emblem(v, d, cx, top, base, half, L):
    t = max(4, L * 0.06)
    sy = top + v["line_y"] * L
    up, side, waist, down = v["star"]
    for r, w, fill in v["rings"]:
        ring(d, cx, sy, L * r, t * w, fill)
    if v["ticks"]:
        r = L * v["rings"][0][0]
        for k in range(v["ticks"]):
            a = k * 2 * np.pi / v["ticks"]
            ln = L * (0.09 if k % 4 == 0 else 0.05)
            d.line((cx + np.cos(a) * r, sy - np.sin(a) * r, cx + np.cos(a) * (r - ln), sy - np.sin(a) * (r - ln)),
                   fill=210, width=max(2, int(t * 0.5)))
    if v["ring_dots"]:
        r = L * v["rings"][0][0]
        for a in (np.pi / 4, 3 * np.pi / 4, 5 * np.pi / 4, 7 * np.pi / 4):
            x, y = cx + np.cos(a) * r, sy - np.sin(a) * r
            d.ellipse((x - L * 0.045, y - L * 0.045, x + L * 0.045, y + L * 0.045), fill=255)
    if v["diag"]:
        if v["diag_style"] == "star":
            d.polygon(star(cx, sy, L * v["diag"], L * v["diag"], waist * L * 0.8, rot=np.pi / 4), fill=215)
        else:
            for a in (np.pi / 4, 3 * np.pi / 4, 5 * np.pi / 4, 7 * np.pi / 4):
                d.polygon(taper(cx, sy, cx + np.cos(a) * L * v["diag"], sy - np.sin(a) * L * v["diag"], t * 1.2), fill=200)
    ln = v["line"]
    start = L * (v["rings"][0][0] + 0.08) if ln["gap"] else L * 0.5
    end = half + L * ln["reach"]
    offs = (-ln["double"] * L / 2, ln["double"] * L / 2) if ln["double"] else (0,)
    for s in (1, -1):
        for o in offs:
            tip = 0 if ln["end"] == "fine" else t * ln["weight"] * 0.6
            d.polygon(taper(cx + s * start, sy + o, cx + s * end, sy + o, t * ln["weight"], tip), fill=255)
        xe = cx + s * end
        if ln["end"] == "diamond":
            d.polygon(diamond(xe, sy, L * 0.07, L * 0.045), fill=255)
            d.polygon(diamond(cx + s * (half + L * 0.2), sy, L * 0.07, L * 0.045), fill=255)
        elif ln["end"] == "spear":
            d.polygon([(xe + s * L * 0.2, sy), (xe, sy - L * 0.07), (xe + s * L * 0.05, sy), (xe, sy + L * 0.07)], fill=255)
        elif ln["end"] == "star":
            d.polygon(star(xe + s * L * 0.1, sy, L * 0.15, L * 0.15, L * 0.035), fill=255)
        for b in ln["beads"]:
            x = cx + s * (half + L * (b - 0.25))
            for dy in (-0.11, 0.11):
                d.ellipse((x - L * 0.03, sy + L * dy - L * 0.03, x + L * 0.03, sy + L * dy + L * 0.03), fill=255)
    nl, nw, nend = v["needle"]
    yb = base + L * nl
    if v.get("needle_solid"):   # full width down to the bottom of the letters, then tapers to a point
        d.polygon(taper(cx, sy, cx, base, t * nw, t * nw), fill=235)
        d.polygon(taper(cx, base, cx, yb, t * nw), fill=235)
    else:
        d.polygon(taper(cx, sy, cx, yb, t * nw), fill=230)
    if nend == "crossbar":
        d.polygon(taper(cx - L * 0.12, base + L * 0.38, cx + L * 0.12, base + L * 0.38, t * 0.9, t * 0.9), fill=230)
    elif nend == "diamond":
        d.polygon(diamond(cx, yb, L * 0.05, L * 0.09), fill=230)
    d.polygon(star(cx, sy, L * up, L * side, L * waist, down=L * down), fill=255)

# ---------------------------------------------------------------------------
# Silver and shadow
# ---------------------------------------------------------------------------
def silver(mask, top, base, x0, x1):
    h, w = mask.shape
    ys = np.clip((np.arange(h) - top) / max(1.0, base - top), 0, 1)
    col = np.zeros((h, 3), np.float32)
    for i in range(3):
        col[:, i] = np.interp(ys, [p for p, _ in SILVER], [c[i] for _, c in SILVER])
    rgb = np.repeat(col[:, None, :], w, axis=1)
    warmth = np.clip(1 - (np.arange(w) - x0) / max(1.0, x1 - x0), 0, 1) * 0.35   # warm from the left
    rgb = rgb * (1 - warmth[None, :, None]) + WARM * warmth[None, :, None]
    # gentle bevel: lighter on top edges, darker on bottom edges
    up = np.roll(mask, 3, axis=0)
    dn = np.roll(mask, -3, axis=0)
    rgb += (np.clip(mask - up, 0, 1)[..., None] * 40) - (np.clip(mask - dn, 0, 1)[..., None] * 45)
    return np.clip(rgb, 0, 255)


def render(name, spec, out_w=None):
    W, H = CANVAS
    cx = W / 2
    text, box = lettering(spec, SCREEN[0] * LETTER_WIDTH * SS)
    tw, th = text.size
    cap_centre = SCREEN[1] * LETTER_CENTRE_Y * SS
    ox = int(cx - (box["left"] + box["right"]) / 2)
    oy = int(cap_centre - (box["cap_top"] + box["baseline"]) / 2)
    top, base = box["cap_top"] + oy, box["baseline"] + oy
    half = (box["right"] - box["left"]) / 2
    L = box["cap_h"]

    text_mask = Image.new("L", (W, H), 0)
    text_mask.paste(text, (ox, oy))
    emb = Image.new("L", (W, H), 0)
    if "crest" in spec:
        crest_emblem(spec["crest"], ImageDraw.Draw(emb), cx, top, base, half, L)
    else:
        emblem(name, ImageDraw.Draw(emb), cx, top, base, half, L)

    t = np.asarray(text_mask).astype(np.float32) / 255
    e = np.asarray(emb).astype(np.float32) / 255
    x0, x1 = cx - half - L, cx + half + L
    text_rgb = silver(t, top, base, x0, x1)
    emb_rgb = silver((e > 0).astype(np.float32), top - L * 1.2, base + L, x0, x1) * 0.97

    # soft dark shadow under everything (LS-D33)
    both = np.maximum(t, e)
    sh = Image.fromarray((both * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(L * 0.09))
    sh = np.roll(np.asarray(sh).astype(np.float32) / 255, int(L * 0.05), axis=0) * 0.62

    out = np.zeros((H, W, 4), np.float32)
    def over(rgb, a):
        nonlocal out
        a = a[..., None]
        oa = out[..., 3:4]
        na = a + oa * (1 - a)
        out[..., :3] = np.where(na > 0, (rgb * a + out[..., :3] * oa * (1 - a)) / np.maximum(na, 1e-6), 0)
        out[..., 3:4] = na
    over(np.broadcast_to(np.array(SHADOW, np.float32), (H, W, 3)), sh)
    if spec.get("crest", {}).get("needle_solid"):
        # a tight, soft shadow hugging the emblem so its thin lines (the needle most of all) stand off the pale sky
        tight = Image.fromarray(((e > 0) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(L * 0.03))
        over(np.broadcast_to(np.array(SHADOW, np.float32), (H, W, 3)), np.asarray(tight).astype(np.float32) / 255 * 0.45)
    over(emb_rgb, e)
    over(text_rgb, t)
    img = Image.fromarray(np.dstack([out[..., :3], out[..., 3] * 255]).clip(0, 255).astype(np.uint8), "RGBA")
    img = img.resize((out_w or SCREEN[0], round(H / SS * (out_w or SCREEN[0]) / SCREEN[0])), Image.LANCZOS)

    # measurements for the notes (1x pixels)
    a = np.asarray(img)[..., 3] > 20
    cols = np.where(a.any(axis=0))[0]; rows = np.where(a.any(axis=1))[0]
    m = dict(left=cols.min() / SCREEN[0], right=cols.max() / SCREEN[0], top=rows.min(), bottom=rows.max(),
             letters=(2 * half / SS) / SCREEN[0])
    return img, m


def label(img, text, size=26):
    d = ImageDraw.Draw(img)
    font = ImageFont.load_default(size)
    d.rectangle((0, 0, img.width, size + 14), fill=(18, 20, 28))
    d.text((12, 6), text, fill=(240, 235, 225), font=font)
    return img


def crest_sheets(variants=None, folder="Crest", prefix="Crest", ref=("Concept 1 Crest (previous, for reference)", "Logo 1 Crest - on 16-9 screen.jpg")):
    """Crest variations: full screen (with Radiant), actual size, close-up and phone sheets."""
    variants = variants or CREST
    out = os.path.join(OUT, folder)
    os.makedirs(out, exist_ok=True)
    bg = Image.open(os.path.join(OUT, "Live background 16-9 (logo hidden).jpg")).convert("RGBA")
    fulls, notes = [], []
    for name, spec in variants.items():
        logo, m = render(name, spec)
        full = bg.copy()
        full.alpha_composite(logo, (0, 0))
        full = full.convert("RGB")
        full.save(os.path.join(out, f"{prefix} {name} - on 16-9 screen.jpg"), quality=92)
        fulls.append((f"{prefix} {name}".strip(), full))
        inside = SAFE[0] <= m["left"] and m["right"] <= SAFE[1]
        notes.append(f"{name}: whole logo {m['left']*100:.1f}-{m['right']*100:.1f}% ({'inside' if inside else 'OUTSIDE'} the middle 75%); "
                     f"top {m['top']} px, bottom {m['bottom']} px ({m['bottom']/SCREEN[1]*100:.0f}% down)")
    cells = fulls + ([(ref[0], Image.open(os.path.join(OUT, ref[1])).convert("RGB"))] if ref else [])
    # 1. full screens, Radiant visible
    cw, ch = 960, 540
    sheet = Image.new("RGB", (cw * 2 + 10, (ch + 10) * ((len(cells) + 1) // 2)), (10, 10, 14))
    for i, (n, im) in enumerate(cells):
        sheet.paste(label(im.resize((cw, ch), Image.LANCZOS), n, 22), ((i % 2) * (cw + 10), (i // 2) * (ch + 10)))
    sheet.save(os.path.join(out, f"{prefix} compare 1 - full screen with Radiant.jpg"), quality=90)
    # 2. actual size
    rows = [label(im.crop((300, 40, 1620, 400)), f"{n}  (actual size on 1920 x 1080)") for n, im in cells]
    rw, rh = rows[0].size
    sheet = Image.new("RGB", (rw * 2 + 10, (rh + 10) * ((len(cells) + 1) // 2)), (10, 10, 14))
    for i, r in enumerate(rows):
        sheet.paste(r, ((i % 2) * (rw + 10), (i // 2) * (rh + 10)))
    sheet.save(os.path.join(out, f"{prefix} compare 2 - actual size.jpg"), quality=92)
    # 3. close-up of the emblem and lettering, 2x of what the player sees on 1920 x 1080
    rows = [label(im.crop((480, 50, 1440, 360)).resize((1920, 620), Image.LANCZOS), f"{n}  (close-up, 2x)") for n, im in cells]
    rw, rh = rows[0].size
    sheet = Image.new("RGB", (rw, (rh + 10) * len(rows)), (10, 10, 14))
    for i, r in enumerate(rows):
        sheet.paste(r, (0, i * (rh + 10)))
    sheet.save(os.path.join(out, f"{prefix} compare 3 - close-up 2x.jpg"), quality=92)
    # 4. phone-size preview (16:9 scaled to 844 wide, shown 2x)
    rows = []
    for n, im in cells:
        p = im.resize((844, 475), Image.LANCZOS).crop((150, 10, 694, 195))
        rows.append(label(p.resize((p.width * 2, p.height * 2), Image.NEAREST), f"{n}  (phone size, 2x)", 18))
    rw, rh = rows[0].size
    sheet = Image.new("RGB", (rw * 2 + 10, (rh + 10) * ((len(cells) + 1) // 2)), (10, 10, 14))
    for i, r in enumerate(rows):
        sheet.paste(r, ((i % 2) * (rw + 10), (i // 2) * (rh + 10)))
    sheet.save(os.path.join(out, f"{prefix} compare 4 - phone size.jpg"), quality=90)
    print("\n".join(notes))


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "crest":
    crest_sheets()
    sys.exit()
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "final":
    export_final()
    sys.exit()
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "classic":
    crest_sheets(CLASSIC, "Crest A refinements", "Crest", None)
    sys.exit()

if __name__ == "__main__":
    bg = Image.open(os.path.join(OUT, "Live background 16-9 (logo hidden).jpg")).convert("RGBA")
    rows, phones, notes = [], [], []
    for name, spec in CONCEPTS.items():
        logo, m = render(name, spec)
        full = bg.copy()
        full.alpha_composite(logo, (0, 0))
        full.convert("RGB").save(os.path.join(OUT, f"Logo {name} - on 16-9 screen.jpg"), quality=92)
        inside = SAFE[0] <= m["left"] and m["right"] <= SAFE[1]
        notes.append(f"{name}: lettering {m['letters']*100:.0f}% wide; whole logo {m['left']*100:.1f}-{m['right']*100:.1f}% "
                     f"({'inside' if inside else 'OUTSIDE'} the middle 75%); top {m['top']} px, bottom {m['bottom']} px")
        rows.append(label(full.crop((240, 30, 1680, 420)).convert("RGB"), f"{name}  (actual size on 1920 x 1080)"))
        p = full.resize((844, 475), Image.LANCZOS).crop((150, 10, 694, 195)).convert("RGB")
        phones.append(label(p.resize((p.width * 2, p.height * 2), Image.NEAREST), f"{name}  (phone, 2x)", 18))
    rw, rh = rows[0].size
    sheet = Image.new("RGB", (rw, (rh + 8) * len(rows)), (10, 10, 14))
    for i, r in enumerate(rows):
        sheet.paste(r, (0, i * (rh + 8)))
    sheet.save(os.path.join(OUT, "Compare - actual size 16-9.jpg"), quality=92)
    pw, ph = phones[0].size
    s2 = Image.new("RGB", (pw * 2 + 10, (ph + 8) * 3), (10, 10, 14))
    for i, p in enumerate(phones):
        s2.paste(p, ((i % 2) * (pw + 10), (i // 2) * (ph + 8)))
    s2.save(os.path.join(OUT, "Compare - phone size (2x).jpg"), quality=92)
    print("\n".join(notes))
