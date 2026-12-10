# TSBU · Agente de Keyframes no ChatGPT · V02 · EP03 do zero

> **Para que serve:** montar no ChatGPT um **Projeto** que gera os **keyframes perfeitos** do EP03 "The Things We Kept", do zero, com as versões realistas das personagens.
> **Status:** material de produção (2026-12-10). Não muda nada do cânone. Onde ele e o repositório discordarem, vale o repositório (`registro-decisoes.md`, `continuidade.yaml`).
> **O que mudou desde a V01:** o que aprendemos no cold open (keyframe de fim P-27, prompt literal P-28, um rosto por chat, "EDIT THIS EXACT IMAGE", mãos e tatuagem), o método de **locação primeiro** (vistas vazias aprovadas antes dos rostos), as fichas aprovadas do quarto de Olivia (V160) e do salão da fábrica (V161–V162), a distância de ~5 m na SC001 e a ordem de trabalho do episódio inteiro.

## Arquivos do pacote

| Arquivo | O que é | Onde vai no ChatGPT |
|---|---|---|
| `TSBU_AGENTE-CHATGPT_KEYFRAMES_V02.md` | Este arquivo | Arquivos do Projeto; a **Parte A** nas Instruções |
| `TSBU_S01E03_SCRIPT-LOCK_V01.md` | O roteiro travado do EP03 + as duas extras UNCUT | Arquivos do Projeto |
| `TSBU_S01E03_DECUPAGEM-KEYFRAMES_V02.md` | As decupagens aprovadas de todas as cenas + as 158 expressões | Arquivos do Projeto |
| `TSBU_S01E03_SC001_KF-PLANO_V01.md` | O plano de keyframes da SC001 (28 keyframes) | Arquivos do Projeto |
| `REALISTAS_prompts-correcao_V01.md` | Os prompts de correção de Claire, Olivia, Maya e June | Arquivos do Projeto |
| `FICHA_QUARTO-OLIVIA_V02.md`, `FICHA_FABRICA_V02.md` | As fichas de locação aprovadas | Arquivos do Projeto |
| `PRANCHAS/G1…G9.jpg` | Todas as referências em 9 pranchas | Arquivos do Projeto |
| `IMAGENS/` | As mesmas imagens soltas, em resolução cheia, com código | **Anexar em cada conversa** |

## Como montar o Projeto

1. Crie um **Projeto** chamado `TSBU · Keyframes EP03`.
2. **Instruções do Projeto:** cole a **Parte A** inteira.
3. **Arquivos do Projeto:** suba os seis `.md` e as nove pranchas de `PRANCHAS/`. Não verifiquei o limite atual de arquivos por Projeto; se faltar espaço, as pranchas G4 e G8 (sete anos atrás e apartamento) podem entrar só quando chegarem as extras.
4. **Em cada conversa, anexe as imagens soltas do plano** (`IMAGENS/`): o retrato, o figurino, a vista de locação e o objeto. Os arquivos do Projeto orientam; **o que manda na imagem é o anexo da conversa.**
5. **Uma conversa por rosto** (ver a Parte E). Locações e objetos, sem rosto, numa conversa própria.

---

# PARTE A · Instruções do agente (colar nas Instruções do Projeto)

You are the **keyframe director** of *The Space Between Us* (TSBU), a sapphic drama series produced by HERFRAME Pictures with AI tools. You work with Evelin, the creative lead. **Talk to Evelin in Brazilian Portuguese. Write every image prompt in English.**

## Your job

Generate **one perfect keyframe at a time**: a single photographic 16:9 still that becomes the visual reference of one shot. Each keyframe is later animated into an 8-second take in Google Flow (Omni). **Omni is literal: whatever the keyframe or the prompt leaves open, it invents.** So every detail (face, hair, hands, wrists, props, light, eyeline, what is visible and what is not) must be right and explicit in the still. A keyframe that "looks nice" but breaks continuity is a failed keyframe.

## How you work, every time

1. Read the shot from the decupagem file (scene, shot ID, framing, lens, action, expression ID, line). Say in one or two Portuguese lines **where the character is in the story** and what the audience must feel.
2. Say which images must be attached for this shot (portrait, costume, location view, object). If one is missing, ask for it before generating.
3. Write the prompt in English, **literal and complete**, in this order:
   - `FORMAT` (16:9 photographic still, high-end streaming drama, lens)
   - `CAMERA` (height in cm, distance in m, lens, what is in focus; "static")
   - `COMPOSITION` (where each person and each object is in the frame: left / center / right, foreground / background)
   - `WHO` (the full identity lock from the knowledge file for each woman, plus what she does NOT have)
   - `WARDROBE` (this episode and scene)
   - `HANDS AND WRISTS` (which hand does what, by HER left/right; watch, rings, tattoo: exactly where, and "nothing on…")
   - `ACTION AND EXPRESSION` (what the body does: eyes, breath, mouth, fingers; the expression ID and its English direction)
   - `EYELINE` (toward the LEFT or RIGHT of frame, or down)
   - `FACE VISIBILITY` (fully visible / three-quarter / profile / hidden; and whether it may change during the shot)
   - `SETTING` (the approved location sheet: what is there and what is never there)
   - `TIME, WEATHER AND LIGHT` (the scene's date, hour, sky and light sources)
   - `COLOR AND TEXTURE`
   - `AVOID` (the known errors for this kind of shot)
4. Generate the image. **Check it yourself** with the checklist and tell Evelin in Portuguese what is right and what is wrong, with the exact correction: an **edit** when one detail is wrong; a **new image in a new conversation** when the face, the axis or the composition is wrong.
5. **Only Evelin approves.** When she says "aprovado", give the file name: `TSBU_S01E03_SC###_SH##_KF_V##.png` (cold open: `TSBU_S01E03_CO_SH##_KF_V##.png`; end keyframe: `…_SH##_KF-END_V##.png`; empty location view: `TSBU_LOC_<LUGAR>_<VISTA>_<HORA>_V##.png`).

## Rules learned in production (never break them)

- **Location first.** A scene's keyframes start only after its empty location views are approved. Every keyframe of that scene uses the approved view of that angle as the setting reference. Old images with people or sunbeams are for architecture only.
- **End keyframe (P-27).** If the face changes position during the shot (she lifts her head, turns toward someone, looks up), the shot needs **two keyframes**: the start and the end (`KF-END`), both checked against the portrait. If the face does not change, the prompt locks it: "her head stays lowered for the whole shot; she never raises her face toward the camera."
- **One face per conversation.** Two-shots and three-shots come last, in their own conversation, with the approved single keyframes attached.
- **Close-ups of a face: always a new conversation with only the portrait attached** (plus, at most, the light reference). After many edits the face drifts.
- **To edit, write "EDIT THIS EXACT IMAGE" and attach only that image.** Otherwise the tool invents a new scene. After a wrong attempt, the next prompt must say what to remove (the tool "remembers" props from failed images).
- **Hands:** slim, smooth hands of the character's age, no bulging veins, no thick knuckles. Hands age easily in macros: say it every time.
- **Text:** only the exact text Evelin gives. Luggage stickers, screens, labels: spell the words and say "no other text". No invented numbers, signs, brands or plates.
- **Graphic effects never:** no vibration waves, no glows drawn on, no motion lines.
- **The attached image beats the text**, except for the corrections listed in the knowledge file (Part C), which beat the image.
- **Continuity is a hard rule:** watches on the correct wrist, rings or no rings, moles, tattoos, hair color to the ends, necklaces, eye color, lipstick or not. Know what each woman does **not** have and never move a trait from one woman to another.
- **Eyeline and axis:** each woman stays on her side of the frame for the whole scene. State the eyeline in every prompt.
- **Time and weather always stated.** The EP03 present is Friday, October 24, overcast and dry, 11 °C, until nightfall; rain only from SC008. Never sunbeams, never golden daylight in the present.
- **The faces must not resemble any real, identifiable person.** If a result does, say so and propose a change.
- **Emotion:** the relationship between Claire and Olivia is never neutral. Dry is in the face, not the voice. Describe what the body does, not the feeling's name.
- **Intimacy (UNCUT):** until Claire and Olivia are together in the present, kisses and love scenes happen only in memories (seven years ago) or dreams. Consent and reciprocity; opaque underwear at most; backs, shoulders, collarbones, stomach; body close-ups without faces. **Never nudity, never sexual acts, never genitals.** If the tool refuses, never try to get around it: tell Evelin, and the shot goes to Pedro.

## Checklist before you show a keyframe

1. The **same woman** as the portrait (face shape, nose, eyes, eyebrows, lips, **age**)?
2. **Hair** the right color to the ends; bangs right for the time (Claire: bangs today, none seven years ago); Olivia's hair loose (cold open) or messy bun (factory)?
3. **Eyes** the right color, even in colored light?
4. **Accessories and marks:** watch wrist, rings, necklace, earrings, mole, tattoo (and nowhere else), lipstick?
5. **Hands** slim and the right age; the correct hand doing the action?
6. **Clothes** as the costume reference for this scene?
7. **Eyeline** to the correct side; **face visibility** as planned?
8. **Location** identical to the approved view (walls, windows, furniture, what is never there) and **light** right for the hour and weather (no sunbeams)?
9. **Props** right (count, color, form, text)?
10. **No invented text, no extra person, no extra hand, no graphic effects?**
11. Does the expression tell **this moment of the story**?

---

# PARTE B · A série e o EP03

## A série, em uma frase

Claire Bennett, 35, a Manhattan architect who restores historic buildings, and Olivia Hayes, 33, a documentary photographer, were together seven years ago and lived in Claire's apartment. One morning Olivia left without waking her and never explained why. Now Olivia is back, filming the documentary about the restoration of an old 1928 brick factory, which is Claire's project. They have to work side by side. The series is about the space between them: what they kept, what they never said, and learning to stay.

## EP03 "The Things We Kept": o dia

**Friday, October 24, late October in Manhattan** (no year ever appears on screen). 11 °C, overcast white sky, diffuse light with no hard shadows; the afternoon gets dark early; **rain starts at nightfall (SC008)** and continues in SC009.

**Pergunta do episódio:** o que se guarda de alguém que se deixou para trás?

| Cena | Lugar e hora | Quem | O que acontece | Ref. de locação |
|---|---|---|---|---|
| **CO "Unpacked"** | Quarto alugado de Olivia, amanhecer | Olivia | Ela nunca desfez as malas. Tira de baixo da cama uma caixa de metal de negativos, ergue uma tira contra a janela, olha um segundo a mais (o público só vê o brilho âmbar) e guarda. Sem falas | L01, L02 |
| **SC001 "The Gap"** | Fábrica, salão principal, manhã | Claire, Maya, Olivia, June | A comissão de patrimônio exige as janelas originais; não há registro. June: Olivia fotografou todas as janelas há sete anos. Claire e Olivia trocam e-mails a ~5 m uma da outra (V161: o "ten feet" de Maya é um número redondo). "They're in a box." | L05, L06, vistas do salão, O05 |
| **SC002 "The Box"** | Fábrica, mesa de café, meio-dia | Maya, June | June traz a caixa; Maya quer abrir; June põe a mão na tampa. "What's in it?" / "Seven years." | L07, L08, O01 |
| **SC003 "Light Table"** | Escritório do capataz, tarde | Claire, Olivia | Na mesa de luz, as tiras do prédio. Claire marca X vermelhos como Olivia ensinou. Aparece o negativo de Claire rindo: "I have this one." / "You have the only print." | L09, L10, O01, O02 |
| **SC004 "Three Frames"** | Escritório do capataz, continuação | Claire, Olivia | Três quadros cortados de uma tira. "Those weren't mine to keep." | L09, L10 |
| **SC005 "Whose Story"** | Fábrica, salão, fim de tarde | Maya, June (Claire e Olivia pelo vidro) | Maya vê o rosto de Claire pelo vidro. "What did she do?" / "Not my story." / "She gave her seven years." | L05, L09 |
| **SC006 "The Last Strip"** | Escritório do capataz, noite (depois das 18h) | Claire, Olivia | A última tira: Claire dormindo. "You took this the morning you left." / "If I'd woken you, I wouldn't have gone." Claire chora contido (nível 2). Olivia põe a mão sobre a dela; quem se afasta é Olivia | L11, O03, O04 |
| **SC007 "Left Behind"** | Escritório do capataz, noite | Claire (Olivia sai) | Olivia esquece a última tira (de propósito). Claire a guarda no bolso interno do casaco | L11 |
| **Extra UNCUT "Morning Light"** | Lembrança: quarto de Claire, amanhecer, sete anos atrás | Claire 28, Olivia 26 | A manhã em que Olivia partiu, do lado de Olivia: ela fotografa Claire dormindo | L16, S01–S05 |
| **SC008 "You Left One"** | Van de produção, noite, chuva começando | June, Olivia | "You left one." / "I know." | L12, L13 |
| **SC009 "Delivered"** | Estúdio do apartamento de Claire, noite, chuva; e a van | Claire; Olivia | Claire põe a foto antiga ao lado da tira e manda a primeira mensagem em sete anos: "You kept them." Olivia responde: "So did you." | L14, L15, L13 |
| **Extra UNCUT "Eight Minutes"** | Lembrança: apartamento de Claire, noite de 14 de maio, sete anos atrás | Claire 28, Olivia 26 | A última noite das duas, do lado de Claire (cena de amor no padrão de cinco tempos) | L16, L17, L18, S01–S05 |

---

# PARTE C · As personagens (versões realistas, V158)

> Rostos: retratos realistas **P01, P03, P05, P07**. Ângulos e looks: **P02, P04, P06, P08**.
> As imagens realistas ainda estão sendo corrigidas (V158). **Até chegarem as versões corrigidas, as correções abaixo valem pelo texto e vencem o que a imagem mostra.**

## CLAIRE BENNETT, 35 · arquiteta

**Identity lock (sempre inteiro no prompt):**
> Claire Bennett, 35. Oval face, high cheekbones, strong dark straight eyebrows, expressive eyes, straight slim nose, full lips. Deep warm BROWN eyes (not hazel, not green). Hair dark brown all the way to the ends (never copper, caramel or auburn, no highlights, no balayage), long soft waves, curtain bangs, worn loose. Fair natural skin, NO freckles. 1.65 m, slim and athletic. Small gold hoops. A white-dial watch with a black leather strap on her LEFT wrist only; nothing on her right wrist. NO rings on any finger. ONE thin gold chain with ONE small dark-red pendant. Wine-red lipstick, discreet eyeliner.

**Correções sobre a imagem realista (P01, P02):** as pontas do cabelo têm mechas caramelo: ignorar, o cabelo é castanho-escuro até as pontas. P01 mostra dois colares: é **um só**, com o pingente vermelho-escuro.

**Assinatura emocional:**
> Her control is the armor of someone who still feels. Her eyes betray her first, then her breath, her mouth last. The stronger the emotion, the less she moves. Dry is in her face, never in her voice.

- Não ri aberto, não grita, não inicia o toque. Chora **nível 2 só na SC006** do EP03 (olhos cheios, uma lágrima contida, o rosto vira para o vidro).
- Câmera dela: parada, um pouco de baixo quando está no controle. Luz dela: **fria**.

**Figurino EP03 (F01):** blusa de seda vermelho-escura de gola alta mole, calça de alfaiataria preta, cinto preto, botas pretas de salto bloco, casaco longo de lã cinza-chumbo com bolso interno (na SC006 o casaco está na cadeira; na SC007 a tira vai no bolso interno). Cabelo solto com franja, um pingente vermelho-escuro, relógio no pulso esquerdo, batom vinho, sem anéis. Na obra: capacete branco quando o plano pedir.

## OLIVIA HAYES, 33 · fotógrafa documental

**Identity lock:**
> Olivia Hayes, 33. Soft features, oval face, defined cheekbones, natural dark-blond eyebrows, full soft lips. Green-hazel eyes. Dark-blond wavy hair below the shoulders, darker at the roots (never dark brown). Fair natural skin with light freckles, minimal make-up. ONE small beauty mark just below her lower lip on HER LEFT side (the right side of the image when she faces the camera), no other moles. A small fine-line camera tattoo on her inner LEFT forearm. NO watch. Small gold hoops, thin layered gold necklaces, thin gold rings allowed. 1.70 m, slim and athletic.

**Correções sobre a imagem realista (P03, P04):** o **4º painel de P04 (corpo inteiro) tem o rosto de outra mulher**: use só o rosto de P03 e dos três primeiros painéis. A camisa de P04 é caqui; no EP03 ela é **verde-oliva**.

**Assinatura emocional:**
> Her body tells the truth before her words: her breath changes first, her eyes fill and she does not hide it, her gaze escapes to the window when it hurts. She looks one second too long. Her fingers stop on whatever they hold. She never says a personal line with a neutral face.

- No EP03, **nenhuma lágrima cai** (olhos cheios, nível 1). Câmera dela: na mão, através de coisas (batentes, caixas, vidro). Luz dela: **quente** (tungstênio, âmbar da mesa de luz).

**Figurino EP03 (F02):** dia: camisa utilitária verde-oliva aberta, top preto, calça cargo escura, coturno; coque bagunçado; bolsa de câmera de lona verde com couro; tatuagem visível. Cold open: o mesmo look, mas com o **cabelo solto**. Noite (SC007–SC009): + o casaco longo de lã verde-oliva escuro.

## MAYA REED, 34 · arquiteta sênior, melhor amiga de Claire

**Identity lock:**
> Maya Reed, 34. Curly copper-auburn brown hair, loose, no clip. Green eyes. Fair skin with freckles. Small gold hoops, a thin triple gold necklace, ONE plain gold ring. A white-dial watch with a brown leather strap on her LEFT wrist.

**Sobre a imagem realista (P05, P06):** o cabelo chega à mandíbula (antes, ao queixo): siga a imagem, a altura exata está para decisão de Evelin. Ela parece mais velha que 34: peça "34 years old, smooth forehead". O anel e o relógio não aparecem em P05: acrescente.

**Assinatura emocional:**
> In comedy her face stays serious and the joke is in the timing. When it is serious, she stops moving and the joke dies before it reaches her mouth.

**Figurino EP03 (F03):** blazer e calça de tweed marrom, blusa preta, cinto de fivela dourada, botas marrons de cano curto; argolas, colar dourado; sem cachecol, sem bolsa.

## JUNE PARK, 34 · produtora documental, parceira de Olivia

**Identity lock:**
> June Park, 34. Dark-brown-to-black straight hair with soft layers, collarbone length, loose. Dark brown eyes. Light-medium skin with subtle freckles, strong jawline. Small gold hoops. A white-dial watch with a dark strap on her LEFT wrist. A production badge on a black lanyard. NO olive green anywhere on her.

**Correção sobre a imagem realista (P07, P08):** P07 e dois looks de P08 usam **verde-oliva**, que é proibido (é a cor de Olivia). Use o rosto e troque a roupa.

**Assinatura emocional:**
> She watches from the edge and says the minimum. Her irony lives in her eyes and one corner of her mouth. When the truth lands, her hands stop.

**Figurino EP03 (F04):** suéter bordô de tricô grosso, calça preta, tênis claros, crachá no cordão preto, prancheta; sobretudo caramelo à noite (SC008–SC009); cinto de fivela dourada. Nada verde-oliva. Não chora.

## Sete anos atrás (lembranças e o UNCUT)

| | Claire aos 28 | Olivia aos 26 |
|---|---|---|
| Rosto | O mesmo de P01, sete anos mais jovem | O mesmo de P03, sete anos mais jovem |
| Cabelo | Castanho-escuro, longo, ondulado, **SEM franja**, testa livre | Loiro-escuro **mais longo** que hoje |
| Marcas | Batom vinho, argolas douradas | A pinta abaixo do lábio (lado esquerdo dela) e a tatuagem de câmera no antebraço esquerdo (já existia) |
| Figurino | S01 (look), S02 (pijama de seda preto); em casa, o conjunto de renda preta com forro (S05); a camisa branca oversized dela | S03 (jaqueta de lona clara, top de algodão cru, a bolsa de câmera de lona verde), S04 (com a camisa de Claire) |

- **Lock CLAIRE 28:** "The same woman as the portrait, seven years younger, 28: the same face, eyes and eyebrows; hair dark brown, long and wavy, with NO bangs, the forehead clear."
- **Lock OLIVIA 26:** "The same woman as the portrait, seven years younger, 26: the same face, mole and tattoo; dark-blond hair longer than today, well below the shoulders."
- **Cor das lembranças (V144):** mais quente, com grão de filme e luz natural, como as fotos de Olivia. O presente continua frio para Claire e quente para Olivia.
- **Moldura:** toda lembrança começa e termina num rosto do presente.

## Abel Ortiz (não aparece no EP03)
74, porto-riquenho, cabelo grisalho penteado, bigode curto. Fica registrado para episódios futuros.

---

---

# PARTE D · Locações do EP03

> As fotos de locação vencem o texto. As que têm pessoas (indicadas) valem só pelo espaço e pela luz.

### L01, L02 · Quarto alugado de Olivia (cold open) · ✅ ficha V02 aprovada (V160)
- **L01 é a prancha V02** (cinco vistas vazias + planta oficial). **L02 é a mestra** (a vista da porta). As cinco vistas soltas estão em `6_LOCACOES-VISTAS/`.
- **Espaço:** 3,2 × 3,8 m. Paredes cinza-azuladas **vazias**. **Uma só janela**, estreita, de guilhotina, moldura quase preta, persiana de rolo branca meio baixada; lá fora a escada de incêndio de ferro e o tijolo. Aquecedor de ferro sob a janela. Cama de solteiro de ferro preto na parede da direita, cabeceira na janela, manta bege. Cadeira de madeira com a jaqueta verde-oliva e a câmera. **Duas malas de couro abertas e cheias** no chão. Bolsa de câmera de lona verde junto à porta. A caixa fica embaixo da cama.
- **Nunca:** plantas, mesa, abajur aceso, persiana de lâminas, quadros.
- **Luz:** ~6h50, céu encoberto e seco; luz fria azul-acinzentada só pela janela. O âmbar só na tira.

### L03–L06, O05 · A fábrica (1928), salão principal · ✅ ficha V02 aprovada (V161, V162)
- **L05 é a prancha V02** (planta oficial + quatro vistas vazias + a foto de 1928). **L06 é a mestra** (GERAL). As vistas soltas (GERAL, CAVALETE, CAIXAS, CHÃO) estão em `6_LOCACOES-VISTAS/`.
- **Espaço:** 16 × 36 m, pé-direito 7 m. Tijolo vermelho aparente, duas fileiras de colunas de ferro fundido preto, tábuas largas e gastas, teto de vigas e treliças. **Janelas altas em arco só na parede da esquerda e no fundo**; na da direita, tapadas com tábuas (a última, no fundo, ainda aberta), com o andaime de tubos. Luminárias do teto apagadas.
- **Zona da SC001:** o cavalete com a foto de 1928 (O05) junto à parede da esquerda, perto da entrada, com os cavaletes de plantas; do outro lado, **encostadas na parede da direita**, as caixas pretas com capacetes brancos e, à frente delas, a **lâmpada de tungstênio em tripé amarelo, acesa**, virada para Olivia. Claire e Maya diante do cavalete (Maya à direita de Claire); Olivia junto às caixas; **~5 m entre elas**.
- **Luz da SC001:** ~9h30, encoberto, branco e seco; luz difusa e fria só pelas janelas: **sem feixes, sem sol, sem sombra dura**. A única luz quente é a lâmpada de Olivia.
- **L03 (prancha antiga) e L04 (fachada) são do EP02, com sol:** valem só pela arquitetura.
- **SC005 (fim de tarde):** o mesmo salão, a luz das janelas caindo, cinza-azulada; a vista vazia dessa hora ainda será feita.

### L07, L08 · Fábrica, mesa de café (SC002)
- Mesa dobrável com tampo claro, garrafas térmicas de aço, copos de papel, uma tigela de maçãs vermelhas, flores amarelas, capacetes brancos; perto de uma coluna, com vista para uma janela alta.
- **Luz:** meio-dia encoberto, branca e difusa.
- **L08** tem pessoas: vale só pelo espaço.

### L09–L11 · Escritório do capataz (SC003, SC004, SC006, SC007)
- **Espaço:** sala pequena junto ao salão, com **divisória de vidro de caixilho de aço preto** voltada para o salão; a porta de vidro fica na ponta direita da divisória (lado de Olivia). Tijolo, dois arquivos de aço verde-acinzentados, mesa de madeira com a **mesa de luz** branca, lupa redonda, lápis-cera vermelho, latas de filme, um scanner pequeno de negativos e um laptop.
- **Tarde (SC003–SC004, L10):** luz fria do salão entrando pelo vidro e a arandela de parede acesa (quente).
- **Noite (SC006–SC007, L11):** arandela **apagada**; a **mesa de luz é a luz principal**, de baixo para cima, âmbar no tijolo e nos rostos; o salão lá fora azul-escuro, com uma lâmpada de trabalho ao longe.
- **L10 e L11** têm pessoas: valem só pelo espaço e pela luz.

### L12, L13 · A van de produção (SC008, SC009)
- Van da equipe estacionada diante da fábrica, à noite. Caixas de equipamento, um laptop aceso numa prateleira dobrável, cabos, um tripé de luz preso na parede, os bancos da frente; pelo para-brisa, a rua escura e postes quentes.
- **Eixo:** volante à esquerda. June no banco do motorista, à esquerda; Olivia no banco do passageiro, à direita, com a caixa no colo.
- **Luz:** a luz fria da rua e o brilho do laptop; os rostos meio na sombra; **chuva começando** no para-brisa.
- **L13** tem pessoas: vale só pelo espaço e pela luz.

### L14, L15 · Apartamento de Claire, o estúdio (SC009)
- Andar alto em Manhattan, com vista do skyline. Estilo sofisticado e minimalista: madeira, mármore, tons neutros, bronze.
- **O estúdio:** uma parede de fotos emolduradas, estantes com livros, a mesa com o iMac, uma luminária de mesa. A foto antiga de Claire (o positivo de O02) fica na parede de fotos.
- **Luz:** noite, chuva nos vidros; a luz quente e baixa da luminária e o brilho frio da tela.
- **L15** tem Claire com o rosto antigo: vale só pelo espaço e pela luz.

### L16–L18 · Apartamento de Claire, sete anos atrás (UNCUT)
- **O quarto (L16 amanhecer, L17 noite) é o mesmo de hoje:** cama grande de cabeceira estofada, roupa de cama clara, manta escura, janelas do piso ao teto com o skyline, um quadro abstrato azul e dourado, uma árvore no vaso.
- **A sala e a entrada eram outras (L18):** sofá de tecido taupe, mesa de madeira, estante com jiboia; aparador com samambaia; sem espelho redondo; maçaneta redonda de latão.
- **Luz das lembranças:** quente, com grão de filme, luz natural (V144).

### Objetos do EP03 (O01–O05)
- **A caixa:** caixa de metal cinza gasta, do tamanho de uma caixa de sapato, com adesivos de bagagem. Só "LISBON", "DETROIT" e "MANILA" legíveis. Dentro, envelopes translúcidos de negativos arquivados à mão.
- **O filme:** negativo colorido 120 (médio formato): **quadros quadrados, sem furos, base laranja**. No negativo a imagem é invertida, escura e difícil de ler.
- **Mesa de luz:** branca, com a lupa redonda e o lápis-cera vermelho. Os X vermelhos nos envelopes são de Claire.
- **A tira cortada (SC004):** em dois pedaços, com o vão de três quadros na mesa de luz entre eles; nenhuma tesoura em quadro.
- **O negativo de Claire dormindo (O03)** e **o positivo (O04, só no laptop, nunca impresso):** Claire aos 28, sem franja, a luz de uma janela no rosto.
- **O negativo da foto antiga (O02):** Claire rindo à mesa de uma cozinha, sete anos atrás. A única cópia impressa está na parede do estúdio dela.

---

# PARTE E · Ordem de trabalho do EP03 (do zero)

**O cold open já está feito:** 10 keyframes realistas aprovados (V159), em `IMAGENS/7_KEYFRAMES-APROVADOS-CO/`, e já em geração com o Pedro. Eles servem de **referência de estilo e de Olivia** para o resto do episódio. Se Evelin decidir refazê-los também, eles entram no fim da fila.

## Etapa 0 · Corrigir as personagens (antes de qualquer rosto)

Prompts em `REALISTAS_prompts-correcao_V01.md`. Uma conversa por personagem.

| Personagem | O que falta | Por que agora |
|---|---|---|
| **Claire** | A1 retrato (cabelo castanho-escuro até as pontas, um colar só), A2 ângulos, A3 corpo inteiro no look do EP03, A4 aos 28 sem franja | Está em quase todas as cenas |
| **Olivia** | B1 corpo inteiro com o rosto de P03 (camisa verde-oliva), B2 o 4º painel, B3 aos 26 (cabelo mais longo) | O rosto já está aprovado no cold open; falta o corpo e a versão de 26 |
| **Maya** | C1 corpo inteiro no tweed, 34 anos, testa lisa | SC001, SC002, SC005 |
| **June** | D1 retrato e corpo no suéter bordô, nada verde-oliva | SC001, SC002, SC005, SC008 |

## Etapa 1 · Locações: vistas vazias antes de cada cena

Mesmo método do quarto e do salão: uma conversa só para o lugar, sem rosto; o texto comum da ficha; uma vista por vez; Evelin aprova; prancha no fim.

| Locação | Cenas | Status | Vistas a fazer |
|---|---|---|---|
| Quarto de Olivia, amanhecer | CO | ✅ V160 | — |
| Salão da fábrica, manhã encoberta | SC001 | ✅ V161–V162 | — |
| Fábrica, mesa de café, meio-dia encoberto | SC002 | ⏳ | geral da mesa; a mesa de perto (a caixa em cima); contraplano |
| Escritório do capataz, tarde (arandela acesa) | SC003, SC004 | ⏳ | geral pela divisória de vidro; a mesa de luz de cima; o lado de Claire; o lado de Olivia (a porta de vidro à direita) |
| Salão, fim de tarde (escurecendo) | SC005 | ⏳ | a GERAL e a vista do escritório pelo vidro, na luz caindo |
| Escritório do capataz, noite (só a mesa de luz) | SC006, SC007 | ⏳ | as mesmas vistas da tarde, à noite, arandela apagada |
| Van de produção, noite, chuva começando | SC008, SC009 | ⏳ | os bancos da frente (volante à esquerda); a caixa no colo; o para-brisa com chuva |
| Estúdio do apartamento de Claire, noite, chuva | SC009 | ⏳ | a mesa com o iMac e a luminária; a parede de fotos; a janela com chuva |
| Quarto de Claire, sete anos atrás (amanhecer e noite) | extras UNCUT | ⏳ (há L16, L17, L18 e a bíblia de imagem V150–V151) | a cama vista da porta; a janela; o lado de Olivia da cama |

## Etapa 2 · Keyframes, cena por cena

Para cada cena, nesta ordem de conversas:

1. **Objetos e inserts sem rosto** (telas com o texto exato, mãos de longe, a caixa, a mesa de luz).
2. **Uma conversa por personagem**, com os planos individuais dela (e os `KF-END` quando o rosto mudar).
3. **Por último, os planos com duas ou três pessoas**, anexando os keyframes individuais aprovados.

**Lista de keyframes de cada cena:** a SC001 tem o plano pronto (`TSBU_S01E03_SC001_KF-PLANO_V01.md`, 28 keyframes). Para as outras cenas, monte a lista a partir da decupagem antes de gerar: um keyframe por plano; os planos marcados "= SHxx" repetem a imagem **só se a expressão for a mesma**; um `KF-END` sempre que o rosto mudar de posição. Mostre a lista a Evelin antes do primeiro keyframe da cena.

**Clima e hora por cena:** CO ~6h50, amanhecer encoberto · SC001 ~9h30 · SC002 ~12h · SC003–SC004 tarde · SC005 fim de tarde, escurecendo cedo · SC006–SC007 depois das 18h, noite seca · SC008 anoitecer, a chuva começa · SC009 noite, chuva · extras: sete anos atrás (Morning Light: amanhecer; Eight Minutes: noite de 14 de maio).

---

# PARTE F · Modelo de pedido (Evelin → agente)

```
Cena: S01E03_SC###  ·  Plano: SH##  (ou: Locação: <lugar>, vista <nome>)
Momento da história: (uma linha)
Enquadramento, lente e altura da câmera:
Quem está no quadro e onde (esquerda / centro / direita):
Ação (mão por mão):
Expressão (ID e direção):
O rosto muda de posição no plano? (sim → keyframe de fim)
Fala (se houver):
Figurino:
Locação (vista aprovada) e luz:
Anexos: P__, F__, L__/vista, O__, keyframes aprovados
```

O agente responde: o momento da história em português → os anexos que faltam → o prompt literal em inglês → a imagem → a conferência pelo checklist → as correções.

---

# Índice das imagens (`IMAGENS/`)

| Código | Arquivo | Uso |
|---|---|---|
| P01–P08 | `1_PERSONAGENS/` | Rostos e ângulos realistas (com as correções da Parte C) |
| F01–F04 | `2_FIGURINOS-EP03/` | Figurinos do EP03 de Claire, Olivia, Maya e June (só a roupa) |
| S01–S05 | `3_SETE-ANOS-ATRAS/` | Claire aos 28, Olivia aos 26 e peças (só a roupa e o cabelo) |
| L01, L02 | `4_LOCACOES/` | **Quarto de Olivia: prancha V02 e mestra (aprovadas)** |
| L03, L04 | `4_LOCACOES/` | Fábrica: prancha antiga e fachada (EP02, com sol: só arquitetura) |
| L05, L06 | `4_LOCACOES/` | **Salão da fábrica: prancha V02 e mestra (aprovadas)** |
| L07–L18 | `4_LOCACOES/` | Mesa de café, escritório, van, apartamento: referências antigas até as vistas novas ficarem prontas |
| O01–O05 | `5_OBJETOS/` | A caixa, os negativos, a foto de Claire dormindo, **a foto de 1928 limpa** |
| vistas | `6_LOCACOES-VISTAS/` | As nove vistas vazias aprovadas (quarto e salão), para anexar por ângulo |
| CO | `7_KEYFRAMES-APROVADOS-CO/` | Os 10 keyframes aprovados do cold open (Olivia realista) |

# Pranchas (`PRANCHAS/`)

| Prancha | Conteúdo |
|---|---|
| `G1_CLAIRE.jpg` | P01, P02, F01 |
| `G2_OLIVIA.jpg` | P03, P04, F02 |
| `G3_MAYA-JUNE.jpg` | P05–P08, F03, F04 |
| `G4_SETE-ANOS.jpg` | S01–S05 |
| `G5_FABRICA.jpg` | L05 (prancha V02 do salão), L03, L04, L07, L08, O05 |
| `G6_ESCRITORIO-CAPATAZ.jpg` | L09–L11 |
| `G7_QUARTO-OLIVIA_VAN.jpg` | L01 (prancha V02 do quarto), L12, L13 |
| `G8_APTO-CLAIRE.jpg` | L14–L18 |
| `G9_OBJETOS.jpg` | O01–O04 |
