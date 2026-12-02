"""Render MISSING.md from reports/missing.json.

AI-ASSISTED TOOLING: written with an AI coding assistant.

Usage:
    py tools/render_missing.py
"""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPORT = ROOT / "reports" / "missing.json"
OUT = ROOT / "MISSING.md"


def number(value: int) -> str:
    return f"{value:,}".replace(",", ".")


def percent(value: float) -> str:
    return f"{value * 100:.1f}".replace(".", ",")


def main() -> int:
    report = json.loads(REPORT.read_text(encoding="utf-8"))
    summary = report["summary"]
    assets = report["assets"]
    missing = report["missing"]

    kinds = summary["kinds"]
    with_text = sorted(
        (item for item in assets if item["with_text"]),
        key=lambda item: (-item["with_text"], item["asset"]),
    )
    only_cosmetic = sorted(
        (item for item in assets if not item["with_text"]),
        key=lambda item: item["asset"],
    )

    samples: dict[str, list[dict[str, str]]] = {}
    for row in missing:
        if row["kind"] != "text":
            continue
        samples.setdefault(row["asset"], [])
        if len(samples[row["asset"]]) < 3:
            samples[row["asset"]].append(row)

    lines: list[str] = []
    add = lines.append

    add("# Traduções faltantes")
    add("")
    add(
        "Gerado a partir de `reports/missing.json` por "
        "`py -m btdawn_ptbr report` e depois `py tools/render_missing.py`."
    )
    add("")
    add("## Resumo")
    add("")
    add(f"- Entradas nos {summary['assets']} arquivos de inglês: **{number(summary['entries'])}**")
    add(f"- Traduzidas: **{number(summary['translated'])}**")
    add(f"- Textos que ainda faltam: **{number(summary['needs_translation'])}**")
    add(f"- Cobertura do texto: **{percent(summary['coverage_text'])}%**")
    add(
        "- Emotes, pontuação e vazios, que não precisam de tradução: "
        f"**{number(summary['no_translation_needed'])}**"
    )
    add("")
    add(
        "Emotes são códigos como `{think1}` e `{happy1}`. O jogo os usa para "
        "mudar a expressão do personagem durante a conversa, então eles não são "
        "frases e não entram na conta de tradução. O mesmo vale para linhas que "
        "têm apenas pontuação, números ou espaços."
    )
    add("")
    add("| Tipo | Quantidade | Significado |")
    add("| --- | ---: | --- |")
    add(
        f"| Emote | {number(kinds.get('emote', 0))} | "
        "Códigos de expressão como `{think1}`; o jogo interpreta sozinho. |"
    )
    add(
        f"| Pontuação | {number(kinds.get('punctuation', 0))} | "
        "Linhas sem letras, como `...`, `12:00` ou `♪ ♩ ♫`. |"
    )
    add(
        f"| Vazio | {number(kinds.get('empty', 0))} | "
        "Linhas em branco ou só com espaços. |"
    )
    add(
        f"| Texto | {number(kinds.get('text', 0))} | "
        "Linhas com palavras. Esta é a parte que precisa de revisão. |"
    )
    add("")
    add(
        f"Das {number(summary['needs_translation'])} linhas com palavras, muitas "
        "são nomes em vez de diálogo: `goodjob` tem 395 nomes de créditos e "
        "apoiadores, `npc_name` tem 114 nomes de personagens, `prisoner_name` "
        "tem 49, `role_name` tem 27, `achievements_name` tem 24 e "
        "`npc_animal_name` tem 19. O resto são falas curtas, rótulos de "
        "interface, itens e nomes de habilidade."
    )
    add("")
    add(
        "A lista completa, incluindo emotes, está em `reports/missing.json`. "
        "Cada linha tem `asset`, `id`, `reason`, `kind` e `english`."
    )
    add("")
    add("## Arquivos com texto faltando")
    add("")
    add(
        "Só aparecem os arquivos com pelo menos uma linha de texto sem tradução. "
        "`Faltam` conta apenas texto. `Cobertura` é a porcentagem do texto "
        "daquele arquivo que já está em português."
    )
    add("")
    add("| Arquivo | Entradas | Traduzidas | Faltam | Cobertura |")
    add("| --- | ---: | ---: | ---: | ---: |")
    for item in with_text:
        add(
            f"| `{item['asset']}` | {number(item['entries'])} | "
            f"{number(item['translated'])} | {number(item['with_text'])} | "
            f"{percent(item['text_coverage'])}% |"
        )
    add("")
    if only_cosmetic:
        cosmetic_ids = sum(item["missing"] for item in only_cosmetic)
        add(
            f"Outros {len(only_cosmetic)} arquivos têm apenas emotes, pontuação "
            f"ou linhas vazias faltando ({number(cosmetic_ids)} IDs). Eles estão "
            "em `reports/missing.json` e não precisam de tradução."
        )
        add("")
    add("## Exemplos das maiores lacunas")
    add("")
    for item in with_text[:10]:
        add(f"### `{item['asset']}`: {number(item['with_text'])} linhas")
        add("")
        for row in samples.get(item["asset"], []):
            text = row["english"].replace("\n", " ").strip()
            text = text.replace("\u2014", "-").replace("\u2013", "-")
            add(f"- `{row['id']}`: {text}")
        add("")
    add("## Onde isso é tratado no código")
    add("")
    add(
        "- `btdawn_ptbr/build.py`, `build_resources()`: se um ID não está no "
        "catálogo, o texto em inglês do jogo é mantido."
    )
    add(
        "- `btdawn_ptbr/report.py`, `build_report()` e `missing_kind()`: "
        "encontram as lacunas e separam emotes, pontuação e texto."
    )
    add(
        "- `data/pt-BR.json`: as traduções em si, indexadas por arquivo e ID "
        "de entrada."
    )
    add("")
    add("## Como adicionar uma tradução")
    add("")
    add(
        "Adicione o ID que falta no arquivo correspondente de `data/pt-BR.json` "
        "e rode o build de novo. O formato é:"
    )
    add("")
    add("```json")
    add('"action_des": {')
    add('  "action_des_123": "Texto em português"')
    add("}")
    add("```")
    add("")
    add("Veja `AI_DISCLOSURE.md` para saber quais partes do repositório foram feitas com IA.")
    add("")

    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
