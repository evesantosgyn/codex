# TSBU · S01E03 · SC003 "Light Table" · Entrega para o Pedro (Google Flow) V01

> **Material de produção, proposta até o G2.** Quarta peça do EP03 no Flow (P-20), com Claire e Olivia realistas (V158, V163–V164), a foto de Claire aos 28 refeita (V175) e o negativo (V176), o escritório do capataz (V171–V173), keyframes perfeitos (P-22), keyframe de fim quando o rosto muda (P-27) e prompts literais (P-28). Mesmo formato da SC001 (V168) e da SC002 (V169). Decupagem de base: `05_STORYBOARDS/S01E03_SC003_DECUPAGEM-CINEMATOGRAFICA_V01.md` (V131).

## 1. O que é a cena

Sexta-feira, 24 de outubro, ~15h30, céu encoberto. No escritório do capataz, no fundo do salão, Claire e Olivia revisam os negativos da caixa na mesa de luz. Começa profissional: a lupa passa de mão em mão sem que os dedos se toquem, Claire marca um X vermelho e Olivia reconhece o gesto de sete anos atrás. Pela lupa aparecem as janelas, a loja de velas e, de repente, **Claire aos 28 rindo**. No laptop, a foto vira positiva. Silêncio. "I have this one." / "I know. … You have the only print." Claire percebe que Olivia sabia, não pergunta, e Olivia foge para o trabalho. A lupa pousa fora de ritmo. Corta para a SC004.

O que a cena precisa entregar: **o trabalho é a desculpa para as duas ficarem perto**, e a foto abre a primeira pergunta que nenhuma das duas faz.

## 2. O que vai no pacote

| Arquivo | O que é |
|---|---|
| `TSBU_S01E03_SC003_FLOW-PROMPTS_V01.md` | Os 30 prompts do Flow, literais, prontos para colar, com a tabela de primeiro e último quadro |
| `TSBU_S01E03_SC003_ANIMATIC-FLOW_V01.mp4` | Animatic de 1:23 com as durações do corte |
| `TSBU_S01E03_SC003_STORYBOARD-FLOW_V01.jpg` | Storyboard dos 30 planos |
| `shots.json` | Os planos em dados: keyframes, duração, janela "usar", locação, personagens, fala e som |
| `KEYFRAMES/` | Os 23 keyframes aprovados: 19 do ChatGPT (incluindo a base do SH23 e os 2 de fim, SH11 e SH28) e 4 montados aqui (as 3 vistas pela lupa e a foto no laptop do SH23) |
| `PERSONAGENS/` | Claire (A1 retrato, A3 corpo, A4 aos 28 só como referência) e Olivia (P03 retrato, ângulos) |
| `LOCACAO/` | As três vistas da tarde do escritório (DENTRO, PELO VIDRO, MESA DE LUZ), a foto de Claire aos 28 (V175) e o negativo (V176) |
| `TSBU_S01E03_FLOW_KF-MANIFEST_V01.md` | O registro dos keyframes, com SHA-256 |

## 3. G1: preparar o Flow antes de gerar

1. **Personagens:**
   - **CLAIRE:** `claire_REALISTA_retrato_V02.png` (rosto) + `claire_REALISTA_corpo_V02.png` (corpo). Nesta cena: blusa de seda vermelho-escura, **sem casaco** (o casaco está na cadeira), relógio **só no pulso esquerdo**, **nenhum anel**.
   - **OLIVIA:** `olivia_REALISTA_retrato_V01.jpg` (rosto, P03) + `olivia_REALISTA_angulos_V01.jpg`. Coque bagunçado, camisa verde-oliva aberta, **sem relógio**, aro dourado no anelar direito, tatuagem **só por dentro** do antebraço esquerdo.
   - **Ninguém usa capacete.**
2. **Fotos de locação:** cada prompt diz qual anexar (REF_DENTRO, REF_PELO-VIDRO, REF_MESA-DE-LUZ).
3. **Keyframe como primeiro quadro, sempre.** No SH11 e no SH28, o `_KF-END_` vai como **último quadro**.
4. **Reaproveitamentos:** SH07, SH12, SH13 e SH17 partem do SH05; SH08, SH14 e SH18 do SH03; SH15 do SH02; SH27 e SH29 do SH26. Os prompts já dizem isso.

## 4. Ordem de geração recomendada

1. **Os insertes de mão:** SH02, SH04, SH09, SH15, SH19, SH22, SH30. Testam as mãos: o ChatGPT espelhou relógio, anel e tatuagem várias vezes, e o Omni pode repetir.
2. **As vistas pela lupa e o laptop:** SH06, SH16, SH20, SH23. São imagens fixas; se o Flow mexer no negativo ou na foto, **use o keyframe parado** com um leve tremor da lupa feito na edição (SH06, SH16) ou totalmente parado (SH20, SH23). É a opção mais barata e mais segura.
3. **Claire sozinha:** SH05, SH07, SH12, SH13, SH17, SH21, SH11 (com fim), SH25, SH28 (com fim).
4. **Olivia sozinha:** SH03, SH08, SH14, SH18, SH10, SH26, SH27, SH29.
5. **As duas:** SH24 e o geral SH01.

**Uma personagem falando por geração.** As falas curtas vêm em clipes de 8 s; o corte usa só a janela "usar".

## 5. G2: o que conferir em cada take

- **Claire:** olhos **castanhos** (nesta luz fria o ChatGPT os deixou esverdeados no SH25 e eu corrigi: confira em todos os closes); **sem sardas**; franja; batom vinho; um colar com a gota vermelha; relógio prateado de pulseira preta **só no pulso esquerdo**; **nenhum anel**; **sem casaco**.
- **Olivia:** a **pinta** embaixo do lábio, do lado esquerdo dela (à direita da imagem); coque; **sem relógio**; aro dourado na mão **direita**; a tatuagem **só por dentro** do antebraço esquerdo, nunca por fora nem na mão.
- **As mãos (SH04):** os dedos **nunca** se tocam.
- **O X (SH09):** um só, pequeno, no canto do segundo quadro; nenhuma letra ou número.
- **Os negativos:** quadrados, base laranja, **sem furos laterais**, imagens ilegíveis.
- **Vistas pela lupa e laptop (SH06, SH16, SH20, SH23):** o negativo nunca vira positivo e a foto no laptop nunca se mexe.
- **Lágrimas:** os olhos enchem (SH25, SH26, SH27), mas **nenhuma lágrima cai**.
- **Eixo:** Claire à esquerda olhando para a direita; Olivia à direita olhando para a esquerda. Nos planos por cima do ombro (SH03, SH08, SH14, SH18), o rosto de Claire **nunca** aparece.
- **Luz:** a mesa de luz branca de baixo; frio do lado de Claire, a arandela quente do lado de Olivia; **nenhum feixe de sol**.
- **Laptop e scanner:** nenhuma marca, logo ou texto.
- **Janela "usar"** com a ação certa no tempo certo.

**Notas de cor (já vistas nos keyframes):**
- A mesa de luz saiu creme-quente em alguns planos: esfriar para branco.
- A lapiseira vermelha é a mesma em todos os planos (no roteiro é um lápis de cera; aceitamos).
- No SH30 os quadros saíram um pouco retangulares: num inserte de 4 s, passa.
- O brilho úmido do SH25 e do SH10 é discreto de propósito: o prompt deixa crescer no vídeo.
- No SH28 a ruga de dúvida é forte no início: o prompt pede que amacie quando ela ergue os olhos.
- No SH24 nenhuma das duas mostra o relógio ou o aro, porque as mãos certas estão escondidas.

## 6. Som (quatro camadas, na montagem)

- **Diálogo:** 9 falas (Claire e Olivia), vozes já escolhidas (P-21), inglês americano, registro de Nova York. Até o SH18, ~90 palavras/min; do SH20 em diante, ~70 palavras/min com pausas de 2 a 3 s. Em "I know. … You have the only print." (SH27), 1,5 s de pausa entre as frases.
- **Planos de reação (na montagem):** Olivia muda durante "I have this one." e Claire muda durante "You have the only print." (R1 e R2 da decupagem).
- **Ambiência:** o zumbido da mesa de luz como base; o salão abafado pelo vidro.
- **Foley:** o envelope no vidro; a lupa deslizando; o lápis de cera riscando o X; **um toque da lupa fora de ritmo no SH30**.
- **Efeitos:** o clique e o motor do scanner (SH22); depois, **2 s de silêncio** (SH23–SH24).
- **Música:** nenhuma. Corte seco para a SC004.

## 7. Créditos (estimativa)

30 planos × 24 créditos = **720 créditos por rodada**. Se as quatro imagens fixas (SH06, SH16, SH20, SH23) forem feitas na edição, caem para **624**. Com uma regeneração média nos planos com rosto, conte com **cerca de 1.100 créditos**. Nada de geração paga sem a autorização da Evelin.

## 8. O que voltar para mim

- Cada take com o nome `TSBU_S01E03_SC003_SH##_RAW_V##.mp4`.
- Os takes recusados também, com uma linha do motivo.
- Como o Flow lidou com as mãos (relógio, anel e tatuagem do lado certo) e com a cor dos olhos de Claire.
