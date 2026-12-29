# Print

Contents: sizes · bleed · resolution · colour truthfully · checklist

## Sizes

| Format | Trim in mm | Suggested viewBox |
|---|---|---|
| A5 | 148 × 210 | 874 × 1240 |
| A4 | 210 × 297 | 1240 × 1754 |
| A3 | 297 × 420 | 1754 × 2480 |
| A2 | 420 × 594 | 2480 × 3508 |

Vectors have no resolution. The viewBox only needs the right ratio. Keep text above 7 pt in print, and above 8 pt when reversed out of a colour. At a viewBox of 1240 for 210 mm, 1 pt is about 2.1 units.

## Bleed

Artwork that reaches the edge must continue past it. Create the document with bleed so that the background extends, and draw edge shapes long:

```python
d = Doc(1240, 1754, "…", bleed=24)    # a little over 3 mm at this scale
```

```bash
python scripts/render.py poster.svg -o poster-print.pdf --page 210x297 --bleed 3 --marks
```

The script sets TrimBox and BleedBox and adds crop marks outside the bleed. Keep type at least 5 mm inside the trim, more for posters that will be framed. Ask the printer for their bleed. 3 mm is common, and some want 5.

## Resolution

A raster made for print needs 300 pixels per inch at final size, or 150 for large posters read from a distance. A4 at 300 is 2480 × 3508: `--scale 2` from a 1240-wide viewBox. Add grain only to a raster made at final size.

## Colour, truthfully

The PDF is **RGB**. It is not CMYK, not PDF/X, and has no output profile. Say so. Many printers convert RGB themselves. If the job needs CMYK, spot colours or overprint, the file has to be converted and checked in a tool that supports it (Scribus, Illustrator, Acrobat, or Ghostscript with the printer's ICC profile). Do not call it print-ready before that is done.

Bright greens, oranges and electric blues lose the most in CMYK. Warn about them early. For large dark areas, ask the printer for their rich black recipe.

## Checklist

- Page and trim size confirmed with `pdfinfo -box`
- Background extends through the bleed on all four sides
- Type inside the safe area
- No hairline thinner than 0.25 pt
- Fonts embedded (`pdffonts`) or outlined. Chromium embeds variable fonts as Type 3, which some printers reject. For print, outline the SVG first and export the outlined copy
- Recipient told that the file is RGB
