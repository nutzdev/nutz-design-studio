#!/usr/bin/env python3
"""Check a brand configuration file and show which colour pairs can carry text.

    python scripts/brand_config.py path/to/brand.json

The file is optional and belongs to the user's project, never inside this skill.
See assets/brand-config.example.json for the shape. Standard library only
(font lookups need fonttools for custom font folders).
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import font_kit  # noqa: E402

HEX = re.compile(r"^#[0-9A-Fa-f]{6}$")
KNOWN = {"$comment", "brand", "logo", "colours", "typography", "voice", "visual", "channels", "defaults"}


def rgb(h):
    return [int(h[i:i + 2], 16) for i in (1, 3, 5)]


def lum(h):
    c = [v / 255 for v in rgb(h)]
    c = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]


def contrast(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True)
    return (x + .05) / (y + .05)


def load(path):
    """(config, errors, notes)"""
    path = Path(path)
    err, notes = [], []
    try:
        c = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        return {}, [f"cannot read {path}: {e}"], []
    if not isinstance(c, dict):
        return {}, ["top level must be an object"], []
    for k in set(c) - KNOWN:
        notes.append(f"unknown key '{k}' is ignored")
    if not c.get("brand", {}).get("name"):
        err.append("brand.name is required")
    cols = {}
    for group in ("primary", "secondary", "neutral"):
        for e in c.get("colours", {}).get(group, []):
            if not HEX.match(e.get("hex", "")):
                err.append(f"colours.{group}: '{e.get('hex')}' is not a #RRGGBB value")
            else:
                cols[e.get("name", e["hex"])] = e["hex"]
    if not cols:
        notes.append("no colours given; a palette will have to be proposed and disclosed")
    for role, t in c.get("typography", {}).items():
        if isinstance(t, dict) and t.get("family") and font_kit.find(t["family"]) is None:
            notes.append(f"typography.{role}: '{t['family']}' is not available here. Put a licensed copy in a folder and set "
                         "NDS_FONT_DIR, or use the fallback and say so.")
    logo = c.get("logo", {}).get("file")
    if logo and not (path.parent / logo).exists():
        err.append(f"logo file not found: {logo}. Ask for it; never redraw a logo from memory.")
    c["_colours"] = cols
    return c, err, notes


def main():
    if len(sys.argv) != 2 or sys.argv[1].startswith("-"):
        sys.exit(__doc__)
    c, err, notes = load(sys.argv[1])
    for x in err:
        print("error:", x)
    for x in notes:
        print("note: ", x)
    cols = c.get("_colours", {})
    if cols:
        print("\ncontrast   use          pair")
        names = list(cols)
        rows = [(contrast(cols[a], cols[b]), a, b) for i, a in enumerate(names) for b in names[i + 1:]]
        for r, a, b in sorted(rows, reverse=True):
            print(f"{r:6.1f}:1   {'any text' if r >= 4.5 else 'large only' if r >= 3 else 'no text':11}  {a} / {b}")
    sys.exit(bool(err))


if __name__ == "__main__":
    main()
