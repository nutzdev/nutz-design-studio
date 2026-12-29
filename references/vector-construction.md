# Vector construction

Contents: file structure · using the kit · paths · colour and strokes · symbols · compatibility

## File structure

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1350" width="1080" height="1350" role="img" aria-labelledby="art-title art-desc">
  <title id="art-title">…</title>
  <desc id="art-desc">What the picture shows, in a sentence</desc>
  <rect id="background" …/>
  <g id="scenery">…</g>
  <g id="character-baker">…</g>
  <g id="props">…</g>
  <g id="typography">…</g>
</svg>
```

- One group per thing somebody might move, hide or recolour. Characters, props, type and background are always separate.
- Name by meaning: `sleeve-stripes`, `left-message-line-2`. Not `path47`.
- Split a character into two groups when something passes between its limbs (`character-front-limbs`).
- Draw order is depth order, back to front.

## Using the kit

`scripts/vector_kit.py` writes ordinary path data. Work in a short Python file so that a change of pose is a change of coordinates.

```python
from vector_kit import *
d = Doc(1080, 1350, "Title", "Description", bleed=0)
d.background("#F2E8D8")
with d.group("character-potter"):
    arm = [(420, 610), (560, 720), (690, 640)]      # shoulder, elbow, wrist
    d.path(hand(690, 640, -30, 70, "grip"), SKIN, id="hand")
    d.path(limb(arm, [72, 60, 36], end="flat"), SHIRT, id="sleeve")
    d.path(limb_bands(arm, [72, 60, 36], 7, duty=.4), CREAM, id="sleeve-stripes")
d.save("potter.svg")
```

| Function | Use |
|---|---|
| `limb(pts, widths)` | Tapered tube: arms, legs, hoses, stems, roads |
| `limb_line`, `limb_bands` | Lines along a limb, stripes across it |
| `spline(pts, closed)` | Smooth edge through points: clothes, water, hills |
| `blob`, `leaf`, `arc_ring`, `circle`, `rect`, `poly` | Basic forms |
| `grain`, `Doc.shaded` | Speckled shading that follows a form, as vector paths |
| `head`, `hair`, `hand`, `shoe` | Starting forms for figures |
| `d.zoom_out(scale, anchor)`, `d.zoom_end()` | Shrink a scene to give it air, keeping one point fixed |
| `place(x, y, angle, scale, flip)` | Rotate or mirror a prop without nested transforms |

The kit supplies forms, not finished characters. If several pieces start to share the same head and shoe, redraw them.

## Paths

- Fewest nodes that hold the curve. Three to five centre-line nodes make a limb. If a tube looks lumpy, remove nodes before you add any, or raise `per`.
- A bend tighter than half the limb width folds the inner edge. Move the elbow out or narrow the limb there.
- Close every filled path. Overlap neighbouring shapes by a few pixels, so no hairline shows between them.
- Keep any path under 400 segments. The validator warns above that, except for paths whose id starts with `grain`.
- One decimal place is enough at these sizes.

## Colour and strokes

- Flat fills as attributes, not CSS classes: more editors keep them.
- Strokes only where a real line is meant. Convert to fills if the art will be scaled non-uniformly or cut.
- No filters in the master. For shading, use vector grain (`Doc.shaded`). For paper texture, use `render.py --grain` on the raster.
- A gradient needs a reason, such as a sky or a heat scale. Flat colour is the default.

## Symbols

Use `<symbol>` with `<use>` for identical repeats: tiles, icon libraries, crowd elements. Avoid it for anything a designer will want to change one at a time.

## Compatibility

| Feature | Illustrator | Figma | Inkscape | Browser |
|---|---|---|---|---|
| Paths, groups, ids | yes | yes, ids become layer names | yes | yes |
| Live text | if font installed | if font available | if font installed | if font loaded |
| `clip-path` | yes | yes, as mask | yes | yes |
| `mask`, blend modes | partly | partly | partly | yes |
| Filters | rasterised | mostly dropped | yes | yes |
| `foreignObject`, scripts | no | no | no | yes |

This table reflects general behaviour of these tools, not a test of every version. The gallery files are tested in Chromium and librsvg only. When a client will open the file in a particular editor, send the outlined copy too.
