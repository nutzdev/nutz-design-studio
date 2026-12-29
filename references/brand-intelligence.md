# Brand intelligence

Contents: where to look · what to collect · filling gaps · config file · working with other skills · fictional and client brands

## Where to look, in order

1. The user's message and attached files.
2. A brand config file they point to, or `brand.json` / `brand-config.json` in the project.
3. Brand or marketing skills active in the session.
4. Project documents and the existing site or posts, if available.

Read colours from a supplied logo or guideline file. Do not recall a real company's colours or logo from memory and present them as correct.

## What to collect

| Need to have | Useful | Only if relevant |
|---|---|---|
| Name, what it sells, the message | Palette, fonts, logo file | Secondary palette, legal line |
| Audience, platform, size | Tone, past work, things to avoid | Print specification, languages |
| Exact copy or permission to write it | Campaign goal, call to action | Accessibility requirements |

## Filling gaps

The size is always asked, not inferred (see SKILL.md). For the rest, infer from the brief and carry on. Say what you assumed in a line when you deliver: "No palette was supplied, so I used a dark green and clay pair. Swap `FOREST` and `CLAY` at the top of the build file."

Stop and ask only for things you must not invent: logo files, legal text, prices, claims, names of real people.

## Config file

Optional JSON, kept in the user's project. Shape: [brand-config.example.json](../assets/brand-config.example.json). Check it with:

```bash
python scripts/brand_config.py path/to/brand.json
```

It verifies the hex values, logo path and fonts, and prints which colour pairs can carry text. Treat `rules` and `avoid` entries as requirements. Treat `preferred_modes` as a strong hint that the brief can override.

Never write a client's config, logo or palette into this skill's folder.

## Working with other skills

- A brand skill sets the look: follow it, and use this one for idea, drawing, construction and checks.
- A content skill wrote the words: set them as given. Suggest a cut if they do not fit; do not rewrite silently.
- A publishing skill handles posting: hand over the files. This skill never posts.
- Two skills conflict: brand rules beat general rules; the user's message beats both. Mention the conflict only if it changed the result.

## Several brands in one session

Start each brand from zero. Check that no colour, character or layout carried over from the last client.
