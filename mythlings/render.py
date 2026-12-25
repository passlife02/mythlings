"""Pillow-painted collector cards and editorial artwork for MYTHLINGS."""

from __future__ import annotations

import math
import os
import random
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from .catalog import CATALOG, RARITY_MAX, STAT_NAMES, Mythling

ROOT = Path(__file__).resolve().parent.parent
ART_DIR = ROOT / "mythlings" / "art"

INK = (35, 29, 58)
CREAM = (255, 244, 222)
NIGHT = (16, 13, 38)
GOLD = (255, 211, 130)
ROSE = (255, 156, 186)
LAVENDER = (190, 172, 255)


def _font_file(name: str) -> str:
    windir = Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts"
    local = Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "Windows" / "Fonts"
    candidates = {
        "serif": ["NotoSerifSC-VF.ttf", "NotoSerifSC-Regular.otf"],
        "heavy": ["NotoSerifSC-VF.ttf", "NotoSerifSC-Bold.otf"],
        "sans": ["msyh.ttc", "NotoSansSC-VF.ttf"],
        "sans_bold": ["msyhbd.ttc", "NotoSansSC-VF.ttf"],
        "mono": ["consola.ttf"],
        "mono_bold": ["consolab.ttf"],
        "georgia": ["georgia.ttf"],
        "georgia_bold": ["georgiab.ttf"],
        "georgia_italic": ["georgiai.ttf"],
    }[name]
    for folder in (windir, local):
        for filename in candidates:
            p = folder / filename
            if p.exists():
                return str(p)
    raise FileNotFoundError(f"no font found for {name!r}")


@lru_cache(maxsize=None)
def font(kind: str, size: int) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(_font_file(kind), size)
    if kind in ("serif", "heavy"):
        try:
            f.set_variation_by_name("Bold" if kind == "serif" else "Black")
        except Exception:
            pass
    return f


def rgb(hex_color: str) -> tuple[int, int, int]:
    h = hex_color.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def mix(a, b, t: float) -> tuple[int, int, int]:
    if isinstance(a, str):
        a = rgb(a)
    if isinstance(b, str):
        b = rgb(b)
    return tuple(round(a[i] * (1 - t) + b[i] * t) for i in range(3))


def frame(path: Path, at: int | None = None) -> Image.Image:
    """Return one RGBA frame from an animated GIF."""
    with Image.open(path) as im:
        if getattr(im, "is_animated", False):
            im.seek(im.n_frames // 2 if at is None else at % im.n_frames)
        return im.convert("RGBA").copy()


def spaced(d: ImageDraw.ImageDraw, xy, text: str, fnt, fill, spacing: float = 2.0):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=fnt, fill=fill)
        x += d.textlength(ch, font=fnt) + spacing


def sparkle(d: ImageDraw.ImageDraw, cx: float, cy: float, r: float, fill):
    """Four-point star with concave sides."""
    pts = []
    for i in range(8):
        ang = -math.pi / 2 + i * math.pi / 4
        rad = r if i % 2 == 0 else r * 0.27
        pts.append((cx + math.cos(ang) * rad, cy + math.sin(ang) * rad))
    d.polygon(pts, fill=fill)


def gradient_fill(size, color_a, color_b):
    w, h = size
    g = Image.new("RGB", (w, h))
    px = g.load()
    a, b = rgb(color_a), rgb(color_b)
    for x in range(w):
        t = x / max(1, w - 1)
        c = mix(a, b, t)
        for y in range(h):
            px[x, y] = c
    return g


def _alpha_round(im: Image.Image, radius: int) -> Image.Image:
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, im.width - 1, im.height - 1), radius, fill=255)
    out = im.convert("RGBA")
    out.putalpha(mask)
    return out


# ---------------------------------------------------------------------------
# Collector cards
# ---------------------------------------------------------------------------

def render_card(m: Mythling, art_dir: Path = ART_DIR) -> Image.Image:
    W, H = 720, 1000
    soft = rgb(m.soft)
    deep = rgb(m.accent_deep)
    accent = rgb(m.accent)
    im = Image.new("RGB", (W, H), soft)
    d = ImageDraw.Draw(im)

    # Double rules and little corner registration marks.
    d.rounded_rectangle((0, 0, W - 1, H - 1), 46, outline=deep, width=3)
    d.rounded_rectangle((22, 22, W - 23, H - 23), 31, outline=mix(soft, deep, 0.32), width=2)
    for cx in (48, W - 48):
        for cy in (48, H - 48):
            d.ellipse((cx - 3, cy - 3, cx + 3, cy + 3), fill=deep)

    mono = font("mono_bold", 19)
    spaced(d, (66, 57), "MYTHLINGS / FIELD NOTE", mono, deep, 1.8)
    d.text((W - 66, 57), f"No. {m.number}", font=font("georgia_bold", 24), fill=INK, anchor="ra")
    d.line((66, 98, W - 66, 98), fill=mix(soft, deep, 0.35), width=2)

    # Halo stage.
    cx, cy = W // 2, 370
    light = mix(soft, (255, 255, 255), 0.48)
    d.ellipse((cx - 226, cy - 226, cx + 226, cy + 226), fill=light)
    d.ellipse((cx - 226, cy - 226, cx + 226, cy + 226), outline=mix(soft, accent, 0.55), width=3)
    d.ellipse((cx - 190, cy - 190, cx + 190, cy + 190), outline=mix(soft, accent, 0.32), width=2)
    # Dashed outer orbit.
    for deg in range(0, 360, 12):
        a = math.radians(deg)
        x1, y1 = cx + math.cos(a) * 252, cy + math.sin(a) * 252
        x2, y2 = cx + math.cos(a) * 252, cy + math.sin(a) * 252
        if deg % 24 == 0:
            x1, y1 = cx + math.cos(a) * 246, cy + math.sin(a) * 246
            x2, y2 = cx + math.cos(a) * 258, cy + math.sin(a) * 258
            d.line((x1, y1, x2, y2), fill=mix(soft, deep, 0.6), width=3)
    # Ground shadow and sparkles on top of the stage.
    d.ellipse((248, 548, 472, 594), fill=mix(light, deep, 0.12))
    sparkle(d, 143, 240, 16, accent)
    sparkle(d, 585, 261, 12, deep)
    sparkle(d, 569, 505, 17, accent)
    d.ellipse((166, 415, 180, 429), fill=deep)
    d.ellipse((562, 387, 570, 395), fill=deep)
    d.ellipse((206, 180, 214, 188), fill=accent)

    sprite = frame(art_dir / f"{m.id}.gif").resize((384, 384), Image.Resampling.NEAREST)
    im.paste(sprite, ((W - 384) // 2, cy - 191), sprite)

    # Title block.
    d.text((62, 642), m.name_cn, font=font("heavy", 62), fill=INK)
    spaced(d, (68, 729), m.name_en, font("mono_bold", 22), deep, 2.0)

    # Element seal.
    ex, ey, er = 620, 692, 44
    d.ellipse((ex - er, ey - er, ex + er, ey + er), fill=deep)
    d.ellipse((ex - er + 6, ey - er + 6, ex + er - 6, ey + er - 6), outline=mix(deep, (255, 255, 255), 0.45), width=2)
    d.text((ex, ey - 1), m.element, font=font("serif", 38), fill=CREAM, anchor="mm")

    d.text((66, 770), f"「{m.title}」", font=font("serif", 30), fill=deep)
    d.line((66, 822, W - 66, 822), fill=mix(soft, deep, 0.24), width=2)

    # Rarity in the upper right of the stage: four hand-drawn four-point stars.
    for i in range(RARITY_MAX):
        sx = W - 77 - (RARITY_MAX - 1 - i) * 31
        if i < m.rarity:
            sparkle(d, sx, 764, 9.5, deep)
        else:
            sparkle(d, sx, 764, 9.5, mix(soft, deep, 0.23))

    # Quote (wrap by width).
    qfont = font("serif", 29)
    text = f"“{m.quote}”"
    lines, buf = [], ""
    for ch in text:
        if d.textlength(buf + ch, font=qfont) > W - 136 and buf:
            lines.append(buf)
            buf = ch
        else:
            buf += ch
    if buf:
        lines.append(buf)
    y = 846
    for line in lines[:2]:
        d.text((66, y), line, font=qfont, fill=mix(INK, soft, 0.08))
        y += 42

    # Footer stats, quiet and tiny.
    footer_y = 936
    x = 66
    for name in STAT_NAMES:
        label = f"{name} {m.stats[name]}"
        d.text((x, footer_y), label, font=font("sans_bold", 18), fill=deep)
        x += d.textlength(label, font=font("sans_bold", 18)) + 22
    d.text((W - 66, footer_y + 1), f"{m.number} / 007", font=font("mono", 18), fill=deep, anchor="ra")
    return _alpha_round(im, 46)


def render_cards(catalog=CATALOG, art_dir: Path = ART_DIR, out_dir: Path = ROOT / "docs" / "cards") -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    written = []
    for m in catalog:
        p = out_dir / f"{m.number}_{m.id}.png"
        render_card(m, art_dir).save(p, optimize=True)
        written.append(p)
    return written


# ---------------------------------------------------------------------------
# README artwork
# ---------------------------------------------------------------------------

def _night_canvas(W: int, H: int, seed: int = 11) -> Image.Image:
    """Ink-indigo canvas with soft aurora glows and tiny stars."""
    top, bottom = rgb("#0D0B22"), rgb("#1D163F")
    base = Image.new("RGB", (W, H))
    px = base.load()
    for y in range(H):
        c = mix(top, bottom, y / max(1, H - 1))
        for x in range(W):
            px[x, y] = c
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((int(W * .55), int(-H * .8), int(W * .98), int(H * .85)), fill=(71, 43, 130))
    gd.ellipse((int(W * .82), int(H * .15), int(W * 1.12), int(H * 1.2)), fill=(116, 44, 99))
    gd.ellipse((-int(W * .12), int(H * .45), int(W * .25), int(H * 1.6)), fill=(23, 71, 86))
    glow = glow.filter(ImageFilter.GaussianBlur(int(H * .13)))
    out = Image.new("RGB", (W, H))
    p1, p2 = base.load(), glow.load()
    for y in range(H):
        for x in range(W):
            a, b = p1[x, y], p2[x, y]
            out.putpixel((x, y), (min(255, a[0] + int(b[0] * .72)), min(255, a[1] + int(b[1] * .72)), min(255, a[2] + int(b[2] * .72))))
    d = ImageDraw.Draw(out)
    rng = random.Random(seed)
    for _ in range(int(W * H / 2600)):
        x, y = rng.randrange(W), rng.randrange(H)
        r = rng.choice([1, 1, 1, 2])
        c = mix((205, 195, 255), (255, 228, 180), rng.random())
        d.ellipse((x - r, y - r, x + r, y + r), fill=c)
    # A few larger four-point stars.
    for _ in range(max(8, W // 110)):
        sparkle(d, rng.randrange(W), rng.randrange(H), rng.choice([3, 4, 5, 7]), mix((255, 230, 190), (205, 182, 255), rng.random()))
    return out


def render_banner(art_dir: Path = ART_DIR, out: Path = ROOT / "docs" / "banner.png") -> Path:
    W, H = 1280, 460
    im = _night_canvas(W, H, seed=23)
    d = ImageDraw.Draw(im)
    out.parent.mkdir(parents=True, exist_ok=True)

    # Logo mark.
    d.rounded_rectangle((72, 42, 136, 106), 19, fill=rgb("#FFD27D"))
    d.rounded_rectangle((80, 50, 128, 98), 13, outline=(35, 29, 64), width=3)
    sparkle(d, 104, 74, 19, (35, 29, 64))
    d.ellipse((96, 70, 100, 74), fill=rgb("#FFD27D"))
    d.text((158, 32), "MYTHLINGS", font=font("georgia_bold", 72), fill=CREAM)
    spaced(d, (162, 115), "A FIELD CODEX OF TINY PIXEL FAMILIARS  ·  VOL. 01", font("mono_bold", 15), (190, 180, 230), 1.7)

    d.text((76, 166), "夜深了，", font=font("heavy", 78), fill=CREAM)
    # Gradient second line, clipped from a horizontal gold→rose→lavender ramp.
    line2 = "小小神话醒来。"
    title_font = font("heavy", 78)
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).text((76, 257), line2, font=title_font, fill=255)
    bbox = mask.getbbox()
    grad = Image.new("RGB", (W, H))
    gp = grad.load()
    stops = [(0.0, (255, 215, 138)), (0.48, (255, 160, 188)), (1.0, (185, 170, 255))]
    x0, x1 = bbox[0], bbox[2]
    for x in range(W):
        t = min(1, max(0, (x - x0) / max(1, x1 - x0)))
        for k in range(len(stops) - 1):
            if stops[k][0] <= t <= stops[k + 1][0]:
                lt = (t - stops[k][0]) / (stops[k + 1][0] - stops[k][0])
                c = mix(stops[k][1], stops[k + 1][1], lt)
                break
        for y in range(H):
            gp[x, y] = c
    im.paste(grad, (0, 0), mask)
    d = ImageDraw.Draw(im)

    d.text((80, 365), "七只原创像素小精灵，一本能玩的离线图鉴。", font=font("sans", 27), fill=(223, 214, 247))

    pills = [("7 只小神话", "#49B96A", "#0E1C1A"), ("45 帧动画", "#F2AC3D", "#2B1908"), ("Pillow 绘制", "#9A6BFF", "#170D2A"), ("离线可玩", "#EE7FAF", "#2A0D1B")]
    x = 80
    for label, accent, dark in pills:
        tw = d.textlength(label, font=font("sans_bold", 19))
        d.rounded_rectangle((x, 407, x + tw + 36, 442), 17, fill=accent)
        d.text((x + 18, 414), label, font=font("sans_bold", 19), fill=rgb(dark))
        x += tw + 48

    # Hero moon-window with the dream keeper.
    cx, cy, R = 1008, 222, 170
    for rr, col, wd in [(R + 16, (98, 81, 146), 2), (R + 34, (67, 55, 107), 2)]:
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=col, width=wd)
    # Soft halo with blurred copy.
    halo = Image.new("RGB", (W, H), NIGHT)
    ImageDraw.Draw(halo).ellipse((cx - R, cy - R, cx + R, cy + R), fill=rgb("#7D63D9"))
    halo = halo.filter(ImageFilter.GaussianBlur(34))
    im = Image.blend(im, halo, 0.0) if False else im
    # Actual pastel moon disc.
    moon = Image.new("RGB", (2 * R, 2 * R), rgb("#E9E2FF"))
    mp = moon.load()
    for yy in range(2 * R):
        for xx in range(2 * R):
            mp[xx, yy] = mix("#F7F0FF", "#CFC3FF", (xx / (2 * R) * .45 + yy / (2 * R) * .35))
    mmask = Image.new("L", (2 * R, 2 * R), 0)
    ImageDraw.Draw(mmask).ellipse((0, 0, 2 * R - 1, 2 * R - 1), fill=255)
    im.paste(moon, (cx - R, cy - R), mmask)
    d = ImageDraw.Draw(im)
    d.arc((cx - R + 16, cy - R + 16, cx + R - 16, cy + R - 16), 210, 320, fill=(255, 255, 255), width=3)
    hero = frame(art_dir / "yawnveil.gif", 3).resize((320, 320), Image.Resampling.NEAREST)
    im.paste(hero, (cx - 160, cy - 156), hero)

    # Smaller orbiting neighbours.
    for slug, x, y, size, bg in [("mossdrop", 760, 316, 112, "#DFF3D2"), ("duskparasol", 1206, 108, 112, "#FADDE9")]:
        spr = frame(art_dir / f"{slug}.gif").resize((size, size), Image.Resampling.NEAREST)
        d.ellipse((x + 6, y + size - 12, x + size - 6, y + size + 2), fill=(32, 24, 66))
        # outline "sticker" circle
        d.ellipse((x, y, x + size, y + size), fill=rgb(bg), outline=(111, 91, 160), width=2)
        im.paste(spr, (x, y - 4), spr)
        d = ImageDraw.Draw(im)

    # Caption tab.
    d.rounded_rectangle((864, 394, 1152, 434), 20, fill=(22, 17, 48), outline=(83, 69, 126), width=2)
    d.ellipse((882, 409, 894, 421), fill=rgb("#9D8BFF"))
    spaced(d, (906, 406), "No.004  ·  眠绢·哈欠", font("sans_bold", 19), CREAM, 1.2)
    im.save(out, optimize=True)
    return out


def render_gallery_art(art_dir: Path = ART_DIR, out_dir: Path = ROOT / "docs") -> list[Path]:
    """Banner plus a small strip used in the README."""
    out_dir.mkdir(parents=True, exist_ok=True)
    written = [render_banner(art_dir, out_dir / "banner.png")]
    return written


if __name__ == "__main__":
    print(render_cards())
    print(render_gallery_art())
