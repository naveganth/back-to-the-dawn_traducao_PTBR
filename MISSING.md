# Missing translations

Generated from `reports/missing.json` by `python -m btdawn_ptbr report`.

## Summary

- Entries in the 166 English language files: **62,734**
- Translated entries: **56,525**
- Entries without a translation: **6,209**
- Coverage: **90.1%**

Not every empty slot is prose. The missing IDs break down as:

| Kind | Count | Meaning |
| --- | ---: | --- |
| Placeholder | 4,461 | Emote/portrait codes such as `{think1}` or `{happy1}`; no translation needed. |
| Punctuation | 556 | Strings with no letters, such as `...`, `12:00–13:00`, `♪ ♩ ♫`. |
| Empty | 2 | Blank or whitespace-only strings. |
| Words | 1,190 | Strings that contain letters. This is the part that needs review. |

Of the 1,190 entries with words, many are names rather than dialogue: `goodjob` holds 395 credits/backer names, `npc_name` 114 character names, `prisoner_name` 49, `role_name` 27, `achievements_name` 24 and `npc_animal_name` 19. The rest are dialogue fragments, UI labels, items and skill names.

The full list, including placeholders, is in `reports/missing.json`. Each row has `asset`, `id`, `reason`, `kind` and `english`.

## Assets with untranslated words

Only assets that contain at least one missing string with letters are listed. `Missing` counts all gaps; `With words` is the reviewable part.

| Asset | Entries | Translated | Missing | With words | Coverage |
| --- | ---: | ---: | ---: | ---: | ---: |
| `goodjob` | 546 | 151 | 395 | 395 | 27.7% |
| `npc_name` | 127 | 12 | 115 | 114 | 9.4% |
| `ui_words` | 1,313 | 1,227 | 86 | 81 | 93.5% |
| `prisoner_name` | 50 | 1 | 49 | 49 | 2.0% |
| `crap_story_des` | 5,677 | 4,958 | 719 | 48 | 87.3% |
| `action_chapter5_des` | 1,313 | 1,126 | 187 | 41 | 85.8% |
| `action_des` | 7,063 | 6,204 | 859 | 35 | 87.8% |
| `action2_bob_chapter5_des` | 512 | 448 | 64 | 31 | 87.5% |
| `role_name` | 79 | 52 | 27 | 27 | 65.8% |
| `achievements_name` | 46 | 22 | 24 | 24 | 47.8% |
| `npc_animal_name` | 72 | 53 | 19 | 19 | 73.6% |
| `gm_lang` | 312 | 292 | 20 | 18 | 93.6% |
| `action_chapter2_des` | 2,095 | 1,833 | 262 | 16 | 87.5% |
| `action2_chapter1_des` | 4,179 | 3,704 | 475 | 14 | 88.6% |
| `action_chapter4_des` | 1,033 | 918 | 115 | 14 | 88.9% |
| `buff_des` | 157 | 145 | 12 | 12 | 92.4% |
| `action_chapter3_des` | 2,091 | 1,804 | 287 | 11 | 86.3% |
| `action_ultimate_fight_des` | 781 | 694 | 87 | 11 | 88.9% |
| `object_name` | 817 | 806 | 11 | 11 | 98.7% |
| `action2_bob_chapter2_des` | 1,746 | 1,538 | 208 | 10 | 88.1% |
| `action2_bob_chapter4_des` | 802 | 720 | 82 | 10 | 89.8% |
| `action2_chapter0_des` | 1,711 | 1,545 | 166 | 10 | 90.3% |
| `action2_chapter3_des` | 1,228 | 1,077 | 151 | 10 | 87.7% |
| `skill_name` | 264 | 254 | 10 | 10 | 96.2% |
| `action2_ultimate_fight_des` | 682 | 621 | 61 | 9 | 91.1% |
| `action_hairdresser_des` | 637 | 518 | 119 | 9 | 81.3% |
| `know_talk2_des` | 1,032 | 946 | 86 | 9 | 91.7% |
| `action2_hairdresser_des` | 705 | 594 | 111 | 8 | 84.3% |
| `match_des` | 32 | 24 | 8 | 8 | 75.0% |
| `action2_bob_chapter3_des` | 1,331 | 1,243 | 88 | 7 | 93.4% |
| `action_name` | 3,202 | 3,194 | 8 | 6 | 99.8% |
| `culture_name` | 51 | 45 | 6 | 6 | 88.2% |
| `hi_des` | 535 | 526 | 9 | 6 | 98.3% |
| `introduce_talk2` | 784 | 677 | 107 | 6 | 86.4% |
| `item_name` | 406 | 400 | 6 | 6 | 98.5% |
| `know_talk_des` | 1,066 | 973 | 93 | 6 | 91.3% |
| `coffee_item` | 12 | 7 | 5 | 5 | 58.3% |
| `crap_des` | 719 | 708 | 11 | 5 | 98.5% |
| `action2_guardlaunge_des` | 1,048 | 932 | 116 | 4 | 88.9% |
| `animal_name` | 50 | 46 | 4 | 4 | 92.0% |
| `introduce_talk` | 737 | 613 | 124 | 4 | 83.2% |
| `notice_des` | 370 | 365 | 5 | 4 | 98.7% |
| `throw_dice` | 112 | 108 | 4 | 4 | 96.4% |
| `achievements_des` | 46 | 43 | 3 | 3 | 93.5% |
| `action2_chapter4_des` | 213 | 194 | 19 | 3 | 91.1% |
| `action_guardlaunge_des` | 992 | 856 | 136 | 3 | 86.3% |
| `fight_buff_name` | 115 | 112 | 3 | 3 | 97.4% |
| `gift` | 1,149 | 1,146 | 3 | 3 | 99.7% |
| `npc_job` | 73 | 70 | 3 | 3 | 95.9% |
| `scene_name` | 115 | 112 | 3 | 3 | 97.4% |
| `shop_name` | 20 | 17 | 3 | 3 | 85.0% |
| `action2_chapter5_des` | 370 | 322 | 48 | 2 | 87.0% |
| `background_des` | 353 | 351 | 2 | 2 | 99.4% |
| `buff_tips` | 68 | 66 | 2 | 2 | 97.1% |
| `dice_skill_name` | 172 | 170 | 2 | 2 | 98.8% |
| `film_des_part` | 79 | 77 | 2 | 2 | 97.5% |
| `item_type_name` | 42 | 40 | 2 | 2 | 95.2% |
| `phone_name` | 9 | 7 | 2 | 2 | 77.8% |
| `tips_des` | 562 | 533 | 29 | 2 | 94.8% |
| `boxing_arrange` | 36 | 35 | 1 | 1 | 97.2% |
| `cooking_item` | 36 | 35 | 1 | 1 | 97.2% |
| `culture2_des` | 247 | 240 | 7 | 1 | 97.2% |
| `culture_des` | 259 | 250 | 9 | 1 | 96.5% |
| `dream_des` | 286 | 254 | 32 | 1 | 88.8% |
| `item_title` | 109 | 108 | 1 | 1 | 99.1% |
| `ledger_des` | 64 | 56 | 8 | 1 | 87.5% |
| `prisoner_sp_des` | 1,383 | 1,231 | 152 | 1 | 89.0% |
| `prisoner_talk2_des` | 423 | 366 | 57 | 1 | 86.5% |
| `prisoner_talk_des` | 360 | 315 | 45 | 1 | 87.5% |
| `sitcom_name` | 17 | 16 | 1 | 1 | 94.1% |
| `task_des` | 491 | 453 | 38 | 1 | 92.3% |
| `tips2_des` | 489 | 466 | 23 | 1 | 95.3% |

Another 94 assets have only placeholder or punctuation gaps (171 IDs total). They are listed in `reports/missing.json` but need no translation.

## Samples from the largest word gaps

### `goodjob` — 395 with words

- `work_work_8` — Designer
- `work_name1` — Hu Tianyu
- `work_name2` — Zhongcheng Bao

### `npc_name` — 114 with words

- `NPC_name_11001` — Bruce
- `NPC_name_11002` — Billy
- `NPC_name_11003` — Beth

### `ui_words` — 81 with words

- `UI_words_19` — AGI
- `UI_words_20` — INT
- `UI_words_29` — Normal

### `prisoner_name` — 49 with words

- `prisoner_name_1` — Thomas
- `prisoner_name_2` — Jumbo
- `prisoner_name_3` — Jimmy

### `crap_story_des` — 48 with words

- `crap_story_des_4_5` — Yacaqu! Shub'th!
- `crap_story_des_4_6` — Yacaqu! Shub'th!!!
- `crap_story_des_216_3` — Yacaqu! Shub'th...

### `action_chapter5_des` — 41 with words

- `L_start_tips_1_680710_1_1` — Angelo!
- `L_start_tips_1_680712_1_3` — Hmm? Heheheheh!
- `L_start_tips_1_680716_1_1` — Kong!

### `action_des` — 35 with words

- `L_start_tips_10622_1_2` — Hmm...
- `L_start_tips_400000_1_1` — {x1}–{x2}
- `L_start_tips_17000_1_1` — Urgh...

### `action2_bob_chapter5_des` — 31 with words

- `L_start_tips_1_1470001_1_7` — Bob...
- `L_start_tips_1_1470001_1_27` — Fenra...
- `L_start_tips_1_1470002_1_4` — Rocky?!

### `role_name` — 27 with words

- `film_des_37_role_1` — Vito
- `film_des_37_role_2` — Michael
- `film_des_37_role_3` — Vito

### `achievements_name` — 24 with words

- `achievements_name_101` — ᛏ - Tiwaz
- `achievements_name_102` — ᚨ - Ansuz
- `achievements_name_103` — ᚠ - Fehu

## Where this is handled in the code

- `btdawn_ptbr/build.py`, `build_resources()` — if an ID is not in the catalog, the game's English value is kept unchanged.
- `btdawn_ptbr/report.py`, `build_report()` and `missing_kind()` — find the gaps and separate placeholders from words.
- `data/pt-BR.json` — the actual translations, keyed by asset and entry ID.

## How to add a translation

Add the ID under its asset in `data/pt-BR.json`, then rebuild. The catalog format is:

```json
"action_des": {
  "action_des_123": "Texto em português"
}
```

See `AI_DISCLOSURE.md` for which parts of this repository are AI-assisted.
