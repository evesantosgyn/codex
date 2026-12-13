# Como montar o Projeto "Estúdio GL de Produção · The Space Between Us" no Claude

> Siga na ordem. Leva uns 15 minutos.

## 1. Criar o projeto

1. No claude.ai, abra **Projects** e clique em **Create project**.
2. Nome: **Estúdio GL de Produção · The Space Between Us**.
3. Descrição: *Showrunner e supervisão de produção com IA da série TSBU (keyframes, decupagem, pacotes do Flow).*

## 2. Colar as instruções

1. No projeto, abra **Instructions** (Instruções do projeto).
2. Cole **todo** o conteúdo de `01_INSTRUCOES-DO-PROJETO.md`.

## 3. Conectar o GitHub ao conhecimento do projeto

1. Em **Project knowledge**, clique em **+** e escolha **GitHub**.
2. Selecione o repositório **evesantosgyn/codex**, branch **main**.
3. Marque **só** as pastas e arquivos abaixo (o projeto tem limite de espaço; o repositório inteiro não cabe nem é útil):

**Regras e manuais**
- `CLAUDE.md`
- `00_ESTUDIO/03_manual-producao-ia.md`
- `00_ESTUDIO/05_HPS-1.0_padrao-producao.md`
- `00_ESTUDIO/08_UNCUT_direcao-criativa-intimidade_V01.md`
- `00_ESTUDIO/09_referencia-cenas-de-amor_V01.md`
- `00_ESTUDIO/10_FLOW-1.0_biblia-producao-google-flow.md`
- `templates/prompt-flow-omni.md`
- `templates/checklist-qc.md`

**Bíblia da série** (`SERIES_001_THE_SPACE_BETWEEN_US/01_SERIES_BIBLE/`)
- `registro-decisoes.md`
- `pendencias.md`
- `continuidade.yaml`
- `biblia-serie.md`
- `calendario-clima_T1.md`
- `flow-adaptacao-TSBU_V01.md`
- `canone-segredo-olivia.md`

**Personagens e locações**
- `02_CHARACTERS/*/ficha.md` (Claire, Olivia, Maya, June, Abel)
- `02_CHARACTERS/*/*_catalogo-expressoes-T1_V01.md` (os IDs EXP-C, EXP-O, EXP-M, EXP-J)
- `02_CHARACTERS/REFERENCIAS_CORPO-CASAL_V01.md`
- `03_LOCATIONS/*/ficha.md`

**EP03**
- `04_SCRIPTS/S01E03_THE-THINGS-WE-KEPT_V1.md`
- `04_SCRIPTS/S01E03_UNCUT_cenas-extras_V1.md`
- `05_STORYBOARDS/S01E03_SC006/TSBU_S01E03_SC006_DECUPAGEM-CINEMATOGRAFICA_V01.md` (e as das SC007, SC008, SC009 quando chegar a vez de cada uma)
- `05_STORYBOARDS/S01E03_FLOW/TSBU_S01E03_FLOW_KF-MANIFEST_V01.md`
- `05_STORYBOARDS/S01E03_FLOW/SC005/TSBU_S01E03_SC005_PACOTE-GEMINI_V01.md` e `TSBU_S01E03_SC005_HANDOFF-PEDRO_V01.md` (modelos do formato atual)

Se o projeto avisar que passou do limite, tire primeiro o `10_FLOW-1.0` e o `HPS` (o resumo deles já está nas instruções) e deixe as decupagens só da cena em que você estiver trabalhando.

> **Depois de cada sessão no Claude Code que mude arquivos**, abra o conhecimento do projeto e clique em **Sync** no GitHub, para o projeto ver a versão nova.

## 4. Subir os documentos do kit

Em **Project knowledge**, clique em **+ → Upload files** e suba:
- `02_CANONE-RESUMO.md`
- `03_ESTADO-ATUAL_EP03.md`

(O `00_GUIA-DE-MONTAGEM.md` é só para você; o `01_INSTRUCOES-DO-PROJETO.md` já foi colado nas instruções.)

## 5. Subir as imagens de referência

O GitHub conectado traz só texto; as imagens vão à mão. Descompacte o `TSBU_PROJETO-CLAUDE_IMAGENS-ESSENCIAIS_V01.zip` e suba as imagens no conhecimento do projeto:

- **Personagens:** os retratos e corpos realistas de Claire (e Claire aos 28), Olivia, Maya e June.
- **Rostos de referência aprovados:** os keyframes da SC002 (Maya e June) e da SC003 (Claire e Olivia).
- **Locações:** as vistas da tarde do escritório, o salão e o quarto de Olivia.

O `TSBU_PROJETO-CLAUDE_KEYFRAMES-E-LOCACOES_V01.zip` (todas as vistas de locação e todos os keyframes aprovados do EP03) fica no seu computador: em cada chat de keyframe você anexa ali mesmo só o que aquele prompt pede.

## 6. Ligar as ferramentas

Nas configurações do Claude (**Settings → Capabilities** ou **Feature preview**), ligue **Code execution and file creation** (análise e criação de arquivos). Assim o projeto consegue recortar e retocar imagens e gerar arquivos. Se não houver essa opção no seu plano, ele descreve o retoque e você ou o Pedro fazem.

## 7. Testar

Abra uma conversa nova dentro do projeto e mande:

> Leia o estado atual e me diga em que ponto estamos no EP03 e qual é o próximo passo.

Ele deve responder que as SC001 a SC005 estão prontas no Flow e que o próximo passo é o pacote de keyframes da SC006 para o Gemini. Se responder outra coisa, confira se os arquivos subiram.

## 8. O vai e volta com o Claude Code

- O **Projeto** é onde você trabalha cena a cena: revisa imagens, recebe prompts, monta pacotes.
- O **Claude Code** é quem **salva no GitHub**: ao aprovar algo no projeto, copie o bloco **PARA REGISTRAR** e cole numa sessão do Claude Code, junto com a imagem aprovada, se houver.
- Depois do registro, faça o **Sync** do GitHub no projeto.
