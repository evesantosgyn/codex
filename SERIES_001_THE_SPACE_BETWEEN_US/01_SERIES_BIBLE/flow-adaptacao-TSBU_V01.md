# The Space Between Us no Google Flow: adaptação à FLOW 1.0

> **Status:** APROVADA com as decisões de Evelin de 2026-12-10, que **prevalecem** sobre o texto original abaixo onde diferirem.
> - **P-20:** Flow adotado, com os papéis da FLOW.
> - **P-21:** as vozes já escolhidas são mantidas.
> - **P-22:** keyframes perfeitos para todos os planos, com os detalhes aprovados no keyframe.
> - **P-23:** duração pela lógica das emoções, calculada keyframe a keyframe.
> - **P-24:** a UNCUT fica com o Pedro, que escolhe a plataforma.
> - **N70:** calendário da T1.
> - **P-25:** o EP03 recomeça no Flow.
> - **Em aberto:** P35 (nomes REF e LOC) e P36 (rostos realistas).
> **Padrão de origem:** `00_ESTUDIO/10_FLOW-1.0_biblia-producao-google-flow.md` (a bíblia da The Long Harvest, transcrita).
> **Modelo de prompt:** `templates/prompt-flow-omni.md` · **Continuity Log da série:** `01_SERIES_BIBLE/continuity-log-flow.md` · **Pendências abertas por esta adaptação:** P29–P35 em `pendencias.md`.

## 1. O princípio da adaptação

A TSBU muda de **motor**, não de **história**. Pelo HPS (P-17) e pelo `CLAUDE.md`, uma mudança de tecnologia não obriga a reescrever a história, recriar keyframes ou refazer a pré-produção. A bíblia do Flow entra como o **adaptador técnico do Omni**: ela diz como transformar a direção já aprovada (cards, decupagens, Character Bibles) em prompts que o Omni executa.

**Continuam valendo sem mudança:** o roteiro e todo o cânone; o que está TRAVADO; as Character Bibles e os 158 IDs de expressão; V70, V71 e os §13–§14 do manual (emoção, ritmo, identidade); a regra UNCUT (N53–N61); a classificação COMMON / ORIGINAL_ONLY / UNCUT_ONLY / ALT_ORIGINAL; o Shot Production Card como a direção aprovada; o padrão técnico do HPS (16:9, 24 fps, 1080p, 48 kHz).

## 2. O que muda na TSBU (resumo)

| Área | Antes (HPS, pipeline H3/ChatGPT) | Agora (FLOW 1.0) | Status |
|---|---|---|---|
| Motor de vídeo | H3 suspenso, LTX em teste; escolha do Pedro | **Google Flow, Omni 1.2 Flash**, text-to-video com personagens e foto de locação anexadas | Decidido por Evelin (bíblia do Flow); registrar |
| Quem escreve os prompts de vídeo | Pedro (adaptadores por motor) | **Claude**, a partir dos cards aprovados | Confirmar (P29) |
| Quem aprova cada take (G2) | Pedro (técnico) e Evelin (criativo) | **Claude**, com a checklist G2; Evelin aprova o corte | Confirmar (P29) |
| Pedro | Motor, workflows, vozes, lip sync, restauração, SFX, cor, master | Conta do Flow, créditos, entrega e master (e o que sobra da pós) | Confirmar (P29) |
| Vozes | Pedro, por conversão; refs aprovadas (V115) | Voz escolhida na personagem do Flow | **Conflito** (P30) |
| Keyframes | Primeiro quadro do image-to-video | Não há primeiro quadro no método; viram referência de intenção e fonte das fotos de locação | **Decidir** (P31) |
| Locações | Pranchas e plates do piloto | **Uma foto por condição de luz**, `LOC##_LUGAR_LUZ`, com o estado da cena | Proposta (§6) |
| Duração | Duração do card = duração gerada (2–12 s) | **Todo take tem 8 s**; o card vira a janela "usar" | Proposta (P32) |
| Texto em tela | Gerado no ChatGPT, sem composição na pós (V152) | Telas e documentos entram na pós, nunca gerados no Flow | Compatível (§8) |
| UNCUT | Plano para o motor do Pedro | Política de conteúdo do Omni não testada | **Testar** (P33) |
| Clima | Luz descrita por cena; sem calendário | Bloco de clima com data, hora, temperatura e céu | **Falta cânone** (P34) |
| Nomes de arquivo | P-18 (`TSBU_..._RAW_V01`) | Mesmo padrão; `REF_` e `LOC` novos | Proposta (P35) |

## 3. Papéis na TSBU (proposta, P29)

| Papel | Quem | Na TSBU |
|---|---|---|
| Direção criativa | Evelin | Roteiro, cânone, keyframes de intenção, aprovação do corte (G3) e do master (G4, com Pedro) |
| Direção técnica | Pedro | Conta do Flow, créditos, download dos takes, voz final se a conversão for mantida (P30), som, cor e master |
| Prompts e continuidade | Claude | Converte cada card em prompt FLOW, aprova o take no G2, extrai os frames REF, mantém o Continuity Log |

**Fluxo prático:** Claude entrega o pacote de prompts da cena → Pedro (ou Evelin) gera no Flow e baixa o take → Claude faz o G2 (folha de contato a cada 0,5 s e `silencedetect` a −35 dB) e aprova ou corrige o prompt no ponto do erro → o frame REF do eixo sai do primeiro take aprovado → G3 com Evelin. **Nenhuma geração paga sem autorização** (créditos da conta do Pedro).

## 4. Personagens no Flow (G1)

Uma personagem do Flow por pessoa, **com o nome do roteiro**. Como a imagem anexada vence o texto (princípio 3), quem tem duas aparências no cânone ganha **duas personagens**: senão, o retrato com franja de Claire vence o "NO bangs" das lembranças.

| Personagem no Flow | Retrato de frente | Corpo inteiro | Voz no Flow | Status |
|---|---|---|---|---|
| CLAIRE | `02_CHARACTERS/CLAIRE_BENNETT/claire-bennett_identity-pack.webp` (recorte de frente) | o look principal do episódio (EP04: `S01E04_LOOK_CLAIRE_V01.png`) | a definir (P30) | a criar |
| CLAIRE 7Y (sete anos atrás, sem franja) | referências V145–V149 | o figurino da lembrança | a mesma de CLAIRE | a criar |
| OLIVIA | `olivia-hayes_identity-pack.webp` | `S01E04_LOOK_OLIVIA_V01.png` | a definir | a criar |
| OLIVIA 7Y (cabelo mais longo) | referências V145–V149 | o figurino da lembrança | a mesma de OLIVIA | a criar |
| MAYA | `maya-reed_biblia-visual.webp` | `S01E04_LOOK_MAYA_V01.png` | a definir | a criar |
| JUNE | `02_CHARACTERS/JUNE_PARK/june-park_identity-pack.webp` | o look do episódio | a definir | a criar |
| ABEL | `abel-ortiz_identity-pack.png` | look da ficha | a definir | a criar |

**Hollis Whitcombe** (N65) aparece só em documentos e numa foto de arquivo (`S01E04_CHR_HOLLIS_V01.png`): fotos antigas entram na pós, então ele **não** vira personagem do Flow enquanto não aparecer em cena.

**Look trocado dentro do episódio.** O corpo inteiro anexado mostra um figurino; a imagem vence o texto. Quando a cena usa outro look (Claire de pijama, L8, no CO e na SC001 do EP04), o risco é o Omni vestir o look da personagem do Flow. Proposta: testar no primeiro take da SC001 se o bloco WARDROBE vence; se não vencer, criar uma variante "CLAIRE (casa)" com o corpo inteiro no L8.

**Info da personagem no Flow** = a trava de identidade abaixo + a assinatura emocional + o registro de voz.

### 4.1 Travas de identidade (bloco FACE AND BODY, sempre inteiro)

Tiradas das Character Bibles (`identity_lock` e `generation_suffix`) e dos erros conhecidos de cada uma. O Omni puxa traços de uma personagem para outra (erro "sardas na Teresa"), por isso cada trava diz também **o que ela não tem**.

**CLAIRE**
> Claire Bennett, 35. Oval face, high cheekbones, strong dark straight eyebrows, expressive eyes, straight slim nose, full lips. Deep warm BROWN eyes (not hazel, not green). Hair dark brown all the way to the ends (never copper or auburn), long soft waves, curtain bangs, worn loose. Fair natural skin, absolutely NO freckles. 1.65 m, slim and athletic. Small gold hoops. A white-dial watch on her LEFT wrist only; nothing on her right wrist. NO rings on any finger. ONE thin gold chain with ONE small dark-red pendant (not with pajamas).

**CLAIRE 7Y**
> The same woman seven years younger, 28: the same face, eyes and eyebrows; hair dark brown, long and wavy, with NO bangs, the forehead clear. [o resto conforme a referência V145–V149 aprovada]

**OLIVIA**
> Olivia Hayes, 33. Soft features, oval face, defined cheekbones, natural dark-blond eyebrows, full soft lips. Green-hazel eyes. Dark-blond wavy hair below the shoulders (never dark brown). Fair natural skin with light freckles, minimal make-up. ONE small beauty mark just below her lower lip on HER LEFT side, no other moles. A small fine-line camera tattoo on her inner LEFT forearm. NO watch. Small gold hoops, thin layered gold necklaces, thin rings allowed. 1.70 m, slim and athletic.

**MAYA**
> Maya Reed. Chin-length, full, curly copper-auburn brown hair, loose, no clip. Green eyes. Fair skin with freckles. Small gold hoops, thin triple gold necklace, a plain gold ring. A white-dial watch with a brown leather strap on her LEFT wrist.

**JUNE**
> June Park. Dark-brown-to-black straight hair with soft layers, collarbone length, loose. Dark brown eyes. Light-medium skin with subtle freckles, strong jawline. Small gold hoops. A white-dial watch with a dark strap on her LEFT wrist. NO olive green anywhere on her.

### 4.2 Assinaturas emocionais (primeira linha do PERFORMANCE)

São as `interpretation_rule` das Character Bibles, já no formato que o Omni lê (ações, não adjetivos):

- **CLAIRE:** "Her control is the armor of someone who still feels. Her eyes betray her first, then her breath, her mouth last. The stronger the emotion, the less she moves. Dry is in her face, never in her voice."
- **OLIVIA:** "Her body tells the truth before her words: her breath changes first, her eyes fill and she does not hide it, her gaze escapes to the window when it hurts. She looks one second too long. Her fingers stop on whatever they hold. She never says a personal line with a neutral face."
- **MAYA:** "In comedy her face stays serious and the joke is in the timing. When it is serious, she stops moving and the joke dies before it reaches her mouth."
- **JUNE:** "She watches from the edge and says the minimum. Her irony lives in her eyes and one corner of her mouth. When the truth lands, her hands stop."

**Escala de intensidade.** A escala FLOW 0–3 casa com a escala de choro da TSBU (§13): 0 neutra; 1 contida (olhos brilhando, sem lágrima); 2 visível, sem lágrima caindo; 3 choro ou explosão. Os limites por episódio continuam os das Character Bibles (ex.: Claire chora nível 2 só na SC006 do EP03; Olivia, lágrima caindo só a partir do EP05; Maya, no máximo 1; June não chora).

**Código EXP.** O formato FLOW é `EXP-XXX-nn`. A TSBU mantém os IDs que já existem (`EXP-C-nn`, `EXP-O-nn`, `EXP-M-nn`, `EXP-J-nn`), porque os cards e o `check-cards` dependem deles. No prompt vai o ID e o rótulo em inglês (`direction` do catálogo).

### 4.3 Idioma e sotaque

Toda a TSBU é em inglês americano. O bloco VOICE leva sempre: "in American English, New York register (NOT British)". As vozes têm registro definido nas Character Bibles (V28 Olivia, P-10 Claire e Maya, V38 June), e o ritmo vale pelo V71: Claire e Olivia ~2 palavras por segundo nas falas pessoais, com 1,5–2 s de pausa entre elas.

## 5. Olhares e eixos

O FLOW pede o lado da lente de cada personagem por cena. Na TSBU, o eixo já está nos cards (`gaze` e `continuity`). Regra de conversão: quem está à **esquerda** do quadro no plano a dois olha **à direita da lente** no close, e vice-versa.

| Cena | Eixo (plano a dois) | Claire olha | A outra olha |
|---|---|---|---|
| EP04 SC001 (cozinha) | Claire à esquerda, Maya à direita | à direita da lente | Maya: à esquerda da lente |
| EP04 CO (o despertar) | só Claire | — | — |
| Demais cenas | definido no pacote de cada cena | | |

## 6. Locações por luz (G1)

Cada locação ganha uma foto **por condição de luz**, já no estado da cena, sem ninguém. Numeração proposta para a série:

| Nº | Locação | Fichas e pranchas existentes |
|---|---|---|
| LOC01 | APTO_CLAIRE (sala, cozinha, entrada) | `03_LOCATIONS/APARTAMENTO_CLAIRE/` |
| LOC02 | APTO_CLAIRE_QUARTO | idem; `S01E03_LOC_QUARTO-CLAIRE_AMANHECER_V01.png` |
| LOC03 | APTO_CLAIRE_ESTUDIO (o escritório da casa) | idem |
| LOC04 | APTO_CLAIRE_7ANOS | `S01_LOC_APTO-7ANOS_PRANCHA_V01.png` |
| LOC05 | ESCRITORIO_CLAIRE (o estúdio de arquitetura) | `03_LOCATIONS/ESCRITORIO_CLAIRE/` |
| LOC06 | FABRICA (salão, escada, nível superior, escritório do capataz) | `03_LOCATIONS/FABRICA_RESTAURACAO/` |
| LOC07 | VAN | `03_LOCATIONS/VAN_PRODUCAO/` |
| LOC08 | CAFE | `03_LOCATIONS/CAFE_MANHATTAN/` |
| LOC09 | QUARTO_OLIVIA | `03_LOCATIONS/QUARTO_OLIVIA/` |
| LOC10 | APTO_ABEL (acima da loja de velas) | pacote do EP04 |

**De onde vêm as fotos.** O FLOW manda fazer no Nano Banana 2.1. Na TSBU, muitas luzes já existem em keyframes aprovados. Proposta: gerar cada `LOC` a partir do keyframe aprovado da cena, **tirando as pessoas** (edição no ChatGPT ou no Nano Banana), e aprovar antes de qualquer vídeo. Assim a luz e a direção de arte aprovadas viram o anexo, que é o que manda (L11).

**EP04, primeiras fotos necessárias**

| Foto | Cena | Fonte proposta |
|---|---|---|
| `LOC01_APTO-CLAIRE_COZINHA_MANHA-FRIA` | SC001 | `TSBU_S01E04_SC001_SH01_KF_V01.png` sem Claire |
| `LOC01_APTO-CLAIRE_COZINHA_CONTRA_MANHA-FRIA` | SC001 (lado de Maya) | `TSBU_S01E04_SC001_SH09_KF_V01.png` sem Maya |
| `LOC01_APTO-CLAIRE_ENTRADA_MANHA-FRIA` | SC001 SH05 | `TSBU_S01E04_SC001_SH05_KF_V01.png` sem Maya |
| `LOC02_APTO-CLAIRE_QUARTO_MANHA-FRIA` | CO (o despertar) | `TSBU_S01E04_CO_SH21_KF_V01.png` sem Claire, ou a prancha do amanhecer |
| `LOC06_FABRICA_ESCRITORIO-CAPATAZ_NOITE-SONHO` | CO (o sonho) | os keyframes aprovados do CO, sem as duas |

## 7. Keyframes aprovados: o que viram (P31)

O método FLOW não usa primeiro quadro: o Omni gera do texto, com a personagem do Flow e a foto de locação ou o frame REF anexados. Os keyframes aprovados (CO à SC009 do EP02 e do EP03, CO e SC001 do EP04) **não são descartados**:

1. **Direção visual aprovada:** cada prompt é escrito para reproduzir o keyframe (enquadramento, posição na tela, luz, figurino, expressão). O G2 compara o take com o keyframe.
2. **Fonte das fotos de locação:** o keyframe sem as pessoas vira a foto `LOC` daquela luz (§6).
3. **Storyboard e animatic:** continuam a referência do ritmo e do corte (G3).
4. **Primeiro quadro, se o Flow aceitar:** se o Flow aceitar uma imagem como quadro inicial com o Omni, o keyframe pode voltar a ser primeiro quadro. **Capacidade não verificada:** testar num plano antes de assumir.

### 7.1 Regra do keyframe de fim (P-27)

O gerador só segura o rosto que vê no primeiro quadro; o que aparece depois, ele deduz. No SH03 do cold open do EP03, Olivia começava de cabeça baixa, ergueu o rosto e virou outra mulher.

- **O rosto vai mudar no plano** (levantar, virar, sair da sombra ou do desfoque): dois keyframes, começo `TSBU_S01E03_SC###_SH##_KF_V##.png` e fim `TSBU_S01E03_SC###_SH##_KF-END_V##.png`, o fim aprovado contra o retrato realista. Gerar com primeiro e último quadro (**a testar no Omni**).
- **O rosto não precisa mudar:** travar no prompt, em PERFORMANCE e em AVOID (ex.: "Her head stays lowered for the whole shot; she never raises her face toward the camera").
- **Personagem do Flow anexada** em todo plano com rosto, junto com o keyframe.
- **Janela "usar"** antes da mudança, quando der.
- **G2:** comparar também o **último quadro** do take com o retrato.

## 8. Duração e corte (P32)

- Todo take é gerado com **exactly 8 seconds**. O `duration_s` do card passa a ser a **janela "usar"**, e o pacote de prompts ganha a coluna "usar" (ex.: `usar 2,0–6,0 s`).
- **Planos mais longos que 8 s** (cenas de amor, N60, até 12 s): divididos em dois takes, A e B, com o corte no gesto. Nenhum take pede "a maior duração possível".
- **Um setup, várias falas.** Quando a mesma personagem fala em planos seguidos do mesmo enquadramento (na SC001: SH10 e SH12 são uma única leitura de Claire, interrompida pelo "No." de Maya), **um take de 8 s cobre os dois planos**, com a fala inteira, e o corte separa as janelas. Isso economiza créditos e mantém a atuação contínua. Proposta a testar na SC001.
- Os planos de reação seguem o V71 e o FLOW: sufixo `R` (ex.: `SH08R`), sem fala, entre as falas e não depois de todas.

## 9. Texto em tela e telas de celular (compatível com V152)

O FLOW proíbe gerar texto no Omni. O V152 manda gerar a tela com o texto exato no ChatGPT, sem composição de texto na pós. **Os dois cabem juntos:** a imagem da tela aprovada no ChatGPT (ex.: `TSBU_S01E04_SC001_SH03_KF_V01.png` e `SH16`) entra **na montagem como insert**, com um leve movimento na pós. Não se compõe texto e não se pede tela ao Omni. Nos planos de vídeo em que o celular aparece, ele fica **com a tela apagada ou virada para baixo**, e o AVOID leva "readable text on the phone screen".

## 10. UNCUT no Omni (P33 → P-24: decisão do Pedro)

**Sugestões para o Pedro (2026-12-10).** São hipóteses a testar, nenhuma é capacidade verificada.
1. **Escrever cada plano no nível mais baixo da escala que ainda conta a cena.** O padrão N60 já se apoia em fragmentos, como mãos, tecido, respiração, nuca, costas e o preto. A maior parte dos planos R1–R2 é romance comum e tende a passar em plataformas de uso geral. Teste primeiro no próprio Flow, do mais leve para o mais forte, e anote onde ele para.
2. **Dividir a cena por plano, não por cena inteira.** Cada plano vai para a plataforma que o aceita: o beijo e as mãos no Flow, e os closes de corpo sem rosto onde passarem. O keyframe aprovado (P-22) garante que tudo corte junto, venha de onde vier.
3. **Modelos abertos rodando na própria GPU** (ComfyUI no RunPod, que o HPS já prevê sob demanda). Neles, a regra de conteúdo é a do estúdio, que já proíbe nudez e ato sexual. Vale testar os candidatos que o HPS listava (o LTX, por exemplo) e outros modelos abertos de image-to-video, sempre partindo do keyframe aprovado.
4. **Verificar a licença comercial** de cada modelo e as regras de publicação de cada plataforma antes da UNCUT ir ao ar (idade mínima, monetização).
5. **Nada de contornar recusa** (prompt disfarçado, conta alternativa): plano recusado muda de plataforma ou sai da UNCUT.

### Texto original da proposta

A política de conteúdo do Google Flow para as cenas de amor (escala R0–R4, closes de corpo sem rosto, roupa íntima opaca, gemidos na UNCUT) **não foi testada**. Regras:
- Nada de contornar recusa: plano recusado no Omni vai para outro motor ou sai da UNCUT, por decisão de Evelin.
- Teste proposto: um plano COMMON do cold open do EP04 (o sonho, R1) antes de qualquer plano UNCUT_ONLY.
- A ORIGINAL nunca depende de um plano UNCUT_ONLY; isso não muda.

## 11. Clima por cena (P34)

O L12 pede data, hora, temperatura, céu e som para cada cena, e a TSBU **não tem calendário canônico**. O cânone só diz: Manhattan; fotografia de azul profundo, âmbar e reflexos da chuva; casacos de lã e cashmere no EP03–EP04. Nada será inventado como cânone. Proposta para aprovação, no próprio formato do bloco:

> **EP04, sábado de manhã (CO e SC001):** "Late October, Manhattan, a Saturday, about 9 a.m., 10 degrees Celsius. A clear, pale, cool sky; the low autumn sun is behind the buildings, so the light through the tall windows is cool, soft and bluish, NOT golden. Indoor air still; the city is a far hum."

As outras cenas do EP04 ganham o bloco no pacote de cada uma, depois que o calendário for aprovado.

## 12. Nomes de arquivo (P35)

O padrão P-18 continua. Acréscimos:

| Tipo | Padrão TSBU | Exemplo |
|---|---|---|
| Take bruto do Flow | `TSBU_S01E04_SC001_SH18_RAW_V01.mp4` | igual ao P-18 |
| Frame de referência | `TSBU_S01E04_SC001_REF_A.png` | o FLOW usa `REF_SC003_A.png`; com o episódio no nome não há colisão entre episódios |
| Foto de locação | `LOC01_APTO-CLAIRE_COZINHA_MANHA-FRIA.png` | como no FLOW |
| Corte de cena | `TSBU_S01E04_SC001_CORTE_V01.mp4` | |
| Teste | `_TESTE` no fim | `TSBU_S01E04_SC001_TESTE_SH18_RAW_V01.mp4` |
| Pacote de prompts | `05_STORYBOARDS/<cena>/TSBU_<cena>_FLOW-PROMPTS_V01.md` | |

## 13. Créditos: estimativa do EP04 já decupado

| Cena | Planos (cards) | 1 tentativa por plano | Com setups combinados (§8) | Com 1 refeita a cada 2 |
|---|---|---|---|---|
| CO "Two Seconds" | 23 (11 na ORIGINAL) | 552 (264 só a ORIGINAL) | — | ~830 |
| SC001 "Saturday Rules" | 21 | 456 (19 takes: SH03 e SH16 são telas, §9) | 432 (18 takes: SH10 + SH12 num take só) | ~650 |

Planos que são insert de tela (SC001 SH03 e SH16) **não geram vídeo** (§9), e o FLOW manda gerar tudo com 8 s (um plano de 4 s custaria 12 créditos, mas sem respiro para o corte). O resto do EP04 entra quando as cenas forem decupadas.

## 14. Ordem de trabalho proposta

1. **Aprovar esta adaptação** e responder P29–P35.
2. **G1 da SC001 do EP04** (cena-teste, como o FLOW manda: regra nova testa numa cena curta): criar CLAIRE e MAYA no Flow; fazer e aprovar as três fotos `LOC01` da cozinha e da entrada.
3. **Pacote de prompts da SC001** (`TSBU_S01E04_SC001_FLOW-PROMPTS_V01.md`), com a coluna "usar". O exemplo resolvido do SH18 já está em `05_STORYBOARDS/S01E04_SC001/TSBU_S01E04_SC001_FLOW-PROMPTS_TESTE_V01.md`.
4. **Gerar primeiro o plano que define cada eixo** (SH01 geral; SH14 o plano a dois), extrair os REF e seguir.
5. O que o teste ensinar vira regra no Continuity Log; depois, o CO do EP04 e as cenas seguintes.
6. EP02 e EP03 (já com pré-produção completa) entram no mesmo fluxo quando Evelin decidir a ordem; os pacotes H3 continuam preservados.

## 15. Ferramenta proposta

Um conversor `tools/flow_prompts.py` que lê os cards JSON e as Character Bibles e monta o esqueleto de cada prompt (cabeçalho, SHOT, WHO, EYELINE, FACE, WARDROBE, SOUND, AVOID fixo). Os blocos criativos (STORY MOMENT, PERFORMANCE com tempos, DELIVERY) continuam escritos à mão, plano a plano, pelo método de oito passos. Só depois da aprovação.
