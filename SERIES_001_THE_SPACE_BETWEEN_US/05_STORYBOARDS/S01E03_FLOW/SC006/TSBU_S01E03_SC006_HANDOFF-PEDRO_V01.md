# TSBU · S01E03 · SC006 "The Last Strip" · Entrega para o Pedro (Google Flow) V01

> **Material de produção, proposta até o G2.** Sétima peça do EP03 no Flow (P-20), no mesmo formato da SC001 (V168) e da SC005. Decupagem de base: `05_STORYBOARDS/S01E03_SC006/TSBU_S01E03_SC006_DECUPAGEM-CINEMATOGRAFICA_V01.md`, com a geografia corrigida pela **V182** (as duas de frente para o vidro) e a foto de Claire aos 28 refeita pela **V183**. Os 23 keyframes V04 foram feitos no **Gemini** (closes de Olivia) e no **ChatGPT** (o resto), com retoques anotados no manifesto.

## 1. O que é a cena

Sexta, 24 de outubro, passou das seis, noite, ainda sem chuva. No escritório do capataz, a arandela está apagada e a única luz é a mesa de luz. Claire ficou depois do horário. Olivia arquiva os envelopes até sobrar um: a última tira. Pela lupa, em negativo, Claire dormindo; no laptop, positiva, Claire aos 28. "You took this the morning you left." / "Yes." / "You could have woken me." / "If I'd woken you... I wouldn't have gone." Claire chora uma única lágrima, virada para o vidro escuro. "I've looked at it every year since." A mão de Olivia cobre a de Claire por dois segundos. **Quem solta é Olivia.** Corta para a SC007.

O que a cena precisa entregar: **a única lágrima de Claire na temporada**, **o primeiro toque deliberado da série** e **os silêncios** (é a cena mais lenta do episódio).

## 2. O que vai no pacote

| Arquivo | O que é |
|---|---|
| `TSBU_S01E03_SC006_FLOW-PROMPTS_V01.md` | Os 33 prompts do Flow, literais, prontos para colar, com a tabela de primeiro e último quadro |
| `TSBU_S01E03_SC006_ANIMATIC-FLOW_V01.mp4` | Animatic de 1:34 com as durações do corte |
| `TSBU_S01E03_SC006_STORYBOARD-FLOW_V01.jpg` | Storyboard dos 33 planos |
| `shots.json` | Os planos em dados: keyframes, duração, janela "usar", locação, personagens, fala e som |
| `KEYFRAMES/` | Os 23 keyframes aprovados (V04); o SH31 é o único com quadro de fim |
| `PERSONAGENS/` | Claire (retrato, corpo, ângulos) e Olivia (retrato, ângulos) realistas |
| `LOCACAO/` | As vistas do escritório à noite (DENTRO, PELO VIDRO), a foto de Claire aos 28 dormindo (V183) e o negativo |
| `TSBU_S01E03_FLOW_KF-MANIFEST_V01.md` | O registro dos keyframes, com SHA-256 e os retoques |

## 3. G1: preparar o Flow

1. **Personagens:** **CLAIRE** e **OLIVIA**, como na SC003. Ninguém mais entra na cena.
2. **Figurinos:** Claire L7, **sem o casaco** (ele fica na cadeira, SH02); Olivia L1, com a alça da bolsa de lona.
3. **Fotos de locação:** cada prompt diz qual anexar (REF_DENTRO ou REF_PELO-VIDRO, as duas de noite).
4. **Keyframe como primeiro quadro, sempre.** Só o SH31 tem quadro de fim: parte do SH28 e termina no SH31 (a mão de Olivia já levantada).
5. **Reaproveitamentos:** SH06 parte do SH04; SH10 e SH12 do SH05; SH17, SH20 e SH22 do SH08; SH18 do SH16; SH19 e SH33 do SH15; SH26 do SH25.

## 4. Ordem de geração recomendada

1. **O toque:** SH28 e SH31. É o centro da cena e o plano em que o Flow mais tende a mexer as mãos.
2. **A lágrima:** SH24, depois SH23 e SH29.
3. **Claire:** SH05, SH10, SH12, SH16, SH18.
4. **Olivia:** SH04, SH06, SH08, SH17, SH20, SH21, SH22, SH25, SH26, SH30, SH32.
5. **As duas:** SH15, SH19, SH33, e o SH01 pelo vidro.
6. **Insertes:** SH02, SH03, SH07, SH09, SH11, SH13, SH14, SH27.

Uma personagem falando por geração.

## 5. G2: o que conferir em cada take

- **Uma lágrima só**, de Claire, no SH24. Os olhos de Olivia enchem, mas **nada cai** em nenhum plano.
- **SH24:** a mão sobe, enxuga num gesto rápido e **desce**; nunca fica apoiada no rosto. Claire vira para a **esquerda**, para o canto escuro do vidro, longe de Olivia (V182).
- **O eixo:** Claire à **esquerda**, Olivia à **direita**, as duas de frente para o vidro. Claire **não olha para Olivia** enquanto pergunta.
- **O toque (SH28):** dois segundos, as duas mãos paradas, o único avanço lento da cena. **Claire não puxa a mão.** No SH31, **é Olivia quem solta**, e a mão de Claire não se mexe.
- **As mãos:** a de Claire no toque é a **direita**, sem anel e sem relógio. A de Olivia por cima é a **esquerda, sem o aro** (SH07, SH28, SH31). O aro fica só na direita (SH03, SH09, SH13).
- **A tira:** 120, quadros **quadrados**, **sem furos**, a mesma do SH27 ao SH31.
- **A arandela apagada**; a única luz é a mesa; as duas no mesmo âmbar; o refletor do salão **apagado** (SH01).
- **SH15, SH19 e SH33** partem de um keyframe em que Olivia ainda tem um sorriso leve (retoque da SC003). O sorriso se desfaz no primeiro segundo; por isso a janela "usar" começa depois. Se persistir, me avise que eu faço um keyframe só para o SH33.
- **Nenhuma fala depois do toque.**

**Notas de cor:**
- O SH15 é um retoque da SC003 passado para a noite: o fundo ainda mostra tijolo e arquivos. Escurecer na cor para casar com o SH01 e os closes.
- O SH32 veio em resolução menor (1533×1026). No Flow não pesa; se precisar, subir na pós.
- Igualar todos ao âmbar de baixo com sombras azul-noite.

## 6. Som

- **Diálogo:** 8 falas (Claire 3, Olivia 5), ~60–70 palavras/min, as de amor a ≤ 2 palavras/s, pausas de 2–3 s. Claire com a referência v02; Olivia com a voz definida pelo Pedro (V115).
- **Os silêncios:** SH11–SH12 (Claire muito tempo na lupa); SH19 (3 s, só o zumbido); SH21 (a respiração antes de "I wouldn't have gone."); o toque inteiro.
- **Planos de reação (montagem):** SH16 sem fala durante "Yes."; SH23 durante "I wouldn't have gone."; o SH24 continua durante "every year since".
- **Ambiência:** o escritório à noite; o salão vazio abafado pelo vidro; **o zumbido da mesa de luz** como base em todo plano.
- **Foley:** o envelope arquivado (SH03); a mão parando na caixa (SH07); a tira no vidro (SH09); a lupa (SH10); a respiração (SH21, SH27); a manga de seda quando Claire enxuga a lágrima (SH24).
- **SFX:** o clique e o motor do scanner (SH13).
- **Música:** **a primeira do episódio.** Uma nota sustentada, baixa, entra na pausa depois de "I wouldn't have gone." (SH23), segue pela lágrima, some por baixo de "I've looked at it every year since." e volta no toque (SH28) até o corte. A licença fica com o Pedro.

## 7. Créditos (estimativa)

33 planos × 24 créditos = **792 créditos por rodada**; com uma regeneração média nos planos com rosto e no toque, **cerca de 1.250**. Nada de geração paga sem a autorização da Evelin.

## 8. O que voltar para mim

- Cada take com o nome `TSBU_S01E03_SC006_SH##_RAW_V##.mp4`, e os recusados com uma linha do motivo.
- Como o Flow lidou com a lágrima única (SH24), com as mãos paradas no toque (SH28) e com Olivia soltando primeiro (SH31).
- O corte da cena com timecode. A cena só é dada como final depois da medição das falas (E11).
