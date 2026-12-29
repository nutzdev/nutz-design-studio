# Type and image as one thing

Contents: when · seven devices · how to build them · checks

A headline above a picture is the safe layout, and often the dull one. In many strong posters the words are an object in the scene. Read this when the headline is short, the brief wants impact, or a first layout feels like two separate halves.

## When it fits

- One to three words, or one word that can stand out from a longer line.
- The words name or imply something physical: weight, stairs, holes, noise, distance.
- Not for long text, legal or safety information, or a supplied logo. Never alter a logo to join in.

## Seven devices

| Device | What happens | Ask |
|---|---|---|
| **Force** | Type hangs, tips, sags, is lifted or squashed | What would this word weigh? |
| **Interlock** | A figure leans on, squeezes between or holds the lines apart | Which letter has a ledge, a gap or a hook? |
| **Substitution** | A drawn object takes the place of one letter with the same silhouette | Which letter already looks like something here? |
| **Architecture** | Letters are the stairs, wall, bridge or street | Can somebody live in this word? |
| **Container** | A shape from the subject, such as a pour, a leaf or smoke, holds the message | What does the product release or leave behind? |
| **Damage** | A letter is loose, missing, plugged, cut or repaired | Does the message involve a gap or a fault? |
| **Orbit** | Small scenes circle a large central headline | Is the point many people or many uses? |

Use one device per piece. Two compete.

**Double meanings.** Look for a word with two senses in the audience's own language, or a break that reveals a second word. A pun that works only in translation is not one. Check it with a speaker.

**Substitution limits.** Replace one letter, two at most, and keep the rest plain. Test it on someone who does not know the word. In Tamil and other scripts where a sign changes the vowel, replace a whole cluster or nothing.

## How to build them

Keep the letters live, one `<text>` for each, inside a group whose id starts with `lettering`:

```python
import font_kit
size = font_kit.fit("MONDAY", 810, "Big Shoulders", 900)
with d.group("lettering-as-load"):
    for i, (ch, x, w) in enumerate(font_kit.letters("MONDAY", "Big Shoulders", 900, size)):
        cx = left + x + w / 2                      # letter centre
        d.text(cx, bar(cx), ch, size, INK, "Big Shoulders", 900, id=f"letter-{i+1}",
               anchor="middle", transform=f"rotate({slope(cx):.1f} {cx:.1f} {bar(cx):.1f})")
```

- `font_kit.letters()` splits by shaped cluster, so Tamil signs stay attached.
- `font_kit.contours()` gives the box of each part of a glyph, such as the hole in an O, so that an object fits it.
- Define the force once, as a function (a curve, a slope, a baseline), and let both type and drawing read from it. Then they always meet.
- Give the word an accessible form in `<title>`, because separate letters are read out one by one.

## Checks

- [ ] Can it still be read in a second at 200 px?
- [ ] Do hands, feet and ledges really touch the letters? A gap of a few pixels kills it.
- [ ] Would another word work as well? Then the device is decoration.
- [ ] Is the practical text (date, place, action) plain and separate?

`review_layout.py` lets letters in a `lettering` group touch, and compares their contrast with the main background only. It cannot judge legibility here. You have to.

Examples: `examples/gallery/13-two-ink-monday` (force), `14-tamil-letters-library` (architecture and double meaning), `15-crowd-repair-fair` (damage and orbit), `11-typographic-noise` (damage).
