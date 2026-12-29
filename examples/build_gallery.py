#!/usr/bin/env python3
"""Rebuild every gallery piece: live SVG, outlined SVG, PNG preview, design.json, contact sheets.

    python examples/build_gallery.py
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
S = ROOT / "scripts"
G = HERE / "gallery"

# folder: (title, fictional brand, industry, mode, idea, use, review margin)
PIECES = {
    "01-ecommerce-cart-recovery": ("Carts wander. Reach out.", "Oddment", "E-commerce platform", "editorial-conceptual", "The shopkeeper's arm is long enough to catch a cart that is drifting away.", "Instagram portrait", 56),
    "02-sports-lapwing": ("Every lap coaches the next", "Lapwing", "Sports technology", "geometric-abstract", "The runner's trailing leg becomes the track.", "Vertical screen poster, 9:16", 60),
    "03-whatsapp-automation": ("Replies while you rest", "None", "Messaging automation", "hand-crafted", "Two chat bubbles hold up the owner's hammock.", "Website hero, no text", 0),
    "04-healthcare-blood-pressure": ("Feeling fine isn't a reading", "Maru Clinic Trust", "Healthcare", "retro-mid-century", "A calm gardener does not see the hose swelling behind them.", "A4 poster with bleed", 80),
    "05-education-carousel": ("கேள்வி கேள் / Start by asking", "Vaanam School", "Education", "editorial-conceptual", "One question mark becomes a seat, an ear, a hook, a flight path and a plant.", "Five-slide carousel, Tamil and English", 60),
    "06-startup-seed-round": ("18 months of runway", "Fernwise", "Startup fundraising", "corporate-professional", "The founder unrolls the runway past the cliff edge.", "LinkedIn landscape", 36),
    "07-personal-brand-swiss": ("Say one thing. Mean it.", "Zoya Rehn", "Personal brand", "swiss-international", "One face, six columns, one of them out of line and in blue.", "Instagram square", 56),
    "08-restaurant-monsoon": ("Let it pour.", "Saaral Noodle House", "Restaurant", "retro-mid-century", "The monsoon cloud rains noodles.", "Instagram portrait", 40),
    "09-manufacturing-steel-flow": ("Where a tonne of steel goes", "Ferrow Castings", "Manufacturing", "corporate-professional", "One pour, drawn to scale at 0.4 px per kilogram.", "Infographic, sample data", 52),
    "10-abstract-slack-water": ("Slack Water", "None", "Art print", "geometric-abstract", "Quarter turns that thin out like a tide, except along one diagonal.", "Art poster", 60),
    "11-typographic-noise": ("NO / ISE", "Mufl", "Consumer product", "brutalist-editorial", "NOISE breaks after NO, and the plug goes in the O.", "Typographic ad", 44),
    "13-two-ink-monday": ("Coffee helps.", "Grist", "Coffee", "brutalist-editorial", "MONDAY is the weight on the bar.", "Two-ink poster, line drawing", 48),
    "14-tamil-letters-library": ("படி: read, step", "Nool Public Library", "Library", "editorial-conceptual", "One Tamil word means read and step, so it becomes the stairs.", "Campaign poster, Tamil and English", 40),
    "15-crowd-repair-fair": ("Bring it broken", "Mend Street Hall", "Community event", "hand-crafted", "The headline has come apart and the neighbours are fixing it.", "Event poster, 4:3", 48),
    "12-environment-mending": ("Mending the land", "None", "Environment", "contemporary-minimalism", "A river is the thread that sews split land together.", "Editorial illustration, no text", 0),
}


def run(*a):
    r = subprocess.run([sys.executable, *map(str, a)], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"{' '.join(map(str, a))}\n{r.stdout}{r.stderr}")
    return r.stdout.strip()


def main():
    for src in sorted((HERE / "source").glob("p*.py")):
        run(src)
    for name, (title, brand, industry, mode, idea, use, margin) in PIECES.items():
        d = G / name
        masters = sorted(p for p in d.glob("*.svg") if not p.name.endswith(".outlined.svg"))
        for m in masters:
            run(S / "render.py", m, "-o", m.with_suffix(".png"))
            if "<text" in m.read_text(encoding="utf-8"):
                run(S / "outline_text.py", m, "-o", m.with_name(m.stem + ".outlined.svg"))
        if len(masters) > 1:
            run(S / "contact_sheet.py", *masters, "-o", d / "sheet.png", "--height", 640)
        w, h = [float(v) for v in masters[0].read_text(encoding="utf-8").split('viewBox="')[1].split('"')[0].split()[2:]]
        (d / "design.json").write_text(json.dumps(
            {"title": title, "fictional_brand": brand, "industry": industry, "mode": mode, "idea": idea, "use": use,
             "size": [w, h], "review_margin": margin, "files": [m.name for m in masters]}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print("built", name)
    singles = [G / n / "art.png" for n in PIECES if (G / n / "art.png").exists()]
    order = [n for n in PIECES if n not in ("03-whatsapp-automation", "06-startup-seed-round", "12-environment-mending", "05-education-carousel", "15-crowd-repair-fair")]
    run(S / "contact_sheet.py", *[G / n / "art.png" for n in order], "-o", G / "overview.png", "--height", 520, "--columns", 5, "--gap", 16)
    print(len(singles), "single pieces and one carousel")


if __name__ == "__main__":
    main()
