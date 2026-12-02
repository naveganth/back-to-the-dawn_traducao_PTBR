# AI disclosure

This repository separates three things: tooling, documentation and translation
strings. Only the first two were produced with an AI coding assistant.

## Translation strings

`data/pt-BR.json` contains **56,525 strings taken from the legacy Back to the
Dawn fan translation**. No string in this repository was machine-translated by
this project (`ai_translated_strings: 0` in the catalog metadata).

The original fan translation was made by people whose names are not recorded
in the file that was available for this port. Its provenance before that file
is unknown. If you are an author of the original translation and want credit or
removal, open an issue.

Some entries in the legacy file were already in English. The extractor only
keeps strings that differ from the current game's English, so those entries
stay English rather than being counted as translations.

## AI-assisted tooling

These files were written with an AI coding assistant, then reviewed by running
them against the real game files:

- `btdawn_ptbr/textassets.py` — TextAsset parsing and formatting
- `btdawn_ptbr/resources.py` — `globalgamemanagers` path resolution
- `btdawn_ptbr/catalog.py` — catalog load/write
- `btdawn_ptbr/extract.py` — legacy catalog extraction
- `btdawn_ptbr/build.py` — apply catalog, save, verify
- `btdawn_ptbr/report.py` — missing-translation report
- `btdawn_ptbr/cli.py` and `btdawn_ptbr/__main__.py` — command line
- `pyproject.toml`, `requirements.txt`, `.gitignore`

Each of those modules carries an `AI-ASSISTED TOOLING` note in its docstring.

## AI-assisted documentation

- `README.md`
- `AI_DISCLOSURE.md`
- `MISSING.md` (generated from `reports/missing.json`)
- The summary fields in `reports/missing.json`

## Not AI-generated

- `LICENSE` — standard MIT text, plus a scope note.
- `reports/missing.json` — generated data: IDs and English strings read from
  the game, plus counts. The text values are game text, not AI text.

## Validation performed

The build was checked against the current Steam game file:

- The output keeps all **992,263 objects** and the same object IDs as the
  original.
- Every object outside the 166 patched TextAssets is byte-for-byte identical.
- All 56,525 patched strings read back correctly from the saved file.
- The game was launched with the patched file; it reached the main window and
  BepInEx logged no errors.

The two files in the catalog that differ from an earlier draft are
`gm_lang_52` and `gm_lang_60`, both blank strings; the current build leaves
them as a single space. This has no visible effect.

These checks show the file is structurally sound, not that every Portuguese
line is a perfect translation. Translation quality is the legacy authors'
work.
