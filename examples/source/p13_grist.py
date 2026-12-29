"""13 Coffee poster in two inks. Mode: brutalist editorial with line drawing.
Idea: the word is the weight. MONDAY bends the bar and somebody has to lift it."""
from common import *

PAPER, INK = "#B8F5D8", "#DE0F4C"
d = Doc(1080, 1350, "Monday, lifted", "A squatting weightlifter holds up a bending barbell. The load is the word MONDAY in giant letters.")
d.background(PAPER)
F, S = "Big Shoulders", font_kit.fit("MONDAY", 810, "Big Shoulders", 900, tracking_em=.012)
bar = lambda x: 500 + 150 * abs((x - 540) / 540) ** 2.1
W = 15


def outlined(path, id, fill=PAPER):
    d.path(path, fill, id=id, stroke=INK, stroke_width=W, stroke_linejoin="round")


d.zoom_out(.9, (540, 1130))
with d.group("lifter", transform="translate(0 -56)"):
    for sgn, side in ((-1, "left"), (1, "right")):
        X = lambda v: 540 + sgn * v
        outlined(limb([(X(84), 926), (X(196), 946), (X(196), 1060), (X(168), 1148)], [130, 116, 92, 62]), f"{side}-leg")
        d.path(limb([(X(168), 1118), (X(168), 1160)], [84, 82], start="flat", end="flat"), INK, id=f"{side}-sock")
        d.path(f"M{n(X(128))},1204C{n(X(120))},1166 {n(X(150))},1146 {n(X(190))},1152C{n(X(240))},1162 {n(X(290))},1172 {n(X(292))},1204Z", INK, id=f"{side}-shoe")
    d.path("M424,868C460,890 620,890 656,868C700,890 740,898 762,892C772,940 764,990 746,1008C680,1014 600,1016 560,1006C548,1002 532,1002 520,1006C480,1016 400,1014 334,1008C316,990 308,940 318,892C340,898 380,890 424,868Z", INK, id="shorts")
    outlined("M432,704C470,684 494,690 508,716C524,738 556,738 572,716C586,690 610,684 648,704C668,770 664,826 652,880C610,900 470,900 428,880C416,826 412,770 432,704Z", "vest")
    for sgn, side in ((-1, "left"), (1, "right")):
        X = lambda v: 540 + sgn * v
        outlined(limb([(X(112), 748), (X(214), 664), (X(168), bar(X(168)) + 26)], [84, 74, 52]), f"{side}-arm")
    outlined(circle(540, 652, 66), "head")
    d.path("M474,650C462,590 500,566 540,566C580,566 618,590 606,650C590,622 566,616 540,616C514,616 490,622 474,650Z", INK, id="hair")
    d.line("M504,646L526,656L504,666M576,646L554,656L576,666", INK, 9, id="squeezed-eyes")
    d.line("M516,694C524,684 532,700 540,690C548,682 556,700 564,690", INK, 8, id="gritted-mouth")
with d.group("barbell", transform="translate(0 -56)"):
    d.line(spline([(x, bar(x)) for x in (30, 200, 370, 540, 710, 880, 1050)]), INK, 22, id="bar")
    for sgn, side in ((-1, "left"), (1, "right")):
        cx = 540 + sgn * 168
        for i in range(4):
            x = cx - 39 + i * 26
            d.path(limb([(x, bar(x) - 18), (x, bar(x) + 22)], 25), PAPER, id=f"{side}-finger-{i+1}", stroke=INK, stroke_width=9)
with d.group("lettering-as-load", transform="translate(0 -56)"):
    x0 = 540 - font_kit.measure("MONDAY", F, 900, S, .012 * S) / 2
    for i, (ch, x, w) in enumerate(font_kit.letters("MONDAY", F, 900, S, .012 * S)):
        cx = x0 + x + w / 2
        slope = math.degrees(math.atan2(bar(cx + 40) - bar(cx - 40), 80))
        cy = bar(cx) - 15
        d.text(cx, cy, ch, S, INK, F, 900, id=f"letter-{i+1}-{ch.lower()}", anchor="middle", transform=f"rotate({n(slope)} {n(cx)} {n(cy)})")
d.zoom_end()
with d.group("typography"):
    d.text(60, 1290, "Coffee helps.", 78, INK, F, 900, id="headline")
    d.text(1020, 1290, "Grist", 78, INK, F, 900, id="brand", anchor="end")
save(d, "13-two-ink-monday")
