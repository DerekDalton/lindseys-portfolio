#!/usr/bin/env python3
"""Optimize raw product JPEGs into web-ready .webp.

Source raws live in assets/NOW/<Category>/ (gitignored, kept local only).
Output: assets/img/<slug>/<slug>-NN-full.webp  (long edge 1600)

The gallery grid and covers display these full images downscaled by the browser,
which reads far cleaner than a separately-compressed small thumbnail. The lightbox
opens the same file (already cached from the grid).

Uses Pillow with exif_transpose() so EXIF orientation is baked into the pixels
(cwebp does not do this, which left phone shots sideways). Re-run any time new
raws are added.
"""
import os
import sys
from PIL import Image, ImageOps

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SRC = os.path.join(ROOT, "assets", "NOW")
OUT = os.path.join(ROOT, "assets", "img")

# (source folder, output slug), in display order
GALLERIES = [
    ("Foods", "now-foods"),
    ("Supps", "now-supplements"),
    ("Protocol", "protocol"),
    ("Solutions", "now-solutions"),
    ("Pets", "now-pets"),
    ("Sports", "now-sports"),
]

SIZES = {"full": (1600, 90)}
EXTS = (".jpg", ".jpeg", ".png")


def resize_long_edge(im, target):
    """Return a copy resized so the long edge == target (never upscaled)."""
    w, h = im.size
    long_edge = max(w, h)
    if long_edge <= target:
        return im.copy()
    scale = target / long_edge
    return im.resize((round(w * scale), round(h * scale)), Image.LANCZOS)


def main():
    total = 0
    for folder, slug in GALLERIES:
        src_dir = os.path.join(SRC, folder)
        out_dir = os.path.join(OUT, slug)
        os.makedirs(out_dir, exist_ok=True)
        files = sorted(
            f for f in os.listdir(src_dir) if f.lower().endswith(EXTS)
        )
        for i, name in enumerate(files, start=1):
            src = os.path.join(src_dir, name)
            try:
                im = Image.open(src)
                im = ImageOps.exif_transpose(im)  # bake orientation
                im = im.convert("RGB")
            except Exception as e:  # noqa: BLE001
                print(f"  ERROR {src}: {e}", file=sys.stderr)
                continue
            nn = f"{i:02d}"
            for kind, (target, quality) in SIZES.items():
                out = os.path.join(out_dir, f"{slug}-{nn}-{kind}.webp")
                resize_long_edge(im, target).save(
                    out, "WEBP", quality=quality, method=6
                )
            total += 1
        print(f"  {slug}: {len(files)} images")
    print(f"Done. {total} images -> {total} webp files in assets/img/")


if __name__ == "__main__":
    main()
