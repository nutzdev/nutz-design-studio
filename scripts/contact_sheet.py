#!/usr/bin/env python3
"""Put several designs side by side to judge them as a set.

    python scripts/contact_sheet.py slide-*.svg -o sheet.png [--height 700] [--columns 5] [--gap 0]

--gap 0 butts carousel slides together, which shows whether a travelling line meets.
Accepts SVG and PNG. Needs pillow, plus a renderer for SVG.
"""
import argparse
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))


def main():
    from PIL import Image
    import render
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("-o", "--out", required=True)
    ap.add_argument("--height", type=int, default=700)
    ap.add_argument("--columns", type=int, default=0)
    ap.add_argument("--gap", type=int, default=0)
    ap.add_argument("--background", default="#FFFFFF")
    a = ap.parse_args()
    ims = []
    with tempfile.TemporaryDirectory() as t:
        for i, f in enumerate(a.files):
            p = Path(f)
            if p.suffix.lower() == ".svg":
                p = Path(t) / f"{i}.png"
                render.to_png(f, p)
            im = Image.open(p).convert("RGB")
            ims.append(im.resize((round(im.width * a.height / im.height), a.height), Image.LANCZOS))
    cols = a.columns or len(ims)
    rows = [ims[i:i + cols] for i in range(0, len(ims), cols)]
    W = max(sum(i.width for i in r) + a.gap * (len(r) + 1) for r in rows)
    H = len(rows) * a.height + a.gap * (len(rows) + 1)
    sheet = Image.new("RGB", (W, H), a.background)
    y = a.gap
    for r in rows:
        x = a.gap + (W - sum(i.width for i in r) - a.gap * (len(r) + 1)) // 2
        for im in r:
            sheet.paste(im, (x, y))
            x += im.width + a.gap
        y += a.height + a.gap
    sheet.save(a.out, optimize=True)
    print(f"{a.out}  {W}x{H}  images={len(ims)}")


if __name__ == "__main__":
    main()
