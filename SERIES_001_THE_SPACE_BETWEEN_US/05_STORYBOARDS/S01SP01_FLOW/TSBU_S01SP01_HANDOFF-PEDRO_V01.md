# TSBU · S01SP01 "Another Time" (Especial de Natal) · Handoff para o Pedro · V01

**Pacote para aprovação (Evelin).** É o especial de Natal inteiro: cold open + 4 cenas. **Lançamento: 25 de dezembro.** Depois de aprovado, fica salvo no Drive, na pasta do pacote (`1UHtheW4Z6cnPtNMGVa02XqUrdGqz7Nhd`), com as subpastas `KEYFRAMES/` e `PERSONAGENS/`.

> Proposta, não é decisão até o G2. Os keyframes estão no manifesto `05_STORYBOARDS/S01SP01/TSBU_S01SP01_KF-MANIFEST_V01.md`: **40 novos**, todos aprovados. A decupagem é `05_STORYBOARDS/S01SP01/TSBU_S01SP01_DECUPAGEM-CINEMATOGRAFICA_V01.md` (N96, N97). **Uma versão só (N87).**

## O que está no pacote

| Arquivo | Para quê |
|---|---|
| `TSBU_S01SP01_DECUPAGEM-CINEMATOGRAFICA_V01.md` | A decupagem aprovada: a intenção, plano a plano, a luz, o som e as travas |
| `TSBU_S01SP01_FLOW-PROMPTS_V01.md` | **64 gerações (G01–G64)**, um prompt literal por geração, com o que anexar e o trecho a usar |
| `shots.json` | As gerações, os anexos, as durações e as falas |
| `TSBU_S01SP01_STORYBOARD-FLOW_V01.jpg` | O storyboard |
| `TSBU_S01SP01_ANIMATIC_V01.mp4` | O especial com os keyframes (**285 s**) |
| `TSBU_S01SP01_KF-MANIFEST_V01.md` | Os keyframes, com SHA, origem e desvios aceitos |
| `TSBU_S01SP01_KEYFRAMES-REALISTAS_V01.md` | Os prompts das imagens |
| `KEYFRAMES/` e `PERSONAGENS/` | Os 40 keyframes e as 6 referências de personagem |

## Os cinco blocos

| Bloco | Tempo | Gerações | Imagem |
|---|---|---|---|
| **Cold open** "The Last Christmas" | Lembrança, véspera de Natal, sete anos atrás | G01–G04 | 17 s |
| **SC001** "Another Time" | Domingo, 26 de outubro, dia encoberto, apto de Claire | G05–G21 | 62 s |
| **SC002** "The Box" (sem fala) | Domingo, dia | G22–G29 | 32 s |
| **SC003** "The Last Christmas" | Lembrança | G30–G50 | 115 s |
| **SC004** "What We Kept" | Domingo, noite, garoa: o quarto de Olivia e a janela de Claire | G51–G64 | 60 s |

## Como gerar (N76, N77)

1. Sempre em **frames para vídeo**, com o keyframe no **frame inicial**, **8 s**.
2. Nos planos com rosto, anexar também a referência de **cada personagem do quadro**. Cada geração diz quais:
    - **Claire hoje (34):** `claire_REALISTA_retrato_V02.png`
    - **Claire aos 28 (lembrança):** `claire_REALISTA_28-anos_V01.png`
    - **Olivia aos 26 (lembrança):** `olivia_REALISTA_26-anos_V01.png`
    - **Olivia hoje (L1, noite):** `olivia_REALISTA_corpo-L1_V01.png`
    - **Maya:** `maya_REALISTA_corpo-sabado_V01.png`
    - **June:** `june_REALISTA_retrato_V02.png`
3. **Nunca misturar as idades:** na lembrança só as referências de 28 e 26; no presente só as de hoje.
4. **Só o keyframe** nos inserts (a bola, a caixa, a casinha, o cartão, o celular, o parapeito) e nos planos de costas (SC001-SH17, SC002-SH01, SC004-SH13).
5. **Uma personagem falando por geração.** No CO-SH03 só Olivia fala, **fora de quadro**; Claire só ri.
6. **Os beijos (N83, N97):** o **SH11** e o **SH12** da SC003 têm **take A + take B** (16 s cada). O take A sai do keyframe; o take B usa **Estender** a partir do take A aprovado, com o prompt do take B (G41 e G43). O **SH12B** (o depois do beijo) é um take só, de 8 s.
7. **Os planos reaproveitados** usam o keyframe de outro plano, mas o prompt muda. Os principais:
    - **CO-SH01 = SC003-SH01**; **CO-SH04 e SC003-SH18 = CO-SH02**: a mão sai e a bola gira sozinha;
    - **SC003-SH09 = CO-SH03**: agora Claire fala *"You put us in a bauble."*;
    - **SC002-SH08 = SC002-SH05**: a luz dentro do vidro esquenta (o *match cut* para a lembrança);
    - **SC001:** o SH02 serve a cinco falas de Claire, o SH06 a quatro de Maya, o SH03 ao SH15;
    - **SC004:** o SH02 serve a quatro falas de June e o SH03 a duas de Olivia.
8. Se o primeiro frame não for igual ao keyframe, ou o take tiver menos de 8 s, descartar.

## As falas

| Plano | Quem | Fala |
|---|---|---|
| CO-SH03 | OLIVIA (off) | *"Now you can't get rid of me."* |
| SC001-SH01 | MAYA | *"Your grandmother's fur. You said top shelf."* |
| SC001-SH02 | CLAIRE | *"I did."* |
| SC001-SH03 | MAYA | *"Friday is a costume party, Claire. I'm going as old money."* |
| SC001-SH04 | CLAIRE | *"Left side."* |
| SC001-SH06 | MAYA | *"I thought you hated holidays."* |
| SC001-SH07 | CLAIRE | *"I do."* |
| SC001-SH08 | MAYA | *"Then whose are these?"* |
| SC001-SH09 | CLAIRE | *"From another time."* |
| SC001-SH10 | MAYA | *"You don't do Christmas."* |
| SC001-SH11 | CLAIRE | *"I don't do Christmas anymore."* |
| SC001-SH12 | MAYA | *"Well, another time is about to get a—"* (para no meio) |
| SC001-SH15 | MAYA | *"Left side. Got it."* |
| SC001-SH16 | MAYA (de costas) | *"You can't hate a thing that much and keep it on the top shelf."* |
| SC003-SH04 | OLIVIA | *"Is this our building?"* |
| SC003-SH05 | CLAIRE | *"It's our window. Fourth from the left."* |
| SC003-SH06 | OLIVIA | *"You made me a house."* |
| SC003-SH07 | CLAIRE | *"I made you a place to come back to."* |
| SC003-SH09 | CLAIRE | *"You put us in a bauble."* |
| SC003-SH10 | OLIVIA | *"So you'd have to look at us every year."* |
| SC003-SH16 | CLAIRE (meio dormindo) | *"Promise me next year."* |
| SC003-SH17 | OLIVIA (olhando a árvore) | *"Next year."* |
| SC004-SH02 | JUNE | *"You haven't eaten since yesterday."* |
| SC004-SH03 | OLIVIA | *"I ate."* |
| SC004-SH04 | JUNE | *"Coffee is not a food group."* |
| SC004-SH05 | JUNE | *"You still carry it."* |
| SC004-SH06 | OLIVIA | *"It's just a thing."* |
| SC004-SH07 | JUNE | *"Seven years is not just a thing."* |
| SC004-SH08 | JUNE | *"Text her. Or don't. But eat."* |

- **Claire hoje** fala baixo e seco; **Claire aos 28** é aberta, ri de verdade.
- **Maya** tem humor seco; no SH14 **a piada morre** e ela fica séria até sair.
- **O "Next year." de Olivia** é a meia-verdade do especial: ela olha a árvore, **não Claire**.
- **June** é amiga, ponto. Prática e carinhosa.

## Luz e cor

| Tempo | Luz | Cor |
|---|---|---|
| **Lembrança** (CO, SC003) | Só as luzes da árvore e a cidade pela janela com **neve**; o resto da sala no escuro | **quente (V144)** |
| **Domingo, dia** (SC001, SC002) | Céu **encoberto**, luz difusa, **sem sol, sem feixes**; os pendentes apagados | fria, contida |
| **Domingo, noite, Claire** (SC004-SH11, SH13) | Nenhuma lâmpada; a cidade pela janela com **garoa**; a luz do celular | azul |
| **Domingo, noite, Olivia** (SC004) | Nenhuma lâmpada; o poste laranja-pálido e a **garoa** no vidro | fria |

A câmera fica **parada** em todos os planos.

## Música (domínio público, só na montagem)

- **Nenhuma música no Flow.** Todos os prompts pedem "No music".
- **"Silent Night"** (piano quente com sinos leves): **só a SC003**, do SH01 ao SH18.
- **"In the Bleak Midwinter"** (piano nu): do **SC004-SH09** até o preto.
- **O cold open, a SC001 e a SC002 ficam sem música.**
- Usar gravação ou arranjo **próprio** (a melodia é de domínio público; uma gravação de terceiros não é).

## Notas de edição

- **CO-SH04:** corte **seco** para o preto e o título do especial.
- **SC002-SH08 → SC003-SH01:** *match cut* da bola (a luz esquenta → a mesma bola na árvore).
- **SC001-SH12:** a fala de Maya **corta no meio da palavra**.
- **SC002-SH06 e SC004-SH13:** o celular mostra só **"Olivia"** e **"1 new message"**, sem a prévia. Ninguém toca no celular.
- **SC004-SH10:** a casinha **não acende**. Descartar o take em que ela acender.
- **SC004-SH14:** o plano de 8 s fica até o fim; **corte para o preto** com a música.
- **Nada legível:** o jornal, o negativo, o cartão (só "— H."), a tela do celular (só "Olivia · 1 new message").

## Continuidade e desvios aceitos

- **Claire hoje:** franja, suéter aveia, moletom cinza, **descalça**, argolas, o pingente vermelho, **o relógio só no pulso esquerdo**, sem anéis.
- **Claire aos 28:** **sem franja**, suéter creme, meias de lã, argolas, **sem relógio**, sem maquiagem.
- **Olivia aos 26:** cabelo loiro-escuro mais comprido e solto, sardas, a pinta, suéter verde-musgo, descalça.
- **Olivia hoje:** o coque, a pinta, blusa preta, a calça cargo; **a jaqueta verde-oliva no encosto da cadeira**, nunca nela.
- **Maya:** o casaco caramelo **sempre fechado**, o anel dourado liso.
- **June:** o casaco caramelo aberto, o moletom, sem crachá.
- **Os lados:** na lembrança, **Claire à esquerda, Olivia à direita** (no sofá, do SH13 em diante, os lados trocam: corte de tempo, aceito). No quarto, **Olivia à esquerda, June à direita**. Nas janelas da noite, **Claire olha para a esquerda e Olivia para a direita** (espelho).
- **Desvios aceitos:**
    - **SC001-SH01:** frutas amarelas na fruteira;
    - **SC001-SH02:** o batom de Claire mais forte que o "bem leve";
    - **SC001-SH05:** o festão dourado;
    - **SC002-SH03:** Claire atrás da ilha (no SH02, na frente);
    - **SC002-SH05:** o fio vermelho solto até a palma;
    - **SC003-SH13:** a troca de lado no sofá;
    - **SC003-SH14:** a luminária do aparador acesa;
    - **SC004:** a cama baixa (V224), não de ferro; o SH08 um pouco mais claro;
    - **SC004-SH14:** **a casinha virada para dentro do quarto** (a fachada para a câmera), não para fora como no roteiro.

## QC (G2)

- [ ] Primeiro frame idêntico; 8 s
- [ ] As idades certas: nenhum rosto de hoje na lembrança e nenhum de 28/26 no presente
- [ ] Claire aos 28 sem franja e sem relógio; Claire hoje com o relógio só no pulso esquerdo
- [ ] Só as falas escritas, uma personagem por geração
- [ ] Os beijos sem pressa; o take B continua o A sem salto
- [ ] Nada legível além de "— H." e "Olivia · 1 new message"
- [ ] A casinha gasta nunca acende
- [ ] Nenhuma lágrima cai (os olhos brilham, só isso)
- [ ] Nenhuma música gerada
- [ ] O rosto não muda durante o plano

**O que volta para a Evelin:** os takes candidatos com ID (`TSBU_S01SP01_<CENA>_SH##_RAW_V##.mp4`), as observações de atuação e continuidade, e o corte do especial com timecode.
