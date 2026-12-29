#!/usr/bin/env python3
"""Render an SVG master to PNG, WebP or PDF.

    python scripts/render.py art.svg -o art.png                    # at viewBox size
    python scripts/render.py art.svg -o art@2x.png --scale 2
    python scripts/render.py art.svg -o hero.webp --quality 88
    python scripts/render.py art.svg -o art.png --grain 0.05       # raster only, master stays clean
    python scripts/render.py s1.svg s2.svg s3.svg -o carousel.pdf  # one page per slide
    python scripts/render.py a4.svg -o print.pdf --page 210x297 --bleed 3 --marks

Engines, first one found wins: Playwright Chromium, installed Chrome/Chromium
through Playwright, rsvg-convert (no --marks or --bleed). Works offline. PDF output is RGB with
vector shapes and embedded fonts. It is not CMYK or PDF/X.

Needs: pillow for WebP and grain, pypdf for PDF boxes and multi-page rsvg PDFs.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from contextlib import contextmanager
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import font_kit  # noqa: E402

MM = 96 / 25.4


def viewbox(svg):
    m = re.search(r'<svg[^>]*\bviewBox="([^"]+)"', svg, re.S)
    if not m:
        raise SystemExit("SVG has no viewBox. Add one before exporting.")
    return [float(v) for v in re.split(r"[\s,]+", m.group(1).strip())]


@contextmanager
def browser():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b, err = None, None
        paths = [os.environ.get("CHROME_PATH")] + [None] + [
            shutil.which(c) for c in ("google-chrome", "chromium", "chromium-browser", "chrome", "msedge")]
        for exe in dict.fromkeys(paths):
            try:
                b = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
                break
            except Exception as e:  # try the next browser
                err = e
        if b is None:
            raise RuntimeError(f"no Chromium found: {err}")
        yield b
        b.close()


def strip_prolog(svg):
    return re.sub(r"^\s*(<\?xml.*?\?>)?\s*(<!DOCTYPE[^>]*>)?", "", svg, flags=re.S)


def page_html(svg, w, h, vb=None, extra=""):
    """Inline the SVG in a page that loads the registered fonts."""
    svg = strip_prolog(svg)
    head = re.match(r"(?:\s*<!--.*?-->)*\s*<svg[^>]*>", svg, re.S).group(0)
    new = re.sub(r'\s(width|height)="[^"]*"', "", head)
    if vb:
        new = re.sub(r'viewBox="[^"]*"', 'viewBox="%s"' % " ".join(f"{v:g}" for v in vb), new)
    new = new.replace("<svg", f'<svg width="{w}" height="{h}"', 1)
    return (f"<!doctype html><meta charset=utf-8><style>{font_kit.css()}\n"
            f"html,body{{margin:0;padding:0}}svg{{display:block}}{extra}</style>" + svg.replace(head, new, 1))


def open_page(b, html, w, h, scale=1):
    page = b.new_page(viewport={"width": int(round(w)), "height": int(round(h))}, device_scale_factor=scale)
    tmp = tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8")
    tmp.write(html)
    tmp.close()
    page.goto(Path(tmp.name).as_uri())
    page.evaluate("document.fonts.ready.then(()=>1)")
    os.unlink(tmp.name)
    return page


def fontconfig_env(tmp):
    """Let rsvg-convert see the bundled fonts without installing them."""
    dirs = {str(Path(f["path"]).parent) for faces in font_kit.registry().values() for f in faces}
    conf = Path(tmp) / "fonts.conf"
    conf.write_text('<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "fonts.dtd"><fontconfig>'
                    '<include ignore_missing="yes">/etc/fonts/fonts.conf</include>'
                    + "".join(f"<dir>{d}</dir>" for d in dirs) + f"<cachedir>{tmp}</cachedir></fontconfig>")
    return dict(os.environ, FONTCONFIG_FILE=str(conf))


def rsvg(src, out, *args):
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(["rsvg-convert", str(src), "-o", str(out), *args], check=True, env=fontconfig_env(t))


def to_png(src, out, scale=1, engine="auto"):
    svg = Path(src).read_text(encoding="utf-8")
    _, _, w, h = viewbox(svg)
    if engine in ("auto", "chromium"):
        try:
            with browser() as b:
                page = open_page(b, page_html(svg, w, h), w, h, scale)
                page.screenshot(path=str(out), omit_background=True)
            return "chromium"
        except (ImportError, RuntimeError) as e:
            if engine == "chromium":
                raise SystemExit(f"Chromium engine unavailable: {e}")
    if not shutil.which("rsvg-convert"):
        raise SystemExit("No renderer found. Install one:\n  pip install playwright && playwright install chromium\n"
                         "  or rsvg-convert (apt install librsvg2-bin / brew install librsvg)")
    rsvg(src, out, "-w", str(round(w * scale)), "-h", str(round(h * scale)))
    return "rsvg-convert"


def marks(w, h, b, slug):
    """Crop marks for a trim box of w x h px that starts at (slug, slug)."""
    L, g, out = slug - b - 2, b + 2, []
    for x in (slug, slug + w):
        for y0, y1 in ((0, L), (slug + h + g, 2 * slug + h)):
            out.append(f"M{x},{y0}V{y1}")
    for y in (slug, slug + h):
        for x0, x1 in ((0, L), (slug + w + g, 2 * slug + w)):
            out.append(f"M{x0},{y}H{x1}")
    return "".join(out)


def to_pdf(srcs, out, page_mm=None, bleed_mm=0, crop=False, engine="auto"):
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import RectangleObject
    writer = PdfWriter()
    used = "chromium"
    with tempfile.TemporaryDirectory() as t:
        ctx = None
        try:
            if engine == "rsvg":
                raise RuntimeError
            ctx = browser()
            b = ctx.__enter__()
        except (ImportError, RuntimeError):
            ctx, used = None, "rsvg-convert"
            if bleed_mm or crop:
                raise SystemExit("Bleed and crop marks need the Chromium engine.")
        for i, src in enumerate(srcs):
            svg = Path(src).read_text(encoding="utf-8")
            x, y, vw, vh = viewbox(svg)
            w, h = (page_mm[0] * MM, page_mm[1] * MM) if page_mm else (vw, vh)
            if abs(w / h - vw / vh) > 0.005:
                raise SystemExit(f"{src}: artwork ratio {vw/vh:.4f} does not match page ratio {w/h:.4f}. "
                                 "Set the viewBox to the page ratio instead of stretching or cropping.")
            f = Path(t) / f"{i}.pdf"
            if ctx:
                bl = bleed_mm * MM
                slug = bl + (6 * MM if crop else 0)
                k = vw / w
                vb = [x - bl * k, y - bl * k, vw + 2 * bl * k, vh + 2 * bl * k]
                W, H = w + 2 * slug, h + 2 * slug
                html = page_html(svg, w + 2 * bl, h + 2 * bl, vb,
                                 f"@page{{size:{W}px {H}px;margin:0}}body{{position:relative;width:{W}px;height:{H}px;overflow:hidden}}"
                                 f"body>svg:first-of-type{{position:absolute;left:{slug-bl}px;top:{slug-bl}px}}"
                                 "*{-webkit-print-color-adjust:exact;print-color-adjust:exact}")
                if crop:
                    html += (f'<svg style="position:absolute;left:0;top:0" width="{W}" height="{H}">'
                             f'<path d="{marks(w, h, bl, slug)}" stroke="#000" stroke-width=".35" fill="none"/></svg>')
                page = open_page(b, html, W, H)
                page.pdf(path=str(f), width=f"{W}px", height=f"{H}px", print_background=True, page_ranges="1")
                page.close()
            else:
                slug = bl = 0
                rsvg(src, f, "-f", "pdf", "-w", str(w), "-h", str(h))
            p = PdfReader(str(f)).pages[0]
            pw, ph = float(p.mediabox.width), float(p.mediabox.height)
            q = 0.75
            # Chromium rounds the page up, so measure from the top left with exact sizes
            box = lambda o, bw, bh: RectangleObject([o * q, ph - (o + bh) * q, min(pw, (o + bw) * q), ph - o * q])
            p.trimbox = box(slug, w, h)
            p.bleedbox = box(slug - bl, w + 2 * bl, h + 2 * bl)
            writer.add_page(p)
        if ctx:
            ctx.__exit__(None, None, None)
        writer.write(str(out))
    return used


def add_grain(im, amount, seed=7):
    """Soft monochrome paper grain. 0.03 is barely there, 0.08 is strong."""
    import numpy as np
    from PIL import Image
    a = np.asarray(im.convert("RGBA")).astype("float32")
    rng = np.random.default_rng(seed)
    g = rng.normal(0, 1, a.shape[:2]).astype("float32")
    g = (g + (np.roll(g, 1, 0) + np.roll(g, 1, 1)) / 2) / 1.22
    a[..., :3] = np.clip(a[..., :3] + g[..., None] * 255 * amount * 0.5, 0, 255)
    return Image.fromarray(a.astype("uint8"), "RGBA")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("svg", nargs="+")
    ap.add_argument("-o", "--out", required=True)
    ap.add_argument("--scale", type=float, default=1)
    ap.add_argument("--quality", type=int, default=90)
    ap.add_argument("--grain", type=float, default=0)
    ap.add_argument("--page", help="PDF trim size in mm, e.g. 210x297 (A4) or 148x210 (A5)")
    ap.add_argument("--bleed", type=float, default=0, help="PDF bleed in mm; artwork must extend past the viewBox")
    ap.add_argument("--marks", action="store_true", help="PDF crop marks")
    ap.add_argument("--engine", choices=["auto", "chromium", "rsvg"], default="auto")
    a = ap.parse_args()
    out = Path(a.out)
    kind = out.suffix.lower()
    if kind == ".pdf":
        page = tuple(float(v) for v in a.page.lower().split("x")) if a.page else None
        print(f"{out}  engine={to_pdf(a.svg, out, page, a.bleed, a.marks, a.engine)}  pages={len(a.svg)}")
        return
    if kind not in (".png", ".webp"):
        raise SystemExit("Output must end in .png, .webp or .pdf")
    if len(a.svg) > 1:
        raise SystemExit("Several inputs only make sense for a PDF.")
    tmp = out.with_suffix(".tmp.png")
    engine = to_png(a.svg[0], tmp, a.scale, a.engine)
    if kind == ".png" and not a.grain:
        tmp.replace(out)
    else:
        from PIL import Image
        im = Image.open(tmp)
        if a.grain:
            im = add_grain(im, a.grain)
        if im.mode == "RGBA" and im.getextrema()[3][0] == 255:
            im = im.convert("RGB")
        im.save(out, quality=a.quality, method=6) if kind == ".webp" else im.save(out, optimize=True)
        tmp.unlink()
    from PIL import Image
    print(f"{out}  engine={engine}  size={'x'.join(map(str, Image.open(out).size))}")


if __name__ == "__main__":
    main()
