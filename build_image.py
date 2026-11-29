#!/usr/bin/env python3
"""Render the news-image-20261129 front page (1024x1024 PNG).

Fresh renderer written for this edition only. Layout, in 1024-space units:
masthead -> finance band -> 3 leads -> IN BRIEF + world map -> IN PICTURES
(5x2) -> THE REST OF THE DAY (headline-only 4x8 grid) -> footer.
Drawn at 2x (2048) and downscaled to 1024 for clean text.
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
S = 2                      # render scale
W = 1024 * S
H = 1024 * S
MARGIN = 18 * S
GUT = 10 * S

PAPER = (247, 243, 234)
INK = (18, 18, 18)
GREY = (105, 105, 100)
RED = (178, 34, 34)
NAVY = (26, 42, 74)
OCEAN = (216, 231, 239)
LAND = (227, 217, 189)
LAND_EDGE = (156, 143, 111)
RULE = (60, 60, 60)

F_SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
F_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, pt):
    return ImageFont.truetype(path, int(pt * S))


def u(v):
    return int(v * S)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_text(draw, text, fnt, max_w, min_pt):
    """Shrink font until the text fits on one line; return (font, text)."""
    size = fnt.size
    while size > int(min_pt * S) and draw.textlength(text, font=fnt) > max_w:
        size -= 1
        fnt = ImageFont.truetype(fnt.path, size)
    return fnt


def load_photo(path, w, h):
    im = Image.open(path).convert("RGB")
    return ImageOps.fit(im, (w, h), Image.LANCZOS)


def photo_label(draw, box, text="PHOTO: AI ILLUSTRATION"):
    x0, y0, x1, y1 = box
    strip_h = u(11)
    overlay = Image.new("RGBA", (x1 - x0, strip_h), (0, 0, 0, 150))
    draw._image.paste(overlay, (x0, y1 - strip_h), overlay)
    f = font(F_SANS_B, 6.5)
    draw.text((x0 + u(4), y1 - strip_h + u(2)), text, font=f, fill=(255, 255, 255))


def draw_pin(draw, x, y, num, dx=0, dy=0):
    """Red numbered pin; optional offset with connector line for clusters."""
    r = u(9)
    cx, cy = x + dx, y + dy
    if dx or dy:
        draw.line([(x, y), (cx, cy)], fill=(60, 60, 60), width=u(1))
        draw.ellipse([x - u(3), y - u(3), x + u(3), y + u(3)], fill=RED)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED,
                 outline=(255, 255, 255), width=u(2))
    f = font(F_SANS_B, 10)
    tw = draw.textlength(str(num), font=f)
    th = f.getbbox(str(num))[3]
    draw.text((cx - tw / 2, cy - th / 2 - u(1)), str(num), font=f,
              fill=(255, 255, 255))


def draw_map(base_img, box, pins):
    """Draw the world map clipped exactly to its box.

    Land is rendered on a temporary image the size of the box, so
    Antarctica (lat < -60) and any other out-of-range geometry cannot
    spill over the caption below the map.
    """
    x0, y0, x1, y1 = box
    mw, mh = x1 - x0, y1 - y0
    tmp = Image.new("RGB", (mw, mh), OCEAN)
    draw = ImageDraw.Draw(tmp)
    geo_path = os.path.join(HERE, "map_data", "ne_110m_land.geojson")
    with open(geo_path) as fh:
        geo = json.load(fh)

    def proj(lon, lat):
        px = (lon + 180.0) / 360.0 * mw
        py = (90.0 - lat) / 150.0 * mh
        return px, py

    for feat in geo["features"]:
        geom = feat["geometry"]
        polys = []
        if geom["type"] == "Polygon":
            polys = [geom["coordinates"]]
        elif geom["type"] == "MultiPolygon":
            polys = geom["coordinates"]
        for poly in polys:
            for ring in poly:
                pts = [proj(lon, lat) for lon, lat in ring]
                if len(pts) >= 3:
                    draw.polygon(pts, fill=LAND, outline=LAND_EDGE)
    offsets = {1: (-56, 52), 2: (52, -44), 4: (-52, 48),
               5: (-58, -48), 8: (56, -40), 13: (-60, 44)}
    for num, lat, lon, _region in pins:
        px, py = proj(lon, lat)
        dx, dy = offsets.get(num, (0, 0))
        draw_pin(draw, px, py, num, dx, dy)
    base_img.paste(tmp, (x0, y0))
    border = ImageDraw.Draw(base_img)
    border.rectangle(box, outline=RULE, width=u(1))


def main():
    sys.path.insert(0, HERE)
    import stories

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([0, 0, W - 1, H - 1], outline=INK, width=u(2))

    # ---- masthead ------------------------------------------------------
    y = u(10)
    d.text((MARGIN, y), "SUNDAY", font=font(F_SERIF_B, 56), fill=INK)
    d.text((MARGIN, y + u(60)), "29 NOVEMBER 2026",
           font=font(F_SERIF_B, 30), fill=INK)
    right = "THE WORLD IN ONE DAY"
    f_r = font(F_SANS_B, 13)
    d.text((W - MARGIN - d.textlength(right, font=f_r), y + u(8)),
           right, font=f_r, fill=RED)
    sub = "50 STORIES  •  10 REGIONS  •  SUNDAY 29 NOVEMBER 2026"
    f_s = font(F_SANS, 10)
    d.text((W - MARGIN - d.textlength(sub, font=f_s), y + u(30)),
           sub, font=f_s, fill=GREY)
    d.line([(MARGIN, u(112)), (W - MARGIN, u(112))], fill=INK, width=u(2))
    d.line([(MARGIN, u(116)), (W - MARGIN, u(116))], fill=INK, width=u(1))

    # ---- finance band --------------------------------------------------
    fy0, fy1 = u(122), u(148)
    d.rectangle([MARGIN, fy0, W - MARGIN, fy1], fill=NAVY)
    parts = [f"{k}  {v}" for k, v in stories.FINANCE]
    band = "   •   ".join(parts)
    f_fin = fit_text(d, band, font(F_SANS_B, 10.5), W - 2 * MARGIN - u(8), 8)
    tw = d.textlength(band, font=f_fin)
    d.text(((W - tw) / 2, fy0 + u(8)), band, font=f_fin, fill=(255, 255, 255))

    # ---- 3 leads -------------------------------------------------------
    col_w = (W - 2 * MARGIN - 2 * GUT) // 3
    ly = u(154)
    img_h = u(128)
    for i, lead in enumerate(stories.LEADS):
        x = MARGIN + i * (col_w + GUT)
        photo = load_photo(os.path.join(HERE, "leads", lead["id"] + ".webp"),
                           col_w, img_h)
        img.paste(photo, (x, ly))
        photo_label(d, (x, ly, x + col_w, ly + img_h))
        d.ellipse([x + u(5), ly + u(5), x + u(23), ly + u(23)], fill=RED,
                  outline=(255, 255, 255), width=u(2))
        f_n = font(F_SANS_B, 11)
        d.text((x + u(10), ly + u(6)), str(i + 1), font=f_n,
               fill=(255, 255, 255))
        ty = ly + img_h + u(5)
        f_k = font(F_SANS_B, 8)
        d.text((x, ty), lead["region"].upper(), font=f_k, fill=RED)
        ty += u(11)
        f_h = font(F_SERIF_B, 15)
        for ln in wrap(d, lead["headline"], f_h, col_w)[:3]:
            d.text((x, ty), ln, font=f_h, fill=INK)
            ty += u(18)
        f_dek = font(F_SANS, 10.5)
        for ln in wrap(d, lead["dek"], f_dek, col_w)[:2]:
            d.text((x, ty), ln, font=f_dek, fill=(50, 50, 50))
            ty += u(13)

    # ---- middle row: IN BRIEF (left) + map (right) --------------------
    mid_y = u(386)
    half_w = (W - 2 * MARGIN - GUT) // 2
    f_sec = font(F_SANS_B, 12)
    d.text((MARGIN, mid_y), "IN BRIEF", font=f_sec, fill=INK)
    d.line([(MARGIN, mid_y + u(15)), (MARGIN + half_w, mid_y + u(15))],
           fill=INK, width=u(2))
    by = mid_y + u(21)
    for headline, dek in stories.BRIEF:
        f_bh = font(F_SANS_B, 10.5)
        d.text((MARGIN, by), headline, font=f_bh, fill=INK)
        by += u(11)
        f_bd = font(F_SANS, 9.5)
        d.text((MARGIN, by), dek, font=f_bd, fill=(60, 60, 60))
        by += u(10.5)
    map_x = MARGIN + half_w + GUT
    d.text((map_x, mid_y), "WHERE IT HAPPENED", font=f_sec, fill=INK)
    d.line([(map_x, mid_y + u(15)), (W - MARGIN, mid_y + u(15))],
           fill=INK, width=u(2))
    map_box = (map_x, mid_y + u(21), W - MARGIN, mid_y + u(191))
    draw_map(img, map_box, stories.map_pins())
    f_cap = font(F_SANS, 8)
    d.text((map_x, mid_y + u(195)),
           "Pins 1-3 are the lead stories; 4-13 are IN PICTURES. Map: Natural Earth.",
           font=f_cap, fill=GREY)

    # ---- IN PICTURES (5 x 2) -------------------------------------------
    pic_y = u(632)
    d.text((MARGIN, pic_y), "IN PICTURES", font=f_sec, fill=INK)
    d.line([(MARGIN, pic_y + u(15)), (W - MARGIN, pic_y + u(15))],
           fill=INK, width=u(2))
    cell_w = (W - 2 * MARGIN - 4 * GUT) // 5
    cell_h = u(80)
    py = pic_y + u(21)
    for row in range(2):
        for col in range(5):
            pic = stories.PICTURES[row * 5 + col]
            x = MARGIN + col * (cell_w + GUT)
            photo = load_photo(os.path.join(HERE, "leads", pic["id"] + ".webp"),
                               cell_w, cell_h)
            img.paste(photo, (x, py))
            photo_label(d, (x, py, x + cell_w, py + cell_h))
            num = row * 5 + col + 4
            d.ellipse([x + u(4), py + u(4), x + u(20), py + u(20)], fill=RED,
                      outline=(255, 255, 255), width=u(2))
            f_n = font(F_SANS_B, 9)
            d.text((x + u(8), py + u(5)), str(num), font=f_n,
                   fill=(255, 255, 255))
            ty = py + cell_h + u(4)
            f_c = font(F_SANS_B, 8.5)
            cap = f"{num}. {pic['headline']}"
            for ln in wrap(d, cap, f_c, cell_w)[:2]:
                d.text((x, ty), ln, font=f_c, fill=INK)
                ty += u(10)
        py += cell_h + u(26)

    # ---- THE REST OF THE DAY (headline only, 4 x 8) --------------------
    grid_y = u(872)
    d.text((MARGIN, grid_y), "THE REST OF THE DAY", font=f_sec, fill=INK)
    d.line([(MARGIN, grid_y + u(15)), (W - MARGIN, grid_y + u(15))],
           fill=INK, width=u(2))
    gcol_w = (W - 2 * MARGIN - 3 * GUT) // 4
    gy = grid_y + u(21)
    for r in range(8):
        for c in range(4):
            headline = stories.GRID[r * 4 + c]
            x = MARGIN + c * (gcol_w + GUT)
            f_g = fit_text(d, headline, font(F_SANS_B, 8), gcol_w, 7)
            d.text((x, gy), headline, font=f_g, fill=INK)
        gy += u(12)

    # ---- footer ---------------------------------------------------------
    d.line([(MARGIN, u(995)), (W - MARGIN, u(995))], fill=RULE, width=u(1))
    f_f = font(F_SANS, 8)
    foot = ("All stories verified from BBC, Reuters, AP, AFP, Al Jazeera, CNBC, "
            "Yonhap — Sunday 29 November 2026. Photos are AI illustrations.")
    tw = d.textlength(foot, font=f_f)
    d.text(((W - tw) / 2, u(1000)), foot, font=f_f, fill=GREY)

    out = img.resize((1024, 1024), Image.LANCZOS)
    out_path = os.path.join(HERE, "entry.png")
    out.save(out_path, optimize=True, compress_level=9)
    size = os.path.getsize(out_path)
    if size > 1024 * 1024:
        pal = out.convert("P", palette=Image.ADAPTIVE, colors=256)
        pal.save(out_path, optimize=True)
        size = os.path.getsize(out_path)
        print("quantized to palette PNG to fit 1 MiB")
    print("wrote", out_path, size, "bytes")


if __name__ == "__main__":
    main()
