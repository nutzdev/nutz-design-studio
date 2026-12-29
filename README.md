# Nutz Design Studio

An open-source design skill for AI agents. It turns a brief into original posters, carousels, illustrations and infographics as editable SVG, then checks the rendered result before handing it over.

![Ten pieces from the gallery](examples/gallery/overview.png)

Works for any brand or industry. No paid API, no image-generation service, no account.

## The problem

Ask an AI for a poster and you usually get a gradient, a stock-looking figure, three icons and a headline that runs off the edge. The picture shows the topic instead of saying something about it, and the file cannot be edited.

This skill changes four things:

- **Idea first.** The agent has to find a visual metaphor that still works with the headline covered, and drop the obvious one.
- **Real drawing.** A small geometry kit builds figures, objects and patterns from clean curves in named layers.
- **Bright, printed character.** Light grounds, three to five clean colours, and grain or halftone drawn as real vectors.
- **Checked output.** Scripts measure clipped type, collisions, contrast, margins and file health on the rendered design. The agent also has to look at it.

## What it makes

Social posters and carousels · editorial and conceptual illustration · website hero, landing page and blog graphics · infographics · campaign, event and advertising creatives · educational posters · presentation illustrations · print promotions with bleed · icon families, spot illustrations and vector libraries

Eight design modes: editorial and conceptual, Swiss, contemporary minimalism, retro and mid-century, geometric and abstract, brutalist editorial, hand-crafted, corporate and professional. The agent picks from the brief.

## Gallery

Every piece was made with the tools in this repository. Brands are fictional and figures are sample data.

| | |
|---|---|
| ![Hammock between chat bubbles](examples/gallery/03-whatsapp-automation/art.png) **Messaging automation.** Two chat bubbles hold up the hammock. | ![Runway roll](examples/gallery/06-startup-seed-round/art.png) **Seed round.** The founder unrolls the runway. |
| ![Mending the land](examples/gallery/12-environment-mending/art.png) **Environment.** The river is the thread. | ![Slack Water](examples/gallery/10-abstract-slack-water/art.png) **Abstract.** Quarter turns that thin like a tide. |

![Neighbours repairing a broken headline](examples/gallery/15-crowd-repair-fair/art.png)

**Community event.** The headline has come apart, and the neighbours are fixing it.

A five-slide school carousel in Tamil and English. One question mark, five jobs:

![Vaanam School carousel](examples/gallery/05-education-carousel/sheet.png)

| # | Project | Mode | Source |
|---|---|---|---|
| 1 | E-commerce cart recovery | Editorial | [folder](examples/gallery/01-ecommerce-cart-recovery) |
| 2 | Sports technology campaign | Geometric | [folder](examples/gallery/02-sports-lapwing) |
| 3 | WhatsApp automation | Hand-crafted | [folder](examples/gallery/03-whatsapp-automation) |
| 4 | Blood pressure awareness | Retro | [folder](examples/gallery/04-healthcare-blood-pressure) |
| 5 | School carousel | Editorial | [folder](examples/gallery/05-education-carousel) |
| 6 | Startup seed round | Corporate | [folder](examples/gallery/06-startup-seed-round) |
| 7 | Personal brand | Swiss | [folder](examples/gallery/07-personal-brand-swiss) |
| 8 | Restaurant monsoon menu | Retro | [folder](examples/gallery/08-restaurant-monsoon) |
| 9 | Steel flow infographic | Corporate | [folder](examples/gallery/09-manufacturing-steel-flow) |
| 10 | Abstract art print | Geometric | [folder](examples/gallery/10-abstract-slack-water) |
| 11 | Typographic ad | Brutalist | [folder](examples/gallery/11-typographic-noise) |
| 12 | Mending the land | Minimalism | [folder](examples/gallery/12-environment-mending) |
| 13 | Coffee poster in two inks | Brutalist, line drawing | [folder](examples/gallery/13-two-ink-monday) |
| 14 | Tamil library campaign | Editorial, letters as stairs | [folder](examples/gallery/14-tamil-letters-library) |
| 15 | Repair fair | Hand-crafted, crowd scene | [folder](examples/gallery/15-crowd-repair-fair) |

Each folder has the live-text SVG, a PNG and a `design.json`. Run `outline_text.py` for a copy that needs no fonts. The scripts that drew them are in [examples/source](examples/source).

## Install

### Claude app (web, desktop)

Download the packaged ZIP from Releases. In Claude, open **Customize > Skills**, choose **+**, then **Create skill** and **Upload a skill**. Custom skills need code execution to be enabled. Once added, it is available in all your chats.

### Command-line agents, for all projects

```bash
git clone https://github.com/nutzdev/nutz-design-studio.git
pip install -r nutz-design-studio/requirements.txt
playwright install chromium
```

Then copy the folder to where your agent looks:

| Agent | Folder for all projects |
|---|---|
| Claude Code | `~/.claude/skills/nutz-design-studio` |
| Codex, Gemini CLI, Cursor | `~/.agents/skills/nutz-design-studio` |

For one project only, use `.claude/skills/` or `.agents/skills/` inside it. Other agents that read the [Agent Skills format](https://agentskills.io) should work too; check their documentation for the folder.

If you cannot install Chromium, install `rsvg-convert` instead (`apt install librsvg2-bin` or `brew install librsvg`). Exports still work. Bleed, crop marks and layout review need Chromium.

## Use

Ask in plain words. If you do not name a size, the agent asks for it before it starts:

> Design a 1080 × 1350 poster for our same-day alterations service. Headline: "Ready by six."

> Make a six-slide carousel on how to read a payslip, for first-time employees. Tamil first, English below.

> Swiss typography, black and one blue, A3 with 3 mm bleed: "Slow Architecture", 12 March, Hall 2.

More in [examples/prompts.md](examples/prompts.md). You get the best results by saying who it is for, the one thing it must say, and what to avoid.

## Your brand

Attach your guidelines and logo, or keep a JSON file in your project. Copy [assets/brand-config.example.json](assets/brand-config.example.json), edit it, and mention it in the request:

> Use `brand.json` and make an Instagram post for the refill launch.

Check the file and see which colour pairs can carry text:

```bash
python scripts/brand_config.py brand.json
```

Your brand rules override everything in this skill. If you already use a brand or content skill, keep it: that skill decides the look and the words, and this one handles idea, drawing and checks.

Use your own licensed fonts with `NDS_FONT_DIR=/path/to/fonts`.

## Exports

| Format | Command |
|---|---|
| SVG | The master file |
| SVG, outlined type | `python scripts/outline_text.py art.svg -o art.outlined.svg` |
| PNG | `python scripts/render.py art.svg -o art.png --scale 2` |
| WebP | `python scripts/render.py art.svg -o art.webp --quality 88` |
| PNG with paper grain | `python scripts/render.py art.svg -o art.png --grain 0.04` |
| PDF, one page per file | `python scripts/render.py s1.svg s2.svg -o carousel.pdf` |
| PDF with bleed and marks | `python scripts/render.py a4.svg -o a4.pdf --page 210x297 --bleed 3 --marks` |

## Compared with Canvas Design

[Canvas Design](https://github.com/anthropics/skills/tree/main/skills/canvas-design) by Anthropic is the starting point for this project, and it is a good choice for expressive, art-led pieces. Two of its habits are kept: decide on a visual philosophy first, and refine instead of adding.

| | Canvas Design | Nutz Design Studio |
|---|---|---|
| Aim | Art object from a design philosophy | Communication from a brief |
| Output | PNG, PDF and a philosophy file | Editable SVG, plus PNG, WebP and PDF |
| Subject | A subtle reference, mostly abstract | A metaphor the audience should get |
| Type as part of the picture | Not covered as a method | Seven devices, with letter tools |
| Figures | Not covered | Method and geometry kit |
| Brand rules | Not covered | Config file, order of precedence |
| Scripts beyond Latin | Not covered | Tamil font, shaping and checks |
| Checking | A second pass by the agent | Second pass, plus measuring scripts |
| Print | Not covered | Trim, bleed, crop marks (RGB) |
| Fonts | Large display library | Seven families, or your own |

## How it is built

```
SKILL.md              workflow, precedence, mode table (loaded when a design task starts)
references/           fourteen subject guides and design-modes/ (loaded only when needed)
scripts/
  vector_kit.py       curves, limbs, hands, heads, stripes, grain, halftone, layered SVG
  font_kit.py         font registry, coverage, measuring, fitting
  render.py           PNG, WebP, PDF
  validate_svg.py     file health
  review_layout.py    clipping, collisions, contrast, margins, brightness, framing, carousel consistency
  outline_text.py     live type to paths, with correct shaping
  contact_sheet.py    see a set together
  brand_config.py     brand file and contrast table
assets/               fonts with licences, example brand file
examples/             gallery, build scripts, prompts
tests/                43 tests, activation prompts, testing report
```

## Known limits

- **Style.** It draws flat vector art. It does not do photography, 3D, painterly texture or realistic portraits.
- **Taste.** The scripts catch measurable faults only. A person should approve anything that matters.
- **Figures.** Heads are profiles and hands have five poses. Other views have to be drawn for the piece.
- **Colour.** PDFs are RGB. There is no CMYK or PDF/X output.
- **Fonts in PDFs.** Chromium embeds variable fonts as Type 3. Outline the type before sending to a printer.
- **Languages.** Latin and Tamil fonts are bundled. Others need a font you supply. Tamil copy should be approved by a fluent reader.
- **Editors.** Files were tested in Chromium and librsvg. They use only basic SVG features, but import into Illustrator, Figma and Inkscape has not been tested for this release.
- **Agents.** Results depend on the model, and it needs to be able to run Python and view images.

What was tested, and what was not: [tests/TESTING-REPORT.md](tests/TESTING-REPORT.md).

## Credits

- **Anthropic**, for the original Canvas Design skill (Apache-2.0)
- **ComposioHQ**, for the Awesome Claude Skills collection, used as a distribution reference
- **Nishanth Sivasamy**, whose [LinkedIn carousel](https://lnkd.in/p/gEgbBT6W) is acknowledged as a visual research reference. None of his artwork is reproduced
- The designers of 40 works studied for general principles, listed with links in CREDITS.md. None of their work is reproduced
- The font projects listed in [CREDITS.md](CREDITS.md)

None of them endorses this project. Full provenance, commit hashes and licences: [CREDITS.md](CREDITS.md).

## Licence

[Apache-2.0](LICENSE) for the skill, scripts and examples. Fonts are under the SIL Open Font License 1.1. See [NOTICE](NOTICE).

## Contribute

Read [CONTRIBUTING.md](CONTRIBUTING.md). Examples in new industries and scripts are especially welcome.

## Maintainer

Created and maintained by **Gowtham Krishnamoorthy**, [Nutz Technovation Private Limited](https://nutz.in).
