# S01E04 Cold Open "Two Seconds" — Decupagem cinematográfica

2026-12-03 · Evelin · base aprovada: roteiro V1.1 (N59, N66), pacote de cena (N68), 12 keyframes do ChatGPT (2026-12-02, manifesto), regra UNCUT (N53–N61), cena de amor (N60) · modelo: SC009 do EP03 (V140) · **fechamento a aprovar (G1)**

## A cena

O sonho de Claire na mesma noite da SC009 do EP03, e o despertar no sábado. **Duas timelines (N53):**
- **ORIGINAL:** 11 planos, ~0:35 de imagem (~0:45 com as pausas);
- **UNCUT:** 22 planos, ~1:42 (~2:20 com as pausas).

A única fala: *"Wake up, Claire."*, sussurrada, só na UNCUT.

- **Intenção:** o toque da SC006 do EP03 se repete, **e a mão de Olivia não sai**. No sonho, Claire faz o que nunca faz acordada:
    - vira a mão;
    - olha Olivia sem desviar;
    - puxa Olivia para o beijo.

  O sonho é a resposta que ela não deu. Acordar é perdê-la de novo.
- **A moldura (N53):** o sonho é reconhecível pela luz: **só a mesa de luz existe**, em âmbar, e todo o resto é preto. O corte seco para o **quarto frio** (SH21) fecha a moldura nas duas versões.
- **Versões:**
    - **ORIGINAL:** o âmbar cresce e engole o beijo (SH08, efeito de pós sobre o SH07), e corta para o quarto.
    - **UNCUT:** a cena de amor no padrão N60 (faísca → caminho → cama → preto/branco → depois); termina com Olivia sussurrando "Wake up, Claire." no ouvido dela.
- **Geografia:** a mesa de luz do escritório do capataz (EP03, SC006), sem o escritório; Claire à **esquerda** da mesa, Olivia à **direita**. Depois, o quarto de Claire (o mesmo de sete anos atrás, V150), a tira de negativo no criado-mudo.
- **Luz:**
    - **sonho:** só âmbar de baixo e preto, crescendo até estourar para o branco (UNCUT) ou engolir o quadro (ORIGINAL);
    - **despertar:** manhã fria e clara, sem dourado.
- **Câmera (P-15):** parada; **uma única aproximação lenta, no beijo (SH06)**; leve câmera na mão no SH05 e no SH09.

## Plano a plano

Keyframes em `06_GENERATED_ASSETS/IMAGES/TSBU_<ID>.png` (o SH01 é o da SC006 do EP03). Expressões: `EXP-C` Claire, `EXP-O` Olivia. Os 23 cards JSON (`shots/`, scene_id `S01E04_SC000`: o schema exige SC###, e o cold open usa SC000) trazem as mesmas informações e passam no `check-cards`.

| Plano | Versão | Dur. | Enquadramento · lente | Câmera | Ação | Expressão | Som | Keyframe |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SH01 | COMMON | 3 s | As duas mãos no vidro aceso, de cima · 100 mm macro | Parada | A mão de Olivia sobre a de Claire. Um, dois… e não sai | — | O zumbido da mesa de luz | S01E03_SC006_SH27_KF_V01 |
| SH02 | COMMON | 3 s | Insert: as mãos · 100 mm macro | Parada | A mão de Claire vira por baixo; palma com palma; os dedos se fecham | — | A pele no vidro; **a música entra no "três"** | S01E04_CO_SH02_KF_V01 |
| SH03 | COMMON | 3 s | Claire, close, de baixo, em âmbar · 85 mm | Parada | Levanta os olhos para Olivia e **não desvia** | C-18 | — | S01E04_CO_SH03_KF_V01 |
| SH04 | COMMON | 3 s | Olivia, close, em âmbar · 85 mm | Parada | Espera; a pergunta nos olhos | O-42 | — | S01E04_CO_SH04_KF_V01 |
| SH05 | COMMON | 3 s | As duas, de lado, sobre a quina da mesa · 50 mm | Leve na mão | Claire se levanta e puxa Olivia pelas mãos | C-22, O-16 | A cadeira arrastando | S01E04_CO_SH05_KF_V01 |
| SH06 | COMMON | 4 s | O beijo, perfil, contra o brilho · 85 mm | **Aproximação lenta** (a única) | Devagar, como quem lembra | C-22, O-16 | A respiração das duas | S01E04_CO_SH06_KF_V01 |
| SH07 | COMMON | 3 s | Fragmento: as bocas, os olhos fechados · 100 mm | Parada | — | — | — | S01E04_CO_SH07_KF_V01 |
| SH08 | **ALT_ORIGINAL** | 2 s | = SH07 | Parada | O âmbar cresce e engole o quadro | — | A música sobe | S01E04_CO_SH07_KF_V01 |
| SH09 | UNCUT_ONLY | 6 s | As duas, de lado · 50 mm | Leve na mão | Olivia ergue Claire pela cintura e a senta na borda da mesa de luz; o brilho sobe em volta dela | C-22, O-16 | — | **Pedro** (a gerar) |
| SH10 | UNCUT_ONLY | 4 s | Insert: o pulso esquerdo de Claire · 100 mm macro | Parada | Olivia abre o fecho do relógio e o deixa no vidro: o tempo posto de lado | — | **O fecho do relógio; o metal no vidro** | S01E04_CO_SH10_KF_V01 |
| SH11 | UNCUT_ONLY | 5 s | Olivia, close, de costas para a luz · 85 mm | Parada | Claire tira o grampo do coque; o cabelo loiro-escuro cai | O-16 | O grampo | S01E04_CO_SH11_KF_V01 |
| SH12 | UNCUT_ONLY | 6 s | Plano alto, sobre a mesa · 35 mm | Parada | Olivia deita Claire no vidro aceso; os negativos sob os ombros; o rosto de Claire iluminado de baixo | C-41 | — | **Pedro** (a gerar) |
| SH13 | UNCUT_ONLY | 5 s | Close de corpo · 100 mm | Parada | A blusa vermelha abre botão a botão sobre a combinação de seda preta | — (sem rosto, N60) | A seda | **Pedro** (a gerar) |
| SH14 | UNCUT_ONLY | 5 s | Close de corpo · 100 mm | Parada | A boca de Olivia na base do pescoço de Claire | — (sem rosto) | A respiração de Claire | **Pedro** (a gerar) |
| SH15 | UNCUT_ONLY | 6 s | As duas · 85 mm | Parada | As mãos de Claire tirando a camisa verde-oliva dos ombros de Olivia; o top preto; **a tatuagem contra a seda vermelha** | C-18 | O tecido | **Pedro** (a gerar) |
| SH16 | UNCUT_ONLY | 5 s | Close de corpo · 100 mm macro | Parada | A mão de Olivia sobre a seda preta, na cintura, no quadril | — (sem rosto) | — | **Pedro** (a gerar) |
| SH17 | UNCUT_ONLY | 5 s | Silhueta contra o brilho · 50 mm | Parada | As costas de Claire arqueando sobre o vidro | — | Gemido de Claire (N61) | **Pedro** (a gerar) |
| SH18 | UNCUT_ONLY | 6 s | Claire, close, iluminada de baixo · 85 mm | Parada | Olhos fechados, o âmbar nos lábios entreabertos | C-18 (no limite) | Gemido de Claire | **Pedro** (a gerar) |
| SH19 | UNCUT_ONLY | 6 s | As mãos no vidro, de cima (= SH01) · 100 mm macro | Parada | Entrelaçadas e apertadas no mesmo lugar do toque; agora nenhuma solta. **O brilho estoura para o branco** | — | A música no auge; **corta para o silêncio** no branco | S01E04_CO_SH19_KF_V01 |
| SH20 | UNCUT_ONLY | 10 s | Depois: plano alto, no brilho · 50 mm | Parada | Claire deitada no peito de Olivia, a seda vermelha solta nos ombros; os dedos de Olivia no cabelo dela. Olivia sussurra no ouvido | C-54, O-50 | OLIVIA: *"Wake up, Claire."* (sussurro) | **Pedro** (a gerar) |
| SH21 | COMMON | 4 s | Claire, close, no travesseiro · 85 mm | Parada | **Corte seco.** Os olhos abrem; a franja; a manhã fria | C-52 | **A música para seco**; o silêncio do quarto | S01E04_CO_SH21_KF_V01 |
| SH22 | COMMON | 3 s | Insert: a mão espalmada no lado vazio da cama · 100 mm macro | Parada | Exatamente como no vidro | — | O lençol | S01E04_CO_SH22_KF_V01 |
| SH23 | COMMON | 4 s | O criado-mudo, Claire desfocada atrás · 50 mm | Parada | A tira de negativo; a mão de Claire se fecha no lençol. → TITLE | C-41 | — | S01E04_CO_SH23_KF_V01 |

**Planos médios frontais:** 0.

**Keyframes:**
- **Aprovados:** 12 do ChatGPT (SH02–SH07, SH10, SH11, SH19, SH21–SH23) e o SH01 reaproveitado.
- **Com o Pedro: 9 (SH09, SH12–SH18, SH20)**, todos UNCUT_ONLY:
    - o SH09 foi recusado pelo ChatGPT;
    - o SH12 e o SH20 são da mesma natureza;
    - o SH13–SH18 são os closes de corpo (V147).

## Ritmo e montagem

1. **Tom:** amor devagar (§14). Planos de 3 a 6 s no sonho; o "depois" (SH20) dura 10 s.
2. **A contagem do toque:** SH01 é o "um, dois" da SC006; **a música entra no "três"** (SH02), quando a mão não sai.
3. **As duas timelines são separadas (N53):**
    - a **ORIGINAL** não exporta nenhum plano UNCUT_ONLY e usa o SH08;
    - a **UNCUT** não usa o SH08.
4. **O corte para o quarto é seco** e a música para no corte (SH21), nas duas versões. Na UNCUT, a música já tinha cortado para o silêncio no branco do SH19.
5. **Pausa de 2 s no SH22** (a mão na cama) antes da tira.
6. **Movimentos pedidos nos cards:**
    - **SH06:** a única aproximação lenta;
    - **SH23:** a tira parada e em foco; só a mão de Claire se move, ao fundo.
7. **Transições:** entra do preto (a noite da SC009 do EP03) e sai para o **TITLE**; a SC001 começa na cozinha, na mesma manhã.

## Som

| Camada | O que entra | Onde |
| --- | --- | --- |
| Diálogo | OLIVIA: *"Wake up, Claire."*, sussurrado colado no ouvido | SH20 (UNCUT) |
| Ambiência | No sonho, **só o zumbido da mesa de luz**, sumindo até o silêncio. No quarto, a cidade longe | Sonho / SH21–SH23 |
| Foley | A pele no vidro; a cadeira; **o fecho do relógio e o metal no vidro**; o grampo; a seda; o tecido; o lençol | SH02, SH05, SH10, SH11, SH13, SH15, SH22 |
| Respiração e gemidos (N61) | As duas respirando no beijo; **Claire não se segura** no sonho (o único lugar em que se ouve assim); Olivia baixa | SH06, SH14, SH17, SH18 |
| Música | Entra no SH02, cresce com o âmbar; ORIGINAL: sobe no SH08; UNCUT: auge no SH19 e **corta para o silêncio no branco**; **nas duas, para seco no SH21**. Escolha e licença do Pedro | SH02–SH19/SH08 |

## Referências

| Material | Arquivo |
| --- | --- |
| Pacote de cena (N68) | `05_STORYBOARDS/S01E04_CO/TSBU_S01E04_CO_PACKAGE_V01.md` |
| Keyframes e manifesto com SHA-256 | `06_GENERATED_ASSETS/IMAGES/TSBU_S01E04_CO_SH##_KF_V01.png` · `TSBU_S01E04_CO_KF-MANIFEST_V01.md` |
| 23 cards JSON | `05_STORYBOARDS/S01E04_CO/shots/` |
| Storyboard e animatics | `TSBU_S01E04_CO_STORYBOARD_V01.jpg` · `07_EDITING/TSBU_S01E04_CO_ANIMATIC-ORIGINAL_V01.mp4` (0:35) · `07_EDITING/TSBU_S01E04_CO_ANIMATIC-UNCUT_V01.mp4` (1:42) |
| O toque (o ponto de partida) | `TSBU_S01E03_SC006_SH27_KF_V01.png` e os keyframes da SC006 do EP03 |
| Figurinos | Claire L7 com a combinação de seda preta (V143, `S01E03_FIGURINO-PECAS_V01.png`) · Olivia L1 · Claire **L8** (pijama) ao acordar |
| O quarto e a tira | `S01E03_LOC_QUARTO-CLAIRE_AMANHECER_V01.png` (mais frio) · `TSBU_S01E03_SC007_SH09_KF_V01.png` |
| Corpo e casal | Body e Couple Reference Packs (V141, no Drive) |

**Travas de identidade:**
- **Claire:**
    - cabelo castanho-escuro com franja, nunca acobreado;
    - olhos castanhos;
    - o relógio de **caixa prateada** e pulseira de couro preto no pulso **esquerdo** até o SH10, depois no vidro; ao acordar, no pulso. **No âmbar a caixa parece dourada: ela é prateada (corrigir na cor);**
    - um pingente; **sem anéis**.
- **Olivia:**
    - **uma** pinta abaixo do lábio, do lado esquerdo dela;
    - **um** anel fino dourado na mão direita;
    - **uma** tatuagem de câmera no antebraço interno **esquerdo**;
    - olhos **verde-avelã**: no âmbar ficaram dourados no SH11, corrigir na cor;
    - sem relógio.
- **Despertar:** pijama de seda **preto** com vivo branco (nunca vinho, a cor da blusa do sonho), sem batom, a franja.
- **A tira:** **negativo** de Claire dormindo, base laranja, três quadros quadrados, sem furos. Nunca uma cópia positiva, nunca o beijo.
- **Intimidade (N60):** nenhuma nudez; a combinação de seda preta e o top preto sempre cobrindo; closes de corpo sem rosto só na UNCUT. **O que o motor não fizer vira elipse; não contornar restrições.**

## QC e retorno (G2)

- [ ] O sonho só tem a mesa de luz e o preto
- [ ] Claire olha Olivia sem desviar (SH03); Olivia espera antes de cada passo
- [ ] O relógio: no pulso até o SH10, no vidro depois, no pulso ao acordar; sempre prateado
- [ ] Sem anéis em Claire; um anel, uma pinta e a tatuagem certa em Olivia
- [ ] Nenhuma nudez; a ORIGINAL sem nenhum plano UNCUT_ONLY
- [ ] Ao acordar: pijama preto, franja, sem batom, a mão espalmada como no vidro, a tira negativa no criado-mudo
- [ ] A música para seco no corte para o quarto

**O que volta para a Evelin:**
- os keyframes dos 9 planos do Pedro, para aprovação antes do vídeo;
- os takes candidatos com ID (`TSBU_S01E04_CO_SH##_RAW_V##.mp4`);
- os dois cortes (ORIGINAL e UNCUT) com timecode.

A cena só é dada como final depois da medição (E11).
