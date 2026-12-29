"""15 Community event. Mode: hand-crafted, a crowd around a central headline.
Idea: the headline itself is broken. People are already fixing it."""
from common import *

GROUND, INK, CREAM, BLUE, RED, YEL = "#CDBBFF", "#2C1A9C", "#FFF8E4", "#FF6A2B", "#CE0F38", "#FFCB2B"
S1, S2, S3 = "#8E4E31", "#D28A5C", "#B06B43"
d = Doc(1600, 1200, "Bring it broken", "A large headline with one letter fallen loose. Around it neighbours carry a chair, prop up the letter, solder a radio, and wheel in a bent bicycle.")
d.background(GROUND)
B = "Bricolage Grotesque"
S = 236
d.zoom_out(.9, (800, 620))
with d.group("lettering-headline"):
    d.text(800, 470, "BRING IT", S, INK, B, 800, id="headline-1", anchor="middle", tracking=-.03)
    tr = -.03 * S
    ls = font_kit.letters("BROKEN", B, 800, S, tr)
    x0 = 800 - sum(w for *_, w in ls) / 2
    for i, (ch, x, w) in enumerate(ls):
        X = x0 + x
        if i == 5:
            d.text(X + 22, 704, ch, S, RED, B, 800, id="loose-letter-n", transform=f"rotate(13 {n(X + w)} 700)")
        else:
            d.text(X, 700, ch, S, INK, B, 800, id=f"headline-2-{ch.lower()}-{i+1}")
with d.group("props-behind"):
    d.path(limb([(150, 1146), (780, 1146)], 10), INK, id="ground-left"); d.path(limb([(1130, 1146), (1550, 1146)], 10), INK, id="ground-right")
    d.path(limb([(76, 744), (366, 744)], 10), INK, id="ground-carrier"); d.path(limb([(1244, 306), (1576, 306)], 10), INK, id="ground-bicycle"); d.path(limb([(1420, 734), (1566, 734)], 10), INK, id="ground-child")
    d.path(rect(500, 978, 250, 18), YEL, id="table-top"); d.line("M528,996L510,1138M722,996L740,1138", YEL, 13, id="table-legs")
    d.path(rect(604, 896, 116, 82), RED, id="radio"); d.path(circle(640, 938, 25), CREAM, id="radio-speaker"); d.line("M676,924H704M676,942H704", CREAM, 7, id="radio-dial"); d.line("M700,896L750,820", INK, 6, id="radio-aerial")
person(d, "solderer", (408, 850), (400, 884), (366, 1030), [(436, 976), (536, 946)], [(470, 960), (566, 930)], [(474, 1030), (470, 1100)], [(450, 1040), (420, 1100)], S2, "#00A07A", INK, INK, "curls", 104, 14, shoe_c=RED, sole_c=CREAM)
with d.group("solder-tools"):
    d.path(rect(316, 1062, 110, 16), INK, id="stool-seat"); d.line("M334,1078L318,1138M408,1078L420,1138", INK, 11, id="stool-legs")
    d.line("M572,926L612,900", INK, 9, id="iron")
person(d, "chair-carrier", (268, 302), (258, 340), (236, 500), [(172, 280), (222, 164)], [(352, 300), (330, 158)], [(326, 590), (300, 704)], [(180, 610), (112, 690)], S1, BLUE, INK, INK, "bun", 108, 4, shoe_c=CREAM, sole_c=INK)
with d.group("upturned-chair"):
    d.path(limb([(130, 148), (420, 122)], 22), YEL, id="chair-seat")
    d.line("M150,142L128,44M402,122L412,20M206,138L194,62M346,128L350,50", YEL, 13, id="chair-legs")
    d.line("M140,154L82,276M184,152L134,280M92,256L140,264", YEL, 13, id="chair-back")
person(d, "child", (1492, 484), (1492, 508), (1488, 596), [(1440, 560), (1416, 512)], [(1452, 540), (1424, 494)], [(1466, 640), (1476, 690)], [(1512, 640), (1520, 690)], S2, "#00A07A", CREAM, INK, "bob", 78, -4, True, shoe_c=BLUE, sole_c=INK, shoe_dir=(-1, -1), k=.72)
with d.group("inside-out-umbrella"):
    d.line("M1424,560L1392,392", INK, 9, id="umbrella-pole")
    d.path("M1306,366C1340,404 1370,420 1398,424C1424,412 1446,384 1464,340C1436,356 1412,362 1394,360C1366,372 1336,374 1306,366Z", YEL, id="umbrella-canopy")
person(d, "letter-propper", (1378, 806), (1378, 838), (1412, 970), [(1276, 846), (1258, 750)], [(1316, 740), (1278, 650)], [(1350, 1050), (1420, 1100)], [(1450, 1030), (1496, 1096)], S3, CREAM, BLUE, INK, "quiff", 104, -10, True, ("flat", "flat"), RED, INK, (-1, -1))
with d.group("bicycle", transform="translate(54 -46)"):
    d.path("M1190,196C1254,190 1262,262 1258,292C1250,356 1130,352 1124,290C1120,236 1140,200 1190,196Z", "none", id="bent-front-wheel", stroke=INK, stroke_width=13)
    d.line(circle(1450, 276, 70), INK, 13, id="back-wheel")
    d.line("M1190,276L1240,150H1392L1450,276H1318L1240,150M1318,276L1392,150M1240,150L1228,112H1190M1392,150L1398,120M1372,120H1424", RED, 13, id="frame-tubes")
with d.group("typography"):
    d.text(860, 896, "Repair fair", 72, INK, B, 800, id="event", tracking=-.02)
    d.text(862, 946, "Saturday, 10 to 4", 42, INK, B, 600, id="time")
    d.text(862, 994, "Mend Street Hall", 42, INK, B, 600, id="place")
d.zoom_end()
save(d, "15-crowd-repair-fair")
