"""
FRONTIER loading rune: design variations for comparison (LS-D45 to LS-D49).

Every variation keeps the approved fundamentals: hollow diamond, vertical axis, inner crosshair,
central four-pointed star, tapered side lines, warm honey gold (LS-D46). They differ in treatment:
  1 Minimal    - thin, clean, very little ornament
  2 Ornate     - double outline, finials, small accents
  3 Ancient    - hand-cut look: slight wobble, worn chips, carved notches, deeper gold
  4 Celestial  - a strong star: long rays, small sparkles, brighter core, wider glow

For each variation it draws (same 5:3 canvas, same framing as the Roblox frame):
  - Lines: crisp honey-gold lines, transparent PNG, 1024 x 614 (Roblox's 1024 px limit, L15)
  - Glow:  a soft WHITE haze taken from that variation's own lines, so the lines seem to give off
           the light (LS-D47); Roblox tints it amber.
Then it places each one on a live Studio capture of the loading screen at the planned size and
position, glow at full strength.

All shapes are settings, so the chosen design can be tuned later (for example the line
thickness, to match the logo) by changing numbers and running this again.
Run: python -I rune_variations.py   (needs Pillow and numpy)
"""
import os
import sys

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(sys.argv[0]))
OUT = os.path.join(HERE, "Variations")

# Shared framing. Unit: the diamond's half-height = 1.
HALF_W, HALF_H = 2.5, 1.5                 # canvas, 5:3
LINES_SIZE, GLOW_SIZE, SS = (1024, 614), (512, 307), 4
GLOW_TINT = (0xE5, 0x9A, 0x2E)            # LS-D46, applied in Roblox
# Planned on-screen placement (LS-D48): frame height = 16.5% of the screen height
# (diamond about 11%), bottom edge 90% down, centred.
FRAME_HEIGHT_SHARE, FRAME_BOTTOM = 0.165, 0.90

STYLES = {
    "1 Minimal": dict(
        diamond_w=0.6, line=0.06, core=0.45, axis=1.32, side_gap=0.16, side_reach=2.3,
        cross=0.4, cross_line=0.4, star_r=0.17, star_waist=0.045,
        main=(0xF2, 0xC2, 0x5B), core_col=(0xFF, 0xE9, 0xB0),
        glow_dilate=0.05, glow_blur=0.16, glow_inside=0.22, glow_peak=0.75),
    "2 Ornate": dict(
        diamond_w=0.62, line=0.08, core=0.4, axis=1.44, side_gap=0.12, side_reach=2.38,
        cross=0.6, cross_line=0.45, star_r=0.2, star_waist=0.055,
        main=(0xF2, 0xC2, 0x5B), core_col=(0xFF, 0xE9, 0xB0),
        outer_ring=0.2, outer_ring_line=0.035, finials=True, side_beads=True, star_ring=0.38,
        glow_dilate=0.07, glow_blur=0.2, glow_inside=0.3, glow_peak=0.85),
    "3 Ancient": dict(
        diamond_w=0.64, line=0.095, core=0.32, axis=1.4, side_gap=0.13, side_reach=2.32,
        cross=0.5, cross_line=0.5, star_r=0.2, star_waist=0.065,
        main=(0xE2, 0xAC, 0x4C), core_col=(0xF7, 0xD6, 0x94),
        notches=True, wobble=0.03, wear=0.24,
        glow_dilate=0.06, glow_blur=0.2, glow_inside=0.28, glow_peak=0.8),
    "4 Celestial": dict(
        diamond_w=0.6, line=0.07, core=0.5, axis=1.46, side_gap=0.14, side_reach=2.4,
        cross=0.35, cross_line=0.35, star_r=0.42, star_waist=0.06,
        main=(0xF4, 0xC8, 0x66), core_col=(0xFF, 0xF2, 0xCF),
        sparkles=True, star_diagonals=0.2, constellation=True,
        glow_dilate=0.1, glow_blur=0.28, glow_inside=0.3, glow_peak=0.95, glow_star=True),
}

# Refinement pass on Celestial (the user's chosen direction). Same silhouette; differences in the
# star's shape and rays, the dots and sparkles, and line thickness.
_CEL = dict(STYLES["4 Celestial"])
CELESTIAL = {
    "4 Celestial (current)": _CEL,
    "4A Slender": dict(_CEL,
        line=0.058, core=0.55,
        star_r=0.5, star_rx=0.34, star_waist=0.045, star_diagonals=0.15,        # tall, needle-like star
        side_sparkle=0.12, axis_sparkle=0.09,
        dots=((1.4, 0.1, 0.018), (1.95, -0.08, 0.014)),                          # fewer, finer dots
        glow_blur=0.24, glow_peak=0.9),
    "4B Radiant": dict(_CEL,
        line=0.07,
        star_r=0.44, star_rx=0.44, star_waist=0.065, star_diagonals=0.27,       # longer diagonal rays: an 8-ray burst
        side_sparkle=0.17, axis_sparkle=0.13,
        extra_sparkles=((1.08, 0.24, 0.06),),                                   # small sparkle above each side line
        dots=((1.3, 0.16, 0.02), (1.52, 0.2, 0.014), (1.78, -0.12, 0.018), (2.08, 0.1, 0.016)),  # a loose constellation
        glow_blur=0.3, glow_peak=0.95),
    "4C Bold": dict(_CEL,
        line=0.085, core=0.45,
        star_r=0.38, star_rx=0.32, star_waist=0.08, star_diagonals=0.18,        # compact, solid star
        side_sparkle=0.16, axis_sparkle=0,                                        # sparkles only at the side tips
        dots=((1.45, 0.12, 0.028), (1.9, -0.1, 0.024)),                          # fewer, bigger dots for phones
        glow_dilate=0.11, glow_blur=0.26, glow_peak=1.0),
}

FINAL = "4B Radiant"   # chosen by the user, 2026-12-12

# ---------------------------------------------------------------------------
# Drawing helpers (unit space -> pixels)
# ---------------------------------------------------------------------------
class Canvas:
    def __init__(self, size):
        self.size = size
        self.scale = size[1] / (2 * HALF_H)
        self.img = Image.new("L", size, 0)
        self.draw = ImageDraw.Draw(self.img)

    def px(self, x, y):
        return (self.size[0] / 2 + x * self.scale, self.size[1] / 2 - y * self.scale)

    def poly(self, points, a=255):
        self.draw.polygon([self.px(*p) for p in points], fill=int(a))

    def ellipse(self, x, y, r, a=255):
        (cx, cy), rp = self.px(x, y), r * self.scale
        self.draw.ellipse((cx - rp, cy - rp, cx + rp, cy + rp), fill=int(a))

    def array(self):
        return np.asarray(self.img).astype(np.float32) / 255


def rhombus(w, k=1.0):
    return [(0, k), (w * k, 0), (0, -k), (-w * k, 0)]


def ring(c, w, k, thick, a=255):
    """Diamond outline whose centre line is the rhombus scaled by k, `thick` wide."""
    e = w / (w * w + 1) ** 0.5            # edge distance of the unit rhombus
    # Drawn on its own sheet and merged, so clearing the middle never erases other shapes.
    sheet = Image.new("L", c.size, 0)
    d = ImageDraw.Draw(sheet)
    d.polygon([c.px(*p) for p in rhombus(w, k + thick / (2 * e))], fill=int(a))
    d.polygon([c.px(*p) for p in rhombus(w, max(0.0, k - thick / (2 * e)))], fill=0)
    c.img = ImageChops.lighter(c.img, sheet)
    c.draw = ImageDraw.Draw(c.img)


def taper(x0, y0, x1, y1, t0, t1=0.0):
    dx, dy = x1 - x0, y1 - y0
    n = (dx * dx + dy * dy) ** 0.5
    nx, ny = -dy / n, dx / n
    return [(x0 + nx * t0 / 2, y0 + ny * t0 / 2), (x1 + nx * t1 / 2, y1 + ny * t1 / 2),
            (x1 - nx * t1 / 2, y1 - ny * t1 / 2), (x0 - nx * t0 / 2, y0 - ny * t0 / 2)]


def star(cx, cy, r, waist, rot=0.0, rx=None):
    """Four-pointed star: vertical points `r` long, sideways points `rx` long (default the same)."""
    rx = r if rx is None else rx
    pts = []
    for i in range(8):
        ang = np.pi / 2 + rot - i * np.pi / 4
        rr = (r if i % 4 == 0 else rx) if i % 2 == 0 else waist
        pts.append((cx + rr * np.cos(ang), cy + rr * np.sin(ang)))
    return pts


def smooth_noise(size, cells, seed):
    rng = np.random.default_rng(seed)
    small = Image.fromarray((rng.random((cells, int(cells * size[0] / size[1]))) * 255).astype(np.uint8))
    return np.asarray(small.resize(size, Image.BICUBIC)).astype(np.float32) / 255


# ---------------------------------------------------------------------------
# One variation
# ---------------------------------------------------------------------------
def draw_layer(s, thick_scale, c):
    """Everything drawn at full strength, line thickness scaled (1 = main, <1 = core)."""
    w, t = s["diamond_w"], s["line"] * thick_scale
    e = w / (w * w + 1) ** 0.5
    k = 1 - (s["line"] / 2) / e            # the outline's centre line; the outer tip stays at y = 1
    ring(c, w, k, t)
    for sg in (1, -1):
        c.poly(taper(0, sg * 0.97, 0, sg * s["axis"], t))                                   # axis spikes
        c.poly(taper(sg * (w + s["side_gap"]), 0, sg * s["side_reach"], 0, t))             # side lines
    if s.get("outer_ring"):
        ring(c, w, 1 + s["outer_ring"], s["outer_ring_line"] * thick_scale ** 0.5)
    if s.get("finials"):
        for sg in (1, -1):
            x = sg * (s["side_reach"] - 0.02)
            c.poly([(x, 0.07), (x + sg * 0.09, 0), (x, -0.07), (x - sg * 0.09, 0)])
    if s.get("side_beads"):
        for sg in (1, -1):
            for x in (1.25, 1.62):
                r = 0.042 * (1 if thick_scale == 1 else 0.6)
                c.poly([(sg * x, r * 1.6), (sg * x + r, 0), (sg * x, -r * 1.6), (sg * x - r, 0)])
    if s.get("notches"):
        for sg in (1, -1):
            for x, h in ((1.12, 0.1), (1.42, 0.075), (1.72, 0.055)):
                c.poly(taper(sg * x, -h, sg * (x + 0.03), h, t * 0.7, t * 0.45))
    if s.get("sparkles"):
        side, axis = s.get("side_sparkle", 0.14), s.get("axis_sparkle", 0.11)
        for sg in (1, -1):
            if side:
                c.poly(star(sg * s["side_reach"], 0, side, side * 0.21))
            if axis:
                c.poly(star(0, sg * (s["axis"] - 0.02), axis, axis * 0.23))
            for x, y, r in s.get("extra_sparkles", ()):            # mirrored left and right
                c.poly(star(sg * x, y, r, r * 0.22))
    if s.get("constellation"):
        dots = s.get("dots", ((1.32, 0.13, 0.022), (1.7, -0.11, 0.018), (2.02, 0.09, 0.016)))
        for sg in (1, -1):
            for x, y, r in dots:
                c.ellipse(sg * x, y, r * (1 if thick_scale == 1 else 0.6))


def draw_inner(s, c, core=False):
    """The crosshair (subtle) and the centre star."""
    w = s["diamond_w"]
    e = w / (w * w + 1) ** 0.5
    k = 1 - (s["line"] / 2) / e
    inner_k = k - s["line"] / (2 * e) - 0.1
    start = s["star_r"] + 0.08
    if not core and inner_k > start:
        ct = s["line"] * s["cross_line"]
        a = 255 * s["cross"]
        for sg in (1, -1):
            if inner_k > start + 0.05:
                c.poly(taper(0, sg * start, 0, sg * inner_k, ct), a)
            if inner_k * w > start + 0.05:
                c.poly(taper(sg * start, 0, sg * inner_k * w, 0, ct), a)
    shrink = 0.62 if core else 1.0
    c.poly(star(0, 0, s["star_r"] * shrink, s["star_waist"] * shrink, rx=s.get("star_rx", s["star_r"]) * shrink))
    if s.get("star_diagonals"):
        c.poly(star(0, 0, s["star_diagonals"] * shrink, s["star_waist"] * 0.6 * shrink, rot=np.pi / 4))
    if s.get("star_ring") and not core:
        ring(c, 1.0, s["star_ring"], s["line"] * 0.35)   # a small diamond around the star


def render(name, s):
    big = (LINES_SIZE[0] * SS, LINES_SIZE[1] * SS)
    main_c, core_c, inner_c, inner_core_c = Canvas(big), Canvas(big), Canvas(big), Canvas(big)
    draw_layer(s, 1.0, main_c)
    draw_layer(s, s["core"], core_c)
    draw_inner(s, inner_c)
    draw_inner(s, inner_core_c, core=True)
    main = np.maximum(main_c.array(), inner_c.array())
    core = np.minimum(np.maximum(core_c.array(), inner_core_c.array()), main)

    if s.get("wobble"):     # hand-cut: gently bend every line
        dx = (smooth_noise(big, 7, 1) - 0.5) * 2 * s["wobble"] * main_c.scale
        dy = (smooth_noise(big, 7, 2) - 0.5) * 2 * s["wobble"] * main_c.scale
        yy, xx = np.mgrid[0:big[1], 0:big[0]]
        sx = np.clip((xx + dx).astype(int), 0, big[0] - 1)
        sy = np.clip((yy + dy).astype(int), 0, big[1] - 1)
        main, core = main[sy, sx], core[sy, sx]
    if s.get("wear"):       # worn: small chips taken out of the edges, slightly uneven strength
        n = smooth_noise(big, 60, 3)
        chips = np.clip((n - (1 - s["wear"])) / 0.05, 0, 1)
        main = main * (1 - chips) * (0.86 + 0.14 * smooth_noise(big, 25, 4))
        core = np.minimum(core, main)

    rgb = np.empty(main.shape + (3,), np.float32)
    for i in range(3):
        rgb[..., i] = s["main"][i] * (1 - core) + s["core_col"][i] * core
    lines = Image.fromarray(np.dstack([rgb, main * 255]).clip(0, 255).astype(np.uint8), "RGBA")
    lines = lines.resize(LINES_SIZE, Image.LANCZOS)
    a = np.asarray(lines).copy()
    a[a[..., 3] < 3, 3] = 0               # drop resampling dust
    clear = a[..., 3] == 0
    a[clear, :3] = s["main"]              # no dark halo at the edges in Roblox
    lines = Image.fromarray(a, "RGBA")

    # Glow: this variation's own lines, thickened and blurred, plus a soft fill inside the diamond.
    gsize = (GLOW_SIZE[0] * 2, GLOW_SIZE[1] * 2)
    g = Image.fromarray((main * 255).astype(np.uint8)).resize(gsize, Image.LANCZOS)
    gc = Canvas(gsize)
    scale = gc.scale
    g = g.filter(ImageFilter.MaxFilter(max(3, int(s["glow_dilate"] * scale) | 1)))
    gc.poly(rhombus(s["diamond_w"], 1.0), 255 * s["glow_inside"])
    if s.get("glow_star"):
        gc.poly(star(0, 0, 0.75, 0.16), 200)
    glow = np.maximum(np.asarray(g), np.asarray(gc.img)).astype(np.uint8)
    glow = Image.fromarray(glow).filter(ImageFilter.GaussianBlur(s["glow_blur"] * scale))
    ga = np.asarray(glow).astype(np.float32)
    ga = ga / ga.max() * 255 * s["glow_peak"]
    # Fade to nothing well inside the canvas, so the glow image never shows its own edge.
    hy, hx = np.mgrid[0:ga.shape[0], 0:ga.shape[1]]
    ex = np.clip(np.minimum(hx, ga.shape[1] - 1 - hx) / (0.1 * ga.shape[1]), 0, 1)
    ey = np.clip(np.minimum(hy, ga.shape[0] - 1 - hy) / (0.12 * ga.shape[0]), 0, 1)
    ga = np.clip(ga * ex * ey - 2, 0, 255)
    glow = Image.fromarray(np.dstack([np.full(ga.shape + (3,), 255, np.uint8), ga.astype(np.uint8)]), "RGBA")
    glow = glow.resize(GLOW_SIZE, Image.LANCZOS)
    return lines, glow


# ---------------------------------------------------------------------------
# Placing on the live capture
# ---------------------------------------------------------------------------
def place(bg, lines, glow, glow_strength=1.0):
    W, H = bg.size
    fh = round(H * FRAME_HEIGHT_SHARE)
    fw = round(fh * HALF_W / HALF_H)
    x, y = (W - fw) // 2, round(H * FRAME_BOTTOM) - fh
    out = bg.convert("RGBA")
    g = np.asarray(glow.resize((fw, fh), Image.LANCZOS)).astype(np.float32)
    g[..., :3] = GLOW_TINT
    g[..., 3] *= glow_strength
    out.alpha_composite(Image.fromarray(g.astype(np.uint8), "RGBA"), (x, y))
    out.alpha_composite(lines.resize((fw, fh), Image.LANCZOS), (x, y))
    return out, (x, y, fw, fh)


def label(img, text, size=34):
    d = ImageDraw.Draw(img)
    font = ImageFont.load_default(size)
    d.rectangle((0, 0, img.width, size + 18), fill=(18, 20, 28))
    d.text((14, 8), text, fill=(240, 235, 225), font=font)
    return img


def run(styles, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    OUT_ = out_dir
    bg = Image.open(os.path.join(OUT, "Live background 16-9 (rune hidden).jpg")).convert("RGB")
    phone_bg = bg.resize((844, 390), Image.LANCZOS)   # a typical phone in landscape (Roblox points)
    tiles, phones = [], []
    for name, s in styles.items():
        lines, glow = render(name, s)
        lines.save(os.path.join(OUT_, f"Rune {name} - Lines.png"))
        glow.save(os.path.join(OUT_, f"Rune {name} - Glow.png"))
        full, (x, y, fw, fh) = place(bg, lines, glow)
        full.convert("RGB").save(os.path.join(OUT_, f"Rune {name} - on 16-9 screen.png"), optimize=True)
        pad_x, pad_y = 150, 70
        crop = full.crop((x - pad_x, y - pad_y, x + fw + pad_x, y + fh + pad_y))
        tiles.append(label(crop.resize((crop.width * 2, crop.height * 2), Image.LANCZOS).convert("RGB"), f"{name}  (2x zoom)"))
        pf, (px_, py_, pfw, pfh) = place(phone_bg, lines, glow)
        pcrop = pf.crop((px_ - 60, py_ - 25, px_ + pfw + 60, py_ + pfh + 20)).convert("RGB")
        phones.append((name, pcrop))

    # Sheet 1: the four close-ups in a 2 x 2 grid.
    tw, th = tiles[0].size
    sheet = Image.new("RGB", (tw * 2 + 20, th * 2 + 20), (10, 10, 14))
    for i, t in enumerate(tiles):
        sheet.paste(t, ((i % 2) * (tw + 20), (i // 2) * (th + 20)))
    sheet.save(os.path.join(OUT_, "Compare - close-ups (2x).png"), optimize=True)

    # Sheet 2: actual size on the 16:9 screen, side by side (1:1 pixels).
    strips = []
    for name in styles:
        full = Image.open(os.path.join(OUT_, f"Rune {name} - on 16-9 screen.png"))
        strips.append(label(full.crop((560, 700, 1360, 1000)).copy(), f"{name}  (actual size, 1920 x 1080)", 22))
    sw, sh = strips[0].size
    s2 = Image.new("RGB", (sw * 2 + 10, sh * 2 + 10), (10, 10, 14))
    for i, t in enumerate(strips):
        s2.paste(t, ((i % 2) * (sw + 10), (i // 2) * (sh + 10)))
    s2.save(os.path.join(OUT_, "Compare - actual size 16-9.png"), optimize=True)

    # Sheet 3: phone size (844 x 390), 1:1 and 3x, to judge the thin details.
    pw, ph = phones[0][1].size
    s3 = Image.new("RGB", (len(phones) * (pw * 3 + 10), ph * 3 + 50), (10, 10, 14))
    for i, (name, p) in enumerate(phones):
        z = label(p.resize((pw * 3, ph * 3), Image.NEAREST), f"{name}  (phone, shown 3x)", 20)
        s3.paste(z, (i * (pw * 3 + 10), 0))
    s3.save(os.path.join(OUT_, "Compare - phone size (3x).png"), optimize=True)
    print("done:", out_dir)


if __name__ == "__main__":
    # python rune_variations.py            -> the four first variations
    # python rune_variations.py celestial  -> the Celestial refinement pass
    # python rune_variations.py final      -> the chosen rune's two upload files (the user chose 4B Radiant)
    if len(sys.argv) > 1 and sys.argv[1] == "final":
        lines, glow = render(FINAL, CELESTIAL[FINAL])
        lines.save(os.path.join(HERE, "FRONTIER LS Rune Lines.png"))
        glow.save(os.path.join(HERE, "FRONTIER LS Rune Glow.png"))
        print("final:", FINAL)
    elif len(sys.argv) > 1 and sys.argv[1] == "celestial":
        run(CELESTIAL, os.path.join(OUT, "Celestial refinements"))
    else:
        run(STYLES, OUT)
