#!/usr/bin/env python3
"""Small geometry kit for building clean, editable SVG illustration.

Everything returns path data made of a few cubic Beziers, so the result stays
easy to edit by hand in Illustrator, Figma or Inkscape. It draws forms, not
finished characters: posture, clothing and composition are decided per brief.

    from vector_kit import Doc, limb, blob, hand, head, spline
    d = Doc(1080, 1350, "Poster title", "What the picture shows")
    with d.group("character-weaver"):
        d.path(limb([(300, 500), (420, 700), (380, 900)], [70, 50, 30]), "#223", id="arm-left")
    d.save("poster.svg")

Standard library only.
"""
import colorsys
import math
import random
import re
from contextlib import contextmanager
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr


def n(v):
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


def pt(p):
    return f"{n(p[0])},{n(p[1])}"


# ---------------------------------------------------------------- curves

def _handles(pts, closed, tension):
    m = len(pts)
    out = []
    for i in range(m if closed else m - 1):
        p0 = pts[(i - 1) % m] if closed or i else pts[0]
        p1, p2 = pts[i], pts[(i + 1) % m]
        p3 = pts[(i + 2) % m] if closed or i + 2 < m else p2
        # chord-length limits stop the curve overshooting next to a short segment
        d = math.dist(p1, p2)

        def tan(a, b):
            v = (b[0] - a[0], b[1] - a[1])
            ln = math.hypot(*v) or 1
            return v[0] / ln, v[1] / ln
        t1, t2 = tan(p0, p2), tan(p1, p3)
        k = d * tension
        out.append(((p1[0] + t1[0] * k, p1[1] + t1[1] * k), (p2[0] - t2[0] * k, p2[1] - t2[1] * k), p2))
    return out


def spline(pts, closed=False, tension=0.36, move=True):
    """Smooth path through the points. tension 0.25 is tight, 0.45 is loose."""
    segs = _handles(pts, closed, tension)
    d = f"M{pt(pts[0])}" if move else ""
    d += "".join(f"C{pt(a)} {pt(b)} {pt(c)}" for a, b, c in segs)
    return d + ("Z" if closed else "")


def poly(pts):
    return "M" + "L".join(pt(p) for p in pts) + "Z"


def _sample(pts, per):
    """Points and unit tangents along the spline through pts, plus position in node units."""
    out = []
    p = pts[0]
    segs = _handles(pts, False, 0.36)
    for i, (a, b, c) in enumerate(segs):
        for j in range(per + (i == len(segs) - 1)):
            t = j / per
            u = 1 - t
            xy = tuple(u**3 * p[k] + 3*u*u*t * a[k] + 3*u*t*t * b[k] + t**3 * c[k] for k in (0, 1))
            dv = [3*u*u * (a[k] - p[k]) + 6*u*t * (b[k] - a[k]) + 3*t*t * (c[k] - b[k]) for k in (0, 1)]
            ln = math.hypot(*dv) or 1
            out.append((xy, (dv[0] / ln, dv[1] / ln), i + t))
        p = c
    return out


def limb(pts, widths, per=2, start="round", end="round"):
    """Tapered tube along a spline: arms, legs, necks, hoses, ribbons, stems.

    pts     centre-line nodes; 3 to 5 is usually enough for a limb
    widths  full width at each node (or one number)
    start, end  "round" or "flat"
    """
    if isinstance(widths, (int, float)):
        widths = [widths] * len(pts)
    left, right = [], []
    for (x, y), (tx, ty), u in _sample(pts, per):
        i = min(int(u), len(widths) - 2)
        f = u - i
        f = f * f * (3 - 2 * f)
        w = (widths[i] * (1 - f) + widths[i + 1] * f) / 2
        left.append((x + ty * w, y - tx * w))
        right.append((x - ty * w, y + tx * w))
    right.reverse()

    def cap(p, q, kind):
        r = math.dist(p, q) / 2
        return f"A{n(r)},{n(r)} 0 0 1 {pt(q)}" if kind == "round" and r > 0.4 else f"L{pt(q)}"
    return (f"M{pt(left[0])}" + spline(left, move=False) + cap(left[-1], right[0], end)
            + spline(right, move=False) + cap(right[-1], left[0], start) + "Z")


def _rails(pts, widths, per=2):
    """(point, normal, width, u) along a limb, for drawing on top of it."""
    if isinstance(widths, (int, float)):
        widths = [widths] * len(pts)
    for (x, y), (tx, ty), u in _sample(pts, per):
        i = min(int(u), len(widths) - 2)
        f = u - i
        f = f * f * (3 - 2 * f)
        yield (x, y), (ty, -tx), widths[i] * (1 - f) + widths[i + 1] * f, u


def limb_line(pts, widths, offset, u0=0, u1=99, per=2):
    """Open path running along a limb. offset -0.5 and 0.5 are its two edges."""
    return spline([(x + nx * w * offset, y + ny * w * offset)
                   for (x, y), (nx, ny), w, u in _rails(pts, widths, per) if u0 <= u <= u1])


def limb_bands(pts, widths, count, u0=0, u1=None, duty=0.5, per=60):
    """Cross stripes that follow a limb: sleeves, socks, cuffs. One compound path."""
    r = list(_rails(pts, widths, per))
    u1 = len(pts) - 1 if u1 is None else u1
    r = [q for q in r if u0 - 1e-6 <= q[3] <= u1 + 1e-6]
    pos = [0.0]                                   # arc length, so stripes stay evenly spaced
    for q0, q1 in zip(r, r[1:]):
        pos.append(pos[-1] + math.dist(q0[0], q1[0]))
    step, out = pos[-1] / count, []
    for i in range(count):
        a, b = i * step, (i + duty) * step
        seg = [q for q, s in zip(r, pos) if a - 1e-6 <= s <= b + 1e-6]
        if len(seg) < 2:
            continue
        seg = [seg[0], seg[len(seg) // 2], seg[-1]] if len(seg) > 2 else seg
        L = [(p[0] + m[0] * w / 2, p[1] + m[1] * w / 2) for p, m, w, _ in seg]
        R = [(p[0] - m[0] * w / 2, p[1] - m[1] * w / 2) for p, m, w, _ in reversed(seg)]
        out.append(f"M{pt(L[0])}{spline(L, move=False)}L{pt(R[0])}{spline(R, move=False)}Z")
    return "".join(out)


def blob(cx, cy, rx, ry, seed=1, nodes=7, wobble=0.12, rot=0):
    """Irregular closed form. Same seed, same shape."""
    r = random.Random(seed)
    pts = []
    for i in range(nodes):
        a = 2 * math.pi * (i + r.uniform(-0.18, 0.18)) / nodes
        k = 1 + r.uniform(-wobble, wobble)
        x, y = rx * k * math.cos(a), ry * k * math.sin(a)
        c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        pts.append((cx + x * c - y * s, cy + x * s + y * c))
    return spline(pts, True, 0.34)


def leaf(x, y, length, angle, width=0.42, bend=0.12):
    """Pointed leaf growing from (x, y). angle in degrees, 0 = right, -90 = up."""
    f = place(x, y, angle, length)
    w, b = width / 2, bend
    return (f"M{pt(f(0, 0))}C{pt(f(.2, -w*1.3 + b))} {pt(f(.7, -w*1.2 + b))} {pt(f(1, b))}"
            f"C{pt(f(.72, w*.9 + b))} {pt(f(.25, w*1.1 + b))} {pt(f(0, 0))}Z")


def arc_ring(cx, cy, r0, r1, a0, a1):
    """Annular sector; angles in degrees, clockwise from the right."""
    P = lambda r, a: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
    big = int(abs(a1 - a0) > 180)
    d = f"M{pt(P(r1, a0))}A{n(r1)},{n(r1)} 0 {big} 1 {pt(P(r1, a1))}"
    if r0 <= 0:
        return d + f"L{pt((cx, cy))}Z"
    return d + f"L{pt(P(r0, a1))}A{n(r0)},{n(r0)} 0 {big} 0 {pt(P(r0, a0))}Z"


def circle(cx, cy, r):
    return f"M{pt((cx - r, cy))}A{n(r)},{n(r)} 0 0 1 {pt((cx + r, cy))}A{n(r)},{n(r)} 0 0 1 {pt((cx - r, cy))}Z"


def rect(x, y, w, h):
    return f"M{pt((x, y))}H{n(x + w)}V{n(y + h)}H{n(x)}Z"


# ---------------------------------------------------------------- grain

def outline_points(d, per=8):
    """Flatten absolute path data (as written by this kit) to polygons."""
    polys, cur, p, start = [], [], (0, 0), (0, 0)
    for cmd, body in re.findall(r"([MLHVCAZ])([^MLHVCAZ]*)", d):
        v = [float(x) for x in re.findall(r"-?\d*\.?\d+", body)]
        if cmd == "M":
            if len(cur) > 2:
                polys.append(cur)
            p = start = (v[0], v[1])
            cur = [p]
            v = v[2:]
            cmd = "L"
        if cmd == "L":
            for i in range(0, len(v), 2):
                p = (v[i], v[i + 1])
                cur.append(p)
        elif cmd == "H":
            p = (v[-1], p[1])
            cur.append(p)
        elif cmd == "V":
            p = (p[0], v[-1])
            cur.append(p)
        elif cmd == "C":
            for i in range(0, len(v), 6):
                a, b, c = (v[i], v[i+1]), (v[i+2], v[i+3]), (v[i+4], v[i+5])
                for j in range(1, per + 1):
                    t = j / per
                    u = 1 - t
                    cur.append(tuple(u**3*p[k] + 3*u*u*t*a[k] + 3*u*t*t*b[k] + t**3*c[k] for k in (0, 1)))
                p = c
        elif cmd == "A":
            for i in range(0, len(v), 7):
                rx, ry, _, big, sweep, x, y = v[i:i+7]          # rotation is not used by this kit
                x1, y1, x2, y2 = p[0] / rx, p[1] / ry, x / rx, y / ry
                q = math.dist((x1, y1), (x2, y2)) / 2
                k = max(1, q)
                h = math.sqrt(max(0, k * k - q * q)) / (q or 1)
                sg = 1 if big != sweep else -1
                cx, cy = (x1 + x2) / 2 - sg * h * (y2 - y1) / 2, (y1 + y2) / 2 + sg * h * (x2 - x1) / 2
                a0, a1 = math.atan2(y1 - cy, x1 - cx), math.atan2(y2 - cy, x2 - cx)
                if sweep and a1 <= a0:
                    a1 += 2 * math.pi
                if not sweep and a1 >= a0:
                    a1 -= 2 * math.pi
                m = max(4, int(abs(a1 - a0) * 6))
                cur += [((cx + k * math.cos(a0 + (a1 - a0) * j / m)) * rx, (cy + k * math.sin(a0 + (a1 - a0) * j / m)) * ry) for j in range(1, m + 1)]
                p = (x, y)
        elif cmd == "Z":
            p = start
    if len(cur) > 2:
        polys.append(cur)
    return polys


class Form:
    """Filled silhouette of a path, for asking whether a point is inside and how deep in shadow it is."""

    def __init__(self, d, step=2.0, canvas=None):
        # (w, h) or (x0, y0, x1, y1): shapes cut by the page get no shadow there
        self.canvas = (0, 0, *canvas) if canvas and len(canvas) == 2 else canvas
        polys = outline_points(d)
        xs, ys = [q[0] for g in polys for q in g], [q[1] for g in polys for q in g]
        self.x0, self.y0, self.x1, self.y1, self.step = min(xs), min(ys), max(xs), max(ys), step
        self.W, self.H = int((self.x1 - self.x0) / step) + 1, int((self.y1 - self.y0) / step) + 1
        self.mask = bytearray(self.W * self.H)
        for r in range(self.H):                                 # scanline fill, nonzero rule
            y, hits = self.y0 + (r + .5) * step, []
            for g in polys:
                for (ax, ay), (bx, by) in zip(g, g[1:] + g[:1]):
                    if (ay <= y) != (by <= y):
                        hits.append((ax + (y - ay) * (bx - ax) / (by - ay), 1 if by > ay else -1))
            hits.sort()
            wind = 0
            for (xa, w), (xb, _) in zip(hits, hits[1:]):
                wind += w
                if wind:
                    i, j = max(0, int((xa - self.x0) / step + .5)), min(self.W, int((xb - self.x0) / step + .5))
                    if j > i:
                        self.mask[r * self.W + i:r * self.W + j] = b"\x01" * (j - i)
        edge = sum(math.dist(p, q) for g in polys for p, q in zip(g, g[1:] + g[:1]))
        self.area = sum(self.mask) * step * step
        self.thickness = 2 * self.area / (edge or 1)            # about the width of a limb, the radius of a disc

    def inside(self, x, y):
        i, j = int((x - self.x0) / self.step), int((y - self.y0) / self.step)
        return x >= self.x0 and y >= self.y0 and i < self.W and j < self.H and self.mask[j * self.W + i]

    def shadow(self, x, y, reach, n_=14):
        """1 at the shadow edge, falling to 0 at the distance of reach."""
        for k in range(1, n_ + 1):
            u, v = x + reach[0] * k / n_, y + reach[1] * k / n_
            if self.canvas and not (self.canvas[0] <= u <= self.canvas[2] and self.canvas[1] <= v <= self.canvas[3]):
                return 0
            if not self.inside(u, v):
                return 1 - (k - 1) / n_
        return 0


def _speck(x, y, size, rnd):
    a, z = rnd.random() * 6.28, size * rnd.uniform(.55, 1.15)
    c, s = math.cos(a) * z, math.sin(a) * z
    return f"M{x:.1f},{y:.1f}l{c:.1f},{s:.1f} {-s*.8:.1f},{c*.8:.1f} {-c*.9:.1f},{-s*.7:.1f}Z"


def grain(d, reach, density=.55, size=2.4, seed=1, falloff=1.6):
    """Speckled shading that follows a form, as one real vector path. No filter, no bitmap.

    d        path data of the shape to shade
    reach    (dx, dy) from the light towards the shadow. Specks gather on the edge that lies
             in that direction and thin out over this distance.
    density  0 to 1 at the edge
    size     speck size in canvas units: 2 to 3 at 1080 px reads as risograph or spray grain
    """
    f, rnd, out = d if isinstance(d, Form) else Form(d), random.Random(seed), []
    for _ in range(int((f.x1 - f.x0) * (f.y1 - f.y0) * density / (size * size))):
        x, y = f.x0 + rnd.random() * (f.x1 - f.x0), f.y0 + rnd.random() * (f.y1 - f.y0)
        if f.inside(x, y) and rnd.random() < f.shadow(x, y, reach) ** falloff:
            out.append(_speck(x, y, size, rnd))
    return "".join(out)


def ink(d, amount=.06, size=2.2, seed=3):
    """Even flecks, as if the paper shows through a printed area. Fill it with the paper colour."""
    f, rnd = d if isinstance(d, Form) else Form(d), random.Random(seed)
    pts = ((f.x0 + rnd.random() * (f.x1 - f.x0), f.y0 + rnd.random() * (f.y1 - f.y0))
           for _ in range(int((f.x1 - f.x0) * (f.y1 - f.y0) * amount / (size * size))))
    return "".join(_speck(x, y, size, rnd) for x, y in pts if f.inside(x, y))


def halftone(d, reach, pitch=11, angle=45, strength=1.0):
    """Printed dot screen that grows towards the shadow edge. One vector path."""
    f, out = d if isinstance(d, Form) else Form(d), []
    c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    cx, cy = (f.x0 + f.x1) / 2, (f.y0 + f.y1) / 2
    m = int(math.hypot(f.x1 - f.x0, f.y1 - f.y0) / 2 / pitch) + 1
    for i in range(-m, m + 1):
        for j in range(-m, m + 1):
            x, y = cx + (i * c - j * s) * pitch, cy + (i * s + j * c) * pitch
            r = pitch * .62 * strength * f.shadow(x, y, reach) ** .7
            if r > .7 and all(f.inside(x + u * r, y + v * r) for u, v in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                out.append(circle(x, y, r))
    return "".join(out)


def family(colour):
    """(shade, light) for a colour. The shade turns in hue and gets richer, so it never goes grey:
    yellow to orange, orange to red, pink to magenta, sky to cobalt, mint to teal."""
    r, g, b = (int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    deg = h * 360
    turn = -20 if 15 <= deg < 75 else 24 if 75 <= deg < 200 else 14 if 200 <= deg < 235 else -4 if 235 <= deg < 290 else -12
    pale = l > .85
    dark = ((deg + turn) % 360 / 360, max(.12, l * (.88 if pale else .74)), min(1, s * 1.1))
    pale_ = ((deg - turn * .4) % 360 / 360, l + (1 - l) * .5, s)
    return tuple("#" + "".join(f"{round(v * 255):02X}" for v in colorsys.hls_to_rgb(*c)) for c in (dark, pale_))


# ---------------------------------------------------------------- body parts

def place(x, y, angle=0, scale=1, flip=False):
    """Local-to-canvas transform as a function, so output needs no nested transforms."""
    c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    k = -1 if flip else 1
    return lambda u, v: (x + scale * (u * c - k * v * s), y + scale * (u * s + k * v * c))


# Finger centre lines in hand units: wrist at (0, 0), pointing along +x, thumb on the -y side.
_HANDS = {
    "open": [[(.42, -.2), (.7, -.3), (.98, -.36)], [(.46, -.07), (.78, -.1), (1.12, -.1)],
             [(.45, .07), (.76, .1), (1.06, .16)], [(.4, .2), (.66, .28), (.9, .4)],
             [(.12, -.14), (.3, -.42), (.5, -.62)]],
    "flat": [[(.4, -.1), (.8, -.1), (1.18, -.05)], [(.4, 0), (.8, .01), (1.22, .05)],
             [(.4, .1), (.75, .12), (1.1, .15)], [(.14, -.1), (.36, -.3), (.62, -.36)]],
    "point": [[(.4, -.14), (.8, -.17), (1.22, -.16)], [(.42, .02), (.62, .02), (.56, .14)],
              [(.36, .14), (.54, .16), (.46, .26)], [(.16, -.12), (.36, -.3), (.58, -.3)]],
    "grip": [[(.36, -.16), (.6, -.12), (.52, .08)], [(.34, 0), (.58, .04), (.46, .2)],
             [(.28, .14), (.46, .2), (.32, .3)], [(.14, -.12), (.34, -.32), (.56, -.26)]],
    "drop": [[(.4, -.1), (.7, -.04), (.9, .2)], [(.42, 0), (.7, .1), (.84, .34)],
             [(.38, .1), (.6, .22), (.7, .44)], [(.12, -.1), (.36, -.24), (.6, -.14)]],
}


def hand(x, y, angle, size=60, pose="open", flip=False):
    """Hand as one compound path. (x, y) is the wrist; poses: open flat point grip drop."""
    f = place(x, y, angle, size, flip)
    parts = [limb([f(-.06, 0), f(.2, 0), f(.44, .01)], [size * .36, size * .5, size * .46])]
    for finger in _HANDS[pose]:
        parts.append(limb([f(*p) for p in finger], [size * .21, size * .19, size * .14]))
    return "".join(parts)


def shoe(x, y, angle, size=100, flip=False):
    """Side view of a soft shoe. (x, y) is the ankle; toes point along +x, sole towards +y.
    Returns (upper path, sole path)."""
    f = place(x, y, angle, size / 100, flip)
    P = lambda *ps: " ".join(pt(f(*p)) for p in ps)
    up = (f"M{P((-24, -14))}C{P((-10, -8), (8, -8), (24, -14))}C{P((34, 6), (58, 12), (84, 18))}"
          f"C{P((98, 22), (100, 32), (98, 38))}L{P((-30, 38))}C{P((-34, 20), (-28, 2), (-24, -14))}Z")
    sole = f"M{P((-32, 36))}L{P((99, 36))}C{P((102, 44), (96, 50), (88, 50))}L{P((-24, 50))}C{P((-32, 50), (-34, 42), (-32, 36))}Z"
    return up, sole


def head(x, y, size=100, tilt=0, flip=False):
    """Simplified profile with neck, facing right. (x, y) is the base of the neck.
    size is roughly chin to crown. Returns (skin path, f) where f maps head units to canvas."""
    c, s = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
    k = size / 100
    m = -1 if flip else 1
    f = lambda u, v: (x + m * k * (u * c - v * s), y + k * (u * s + v * c))
    P = lambda *ps: " ".join(pt(f(*p)) for p in ps)
    d = (f"M{P((-22, 14))}C{P((-20, -8), (-33, -20), (-36, -46))}C{P((-41, -82), (-16, -103), (9, -102))}"
         f"C{P((29, -101), (39, -87), (40, -70))}C{P((41, -62), (47, -55), (53, -46))}"
         f"C{P((55, -42), (50, -40), (44, -40))}C{P((46, -34), (45, -32), (42, -31))}"
         f"C{P((45, -28), (44, -24), (40, -22))}C{P((42, -11), (32, -5), (18, -9))}"
         f"C{P((13, -4), (13, 4), (16, 14))}Z")
    return d, f


_HAIR = {
    # Head units, facing right. Each is a closed spline drawn over the skull.
    "crop": [(38, -76), (30, -98), (8, -112), (-22, -106), (-42, -84), (-42, -56), (-32, -38), (-24, -52), (-12, -58), (-8, -74), (10, -84)],
    "bob": [(38, -78), (26, -102), (0, -114), (-34, -102), (-52, -70), (-54, -34), (-46, -8), (-18, -10), (-6, -34), (-6, -62), (12, -82)],
    "bun": [(38, -78), (28, -100), (4, -110), (-20, -108), (-34, -124), (-60, -122), (-68, -98), (-52, -82), (-42, -66), (-34, -44), (-20, -56), (-8, -72), (12, -84)],
    "long": [(38, -78), (26, -102), (-2, -114), (-38, -98), (-54, -60), (-60, -10), (-78, 40), (-50, 62), (-24, 34), (-16, -10), (-8, -56), (12, -82)],
    "curls": [(40, -80), (40, -104), (18, -118), (-4, -126), (-30, -118), (-52, -104), (-60, -78), (-54, -54), (-36, -40), (-22, -52), (-10, -62), (-2, -78), (18, -84)],
    "quiff": [(36, -74), (54, -100), (40, -124), (6, -120), (-24, -108), (-42, -84), (-40, -54), (-30, -42), (-24, -60), (-8, -76), (14, -84)],
}


def hair(f, style="crop"):
    """Hair to sit on a head() result; pass the mapping function it returned."""
    return spline([f(*p) for p in _HAIR[style]], True, 0.36)


def happy_face(d, f, deep, blush="#FF5C93", size=100, id="face"):
    """Smile, happy eye, eyebrow and speckled blush for a head() profile."""
    k = size / 100
    with d.group(id):
        x, y = f(22, -36)
        d.path(grain(circle(x, y, 13 * k), (0, 18 * k), .5, max(1.2, 1.4 * k), 4, .8), blush, id=f"grain-{id}-blush")
        for name, pts, w in (("eye", ((20, -57), (27, -62), (34, -57)), 3.4), ("eyebrow", ((17, -69), (26, -74), (35, -71)), 2.7)):
            d.line(spline([f(*q) for q in pts]), deep, round(w * k, 1), id=f"{id}-{name}")
        P = lambda *ps: " ".join(pt(f(*q)) for q in ps)
        d.path(f"M{P((24, -31))}C{P((30, -30), (37, -31), (43, -34))}C{P((42, -22), (28, -18), (24, -31))}Z", "#FFFFFF", id=f"{id}-smile")


# ---------------------------------------------------------------- document

class Doc:
    """Minimal SVG writer: named groups, flat fills, live text, accessible title."""

    def __init__(self, w, h, title, desc="", bleed=0):
        self.w, self.h, self.bleed = w, h, bleed
        self.title, self.desc = title, desc
        self.out, self.defs, self.level = [], [], 1
        self.page = (0, 0, w, h)                                # the page in current drawing coordinates

    def raw(self, s):
        self.out.append("  " * self.level + s)

    @staticmethod
    def _attrs(kw):
        return "".join(f" {k.rstrip('_').replace('_', '-')}={quoteattr(n(v) if isinstance(v, float) else str(v))}"
                       for k, v in kw.items() if v is not None)

    @contextmanager
    def group(self, id, **kw):
        self.raw(f"<g id={quoteattr(id)}{self._attrs(kw)}>")
        self.level += 1
        yield self
        self.level -= 1
        self.raw("</g>")

    def zoom_out(self, scale=.85, anchor=None, id="artwork"):
        """Shrink everything drawn until zoom_end(), to give the scene air. anchor is the point that stays put:
        the ground line under the feet, or the page edge that a shape runs off. Shapes that leave the page on
        another side must be drawn long enough to still reach it."""
        ax, ay = anchor or (self.w / 2, self.h / 2)
        self.raw(f'<g id="{id}" transform="translate({n(ax * (1 - scale))} {n(ay * (1 - scale))}) scale({scale:g})">')
        self.level += 1
        self.page = (ax - ax / scale, ay - ay / scale, ax + (self.w - ax) / scale, ay + (self.h - ay) / scale)

    def zoom_end(self):
        self.level -= 1
        self.raw("</g>")
        self.page = (0, 0, self.w, self.h)

    def path(self, d, fill="none", **kw):
        self.raw(f"<path{self._attrs({'id': kw.pop('id', None)})} d=\"{d}\"{self._attrs({'fill': fill, **kw})}/>")

    def shaded(self, d, fill, id, shade="auto", reach=None, light=None, density=.55, size=2.4, seed=1, screen=False):
        """A flat shape with speckled shadow, and optional speckled light on the opposite edge.

        shade="auto" and light="auto" take their colours from family(fill). Without reach, the light
        comes from the top left and the depth follows the thickness of the form.
        screen=True uses a halftone dot screen instead of specks.
        """
        auto = family(fill)
        shade, light = (auto[0] if shade == "auto" else shade), (auto[1] if light == "auto" else light)
        with self.group(id):
            self.path(d, fill, id=f"{id}-fill")
            f = Form(d, canvas=self.page)
            if reach is None:
                t = max(5, min(150, f.thickness * .8))
                reach = (t * .75, t * .66)
            if shade:
                body = halftone(f, reach, pitch=size * 4.4) if screen else grain(f, reach, density, size, seed)
                if body:
                    self.path(body, shade, id=f"grain-{id}-shade")
            if light:
                body = grain(f, (-reach[0] * .7, -reach[1] * .7), density * .6, size, seed + 50)
                if body:
                    self.path(body, light, id=f"grain-{id}-light")

    def line(self, d, stroke, width, **kw):
        """Open stroke with round ends."""
        self.path(d, "none", stroke=stroke, stroke_width=width,
                  **{"stroke_linecap": "round", "stroke_linejoin": "round", **kw})

    def background(self, fill, id="background"):
        b = self.bleed
        self.raw(f'<rect id="{id}" x="{n(-b)}" y="{n(-b)}" width="{n(self.w + 2*b)}" height="{n(self.h + 2*b)}" fill="{fill}"/>')

    def clip(self, id, d):
        self.defs.append(f'<clipPath id="{id}"><path d="{d}"/></clipPath>')
        return f"url(#{id})"

    def text(self, x, y, s, size, fill, family, weight=400, tracking=0, id=None, anchor=None, style=None, lang=None, **kw):
        """One line of live text. tracking in em; keep it 0 for Tamil and other joined scripts."""
        a = {"id": id, "x": n(x), "y": n(y), "font-family": family, "font-size": n(size), "font-weight": weight,
             "letter-spacing": n(tracking * size) if tracking else None, "text-anchor": anchor,
             "font-style": style, "xml:lang": lang, "fill": fill, **kw}
        self.raw(f"<text{self._attrs(a)}>{escape(s)}</text>")

    def lines(self, x, y, rows, size, leading, fill, family, weight=400, id=None, **kw):
        """Several lines with hand-chosen breaks. leading is a multiple of size."""
        for i, r in enumerate(rows):
            self.text(x, y + i * size * leading, r, size, fill, family, weight, id=f"{id}-{i+1}" if id else None, **kw)

    def svg(self):
        head_ = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n(self.w)} {n(self.h)}" '
                 f'width="{n(self.w)}" height="{n(self.h)}" role="img" aria-labelledby="art-title art-desc">\n'
                 f'  <title id="art-title">{escape(self.title)}</title>\n  <desc id="art-desc">{escape(self.desc)}</desc>\n')
        if self.defs:
            head_ += "  <defs>\n" + "".join(f"    {x}\n" for x in self.defs) + "  </defs>\n"
        return head_ + "\n".join(self.out) + "\n</svg>\n"

    def save(self, path):
        Path(path).write_text(self.svg(), encoding="utf-8")
        return path
