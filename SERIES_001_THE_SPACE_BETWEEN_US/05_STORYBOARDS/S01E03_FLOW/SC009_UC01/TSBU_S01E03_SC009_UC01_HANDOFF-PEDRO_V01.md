# TSBU · S01E03 · SC009_UC01 "Eight Minutes" · Entrega para o Pedro (Flow) V01

> **Atualização 2026-12-17 (N77): use `TSBU_S01E03_SC009_UC01_FLOW-PROMPTS_V04.md`.** Mesma cena, em linguagem neutra e fotográfica para os filtros do Flow. O gemido entra só na pós (N61). Se o Flow recusar mesmo assim, o plano é seu (P-24).

> **Atualização 2026-12-17 (N76):** gerar SEMPRE no modo **frames para vídeo**, com o keyframe no campo do **frame inicial** (nunca como ingrediente) e duração **8 s**. Conferir o primeiro frame de cada take: se não for idêntico ao keyframe, ou se vier com menos de 8 s, **descartar na hora**. Nos planos fechados de mãos e corpo, anexar só o keyframe, sem foto de locação.
> **Use os prompts `TSBU_S01E03_SC009_UC01_FLOW-PROMPTS_V03.md`** (N76: G03, G05, G16–G20, G22, G28 e G29 reescritos; o resto igual à V02).

> **Proposta, até a aprovação das durações.** A cena tem **dois cortes** (N72): **UNCUT** (33 planos, ~3:40) e **ORIGINAL** (13 planos, ~1:15, com o SH30 no lugar do SH10 ao SH29).
> É a última cena do EP03: entra no fim da SC009 e termina no **CUT TO BLACK. END OF EPISODE 03**. Base: o roteiro das cenas extras (N62), a decupagem (V02), a cor das lembranças (V144), Claire aos 28 realista (V174), Olivia aos 26 realista (V188), as regras UNCUT N53–N61, N72, N74.


> **Atualização 2026-12-16 (N75): use os prompts `TSBU_S01E03_SC009_UC01_FLOW-PROMPTS_V02.md`.** Os beijos ficaram longos e com paixão (os lábios juntos de 4 a 5 s ou mais, sem bitoca). No G2, recusar take em que o beijo dure menos que o escrito no prompt.
## A cena em uma linha
É a lembrança de Claire: a última noite, sete anos atrás. Olivia escreve *"I'll be home in 8 minutes"*, chega em 11, encharcada. As duas fazem amor. Olivia não dorme. De manhã, o lado dela da cama está vazio e morno, e Claire sorri, achando que ela foi fotografar a luz. No presente, Claire fecha os olhos.

## Moldura (N53)
- **Entra:** pelo olhar de Claire, hoje, no ateliê, para o corredor escuro (SH01). Corte seco para a sala, sete anos atrás (SH02): **a música para** e entra a chuva.
- **Sai:** pela manhã (SH32), corte para Claire hoje, no mesmo quadro do SH01 (SH33–SH34): ela fecha os olhos **do mesmo jeito que naquela manhã**. **A música volta** e segue pelo preto e pelos créditos.

## Gerações (37) e cortes
O arquivo `shots.json` tem tudo: cada geração com seu keyframe, classe e janelas "usar", e as duas ordens de montagem (`uncut` e `original`). Os prompts estão em `TSBU_S01E03_SC009_UC01_FLOW-PROMPTS_V01.md`, um por geração.

| Bloco | Planos | Classe | Notas |
|---|---|---|---|
| A · a chegada | SH01–SH09 (G01–G11) | COMMON | As quatro falas na porta, rápidas na troca e lentas na pausa (1,5 s antes de *"Our floor"*) |
| B · o corredor e a cama | SH10–SH21 (G12–G23) | UNCUT_ONLY | Termina em **fade para o preto** (SH21) |
| C · a lingerie e a janela | SH22–SH28 (G24–G30) | UNCUT_ONLY | Termina em **fade para o preto** (SH28) |
| D · o depois e a manhã | SH29 (G31–G33) UNCUT_ONLY · SH30 (G34) **ALT_ORIGINAL** · SH31 (G35) UNCUT_ONLY · SH32–SH34 (G36–G37) COMMON | — | SH33 e SH34 saem **da mesma geração** que o SH01 (G37) |

**ORIGINAL:** SH01–SH09 → **SH30** (a jaqueta molhada no chão, a elipse) → SH32–SH34. A ORIGINAL **não exporta** nada UNCUT_ONLY.

**SH29** (16 s em três gerações, intercaladas): 2S (3 s) → Olivia *"Claire..."* (2 s) → Claire *"Mm?"* (1,5 s) → Olivia, os lábios se abrem, *"...Nothing. Sleep."* (4,5 s) → Claire sorri, já dormindo (3 s) → Olivia **não fecha os olhos** (1,5 s).

## O que ficou decidido hoje e muda o que você vê
- **SH22 é close**, dos ombros para cima: o plano médio foi recusado pela ferramenta (decisão de Evelin, 2026-12-16).
- **A renda fica como o gerador fizer** (N74): não forrar na pós.
- **Claire já está sem o sutiã a partir do SH26**, e **Olivia sem o top a partir do SH27** (decisões de Evelin). Continua **sem nudez**: só costas, ombros e closes sem rosto.
- **SH27**: o beijo é no pescoço de Claire, por cima do ombro, e não na alça.

## O que é seu no movimento (o keyframe não mostra)
| Plano | O que fazer no Flow |
|---|---|
| SH05 | A chave gira e a porta abre; **sem água escorrendo na porta** |
| SH09A | Claire **ergue o queixo** para o beijo |
| SH10 | Manter as **sobrancelhas grossas e o cabelo escuro** de Claire (o keyframe saiu fino) |
| SH11 | Claire leva Olivia até **encostar no batente** |
| SH12 | A **sombra da chuva** escorrendo no edredom |
| SH24 | A **sombra da chuva** escorrendo na pele de Claire; a câmera **acompanha** devagar; Olivia continua desfocada |
| SH25 | Aquecer o rosto de Claire com o abajur (a janela predomina no keyframe) |
| SH28 | A **cabeça tomba até o vidro**, o embaçado cresce; nada de vapor no ar; fade para o preto |
| SH14, SH03 | Luz quente de abajur (os keyframes saíram neutros) |

## Planos que podem ser recusados no Flow
Os UNCUT_ONLY de corpo (SH14–SH18, SH26, SH27) e a lingerie (SH22, SH24). **Pela P-24, recusa não se contorna:** se o Flow recusar, use a sua plataforma da UNCUT (N72) a partir do mesmo keyframe. Confirme com a Evelin, no G2, qual plataforma usou em cada plano.

## Referências para anexar
- **Claire hoje:** o retrato realista atual e o SH05 V05 da SC009 (casaco, blusa vinho, relógio no pulso esquerdo).
- **Claire aos 28:** `claire_REALISTA_28-anos_V01.png` (V174).
- **Olivia aos 26:** `olivia_REALISTA_26-anos_V01.png` (V188) e `olivia_REALISTA_retrato_V01.jpg`.
- **Locações:** `S01_LOC_APTO-7ANOS_SALA/ENTRADA/HALL/CORREDOR_V01.png`; `S01E03_LOC_QUARTO-CLAIRE_NOITE_V01.png` e `_AMANHECER_V01.png`; o ateliê de hoje pelo SH01 V04 da SC009.
- **Keyframes:** `TSBU_S01E03_SC009_UC01_<plano>_KF_V01.png`, um por geração, como primeiro quadro.

## Ordem de geração sugerida
1. **Bloco A** (COMMON), porque serve aos dois cortes. Comece pelas falas (G07, G08), que pedem lip sync.
2. **SH32, SH30 e G37** (SH33–SH34): fecham a ORIGINAL inteira.
3. **Bloco D** (SH29, as três gerações), pelo diálogo sussurrado.
4. **Blocos B e C**: primeiro os planos com rosto (SH10, SH11, SH13, SH19, SH22–SH25, SH28), depois os closes de corpo.

## Checklist do G2
- [ ] **Claire aos 28:** sem franja, sobrancelhas grossas, olhos castanho-escuros (nunca mel), batom vinho, sem sardas, sem relógio, colar ou anel.
- [ ] **Claire hoje:** franja cortina, o colar com a gota vermelha, o relógio prateado **só no pulso esquerdo**.
- [ ] **Olivia aos 26:** cabelo longo e solto (encharcado na chegada), **uma** pinta abaixo do lábio, do lado esquerdo dela; a tatuagem da câmera no antebraço esquerdo; sem anel, sem relógio, sem piercing.
- [ ] **SH03:** a tela **congelada**, letra por letra, 9:42 nos dois lugares.
- [ ] Nos closes de corpo, **nenhum rosto**; nas cenas a dois, **um rosto só** legível.
- [ ] **Sem nudez e sem atos sexuais** (N53–N61); consentimento visível (SH14: ela espera).
- [ ] **A lembrança** com cor quente e grão (V144); **o presente**, não.
- [ ] **SH34:** os olhos brilham, **nada cai**.

## Som
| Camada | O quê | Onde |
|---|---|---|
| Diálogo | As quatro falas da porta; *"...Hi."* quase sem voz; os sussurros do SH29 a 30 cm | SH07, SH23, SH29 |
| Ambiência | **Hoje:** a chuva abafada, o computador. **A noite:** chuva forte no vidro. **A manhã:** a cidade acordando | SH01, SH33 · SH02–SH29 · SH31–SH32 |
| Foley | A vibração; a chave; a bolsa no chão; a jaqueta molhada; a camiseta; a seda e os botões; o lençol; os pés na madeira | SH03, SH05, SH08, SH10, SH13–SH14, SH17, SH24 |
| Respiração e voz (N61) | Gemidos baixos, no tom de cada uma, **só na UNCUT** | SH15, SH19, SH27 |
| Música | **Para** no SH02. **Volta** no SH33 e segue pelo preto e pelos créditos. Escolha e licença do Pedro | SH02, SH33–SH34 |

## Créditos (estimativa)
37 gerações de 8 s. Na ORIGINAL, só 15 gerações (G01–G11, G34, G36, G37). Com regenerações, conte o dobro nos planos de fala e de mão.

## O que volta para a Evelin
- os takes candidatos com ID (`TSBU_S01E03_SC009_UC01_<plano>_RAW_V##.mp4`);
- a plataforma usada em cada plano UNCUT_ONLY;
- as observações de identidade e continuidade;
- os dois cortes da cena, UNCUT e ORIGINAL, com timecode.
