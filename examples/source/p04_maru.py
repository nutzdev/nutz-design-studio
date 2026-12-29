"""04 Healthcare awareness poster, A4 with bleed. Mode: retro and mid-century modern.
Idea: a calm gardener does not notice the hose swelling behind them. Pressure builds quietly."""
from common import *

GOLD, TEAL, RED, CREAM, INK, SKIN, BLUSH = "#F2B63C", "#1C5D63", "#D93E2B", "#FFF4DF", "#23201F", "#B9724B", "#F4C9AE"
d = Doc(1240, 1754, "Feeling fine isn't a reading", "A person calmly waters a plant while the garden hose behind them swells into a huge red bulge, a picture of high blood pressure without symptoms.", bleed=24)
d.background(GOLD)
hose = [(1300, 520), (1080, 640), (800, 750), (430, 830), (180, 990), (190, 1270), (420, 1370), (700, 1330), (900, 1252)]
hw = [46, 46, 46, 46, 46, 46, 46, 46, 42]
with d.group("ground"):
    d.path(rect(-24, 1530, 1288, 248), TEAL, id="ground-shape")
with d.group("hose"):
    d.path(limb(hose, hw, per=3), TEAL, id="hose-body")
    bulge = [(1090, 636), (800, 750), (500, 814)]
    bw = [46, 330, 46]
    d.path(limb(bulge, bw, per=4), RED, id="pressure-bulge")
    for i, (o, a, b) in enumerate(((-.28, .62, 1.38), (0, .45, 1.55), (.28, .62, 1.38))):
        d.line(limb_line(bulge, bw, o, a, b, per=6), CREAM, 9, id=f"strain-line-{i+1}")
with d.group("character-gardener"):
    d.path(limb([(720, 1380), (716, 1460), (706, 1530)], [54, 44, 32]), SKIN, id="far-leg")
    d.path(limb([(812, 1380), (822, 1460), (818, 1530)], [56, 46, 32]), SKIN, id="near-leg")
    for i, x in enumerate((702, 814)):
        up, sole = shoe(x, 1520, 0, 88)
        d.path(up, INK, id=f"shoe-{i+1}"); d.path(sole, CREAM, id=f"shoe-{i+1}-sole")
    d.path("M724,1112C760,1094 806,1096 836,1118C868,1190 886,1320 902,1420C830,1440 716,1440 640,1420C664,1320 684,1190 724,1112Z", CREAM, id="coat")
    d.path("M676,1290C740,1308 820,1308 880,1288L889,1340C820,1358 734,1358 664,1340Z", TEAL, id="coat-band")
    skin, f = head(778, 1116, 132, 8)
    d.path(skin, SKIN, id="head"); d.path(hair(f, "bob"), INK, id="hair")
    d.line(spline(mapped(f, [(18, -58), (26, -54), (34, -57)])), INK, 4, id="closed-eye")
    d.line(spline(mapped(f, [(28, -27), (34, -26), (40, -30)])), INK, 3.5, id="smile")
    arm = [(784, 1150), (800, 1240), (850, 1284), (906, 1254)]
    d.path(hand(900, 1256, -20, 66, "grip"), SKIN, id="hand")
    d.path(limb(arm, [66, 60, 50, 38], end="flat"), BLUSH, id="sleeve")
with d.group("nozzle-and-water"):
    d.path(limb([(926, 1246), (990, 1226)], [30, 44], start="flat", end="flat"), INK, id="nozzle")
    for i, (dx, dy) in enumerate(((0, 0), (26, -20), (-26, 20))):
        d.line(f"M{1012},{1216+dy*.7}C{1062+dx},{1196+dy} {1096+dx},{1262+dy} {1104+dx},{1352}", CREAM, 7, stroke_dasharray="26 20", id=f"water-{i+1}")
with d.group("plant"):
    d.path(limb([(1112, 1534), (1106, 1470), (1116, 1410)], [16, 13, 9]), INK, id="stem")
    for i, (y, L, a) in enumerate(((1500, 82, -28), (1486, 86, -154), (1446, 66, -40), (1440, 62, -138), (1414, 56, -88))):
        d.path(leaf(1110, y, L, a, .46), TEAL if i % 2 == 0 else INK, id=f"leaf-{i+1}")
with d.group("typography"):
    d.lines(84, 252, ["Feeling fine", "isn’t a reading."], 206, .9, INK, "Instrument Serif", id="headline", tracking=-.02)
    d.lines(84, 1624, ["High blood pressure usually has no symptoms.", "A cuff check takes a few minutes. Ask for one."], 34, 1.3, CREAM, "Instrument Sans", 500, id="support")
    d.text(1156, 1668, "Maru Clinic Trust", 34, CREAM, "Instrument Serif", id="brand", anchor="end")
save(d, "04-healthcare-blood-pressure")
