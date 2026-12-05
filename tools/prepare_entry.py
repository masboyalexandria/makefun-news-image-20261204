#!/usr/bin/env python3
"""Prepare entry.png for make.fun news-image-20261204 (Friday 4 December 2026).

The base artwork was generated with an image model. Two generated icons were
misleading (a tank under the train headline, and a wrong island map for
Papua), so this script covers those two icon bands with clean panels and
draws corrected flat icons deterministically, then resizes the 1600x1600
source to exactly 1024x1024 and writes an optimised PNG under 1 MiB.
All text comes from the generated artwork and is left untouched.

Usage: python3 tools/prepare_entry.py <generated.png> entry.png
"""

import sys

from PIL import Image, ImageDraw

BG = (247, 245, 240)
INK = (20, 20, 20)
GREY = (120, 120, 120)
LIGHT = (215, 215, 215)


def draw_papua(draw: ImageDraw.ImageDraw) -> None:
    # Cover the generated island icons in the Papua panel.
    draw.rectangle([960, 745, 1405, 935], fill=BG)
    # New Guinea outline (elongated island, Vogelkop head in the west).
    pts = [
        (985, 842), (1015, 790), (1070, 778), (1100, 806), (1150, 796),
        (1215, 782), (1275, 780), (1325, 796), (1378, 840), (1335, 856),
        (1260, 850), (1200, 870), (1135, 856), (1080, 872), (1020, 860),
    ]
    draw.polygon(pts, fill=LIGHT, outline=INK, width=4)
    # Tent markers for the displaced camps.
    for cx, cy in [(1165, 830), (1235, 822), (1295, 832)]:
        draw.polygon([(cx - 13, cy + 10), (cx, cy - 10), (cx + 13, cy + 10)],
                     outline=INK, width=3)


def draw_train(draw: ImageDraw.ImageDraw) -> None:
    # Cover the generated tank icon in the Kim panel.
    draw.rectangle([120, 1105, 745, 1270], fill=BG)
    # Hills either side of the bridge.
    draw.polygon([(120, 1245), (120, 1190), (230, 1170), (300, 1245)], fill=GREY)
    draw.polygon([(560, 1245), (640, 1170), (745, 1190), (745, 1245)], fill=GREY)
    # Bridge deck and piers.
    draw.rectangle([140, 1218, 725, 1228], fill=INK)
    for px in (300, 430, 560):
        draw.rectangle([px, 1228, px + 12, 1252], fill=INK)
    # Two carriages and a locomotive.
    for x0, x1 in [(150, 315), (330, 540)]:
        draw.rectangle([x0, 1158, x1, 1212], fill=LIGHT, outline=INK, width=4)
        for wx in range(x0 + 14, x1 - 18, 34):
            draw.rectangle([wx, 1172, wx + 20, 1192], outline=INK, width=3)
    draw.rectangle([555, 1168, 700, 1212], fill=GREY, outline=INK, width=4)
    draw.rectangle([640, 1148, 690, 1168], fill=GREY, outline=INK, width=4)
    draw.rectangle([565, 1178, 600, 1196], outline=INK, width=3)
    # Wheels.
    for cx in (180, 285, 365, 505, 590, 665):
        draw.ellipse([cx - 11, 1206, cx + 11, 1228], outline=INK, width=4)
    # Smoke puffs.
    for cx, cy, r in [(665, 1128, 9), (688, 1116, 12), (715, 1106, 15)]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GREY, width=3)


def main() -> int:
    src, dst = sys.argv[1], sys.argv[2]
    img = Image.open(src).convert("RGB")
    if img.size != (1600, 1600):
        raise SystemExit(f"expected 1600x1600 source, got {img.size}")
    draw = ImageDraw.Draw(img)
    draw_papua(draw)
    draw_train(draw)
    img = img.resize((1024, 1024), Image.LANCZOS)
    img.save(dst, format="PNG", optimize=True)
    import os
    if os.path.getsize(dst) > 1048576:
        img.quantize(colors=256).save(dst, format="PNG", optimize=True)
    print(f"wrote {dst}: {img.size[0]}x{img.size[1]}, {os.path.getsize(dst)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
