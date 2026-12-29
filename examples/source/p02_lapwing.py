"""02 Sports technology campaign. Mode: geometric and abstract.
Idea: the trailing leg of the runner becomes the track, so the run leaves its own record behind."""
from common import *

CREAM, RED, BLUE, INK, SKIN, SKY = "#FFF6E0", "#FF4B2B", "#FFCF24", "#2B1CB0", "#8E4E31", "#7FD6FF"
d = Doc(1080, 1920, "Every lap coaches the next", "A runner in full stride whose trailing leg widens and curves into a running track with lanes.")
d.background(SKY)

track = [(560, 1010), (420, 1190), (300, 1340), (420, 1560), (800, 1680), (1300, 1700)]
tw = [120, 116, 150, 330, 520, 620]
d.zoom_out(.9, (1080, 1920))
with d.group("track-leg", transform="translate(0 88)"):
    d.path(limb(track, tw), RED, id="trailing-leg-track")
    for i, o in enumerate((-.3, -.1, .1, .3)):
        d.line(limb_line(track, tw, o, 2.0), CREAM, 7, id=f"lane-line-{i+1}")

with d.group("character-runner", transform="translate(0 88)"):
    d.path(limb([(640, 790), (470, 800), (330, 900), (212, 838)], [66, 62, 52, 36]), SKIN, id="back-arm")
    d.path(hand(214, 840, -152, 80, "grip"), SKIN, id="back-hand")
    d.path(limb([(560, 1010), (760, 1010), (900, 1050), (880, 1200), (846, 1330)], [130, 132, 108, 78, 48]), RED, id="front-leg")
    up, sole = shoe(842, 1346, 14, 150)
    d.path(up, INK, id="front-shoe")
    d.path(sole, CREAM, id="front-shoe-sole")
    d.path(spline([(486, 1040), (500, 930), (560, 800), (628, 724), (716, 726), (752, 800), (720, 900), (664, 1000), (590, 1070)], True, .32), BLUE, id="torso")
    d.path(limb([(616, 1048), (690, 900), (724, 770)], [22, 22, 18], end="flat"), SKY, id="side-stripe")
    skin, f = head(694, 748, 148, 14)
    d.path(skin, SKIN, id="head")
    d.path(hair(f, "crop"), INK, id="hair")
    happy_face(d, f, INK, size=148)
    d.path(limb(mapped(f, [(-41, -66), (0, -80), (40, -76)]), 13, start="flat", end="flat"), CREAM, id="headband")
    d.path(limb([(690, 806), (760, 930), (900, 900), (968, 770)], [74, 66, 54, 38]), SKIN, id="front-arm")
    d.path(hand(966, 772, -66, 84, "grip"), SKIN, id="front-hand")

d.zoom_end()
with d.group("typography"):
    d.lines(64, 244, ["EVERY LAP", "COACHES", "THE NEXT"], 216, .865, INK, "Big Shoulders", 900, id="headline", tracking=-.01)
    d.lines(64, 1128, ["Splits, pace and", "effort, read back", "before you’ve", "caught your breath."], 28, 1.26, INK, "Bricolage Grotesque", 600, id="support")
    d.text(64, 1848, "Lapwing", 44, INK, "Bricolage Grotesque", 800, id="brand")
save(d, "02-sports-lapwing")
