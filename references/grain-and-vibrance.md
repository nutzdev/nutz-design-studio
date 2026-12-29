# Vibrant colour and grain

Contents: ground rules · why work looks dark · building a bright palette · grain that follows form · halftone, ink and overprint · warmer people · file size · checks

## Ground rules

- **Light or bright ground by default:** cream, warm white, butter, lemon, peach, coral, pink, aqua, lime. In a batch of ten, at least eight. A dark ground needs a reason in the message or the brand.
- **Three to five colours,** plus skin and white: one dominant ground, one or two vivid accents, one deep colour for type. Two inks can be enough.
- **An approved brand palette or logo comes first** and is never recoloured to suit this guide.
- **Flat shapes stay flat.** No bevels, drop shadows, glows, vignettes or muddy browns.

## Why work looks dark

Near-black used for hair, type, outlines, lids and shadows at the same time. Each choice is reasonable, and together they put a quarter of the picture in shadow. Unless the brief wants gravity, or the brand is black, use this rule:

**The darkest colour in the picture is a saturated deep colour, such as violet, blue, green or berry. Pure black appears only in a supplied logo.**

## Building a bright palette

1. **Choose a loud ground** first: sun yellow, hot pink, sky, mint, tangerine.
2. **Take the deep colour from the opposite side** of the wheel and use it for type and the heaviest shape. Violet on yellow, berry on mint, cobalt on peach.
3. **Add two or three clean mids** of clearly different hue. Keep them near full strength.
4. **Give every colour a family of three:** base, a richer shade and a lighter tint. The shade shifts in hue as it gets darker: yellow to orange, pink to magenta, orange to red, sky to cobalt. Shading with black or grey makes colour dirty.
5. **Use white** for breathing space and sparkle.

Squint test: the piece should still look bright. If more than about 15% of it is very dark, move one dark area to a mid colour.

Bright is not always right. For a serious health message, bad news, luxury or a muted brand, the brief decides.

## Grain that follows form

`grain()` and `Doc.shaded()` in `vector_kit.py` spray small specks along the shadow edge of a shape. They are real vector paths, so no filter and no bitmap is needed, and the artwork stays editable.

```python
d.shaded(sleeve, "#FF5B22", "sleeve", shade="#D42A12", reach=(26, 26), light="#FFA25C", density=.66, size=1.9)
```

- `reach` points from the light to the shadow. **Keep one light direction** for the whole picture.
- Make it about a quarter to a third of the width of the form: 20 to 30 for a sleeve, 90 to 190 for a large body.
- Speck size at 1080 px: 1.5 on faces and hands, 1.9 on clothes and props, 2.4 on large areas and grounds.
- The shade colour comes from the same family. The light is optional. Use it on the main forms only.
- Leave clean, flat areas, especially behind type and logos. If everything is grainy, nothing has form.
- Use `id`s starting with `grain-`. The validator then allows many segments in that one path, and anyone can hide the grain layer.

`render.py --grain` is something else: an even paper texture over the whole bitmap.

`shade="auto"` and `light="auto"` take the pair from `family(colour)`, which turns the hue as it deepens. Shapes that run off the page are not shaded at the page edge, so carousel bands still join.

## Halftone, ink and overprint

| Look | Tool | Suits |
|---|---|---|
| Spray or stipple | `grain`, `d.shaded(...)` | People, clothes, soft objects |
| Dot screen | `halftone`, `d.shaded(..., screen=True)` | Large simple forms, letters, retro and event work |
| Worn print | `ink(d, .05)` filled with the paper colour | Big flat areas, display type outlines |
| Band to band | `grain` with a long, one-way `reach` | Colour blocks, skies, abstract work |

**Overprint.** Two inks that cross make a third. Draw the overlap as its own shape, by clipping one form with the other, and give it the mixed colour: yellow and blue to green, pink and blue to violet, yellow and pink to red. A shift of 3 to 6 px between a fill and its line gives the feel of misregistration. Use it on display shapes, never on text people have to read.

One texture per piece leads. A second may appear in one place. Keep texture inside the drawing and off the practical text.

## Warmer people

- `happy_face()` adds the basics to a `head()` profile.
- Open a face with a smile, a curved happy eye, an eyebrow and speckled blush. A closed, level eye reads as tired.
- Hair in a deep colour, in two pieces: one behind the head and a fringe in front, with a lighter speckled edge.
- Skin gets a redder, richer shade, never grey.
- One small personal detail, such as an earring, a rolled cuff or a sock.
- A collar or neckline over the neck, so that it does not end in a straight cut.

## File size

Grain adds weight: roughly 0.3 to 2 MB for a full poster. For web use, export WebP or PNG. For light SVGs, shade only the main subject or raise the speck size.

## Checks

- [ ] `review_layout.py` does not say "reads dark" or "reads muted"
- [ ] Squint: still bright?
- [ ] Shadows all fall the same way
- [ ] No specks under small text
- [ ] Colours stay clean where grain is densest
