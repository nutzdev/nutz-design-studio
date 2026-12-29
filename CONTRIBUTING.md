# Contributing

Improvements to the method, scripts, language support and examples are welcome.

## Set up

```bash
pip install -r requirements.txt pyyaml
playwright install chromium
python -m unittest discover -s tests -v
python examples/build_gallery.py
```

## Rules

- **Original work only.** No traced art, stock, logos, protected characters, or imitation of a named artist.
- **Fonts** must allow redistribution. Add the file, its licence, an entry in `fonts.json` and a row in `CREDITS.md`.
- **No brand defaults.** Client colours, private assets and internal names do not belong here.
- **Keep `SKILL.md` short.** Detail goes into `references/`, one level deep.
- **Scripts** stay offline, need no paid service, and fail with a message that says what to do.
- **A fix for a design fault** should come with a check, if the fault can be measured.

## Adding an example

1. Add `examples/source/pNN_name.py` and an entry in `examples/build_gallery.py`.
2. Use an invented brand and mark sample data as sample data.
3. Run the build, the validator and the layout review.
4. Open the PNG and check it by eye. Say in the pull request what you changed after looking.

New examples should bring something the gallery lacks: an industry, a mode, a script or a kind of layout.

## Languages

If you add text in a language, a fluent reader should approve it. Name them in the pull request.

By contributing you agree that your work is licensed under Apache-2.0.
