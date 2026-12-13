# TSBU · S01E03 · SC004 "Three Frames" · Entrega para o Pedro (Google Flow) V01

> **Material de produção, proposta até o G2.** Quinta peça do EP03 no Flow (P-20), no mesmo formato da SC003 (V177). Decupagem de base: `05_STORYBOARDS/S01E03_SC004_DECUPAGEM-CINEMATOGRAFICA_V01.md` (V132), com o SH17 por cima do ombro de Maya (V178). Seis keyframes desta cena foram feitos no **Gemini** (SH05, SH07, SH09, SH10, SH14 e SH17) e dois no ChatGPT (SH02 e SH03).

## 1. O que é a cena

Sexta, 24 de outubro, ~15h40, encoberto, minutos depois da SC003, no mesmo escritório. Claire acha um vão na tira, três quadros cortados com cuidado. "What was here?" Olivia já sabia: "Those weren't mine to keep." / "Someone who trusted me. I didn't take care of that." E volta às janelas: "The west side. You'll want these for the cornice." Claire espera, não insiste, volta à lupa. Do salão, Maya parou de andar e olha pelo vidro. Corta para a SC005.

O que a cena precisa entregar: **o vão é o protagonista**, e **Olivia nunca olha para Claire**.

## 2. O que vai no pacote

| Arquivo | O que é |
|---|---|
| `TSBU_S01E03_SC004_FLOW-PROMPTS_V01.md` | Os 17 prompts do Flow, literais, prontos para colar |
| `TSBU_S01E03_SC004_ANIMATIC-FLOW_V01.mp4` | Animatic de 0:46 com as durações do corte |
| `TSBU_S01E03_SC004_STORYBOARD-FLOW_V01.jpg` | Storyboard dos 17 planos |
| `shots.json` | Os planos em dados |
| `KEYFRAMES/` | Os 10 keyframes: 8 novos e 2 da SC003 (SH05 para o SH01 e o SH16; SH02 para o SH13) |
| `PERSONAGENS/` | Claire (A1, A3), Olivia (P03, ângulos) e Maya (retrato, corpo) |
| `LOCACAO/` | As três vistas da tarde do escritório |
| `TSBU_S01E03_FLOW_KF-MANIFEST_V01.md` | O registro dos keyframes, com SHA-256 |

## 3. G1: preparar o Flow

1. **Personagens:** os mesmos da SC003; mais **MAYA** (`maya_REALISTA_retrato_V01.jpg` + `maya_REALISTA_corpo_V01.png`) só no SH17, de costas, desfocada, com **capacete branco** (no salão).
2. **Fotos de locação:** cada prompt diz qual anexar.
3. **Keyframe como primeiro quadro, sempre.** Nenhum plano tem quadro de fim.
4. **Reaproveitamentos:** SH04 parte do SH03; SH06 e SH08 do SH05; SH11 do SH09; SH12 e SH15 do SH07.

## 4. Ordem de geração recomendada

1. **Os insertes:** SH02 (o vão) e SH13.
2. **Claire:** SH01, SH16, SH03, SH04, SH07, SH12, SH15.
3. **Olivia:** SH05, SH06, SH08, SH09, SH11, SH10, SH14.
4. **O fim:** SH17.

Uma personagem falando por geração.

## 5. G2: o que conferir em cada take

- **O vão (SH02):** continua **vazio** até o fim, só com a luz branca; os dois pedaços **não se juntam** e nada aparece no vão.
- **Olivia nunca olha para Claire** (nunca para a esquerda do quadro). É a regra da cena.
- **SH10:** a pinta **à direita da imagem**, uma só.
- **Lágrimas:** os olhos brilham (SH09, SH11, SH12), **nenhuma lágrima cai**.
- **Claire:** olhos castanhos, sem sardas, relógio prateado só no pulso esquerdo, sem anel, sem casaco.
- **SH17:** Maya **desfocada, de costas**, com o capacete branco sem texto e o cabelo curto; ela não se mexe; ninguém lá dentro olha para o vidro.

**Notas de cor:**
- Os keyframes do Gemini vêm um pouco mais quentes e mais nítidos que os do ChatGPT. Igualar na cor com a SC003.
- No SH10, a luz saiu neutra: aquecer do lado direito, como a arandela.
- No SH17, o desfoque de Maya foi feito por retoque; se o Flow focar nela, o take volta.

## 6. Som

- **Diálogo:** 5 falas (Claire 2, Olivia 3), ~65–70 palavras/min, **pausas de 2–3 s**.
- **Silêncios:** SH08 (pausa longa), SH10 (a respiração), SH12 (3 s de espera, sem nada).
- **Planos de reação (montagem):** Claire, muda, durante "Someone who trusted me." e durante "The west side…".
- **Ambiência:** o zumbido da mesa de luz; no SH17, o salão, com o escritório abafado pelo vidro.
- **Foley:** a lupa parando no vidro (SH02); o envelope (SH13); a respiração de Olivia (SH10).
- **Música:** nenhuma. Corte seco para a SC005.

## 7. Créditos (estimativa)

17 planos × 24 créditos = **408 créditos por rodada**; com uma regeneração média nos planos com rosto, **cerca de 650**. Nada de geração paga sem a autorização da Evelin.

## 8. O que voltar para mim

- Cada take com o nome `TSBU_S01E03_SC004_SH##_RAW_V##.mp4`, e os recusados com uma linha do motivo.
- Como o Flow lidou com o vão (SH02) e com o olhar de Olivia.
