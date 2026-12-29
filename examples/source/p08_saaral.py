"""08 Restaurant promotion. Mode: retro and mid-century modern.
Idea: the monsoon cloud rains noodles straight into the bowl. Saaral is Tamil for drizzle."""
from common import *

PLUM, CREAM, NOODLE, JADE, CHILLI, INK, SKIN = "#B0124F", "#FFF8E4", "#FFD43B", "#00A88F", "#FF4A1F", "#8A1248", "#B9683F"
d = Doc(1080, 1350, "Let it pour. Monsoon broths at Saaral.", "A large cream cloud rains wavy noodles into a bowl of broth while a hand with chopsticks catches a few strands.")
d.background("#FF5C9A")
d.zoom_out(.87, (540, 1150))
with d.group("noodle-rain"):
    for i in range(9):
        x = 262 + i * 66
        s = 1
        pts = [(x, 470), (x + 20 * s, 590), (x - 18 * s, 710), (x + 18 * s, 830), (x + (540 - x) * .16, 1010)]
        d.path(limb(pts, 27), NOODLE if i % 3 else CREAM, id=f"noodle-{i+1}")
with d.group("cloud"):
    d.path("M150,520C60,520 24,440 62,372C30,270 130,190 226,216C270,96 440,60 540,136C650,50 830,86 868,210C980,196 1052,290 1010,382C1050,456 1000,524 922,520Z", CREAM, id="cloud-shape")
with d.group("bowl"):
    d.path("M176,964C300,916 780,916 904,964C880,1000 200,1000 176,964Z", CHILLI, id="broth")
    for i, (x, y, r) in enumerate(((286, 951, 11), (372, 944, 12), (706, 943, 12), (800, 952, 10))):
        d.path(circle(x, y, r), JADE, id=f"scallion-{i+1}"); d.path(circle(x, y, r * .45), CREAM, id=f"scallion-{i+1}-core")
    d.path("M150,964H930C926,1120 812,1212 690,1226H390C268,1212 154,1120 150,964Z", JADE, id="bowl-body")
    d.path("M430,1226H650L666,1262H414Z", INK, id="bowl-foot")
    for i in range(7):
        x = 214 + i * 108.7
        k = 1 - abs(i - 3) * .13
        d.path(f"M{n(x)},{n(1010)}C{n(x+30)},{n(1046)} {n(x+30)},{n(1046+34*k)} {n(x)},{n(1056+40*k)}C{n(x-30)},{n(1046+34*k)} {n(x-30)},{n(1046)} {n(x)},{n(1010)}Z", CREAM if i % 2 else NOODLE, id=f"bowl-drop-{i+1}")
with d.group("hand-with-chopsticks"):
    d.path(limb([(1330, 960), (1160, 872), (1010, 760), (936, 724)], [120, 108, 76, 52]), CHILLI, id="sleeve")
    d.path(limb([(966, 742), (930, 722)], [56, 46], start="flat"), SKIN, id="wrist")
    d.path(limb([(1000, 640), (606, 772)], [17, 11]), JADE, id="chopstick-far")
    d.path(hand(934, 724, 200, 104, "grip"), SKIN, id="hand")
    d.path(limb([(1016, 690), (610, 800)], [17, 11]), JADE, id="chopstick-near")
    d.path(limb([(872, 716), (846, 716), (828, 746)], [23, 21, 17]), SKIN, id="index-finger")
d.zoom_end()
with d.group("typography"):
    d.lines(540, 410, ["Let it", "pour."], 124, .92, PLUM, "Young Serif", id="headline", anchor="middle", tracking=-.02)
    d.text(64, 1306, "Saaral Noodle House", 34, "#5A0730", "Young Serif", id="brand")
    d.text(1016, 1306, "Monsoon broths, June to September", 30, "#5A0730", "Bricolage Grotesque", 500, id="support", anchor="end")
save(d, "08-restaurant-monsoon")
