# Credits and provenance

Audit date: 29 December 2026.

## Upstream work

| Source | Commit inspected | Licence | What we took |
|---|---|---|---|
| **Anthropic**, original [Canvas Design skill](https://github.com/anthropics/skills/tree/main/skills/canvas-design) | `719bc4d770751e89b8937629f83a2f87bcdef070` | Apache-2.0, "Copyright 2026 Anthropic, PBC." | Ideas: settle a visual philosophy before drawing, refine rather than add, treat a set of pages as one work |
| **ComposioHQ**, [Awesome Claude Skills](https://github.com/ComposioHQ/awesome-claude-skills), distribution reference | `be2a406907dbc61b73e6827ded415c96139d13a2` | Repository README states Apache-2.0; its `canvas-design` folder holds an Apache-2.0 text | Reference only |

Findings from the audit:

- The `SKILL.md` and fonts in the two `canvas-design` folders are identical. Only `LICENSE.txt` differs: Composio's copy leaves the copyright line as an unfilled template, while Anthropic's names the owner. We keep Anthropic's.
- Neither the Anthropic repository root nor its `canvas-design` folder has a NOTICE file, so there was none to carry over.
- In that folder, IBM Plex Serif and Instrument Serif have no licence file of their own name beside them. We did not copy any font from there. All fonts here were fetched from Google Fonts, each with its own licence.

**Modified upstream files: none.** No upstream file is included except the licence text. Every instruction, script and example here was newly written for this project.

## New work

**Nutz Technovation Private Limited**: creative methods, editorial vector system, design modes, brand handling, carousel and print guidance, all scripts, all examples, and the quality checks.

**Gowtham Krishnamoorthy**: project creator and maintainer.

The files were drafted with Claude, an AI model by Anthropic, to a brief by the creator.

## Visual research reference

Nishanth Sivasamy's LinkedIn carousel, <https://lnkd.in/p/gEgbBT6W>, is acknowledged as a visual research reference named in the project brief. The link could not be opened by the tool used to build version 1.0.0, so no image from it was viewed, traced, copied or bundled. The examples follow general principles of editorial illustration.

## Principles studied

The maintainer supplied 20 published works for study on 29 December 2026. General principles were noted and rewritten as method in `references/`. No image, layout, lettering or character was copied, and none is included here. All rights stay with their owners, who have no connection with this project. Links are as recorded by the maintainer.

| Work | Principle noted |
|---|---|
| [Creative Work The World Needs](https://www.creativeboom.com/inspiration/creative-agency-nice-and-serious-new-branding-emphasises-only-creating-work-the-world-needs/) | Two sizes of type and three big forms carry the page |
| [Bauhaus Minimalism Poster](https://www.behance.net/gallery/96314325/Less-is-more) | Plain shapes stand in for letters |
| [Bold Goals With No Strategy Poster](https://tifukelison.medium.com/how-i-create-designs-with-impactful-stories-b2728d7fd9f1) | Bare shapes state a physical fact |
| [Gábor Palotai’s Riksutställningar Poster](https://a-g-i.org/design/swedish-exhibition-agency-posters) | Few forms, repeated, with firm empty space |
| [Von der Kunst zu leben](https://www.kunstfonds.de/aktuelles/details/aktuelle-studie-zeigt-mehrheit-der-bildenden-kuenstlerinnen-kann-von-der-kunst-allein-nicht-leben) | Type under force |
| [Summer Splash Delight](https://rioo.co.in/rioo-design/) | A shape from the product holds the message |
| [Marmite Smear Campaign](https://www.melissaraath.com/select-works/marmite-smear-campaign) | The product turns into the gesture |
| [MILK'ISH Plant-Based Almond Milk Packaging](https://caps-dstudio.com/milkish) | A hand explains the product |
| [World Tapir Day Social Distancing Poster](https://www.jungle.co.kr/magazine/201686) | A concrete comparison at true scale |
| [Relash “DO LESS” Promotional Poster](https://www.behance.net/gallery/246041559/Relash-Visual-Identity) | Line figure and type interlock in two colours |
| [Rome Typography Poster](https://www.adsoftheworld.com/campaigns/connection-means-the-world-8b4b4bde-c318-482c-a466-48191b61676f) | Objects take the place of letters |
| [LUNO Ice Cream Brand Poster](https://www.behance.net/gallery/238241103/LUNO-Ice-Cream-Brand-Design) | One colour, one figure, much space |
| [Shakey’s Milkshake Bar Branding](https://dribbble.com/shots/27053754-SHAKEY-S-Milkshake-Bar-Branding-Brand-Identity) | Rhythm from stripes, one central object |
| [Better Bellville Together Illustration](https://www.behance.net/gallery/200862649/Better-Bellville) | People and objects circle a headline |
| [Women In Motion Poster](https://www.kering.com/en/group/kering-for-women/women-in-motion/) | One scene, one accent, darkness as space |
| [Play on Words Festival Poster](https://www.behance.net/gallery/90320425/Play-on-Words-Festival) | Everyday objects at giant scale |
| [Uber’s Aperitivo Festival Campaign Illustration](https://www.uber.com/it/it/blog/if-you-drink-dont-drive/) | Letters as architecture |
| [The Big Welcome Campaign Artwork](https://www.studio-lp.com/project/the-big-welcome) | Different poses circle loose lettering |
| [KEEP IT BEAUTIFUL Poster](https://www.behance.net/search/projects/tegtmeier) | Large cropped silhouettes in solid colour |
| [Be Bold Illustration](https://www.lbbonline.com/work/167067) | A figure in front of giant letters |

A second set of 20 works, on colour and print texture, was supplied the same day and studied on the same terms.

| Work | Principle noted |
|---|---|
| [Risograph‑Style Graphic: “ANY TIME READY”](https://www.mdn.co.jp/design/tutorial/6144) | Three inks and their overprints on white |
| [Creativity Comes From Within Poster](https://www.canva.com/templates/s/gen-z/?continuation=200) | Stipple softens simple forms on a pale ground |
| [Define Design Festival 2024 Poster](https://www.behance.net/gallery/205436659/Define-Design-Festival-2024) | A dot screen models big forms |
| [The Art of Bathing Poster](https://www.itsnicethat.com/news/lush-caterina-bianchini-graphic-design-201017) | Fine grain between pastel blocks |
| [Risograph Motivational Poster](https://www.behance.net/gallery/156939203/Risograph-Series) | Two warm inks at low density |
| [Shape Studies Volume 3](https://www.behance.net/gallery/205493509/Shape-Studies-Volume-3) | Speckled transitions between flat bars |
| [Printed Festival 2024 Poster](https://www.theeditwales.com/theedit-articles/printed-festival-2024-a-celebration-of-creativity-at-chapter-arts-centre-cardiff) | Pink, yellow and white lead, black only contrasts |
| [Short Run Comix & Arts Festival 10th Anniversary Poster](https://claudinsky.com/short-run-comix-arts-festival-2022-limited-edition-risograph-print) | Two inks on coloured paper |
| [Tropical Pressure Festival 2023 Poster](https://www.behance.net/gallery/176566399/Tropical-Pressure-Festival-Brand-Assets) | One drawing, several spot colours |
| [Take Up Space Poster](https://www.outregallery.com/products/take-up-space) | A loud ground behind a plain figure |
| [FUTURA Digital Branding Illustration](https://www.behance.net/gallery/201914229/FUTURA-Digital-Branding-website-illustrations) | Lemon ground, light surfaces, bright figures |
| [Have a Nice Future Poster](https://www.behance.net/gallery/224518651/Riso-Prints-20222023) | Print noise on flat scenery |
| [Salt Lake Cathedral of Small Waves Poster](https://www.behance.net/joseberrio) | Warm shapes in a cool surround |
| [Perspective Is Everything Poster](https://www.behance.net/gallery/206441315/Perspective-Is-Everything) | One ink on yellow |
| [Hammer Out the Details Poster](https://www.behance.net/gallery/168668757/Slogan-Posters) | Stipple inside letters, clean ground |
| [Nissan Kicks Summer Poster](https://www.behance.net/gallery/61358987/Nissan-Kicks/modules/360401569) | Halftone with a warm limited palette |
| [Yeye Weller’s “My Girl” Risograph Poster](https://kiblind-atelier.com/products/yeye-weller-the-temptations-my-girl) | Screen texture across flat cartoon forms |
| [The Burden of Life Illustration](https://dribbble.com/shots/25508539-Illustration-The-Struggles-of-Modern-Life) | Pattern instead of shadow |
| [Anne Albert’s “Slow Down” Risograph Print](https://selekkt.com/anne-albert-slow-down-riso-druck-12-5-x-16-8-cm.html) | Two inks on cream |
| [Festival Kontraban2: Ciudad Mutante](https://www.elmostrador.cl/cultura/agenda/2023/05/19/festival-kontraban2-en-liceo-de-aplicacion/) | Warm and lime fields, blue line |

## Fonts

Source: <https://github.com/google/fonts> at commit `d50d12f162efc7bde4ce60f64b03949c56c9f317`. All are SIL Open Font License 1.1, unmodified, with embedding permission flag 0 (installable).

| Family | Copyright holder | Licence file |
|---|---|---|
| Anek Tamil | The Anek Project Authors | `assets/fonts/AnekTamil-OFL.txt` |
| Big Shoulders | The Big Shoulders Project Authors | `assets/fonts/BigShoulders-OFL.txt` |
| Bricolage Grotesque | The Bricolage Grotesque Project Authors | `assets/fonts/BricolageGrotesque-OFL.txt` |
| DM Mono | The DM Mono Project Authors | `assets/fonts/DMMono-OFL.txt` |
| Instrument Sans | The Instrument Sans Project Authors | `assets/fonts/InstrumentSans-OFL.txt` |
| Instrument Serif | The Instrument Serif Project Authors | `assets/fonts/InstrumentSerif-OFL.txt` |
| Young Serif | The Young Serif Project Authors | `assets/fonts/YoungSerif-OFL.txt` |

The OFL allows bundling and embedding. It does not allow selling the fonts on their own.

## Dependencies (installed by the user, not bundled)

| Package | Licence | Needed for |
|---|---|---|
| fonttools | MIT | Font checks |
| uharfbuzz | Apache-2.0 | Measuring and outlining type |
| pillow | MIT-CMU | WebP, grain, contact sheets |
| numpy | BSD-3-Clause, with parts under 0BSD, MIT, Zlib and CC0-1.0 | Grain, contrast |
| pypdf | BSD-3-Clause | PDF boxes, page merging |
| playwright | Apache-2.0 | Main renderer |
| pyyaml | MIT | Package tests only |
| librsvg (`rsvg-convert`) | LGPL-2.1-or-later | Optional fallback renderer |

## Example artwork

All pieces in `examples/gallery` are original to this project. Brand names are invented. If one matches a real business, that is a coincidence. WhatsApp is a trademark of its owner and is mentioned only to describe one example's subject; no logo is used.
