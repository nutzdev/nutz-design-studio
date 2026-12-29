#!/usr/bin/env python3
"""Font registry, coverage checks and text measurement.

Reads assets/fonts/fonts.json. Extra font folders can be added with the
NDS_FONT_DIR environment variable (files are read by their internal family name).

    python scripts/font_kit.py list
    python scripts/font_kit.py measure "Anek Tamil" 800 120 "கேள்வி கேள்"

Needs: fonttools. Measurement and outlining also need: uharfbuzz.
"""
import json
import os
import sys
from functools import lru_cache
from pathlib import Path

FONT_DIR = Path(__file__).resolve().parent.parent / "assets" / "fonts"


@lru_cache(None)
def registry():
    """{family: [{path, style, weight:(min,max), stretch}]}"""
    fams = {}
    data = json.loads((FONT_DIR / "fonts.json").read_text(encoding="utf-8"))
    for fam, info in data["families"].items():
        fams[fam] = [dict(f, path=FONT_DIR / f["file"]) for f in info["files"]]
    extra = os.environ.get("NDS_FONT_DIR")
    if extra:
        from fontTools.ttLib import TTFont
        for p in sorted(Path(extra).glob("**/*.[to]tf")):
            t = TTFont(p, lazy=True)
            fam = t["name"].getDebugName(16) or t["name"].getDebugName(1)
            wt = [t["OS/2"].usWeightClass] * 2
            if "fvar" in t:
                for a in t["fvar"].axes:
                    if a.axisTag == "wght":
                        wt = [a.minValue, a.maxValue]
            ital = "italic" if t["OS/2"].fsSelection & 1 else "normal"
            fams.setdefault(fam, []).append({"path": p, "style": ital, "weight": wt})
    return fams


def find(family, weight=400, style="normal"):
    """Best font file for a CSS-like request, or None if the family is unknown."""
    family = family.split(",")[0].strip().strip("'\"")
    faces = registry().get(family)
    if not faces:
        return None

    def distance(f):
        lo, hi = f["weight"]
        return (f["style"] != style, 0 if lo <= weight <= hi else min(abs(weight - lo), abs(weight - hi)))
    return min(faces, key=distance)


def css():
    """@font-face rules for every registered font, as file:// URLs."""
    out = []
    for fam, faces in registry().items():
        for f in faces:
            lo, hi = f["weight"]
            w = f"{int(lo)}" if lo == hi else f"{int(lo)} {int(hi)}"
            st = f.get("stretch")
            st = f"font-stretch:{st[0]}% {st[1]}%;" if st else ""
            out.append(f"@font-face{{font-family:'{fam}';src:url('{f['path'].resolve().as_uri()}');"
                       f"font-weight:{w};font-style:{f['style']};{st}}}")
    return "\n".join(out)


@lru_cache(None)
def cmap(path):
    from fontTools.ttLib import TTFont
    return frozenset(TTFont(path, lazy=True).getBestCmap())


def missing_glyphs(family, text, weight=400, style="normal"):
    face = find(family, weight, style)
    if face is None:
        return None
    have = cmap(face["path"])
    return sorted({c for c in text if ord(c) not in have and not c.isspace() and c not in "\u200b\u200c\u200d"})


@lru_cache(None)
def _hb_face(path):
    import uharfbuzz as hb
    return hb.Face(hb.Blob.from_file_path(str(path)))


def hb_font(face, weight, size, stretch=100):
    import uharfbuzz as hb
    f = hb.Font(_hb_face(face["path"]))
    axes = {a.tag: a for a in getattr(f.face, "axis_infos", [])}
    want = {"wght": weight, "opsz": size, "wdth": stretch}
    f.set_variations({t: max(axes[t].min_value, min(axes[t].max_value, v)) for t, v in want.items() if t in axes})
    return f


def shape(text, family, weight=400, size=16, style="normal", stretch=100, features=None):
    """HarfBuzz shaping, so Tamil and other complex scripts come out right.

    Returns (font, scale, [(gid, cluster, x_advance, x_offset, y_offset)]) in font units.
    """
    import uharfbuzz as hb
    face = find(family, weight, style)
    if face is None:
        raise ValueError(f"Font family not registered: {family}. Known: {', '.join(registry())}")
    font = hb_font(face, weight, size, stretch)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, features or {})
    rows = [(i.codepoint, i.cluster, p.x_advance, p.x_offset, p.y_offset)
            for i, p in zip(buf.glyph_infos, buf.glyph_positions)]
    return font, size / font.face.upem, rows


def measure(text, family, weight=400, size=16, tracking=0, style="normal", stretch=100):
    """Advance width in px. `tracking` is letter-spacing in px."""
    _, s, rows = shape(text, family, weight, size, style, stretch)
    return sum(r[2] for r in rows) * s + tracking * len({r[1] for r in rows})


def glyph_ops(font, gid):
    """Outline of one glyph as [(op, points)] in font units, y up."""
    import uharfbuzz as hb
    ops = []
    df = hb.DrawFuncs()
    df.set_move_to_func(lambda x, y, c: c.append(("M", [(x, y)])))
    df.set_line_to_func(lambda x, y, c: c.append(("L", [(x, y)])))
    df.set_quadratic_to_func(lambda a, b, x, y, c: c.append(("Q", [(a, b), (x, y)])))
    df.set_cubic_to_func(lambda a, b, e, f, x, y, c: c.append(("C", [(a, b), (e, f), (x, y)])))
    df.set_close_path_func(lambda c: c.append(("Z", [])))
    font.draw_glyph(gid, df, ops)
    return ops


def contours(font, gid, scale, x, y):
    """Canvas bounding box of every contour in a glyph, for fitting art to letterforms."""
    boxes, cur = [], []
    for op, pts in glyph_ops(font, gid):
        if op == "M" and cur:
            boxes.append(cur)
            cur = []
        cur += [(x + p[0] * scale, y - p[1] * scale) for p in pts]
    boxes.append(cur)
    return [(min(p[0] for p in c), min(p[1] for p in c), max(p[0] for p in c), max(p[1] for p in c)) for c in boxes if c]


def letters(text, family, weight=400, size=16, tracking=0, style="normal"):
    """[(cluster text, x offset, width)] so each letter can be moved, tilted or swapped for a drawing.

    Splits by shaped cluster: a Tamil consonant stays with its vowel sign.
    """
    _, s, rows = shape(text, family, weight, size, style)
    out, x = [], 0.0
    starts = sorted({r[1] for r in rows}) + [len(text)]
    for a, b in zip(starts, starts[1:]):
        w = sum(r[2] for r in rows if r[1] == a) * s + tracking
        out.append((text[a:b], x, w))
        x += w
    return out


def fit(text, width, family, weight=400, tracking_em=0, **kw):
    """Largest font size at which `text` is no wider than `width`."""
    lo, hi = 4.0, 4000.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if measure(text, family, weight, mid, tracking_em * mid, **kw) > width:
            hi = mid
        else:
            lo = mid
    return round(lo, 1)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["list"]:
        for fam, faces in registry().items():
            print(f"{fam:22} " + ", ".join(f"{Path(f['path']).name} {f['weight'][0]}-{f['weight'][1]} {f['style']}" for f in faces))
    elif a[:1] == ["measure"] and len(a) == 5:
        print(round(measure(a[4], a[1], int(a[2]), float(a[3])), 1), "px")
    else:
        sys.exit(__doc__)
