"""14 Library campaign in Tamil. Mode: editorial, with letters as architecture.
Idea: in Tamil the word படி means both 'read' and 'step'. So the word is the staircase."""
from common import *

SKY, ORANGE, CREAM, NAVY, PINK, SKIN = "#7CC7E8", "#E4501F", "#FFF4DC", "#1D2150", "#F7A8C4", "#7B4630"
d = Doc(1080, 1350, "படி. Read. Step.", "A person absorbed in a book climbs a staircase. The front of every step carries the Tamil word படி, which means both read and step.")
d.background(SKY)
T = "Anek Tamil"
size = font_kit.fit("படி", 268, T, 800)
with d.group("staircase"):
    for i, (x, y, w, face, word) in enumerate(((720, 590, 370, NAVY, PINK), (360, 810, 361, ORANGE, CREAM), (-10, 1030, 371, CREAM, NAVY))):
        with d.group(f"step-{3-i}"):
            d.path(rect(x, y, w, 1360 - y), face, id=f"step-{3-i}-face")
            d.text(max(x, 0) + 180, y + size * .86, "படி", size, word, T, 800, id=f"step-{3-i}-word", anchor="middle", lang="ta")
with d.group("character-reader"):
    d.path(limb([(262, 700), (226, 800), (150, 890), (140, 978)], [104, 88, 66, 40]), NAVY, id="back-leg")
    up, so = shoe(140, 980, 0, 100); d.path(up, ORANGE, id="back-shoe"); d.path(so, NAVY, id="back-shoe-sole")
    d.path(limb([(270, 700), (400, 664), (452, 690), (436, 756)], [108, 92, 70, 42]), NAVY, id="front-leg")
    up, so = shoe(438, 760, 0, 100); d.path(up, ORANGE, id="front-shoe"); d.path(so, NAVY, id="front-shoe-sole")
    s_, f = head(330, 440, 150, 16); d.path(s_, SKIN, id="head"); d.path(hair(f, "bun"), NAVY, id="hair")
    d.line(spline(mapped(f, [(18, -56), (26, -52), (34, -55)])), NAVY, 4.5, id="lowered-eye")
    d.path("M282,446C316,424 366,430 384,462C392,540 372,640 338,734C290,756 226,744 192,716C204,620 230,510 282,446Z", PINK, id="shirt")
    d.path(poly([(424, 396), (506, 446), (506, 566), (424, 520)]), CREAM, id="book-left-page")
    d.path(poly([(506, 446), (596, 402), (596, 520), (506, 566)]), ORANGE, id="book-cover")
    d.path(limb([(326, 490), (350, 606), (452, 562)], [70, 62, 36], end="flat"), "#E98BAE", id="near-sleeve")
    d.path(hand(450, 563, -22, 70, "grip"), SKIN, id="near-hand")
with d.group("typography"):
    d.lines(60, 124, ["In Tamil, “read” and", "“step” are the same word."], 62, 1.08, NAVY, T, 700, id="headline", lang="en")
    d.text(60, 1290, "Nool Public Library", 31, NAVY, T, 700, id="brand")
save(d, "14-tamil-letters-library")
