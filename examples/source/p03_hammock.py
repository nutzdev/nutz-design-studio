"""03 WhatsApp automation illustration, no text. Mode: hand-crafted illustration.
Idea: two chat bubbles hold up the hammock. The conversation carries the owner while she sleeps."""
from common import *

NIGHT, MINT, MUSTARD, CORAL, CREAM, SKIN, INK, MOSS = "#143C3A", "#BFE3CF", "#F2B134", "#EF6A4C", "#FBF1DE", "#A9623F", "#101C24", "#1D5550"
d = Doc(1600, 900, "Replies while you rest", "At night, a shop owner sleeps in a hammock slung between two giant chat bubbles while small message slips travel along a line above her.")
d.background(NIGHT)
with d.group("scenery"):
    d.path(circle(812, 112, 70), CREAM, id="moon")
    d.path(spline([(-40, 800), (260, 752), (620, 790), (980, 760), (1330, 744), (1660, 790), (1660, 1200), (-40, 1200)], True, .28), MOSS, id="ground")

with d.group("bubble-left"):
    d.path("M62,250C60,140 128,92 236,92C352,90 424,138 424,250L426,420C426,520 372,566 282,574C276,664 238,744 150,806C176,730 176,650 168,570C96,552 60,506 60,420Z", MINT, id="bubble-left-body")
    for i, (y, w) in enumerate(((236, 214), (308, 150), (380, 186))):
        d.path(limb([(140, y), (140 + w / 2, y + (-4, 5, -3)[i]), (140 + w, y)], [22, 26, 20]), NIGHT, id=f"left-message-line-{i+1}")
with d.group("bubble-right"):
    d.path("M1180,196C1180,92 1256,52 1362,54C1476,54 1546,104 1544,204L1542,430C1540,524 1488,566 1420,572C1412,654 1424,734 1466,800C1372,752 1318,668 1308,574C1226,570 1180,520 1180,428Z", MUSTARD, id="bubble-right-body")
    for i, x in enumerate((1276, 1362, 1448)):
        d.path(blob(x, 306, 27, 26, 20 + i, 8, .03), INK, id=f"typing-dot-{i+1}")

with d.group("message-line"):
    rope = [(404, 196), (640, 262), (960, 268), (1190, 178)]
    d.line(spline(rope), CREAM, 4, id="line")
    for i, (x, y, a, c, fl) in enumerate(((548, 238, 8, CORAL, 0), (724, 268, 3, CREAM, 1), (1046, 246, -13, MINT, 0))):
        f = place(x, y, a, 1)
        g = lambda *ps: " ".join(pt(f(*p)) for p in ps)
        tail = [(-34, 84), (-52, 112), (-8, 84)] if not fl else [(8, 84), (50, 112), (36, 84)]
        d.path(f"M{g((-50, 4))}L{g((50, 6))}C{g((60, 6), (62, 14), (62, 22))}L{g((60, 66))}C{g((60, 80), (54, 84), (44, 84))}L{g(tail[2] if not fl else tail[2])}"
               f"L{g(tail[1])}L{g(tail[0])}L{g((-46, 84))}C{g((-58, 84), (-62, 78), (-62, 66))}L{g((-61, 18))}C{g((-61, 8), (-58, 4), (-50, 4))}Z", c, id=f"message-slip-{i+1}")
        d.line(f"M{pt(f(-34, 32))}L{pt(f(32, 33))}M{pt(f(-34, 54))}L{pt(f(6, 55))}", NIGHT, 7, id=f"message-slip-{i+1}-lines")
        d.line(f"M{pt(f(-26, -12))}L{pt(f(-26, 12))}M{pt(f(26, -12))}L{pt(f(26, 12))}", INK, 7, id=f"message-slip-{i+1}-pegs")

with d.group("hammock-back"):
    d.line("M400,420C450,470 480,500 520,540M1204,412C1150,470 1120,500 1078,540", CREAM, 7, id="ropes")
    d.path("M508,528C600,640 1000,650 1090,528C1060,610 960,650 800,652C640,650 540,610 508,528Z", "#C94A33", id="hammock-inside")

with d.group("character-sleeper"):
    d.path(limb([(860, 610), (980, 520), (1090, 500), (1168, 446)], [88, 74, 54, 34]), INK, id="far-leg")
    skin, f = head(676, 584, 118, -70)
    d.path(skin, SKIN, id="head")
    d.path(hair(f, "curls"), INK, id="hair")
    d.line(spline(mapped(f, [(18, -56), (26, -51), (34, -55)])), INK, 4, id="closed-eye")
    d.path(spline([(640, 604), (676, 552), (760, 548), (840, 570), (880, 590), (880, 650), (820, 662), (690, 656)], True, .32), CREAM, id="torso")
with d.group("hammock-front"):
    d.path("M508,528C590,606 700,612 800,612C910,612 1010,606 1090,528C1070,650 960,716 800,718C640,716 530,650 508,528Z", CORAL, id="hammock-sling")
    for i, k in enumerate((0, 1, 2)):
        d.line(f"M{540+i*18},{592+i*26}C{640},{660+i*18} {960},{660+i*18} {1058-i*18},{592+i*26}", "#FBF1DE", 6, id=f"hammock-stripe-{i+1}")
with d.group("character-front-limbs"):
    leg = [(880, 604), (960, 640), (1010, 730), (996, 806)]
    d.path(limb(leg, [92, 84, 62, 36]), INK, id="dangling-leg")
    d.path(limb([(996, 800), (1000, 822), (1040, 836)], [34, 34, 22]), SKIN, id="bare-foot")
    d.path(limb([(1160, 452), (1180, 432), (1176, 392)], [32, 32, 20]), SKIN, id="far-foot")
    d.path(limb([(706, 584), (716, 690), (668, 770)], [54, 46, 34]), CREAM, id="dangling-arm")
    d.path(hand(668, 768, 112, 62, "drop"), SKIN, id="dangling-hand")
with d.group("phone"):
    f = place(612, 846, -9, 1)
    d.path(poly(mapped(f, [(-52, -16), (52, -16), (62, 14), (-60, 14)])), INK, id="phone-body")
    d.path(poly(mapped(f, [(-42, -10), (42, -10), (49, 7), (-48, 7)])), MINT, id="phone-screen")
save(d, "03-whatsapp-automation")
