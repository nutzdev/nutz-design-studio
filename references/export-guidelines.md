# Export

Contents: which format · commands · platform sizes · hand-off · design specification

## Which format

| Format | For | Note |
|---|---|---|
| SVG, live text | The master | Needs the fonts to look right elsewhere |
| SVG, outlined | Hand-off to people without the fonts | Text no longer editable |
| PNG | Social posts, chat, previews | Flat art stays crisp |
| WebP | Websites | Check it after upload; some platforms re-encode |
| PDF | Print, documents, LinkedIn carousels | RGB, vector |

## Commands

```bash
python scripts/render.py art.svg -o art.png --scale 2
python scripts/render.py art.svg -o hero.webp --quality 88
python scripts/render.py art.svg -o art-grain.png --grain 0.04
python scripts/outline_text.py art.svg -o art.outlined.svg
```

`--engine rsvg` forces the lightweight renderer. The default tries Chromium first. Compare them if a file will be opened in several tools.

Grain changes only the raster. Keep it at 0.03 to 0.05 for flat colour. PNG files with grain get much larger, so WebP is better for the web.

## Platform sizes

Ask for the size before every new design. This table helps to turn the answer into a canvas.

| Placement | Size | Keep clear |
|---|---|---|
| Instagram portrait | 1080 × 1350 | Profile grid crops the edges; keep the subject central |
| Instagram square | 1080 × 1080 | |
| Story and Reels cover | 1080 × 1920 | About 250 px at the top and 340 px at the bottom for interface |
| LinkedIn landscape | 1200 × 627 | |
| LinkedIn document | 1080 × 1350 PDF | |
| Website hero | 1600 × 900 or wider | Leave a calm area if HTML text sits on it |
| Presentation | 1920 × 1080 | |

Platforms change their crops. If a campaign depends on one, check the platform's current guidance.

## Hand-off

Name files so they sort: `client-campaign-01-portrait.svg`. Send the master, the exports asked for, and nothing else. Mention fonts by name, with their licence, if the recipient will edit.

## Design specification

When a design will be extended by others, offer a short JSON file next to it:

```json
{
  "title": "Monsoon menu",
  "size": [1080, 1350],
  "mode": "retro-mid-century",
  "idea": "The rain cloud pours noodles",
  "palette": {"ground": "#5B1A33", "cloud and type": "#FBEBD3"},
  "type": [{"family": "Young Serif", "size": 142, "role": "headline"}],
  "margin": 64
}
```

Each gallery example has one as `design.json`.
