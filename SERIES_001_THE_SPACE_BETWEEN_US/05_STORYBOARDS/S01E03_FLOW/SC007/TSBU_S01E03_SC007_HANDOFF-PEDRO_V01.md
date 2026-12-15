# TSBU · S01E03 · SC007 "Left Behind" · Entrega para o Pedro (Google Flow) V01

> **Material de produção, proposta até o G2.** Oitava peça do EP03 no Flow (P-20), no mesmo formato da SC005 (V181) e da SC006 (V184). Decupagem de base: `05_STORYBOARDS/S01E03_SC007/TSBU_S01E03_SC007_DECUPAGEM-CINEMATOGRAFICA_V01.md` (V136), com a geografia da noite da **V182** (as duas de frente para o vidro) e o **refletor do salão apagado** (V185). Os 14 keyframes novos (V04) foram feitos no **Gemini**, com retoques anotados no manifesto; o SH03 é o SH29 da SC006.

## 1. O que é a cena

Sexta, 24 de outubro, ~18h20, noite, ainda seco; emendada na SC006, sem nenhuma fala entre as duas cenas. Olivia fecha a caixa, veste o casaco e, da porta de vidro, diz **"Goodnight, Claire."**: o espelho do "Goodnight, Olivia." do EP02. Ela atravessa o salão escuro e some. Claire, sozinha, vê **a última tira** no vidro, onde estava a mão de Olivia. Pega a tira **pelas bordas**, veste o casaco, guarda a tira no **bolso interno do forro, junto ao peito**, e apaga a mesa de luz. O último plano, de fora, é o escritório escuro. Corta para a SC008, a van na chuva.

O que a cena precisa entregar:
- **Olivia nunca olha para a tira.** A SC008 revela que ela a deixou de propósito.
- **Claire não responde e não chora.**
- **O apagar:** o clique do interruptor corta o zumbido da mesa, e depois só fica o silêncio.

## 2. O que vai no pacote

| Arquivo | O que é |
|---|---|
| `TSBU_S01E03_SC007_FLOW-PROMPTS_V01.md` | Os 17 prompts do Flow, literais, prontos para colar |
| `TSBU_S01E03_SC007_ANIMATIC-FLOW_V01.mp4` | Animatic de 0:48 com as durações do corte |
| `TSBU_S01E03_SC007_STORYBOARD-FLOW_V01.jpg` | Storyboard dos 17 planos |
| `shots.json` | Os planos em dados |
| `KEYFRAMES/` | Os 15 keyframes: 14 novos (V04) e o SH29 da SC006 (para o SH03) |
| `PERSONAGENS/` | Claire (retrato, corpo, ângulos) e Olivia (retrato, ângulos) |
| `LOCACAO/` | As vistas do escritório à noite (de dentro e pelo vidro) |
| `TSBU_S01E03_FLOW_KF-MANIFEST_V01.md` | O registro dos keyframes, com SHA-256 e os retoques |

## 3. G1: preparar o Flow

1. **Personagens:** **CLAIRE** e **OLIVIA**, como na SC006.
2. **Figurino:**
    - **Olivia** veste o **casaco longo de lã verde-oliva** no SH02 e fica com ele até sair.
    - **Claire** veste o **casaco cinza-chumbo** no SH13. Antes disso, ele fica na cadeira de couro.
3. **Fotos de locação:** `DENTRO_NOITE` para os planos de dentro do escritório; `PELO-VIDRO_NOITE` só para o SH17.
4. **Keyframe como primeiro quadro, sempre.** Nenhum plano tem quadro de fim.
5. **Reaproveitamentos:** o SH05 parte do SH04; o SH10, do SH06.

## 4. Ordem de geração recomendada

1. **Os insertes de mão:** SH12 (os dedos nas bordas), SH14 (o bolso do forro), SH15 (o interruptor), SH01 (a trava). São os planos em que o Flow mais erra a mão, o anel e o relógio.
2. **Olivia:** SH02, SH04, SH05 e SH07.
3. **Claire:** SH03, SH06, SH10, SH08, SH11, SH13 e SH16.
4. **Sem gente:** SH09 e SH17.

## 5. G2: o que conferir em cada take

- **Olivia não olha para a tira** em nenhum plano.
- **SH05:** 1,5 a 2 s de silêncio antes de "Goodnight, Claire."; no máximo 2 palavras por segundo; os olhos brilham, e **nenhuma lágrima cai**.
- **SH06:** Claire **não responde**: a boca fechada, o brilho úmido e nenhuma lágrima.
- **SH07:** Olivia some no salão escuro **de costas**, com a caixa debaixo do braço **esquerdo**. O refletor continua **apagado**.
- **SH12:** **só as pontas dos dedos** nas pontas curtas da tira; os dedos nunca tocam os quadros.
- **SH14:** a tira entra no **bolso interno do forro**; o casaco não tem bolso externo no peito.
- **SH15:** o clique apaga a mesa **de uma vez**, sem piscar.
- **SH16 e SH17:** **nenhuma luz quente** volta.
- **As mãos:**
    - **Claire:** o relógio **prateado só no pulso esquerdo**, e nenhum anel.
    - **Olivia:** o aro dourado **só na mão direita**, e nenhum relógio.
    - Três keyframes saíram com a mão trocada e foram corrigidos: o SH14 e o SH15 foram espelhados, e o SH07 teve só a figura de Olivia espelhada. Se o Flow virar a mão no movimento, o take volta.
- **A tira:** três quadros quadrados, a borda laranja, **sem furos**.

**Notas de cor:**
- Até o SH15, a mesma luz da SC006: só o âmbar da mesa, de baixo, contra o azul-noite. Do SH15 em diante, só o azul frio.
- O SH08 e o SH13 saíram um pouco mais quentes e claros que os closes. Igualar com o SH06 e o SH11.
- No SH17, Claire está mais visível do que uma silhueta. Pode escurecer, desde que ela continue lá, sozinha.

## 6. Som

- **Diálogo:** uma fala só, "Goodnight, Claire.", de Olivia, baixa, com uma respiração antes, na voz definida por você (V115).
- **Plano de reação:** SH06 sem fala, depois de "Goodnight, Claire."; Claire ouve e não responde.
- **Ambiência:** o escritório à noite; o salão vazio abafado pelo vidro; **o zumbido da mesa de luz** como base até o SH15.
- **Foley:**
    - SH01: o clique da trava;
    - SH02: a lã do casaco de Olivia;
    - SH05: a porta de vidro;
    - SH07: **os passos de Olivia sumindo**;
    - SH12: a respiração de Claire antes de pegar a tira;
    - SH13: a lã do casaco;
    - SH14: o forro.
- **SFX:** **o clique do interruptor corta o zumbido** (SH15). Depois, silêncio até o fim.
- **Música:** nenhuma. A música da SC006 termina no corte. Saída em CUT TO para a SC008.

## 7. Créditos (estimativa)

17 planos × 24 créditos = **408 créditos por rodada**; com uma regeneração média nos planos com rosto e nos insertes de mão, **cerca de 650**. Nada de geração paga sem a autorização da Evelin.

## 8. O que voltar para mim

- Cada take com o nome `TSBU_S01E03_SC007_SH##_RAW_V##.mp4`, e os recusados com uma linha do motivo.
- Como o Flow lidou com as mãos (o relógio e o anel no lado certo) e com o apagar da mesa no SH15.
