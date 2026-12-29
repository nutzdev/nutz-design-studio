# Accessibility

- **Contrast.** 4.5:1 for text, 3:1 for large text. For shapes that carry information, 3:1 against what is next to them. These are the WCAG 2.2 AA levels.
- **Not by colour alone.** Label data directly. Add position, shape or a word to any red and green difference.
- **Type size.** Judge at viewing size, not canvas size. 28 px on a 1080 px canvas is about 10 px on a phone.
- **Plain words.** Public information should read easily for someone tired, worried or reading a second language. Short sentence, one action.
- **Alt text.** Offer it with every social image. Say what happens in the picture and include all the words on it. Skip "image of".
- **In the SVG.** `<title>` and `<desc>` with `role="img"`. `outline_text.py` keeps the words as `aria-label`.
- **Language.** Mark text with `xml:lang` so that screen readers pronounce it.
- **Patterns.** Avoid high-contrast fine stripes over large areas. They shimmer on screens and can trigger migraine.
- **People.** Show a range of bodies, ages and aids as part of ordinary scenes.

Report what you measured. A contrast check is not an accessibility audit, so do not call the piece "WCAG compliant" on the strength of one.
