"""07 Personal branding poster. Mode: Swiss and international typography.
Idea: one face cut into six strict columns and slipped out of register: the same person, positioned."""
from common import *

PAPER, INK, RED, BLUE = "#FFF1DC", "#2B2BD6", "#FF3D6E", "#FFC21A"
d = Doc(1080, 1080, "Zoya Rehn, brand strategist", "A profile portrait sliced into six vertical strips, each shifted up or down. One strip is blue, the rest red.")
d.background(PAPER)
G, COL = 60, 160                                  # six equal columns between 60 px margins
face, f = head(548, 1130, 640, 0)
crown = hair(f, "bob")
d.zoom_out(.9, (540, 1080))
with d.group("sliced-portrait"):
    for i, (dy, a, b) in enumerate(((46, RED, INK), (-34, RED, INK), (30, RED, INK), (-58, BLUE, INK), (22, RED, INK), (22, RED, INK))):
        clip = d.clip(f"column-{i+1}", rect(G + i * COL, 250, COL, 840))
        with d.group(f"strip-{i+1}", clip_path=clip):
            with d.group(f"strip-{i+1}-shift", transform=f"translate(0 {dy})"):
                d.path(face, a, id=f"strip-{i+1}-face")
                d.path(crown, b, id=f"strip-{i+1}-hair")
d.zoom_end()
with d.group("typography"):
    d.lines(G - 5, 142, ["Say one thing.", "Mean it."], 104, .98, INK, "Instrument Sans", 700, id="headline", tracking=-.045)
    x4 = G + 5 * COL - 30
    d.lines(x4, 90, ["Zoya Rehn", "Brand strategist"], 24, 1.25, INK, "Instrument Sans", 600, id="name")
save(d, "07-personal-brand-swiss")
