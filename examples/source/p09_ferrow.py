"""09 Manufacturing infographic. Mode: corporate and professional.
Idea: follow one pour. Every ribbon width is drawn to scale: 0.4 px per kilogram."""
from common import *

PAPER, INK, HOT, WARM, STEEL, GREY = "#ECEDEA", "#1A1D21", "#F2651D", "#B8431E", "#34566F", "#5A6066"
K = .4                                            # px per kg
IN, OUT, REMELT, LOST = 1000, 860, 110, 30
assert IN == OUT + REMELT + LOST
d = Doc(1080, 1350, "Where a tonne of steel goes", "Flow diagram to scale. Of 1,000 kg poured, 860 kg ships as parts, 110 kg returns to the furnace and 30 kg is lost.")
d.background(PAPER)
x0, x1 = 100, 100 + IN * K
wR, wL = REMELT * K, LOST * K
with d.group("flow-to-scale"):
    d.path(rect(x0, 420, IN * K, 250), HOT, id="poured-1000kg")
    d.path(rect(x0, 670, (IN - REMELT) * K, 230), WARM, id="cut-890kg")
    d.path(rect(x0, 900, OUT * K, 140), STEEL, id="finished-860kg")
    a, r = x1 - wR, 40                            # remelt strip turns right, then climbs back to the ladle
    d.path(f"M{n(a)},669V690A{r+wR},{r+wR} 0 0 0 {n(a+r+wR)},{n(690+r+wR)}H900A{r+wR},{r+wR} 0 0 0 {n(900+r+wR)},690V452H{900+r}V690A{r},{r} 0 0 1 900,{690+r}H{n(a+r+wR)}A{r},{r} 0 0 1 {n(a+wR)},690V669Z", HOT, id="remelt-110kg")
    m = 900 + r + wR / 2
    d.path(poly([(m - 46, 456), (m, 396), (m + 46, 456)]), HOT, id="remelt-arrow")
    e = x0 + OUT * K                              # lost strip peels off to the right and breaks into dust
    d.path(f"M{n(e+wL)},899V930A24,24 0 0 0 {n(e+wL+24)},954H590V966H{n(e+wL+24)}A36,36 0 0 1 {n(e)},930V899Z", GREY, id="lost-30kg")
    d.path("".join(circle(x, y, r) for x, y, r in ((602, 948, 5), (612, 966, 6), (622, 952, 4), (606, 982, 4), (628, 972, 3))), GREY, id="dust")
with d.group("ladle"):
    d.path(f"M{x0-30},262H{x1+30}L{x1},424H{x0}Z", INK, id="ladle-body")
    d.path(rect(x0 - 44, 246, IN * K + 88, 30), STEEL, id="ladle-rim")
    d.path(rect(x0, 412, IN * K, 14), HOT, id="ladle-lip")
with d.group("finished-parts"):
    y, parts = 1128, []
    gear = "".join(poly([(196 + 62 * math.cos(t - .2), y + 62 * math.sin(t - .2)), (196 + 82 * math.cos(t - .11), y + 82 * math.sin(t - .11)), (196 + 82 * math.cos(t + .11), y + 82 * math.sin(t + .11)), (196 + 62 * math.cos(t + .2), y + 62 * math.sin(t + .2))]) for t in [k * math.pi / 5 for k in range(10)])
    d.path(gear + circle(196, y, 66), STEEL, id="gear"); d.path(circle(196, y, 25), PAPER, id="gear-bore")
    d.path(circle(368, y, 78), INK, id="flange"); d.path(circle(368, y, 32), PAPER, id="flange-bore")
    d.path("".join(circle(368 + 55 * math.cos(t), y + 55 * math.sin(t), 9) for t in [k * math.pi / 3 for k in range(6)]), PAPER, id="flange-bolt-holes")
    d.path(poly([(476, y + 78), (476, y - 78), (534, y - 78), (534, y + 24), (636, y + 24), (636, y + 78)]), STEEL, id="bracket")
    d.path(circle(505, y - 38, 14) + circle(596, y + 51, 14), PAPER, id="bracket-holes")
with d.group("typography"):
    B = "Bricolage Grotesque"
    d.lines(64, 118, ["Where a tonne", "of steel goes"], 86, .98, INK, B, 700, id="headline", tracking=-.03)
    d.text(130, 574, "1,000 kg", 82, INK, B, 700, id="value-in", tracking=-.03); d.text(133, 616, "poured", 34, INK, B, 600, id="label-in")
    d.text(596, 640, "110 kg", 60, INK, B, 700, id="value-remelt", tracking=-.03); d.text(598, 678, "trimmed and remelted", 28, INK, B, 600, id="label-remelt")
    d.text(130, 970, "860 kg", 74, PAPER, B, 700, id="value-out", tracking=-.03); d.text(132, 1010, "shipped as parts", 30, PAPER, B, 600, id="label-out")
    d.text(652, 956, "30 kg", 60, INK, B, 700, id="value-lost", tracking=-.03); d.text(654, 994, "lost as scale and dust", 28, INK, B, 600, id="label-lost")
    d.text(64, 1290, "Ferrow Castings", 32, INK, B, 700, id="brand"); d.text(1016, 1290, "Ribbon widths to scale. Sample data.", 24, GREY, B, 500, id="note", anchor="end")
save(d, "09-manufacturing-steel-flow")
