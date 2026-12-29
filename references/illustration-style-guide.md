# Illustration style guide

Contents: figure principles · proportion · gesture · heads and hands · clothes · props · line drawing and two inks · crowds · variety · other illustration approaches · checks

A method for flat figurative illustration in the broad tradition of mid-century poster art and contemporary editorial work. It describes principles anyone may use. Never aim at a named artist's style, and never trace.

## Figure principles

1. **Gesture before anatomy.** Draw the action as one line from the hand doing the work to the foot carrying the weight. Every limb supports that line.
2. **Distort for the story.** Lengthen the limb that does the verb. Reaching: a very long arm. Carrying: a wide back and small head. Resting: legs that pour. If everything is exaggerated, nothing is.
3. **Shapes, not outlines.** Separate forms by colour or by overlap. Lines are for a closed eye, a seam, a string, unless you chose the line manner below.
4. **Silhouette first.** Fill the figure with one dark colour. If you cannot tell what the person is doing, change the pose, not the detail.

## Proportion

| Character of figure | Heads tall | Notes |
|---|---|---|
| Natural | 7 to 7.5 | Corporate and public information |
| Editorial | 8.5 to 10 | Small head, long limbs; the default for conceptual work |
| Monumental | 11 or more | Tiny head, huge hands or coat; use for power, care or labour |
| Child | 4.5 to 5.5 | Short legs, larger head; never sexualised, never styled as a small adult |

Limb width at 1080 px wide, for a figure about 700 px tall: upper arm 55 to 75, wrist 25 to 38, thigh 80 to 120, ankle 30 to 45. Tapering is what stops tubes looking like pipes.

## Gesture

- Shoulders and hips tilt in opposite directions when weight is on one leg.
- Keep joints soft. Give an elbow or knee one spline node, set slightly beyond the straight line between its neighbours.
- Left and right should never mirror. Move one hand higher, turn one foot.
- Show effort at the contact point: fingers wrapped round the rope, a foot braced on the wall.

## Heads and hands

`head()` returns a simple profile and a mapping function. `hair()` offers six silhouettes to start from; adjust them for the person you are drawing. `hand()` has five poses: open, flat, point, grip, drop.

- Usually one feature is enough: a closed eye, or a dot, or a mouth line. Skip the face when the figure is under about 300 px tall.
- Hands carry the acting. Draw them a little too large.
- Check the thumb side. Use `flip=True` when the thumb ends up below a hand that should be seen from above.
- Tuck the neck under the collar by drawing the head before the shirt.

## Clothes

Cut clothing as one or two large shapes that ignore the body in places: a coat as a trapezoid, a sleeve wider than the arm. One pattern per figure at most, following the form (`limb_bands`). The pattern should sit where the action is.

## Props

Draw props with the same hand as people: same corner softness, same level of detail. Pick the one detail that identifies the object (the ribs of a trolley, the spiral of a roll) and leave the rest out. Two or three small secondary objects can carry humour or context. A fourth is clutter.

## Line drawing and two inks

A second manner beside flat fills. It suits food, drink, retail, music, print on one or two inks, and anything that should feel like a stamp or a sign.

- **One line weight** for the whole figure, 1.2 to 1.6% of the canvas width. A thinner line only for the face and fingers, at about 60%.
- **Balance line with mass.** Fill two or three areas solid (hair, shorts, shoes), so that the figure has the same weight as the headline. A drawing made only of lines looks weak next to heavy type.
- **Fill outlined shapes with the ground colour**, not with nothing. Then front limbs cover back limbs cleanly.
- **Reverse it** inside solid areas: details become gaps in the ground colour.
- **Two colours are a decision.** Shade, skin and depth all have to be solved with shape. If it needs a third, ask what the third would say.
- Line and flat fill can mix, but choose one to lead. Do not outline everything in a flat-colour piece.

`d.path(limb(...), PAPER, stroke=INK, stroke_width=15)` draws an outlined limb.

## Crowds and scenes round a headline

- Place the headline first and give each figure a zone. Vary their scale by about 1 to 1.4, not more.
- Every person has a different job, and one of them deals with the headline itself.
- Repeat three or four colours across clothes and props, so that the eye travels round.
- Give each figure or pair a short ground line, or a shared surface. Figures without one look pasted on.
- Mix facing directions, but let most of them lead inwards.
- Three to five well-drawn figures beat twelve copies. Leave clear space between silhouettes.

## Big and cropped

This is an exception to the zoomed-out default. Use it when asked, or when closeness is the idea. For a confident, close view, let figures run off the canvas at the knee or shoulder, at 1.5 to 2 times the size that would fit. Join clothing and body into very few large masses.

## Variety and respect

- Choose age, build, skin, hair and dress from the audience and place in the brief. Do not default to one body.
- Skin tones are drawn colours and must sit in the palette. Mix real browns, tans and pinks. A palette where everyone is an invented colour, such as pink, green or blue, can be a real style choice when the whole picture is unreal. Do not use one blue or grey figure to dodge the question of who is pictured.
- Show people doing skilled things. Avoid costume as shorthand for a culture, and avoid making disability or age the joke.
- Within one conversation, change figure, pose and viewpoint between pieces unless you are drawing a series.

## Other approaches

| Approach | Build it with |
|---|---|
| Object as hero | One object at impossible scale, no people |
| Cutaway or landscape | Strata, cross-sections, tiny figures for scale |
| Letterform as image | Real glyph outlines measured with `font_kit.contours()` |
| Pattern and tile | One rule, a few exceptions, no random scatter |
| Diagram as picture | Data drawn to scale as a physical thing: ribbon, pour, stack |
| Icon family | Fixed grid, two stroke or mass weights, one corner rule, shared viewpoint |

## Checks before moving on

- Shrink to 200 px: is the action still clear?
- Do limbs join the body inside a shape, with no cap showing over clothing?
- Is there a stray sliver of background between overlapping shapes?
- Does any limb line up exactly with an edge behind it?
- Would another figure in the same pose tell the same story? Then the pose is not specific enough.
