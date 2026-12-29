"""01 E-commerce feature poster. Mode: editorial and conceptual.
Idea: an unpaid cart drifts away like a kite; the shopkeeper's arm is long enough to bring it back."""
from common import *

INK, PINK, ORANGE, MUSTARD, TEAL, SKIN, CREAM = "#2B1533", "#F5CDBF", "#E8532B", "#F0AE2E", "#1E6B66", "#8A4B32", "#FFF3E4"
d = Doc(1080, 1350, "Carts wander. Reach out.", "A shopkeeper leans from a shop window and stretches one very long striped arm across the poster to hold the string of a shopping cart that is floating away.")
d.background(PINK)

with d.group("shop"):
    d.path(rect(-10, 770, 420, 600), INK, id="shop-wall")
    d.path("M60,1190V950C60,850 130,812 208,812C290,812 356,850 356,950V1190Z", MUSTARD, id="shop-window")

with d.group("character-shopkeeper"):
    # far arm resting on the sill
    d.path(spline([(96, 1192), (92, 1110), (130, 1042), (206, 1022), (282, 1040), (322, 1100), (326, 1192)], True, .3), ORANGE, id="torso")
    skin, f = head(206, 1036, 142, 4)
    d.path(skin, SKIN, id="head")
    d.path(hair(f, "bun"), INK, id="hair")
    d.line(spline(mapped(f, [(20, -58), (27, -54), (34, -57)])), INK, 4, id="closed-eye")
    arm = [(282, 1092), (470, 1142), (712, 1090), (872, 910), (846, 700), (742, 560)]
    aw = [118, 128, 112, 96, 78, 60]
    d.path(hand(742, 562, -118, 104, "grip", flip=True), SKIN, id="reaching-hand")
    d.path(limb(arm, aw, end="flat"), ORANGE, id="reaching-sleeve")
    d.path(limb_bands(arm, aw, 13, .75, 4.86, .42), CREAM, id="sleeve-stripes")
    d.path(limb([(120, 1120), (110, 1176), (180, 1194)], [62, 56, 44]), ORANGE, id="resting-sleeve")
    d.path(hand(178, 1194, 2, 62, "flat"), SKIN, id="resting-hand")

with d.group("shop-front"):
    d.path(rect(36, 1206, 344, 26), CREAM, id="sill")
    x0, w = -30, 82
    for i in range(6):
        x = x0 + i * w
        d.path(f"M{n(x+14)},700H{n(x+14+w)}L{n(x+w)},812A{n(w/2)},{n(w/2)} 0 0 1 {n(x)},812Z", CREAM if i % 2 else ORANGE, id=f"awning-{i+1}")

with d.group("runaway-cart"):
    c = place(816, 322, -17, 1.12)
    d.line(spline([(708, 498), (690, 440), (730, 408), c(-92, 48)]), INK, 5, id="string")
    d.path("M" + "L".join(pt(c(*p)) for p in [(-122, -78), (132, -78), (100, 48), (-88, 48)]) + "Z", TEAL, id="basket")
    ribs = "".join(f"M{pt(c(a, -60))}L{pt(c(a*.76, 32))}" for a in (-82, -40, 2, 44, 86))
    ribs += "".join(f"M{pt(c(-104+q*.3, y))}L{pt(c(114-q*.3, y))}" for y, q in ((-46, 0), (-14, 26), (18, 52)))
    d.line(ribs, PINK, 5, id="basket-ribs")
    d.line(f"M{pt(c(132, -78))}L{pt(c(150, -122))}L{pt(c(196, -126))}", INK, 13, id="handle")
    d.line(f"M{pt(c(-88, 48))}L{pt(c(-94, 80))}L{pt(c(104, 80))}L{pt(c(100, 48))}", INK, 9, id="cart-frame")
    for i, a in enumerate((-70, 82)):
        d.path(circle(*c(a, 100), 21), INK, id=f"wheel-{i+1}")
        d.path(circle(*c(a, 100), 7), PINK, id=f"hub-{i+1}")

with d.group("falling-goods"):
    d.path(spline([(966, 482), (992, 500), (998, 540), (968, 562), (936, 544), (940, 504)], True), MUSTARD, id="pear")
    d.line("M966,484C968,470 976,462 986,458", INK, 5, id="pear-stem")
    d.path(leaf(976, 470, 40, -10), TEAL, id="pear-leaf")
    up, sole = shoe(966, 676, 28, 86)
    d.path(up, ORANGE, id="shoe")
    d.path(sole, INK, id="shoe-sole")

with d.group("typography"):
    d.lines(64, 176, ["Carts", "wander.", "Reach", "out."], 132, .93, INK, "Young Serif", id="headline", tracking=-.02)
    d.lines(548, 1246, ["Cart recovery sends one", "well-timed nudge, then stops."], 32, 1.24, INK, "Bricolage Grotesque", 500, id="support")
    d.text(64, 1285, "Oddment", 46, CREAM, "Young Serif", id="brand")
save(d, "01-ecommerce-cart-recovery")
