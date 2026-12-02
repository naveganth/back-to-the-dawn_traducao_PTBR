# Aviso sobre IA

Este repositório separa três coisas: ferramentas, documentação e strings de
tradução. Apenas as duas primeiras foram produzidas com um assistente de IA.

## Strings de tradução

`data/pt-BR.json` contém **56.525 strings da tradução feita pela equipe
TRADUÇÕESPKG**. Nenhuma string deste repositório foi traduzida por máquina
neste projeto (`ai_translated_strings: 0` nos metadados do catálogo).

A tradução original é trabalho da equipe TRADUÇÕESPKG. Se você faz parte da
equipe e quer ajustar os créditos ou pedir remoção, abra uma issue.

Algumas entradas do arquivo antigo já estavam em inglês. O extrator só mantém
strings diferentes do inglês atual do jogo, então essas entradas continuam em
inglês em vez de serem contadas como traduzidas.

## Ferramentas feitas com IA

Estes arquivos foram escritos com um assistente de IA e depois revisados
executando-os contra os arquivos reais do jogo:

- `btdawn_ptbr/textassets.py`: leitura e formatação de TextAssets
- `btdawn_ptbr/resources.py`: resolução de caminhos no `globalgamemanagers`
- `btdawn_ptbr/catalog.py`: leitura e gravação do catálogo
- `btdawn_ptbr/extract.py`: extração do catálogo antigo
- `btdawn_ptbr/build.py`: aplicação do catálogo, gravação e verificação
- `btdawn_ptbr/report.py`: relatório de traduções faltantes
- `btdawn_ptbr/cli.py` e `btdawn_ptbr/__main__.py`: linha de comando
- `btdawn_ptbr/installer.py` e `installer_main.py`: instalador do release
- `tools/build-release.ps1`: geração do executável
- `tools/render_missing.py`: geração do `MISSING.md`
- `pyproject.toml`, `requirements.txt`, `.gitignore`

Cada módulo carrega uma nota `AI-ASSISTED TOOLING` na docstring.

## Documentação feita com IA

- `README.md`
- `AI_DISCLOSURE.md`
- `MISSING.md` (gerado a partir de `reports/missing.json`)
- Os campos de resumo em `reports/missing.json`

## O que não foi gerado por IA

- `LICENSE`: texto padrão da licença MIT, mais a nota de escopo.
- `reports/missing.json`: dados gerados a partir do jogo, com IDs, textos em
  inglês e contagens. Os valores de texto são texto do jogo, não texto de IA.
- `data/pt-BR.json`: strings da tradução da equipe TRADUÇÕESPKG.
- `resources.assets` do release: o arquivo do jogo com os textos da equipe
  TRADUÇÕESPKG aplicados. Ele não é gerado por IA.

## Validação realizada

O build foi conferido contra o arquivo atual da Steam:

- O resultado mantém todos os **992.263 objetos** e os mesmos IDs do original.
- Todo objeto fora dos 166 TextAssets traduzidos é idêntico byte a byte.
- Todas as 56.525 strings traduzidas foram lidas de volta corretamente.
- O jogo foi aberto com o arquivo traduzido; chegou à janela principal e o
  BepInEx não registrou erros.
- O instalador `BTDAWN-PTBR.exe` foi executado duas vezes: detectou a pasta do
  Steam automaticamente, criou o backup na primeira vez, instalou e manteve o
  mesmo hash do build validado.

Essas verificações mostram que o arquivo é estruturalmente sólido, não que cada
linha em português seja uma tradução perfeita. A qualidade do texto é o trabalho
da equipe TRADUÇÕESPKG.
