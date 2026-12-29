#!/usr/bin/env python3
"""Static checks on an SVG master: is it valid, genuinely vector and pleasant to edit?

    python scripts/validate_svg.py art.svg [more.svg] [--size 1080x1350] [--strict] [--json]

Errors fail the run. Warnings are judgement calls; --strict makes them fail too.
Needs fonttools only for glyph-coverage checks. Rendered checks are in review_layout.py.
"""
import argparse
import json
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parent))

NS = "{http://www.w3.org/2000/svg}"
SHAPES = {"path", "rect", "circle", "ellipse", "line", "polyline", "polygon", "text", "use"}
ARGS = {"M": 2, "L": 2, "H": 1, "V": 1, "C": 6, "S": 4, "Q": 4, "T": 2, "A": 7, "Z": 0}
AUTO_ID = re.compile(r"^(path|g|rect|circle|ellipse|text|tspan|layer|group|shape|vector|svg|use|frame)[-_ ]?\d*$", re.I)
NUM = re.compile(r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?")
MAX_SEGMENTS = 400


def arc_numbers(body):
    """Count arc arguments. The two flags are single digits and may be packed, as in '5 5 0 0110 10'."""
    k, pos = 0, 0
    while True:
        pos = re.compile(r"[\s,]*").match(body, pos).end()
        if pos >= len(body):
            return k
        m = (re.compile("[01]") if k % 7 in (3, 4) else NUM).match(body, pos)
        if not m:
            return None
        k, pos = k + 1, m.end()


def path_problem(d):
    """None if the path data parses, else a reason. Also returns the segment count."""
    segs, first = 0, True
    pos = 0
    for m in re.finditer(r"([MmLlHhVvCcSsQqTtAaZz])([^MmLlHhVvCcSsQqTtAaZz]*)", d):
        if d[pos:m.start()].strip(" ,\t\r\n"):
            return f"unexpected text {d[pos:m.start()]!r}", segs
        pos = m.end()
        cmd, body = m.group(1).upper(), m.group(2)
        if first and cmd != "M":
            return "does not start with a move command", segs
        first = False
        if cmd == "A":
            k = arc_numbers(body)
            if k is None or k == 0 or k % 7:
                return "malformed arc", segs
            segs += k // 7
            continue
        if NUM.sub("", body).strip(" ,\t\r\n"):
            return f"bad number near {cmd}{body[:24]!r}", segs
        k, need = len(NUM.findall(body)), ARGS[cmd]
        if (need == 0 and k) or (need and (k == 0 or k % need)):
            return f"{cmd} has {k} numbers, expected a multiple of {need}", segs
        segs += k // need if need else 0
    if first:
        return "empty path", segs
    if d[pos:].strip():
        return "trailing text", segs
    return None, segs


def check(path, size=None):
    err, warn, info = [], [], {}
    raw = Path(path).read_text(encoding="utf-8")
    try:
        root = ET.fromstring(raw)
    except ET.ParseError as e:
        return [f"not well-formed XML: {e}"], [], {}
    if root.tag != NS + "svg":
        return ["root element is not an SVG in the SVG namespace"], [], {}

    vb = root.get("viewBox")
    if not vb:
        err.append("no viewBox, so the artwork will not scale")
    else:
        v = [float(x) for x in re.split(r"[\s,]+", vb.strip())]
        info["size"] = f"{v[2]:g}x{v[3]:g}"
        if v[2] <= 0 or v[3] <= 0:
            err.append("viewBox has zero or negative size")
        if size and (abs(v[2] - size[0]) > .01 or abs(v[3] - size[1]) > .01):
            err.append(f"viewBox is {v[2]:g}x{v[3]:g}, expected {size[0]:g}x{size[1]:g}")
        try:
            w, h = float(root.get("width", v[2])), float(root.get("height", v[3]))
            if abs(w / h - v[2] / v[3]) > .005:
                err.append("width and height do not match the viewBox ratio")
        except ValueError:
            pass

    parent = {c: p for p in root.iter() for c in p}
    counts, ids, nodes, unnamed, defs = {}, {}, 0, 0, set()
    for el in root.iter():
        if not isinstance(el.tag, str):
            continue
        tag = el.tag.replace(NS, "")
        counts[tag] = counts.get(tag, 0) + 1
        i = el.get("id")
        if i:
            if i in ids:
                err.append(f"duplicate id '{i}'")
            ids[i] = tag
            if AUTO_ID.match(i):
                unnamed += 1
        if tag == "g" and not i and len(el):
            unnamed += 1
        for k, val in el.attrib.items():
            if k.endswith("href") and not val.startswith("#") and tag != "a":
                err.append(f"external or embedded reference in <{tag}>: {val[:40]}")
            if k.lower().startswith("on"):
                err.append(f"script handler {k} on <{tag}>")
            for ref in re.findall(r"url\(\s*['\"]?#([^)'\"]+)", val):
                defs.add(ref)
            if k.endswith("href") and val.startswith("#"):
                defs.add(val[1:])
        if tag == "path":
            problem, segs = path_problem(el.get("d", ""))
            nodes += segs
            if problem:
                err.append(f"broken path {i or '(no id)'}: {problem}")
            elif segs > MAX_SEGMENTS and not (i or "").startswith("grain"):
                warn.append(f"path {i or '(no id)'} has {segs} segments; simplify it so it can be edited")
    for bad, why in (("image", "raster image: this is not vector artwork"), ("foreignObject", "foreignObject does not import into Illustrator or Figma"),
                     ("script", "script inside artwork")):
        if counts.get(bad):
            err.append(why)
    for r in sorted(defs - set(ids)):
        err.append(f"reference to missing id '{r}'")

    shapes = sum(counts.get(s, 0) for s in SHAPES)
    grads = counts.get("linearGradient", 0) + counts.get("radialGradient", 0)
    info.update(shapes=shapes, groups=counts.get("g", 0), path_segments=nodes, text=counts.get("text", 0),
                filters=counts.get("filter", 0), gradients=grads, kilobytes=round(len(raw.encode()) / 1024, 1))
    if not shapes:
        err.append("no shapes")
    if shapes > 5 and not counts.get("g"):
        warn.append("nothing is grouped; group characters, props, type and background")
    if unnamed:
        warn.append(f"{unnamed} groups or ids are unnamed or auto-named")
    if counts.get("filter", 0) > 2:
        warn.append(f"{counts['filter']} filters; most editors rasterise them")
    if grads > 4:
        warn.append(f"{grads} gradients; check that each one does a job")
    if root.find(NS + "title") is None:
        warn.append("no <title>, so screen readers get nothing")

    try:
        import font_kit
        for t in root.iter(NS + "text"):
            fam, el = None, t
            while el is not None and not fam:
                fam = el.get("font-family")
                el = parent.get(el)
            words = "".join(t.itertext())
            if not fam or not words.strip():
                continue
            miss = font_kit.missing_glyphs(fam, words, float(re.sub(r"\D", "", t.get("font-weight", "400")) or 400), t.get("font-style", "normal"))
            if miss is None:
                warn.append(f"font '{fam}' is not in the registry; coverage unchecked")
            elif miss:
                err.append(f"'{fam}' has no glyphs for {' '.join(miss)}")
            sp = t.get("letter-spacing")
            if sp and re.search(r"[\u0600-\u06ff\u0900-\u0dff]", words) and float(re.sub(r"[^\d.-]", "", sp) or 0):
                err.append(f"letter-spacing on joined or clustered script: {words[:20]}")
    except ImportError:
        info["fonts"] = "unchecked (install fonttools)"
    return list(dict.fromkeys(err)), list(dict.fromkeys(warn)), info


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("svg", nargs="+")
    ap.add_argument("--size")
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    size = tuple(float(x) for x in a.size.lower().split("x")) if a.size else None
    bad, rep = False, []
    for f in a.svg:
        e, w, info = check(f, size)
        bad |= bool(e) or (a.strict and bool(w))
        rep.append({"file": f, "errors": e, "warnings": w, "info": info})
        if not a.json:
            print(f"{'FAIL' if e else 'warn' if w else 'ok  '}  {f}  " + " ".join(f"{k}={v}" for k, v in info.items()))
            for x in e:
                print("      error:", x)
            for x in w:
                print("      warning:", x)
    if a.json:
        print(json.dumps(rep, indent=2, ensure_ascii=False))
    sys.exit(bad)


if __name__ == "__main__":
    main()
