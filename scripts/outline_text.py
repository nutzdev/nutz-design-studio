#!/usr/bin/env python3
"""Make a hand-off copy of an SVG with live text converted to paths.

    python scripts/outline_text.py art.svg -o art.outlined.svg

Keep the live-text file as the master. Send the outlined copy to people who do not
have the fonts. HarfBuzz does the shaping, so Tamil and other complex scripts keep
their correct vowel signs and conjuncts.

Handles <text> with x, y, font-*, letter-spacing, text-anchor and <tspan> children that
set their own x or y, or carry on inline. Not handled: textPath, rotate, vertical text.
Needs: fonttools, uharfbuzz.
"""
import argparse
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parent))
import font_kit  # noqa: E402

SVG = "http://www.w3.org/2000/svg"
NS = "{%s}" % SVG
INHERIT = ("font-family", "font-size", "font-weight", "font-style", "letter-spacing", "text-anchor", "fill")


def px(v, default=0.0):
    m = re.match(r"\s*([-+]?[\d.]+)\s*(px)?\s*$", str(v)) if v is not None else None
    if v is not None and not m and str(v) != "normal":
        raise SystemExit(f"Only px or unitless lengths are supported, got {v!r}")
    return float(m.group(1)) if m else default


def props(el, base):
    out = dict(base)
    style = dict(p.split(":", 1) for p in el.get("style", "").split(";") if ":" in p)
    for k in INHERIT:
        v = el.get(k) or style.get(k, "").strip()
        if v:
            out[k] = v
    return out


def run_path(text, p, x, y):
    """(path data, advance) for one run starting at x, y."""
    size = px(p.get("font-size"), 16)
    wt = {"normal": 400, "bold": 700}.get(p.get("font-weight", "400")) or float(p["font-weight"])
    track = px(p.get("letter-spacing"))
    font, k, rows = font_kit.shape(text, p.get("font-family", ""), wt, size, p.get("font-style", "normal"))
    d, cx = [], 0.0
    f = lambda v: f"{v:.2f}".rstrip("0").rstrip(".")
    for i, (gid, cluster, adv, ox, oy) in enumerate(rows):
        if gid == 0:
            raise SystemExit(f"Missing glyph in {p.get('font-family')} for {text!r}")
        for op, pts in font_kit.glyph_ops(font, gid):
            d.append(op + " ".join(f"{f(x + cx + (a + ox) * k)},{f(y - (b + oy) * k)}" for a, b in pts))
        cx += adv * k
        if i + 1 == len(rows) or rows[i + 1][1] != cluster:
            cx += track
    return "".join(d), cx


def outline(text_el, base):
    p = props(text_el, base)
    x, y = px(text_el.get("x")), px(text_el.get("y"))
    chunks = [[]]                                      # an anchor applies to a whole chunk
    pos = [x, y]

    def add(s, pr, nx=None, ny=None, dx=0, dy=0):
        if nx is not None or ny is not None:
            chunks.append([])
            pos[0], pos[1] = nx if nx is not None else pos[0], ny if ny is not None else pos[1]
        pos[1] += dy
        s = re.sub(r"\s+", " ", s or "")
        if s:
            chunks[-1].append((s, pr, pos[0], pos[1], dx))
    add(text_el.text, p)
    for ts in text_el:
        if ts.tag != NS + "tspan":
            raise SystemExit(f"Unsupported element inside <text>: {ts.tag}")
        q = props(ts, p)
        add(ts.text, q, px(ts.get("x")) if ts.get("x") else None, px(ts.get("y")) if ts.get("y") else None, px(ts.get("dx")), px(ts.get("dy")))
        add(ts.tail, p)
    out = []
    for ch in chunks:
        if not ch:
            continue
        ch[0] = (ch[0][0].lstrip(),) + ch[0][1:]
        ch[-1] = (ch[-1][0].rstrip(),) + ch[-1][1:]
        ch = [c for c in ch if c[0]]
        if not ch:
            continue
        total = sum(run_path(s, q, 0, 0)[1] + dx for s, q, _, _, dx in ch)
        cur = ch[0][2] - {"middle": total / 2, "end": total}.get(p.get("text-anchor"), 0)
        for s, q, _, cy, dx in ch:
            d, adv = run_path(s, q, cur + dx, cy)
            cur += adv + dx
            if d:
                out.append((d, q.get("fill")))
    return out


def convert(src, dst):
    ET.register_namespace("", SVG)
    ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")
    tree = ET.parse(src)
    count = 0

    def walk(el, base):
        nonlocal count
        here = props(el, base)
        for i, c in enumerate(list(el)):
            if c.tag == NS + "text":
                g = ET.Element(NS + "g", {"aria-label": re.sub(r"\s+", " ", "".join(c.itertext())).strip()})
                for k in ("id", "transform", "opacity", "clip-path"):
                    if c.get(k):
                        g.set(k, c.get(k))
                for d, fill in outline(c, here):
                    ET.SubElement(g, NS + "path", {"d": d, **({"fill": fill} if fill else {})})
                g.tail = c.tail
                el[i] = g
                count += 1
            else:
                walk(c, here)
    walk(tree.getroot(), {})
    tree.write(dst, encoding="utf-8", xml_declaration=False)
    return count


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("svg")
    ap.add_argument("-o", "--out", required=True)
    a = ap.parse_args()
    if Path(a.out).resolve() == Path(a.svg).resolve():
        sys.exit("Refusing to overwrite the live-text master. Choose another output name.")
    print(f"{a.out}  text elements outlined: {convert(a.svg, a.out)}")
