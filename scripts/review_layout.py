#!/usr/bin/env python3
"""Measure the rendered design: clipped type, colliding type, contrast, margins, carousel consistency.

    python scripts/review_layout.py art.svg --margin 60
    python scripts/review_layout.py slide-*.svg --margin 72 --carousel
    python scripts/review_layout.py art.svg --allow-overlap letters-no

It finds measurable faults only. It cannot judge an idea or a drawing, so look at the PNG too.
Text whose id starts with "decor" is treated as decoration and skipped. Text inside a group whose
id starts with "lettering" is type used as drawing: its letters may touch each other and be
overlapped, and contrast is taken against the main background colour. Judge that by eye.

Needs: playwright with Chromium, pillow, numpy.
"""
import argparse
import io
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from render import browser, open_page, page_html, viewbox  # noqa: E402

JS = """() => [...document.querySelectorAll('svg text')].map((t, i) => {
  const r = t.getBoundingClientRect(), c = getComputedStyle(t);
  const m = t.getScreenCTM(), b = t.getBBox();
  // ink box from canvas metrics: the em box alone would flag tight but clean leading
  const x = document.createElement('canvas').getContext('2d');
  x.font = `${c.fontStyle} ${c.fontWeight} ${c.fontSize} ${c.fontFamily}`;
  x.letterSpacing = c.letterSpacing === 'normal' ? '0px' : c.letterSpacing;
  const k = x.measureText(t.textContent.trim()), one = t.children.length === 0 && m.b === 0;
  const y = parseFloat(t.getAttribute('y') || 0) * m.d + m.f;
  const top = one ? y - k.actualBoundingBoxAscent * m.d : r.top, bot = one ? y + k.actualBoundingBoxDescent * m.d : r.bottom;
  const lt = t.closest('g[id^="lettering"]');
  return {lettering: lt ? lt.id : null, id: t.id || 'text ' + (i + 1), text: t.textContent.trim().slice(0, 40), fill: c.fill, opacity: +c.opacity,
    size: parseFloat(c.fontSize) * Math.abs(m.d || 1), weight: +c.fontWeight, family: c.fontFamily,
    box: [r.left, top, r.right, bot]};
}).filter(t => t.text)"""


def lum(c):
    c = [v / 255 for v in c[:3]]
    c = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]


def ratio(a, b):
    a, b = sorted((lum(a), lum(b)), reverse=True)
    return (a + .05) / (b + .05)


def rgb(s):
    import re
    v = re.findall(r"[\d.]+", s)
    return tuple(float(x) for x in v[:3]) if s.startswith("rgb") and len(v) >= 3 else None


def review(b, path, margin=0, allow=()):
    import numpy as np
    from PIL import Image
    svg = Path(path).read_text(encoding="utf-8")
    _, _, w, h = viewbox(svg)
    page = open_page(b, page_html(svg, w, h), w, h)
    texts = [t for t in page.evaluate(JS) if not t["id"].startswith("decor")]
    page.add_style_tag(content="svg text{visibility:hidden!important}")
    bg = np.asarray(Image.open(io.BytesIO(page.screenshot())).convert("RGB")).astype(float)
    page.close()
    err, warn = [], []
    for t in texts:
        x0, y0, x1, y1 = t["box"]
        name = f"{t['id']} \"{t['text']}\""
        if x0 < -.5 or y0 < -.5 or x1 > w + .5 or y1 > h + .5:
            if t["id"] not in allow:
                err.append(f"clipped by the canvas: {name}")
            continue
        if margin and t["id"] not in allow:
            tol = max(2, t["size"] * .08)          # optical margins may hang slightly
            if min(x0, y0, w - x1, h - y1) < margin - tol:
                err.append(f"inside the {margin:g}px margin: {name} (nearest edge {min(x0, y0, w-x1, h-y1):.0f}px)")
        small = t["size"] * 1080 / min(w, h)
        if small < 20:
            warn.append(f"small type, {t['size']:.0f}px: {name}")
        c = rgb(t["fill"])
        patch = bg[max(0, int(y0)):int(y1) + 1, max(0, int(x0)):int(x1) + 1].reshape(-1, 3)
        if c and len(patch):
            cols, n = np.unique((patch // 4 * 4 + 2).astype(int), axis=0, return_counts=True)
            keep = n > len(patch) * .02            # ignore antialiased edges
            worst = ratio(c, cols[n.argmax()]) if t["lettering"] else min(ratio(c, k) for k in cols[keep])
            t["contrast"] = round(worst, 2)
            large = small >= 32 or (small >= 25 and t["weight"] >= 700)
            need = 3 if large else 4.5
            if worst < need:
                err.append(f"contrast {worst:.1f}:1, needs {need}:1: {name}")
            if keep.sum() > 1 and not t["lettering"]:
                main = cols[keep][n[keep].argmax()]
                far = [k for k in cols[keep] if abs(k - main).max() > 40]
                if far:
                    warn.append(f"type crosses more than one background colour: {name}")
    for i, a in enumerate(texts):
        for c in texts[i + 1:]:
            if a["lettering"] and a["lettering"] == c["lettering"]:
                continue
            A, B = a["box"], c["box"]
            ox, oy = min(A[2], B[2]) - max(A[0], B[0]), min(A[3], B[3]) - max(A[1], B[1])
            if ox > 1 and oy > 1 and not {a["id"], c["id"]} & set(allow):
                # Same column, neighbouring baselines: ink boxes may touch without the letters touching
                (warn if oy < min(a["size"], c["size"]) * .3 else err).append(
                    f"type boxes overlap by {oy:.0f}px: {a['id']} and {c['id']}")
    return {"file": str(path), "size": [w, h], "errors": err, "warnings": warn, "texts": texts, "_bg": bg}


def carousel(reps):
    """Cross-slide checks. Needs three or more text-bearing slides to say much."""
    import numpy as np
    from PIL import Image
    err, warn = [], []
    if len({tuple(r["size"]) for r in reps}) > 1:
        err.append("slides have different dimensions")
    left = [min(t["box"][0] for t in r["texts"]) for r in reps if r["texts"]]
    if left and max(left) - min(left) > 12:
        err.append(f"left text margin drifts between {min(left):.0f}px and {max(left):.0f}px")
    fams = [{t["family"].split(",")[0].strip("'\" ") for t in r["texts"]} for r in reps if r["texts"]]
    if fams and len(set().union(*fams)) > 3:
        warn.append("more than three typefaces across the set")
    th = [np.asarray(Image.fromarray(r["_bg"].astype("uint8")).convert("L").resize((24, 30))).astype(float).ravel() for r in reps]
    for i in range(len(th)):
        for j in range(i + 1, len(th)):
            if th[i].std() < 1 or th[j].std() < 1:
                continue
            c = abs(np.corrcoef(th[i], th[j])[0, 1])
            if c > .92:
                warn.append(f"slides {i+1} and {j+1} have nearly the same composition (r={c:.2f})")
    return err, warn


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("svg", nargs="+")
    ap.add_argument("--margin", type=float, default=0)
    ap.add_argument("--carousel", action="store_true")
    ap.add_argument("--allow-overlap", nargs="*", default=[], help="text ids that collide or bleed on purpose")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    try:
        with browser() as b:
            reps = [review(b, f, a.margin, a.allow_overlap) for f in a.svg]
    except (ImportError, RuntimeError) as e:
        sys.exit(f"Layout review needs Chromium ({e}).\n  pip install playwright && playwright install chromium\n"
                 "Until then, check the PNG by eye for clipped type, overlaps and contrast, and say the review was manual.")
    sets = carousel(reps) if a.carousel else ([], [])
    for r in reps:
        r.pop("_bg")
    bad = any(r["errors"] for r in reps) or bool(sets[0])
    if a.json:
        print(json.dumps({"files": reps, "carousel": {"errors": sets[0], "warnings": sets[1]}}, indent=2, ensure_ascii=False))
    else:
        for r in reps:
            low = min((t["contrast"] for t in r["texts"] if "contrast" in t), default=None)
            print(f"{'FAIL' if r['errors'] else 'warn' if r['warnings'] else 'ok  '}  {r['file']}  text={len(r['texts'])}"
                  + (f"  lowest_contrast={low}" if low else ""))
            for x in r["errors"]:
                print("      error:", x)
            for x in r["warnings"]:
                print("      warning:", x)
        if a.carousel:
            print("carousel:", "FAIL" if sets[0] else "ok")
            for x in sets[0] + sets[1]:
                print("     ", x)
    sys.exit(bad)


if __name__ == "__main__":
    main()
