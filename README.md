# Back to the Dawn — Tradução PT-BR

Patch de tradução para **Back to the Dawn**, reconstruído a partir do arquivo
do próprio jogo.

Ele **não** distribui arquivos do jogo. O instalador lê o `resources.assets`
da sua instalação, substitui apenas os textos em inglês pelas strings
portuguesas de `data/pt-BR.json` e grava um novo arquivo. Modelos, texturas,
áudios, IDs de objetos e dados de cena continuam exatamente como vieram no jogo.

Esta é a correção para o mod antigo que travava o jogo depois da atualização de
dezembro de 2026: o mod antigo era um `resources.assets` completo de uma versão
antiga, enquanto este projeto aplica somente os textos sobre a versão atual.

## Instalação fácil (release)

1. Baixe **`BTDAWN-PTBR.exe`** na
   [página de releases](https://github.com/naveganth/back-to-the-dawn_PTBR/releases/latest).
2. Feche o **Back to the Dawn**.
3. Execute o `BTDAWN-PTBR.exe`.
4. O instalador encontra a pasta do jogo no Steam automaticamente. Se não
   encontrar, cole ou arraste a pasta `Back To The Dawn_Data`.
5. Digite `S` e pressione Enter.
6. Abra o jogo e escolha **English** para ler em português.

O instalador cria um backup do arquivo original antes de substituir. Se o
Windows mostrar o aviso do SmartScreen, clique em **Mais informações** →
**Executar assim mesmo** (o executável não tem assinatura digital).

Para restaurar o original, copie o backup sobre o arquivo do jogo:

```powershell
Copy-Item "C:\Program Files (x86)\Steam\steamapps\common\MetalHeadGames\Back To The Dawn_Data\resources.assets.vanilla-backup" "C:\Program Files (x86)\Steam\steamapps\common\MetalHeadGames\Back To The Dawn_Data\resources.assets" -Force
```

O **Verificar integridade dos arquivos** da Steam também restaura o original.

## Status da tradução

| | |
| --- | ---: |
| Arquivos de idioma traduzidos | 166 |
| Entradas nesses arquivos | 62.734 |
| Traduzidas | 56.525 |
| Sem tradução | 6.209 |
| Cobertura | **90,1%** |

Linhas sem tradução continuam em inglês. Das 6.209 entradas vazias, **1.190
têm palavras** (diálogos, textos de interface, nomes); as outras 4.461 são
placeholders de emoção como `{think1}`, e 558 são apenas pontuação ou espaços.
Veja [`MISSING.md`](MISSING.md) para a lista por arquivo, exemplos e o relatório
completo em [`reports/missing.json`](reports/missing.json).

## Requisitos (para usar pelo código-fonte)

- Windows (o jogo é um build de Windows)
- Python 3.10 ou mais recente
- [UnityPy](https://github.com/K0lb3/UnityPy) 1.25.x

```powershell
py -m pip install -r requirements.txt
```

## Uso pelo código-fonte

O caminho abaixo é um exemplo. `--game-dir` é a pasta que contém
`resources.assets` e `globalgamemanagers`, normalmente:

```text
C:\Program Files (x86)\Steam\steamapps\common\MetalHeadGames\Back To The Dawn_Data
```

### 1. Gerar o arquivo traduzido

```powershell
py -m btdawn_ptbr build --game-dir "C:\Program Files (x86)\Steam\steamapps\common\MetalHeadGames\Back To The Dawn_Data"
```

O resultado fica em `out\resources.assets`. O comando recarrega o próprio
arquivo gerado e confere cada string traduzida antes de terminar.

### 2. Instalar

Feche o jogo primeiro.

```powershell
py -m btdawn_ptbr install --game-dir "C:\Program Files (x86)\Steam\steamapps\common\MetalHeadGames\Back To The Dawn_Data"
```

O `install` copia o original para `resources.assets.vanilla-backup` na primeira
vez e coloca o arquivo traduzido no lugar. No jogo, escolha **English** para ler
em português: a tradução ocupa os espaços do idioma inglês, igual ao patch
original.

Também é possível usar o instalador amigável sem gerar o executável:

```powershell
py installer_main.py
```

## Regerar depois de uma atualização do jogo

A Steam substitui o `resources.assets` quando o jogo atualiza. Basta rodar o
build de novo. Para gerar a partir de um arquivo limpo em vez do arquivo já
traduzido, aponte `--base-resources` para o backup:

```powershell
py -m btdawn_ptbr build --game-dir "...\Back To The Dawn_Data" --base-resources "...\Back To The Dawn_Data\resources.assets.vanilla-backup"
```

Depois instale novamente.

## Comandos

| Comando | O que faz |
| --- | --- |
| `build` | Aplica `data/pt-BR.json` e grava `out\resources.assets` |
| `install` | Faz backup do jogo e copia o build para a pasta do jogo |
| `report` | Recalcula `reports/missing.json` e mostra a cobertura |
| `extract` | Reconstrói `data/pt-BR.json` a partir de um mod antigo |

Exemplos:

```powershell
py -m btdawn_ptbr report --game-dir "...\Back To The Dawn_Data" --base-resources "...\resources.assets.vanilla-backup"
py -m btdawn_ptbr extract --legacy "C:\caminho\para\resources.assets" --game-dir "...\Back To The Dawn_Data"
```

O `extract` existe para regenerar o catálogo. Quem só quer jogar não precisa
dele.

## Gerar o executável do release

```powershell
powershell -ExecutionPolicy Bypass -File tools\build-release.ps1
```

O arquivo final fica em `dist\BTDAWN-PTBR.exe`. O script instala o PyInstaller,
empacota o catálogo junto e mostra o SHA-256.

## Como funciona

A versão atual do jogo guarda cada idioma em TextAssets separados, em caminhos
como `config/language/english/action_des`. O builder:

1. lê o `globalgamemanagers` para mapear esses caminhos para os path IDs dentro
   de `resources.assets`;
2. carrega somente os TextAssets de inglês;
3. substitui o valor de cada entrada cujo `ID` existe no catálogo;
4. mantém intactas todas as outras entradas e todos os outros objetos;
5. salva e recarrega o resultado para uma verificação rápida.

O `data/pt-BR.json` é indexado por arquivo e ID de entrada, então ele sobrevive
a mudanças de layout entre versões do jogo. IDs novos simplesmente continuam em
inglês até alguém adicionar a tradução.

## Como contribuir com traduções

Adicione o ID que falta no arquivo correspondente em `data/pt-BR.json`:

```json
"action_des": {
  "action_des_123": "Texto em português"
}
```

Depois rode o build e o `report` de novo. O `MISSING.md` e o
`reports/missing.json` são gerados a partir dos arquivos do jogo, então eles
sempre mostram as lacunas atuais.

## Aviso sobre IA

As ferramentas e a documentação foram escritas com um assistente de IA. As
strings da tradução **não** foram traduzidas por máquina neste projeto: elas
vêm do arquivo da tradução antiga feita por fãs. Detalhes arquivo por arquivo:
[`AI_DISCLOSURE.md`](AI_DISCLOSURE.md).

## Créditos e legal

- Jogo e assets: © Metal Head Games.
- Strings em português: os autores da tradução antiga feita por fãs.
- Este projeto é não oficial e não tem vínculo com a Metal Head Games. Ele não
  contém assets do jogo, apenas textos de tradução e ferramentas. Veja
  [`LICENSE`](LICENSE).
