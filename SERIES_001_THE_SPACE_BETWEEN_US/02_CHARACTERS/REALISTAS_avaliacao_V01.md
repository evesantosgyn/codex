# Versões realistas das personagens principais: avaliação (P36)

> **Status:** PROPOSTO (2026-12-10). As imagens são de Evelin (Drive, pasta das personagens, criadas em 2026-12-10). Cópias no repositório, para referência:
> - `CLAIRE_BENNETT/claire_REALISTA_retrato_V01.jpg` e `claire_REALISTA_angulos_V01.jpg`
> - `OLIVIA_HAYES/olivia_REALISTA_retrato_V01.jpg` e `olivia_REALISTA_angulos_V01.jpg`
> - `MAYA_REED/maya_REALISTA_retrato_V01.jpg` e `maya_REALISTA_looks_V01.jpg`
> - `JUNE_PARK/june_REALISTA_retrato_V01.jpg` e `june_REALISTA_looks_V01.jpg`
>
> **O que está em jogo:** os rostos de Claire e Olivia estão TRAVADOS (V04, V05). A troca precisa de aprovação explícita e de registro.

## Leitura geral

As quatro imagens são **as mesmas mulheres**, agora em fotografia realista: o mesmo tipo de rosto, o mesmo cabelo, a mesma paleta e os mesmos looks das pranchas antigas. Pele com poros, sem retoque, luz de estúdio neutra, fundo cinza liso. É o material certo para a personagem do Flow (retrato de frente e corpo inteiro) e para os keyframes perfeitos (P-22).

## Personagem a personagem (contra o `identity_lock` das Character Bibles)

| | Bate com o cânone | Precisa de ajuste antes de travar |
|---|---|---|
| **Claire** | Olhos castanhos; franja cortina; sobrancelhas fortes e escuras; lábios cheios com batom vinho; argolas douradas pequenas; ondas longas; pele clara, sem sardas; ângulos de frente, 3/4, perfil e costas coerentes | **1.** As pontas do cabelo têm mechas claras, caramelo e acobreadas; o cânone diz "dark brown all the way to the ends (never copper or auburn)" e o gerador já errou isso antes. **2.** Dois colares finos em camadas; o cânone é um colar só, com um pingente vermelho-escuro (V83). **3.** Não há imagem de corpo inteiro (o Flow pede retrato e corpo inteiro), e o relógio no pulso esquerdo ainda não aparece |
| **Olivia** | Loiro-escuro com raiz escura; olhos verde-avelã; sardas leves; **uma pinta abaixo do lábio, do lado esquerdo dela** (direita da imagem), certo; argolas e colares finos em camadas; tatuagem no antebraço esquerdo, no corpo inteiro; sem relógio; bolsa de câmera de lona verde e coturno | **1.** O rosto do **corpo inteiro (4º painel) é de outra mulher**: rosto mais longo e fino, outro nariz. Para o Flow, o corpo inteiro precisa ser o mesmo rosto. **2.** A camisa é caqui; o L1 é verde-oliva (figurino, não identidade) |
| **Maya** | Cabelo castanho com reflexo acobreado, cacheado, curto; olhos verdes; sardas; argolas; colares finos; os cinco looks da prancha antiga (alfaiataria marrom, camisa preta, creme, verde-oliva, bordô) | O cabelo passou da altura do queixo para a mandíbula, mais ondulado que cacheado: aceitável, mas vira o novo cânone. Ela parece mais velha que os 34 anos do cânone, com marcas fortes na testa. O anel liso e o relógio de couro marrom não aparecem |
| **June** | Cabelo preto liso com camadas, na clavícula; olhos castanho-escuros; sardas sutis; mandíbula marcada; argolas; crachá no cordão preto | **Verde-oliva no retrato e em dois looks** (jaqueta, calça cargo e suéter), e o cânone proíbe: é a cor de Olivia. É o mesmo erro da prancha antiga, que a Bíblia de June já registra |

## Pontos que valem para todas

1. **Semelhança com pessoas reais (P09).** O realismo aumenta a semelhança com rostos reais. Os rostos de Claire e Olivia foram verificados por Evelin em 2026-11-12, nas versões ilustradas. As versões realistas precisam da mesma verificação. A de **Olivia** em especial: o rosto parece muito com o de uma pessoa real conhecida. Pelo `CLAUDE.md`, um rosto canônico não pode reproduzir uma pessoa real identificável. Recomendo comparar com cuidado e, se a semelhança se confirmar, afastar o rosto (proporção do nariz, do queixo, distância dos olhos) antes de travar.
2. **O EP01 já montado** (V70, não será refeito) fica com os rostos antigos. As versões realistas são as mesmas mulheres, então a diferença é de acabamento, não de identidade, mas ela aparece na passagem do EP01 para o EP02.
3. **Os keyframes aprovados do EP02 ao EP04** foram feitos com os rostos antigos. Pelas P-22 e P-25, eles serão refeitos (o EP03 recomeça), agora a partir destas imagens.
4. **As Character Bibles** ganham as imagens novas como referência principal (`references` com SHA-256), e as pranchas de expressão continuam valendo como **direção de atuação**. Refazer as 158 expressões no rosto novo só se Evelin quiser.

## Proposta de próximos passos

1. Evelin decide os ajustes de cada personagem (a coluna da direita) e a verificação de semelhança.
2. Os ajustes são feitos como edição das imagens (um rosto por chat) até virarem o **pacote de referência realista** de cada uma:
   - o retrato de frente;
   - o corpo inteiro no look principal, com o mesmo rosto;
   - os ângulos;
   - para Claire e Olivia, também a versão de sete anos atrás.
3. Com a aprovação, registro a troca (V-nova), atualizo `continuidade.yaml` e as Character Bibles e crio as personagens no Flow.
