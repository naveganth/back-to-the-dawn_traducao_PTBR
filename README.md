# Back to the Dawn — Brazilian Portuguese patch

A small, rebuildable pt-BR translation patch for **Back to the Dawn**.

It does **not** ship game files. Instead, it reads the game's own
`resources.assets`, replaces the English text entries with Portuguese strings
from `data/pt-BR.json`, and writes a new file. Everything else — models,
textures, audio, object IDs, scene data — stays exactly as the game shipped it.

This is the fix for the old translation mod that crashed the game after the
December 2026 update: the old mod was a complete old-build `resources.assets`,
while this project only patches text on top of the current build.

## Status

| | |
| --- | ---: |
| Language files patched | 166 |
| Entries in those files | 62,734 |
| Translated | 56,525 |
| Missing | 6,209 |
| Coverage | **90.1%** |

Missing lines fall back to English. Of the 6,209 empty slots, **1,190 contain
words** (dialogue, UI labels, names); the other 4,461 are emote placeholders such
as `{think1}`, and 558 are punctuation-only or blank. See
[`MISSING.md`](MISSING.md) for the per-file breakdown, samples and the full
machine-readable list in [`reports/missing.json`](reports/missing.json).

## Requirements

- Windows (the game is a Windows build)
- Python 3.10 or newer
- [UnityPy](https://github.com/K0lb3/UnityPy) 1.25.x

```powershell
py -m pip install -r requirements.txt
```

## Use it

Paths below are examples. `--game-dir` is the folder that contains
`resources.assets` and `globalgamemanagers`, usually:

```text
C:\Program Files (x86)\Steam\steamapps\common\MetalHeadGames\Back To The Dawn_Data
```

### 1. Build the patched file

```powershell
py -m btdawn_ptbr build --game-dir "C:\Program Files (x86)\Steam\steamapps\common\MetalHeadGames\Back To The Dawn_Data"
```

The result is `out\resources.assets`. The command reloads its own output and
checks every translated string before finishing.

### 2. Install it

Close the game first.

```powershell
py -m btdawn_ptbr install --game-dir "C:\Program Files (x86)\Steam\steamapps\common\MetalHeadGames\Back To The Dawn_Data"
```

`install` copies the original to `resources.assets.vanilla-backup` the first
time, then puts the patched file in place. In game, select **English** to read
Portuguese: the translation occupies the English language slots, which is how
the original fan patch worked too.

### Restore the original game file

```powershell
Copy-Item "C:\Program Files (x86)\Steam\steamapps\common\MetalHeadGames\Back To The Dawn_Data\resources.assets.vanilla-backup" "C:\Program Files (x86)\Steam\steamapps\common\MetalHeadGames\Back To The Dawn_Data\resources.assets" -Force
```

Steam's **Verify integrity of game files** also restores the original.

## Rebuild after a game update

Steam replaces `resources.assets` on update, so just run the build again. To
build from a clean file rather than the currently patched one, point
`--base-resources` at the vanilla backup:

```powershell
py -m btdawn_ptbr build --game-dir "...\Back To The Dawn_Data" --base-resources "...\Back To The Dawn_Data\resources.assets.vanilla-backup"
```

Then install again.

## Commands

| Command | What it does |
| --- | --- |
| `build` | Apply `data/pt-BR.json` to a game file and write `out\resources.assets` |
| `install` | Back up the game file and copy the build into the game |
| `report` | Recompute `reports/missing.json` and print coverage |
| `extract` | Rebuild `data/pt-BR.json` from a legacy translated `resources.assets` |

Examples:

```powershell
py -m btdawn_ptbr report --game-dir "...\Back To The Dawn_Data" --base-resources "...\resources.assets.vanilla-backup"
py -m btdawn_ptbr extract --legacy "C:\path\to\old\resources.assets" --game-dir "...\Back To The Dawn_Data"
```

`extract` exists so the catalog can be regenerated. Normal users never need it.

## How it works

The current game stores each language as separate TextAssets under paths such
as `config/language/english/action_des`. The builder:

1. reads `globalgamemanagers` to map those paths to path IDs in `resources.assets`;
2. loads only the English TextAssets;
3. replaces the value of each entry whose `ID` exists in the catalog;
4. leaves every other entry, and every other object, untouched;
5. saves and reloads the result for a quick verification pass.

`data/pt-BR.json` is keyed by asset and entry ID, so it survives text layout
changes between game versions. New IDs simply stay in English until someone
adds them.

## Contributing translations

Add the missing ID under its asset in `data/pt-BR.json`:

```json
"action_des": {
  "action_des_123": "Texto em português"
}
```

Then rebuild and run `report` again. `MISSING.md` and `reports/missing.json`
are regenerated from the game files, so they always show the current gaps.

## AI disclosure

The tooling and documentation were written with an AI coding assistant. The
translation strings were **not** machine-translated by this project: they come
from the legacy fan translation file. Details, file by file:
[`AI_DISCLOSURE.md`](AI_DISCLOSURE.md).

## Credits and legal

- Game and assets: © Metal Head Games.
- Portuguese strings: the original Back to the Dawn fan translation authors.
- This project is unofficial and not affiliated with or endorsed by Metal Head
  Games. It contains no game assets, only translation text and tooling. See
  [`LICENSE`](LICENSE).
