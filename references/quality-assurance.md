# Quality assurance

Contents: order of work · what scripts prove · looking · scoring · reporting

## Order of work

1. `validate_svg.py`: is the file sound?
2. `render.py`, then **open the image**.
3. `review_layout.py`: is the type safe and readable?
4. Fix, and repeat from 1. Stop when a full pass finds nothing worth fixing.

## What the scripts prove

| Script | Finds | Cannot tell you |
|---|---|---|
| `validate_svg.py` | Broken XML and paths, missing viewBox, rasters, external links, duplicate or meaningless ids, missing glyphs, tracked Tamil, wrong size | Whether it looks right |
| `review_layout.py` | Clipped type, margin breaches, type on type, contrast on real pixels, dark or muted designs, grain under small type, drifting carousel margins, repeated slide layouts | Type hitting artwork of a similar colour, bad drawing, weak idea |
| `contact_sheet.py` | Nothing by itself. It puts the set side by side for you | |

An error can be deliberate, such as a headline that bleeds. Use `--allow-overlap id` and be sure that it looks deliberate.

## Looking

Look at full size, then at about 200 px wide.

- [ ] Does type run over artwork anywhere? Look at every line end.
- [ ] Faces, wrists, elbows, feet: does anything bend the wrong way or show a seam?
- [ ] Slivers, near-touches, shapes that stop short of the canvas edge
- [ ] Framing: is there air on every side, and is the whole subject visible?
- [ ] Lumpy curves
- [ ] Dark on dark or light on light where two objects meet
- [ ] Unplanned empty corner, or a layout that sits in the middle of nothing
- [ ] Tamil and accented letters formed correctly
- [ ] Every word is one the user asked for or needs

## Scoring

For substantial work, score 1 to 5 privately. Anything at 3 or below gets another round before delivery.

| Aspect | 5 looks like |
|---|---|
| Idea | Understood with the words covered, and not seen before |
| Drawing | Confident silhouettes, no accidents |
| Hierarchy | First, second and third read are obvious |
| Type | Breaks, spacing and alignment all decided |
| Colour | Every colour has a job; works in greyscale |
| Brand | Could not belong to a competitor |
| Space | The empty area has a shape |
| Craft | Clean file, correct size, named layers |

## Reporting

Report only what you ran, and what it said. "Checked for clipping and contrast; lowest is 5.4:1" is useful. "Fully tested" is not. If something could not be checked, such as Illustrator import or a CMYK proof, say so.
