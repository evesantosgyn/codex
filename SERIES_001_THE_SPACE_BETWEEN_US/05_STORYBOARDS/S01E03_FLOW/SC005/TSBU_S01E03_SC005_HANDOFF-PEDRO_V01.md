# TSBU · S01E03 · SC005 "Whose Story" · Entrega para o Pedro (Google Flow) V01

> **Material de produção, proposta até o G2.** Sexta peça do EP03 no Flow (P-20), no mesmo formato da SC003 (V177) e da SC004 (V179). Decupagem de base: `05_STORYBOARDS/S01E03_SC005/TSBU_S01E03_SC005_DECUPAGEM-CINEMATOGRAFICA_V01.md` (V128), com o SH13 espelhado (V180). Os 8 keyframes novos (V04) foram feitos no **Gemini**; o SH01 é o SH17 da SC004.

## 1. O que é a cena

Sexta, 24 de outubro, ~15h45, encoberto, emendada na SC004. Do salão, pelo vidro, Maya e June veem Claire e Olivia na mesa de luz, sem som. "What did she do?" / "Not my story." / "Then whose?" / "Hers. She's going to tell it. Give her time." Maya vira para June: **"She gave her seven years."** As mãos de June param no cabo. Lá dentro, Claire confere o relógio; Olivia não percebe. Corta para a SC006.

O que a cena precisa entregar: **a dupla de comédia séria pela primeira vez** (nenhum sorriso em 15 planos), **as mãos de June parando** e **Claire olhando o relógio** no fecho.

## 2. O que vai no pacote

| Arquivo | O que é |
|---|---|
| `TSBU_S01E03_SC005_FLOW-PROMPTS_V01.md` | Os 15 prompts do Flow, literais, prontos para colar |
| `TSBU_S01E03_SC005_ANIMATIC-FLOW_V01.mp4` | Animatic de 0:37 com as durações do corte |
| `TSBU_S01E03_SC005_STORYBOARD-FLOW_V01.jpg` | Storyboard dos 15 planos |
| `shots.json` | Os planos em dados |
| `KEYFRAMES/` | Os 9 keyframes: 8 novos (V04) e o SH17 da SC004 (para o SH01) |
| `PERSONAGENS/` | Maya e June (retrato, corpo), Claire e Olivia (retrato, corpo/ângulos) |
| `LOCACAO/` | O salão (vista geral) e as vistas da tarde do escritório (de dentro e pelo vidro) |
| `TSBU_S01E03_FLOW_KF-MANIFEST_V01.md` | O registro dos keyframes, com SHA-256 |

## 3. G1: preparar o Flow

1. **Personagens:** **MAYA** (`maya_REALISTA_retrato_V01.jpg` + `maya_REALISTA_corpo_V01.png`) e **JUNE** (`june_REALISTA_retrato_V02.png` + `june_REALISTA_corpo_V01.png`); Claire e Olivia como na SC003, só no SH01 e no SH15.
2. **Capacetes:** no salão, Maya e June usam **capacete branco sem texto** o tempo todo. Lá dentro, ninguém.
3. **Fotos de locação:** cada prompt diz qual anexar. A vista do salão é da manhã encoberta; a luz certa (tarde encoberta, ~15h45) está escrita no prompt.
4. **Keyframe como primeiro quadro, sempre.** Nenhum plano tem quadro de fim.
5. **Reaproveitamentos:** SH04, SH06 e SH14 partem do SH02; SH07 e SH08 do SH05; SH10 do SH09.

## 4. Ordem de geração recomendada

1. **O inserte:** SH11 (as mãos param). É o plano em que o Flow mais tende a continuar o gesto.
2. **Maya:** SH02, SH14, SH04, SH06, SH09, SH10.
3. **June:** SH03, SH05, SH07, SH08, SH12.
4. **Pelo vidro:** SH01, SH13, SH15.

Uma personagem falando por geração.

## 5. G2: o que conferir em cada take

- **Nenhum sorriso** em Maya e June, nem nos olhos. É a regra da cena.
- **O eixo:** no salão, Maya à **esquerda** e June à **direita**; no SH13 (de dentro), **espelhado**: June à esquerda, Maya à direita (V180).
- **SH09–SH10:** 2 s de silêncio antes de "She gave her seven years."; Maya ≤ 2,5 palavras/s; os olhos brilham, **nenhuma lágrima cai**.
- **SH11:** as mãos **param** e ficam paradas até o fim; sem anel; o relógio de pulseira marrom no pulso **esquerdo**; crachá sem texto.
- **June:** suéter bordô, **nada verde**; relógio só no pulso esquerdo.
- **Maya:** cachos acobreados na altura do queixo; relógio de pulseira marrom e anel na mão esquerda.
- **SH15:** os olhos de Claire **descem para o relógio** (pulso esquerdo) e voltam; Olivia não levanta os olhos. O keyframe começa com o pulso já virado e os olhos no laptop: o olhar acontece no vídeo.
- **SH08:** a pausa de ~1 s **dentro** da fala de June, antes de "Give her time."

**Notas de cor:**
- Os keyframes do Gemini vêm com o fundo **nítido** demais. Desfocar levemente o salão no SH02, SH05, SH09 (e nos planos que partem deles), para casar com o SH03 e o SH12, em que Maya foi desfocada por retoque.
- O chão do salão saiu **cinza** em alguns keyframes; o cânone são tábuas escuras: escurecer na cor.
- Igualar a temperatura com a SC004: salão frio e cinza-azulado, um acento quente da lâmpada de tungstênio.

## 6. Som

- **Diálogo:** 5 falas (Maya 3, June 2), ~80–90 palavras/min, pausas de 1–1,5 s.
- **O pico:** 2 s de silêncio antes e 2 s depois de "She gave her seven years." (SH09 e SH11–SH12).
- **Planos de reação (montagem):** SH02 sem fala durante "Not my story."; SH12 sem fala durante "She gave her seven years.".
- **Ambiência:** o salão vazio, eco grande, pombos nas vigas, um martelo distante.
- **Foley:** passos de June chegando; o cabo deslizando no antebraço e **o cabo parando** (SH11); o tweed de Maya ao cruzar os braços.
- **SFX:** o zumbido da mesa de luz, abafado pelo vidro (SH01, SH13, SH15).
- **Música:** nenhuma. Corte seco para a SC006.

## 7. Créditos (estimativa)

15 planos × 24 créditos = **360 créditos por rodada**; com uma regeneração média nos planos com rosto, **cerca de 570**. Nada de geração paga sem a autorização da Evelin.

## 8. O que voltar para mim

- Cada take com o nome `TSBU_S01E03_SC005_SH##_RAW_V##.mp4`, e os recusados com uma linha do motivo.
- Como o Flow lidou com Maya séria (sorriso nos olhos?) e com as mãos de June paradas.
