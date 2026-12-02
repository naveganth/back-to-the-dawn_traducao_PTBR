# Traduções faltantes

Gerado a partir de `reports/missing.json` por `py -m btdawn_ptbr report` e depois `py tools/render_missing.py`.

## Resumo

- Entradas nos 166 arquivos de inglês: **62.734**
- Traduzidas: **56.525**
- Textos que ainda faltam: **1.190**
- Cobertura do texto: **97,9%**
- Emotes, pontuação e vazios, que não precisam de tradução: **5.019**

Emotes são códigos como `{think1}` e `{happy1}`. O jogo os usa para mudar a expressão do personagem durante a conversa, então eles não são frases e não entram na conta de tradução. O mesmo vale para linhas que têm apenas pontuação, números ou espaços.

| Tipo | Quantidade | Significado |
| --- | ---: | --- |
| Emote | 4.461 | Códigos de expressão como `{think1}`; o jogo interpreta sozinho. |
| Pontuação | 556 | Linhas sem letras, como `...`, `12:00` ou `♪ ♩ ♫`. |
| Vazio | 2 | Linhas em branco ou só com espaços. |
| Texto | 1.190 | Linhas com palavras. Esta é a parte que precisa de revisão. |

Das 1.190 linhas com palavras, muitas são nomes em vez de diálogo: `goodjob` tem 395 nomes de créditos e apoiadores, `npc_name` tem 114 nomes de personagens, `prisoner_name` tem 49, `role_name` tem 27, `achievements_name` tem 24 e `npc_animal_name` tem 19. O resto são falas curtas, rótulos de interface, itens e nomes de habilidade.

A lista completa, incluindo emotes, está em `reports/missing.json`. Cada linha tem `asset`, `id`, `reason`, `kind` e `english`.

## Arquivos com texto faltando

Só aparecem os arquivos com pelo menos uma linha de texto sem tradução. `Faltam` conta apenas texto. `Cobertura` é a porcentagem do texto daquele arquivo que já está em português.

| Arquivo | Entradas | Traduzidas | Faltam | Cobertura |
| --- | ---: | ---: | ---: | ---: |
| `goodjob` | 546 | 151 | 395 | 27,7% |
| `npc_name` | 127 | 12 | 114 | 9,5% |
| `ui_words` | 1.313 | 1.227 | 81 | 93,8% |
| `prisoner_name` | 50 | 1 | 49 | 2,0% |
| `crap_story_des` | 5.677 | 4.958 | 48 | 99,0% |
| `action_chapter5_des` | 1.313 | 1.126 | 41 | 96,5% |
| `action_des` | 7.063 | 6.204 | 35 | 99,4% |
| `action2_bob_chapter5_des` | 512 | 448 | 31 | 93,5% |
| `role_name` | 79 | 52 | 27 | 65,8% |
| `achievements_name` | 46 | 22 | 24 | 47,8% |
| `npc_animal_name` | 72 | 53 | 19 | 73,6% |
| `gm_lang` | 312 | 292 | 18 | 94,2% |
| `action_chapter2_des` | 2.095 | 1.833 | 16 | 99,1% |
| `action2_chapter1_des` | 4.179 | 3.704 | 14 | 99,6% |
| `action_chapter4_des` | 1.033 | 918 | 14 | 98,5% |
| `buff_des` | 157 | 145 | 12 | 92,4% |
| `action_chapter3_des` | 2.091 | 1.804 | 11 | 99,4% |
| `action_ultimate_fight_des` | 781 | 694 | 11 | 98,4% |
| `object_name` | 817 | 806 | 11 | 98,7% |
| `action2_bob_chapter2_des` | 1.746 | 1.538 | 10 | 99,4% |
| `action2_bob_chapter4_des` | 802 | 720 | 10 | 98,6% |
| `action2_chapter0_des` | 1.711 | 1.545 | 10 | 99,4% |
| `action2_chapter3_des` | 1.228 | 1.077 | 10 | 99,1% |
| `skill_name` | 264 | 254 | 10 | 96,2% |
| `action2_ultimate_fight_des` | 682 | 621 | 9 | 98,6% |
| `action_hairdresser_des` | 637 | 518 | 9 | 98,3% |
| `know_talk2_des` | 1.032 | 946 | 9 | 99,1% |
| `action2_hairdresser_des` | 705 | 594 | 8 | 98,7% |
| `match_des` | 32 | 24 | 8 | 75,0% |
| `action2_bob_chapter3_des` | 1.331 | 1.243 | 7 | 99,4% |
| `action_name` | 3.202 | 3.194 | 6 | 99,8% |
| `culture_name` | 51 | 45 | 6 | 88,2% |
| `hi_des` | 535 | 526 | 6 | 98,9% |
| `introduce_talk2` | 784 | 677 | 6 | 99,1% |
| `item_name` | 406 | 400 | 6 | 98,5% |
| `know_talk_des` | 1.066 | 973 | 6 | 99,4% |
| `coffee_item` | 12 | 7 | 5 | 58,3% |
| `crap_des` | 719 | 708 | 5 | 99,3% |
| `action2_guardlaunge_des` | 1.048 | 932 | 4 | 99,6% |
| `animal_name` | 50 | 46 | 4 | 92,0% |
| `introduce_talk` | 737 | 613 | 4 | 99,4% |
| `notice_des` | 370 | 365 | 4 | 98,9% |
| `throw_dice` | 112 | 108 | 4 | 96,4% |
| `achievements_des` | 46 | 43 | 3 | 93,5% |
| `action2_chapter4_des` | 213 | 194 | 3 | 98,5% |
| `action_guardlaunge_des` | 992 | 856 | 3 | 99,7% |
| `fight_buff_name` | 115 | 112 | 3 | 97,4% |
| `gift` | 1.149 | 1.146 | 3 | 99,7% |
| `npc_job` | 73 | 70 | 3 | 95,9% |
| `scene_name` | 115 | 112 | 3 | 97,4% |
| `shop_name` | 20 | 17 | 3 | 85,0% |
| `action2_chapter5_des` | 370 | 322 | 2 | 99,4% |
| `background_des` | 353 | 351 | 2 | 99,4% |
| `buff_tips` | 68 | 66 | 2 | 97,1% |
| `dice_skill_name` | 172 | 170 | 2 | 98,8% |
| `film_des_part` | 79 | 77 | 2 | 97,5% |
| `item_type_name` | 42 | 40 | 2 | 95,2% |
| `phone_name` | 9 | 7 | 2 | 77,8% |
| `tips_des` | 562 | 533 | 2 | 99,6% |
| `boxing_arrange` | 36 | 35 | 1 | 97,2% |
| `cooking_item` | 36 | 35 | 1 | 97,2% |
| `culture2_des` | 247 | 240 | 1 | 99,6% |
| `culture_des` | 259 | 250 | 1 | 99,6% |
| `dream_des` | 286 | 254 | 1 | 99,6% |
| `item_title` | 109 | 108 | 1 | 99,1% |
| `ledger_des` | 64 | 56 | 1 | 98,2% |
| `prisoner_sp_des` | 1.383 | 1.231 | 1 | 99,9% |
| `prisoner_talk2_des` | 423 | 366 | 1 | 99,7% |
| `prisoner_talk_des` | 360 | 315 | 1 | 99,7% |
| `sitcom_name` | 17 | 16 | 1 | 94,1% |
| `task_des` | 491 | 453 | 1 | 99,8% |
| `tips2_des` | 489 | 466 | 1 | 99,8% |

Outros 94 arquivos têm apenas emotes, pontuação ou linhas vazias faltando (171 IDs). Eles estão em `reports/missing.json` e não precisam de tradução.

## Exemplos das maiores lacunas

### `goodjob`: 395 linhas

- `work_work_8`: Designer
- `work_name1`: Hu Tianyu
- `work_name2`: Zhongcheng Bao

### `npc_name`: 114 linhas

- `NPC_name_11001`: Bruce
- `NPC_name_11002`: Billy
- `NPC_name_11003`: Beth

### `ui_words`: 81 linhas

- `UI_words_19`: AGI
- `UI_words_20`: INT
- `UI_words_29`: Normal

### `prisoner_name`: 49 linhas

- `prisoner_name_1`: Thomas
- `prisoner_name_2`: Jumbo
- `prisoner_name_3`: Jimmy

### `crap_story_des`: 48 linhas

- `crap_story_des_4_5`: Yacaqu! Shub'th!
- `crap_story_des_4_6`: Yacaqu! Shub'th!!!
- `crap_story_des_216_3`: Yacaqu! Shub'th...

### `action_chapter5_des`: 41 linhas

- `L_start_tips_1_680710_1_1`: Angelo!
- `L_start_tips_1_680712_1_3`: Hmm? Heheheheh!
- `L_start_tips_1_680716_1_1`: Kong!

### `action_des`: 35 linhas

- `L_start_tips_10622_1_2`: Hmm...
- `L_start_tips_400000_1_1`: {x1}-{x2}
- `L_start_tips_17000_1_1`: Urgh...

### `action2_bob_chapter5_des`: 31 linhas

- `L_start_tips_1_1470001_1_7`: Bob...
- `L_start_tips_1_1470001_1_27`: Fenra...
- `L_start_tips_1_1470002_1_4`: Rocky?!

### `role_name`: 27 linhas

- `film_des_37_role_1`: Vito
- `film_des_37_role_2`: Michael
- `film_des_37_role_3`: Vito

### `achievements_name`: 24 linhas

- `achievements_name_101`: ᛏ - Tiwaz
- `achievements_name_102`: ᚨ - Ansuz
- `achievements_name_103`: ᚠ - Fehu

## Onde isso é tratado no código

- `btdawn_ptbr/build.py`, `build_resources()`: se um ID não está no catálogo, o texto em inglês do jogo é mantido.
- `btdawn_ptbr/report.py`, `build_report()` e `missing_kind()`: encontram as lacunas e separam emotes, pontuação e texto.
- `data/pt-BR.json`: as traduções em si, indexadas por arquivo e ID de entrada.

## Como adicionar uma tradução

Adicione o ID que falta no arquivo correspondente de `data/pt-BR.json` e rode o build de novo. O formato é:

```json
"action_des": {
  "action_des_123": "Texto em português"
}
```

Veja `AI_DISCLOSURE.md` para saber quais partes do repositório foram feitas com IA.
