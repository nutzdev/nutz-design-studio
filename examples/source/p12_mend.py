"""12 Conceptual environmental illustration, no text. Mode: contemporary minimalism.
Idea: a river is the thread. Someone patient is sewing dry, split land back together."""
from common import *

SAND, CLAY, DARK, RIVER, LEAF, INK, SKIN, WHITE = "#FFE9B0", "#FF9A5C", "#C2306B", "#1E7BFF", "#12B76A", "#3A1FA0", "#9A5636", "#FFF8EC"
d = Doc(1600, 1200, "Mending the land", "A figure pulls a giant needle threaded with a blue river, stitching a crack in dry land. Where the stitches hold, small plants grow.")
d.background(SAND)
with d.group("land"):
    d.path("M-20,420C260,380 520,404 800,384C1100,362 1340,396 1620,372V1220H-20Z", CLAY, id="land-surface")
    d.path("M770,384C776,470 756,540 772,620C748,720 700,780 706,880C650,980 610,1080 540,1220H1010C980,1120 930,1060 920,960C868,880 880,800 830,720C842,650 796,600 800,540C786,480 792,430 782,384Z", DARK, id="crack")
d.zoom_out(.88, (800, 1130))
with d.group("river-thread"):
    d.path(limb([(-260, 600), (-60, 520), (150, 474), (330, 560), (520, 500), (690, 470)], [160, 150, 118, 78, 36, 14], end="flat"), RIVER, id="river")
    st = [(690, 470), (860, 486), (676, 580), (900, 610), (640, 716), (944, 752), (600, 866), (1000, 892)]
    d.line("M" + "L".join(pt(p) for p in st), RIVER, 14, id="stitches")
    d.path("".join(circle(x, y, 13) for x, y in st[1:]), DARK, id="stitch-holes")
    d.line(spline([(1000, 892), (1130, 870), (1280, 730), (1340, 540)]), RIVER, 11, id="working-thread")
with d.group("new-growth"):
    for i, (x, y, k) in enumerate(((250, 700, 1.1), (440, 690, .85), (570, 650, .65), (120, 660, .75))):
        d.line(f"M{x},{y}V{y-62*k}", INK, 6 * k, id=f"plant-{i+1}-stem")
        for j, (o, a) in enumerate(((-20, -40), (-26, -140), (-44, -52), (-50, -128), (-60, -90))):
            d.path(leaf(x, y + o * k, 54 * k, a, .5), LEAF, id=f"plant-{i+1}-leaf-{j+1}")
with d.group("character-mender"):
    d.path(limb([(1142, 800), (1230, 850), (1236, 940), (1230, 1020)], [84, 74, 56, 34]), INK, id="far-leg")
    d.path(limb([(1108, 800), (1070, 900), (1096, 1000), (1090, 1080)], [88, 76, 56, 36]), INK, id="near-leg")
    for i, (x, y) in enumerate(((1232, 1022), (1092, 1082))):
        up, so = shoe(x, y, 0, 84); d.path(up, WHITE, id=f"shoe-{i+1}"); d.path(so, DARK, id=f"shoe-{i+1}-sole")
    d.path(limb([(1130, 580), (1190, 690), (1250, 722), (1290, 700)], [58, 52, 38, 26]), SKIN, id="far-arm")
    sk, f = head(1130, 548, 150, -8); d.path(sk, SKIN, id="head")
    d.path("M1052,590C1062,540 1110,512 1158,524C1200,540 1212,600 1204,668C1198,740 1204,790 1212,850C1160,872 1080,868 1032,846C1050,760 1040,680 1052,590Z", WHITE, id="shirt")
    d.path(hair(f, "bun"), INK, id="hair")
    happy_face(d, f, INK, size=150)
with d.group("needle"):
    e = place(1352, 512, -76, 1.12)
    d.path("M" + pt(e(-60, 0)) + "C" + " ".join(pt(e(*p)) for p in ((-60, -22), (40, -20), (330, 0))) + "C" + " ".join(pt(e(*p)) for p in ((40, 20), (-60, 22), (-60, 0))) + "Z", INK, id="needle-body")
    d.path("M" + pt(e(-44, 0)) + "C" + " ".join(pt(e(*p)) for p in ((-40, -10), (0, -8), (14, 0))) + "C" + " ".join(pt(e(*p)) for p in ((0, 8), (-40, 10), (-44, 0))) + "Z", SAND, id="needle-eye")
with d.group("character-hands"):
    d.path(hand(1268, 712, -30, 66, "grip"), SKIN, id="far-hand")
    d.path(limb([(1090, 590), (1132, 706), (1236, 628), (1306, 452), (1388, 356)], [70, 64, 54, 44, 30]), SKIN, id="near-arm")
    d.path(limb([(1090, 590), (1112, 660)], [84, 80]), "#FFDDB0", id="short-sleeve")
    d.path(hand(1382, 360, -42, 78, "grip"), SKIN, id="near-hand")
d.zoom_end()
save(d, "12-environment-mending")
