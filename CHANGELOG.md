# Changelog

Format: [Keep a Changelog](https://keepachangelog.com). Versions follow semantic versioning.

## [1.2.0] - 2026-12-29

### Added
- `zoom_out()` in the vector kit, and a framing check in `review_layout.py`.

### Changed
- Artwork is framed slightly zoomed out by default, with air on every side. Tight crops need a reason.
- Gallery scenes reframed to match.

## [1.1.0] - 2026-12-29

### Added
- Plugin manifest and Nutz icon in `.claude-plugin/`, so the repository also installs as a Claude plugin.
- `grain()` and `Doc.shaded()`: speckled shading that follows a form, as real vector paths.
- `references/grain-and-vibrance.md`: bright palettes, grain and warmer figures.

- `halftone()`, `ink()`, `family()` and `happy_face()`.
- `review_layout.py` warns when a design reads dark or muted, or when grain sits under small type.

### Changed
- The agent asks for the size before every new design, unless the request already gives it.
- All gallery pieces redrawn in bright palettes with form grain. Outlined copies are no longer stored; make them with `outline_text.py`.
- Bright palettes with a saturated deep colour are now the default, instead of near-black.

## [1.0.0] - 2026-12-29

First public version.

### Added
- `SKILL.md` with an eight-step design workflow and clear precedence for brand rules.
- Thirteen reference files and eight design modes, loaded only when needed.
- `vector_kit.py`: tapered limbs, hands, heads, hair, shoes, stripes, blobs and a layered SVG writer.
- `render.py`: PNG, WebP and PDF, with bleed, crop marks and optional raster grain.
- `validate_svg.py`, `review_layout.py`, `contact_sheet.py`: checks on the file and on the rendered result.
- `outline_text.py` and `font_kit.py`: measured type and correctly shaped outlines, Tamil included.
- `brand_config.py` and an example brand file.
- Seven open-licensed font families.
- Methods for joining type and image, line drawing in two inks, crowd scenes, and learning from references without copying them.
- Fifteen original gallery projects (19 artworks) with build scripts.
