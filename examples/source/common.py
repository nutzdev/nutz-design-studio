"""Shared paths for the gallery builders."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from vector_kit import *  # noqa: E402,F401,F403
import font_kit  # noqa: E402,F401
import vector_kit  # noqa: E402

GALLERY = ROOT / "examples" / "gallery"


def save(doc, folder, name="art"):
    p = GALLERY / folder
    p.mkdir(parents=True, exist_ok=True)
    doc.save(p / f"{name}.svg")


def mapped(f, pts):
    return [f(*p) for p in pts]


def person(d, id, head_at, shoulder, hip, near_arm, far_arm, near_leg, far_leg, skin, top, legs, hair_c, style="crop",
           size=92, tilt=0, flip=False, poses=("grip", "grip"), shoe_c="#111", sole_c="#fff", shoe_dir=(1, 1), k=1.0, stripes=None):
    """Chunky side-view figure from joint positions. Arms are [elbow, wrist], legs are [knee, ankle]."""
    def arm(name, pts, pose, colour):
        a, b = pts
        ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
        d.path(hand(b[0], b[1], ang, 52 * k, pose, flip=flip), skin, id=f"{id}-{name}-hand")
        d.path(limb([shoulder, a, b], [54 * k, 46 * k, 32 * k], end="flat"), colour, id=f"{id}-{name}-sleeve")
        if stripes and name == "near":
            d.path(limb_bands([shoulder, a, b], [54 * k, 46 * k, 32 * k], 7, .25, 2, .42), stripes, id=f"{id}-stripes")

    def leg(name, pts, colour, way):
        d.path(limb([hip, *pts], [84 * k, 64 * k, 40 * k]), colour, id=f"{id}-{name}-leg")
        up, so = shoe(pts[1][0], pts[1][1] + 6 * k, 0 if way > 0 else 180, 70 * k, flip=way < 0)
        d.path(up, shoe_c, id=f"{id}-{name}-shoe")
        d.path(so, sole_c, id=f"{id}-{name}-sole")
    with d.group(f"character-{id}"):
        arm("far", far_arm, poses[1], top)
        leg("far", far_leg, legs, shoe_dir[1])
        leg("near", near_leg, legs, shoe_dir[0])
        s_, f = head(*head_at, size, tilt, flip)
        d.path(s_, skin, id=f"{id}-head")
        d.path(hair(f, style), hair_c, id=f"{id}-hair")
        d.line(spline(mapped(f, [(19, -58), (26, -54), (34, -57)])), hair_c, 3.5 * k, id=f"{id}-eye")
        d.path(limb([shoulder, ((shoulder[0] + hip[0]) / 2, (shoulder[1] + hip[1]) / 2), hip], [92 * k, 104 * k, 92 * k]), top, id=f"{id}-torso")
        arm("near", near_arm, poses[0], top)
