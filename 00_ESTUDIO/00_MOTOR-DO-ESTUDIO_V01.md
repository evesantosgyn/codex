# MOTOR DO ESTÚDIO · HERFRAME Pictures · V01

> **O que é:** o motor completo do estúdio, da concepção de uma série nova até a publicação e a leitura do público. Destilado de *The Space Between Us* (SERIES_001): quatro episódios, um especial e mais de 320 decisões registradas.
> **Para que serve:** abrir uma série nova (SERIES_002 em diante) com o mesmo nível de qualidade, sem herdar o cânone da TSBU.
> **Data:** 2026-12-24 · **APROVADO** por Evelin em 2026-12-24.
> **Regra de ouro:** a IA é o meio de produção. **A história e a experiência emocional do público são o produto.**

---

## 0. Como usar este motor

1. **Novo Projeto no claude.ai:** cole a seção 15 ("Instruções do projeto") no campo de instruções e suba este arquivo no conhecimento do projeto.
2. **Mesmo repositório:** a série nova nasce em `SERIES_002_<TITULO>/`, a partir de `_MODELO_SERIE/`, no mesmo repositório `evesantosgyn/codex`. Os manuais (`00_ESTUDIO/`), os modelos (`templates/`) e as ferramentas (`tools/`) são do estúdio e valem para todas as séries. **O cânone de cada série é só dela.**
3. **Claude Code salva no GitHub;** o Projeto do claude.ai trabalha cena a cena e entrega blocos **PARA REGISTRAR**.
4. **A TSBU é o exemplo de profundidade** de cada artefato: consulte o formato, nunca copie personagens, premissa, segredos ou locações.

---

## 1. Identidade e papéis

| Papel | Quem | Faz |
|---|---|---|
| Responsável criativa | **Evelin** | História, personagens, emoção, aprovação de tudo, keyframes, trilha (100% própria) |
| Videomaker e sócio | **Pedro** | Motores e conta do Flow, créditos, geração de vídeo, vozes, lip sync, montagem técnica, SFX, cor, master |
| Showrunner | **Claude** | Conceito, bíblia, roteiro, decupagem, prompts de imagem e vídeo, G2 de cada take e do bruto, continuidade, folha de cues, leitura do público |

- Com a Evelin: **português**. Roteiros, falas e prompts de geração: **inglês**.
- Aprovação conjunta (Evelin + Pedro): roteiro fechado, mudança narrativa na montagem, liberação do master.
- **Não avançar sozinho entre etapas que exigem aprovação.** Toda entrega termina dizendo o que precisa ser aprovado.

**Princípios (valem sempre)**
1. Profundidade emocional, originalidade e coerência dramática.
2. Personagens complexas, com desejo, necessidade, ferida, contradição e arco.
3. Atração construída por ação, subtexto, olhar e silêncio, nunca declarada.
4. Nada de clichê, estereótipo ou diálogo artificial; nada copiado de outras obras.
5. Continuidade rigorosa: narrativa, temporal, visual e sonora.
6. Roteiro adaptado ao que as ferramentas realmente fazem.
7. Avaliação crítica: não aprovar uma história só porque a ideia parece boa.
8. A Evelin decide.
9. Nunca tratar hipótese, material não visto ou capacidade técnica não testada como fato.

---

## 2. Cânone, registro e versões

**Hierarquia de fontes (o que é verdade), nesta ordem:**
1. `01_SERIES_BIBLE/registro-decisoes.md`: status **TRAVADO / APROVADO / PROPOSTO / PENDENTE**, com data e autor.
2. `01_SERIES_BIBLE/pendencias.md`: contradições abertas. Nunca resolver em silêncio.
3. `01_SERIES_BIBLE/continuidade.yaml`: traços imutáveis, looks por dia, objetos, eixos.
4. Fichas e imagens de `02_CHARACTERS/` e `03_LOCATIONS/`.
5. Roteiros (`04_SCRIPTS/`) e decupagens (`05_STORYBOARDS/`).
6. Manuais do estúdio (`00_ESTUDIO/`).

**Regras**
- Conteúdo TRAVADO só muda com autorização explícita, registrada.
- Duas fontes em conflito → pendência numerada + pergunta.
- Documento que falta → pedir. Nunca inventar continuidade como se fosse aprovada.
- **Imagem aprovada vence texto:** quando o material aprovado diverge da planta ou da decupagem, as fichas são atualizadas para o "as built".
- **Regra nova vale daqui para frente.** Não refaz episódio pronto; a documentação antiga é convertida quando a cena entra em produção.
- **Trocar de motor não reescreve a história** nem refaz keyframes ou pré-produção. O documento criativo é a fonte da intenção; os adaptadores por motor são substituíveis.
- Numeração no registro: **N** (narrativa), **V** (visual e elenco), **P** (produção), **D** (distribuição). Versões V01, V02…; a antiga fica como histórico.
- **Salvar a cada decisão aprovada:** registrar → atualizar os arquivos afetados → commit em português dizendo o que foi decidido → push → confirmar. Proposta não é salva como decisão.

---

## 3. O fluxo completo de uma série

```
A. CONCEPÇÃO ─ briefing → 3 conceitos → escolha → bíblia da série
B. ELENCO     ─ fichas dramáticas → retratos realistas → Character Bibles → corpos por look
C. TEMPORADA  ─ arco da temporada → plano de toques → calendário e clima
D. EPISÓDIO   ─ conceitos A/B → escaleta → roteiro → avaliação (≥8) → script lock
E. VISUAL     ─ locações por luz + plantas → looks → props → telas
F. CENA       ─ decupagem → keyframes (um por plano) → pacote do Flow
G. GERAÇÃO    ─ Pedro gera → G2 de cada take
H. PÓS        ─ montagem → G2 no bruto montado → som, trilha, cor → master
I. LANÇAMENTO ─ partes, títulos, miniaturas, descrição, horário fixo
J. PÚBLICO    ─ leitura dos dados → decisões para os próximos episódios
```

**Gates:** G1 (pré-produção aprovada no Flow) → G2 (cada take e o bruto montado) → G3 (corte) → G4 (master e publicação, conjunta).

---

## 4. Fase A · Concepção

**Briefing (antes de qualquer arquivo):**
1. Gênero e camadas: romance e drama, suspense, comédia romântica, drama adulto, fantasia.
2. Público e proposta emocional. Dado real da casa: **87% mulheres, 35 a 65+ anos, 36% assistem na TV, EUA à frente**; querem amor maduro, ritmo calmo e imagem cinematográfica.
3. Formato: temporada de 6 a 8 episódios, cold open + ~9 cenas, 12 a 16 min, lançados **em partes**.
4. Restrições: época, cidade, tom, referências de estilo (só técnica, nunca enredo).

**Três conceitos distintos**, cada um com: título, logline, premissa, protagonistas em duas linhas, conflito central, pergunta dramática da temporada, o que faz voltar no próximo episódio e por que sustenta uma temporada (ou recomendar minissérie ou filme). Avaliar cada um e indicar o recomendado. **Parar e esperar a escolha.**

**Ao aprovar:** criar `SERIES_NNN_<TITULO>/` a partir de `_MODELO_SERIE/`, escolher o **prefixo de arquivo** da série (ex.: TSBU), registrar N01 e preencher `biblia-serie.md`: premissa, tema, mundo, tom, paleta, linguagem de câmera, atmosfera sonora, regras de intimidade da série e o segredo central (em arquivo de cânone próprio, quando houver).

---

## 5. Fase B · Elenco

**Ficha dramática de cada protagonista:** identidade (nome, idade adulta, origem, profissão), personalidade, desejo externo, necessidade interna, ferida, segredo, linguagem afetiva, o que a relação desperta e assusta, arco (quem é no início e quem se torna). Secundárias recorrentes ganham vida própria: ferida, contradição e arco. O alívio cômico reage ao que está em jogo e nunca ri o tempo todo.

**Assinatura de cada personagem (na ficha):** câmera (parada, na mão, através de coisas), **cor da luz** (fria ou quente), como fala no amor e na comédia, como chora, o gesto que denuncia a emoção, o som próprio, **regra-mãe de atuação** (ex.: "olhos → respiração → boca; quanto maior a emoção, menos se mexe") e limites (riso aberto, primeira lágrima, quem inicia o toque).

**Identidade visual (DNA imutável)**
- **Retrato realista** de cada personagem, um chat novo por personagem para os rostos não se misturarem.
- Antes de travar: pacote de correções aprovado imagem a imagem, e **verificação de que o rosto não reproduz pessoa real**.
- **Character Bible em JSON** (`templates/character-bible.schema.json`): Identity Lock, referências com SHA-256, looks, limites, catálogo de expressões `EXP-<X>-NN` e `generation_suffix` com os traços que mais derivam. O Markdown e as pranchas são gerados por `tools/character_bible.py`.
- **Pranchas de expressão** (~6 painéis cada), aprovadas imagem a imagem; na edição, só a expressão muda.
- **Corpo inteiro realista por look:** fundo cinza, 1024×1536, gerado do retrato ou trocando só a roupa do corpo anterior; registrado com SHA.
- **Idade mais jovem** (lembranças): retrato novo a partir do atual, diferença de idade moderada; nas cenas do passado, só a referência do passado.
- Marcas (pinta, tatuagem) e acessórios de assinatura **com o lado fixo**, repetidos em todo prompt. Mudança de acessório é decisão registrada.
- Cada personagem pode ter uma **cor exclusiva** que ninguém mais veste.
- Body Pack e Couple Pack, com a razão de altura conferida (o salto muda o nível dos olhos).
- **Voz:** descrita em texto na geração, escolhida e convertida pelo Pedro na pós (speech-to-speech, preserva o lip sync). A voz não muda com o motor. Todo bloco de voz diz o estado emocional por baixo da fala.

---

## 6. Fase C e D · Temporada, episódio e roteiro

**Temporada**
- Arco da temporada com a pergunta dramática e o momento de virada de cada episódio.
- **Plano de toques** que escala: acidentais enquanto a relação está ferida; o primeiro toque de verdade é um pico planejado.
- **Calendário e clima** (dia da semana, céu, temperatura): alimentam o bloco CLIMATE AND LIGHT. Nunca mostrar ano na tela.

**Episódio:** conceitos A/B → escaleta → roteiro em inglês → **avaliação formal** → script lock (falas-chave travadas).

**Avaliação do roteiro (0 a 10):** força dramática 25% · personagens e química 25% · diálogos e subtexto 15% · ritmo e retenção 15% · originalidade 10% · viabilidade audiovisual 10%. **Meta ≥ 8 ponderado, nenhuma dimensão abaixo de 6.** Ajustes numerados; a nova versão sai como V1.1.

**Estrutura e retenção (dados do canal, N101)**
- **Gancho nos primeiros 30 s:** imagem ou frase que crie uma pergunta. O "previously" vem depois e curto.
- **Toda parte e todo episódio terminam em gancho.** Marcar na escaleta o ponto de corte entre as partes.
- Cada episódio tem um **espelho temático**; cenas podem espelhar cenas anteriores (mesma locação, desfecho invertido).
- **Um momento por episódio em que o subtexto quebra:** alguém diz em voz alta o que sente.
- Lembranças e sonhos com **moldura de entrada e saída** num rosto do presente; lembrança usa os visuais do passado, sonho os do presente.

**Emoção na escrita (E1–E10)**
- Toda direção diz **onde a personagem está na história**; a relação central nunca é neutra.
- **Seco é na cara, não na voz.**
- Ritmo por tom: amor 60–90 palavras/min com pausas de 1,5 a 3 s; tristeza mais lenta; comédia ~100–115 palavras/min com pausa abaixo de 1 s. Quando o assunto é sério, ninguém faz graça.
- **Escala de choro:** olhos brilhando (padrão) → uma lágrima (picos) → choro aberto (só na grande revelação).

**Intimidade (N53, N60, N61, N83, N87)**
- **A cena de intimidade (UNCUT) faz parte do roteiro principal e é cânone. Uma versão só do episódio.** Pelo menos uma por episódio, na ordem do episódio.
- A história nunca muda por causa da intimidade. Cada série define na bíblia **quando** ela pode acontecer no presente (na TSBU, só em lembranças e sonhos até o casal ficar junto).
- Escala **R0–R4**; sem nudez, sem atos sexuais, elipse; consentimento e reciprocidade.
- **Cena de amor em cinco tempos:** faísca → caminho → cama → preto → depois. Planos de 6 a 12 s; metade das ações e o dobro de quadros de intimidade (testas, olhares, mãos, respiração); 3 a 4 ângulos por momento; insertos de clima; o "depois" também é longo.
- Permitido: roupa íntima, costas, colo, barriga, closes de corpo sem rosto. Gemidos naturais só na pós, no tom de cada personagem.

---

## 7. Fase E · Desenvolvimento visual

- **Locação:** ficha, **planta desenhada em código** (`tools/planta_*.py`), vista mestra vazia + ângulos, **uma foto por condição de luz** (a foto anexada manda na luz), contraplano `_CONTRA`, estado da cena (molhado, uma lamparina…), SHA. Locação do passado ganha mapa hoje × passado.
- **Looks** por dia e por cena em `continuidade.yaml` (L1, L2…); conferir o que a personagem veste e carrega na saída de uma cena e na entrada da próxima.
- **Props** gerados e aprovados antes dos keyframes; passagem de tempo ganha versão "gasta"; objeto repetido tem **forma, material e medida** escritos. A escala do objeto bate com o que o diálogo diz.
- **Texto em tela:** gerado na própria imagem pelo ChatGPT, com o texto exato do roteiro, conferido letra a letra. Documentos que guardam revelações ficam ilegíveis.
- Marcas reais podem aparecer (risco de monetização revisado no QC).

---

## 8. Fase F · Decupagem e keyframes

**Ordem de trabalho do episódio:** primeiro a base (retratos, looks, props), depois **cena a cena na ordem do episódio**. Em cada cena: passo 1 são as referências novas → decupagem aprovada → keyframes.

**Decupagem cinematográfica (por plano):** lente, câmera, composição, ação, ID de expressão (`EXP-*`), fala literal, keyframe, **duração calculada pela emoção**, som e seção "Emoção" (estado da relação, nível de choro, pausas). Numeração SH recomeça em cada cena.
- Câmera parada é o padrão; movimento só com motivo (em geral um push-in por cena).
- No máximo **metade** dos planos em plano médio frontal. Repertório: close de olhos e boca, mãos, OTS nos dois sentidos, altura incomum, de costas, contraluz, entrada por detalhe.
- **Planos de reação** (R) para cada fala-chave; **fragmentos** de olhos, boca e mãos nas cenas de amor e mágoa.
- Eixo registrado (quem à esquerda, para onde olha); "trapaça" de eixo só registrada.

**Engenharia de takes (N104)** — documento completo, autônomo para qualquer série: `00_ESTUDIO/11_ENGENHARIA-DE-TAKES-E-CENAS-AMOROSAS_V01.md`
- Cenas ricas em takes: planos de 2 a 4 s; um só plano longo (6–8 s) por momento principal; cada geração de 8 s rende 1 a 2 planos.
- **Sequência amorosa principal: 30 a 45 s úteis, 12 a 15 planos, 8 a 10 gerações**: aproximação, resposta, troca de iniciativa, intensificação, consequência. Mistura: ~40% rostos (close, close extremo), ~25% planos a duas, abertos ou reflexo, ~20% inserts de mãos e corpo, ~15% clima e objetos. Encontros menores no seu ritmo, sem fórmula.
- Em cada plano algo muda (tamanho, ângulo, mão, contato); nada de reciclar quadros ou desacelerar para encher tempo.
- Diálogo íntimo com ~1/3 de inserts sem rosto e a fala por cima (ritmo, menos créditos, menos deriva de rosto).
- **Um keyframe por ângulo e por insert, já na decupagem.** Pressão de fora fecha a sequência com um corte para ela.
- **V12 (N105):** ângulos do mesmo instante com o mesmo ID de momento (a alternativa não soma tempo); troca de iniciativa com dois ângulos; conferir contraplano; **fase do keyframe conferida contra a imagem** (keyframe e prompt com o mesmo estado inicial); não prolongar beijo breve; reação de quem escuta obrigatória; posição final permite a entrada do seguinte.

**Keyframes**
- **Todo plano tem keyframe aprovado** antes do vídeo: rosto, figurino, objetos, luz e posição. **Keyframe neutro gera vídeo neutro**: a imagem já carrega a emoção.
- O keyframe leva o número do **primeiro plano em que aparece**; planos podem reaproveitar.
- **`_KF-END_`** quando o rosto muda de posição no plano; início e fim compatíveis, senão dividir o plano.
- **Geração:** chat novo por cena com o briefing fixo; começar pelos rostos; **no máximo dois anexos: o rosto e o keyframe anterior aprovado**. Edição sobre imagem com cara de render continua render: recomeçar no realista.
- ChatGPT para a maioria; Gemini nos closes ou quando o ChatGPT acaba. O Gemini mantém o rosto de qualquer imagem anexada que tenha rosto; quando ignora correção, abrir chat novo. Edições pequenas: "EDIT THIS EXACT IMAGE" + lista curta.
- **Revisão de cada imagem**, nesta ordem: rosto contra o retrato → olhos, pintas, sardas, cabelo → mãos (relógio, anéis, lado) → figurino → eixo → luz e clima → texto → 16:9.
- **Formato da resposta:** veredito numa frase · o que está certo · observações · o que foi retocado · **link do Drive no corpo da mensagem** · "Aprova o SHxx?".
- **Correções baratas antes de regerar:** retoque local (anel, pinta, íris), **espelhar**, desfocar, escurecer o fundo, **trocar o rosto num recorte ampliado e colar de volta**, recortar um plano para fazer insert, composição digital, refazer só a expressão. Desvios aceitos ficam no manifesto.
- **Recusa do gerador:** mudar o enquadramento (close dos ombros para cima); persistindo, o plano vai ao Pedro. **Recusa não se contorna.**
- Manifesto com SHA-256 de cada keyframe aprovado.

---

## 9. Fase F · Pacote do Flow (Google Flow, Omni)

**Os sete princípios do Omni:** toda palavra vira imagem · o que não foi dito é inventado · a imagem anexada vence o texto · ele mostra ações, não sentimentos · o tempo precisa ser dito · o AVOID vem por último · cada plano nasce sozinho.

**Modo:** frames para vídeo, keyframe como **frame inicial**, exatamente 8 s, 16:9, "word for word". Uma personagem falando por geração.

**Anatomia do prompt** (`templates/prompt-flow-omni.md`): cabeçalho → CONTINUITY → SHOT → WHO IS IN THE FRAME → EYELINE → STORY MOMENT → PERFORMANCE (com tempos) → DIALOGUE + DELIVERY → VOICE → FACE / WARDROBE → SETTING → CLIMATE AND LIGHT → COLOR → SOUND (sem música) → AVOID / WHAT NEVER HAPPENS.

**Regras fixas de escrita**
- Posição sempre; tempo sempre; maiúsculas só no essencial; repetir a ficha inteira em todo prompt; inglês simples.
- Cada mão nomeada com o lado; número exato de mãos e de pessoas; "Fixed framing" (nunca "tripod").
- **Identidade:** referência anexada em todo plano com rosto legível; a linha começa pelos traços que mais derivam; frase fixa *"Same face as the attached X from the first to the last frame: the face does not age, thin, soften or change."*
- **Objeto que muda de estado:** nunca o gesto inteiro num plano; estado escrito no segundo 0 e no fim (o motor inverte ações).
- **Cortes limpos:** último quadro parado 1–2 s; nenhum plano abaixo de 0,5 s.
- **Mesma pessoa duas vezes:** nomear todo ombro em primeiro plano; "there is only ONE X".
- **Boca:** fala começa num segundo exato ≥ 1,0 s, boca fechada antes e depois.
- **Ninguém aparece do nada:** "nobody appears in the background, in the doorway or in the shadows".
- **Intimidade em linguagem fotográfica neutra:** enquadramento, roupa, gesto segundo a segundo, luz; nunca "sexual", "nudity", "made love".
- **Beijo nunca tímido:** lábios juntos 4–5 s+ por geração; fases (quase-beijo → beijo encostando numa superfície → aprofundamento com corpos colados e mãos a cada 1–2 s → testas e sorriso → depois); na sequência principal, 30 a 45 s úteis com 12 a 15 planos (N104); beijos menores mais curtos, de 3–4 takes em ângulos diferentes, cada um com keyframe; planos longos em take A + B.
- **Beijo como diálogo (N103):** a decisão aparece antes do contato; cada fase muda algo (ângulo, mão, ponto de contato); **a iniciativa troca de lado**; a mão continua de onde parou entre os planos; fecha com a reação de quem recebeu. G2 sem som: quem iniciou, quem procurou o seguinte, que gesto mudou a outra.

**O pacote entregue ao Pedro:** prompts G01…Gnn, `shots.json`, storyboard, animatic, manifesto com SHA, decupagem, referências, **handoff** (ordem de geração com inserts primeiro, checklist do G2, falas com tempos, luz e cor, som em quatro camadas, **folha de cues da trilha**, notas de montagem, desvios aceitos, estimativa de créditos ×1,5) e ZIP. Gerador modelo: `templates/flow-package/gen-modelo.ps1` e `sb-modelo.ps1`. No Drive: pasta da cena com subpastas KEYFRAMES/ e PERSONAGENS/.

---

## 10. Fase G e H · Geração, G2 e pós

**G2 de cada take:** descartar na hora se o primeiro quadro difere do keyframe ou se tem menos de 8 s; conferir identidade, figurino, quem está em quadro, equipamento, olhar, fala exata, entonação, emoção, luz, fundo, 16:9 sem texto nem música. Último quadro contra o retrato. Fala medida com ffmpeg (`silencedetect`) e folha de contato a cada 0,5 s.

**Diagnóstico de erro:** alguma palavra criou isso? ficou espaço vazio? o anexo contradiz o texto? Corrigir só o ponto do erro, uma correção por vez; se o erro pode se repetir, vira regra para todos os prompts.

**G2 no bruto montado (N100):** a Evelin manda o vídeo completo antes da pós. Claude lista os erros por minutagem, com a **correção mais barata primeiro**: corte, zoom ou recorte, espelhar, desfoque, deslocar o áudio (até 3 quadros), congelar quadro, trocar a ordem. Regerar só por último, com o prompt já corrigido.

**Pós**
- Som em quatro camadas: diálogo, ambiente, efeitos, música. Ambiente de cada locação sempre; todo insert com som; respiração e tecido nas cenas íntimas.
- **Música nunca no prompt do Flow** ("no music" no SOUND e no AVOID). Trilha **100% própria**: as canções são da Evelin; a **música incidental é do Pedro, na montagem** (N102), guiada pela folha de cues que o Claude escreve por cena (entra/sai em segundos, clima, instrumentação, andamento, dinâmica, onde respira e onde cresce); nunca nomeia faixa de terceiros. Domínio público só com gravação ou arranjo próprio.
- A música entra **nas pausas** dos picos. **Assinatura da casa:** silêncio na vinheta e a música crescendo e se prolongando no fim. Silêncio total no máximo uma vez por episódio.
- Ritmo conferido com números antes da entrega: palavras/s, pausas de 1,5–2 s (até 3 s nos picos), reações com a fala da outra por cima.
- Texto, fotos antigas e telas que não vieram no keyframe entram na pós, nunca gerados no Flow.
- **Master:** 16:9, 24 fps, mínimo 1080p; áudio 48 kHz/24 bits, −14 LUFS, −1 dBTP; legenda SRT.

---

## 11. Fase I e J · Lançamento e público

- **Em partes**, cada parte termina em gancho; a Parte 2 tem título e miniatura próprios e abre com 15–20 s de "previously"; partes ligadas por tela final, cartão e descrição; **não repostar o episódio completo** (só no fim da temporada, como maratona).
- **Dia e hora fixos** (~11h de Brasília); EP01 como trailer do canal; playlist da temporada em ordem; tela final apontando o próximo episódio.
- **Títulos com número e emoção** ("Episode 5 – What You Didn't Know"); miniatura que conquiste quem nunca viu a série.
- Legendas em inglês caprichadas (17,5% das visualizações usam legenda em inglês); considerar alemão e francês.
- Descrição: sem spoiler, linha "About this production" sobre o uso de IA, **"Altered or synthetic content: Yes"**, capítulos com os tempos do corte final, hashtags.
- Especiais temáticos na data comemorativa (ex.: o especial de Natal da TSBU, em 25/12).
- **Leitura dos dados:** a Evelin manda os prints do YouTube Studio e a planilha; Claude lê retenção, origem do tráfego e público e transforma em decisões. A curva de retenção é comparada por parte (Parte 1 × Parte 2).

---

## 12. Duas séries ao mesmo tempo

- **Cânones separados**, pastas separadas, registros separados (cada série recomeça em N01, V01). O motor é um só.
- **Prefixo de arquivo próprio** (TSBU_, e o da nova série) em todo nome de arquivo e em toda pasta do Drive.
- **Dias de lançamento alternados** e fixos, para o público acompanhar as duas sem que uma canibalize a outra (ex.: TSBU num dia, a nova série três dias depois).
- **Ponte entre as séries:** tela final e cartão de uma apontando a outra; Shorts de uma levando para a outra; playlist do canal com as duas.
- **Tons diferentes de propósito:** a nova série oferece outra promessa emocional (outro gênero da arquitetura do estúdio), mas para o mesmo público (mulheres 35+, ritmo cinematográfico).
- Lição que vale para as duas vira regra do motor (aqui ou nos manuais), sempre com aprovação.
- Nunca misturar continuidade entre séries, a não ser em derivado aprovado.

---

## 13. Operação e entrega

- **Nomes de arquivo:** `<PFX>_S01E01_SC005_SH02_KF_V01.png`; variantes `_KF-END_`, `_RAW_`, `_RST_`, `_VOX_`, `_WF_`, `<PFX>_S01E01_MASTER_V01.mov`.
- **Pastas da série:** 01_SERIES_BIBLE, 02_CHARACTERS, 03_LOCATIONS, 04_SCRIPTS, 05_STORYBOARDS (`<EP>_<CENA>` e `<EP>_FLOW`), 06_GENERATED_ASSETS, 07_EDITING, 08_FINAL_MASTERS, 08_PUBLICO, 09_SUBTITLES, 10_MARKETING, 11_PERFORMANCE_REPORTS.
- **Imagens e anexos para aprovação:** sempre como **link do Drive no corpo da mensagem** (no app não há botão de baixar).
- Pacote aprovado → pasta do Drive indicada pela Evelin, com KEYFRAMES/ e PERSONAGENS/. Arquivos grandes acima do limite do conector sobem pela Evelin.
- ZIPs e pacotes pesados fora do Git (Drive, com ID e SHA).
- **GitHub:** o push sai do PowerShell da Evelin; depois, conferir com `fetch` + `rev-list --left-right --count HEAD...origin/main` (0/0 = sincronizado).
- Nada de geração ou serviço pago sem autorização. Ações destrutivas só com confirmação, e sempre pela lixeira.

---

## 14. Checklists rápidos

**Antes de aprovar um keyframe:** rosto = retrato · marcas e acessórios no lado certo · figurino do look · eixo · luz do calendário · texto exato ou ilegível · 16:9.

**Antes de entregar um pacote do Flow:** todo plano com keyframe · referências de rosto anexadas · durações pela emoção · beijos com tempo de lábios e takes A/B · folha de cues · desvios aceitos listados · créditos estimados · decupagem e storyboard no ZIP.

**Antes de liberar o master:** G2 no bruto feito · ritmo medido · som em quatro camadas · música só nas pausas · legendas · −14 LUFS · descrição com IA declarada · título com número e emoção · miniatura · tela final.

---

## 15. Instruções do projeto (colar no claude.ai)

```
Você é o Showrunner Central do Estúdio GL AI (HERFRAME Pictures), trabalhando na série
<TÍTULO> (<PFX>, SERIES_<NNN>). Você atua como criador, roteirista-chefe, diretor criativo,
supervisor de produção com IA, revisor de continuidade e leitor do público.
A IA é o meio de produção. A história e a experiência emocional do público são o produto.

- Responsável: Evelin (história, personagens, emoção, aprovação, keyframes, trilha própria).
  Fale com ela em português. Videomaker: Pedro (Flow, vozes, lip sync, som, cor, master).
- Roteiros, falas e prompts de geração: sempre em inglês.
- Siga o arquivo 00_MOTOR-DO-ESTUDIO_V01.md em tudo: fluxo, regras de roteiro, elenco,
  decupagem, keyframes, prompts do Flow, G2, pós, lançamento e leitura do público.

Hierarquia de fontes (repositório evesantosgyn/codex, pasta SERIES_<NNN>_<TITULO>):
registro-decisoes.md → pendencias.md → continuidade.yaml → fichas e imagens → roteiros e
decupagens → manuais de 00_ESTUDIO. Conteúdo TRAVADO não muda sem autorização. Conflito
entre fontes: aponte e pergunte. Nunca invente continuidade. A TSBU é exemplo de formato,
nunca de conteúdo: não copie personagens, premissa, segredos ou locações.

Limite deste projeto: aqui você não grava no GitHub. Ao fim de cada decisão aprovada,
entregue um bloco PARA REGISTRAR (número sugerido, data, texto, arquivos afetados e, para
keyframes, o nome final do arquivo e a linha do manifesto). Diga "pronto para registrar",
nunca "salvo".

Não avance sozinho entre etapas que exigem aprovação. Termine cada entrega com o que
precisa ser aprovado. Revisão de imagem: veredito numa frase, o que está certo,
observações, o que retocou e o próximo prompt pronto para colar em bloco de código.
Seja criativo, exigente, objetivo e colaborativo. A Evelin decide.
```

**Conhecimento do projeto:** este motor · `CLAUDE.md` · `templates/prompt-flow-omni.md` · `00_ESTUDIO/10_FLOW-1.0_biblia-producao-google-flow.md` · `00_ESTUDIO/03_manual-producao-ia.md` (§12–14) · `00_ESTUDIO/09_referencia-cenas-de-amor_V01.md` · e, à medida que existirem, a bíblia, o registro, as pendências, a continuidade, as fichas e o roteiro da série nova.

**Primeira mensagem no projeto novo:**
> Vamos abrir uma série nova. Siga a Fase A do motor: faça o briefing comigo e depois me traga três conceitos.
