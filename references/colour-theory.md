# Colour

Contents: colour has jobs · building a palette · harmony that is not a formula · contrast · across a set · handling brand colours

## Colour has jobs

Before picking hues, write the jobs: ground, main subject, accent that carries the message, skin or material, type. Three to five colours normally cover it, not counting skin and white. A colour with no job goes.

Share of area matters more than hue. A useful start is 60 ground, 25 main, 10 support, 5 accent. The accent appears where the idea happens and as few other places as possible.

## Building a palette

1. Start from something in the subject: rusted steel, rasam, a night with a lit phone. It gives a reason for the choice.
2. Set the values first. In greyscale you should see at least three clear steps: light, middle, dark.
3. Mix one loud colour with quieter neighbours. Five saturated colours cancel out.
4. Replace black with a saturated deep colour from the palette, unless hard black is the point. See [grain-and-vibrance](grain-and-vibrance.md).
5. Add one slightly wrong colour, such as pink beside brown or lilac beside orange. It is what makes the palette memorable.

## Harmony that is not a formula

| Relation | Feels | Watch for |
|---|---|---|
| Neighbouring hues, wide value range | Calm, rich | Subject sinking into ground |
| Opposites, one muted | Energetic, clear | Vibrating edges when both are bright |
| Warm ground, one cool accent | Friendly, focused | Cool accent used twice too often |
| Pastel ground, dark silhouettes | Contemporary editorial | Everything pastel, no anchor |
| One hue plus dark and light | Confident, cheap to print | Needs strong shapes |

Avoid the current defaults: indigo to violet gradients, cream with terracotta for everything, near-black with one neon.

## Working with two or three

Try the piece in two colours first, and add only what the idea needs. Two strong colours and very large shapes carry further than six polite ones. A bright ground does much of the work: choose it as the first decision, not as what is left behind the picture.

## Contrast

- Text: 4.5:1. Large text (about 24 px regular or 19 px bold at the size it is viewed): 3:1. `review_layout.py` measures it against rendered pixels.
- Neighbouring shapes that must be told apart: aim for 1.6:1 or a clear hue change.
- Red next to green, or blue next to purple, must also differ in lightness.

## Across a set

Keep the same six or so colours and rotate which one is the ground. The set stays related and each page is new. Keep skin and character colours fixed.

## Handling brand colours

- Use exact values. Do not lighten a brand colour for harmony without saying so.
- A brand palette of two colours usually needs a neutral and a skin range. Add those quietly and mention them.
- If the brand colours cannot meet contrast together, keep them for shapes and set type in the neutral.
- `python scripts/brand_config.py brand.json` prints which pairs can carry type.
