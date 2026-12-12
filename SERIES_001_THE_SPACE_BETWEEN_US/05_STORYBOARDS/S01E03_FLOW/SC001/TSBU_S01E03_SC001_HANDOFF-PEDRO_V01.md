# TSBU · S01E03 · SC001 "The Gap" · Entrega para o Pedro (Google Flow) V01

> **Material de produção, proposta até o G2.** Segunda cena do EP03 no Flow (P-20), com as quatro personagens realistas (V158, V163–V167), keyframes perfeitos (P-22), keyframe de fim quando o rosto muda (P-27) e prompts literais (P-28). Bíblia: `00_ESTUDIO/10_FLOW-1.0_biblia-producao-google-flow.md`. Adaptação da série: `01_SERIES_BIBLE/flow-adaptacao-TSBU_V01.md`.

## 1. O que é a cena

Sexta-feira, 24 de outubro, ~9h30, céu encoberto e seco, 11 °C. No salão da fábrica de 1928, Claire precisa documentar as janelas originais e o arquivo da cidade não tem nada. June conta, de passagem, que Olivia fotografou todas as janelas sete anos atrás. Claire, a 5 m de Olivia, decide falar com ela **só por escrito**: um e-mail formal, depois mensagens. Maya assiste à comédia ("You're ten feet apart."). Até que Olivia responde: "They're in a box. I'll bring it this afternoon." A comédia morre ali.

O que a cena precisa entregar: **a regra de Claire é uma armadura, e a caixa a racha.** Comédia rápida até o SH25; depois, devagar.

## 2. O que vai no pacote

| Arquivo | O que é |
|---|---|
| `TSBU_S01E03_SC001_FLOW-PROMPTS_V01.md` | Os 35 prompts do Flow, literais, prontos para colar, com a tabela de primeiro e último quadro |
| `TSBU_S01E03_SC001_ANIMATIC-FLOW_V01.mp4` | Animatic de 1:35 com as durações do corte |
| `TSBU_S01E03_SC001_STORYBOARD-FLOW_V01.jpg` | Storyboard dos 35 planos |
| `shots.json` | Os planos em dados: keyframes, duração, janela "usar", locação, personagens, fala e som |
| `KEYFRAMES/` | Os 32 keyframes aprovados, incluindo os 3 de fim (SH12, SH17, SH34B) |
| `PERSONAGENS/` | Os retratos e corpos realistas das quatro (para criar os personagens no Flow) e os figurinos de sexta |
| `LOCACAO/` | As quatro vistas vazias do salão (GERAL, CAVALETE, CAIXAS, CHÃO), a planta e a foto de 1928 |
| `TSBU_S01E03_FLOW_KF-MANIFEST_V01.md` | O registro dos keyframes, com SHA-256 |

## 3. G1: preparar o Flow antes de gerar

1. **Criar os quatro personagens** (os rostos sempre dos retratos realistas; os figurinos só pela roupa):
   - **CLAIRE:** `claire_REALISTA_retrato_V02.png` (rosto) + `claire_REALISTA_corpo_V02.png` (corpo e figurino L7).
   - **OLIVIA:** `olivia_REALISTA_retrato_V01.jpg` + `TSBU_S01E03_CO_SH07_KF_V01.png` (o mesmo rosto já usado no cold open). Na fábrica ela usa **coque** sob o capacete.
   - **MAYA:** `maya_REALISTA_retrato_V01.jpg` + `maya_REALISTA_corpo_V01.png`.
   - **JUNE:** `june_REALISTA_retrato_V02.png` + `june_REALISTA_corpo_V01.png`.
2. **Fotos de locação:** as quatro vistas de `LOCACAO/`. Cada prompt diz qual anexar (REF_GERAL, REF_CAVALETE, REF_CAIXAS, REF_CHAO).
3. **Keyframe como primeiro quadro, sempre.** Nos planos SH12, SH17 e SH34, o keyframe `_KF-END_` (ou o SH34B) vai como **último quadro**. Se o Flow não aceitar primeiro e último juntos, gere com o primeiro e confira o fim pela regra P-27.

## 4. Ordem de geração recomendada

1. **Os insertes sem rosto:** SH02, SH11, SH16, SH20, SH22, SH26, SH30, SH32. Testam as telas (o texto tem de ficar **idêntico** ao keyframe) e as mãos.
2. **Claire sozinha:** SH05, SH06, SH08, SH10, SH12B, SH15, SH18, SH21, SH24, SH25, SH31.
3. **Maya sozinha:** SH07, SH14, SH33. **June:** SH28.
4. **Olivia sozinha:** SH12, SH17, SH19, SH27, SH29 (os de fim de quadro por último).
5. **Os planos com várias:** SH03, SH04, SH09, SH13, SH34, SH01, SH23.

## 5. G2: o que conferir em cada take

- **Claire:** olhos castanhos; cabelo escuro até as pontas; franja; batom vinho; **um** colar com pingente vermelho; relógio de caixa **prateada** e pulseira **preta** no pulso **esquerdo**; **nenhum anel** (o ChatGPT pôs anéis duas vezes; o Flow pode pôr também); sem sardas.
- **Olivia:** olhos verde-avelã; a **pinta** abaixo do lábio, à direita da imagem; coque loiro-escuro; sem batom; **sem relógio**; aro dourado no anelar direito; tatuagem só no lado **interno** do antebraço esquerdo.
- **Maya:** cachos acobreados na altura da mandíbula, sem presilha; olhos verdes; relógio de couro marrom e anel no lado **esquerdo**; **nunca sorri**.
- **June:** suéter bordô, **nada verde**; crachá sem texto; o rosto do SH09 **nunca** aparece.
- **Capacetes:** todos brancos, **sem texto**. Dois capacetes em cima das caixas.
- **Geografia:** Claire e Maya à esquerda (Maya à direita de Claire), Olivia à direita, ~5 m entre elas. Claire olha para a direita, Olivia para a esquerda.
- **Salão:** chão de **tábuas escuras e foscas** (nunca concreto); sem feixe de sol; a lâmpada acesa à direita das caixas é a única luz quente.
- **Telas:** o texto exato do keyframe, letra por letra; nenhuma palavra nova.
- **Foto de 1928** no cavalete: a mesma do keyframe.
- **Emoção:** SH27 e SH29, os olhos brilham e **nenhuma lágrima cai**. SH12/SH17/SH34: o rosto **não muda** quando os olhos sobem.
- **Janela "usar"** com a ação certa no tempo certo.

**Notas de cor (já vistas nos keyframes):** SH01, SH12, SH17 e SH28 saíram com o fundo quente demais: esfriar o salão, manter o calor só perto das caixas. As tábuas brilham um pouco em alguns planos: tirar o brilho se parecer molhado. Nos planos a duas, se a caixa do relógio de Claire parecer dourada, corrigir na cor.

## 6. Som (quatro camadas, na montagem)

- **Diálogo:** 12 falas (Claire, Maya, June). **Olivia não fala na cena.** Vozes já escolhidas (P-21), inglês americano, registro de Nova York. Comédia rápida (~2,5 palavras/s); a fala da June no SH09 tem uma pausa antes de "Seven years ago."
- **Ambiência:** o salão grande: pombos nas vigas, eco, um tilintar de andaime ao longe, trânsito distante; perto de Olivia, o zumbido baixo da lâmpada.
- **Efeitos:** saltos na madeira (SH02); os copos de papel e o tênis da June (SH09); toques no vidro; o "whoosh" de enviar (SH16, SH21, SH25, SH29); a vibração do celular (SH17); o tique do relógio (SH32).
- **Música:** nenhuma na comédia. Uma única nota grave entra no SH26 e se apaga no SH28. Do SH09 ao SH13, quase silêncio.

## 7. Créditos (estimativa)

35 planos × 24 créditos = **840 créditos por rodada**. Com uma regeneração média nos planos com rosto, conte com **cerca de 1.500 créditos**. Nada de geração paga sem a autorização da Evelin.

## 8. O que voltar para mim

- Cada take com o nome `TSBU_S01E03_SC001_SH##_RAW_V##.mp4`.
- Os takes recusados também, com uma linha do motivo.
- Se o Flow aceitou ou não primeiro e último quadro juntos (SH12, SH17, SH34).
