"""05 School carousel, five slides, Tamil first with English. Mode: editorial and conceptual.
Idea: one question mark keeps changing jobs: seat, ear, fishing hook, flight path, plant.
A ground band leaves each slide at the height where the next one picks it up."""
from common import *

INDIGO, SUN, CORAL, LILAC, CREAM, TEAL, SKIN, INK = "#4B32E0", "#FFCB2B", "#F0442F", "#CDB8FF", "#FFF6E0", "#008C7C", "#A05C3A", "#2A1596"
M, SEAM = 72, [1120, 1160, 1090, 1150, 1110, 1140]


def slide(i, bg, title, desc):
    d = Doc(1080, 1350, title, desc)
    d.background(bg)
    return d


def band(d, i, fill, mid=(1130, 1130)):
    a, b = SEAM[i], SEAM[i + 1]
    d.path(f"M0,{a}C200,{a-26} 300,{mid[0]} 540,{mid[1]}C780,{2*mid[1]-mid[0]} 880,{b+26} 1080,{b}V1350H0Z", fill, id="ground-band")


def words(d, y, ta, en, c, c2=None, size=112, x=M):
    size = min([size] + [font_kit.fit(t, 1080 - 2 * M, 'Anek Tamil', 800) for t in ta])
    with d.group("typography"):
        d.lines(x, y, ta, size, 1.3, c, "Anek Tamil", 800, id="headline-ta", lang="ta")
        d.text(x, y + (len(ta) - 1) * size * 1.3 + 84, en, 46, c2 or c, "Anek Tamil", 500, id="headline-en", lang="en")


def brand(d, c):
    d.text(M, 1286, "வானம் பள்ளி", 34, c, "Anek Tamil", 700, id="brand-ta", lang="ta")
    d.text(1080 - M, 1286, "Vaanam School", 34, c, "Anek Tamil", 600, id="brand-en", anchor="end")


def girl_head(d, f_args, pfx="girl"):
    """Same child on every slide: two plaits with sun-yellow ties."""
    skin, f = head(*f_args[:4], flip=f_args[4])
    d.path(limb(mapped(f, [(-30, -52), (-60, -26), (-54, 8), (-70, 34)]), [f_args[2] * .26, f_args[2] * .24, f_args[2] * .2, f_args[2] * .1]), INK, id=f"{pfx}-plait")
    d.path(circle(*f(-57, 4), f_args[2] * .13), CORAL, id=f"{pfx}-hair-tie")
    d.path(skin, SKIN, id=f"{pfx}-head")
    d.path(hair(f, "crop"), INK, id=f"{pfx}-hair")
    happy_face(d, f, INK, size=f_args[2], id=f"{pfx}-face")
    return f


Q = [(330, 560), (372, 372), (560, 296), (738, 400), (708, 596), (594, 728), (572, 850)]
# ---- 1: seat
d = slide(0, INDIGO, "கேள்வி கேள். Ask.", "A schoolgirl sits on the tip of a giant yellow question mark.")
band(d, 0, TEAL)
d.zoom_out(.88, (600, 1180))
with d.group("question-mark"):
    d.path(limb([(x + 150, y + 130) for x, y in Q], [128, 134, 138, 138, 134, 126, 116], per=3), SUN, id="hook")
    d.path(circle(722, 1146, 74), SUN, id="dot")
with d.group("character-girl"):
    d.path(limb([(440, 652), (356, 668), (336, 780), (322, 860)], [58, 54, 42, 30]), SKIN, id="far-leg")
    up, so = shoe(320, 866, 172, 62, flip=True); d.path(up, CREAM, id="far-shoe"); d.path(so, CORAL, id="far-shoe-sole")
    d.path("M424,470C458,452 500,462 516,488C540,550 548,610 542,654C500,684 420,688 372,672C372,600 392,520 424,470Z", CORAL, id="dress")
    d.path(limb([(470, 656), (392, 690), (394, 796), (388, 884)], [62, 58, 44, 30]), SKIN, id="near-leg")
    up, so = shoe(386, 890, 172, 62, flip=True); d.path(up, CREAM, id="near-shoe"); d.path(so, CORAL, id="near-shoe-sole")
    f = girl_head(d, (466, 478, 124, 10, True))
    d.path(limb([(484, 506), (420, 560), (330, 520), (262, 450)], [40, 38, 32, 22]), SKIN, id="raised-arm")
    d.path(hand(264, 452, -130, 60, "point"), SKIN, id="raised-hand")
d.zoom_end()
words(d, 196, ["கேள்வி கேள்."], "Start by asking.", CREAM, SUN, 142)
brand(d, CREAM); save(d, "05-education-carousel", "slide-1")

# ---- 2: ear
d = slide(1, SUN, "முதலில் கவனி. Listen first.", "A large face in profile whose ear is a question mark.")
d.zoom_out(.86, (430, 1160))
with d.group("listening-face"):
    skin, f = head(470, 1240, 860, 0)
    d.path(skin, SKIN, id="face")
    d.path(spline([f(*p) for p in [(30, -92), (22, -104), (-4, -110), (-34, -98), (-48, -70), (-46, -36), (-36, -14), (-28, -34), (-24, -62), (-8, -80), (14, -88)]], True, .36), INK, id="hair")
    d.path(limb(mapped(f, [(-36, -30), (-52, -14), (-54, 10)]), [170, 200, 190]), INK, id="plait")
    e = [f(*p) for p in [(-19, -52), (-15, -65), (-4, -69), (5, -61), (2.4, -50.5), (-4.6, -43), (-6, -34.5)]]
    d.path(limb(e, [40, 44, 48, 48, 46, 42, 38]), CREAM, id="question-ear")
    d.path(circle(*f(-6.5, -25), 27), CREAM, id="question-dot-earring")
    happy_face(d, f, INK, size=560, id="expression")
d.zoom_end()
band(d, 1, CORAL)
words(d, 180, ["முதலில் கவனி."], "Then listen, all the way through.", INK, INK, 124)
brand(d, CREAM)
save(d, "05-education-carousel", "slide-2")

# ---- 3: hook
d = slide(2, LILAC, "ஆழமாகத் தேடு. Look deeper.", "A girl in a small boat lowers a question-mark fishing hook deep into teal water, toward a large fish.")
d.path("M0,560C180,530 330,590 540,560C760,530 900,590 1080,556V1300H0Z", TEAL, id="water")
band(d, 2, INDIGO)
d.zoom_out(.88, (560, 575))
with d.group("fish"):
    d.path("M96,872C150,756 330,736 452,858C486,830 520,806 556,800C540,850 540,900 560,948C522,940 486,918 456,892C336,1004 156,988 96,872Z", CORAL, id="fish-body")
    d.path("M250,800C300,850 302,900 252,952", "none", stroke=CREAM, stroke_width=9, stroke_linecap="round", id="fish-gill")
    d.path(circle(186, 852, 18), CREAM, id="fish-eye"); d.path(circle(182, 852, 8), INK, id="fish-pupil")
with d.group("character-girl"):
    d.path("M648,500C650,440 676,400 716,396C762,400 782,450 786,520L648,524Z", CORAL, id="dress")
    f = girl_head(d, (716, 408, 104, 6, False))
    d.path(limb([(722, 424), (776, 470), (850, 440), (884, 400)], [34, 32, 26, 20]), SKIN, id="arm")
    d.path(hand(882, 402, -40, 50, "grip"), SKIN, id="hand")
d.path("M546,500C640,520 800,520 912,496C900,570 850,606 790,608H660C600,604 560,566 546,500Z", INK, id="boat")
with d.group("question-hook"):
    q = [(648, 836), (672, 740), (764, 700), (866, 752), (852, 846), (784, 916), (768, 986)]
    d.line("M900,384C930,470 900,600 766,704", CREAM, 5, id="line")
    d.path(limb(q, [40, 48, 52, 52, 50, 46, 40]), SUN, id="hook"); d.path(circle(764, 1048, 30), SUN, id="dot")
d.zoom_end()
words(d, 176, ["ஆழமாகத் தேடு."], "Go further down than the first answer.", INK, INK, 116)
brand(d, CREAM); save(d, "05-education-carousel", "slide-3")

# ---- 4: flight path
d = slide(3, CORAL, "தவறினால் மீண்டும் முயல். Missed? Try again.", "A girl throws a paper plane whose dashed path loops into a question mark, with earlier crumpled tries on the ground.")
band(d, 3, SUN)
d.zoom_out(.9, (540, 1150))
with d.group("question-flight-path"):
    d.line(spline([(742, 1010), (746, 910), (858, 790), (906, 650), (836, 530), (690, 500), (596, 580)]), CREAM, 12, stroke_dasharray="4 30", id="flight-path")
    p = place(560, 640, 122, 1.25)
    P = lambda *q: "M" + "L".join(pt(p(*a)) for a in q) + "Z"
    d.path(P((86, 0), (-60, -58), (-34, 0)), CREAM, id="plane-wing-near"); d.path(P((86, 0), (-34, 0), (-60, 46)), LILAC, id="plane-wing-far"); d.path(P((86, 0), (-34, 0), (-46, 14)), INDIGO, id="plane-fold")
with d.group("crumpled-tries"):
    for i, (x, y, r) in enumerate(((742, 1106, 50), (890, 1166, 36), (610, 1170, 30))):
        rr = vector_kit.random.Random(i + 4)
        pts = [(x + r * rr.uniform(.82, 1.12) * math.cos(a), y + r * rr.uniform(.82, 1.12) * math.sin(a)) for a in [k * math.pi / 4.5 for k in range(9)]]
        d.path(poly(pts), CREAM, id=f"try-{i+1}")
        d.line(f"M{pt(pts[1])}L{x},{y}L{pt(pts[4])}M{x},{y}L{pt(pts[7])}", CORAL, 5, id=f"try-{i+1}-creases")
with d.group("character-girl"):
    d.path(limb([(214, 940), (170, 1040), (150, 1140)], [58, 46, 32]), SKIN, id="back-leg")
    d.path(limb([(290, 940), (356, 1030), (352, 1132)], [60, 48, 32]), SKIN, id="front-leg")
    for i, (x, y) in enumerate(((148, 1140), (352, 1134))):
        up, so = shoe(x, y, 0, 66); d.path(up, INK, id=f"shoe-{i+1}"); d.path(so, INDIGO, id=f"shoe-{i+1}-sole")
    d.path(limb([(250, 720), (160, 790), (110, 880)], [42, 36, 22]), SKIN, id="back-arm"); d.path(hand(112, 878, 118, 52, "open"), SKIN, id="back-hand")
    d.path("M226,690C262,672 306,686 318,716C330,800 352,890 366,960C300,984 212,980 150,952C182,870 196,770 226,690Z", INDIGO, id="dress")
    f = girl_head(d, (280, 700, 122, 8, False))
    d.path(limb([(290, 728), (350, 760), (410, 700), (420, 632)], [44, 40, 32, 22]), SKIN, id="throwing-arm"); d.path(hand(420, 634, -74, 58, "flat"), SKIN, id="throwing-hand")
d.zoom_end()
words(d, 170, ["தவறினால்", "மீண்டும் முயல்."], "Missed? Good. Throw it again.", CREAM, CREAM, 112)
brand(d, INK); save(d, "05-education-carousel", "slide-4")

# ---- 5: plant
d = slide(4, CREAM, "விடை வளரும். The answer grows.", "The question mark has become a tall plant growing from its own dot, and the girl leans against it reading.")
band(d, 4, INDIGO)
d.zoom_out(.88, (560, 1140))
with d.group("question-plant"):
    q = [(500, 640), (536, 482), (690, 412), (856, 500), (842, 664), (744, 790), (712, 920), (712, 1020)]
    w = [44, 60, 70, 74, 74, 70, 66, 60]
    for i, (x, y, L, a, c) in enumerate(((560, 470, 150, -140, TEAL), (690, 410, 150, -84, CORAL), (852, 480, 150, -32, TEAL), (872, 660, 130, 30, CORAL), (500, 640, 120, 104, CORAL), (730, 860, 150, -14, TEAL))):
        d.path(leaf(x, y, L, a, .5), c, id=f"leaf-{i+1}")
    d.path(limb(q, w, per=3), TEAL, id="question-stem")
    d.path(circle(712, 1112, 62), SUN, id="seed-dot")
with d.group("character-girl"):
    d.path(limb([(560, 1080), (440, 1010), (380, 1100)], [62, 56, 36]), SKIN, id="far-leg")
    d.path("M560,826C600,806 648,820 664,850C684,930 690,1020 684,1090C630,1118 560,1112 516,1086C516,1000 528,900 560,826Z", CORAL, id="dress")
    d.path(limb([(596, 1090), (460, 1050), (400, 1128), (330, 1136)], [66, 58, 42, 30]), SKIN, id="near-leg")
    up, so = shoe(326, 1132, 168, 66, flip=True); d.path(up, INK, id="shoe"); d.path(so, SUN, id="shoe-sole")
    f = girl_head(d, (602, 838, 122, 14, True))
    d.path(poly([(392, 900), (470, 936), (470, 1030), (392, 992)]), SUN, id="book-left"); d.path(poly([(470, 936), (544, 898), (544, 990), (470, 1030)]), LILAC, id="book-right")
    d.path(limb([(616, 868), (610, 960), (546, 972)], [44, 40, 24]), SKIN, id="arm"); d.path(hand(548, 972, 184, 48, "grip"), SKIN, id="hand")
d.zoom_end()
words(d, 190, ["விடை வளரும்."], "The answer grows with you.", INK, INK, 132)
with d.group("call-to-action"):
    d.text(M, 1222, "சேர்க்கை நடைபெறுகிறது", 42, SUN, "Anek Tamil", 700, id="cta-ta", lang="ta")
    d.text(1080 - M, 1222, "Admissions open", 42, SUN, "Anek Tamil", 700, id="cta-en", anchor="end")
brand(d, CREAM); save(d, "05-education-carousel", "slide-5")
