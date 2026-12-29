# Carousels and multi-page sets

Contents: plan · system · slide jobs · continuity · build · check

## Plan

Write the story as one sentence per slide before any design. If two slides say the same thing, merge them. If a slide needs more than about 25 words, split it. Fewer strong slides beat a padded ten.

## System: what stays and what moves

| Fixed on every slide | Changes on every slide |
|---|---|
| Canvas, outer margin, text start edge | Picture and its composition |
| One or two typefaces, two or three sizes | Ground colour, from the same palette |
| Palette, character design, drawing manner | Scale: wide view, close-up, object, type only |
| Brand position, if there is one | Where the weight sits |

Put the fixed parts into shared functions, so that they cannot drift.

## Slide jobs

- **Opening:** the strongest image and the fewest words. It must work alone in a feed, cropped to a square in the grid.
- **Middle:** one point each. Change the shot each time, like a film: far, near, detail.
- **Turn:** somewhere past the middle, break the pattern once with an all-type slide, a reversed ground or an extreme close-up.
- **Ending:** finish the thought. Add a call to action only if asked or clearly needed, and only one.

## Continuity

Pick one device and commit:

- **A changing object.** The same form gets a new job on each slide.
- **A line that travels.** It leaves the right edge at a height and enters the next slide's left edge at that height.
- **A camera move.** Each slide is further into one large scene.
- **A character in progress.** The task is a little further on each time.

Arrows and "swipe" labels are a sign the pictures are not pulling.

## Build

One script, one function per slide, shared constants at the top. Export PNGs, and a PDF for LinkedIn documents:

```bash
python scripts/render.py slide-1.svg slide-2.svg slide-3.svg -o carousel.pdf
```

## Check

```bash
python scripts/review_layout.py slide-*.svg --margin 72 --carousel
python scripts/contact_sheet.py slide-*.svg -o sheet.png
```

Look at the contact sheet. You should be able to tell that the slides belong together, and tell each one apart.
