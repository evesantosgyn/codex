# TSBU · S01E03 · SC002 "The Box" · Entrega para o Pedro (Google Flow) V01

> **Material de produção, proposta até o G2.** Terceira peça do EP03 no Flow (P-20), com Maya e June realistas (V158, V165–V167), keyframes perfeitos (P-22), keyframe de fim quando a ação muda o quadro (P-27) e prompts literais (P-28). Mesmo formato da SC001 (V168). Decupagem de base: `05_STORYBOARDS/S01E03_SC002_DECUPAGEM-CINEMATOGRAFICA_V01.md` (V130).

## 1. O que é a cena

Sexta-feira, 24 de outubro, ~12h, céu encoberto e seco, 11 °C. Na mesa de café da fábrica, June chega com a caixa de metal cheia de adesivos (LISBON, DETROIT, MANILA) e a pousa ao lado do açucareiro. Maya, a "responsável" por Claire, quer saber o que tem dentro. June, a "responsável" por Olivia, pousa a mão na tampa antes dela: **"Seven years."**. O duelo é rápido e seco; só esse "Seven years." para o ritmo. June leva a caixa ("Your boss asked for it. In writing."), e Maya, vendo-a ir embora, aperta a garrafa térmica sem olhar: o café transborda.

O que a cena precisa entregar: **quem toca na caixa tem o poder**, e Maya entende que a caixa não é sobre janelas.

## 2. O que vai no pacote

| Arquivo | O que é |
|---|---|
| `TSBU_S01E03_SC002_FLOW-PROMPTS_V01.md` | Os 23 prompts do Flow, literais, prontos para colar, com a tabela de primeiro e último quadro |
| `TSBU_S01E03_SC002_ANIMATIC-FLOW_V01.mp4` | Animatic de 0:55 com as durações do corte |
| `TSBU_S01E03_SC002_STORYBOARD-FLOW_V01.jpg` | Storyboard dos 23 planos |
| `shots.json` | Os planos em dados: keyframes, duração, janela "usar", locação, personagens, fala e som |
| `KEYFRAMES/` | Os 21 keyframes aprovados, incluindo os 2 de fim (SH07 e SH19) |
| `PERSONAGENS/` | Retratos e corpos realistas de Maya e June |
| `LOCACAO/` | As três vistas vazias da mesa de café (GERAL, TAMPO, CONTRAPLANO) e a caixa do cold open (CO-SH04), que é o cânone da caixa |
| `TSBU_S01E03_FLOW_KF-MANIFEST_V01.md` | O registro dos keyframes, com SHA-256 |

## 3. G1: preparar o Flow antes de gerar

1. **Personagens:** os mesmos da SC001.
   - **MAYA:** `maya_REALISTA_retrato_V01.jpg` (rosto) + `maya_REALISTA_corpo_V01.png` (corpo e tweed L1).
   - **JUNE:** `june_REALISTA_retrato_V02.png` (rosto) + `june_REALISTA_corpo_V01.png` (corpo e suéter bordô L5).
   - **Na mesa de café ninguém usa capacete**: os três capacetes ficam pousados na ponta da mesa.
2. **Fotos de locação:** cada prompt diz qual anexar (REF_GERAL, REF_TAMPO, REF_CONTRAPLANO).
3. **Keyframe como primeiro quadro, sempre.** No SH07 e no SH19, o `_KF-END_` vai como **último quadro**.
4. **Reaproveitamentos:** SH10 parte do SH07-END; SH16 do SH11; SH17 do SH12; SH19 do SH08. Os prompts já dizem isso.

## 4. Ordem de geração recomendada

1. **Os insertes sem rosto:** SH02, SH04, SH07, SH10, SH22. Testam a caixa (adesivos e as três palavras **idênticos** ao keyframe), a trava e as mãos.
2. **Maya sozinha:** SH03, SH05, SH13, SH18, SH23.
3. **June sozinha:** SH06, SH09, SH14, SH20.
4. **Por cima do ombro:** SH11, SH16 (Maya fala), SH12, SH17 (June fala).
5. **As duas e os gerais:** SH08, SH15, SH19, SH01, SH21.

**Uma personagem falando por geração.** As falas curtas ("It's been busy.", "Seven years.", "It was.") vêm em clipes de 8 s; o corte usa só a janela "usar".

**SH04:** a fala de Maya é fora de quadro. No Flow, gere o insert sem voz e grave a fala à parte com a voz de Maya; se o Flow insistir em falar, use só a imagem.

## 5. G2: o que conferir em cada take

- **A caixa:** cinza-escura, chata, cantos arredondados, **sem alça**, trava de latão na frente; o bonde, o prédio com palmeira, o oval azul DETROIT, o avião; **só** LISBON, DETROIT e MANILA, escritos certo; nenhuma palavra nova. Ela **nunca abre**.
- **Maya:** cachos acobreados na altura da mandíbula, sem presilha; olhos verdes; sardas; relógio de mostrador branco com pulseira de **couro marrom** e um anel liso, os dois na mão **esquerda**; **nunca sorri**.
- **June:** suéter bordô, **nada verde**; crachá **sem texto**; tênis claros; relógio **só no pulso esquerdo** (o ChatGPT o pôs no direito uma vez); **nenhum anel**. O meio sorriso aparece **só no SH14**.
- **Eixo:** Maya à esquerda olhando para a direita; June à direita olhando para a esquerda. Nos planos por cima do ombro, o rosto de quem está de costas **nunca** aparece.
- **Luz:** meio-dia encoberto, branco e difuso; **nenhum feixe de sol** nem sombra de janela no chão (os keyframes antigos tinham sol: foi corrigido).
- **Chão:** tábuas escuras e foscas.
- **SH09–SH10:** 1 s de silêncio antes e depois de "Seven years."; June não muda o rosto.
- **SH22:** nenhuma marca ou número no mostrador do relógio de Maya.
- **Janela "usar"** com a ação certa no tempo certo.

**Notas de cor (já vistas nos keyframes):** no SH08 e no SH19 a pulseira de Maya parece escura demais: puxar para marrom. Nos planos a duas aparecem dois tampos (a caixa na frente, as garrafas e os capacetes num balcão ao fundo); é a ressalva aceita (V86).

## 6. Som (quatro camadas, na montagem)

- **Diálogo:** 13 falas (Maya e June), vozes já escolhidas (P-21), inglês americano, registro de Nova York. Comédia rápida, ~110 palavras/min, réplicas coladas, pausas abaixo de 1 s. **Exceção:** "Seven years." com 1 s de silêncio antes e depois. A pausa da comédia é o SH15 (~1 s, ninguém fala).
- **Ambiência:** a fábrica ao meio-dia: eco, pombos, metal de andaime ao longe.
- **Foley:** o metal da caixa no tampo (SH02); **a palma de June na tampa**, um toque abafado (SH07); o tecido e a caixa levantada (SH19); os tênis de June (SH01, SH21).
- **Efeitos:** a bomba da garrafa térmica (SH01, SH21); o café transbordando e um pingo no chão (SH22); o café continua escorrendo por baixo do SH23.
- **Música:** nenhuma (comédia). Corte seco no SH23.

## 7. Créditos (estimativa)

23 planos × 24 créditos = **552 créditos por rodada**. Com uma regeneração média nos planos com rosto, conte com **cerca de 950 créditos**. Nada de geração paga sem a autorização da Evelin.

## 8. O que voltar para mim

- Cada take com o nome `TSBU_S01E03_SC002_SH##_RAW_V##.mp4`.
- Os takes recusados também, com uma linha do motivo.
- Como o Flow lidou com as palavras da caixa (SH02, SH04, SH07, SH10): se alguma letra mudar, o take volta.
