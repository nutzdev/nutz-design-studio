"""06 Startup fundraising visual, LinkedIn landscape. Mode: corporate and professional.
Idea: 'runway' taken literally. The founder unrolls it past the edge of the cliff."""
from common import *

PAPER, FOREST, LIME, INK, SKIN, CLAY = "#FFF1CF", "#007F5F", "#D4F03C", "#3A1FB0", "#D28A5C", "#FF5E3A"
d = Doc(1200, 627, "Eighteen months of runway", "A founder pushes a huge roll of airport runway forward, unrolling it past the edge of a cliff.")
d.background(PAPER)
with d.group("cliff"):
    d.path("M-10,474H640C652,500 628,530 640,560C650,590 630,612 634,640H-10Z", FOREST, id="cliff-shape")
d.zoom_out(.9, (0, 490))
with d.group("runway"):
    d.path(poly([(-10, 414), (900, 414), (860, 484), (-10, 484)]), INK, id="runway-surface")
    d.path(poly([(-10, 484), (860, 484), (860, 496), (-10, 496)]), CLAY, id="runway-edge")
    d.path("".join(poly([(x + 8, 445), (x + 72, 445), (x + 66, 455), (x + 2, 455)]) for x in range(-40, 840, 118)), PAPER, id="centre-line")
with d.group("runway-roll"):
    cx, cy, R = 900, 332, 162
    ox, oy = 62, -66
    d.path(limb([(cx, cy), (cx + ox, cy + oy)], 2 * R), INK, id="roll-body")
    d.path(circle(cx, cy, R), CLAY, id="roll-face")
    sp = [(cx + (R - 6 - 6.05 * t) * math.cos(t * .62 + 1.6), cy + (R - 6 - 6.05 * t) * math.sin(t * .62 + 1.6)) for t in range(25)]
    d.line(spline(sp), INK, 12, id="roll-spiral")
    for i, (a, b) in enumerate(((-118, -100), (-84, -66), (-50, -32), (-16, 2))):
        mx, my = cx + ox * .5, cy + oy * .5
        d.path(arc_ring(mx, my, R - 4, R + 5, a, b), PAPER, id=f"roll-centre-line-{i+1}")
with d.group("character-founder"):
    d.path(limb([(560, 318), (520, 380), (430, 404), (392, 446)], [54, 50, 38, 24]), FOREST, id="back-leg")
    up, so = shoe(388, 446, 36, 44); d.path(up, LIME, id="back-shoe"); d.path(so, PAPER, id="back-shoe-sole")
    d.path(limb([(664, 262), (712, 300), (750, 318)], [34, 30, 22]), CLAY, id="far-arm"); d.path(hand(746, 316, 6, 38, "flat"), SKIN, id="far-hand")
    d.path(limb([(560, 318), (624, 366), (590, 416), (566, 446)], [56, 50, 38, 24]), FOREST, id="front-leg")
    up, so = shoe(564, 446, 4, 44); d.path(up, LIME, id="front-shoe"); d.path(so, PAPER, id="front-shoe-sole")
    d.path(spline([(524, 316), (556, 262), (612, 214), (662, 212), (684, 246), (650, 296), (598, 342), (548, 350)], True, .32), CLAY, id="torso")
    s_, f = head(664, 232, 78, 32); d.path(s_, SKIN, id="head"); d.path(hair(f, "quiff"), INK, id="hair"); happy_face(d, f, INK, size=78)
    d.path(limb([(648, 240), (664, 312), (728, 290), (752, 258)], [38, 34, 28, 20]), "#E0431F", id="near-arm"); d.path(hand(750, 260, -30, 38, "flat"), SKIN, id="near-hand")
d.zoom_end()
with d.group("typography"):
    d.lines(56, 104, ["18 months of", "runway, and", "still unrolling."], 64, 1.02, INK, "Bricolage Grotesque", 700, id="headline", tracking=-.02)
    d.text(56, 552, "Our seed round has closed.", 27, PAPER, "Bricolage Grotesque", 500, id="support")
    d.text(56, 590, "Fernwise", 27, LIME, "Bricolage Grotesque", 700, id="brand")
save(d, "06-startup-seed-round")
