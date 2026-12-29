# Typography

Contents: choosing · bundled fonts · scale · spacing · line breaks · optical alignment · type with image · Tamil and other scripts

## Choosing

Decide what the voice sounds like, then find a face that has it. One family with contrast in size and weight beats two similar families. A second family must differ in structure (serif with grotesque, condensed with wide), not just in name. Three is the limit, counting a script companion such as Tamil.

If the brand names a font, use it. If you do not have a licensed copy, use the nearest open font and tell the user which one you substituted. Never bundle or fetch a commercial font.

## Bundled fonts

| Family | Weights | Voice | Good for |
|---|---|---|---|
| Bricolage Grotesque | 200 to 800 | Lively, slightly odd | Start-ups, retail, blunt headlines |
| Instrument Sans | 400 to 700 | Neutral, exact | Swiss layouts, text |
| Big Shoulders | 100 to 900 | Tall, industrial | Sport, events, long words |
| Young Serif | 400 | Warm, heavy | Food, craft, friendly retail |
| Instrument Serif | 400, italic | Elegant, narrow | Health, culture, quiet posters |
| DM Mono | 400 | Technical | Data, codes |
| Anek Tamil | 100 to 800 | Clear, modern | Tamil, and Latin set with it |

They cover common needs. They are not a house style, so look further when the brief calls for it. `NDS_FONT_DIR=/path/to/fonts` adds a folder.

## Scale

Pick a ratio and stay on it: 1.25 for dense information, 1.5 for social, 2 or more for posters. A poster often needs only two sizes, at least 4:1 apart.

Minimums on a 1080 px wide social canvas: supporting text 28 px, brand or legal line 22 px. For a phone, check at 375 px wide.

Fit big type to a measured width, do not guess:

```python
size = font_kit.fit("EVERY LAP", 952, "Big Shoulders", 900, tracking_em=-.01)
```

## Spacing

| Setting | Tracking | Line height |
|---|---|---|
| Display over 100 px | -0.05 to -0.01 em | 0.82 to 1.0 |
| Heading 40 to 100 px | -0.03 to 0 em | 1.0 to 1.15 |
| Text under 40 px | 0 | 1.25 to 1.45 |
| Small capitals or codes | +0.03 to +0.08 em | 1.3 |

Tight leading is judged by the actual letters. If a descender meets an ascender, open the leading or change the break. Kerning is on by default; look at pairs such as AV, To, 11 and the space before punctuation at display sizes.

## Line breaks

Break by sense: "Feeling fine / isn't a reading." Never leave a preposition or a single short word stranded, and avoid breaking a name. Set each display line as its own `<text>`, so the break cannot move.

## Optical alignment

- Large letters have side bearings. Pull a 100 px or larger headline left by about 4 to 6% of its size, so the stem lines up with small text below.
- Round letters and points overshoot. Let O, A and W pass the line slightly.
- Hanging punctuation: opening quotes and bullets sit outside the margin.
- Centre by eye. A line ending in a full stop looks off to the left if centred by the numbers.

## Type with image

- Give type its own quiet area, or make it part of the picture. Text laid over busy art with a shadow behind it is neither.
- Text may touch or pass behind an object only when it is clearly deliberate and still readable.
- Repeat something from the drawing in the type choice, such as softness, weight or angle.

## Tamil and other scripts

- Use a font with the script. `font_kit.missing_glyphs()` and the validator check coverage.
- No letter-spacing. It breaks the relation between consonants and their signs. The validator treats it as an error.
- Tamil words are long. Expect 1.3 to 1.8 times the width of the English, and use `fit()`.
- Vowel signs rise above and drop below. Use a line height of at least 1.25 for display and 1.5 for text.
- Match by colour on the page, not by point size. Tamil at 90 to 95% of the Latin size often looks equal.
- Never split between a consonant and its sign, for example கே or ளி. Break at spaces.
- Tag the language: `xml:lang="ta"`.
- Chromium, librsvg and `outline_text.py` all shape through HarfBuzz. PIL without Raqm does not, so do not draw Tamil with it.
- Have a fluent reader approve translations. Offer the literal meaning alongside your Tamil if you wrote it.
- Right-to-left scripts: mirror the layout, not only the text. No right-to-left font is bundled.
