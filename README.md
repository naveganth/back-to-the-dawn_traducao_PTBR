# Back to the Dawn: Tradução PT-BR

Patch de tradução para **Back to the Dawn**, reconstruído a partir do arquivo
do próprio jogo.

A tradução original foi feita pela equipe **TRADUÇÕESPKG**. Este projeto apenas
transporta as strings dessa tradução para a versão atual do jogo e corrige o mod
antigo que travava depois da atualização de dezembro de 2026.

Existem duas formas de instalar: o instalador automático ou o arquivo pronto
para arrastar e soltar. As duas estão na
[página de releases](https://github.com/naveganth/back-to-the-dawn_PTBR/releases/latest).

## Opção 1: instalador automático

1. Baixe **`BTDAWN-PTBR.exe`** na página de releases.
2. Feche o **Back to the Dawn**.
3. Execute o `BTDAWN-PTBR.exe`.
4. O instalador encontra a pasta do jogo no Steam automaticamente. Se não
   encontrar, cole ou arraste a pasta `Back To The Dawn_Data`.
5. Digite `S` e pressione Enter.
6. Abra o jogo e escolha **English** para ler em português.

O instalador cria um backup do arquivo original antes de substituir. Ele lê o
`resources.assets` da sua instalação, aplica as strings de `data/pt-BR.json` e
confere o resultado antes de gravar.

O executável não tem assinatura digital. Se o Windows mostrar o aviso do
SmartScreen, clique em **Mais informações** e depois em **Executar assim
mesmo**.

## Opção 2: arrastar e soltar

1. Baixe **`resources.assets`** na página de releases (cerca de 464 MB).
2. Feche o **Back to the Dawn**.
3. Abra a pasta do jogo. O caminho padrão é:

   ```text
   C:\Program Files (x86)\Steam\steamapps\common\MetalHeadGames\Back To The Dawn_Data
   ```

4. Renomeie o `resources.assets` que já está lá para
   `resources.assets.original`. Isso é o seu backup.
5. Arraste o `resources.assets` baixado para dentro dessa pasta e confirme a
   substituição.
6. Abra o jogo e escolha **English** para ler em português.

Para desfazer, apague o arquivo traduzido e renomeie `resources.assets.original`
de volta para `resources.assets`. O **Verificar integridade dos arquivos** da
Steam também restaura o original.

Cada release inclui o arquivo `resources.assets.sha256`. Para conferir o
download no PowerShell:

```powershell
Get-FileHash .\resources.assets -Algorithm SHA256
```

O hash precisa bater com o conteúdo do arquivo `.sha256`.

## Status da tradução

| | |
| --- | ---: |
| Arquivos de idioma | 166 |
| Entradas nesses arquivos | 62.734 |
| Traduzidas | 56.525 |
| Textos que ainda faltam | 1.190 |
| Cobertura do texto | **97,9%** |
| Emotes, pontuação e vazios (não precisam de tradução) | 5.019 |

Emotes são códigos como `{think1}` e `{happy1}`. O jogo os usa para mudar a
expressão do personagem, então eles não são frases e não entram na conta de
tradução. O mesmo vale para linhas que têm apenas pontuação ou espaços.

Das 1.190 linhas de texto que faltam, muitas são nomes: `goodjob` tem 395
nomes de créditos e apoiadores, `npc_name` tem 114 nomes de personagens e
`prisoner_name` tem 49. O resto são falas curtas, rótulos de interface, itens e
habilidades. Veja [`MISSING.md`](MISSING.md) para a lista por arquivo, exemplos
e o relatório completo em [`reports/missing.json`](reports/missing.json).

Linhas sem tradução continuam em inglês.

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
vez e coloca o arquivo traduzido no lugar.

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

O arquivo pronto do release é gerado por esse mesmo processo: são 992.263
objetos preservados com os mesmos IDs do original, e todo objeto fora dos 166
TextAssets traduzidos é idêntico byte a byte.

## Como contribuir com traduções

Adicione o ID que falta no arquivo correspondente em `data/pt-BR.json`:

```json
"action_des": {
  "action_des_123": "Texto em português"
}
```

Depois rode o build e o `report` de novo. O `MISSING.md` e o
`reports/missing.json` são gerados a partir dos arquivos do jogo, então eles
sempre mostram as lacunas atuais. Para regerar o `MISSING.md`:

```powershell
py tools\render_missing.py
```

## Aviso sobre IA

As ferramentas e a documentação foram escritas com um assistente de IA. As
strings da tradução **não** foram traduzidas por máquina neste projeto: elas
vêm da tradução feita pela equipe TRADUÇÕESPKG. Detalhes arquivo por arquivo:
[`AI_DISCLOSURE.md`](AI_DISCLOSURE.md).

## Créditos e legal

- Tradução em português: equipe **TRADUÇÕESPKG**.
- Jogo e assets: © Metal Head Games.
- Este projeto é não oficial e não tem vínculo com a Metal Head Games.

O código e o catálogo deste repositório não incluem assets do jogo. O arquivo
`resources.assets` do release é o arquivo da sua própria instalação com os
textos trocados, oferecido como conveniência para quem não quer usar Python.
Baixe apenas se você possui uma cópia legítima do jogo. Veja [`LICENSE`](LICENSE).
