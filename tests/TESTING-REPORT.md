# Testing report, version 1.0.0

Date: 29 December 2026. Environment: Linux, Python 3.13.18, Chrome for Testing 159, Playwright 1.63, librsvg 2.58.0.

> Update for 1.1.0 and 1.2.0, same day: the gallery was redrawn in bright palettes with vector grain. The suite now has 43 tests, all passing. It adds grain, halftone, brightness and grain-under-type checks. In 1.1.0 the lowest contrast in the gallery is 3.1:1 or better on large type and 4.5:1 or better on small type. SVGs now hold thousands of small specks each, at 0.1 to 1.5 MB per file. Rows below that give older contrast figures describe 1.0.0.

## Run and passed

| Area | What was done | Result |
|---|---|---|
| Specification | `agentskills validate` (reference validator) on the folder, plus own frontmatter and length tests | Valid |
| Automated tests | `python -m unittest discover -s tests` | 34 of 34 pass |
| Checks catch faults | Validator and layout review run on files with planted faults | All planted faults reported |
| SVG masters | 19 artworks: valid, no rasters, no external links, unique meaningful ids, no filters or gradients | 0 errors, 0 warnings |
| Layout | 19 artworks at the margins in each `design.json` | 0 errors. 1 warning accepted, see below |
| Type contrast | Measured on rendered pixels | Lowest 3.4:1, on large lettering. The carousel brand lines and one subtitle (34 and 46 px) are 3.7:1, which passes only as large type. Everything else is above 5:1 |
| Tamil shaping | Glyph order checked for கே. All Tamil compared live against outlined, and in both renderers | Match |
| Outlined copies | 17 artworks with type, pixel comparison with live text | Under 0.5% of pixels differ |
| Second renderer | 19 artworks in Chromium and librsvg | Under 1% of pixels differ |
| Raster export | PNG at 1x and 2x, WebP size, exact colour, grain leaves the master unchanged | Pass |
| Print PDF | A4 with 3 mm bleed: trim 210 × 297 mm and bleed 216 mm within 0.05 mm, no raster images, looked at by eye | Pass, RGB |
| Carousel | Five pages in one PDF, same size, steady left margin, no repeated composition | Pass |
| Fonts | Licence file, embedded licence text and embedding flag for all 9 font files | All OFL-1.1, flag 0 |
| Clean install | Packaged ZIP unpacked in a folder with spaces in its name, new virtual environment, `requirements.txt` only | Pass |
| Without Chromium | Playwright hidden, exports through rsvg-convert | PNG and PDF work. Bleed refuses with a clear message |
| Private data | Search for keys, tokens, machine paths, internal product names in the skill | None found |

## Looked at by eye

Every one of the 19 artworks was rendered and viewed. Faults found and fixed before release included: headline running off the canvas (three Tamil slides), supporting text over a sleeve and over a leg, a dark head against a dark headline, a call to action hidden behind an object, a sliver of background under the water, uneven stripes, and a lumpy hose.

The visual review was done by the AI that made the work. No independent designer has reviewed it yet.

## Accepted warnings

- `04-healthcare`: headline line boxes overlap by 13 px. The letters do not touch.

In pieces 11, 13 and 15 the letters are part of the drawing, so letter-to-letter overlap is not checked and contrast is measured against the main background. Legibility was judged by eye.

## Not tested

| Area | Why | How to test |
|---|---|---|
| Activation in a live agent | No signed-in agent was available in the build environment | Prompts in `activation-cases.json` |
| Working beside a brand skill in a live agent | Same reason. Only the written precedence rules exist | Last section of `activation-cases.json` |
| Import into Illustrator, Figma, Inkscape | Not installed | Open live and outlined files, check layer names |
| macOS and Windows | Linux only | Run the test suite |
| Tamil wording | Shaping is tested, but no fluent reader has approved the copy | Ask one |
| CMYK and press proof | Not supported by the renderer | Printer's workflow |
| Similarity to the 20 studied works | Compared by eye by the AI only. Two palettes were changed for being too close | Maintainer compares by eye |
| Similarity to the LinkedIn visual reference | The link could not be opened | Maintainer compares by eye |
