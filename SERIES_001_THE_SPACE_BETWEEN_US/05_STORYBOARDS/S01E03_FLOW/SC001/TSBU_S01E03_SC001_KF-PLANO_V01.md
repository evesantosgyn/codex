# TSBU · S01E03 · SC001 "The Gap" · Plano de keyframes no Flow V01

> **Proposta, não é decisão.** Base: decupagem cinematográfica aprovada (V129, `05_STORYBOARDS/S01E03_CO-SC001_DECUPAGEM-CINEMATOGRAFICA_V01.md`) e roteiro travado. **Nada muda nos planos nem nas falas.** Muda só a imagem: rostos realistas (V158), keyframes perfeitos (P-22) e o clima da sexta (N70).

## 1. A cena em uma linha

Fábrica, salão principal, sexta, 24 de outubro, **cerca de 9h30**, céu encoberto e seco, 11 °C. Claire e Olivia trocam e-mails a ~5 m uma da outra (V161: o "ten feet" é a piada de Maya); Maya assiste; June solta "seven years ago" e segue andando. Comédia com uma ferida embaixo.

## 2. Antes dos rostos: o que precisa estar pronto

| # | O que | Por quê | Status |
|---|---|---|---|
| 0a | **LOC02_FABRICA-SALAO_MANHA-ENCOBERTA**: o salão vazio, na luz do EP03 | L05 é do EP02, com sol e feixes de luz; o EP03 é encoberto | **Começar agora** |
| 0b | **Claire A1** (retrato: cabelo escuro até as pontas, um colar) e **A3** (corpo inteiro L7) | 14 dos 34 planos são de Claire | Prompts em `02_CHARACTERS/REALISTAS_prompts-correcao_V01.md` |
| 0c | **Maya C1** (corpo inteiro, L1 tweed) | Maya aparece em 8 planos | Prompt abaixo |
| 0d | **June D1** (retrato e corpo, L5 bordô, nada verde-oliva) | June em 2 planos | Prompt abaixo |
| 0e | Olivia | Já está pronta (CO). Na fábrica: **coque bagunçado**, não solto | — |

## 3. Os keyframes (28)

A regra (P-22): planos que repetem o enquadramento usam o mesmo keyframe, **a não ser que a expressão mude**. Quando muda, é outro keyframe (sufixo B).

| Keyframe | Planos | O que é | Expressão | Chat |
|---|---|---|---|---|
| SH01 | SH01 | Geral do salão, 24 mm: Claire e Maya pequenas à esquerda, Olivia à direita na luz quente | — | Fábrica |
| SH02 | SH02 | As botas pretas de Claire na madeira, até o cavalete | — | Fábrica |
| SH03 | SH03 | Claire (tablet) e Maya diante da foto de 1928, 35 mm | C-01, M-01 | Duas |
| SH04 | SH04 | = SH03, Maya seca: "Then document them." | M-05 | Duas |
| SH05 | SH05, SH08, SH24 | Claire, um pouco de baixo, luz fria, 50 mm; indica a foto | C-07 | Claire |
| SH06 | SH06, SH15, SH18, SH21, SH25 | = SH05, Claire de olhos no tablet, digitando | C-02 | Claire |
| SH07 | SH07, SH14, SH33 | Maya, cintura para cima, 50 mm | M-10 | Maya |
| SH09 | SH09 | June desfocada em primeiro plano com dois cafés; Claire e Maya nítidas | C-01, M-03 | Três |
| SH10 | SH10 | Close extremo dos olhos de Claire | C-23 | Claire |
| SH11 | SH11 | As mãos de Olivia param no cabo, macro | — | Olivia |
| SH12 | SH12 | Olivia entre as caixas, primeiro plano tapando, 85 mm, olhos baixos | O-24 | Olivia |
| SH12-END | SH12 | **Keyframe de fim (P-27):** Olivia já ergueu os olhos | O-24 | Olivia |
| SH12B | SH12B | Claire, plano próximo, atingida, olha para a direita e baixa os olhos | C-23 | Claire |
| SH13 | SH13, SH34 | Por cima do ombro de Claire: Olivia pequena lá longe | C-09 | Duas |
| SH16 | SH16 | Tablet: o e-mail formal; o dedo em Send | — | Fábrica |
| SH17 | SH17, SH19, SH29 | Olivia com o celular, 85 mm, lendo, olhos baixos | O-11 | Olivia |
| SH17-END | SH17 | **Keyframe de fim (P-27):** Olivia ergue os olhos para Claire, à esquerda | O-11 | Olivia |
| SH20 | SH20 | Tablet: "Which windows?" | — | Fábrica |
| SH22 | SH22 | Tablet: "All of them." / "Then yes." | — | Fábrica |
| SH23 | SH23 | Geral de lado: Claire à esquerda, Olivia à direita, Maya no meio | M-08 | Três |
| SH26 | SH26 | O polegar de Olivia parado sobre a tela, macro | — | Olivia |
| SH27 | SH27 | = SH17, o olhar baixa, os olhos brilham | O-29 | Olivia |
| SH28 | SH28 | June na borda, de perfil, 85 mm | J-01 | June |
| SH30 | SH30 | Tablet: "When?" / "They're in a box. I'll bring it this afternoon." | — | Fábrica |
| SH31 | SH31 | = SH12B, a armadura racha | C-24 | Claire |
| SH32 | SH32 | Os dedos de Claire no relógio do pulso esquerdo, macro | — | Claire |
| SH34B | SH34 | = SH13, Claire ergue os olhos para Olivia | C-15 | Duas |

**Rosto que muda (P-27):** o SH12 e o SH17 levam keyframe de começo e de fim. Nos outros planos o rosto não muda de posição, e o prompt trava isso (ex.: no SH03, Maya lê por cima do ombro de Claire e não ergue o rosto).

Para a geração no Flow, quem fala no plano é quem importa: os planos de fala usam o keyframe do enquadramento, e a fala entra pelo prompt.

## 4. Ordem dos chats (um rosto por chat)

1. **Fábrica, sem rostos:** LOC02, SH02, SH16, SH20, SH22, SH30. **Começa agora**, enquanto os pacotes de Claire, Maya e June são corrigidos.
2. **Claire** (depois do A1 aprovado): SH05, SH06, SH10, SH12B, SH31, SH32.
3. **Olivia:** SH11, SH12, SH17, SH26, SH27.
4. **Maya** (depois do C1): SH07.
5. **June** (depois do D1): SH28.
6. **Duas e três pessoas** (por último, com os keyframes individuais aprovados anexados): SH01, SH03, SH04, SH09, SH13, SH23, SH34B.

## 5. Prompts do primeiro chat (fábrica, sem rostos)

Anexe **L05** (o salão), **L06** (a luz) e **O05** (a foto de 1928).

**LOC02, o salão vazio na manhã encoberta**
```
New image based on the attached factory hall (same architecture): a wide shot, 24mm, of the main hall of an 1928 brick factory under restoration, completely EMPTY of people. Exposed brick, black cast-iron columns, worn wooden floor, rows of tall arched windows, scaffolding along the east wall (right), black equipment cases and an unlit tungsten work lamp on a stand at the right, white hard hats on a case; at the left, near a tall window, a wooden easel holding the large black-and-white print of the attached 1928 photograph. Light: Friday morning, a flat white OVERCAST sky; soft, diffuse, cold-white light through the windows, NO sunbeams, NO shafts of light, NO golden tones, no shadows on the floor. Photorealistic, 35mm film look, fine grain.
```

**SH02, as botas de Claire**
```
Same hall, same overcast light. Static low shot, 50mm, at floor level: a woman's black leather block-heel ankle boots and the hems of black tailored trousers walking across the worn wooden floorboards toward the wooden easel (its legs at the right of frame). Only the boots and lower legs in frame. No faces.
```

**SH16, o e-mail no tablet**
```
Static insert, 50mm: a woman's hand (slim, NO rings, a white-dial watch with a black leather strap on her LEFT wrist, the cuff of a dark-red silk blouse) holding a black tablet; on the screen, a clean, modern email compose window, exactly this text and nothing else:
To: Olivia Hayes
Subject: Archival photographs
The landmarks commission requires documentation of the original window frames. Please advise.
— C. Bennett
Her index finger is about to touch the blue "Send" button. Soft cold overcast light from a tall window. The factory hall out of focus behind.
```

**SH20, SH22, SH30, as respostas** (edite o SH16 aprovado, uma de cada vez)
```
EDIT THIS EXACT IMAGE. Keep the hand, the tablet, the light and the background exactly the same. Change only the screen: an email conversation view with Olivia Hayes; the newest reply at the bottom reads exactly: "Which windows?". No other new text.
```
- **SH22:** troque o fim por: as duas últimas mensagens, na ordem, *"All of them."* (enviada por Claire) e *"Then yes."* (recebida de Olivia).
- **SH30:** troque o fim por: *"When?"* (enviada) e *"They're in a box. I'll bring it this afternoon."* (recebida).

Ao conferir: o texto **exato**, o relógio no pulso **esquerdo**, nenhum anel, a manga vermelho-escura.

## 6. Prompts dos pacotes de Maya e June

**C1, Maya de corpo inteiro (L1)**: anexe `maya_REALISTA_retrato_V01.jpg` e `S01E03_LOOK_MAYA_V01.png`.
```
Full-body photograph of the same woman as the attached portrait: EXACTLY the same face, green eyes, freckles, wavy copper-brown hair at jaw length. 34 years old. Standing, facing the camera, relaxed, against a plain grey studio wall, soft neutral studio light, photorealistic, real skin texture. Wardrobe (from the attached costume image): a brown tweed blazer and matching tweed trousers, a black blouse, a belt with a gold buckle, short brown leather ankle boots. Accessories: small gold hoops, a thin gold necklace, a white-dial watch with a brown leather strap on her LEFT wrist, ONE plain thin gold ring. No scarf, no bag. Full figure from head to boots, vertical image.
```

**D1, June: retrato e corpo inteiro (L5), sem verde-oliva**: anexe `june_REALISTA_retrato_V01.jpg` e `S01E03_LOOK_JUNE_V01.png`.
```
Full-body photograph of the same woman as the attached portrait: EXACTLY the same face and hair. 34 years old. Standing, facing the camera, against a plain grey studio wall, soft neutral studio light, photorealistic, real skin texture. Wardrobe: a chunky burgundy knit sweater, black trousers, light sneakers, a belt with a gold buckle, an ID badge on a black lanyard, a clipboard in one hand. A white-dial watch with a dark strap on her LEFT wrist. NOTHING olive or khaki green anywhere. Full figure from head to toe, vertical image.
```
