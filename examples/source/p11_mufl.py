"""11 Typography-led advertising creative. Mode: brutalist editorial.
Idea: break NOISE after NO, then push a foam ear plug into the O."""
from common import *

ACID, INK, PINK, DEEP = "#E2FF3B", "#2A1AD0", "#FF5E9E", "#E01F6E"
d = Doc(1080, 1350, "Noise, plugged", "The word NOISE in enormous black letters, broken as NO and ISE, with a pink foam ear plug pushed into the letter O.")
d.screen = ("plug",)
d.background(ACID)
B = "Bricolage Grotesque"
X, W = 72, 936
s1, s2 = font_kit.fit("NO", W, B, 800, tracking_em=-.05), font_kit.fit("ISE", W, B, 800, tracking_em=-.03)
y1 = 60 + s1 * .7
with d.group("lettering-noise"):
    d.text(X - 18, y1, "NO", s1, INK, B, 800, id="letters-no", tracking=-.05)
    d.text(X - 18, y1 + 30 + s2 * .7, "ISE", s2, INK, B, 800, id="letters-ise", tracking=-.03)
# Counter of the O, measured from the real glyph so the plug fits it
font, k, rows = font_kit.shape("NO", B, 800, s1)
ox = X - 18 + rows[0][2] * k - .05 * s1
cx0, cy0, cx1, cy1 = min(font_kit.contours(font, rows[1][0], k, ox, y1), key=lambda b: b[2] - b[0])
cx, cy, rx, ry = (cx0 + cx1) / 2, (cy0 + cy1) / 2, (cx1 - cx0) / 2 + 3, (cy1 - cy0) / 2 + 3
with d.group("ear-plug"):
    dx, dy = -150, 96                             # the plug sticks out towards the reader
    E = lambda x, y, a, b: f"M{n(x-a)},{n(y)}A{n(a)},{n(b)} 0 0 1 {n(x+a)},{n(y)}A{n(a)},{n(b)} 0 0 1 {n(x-a)},{n(y)}Z"
    d.path(E(cx, cy, rx * 1.1, ry * 1.06), DEEP, id="plug-in-counter")
    pts = [(cx + u * dx + rx * math.cos(a), cy + u * dy + ry * math.sin(a)) for u in (0, 1) for a in [i * math.pi / 180 for i in range(360)]]
    n_ = (-dy, dx)
    hi = max(range(360), key=lambda i: pts[i][0] * n_[0] + pts[i][1] * n_[1]); lo = min(range(360), key=lambda i: pts[i][0] * n_[0] + pts[i][1] * n_[1])
    d.path(poly([pts[hi], pts[hi + 360], pts[lo + 360], pts[lo]]), DEEP, id="plug-shaft")
    d.path(E(cx + dx, cy + dy, rx, ry), PINK, id="plug-end")
with d.group("typography"):
    d.lines(X, 1214, ["Soft foam.", "Hard stop."], 60, 1.0, INK, B, 800, id="headline", tracking=-.03)
    d.text(1080 - X, 1274, "Mufl ear plugs", 40, INK, B, 800, id="brand", anchor="end", tracking=-.02)
save(d, "11-typographic-noise")
