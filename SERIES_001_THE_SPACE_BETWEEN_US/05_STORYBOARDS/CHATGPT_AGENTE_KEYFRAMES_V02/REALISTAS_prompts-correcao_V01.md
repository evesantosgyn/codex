> **No pacote do ChatGPT:** `claire_REALISTA_retrato_V01.jpg` = **P01**, `claire_REALISTA_angulos_V01.jpg` = **P02**, `olivia_REALISTA_retrato_V01.jpg` = **P03**, `olivia_REALISTA_angulos_V01.jpg` = **P04**, Maya **P05/P06**, June **P07/P08** (pasta `IMAGENS/1_PERSONAGENS/`). Figurinos F01–F04; sete anos atrás S01–S05.

# Versões realistas: prompts de correção (V158)

> **Para quê:** fechar o **pacote de referência realista** de cada personagem, a base dos keyframes perfeitos (P-22) e da personagem do Flow (retrato de frente + corpo inteiro). Vale a partir do EP03 (P-25, P-26).
> **Regras:**
> - **um rosto por chat** no ChatGPT;
> - cada edição muda **só** o que está pedido;
> - se o rosto mudar, a imagem é recusada e a edição refeita a partir da original;
> - cada imagem é aprovada por Evelin antes da seguinte.
>
> **Nomes ao salvar:** `<nome>_REALISTA_<tipo>_V02.png` (retrato, angulos, corpo, 7anos).

## Chat A: Claire (anexar `claire_REALISTA_retrato_V01.jpg` e `claire_REALISTA_angulos_V01.jpg`)

**A1. Retrato: o cabelo e o colar**
```
Edit this image (the attached portrait). Keep her face EXACTLY the same: every feature, the skin texture, the eyes, the eyebrows, the bangs, the expression, the lipstick, the light and the grey background. Change only two things:
1) Her hair: one uniform deep dark brown from the roots all the way to the ends. Remove every caramel, copper or auburn highlight; no balayage, no lighter ends. Keep the same waves and length.
2) The necklace: ONE thin gold chain with ONE small dark-red pendant, resting just below the collarbone. Remove the second chain.
```
Conferir: as pontas do cabelo continuam escuras (sem reflexo cobre), há só um colar com o pingente vermelho-escuro, e o rosto é idêntico.

**A2. Ângulos: as mesmas duas correções**
```
Edit this image (the four-angle sheet: front, three-quarter, profile, back). Keep the woman, her face, her bangs, her black blazer, the poses and the grey background EXACTLY the same in all four panels. Change only: 1) her hair is one uniform deep dark brown all the way to the ends in every panel, with no caramel or copper highlights; 2) in the panels where her neck shows, ONE thin gold chain with ONE small dark-red pendant, no second chain.
```

**A3. Corpo inteiro no look do EP03 (L7)**: anexar o A1 aprovado.
```
Full-body photograph of the same woman as the attached portrait: the same face, the same curtain bangs, the same deep dark brown wavy hair worn loose, the same wine-red lipstick. Standing, facing the camera, relaxed, arms down, against the same plain grey studio wall, the same soft neutral studio light, photorealistic, real skin texture. Wardrobe: a dark-red silk blouse with a soft high neck; black tailored trousers; a black leather belt; black block-heel ankle boots; a long charcoal wool coat worn open. Accessories: small gold hoops; ONE thin gold chain with ONE small dark-red pendant over the blouse; a white-dial watch with a black leather strap on her LEFT wrist only; NO rings. 1.65 m, slim and athletic. Full figure from head to boots in the frame, vertical image.
```
Conferir: o mesmo rosto do retrato, o relógio no pulso **esquerdo** (a mão à direita da imagem, porque ela está de frente), nenhum anel, um colar só, o cabelo escuro até as pontas.

**A4. Sete anos atrás (28 anos, sem franja)**: anexar o A1 aprovado.
```
Edit this image: the same woman seven years younger, 28. Keep her face, her eyes, her eyebrows and her expression; make her skin a little younger and smoother but still real, with pores. Her hair: deep dark brown, long and wavy, with NO bangs: the hair is parted and the forehead is clear. Keep the background and the light.
```
Conferir: sem franja, a testa à mostra, a mesma mulher (V145–V149).

## Chat B: Olivia (anexar `olivia_REALISTA_retrato_V01.jpg` e `olivia_REALISTA_angulos_V01.jpg`)

**B1. Corpo inteiro com o mesmo rosto**

O 4º painel da folha de ângulos tem o rosto de outra mulher. Gerar um corpo inteiro novo, no look do EP03 (L1), a partir do retrato:
```
Full-body photograph of the same woman as the attached portrait: EXACTLY the same face (the same eyes, nose, mouth, freckles and the ONE small beauty mark below her lower lip on HER LEFT side, which is the right side of the image when she faces the camera), the same dark-blond wavy hair with darker roots, here pulled into a messy bun with loose strands. Standing, facing the camera, relaxed, against the same plain grey studio wall, the same soft neutral studio light, photorealistic, real skin texture. Wardrobe: an olive-green utility shirt worn open, sleeves rolled to the forearm, over a black tank top; dark cargo pants; worn brown combat boots; a green canvas camera bag with leather straps across her body. Her inner LEFT forearm shows a small fine-line camera tattoo. Small gold hoops, thin layered gold necklaces. NO watch. 1.70 m, slim and athletic. Full figure from head to boots in the frame, vertical image.
```
Conferir: o rosto **é o do retrato** (compare o nariz e o queixo); a pinta do lado esquerdo dela; a tatuagem no antebraço **esquerdo** (à direita da imagem); nenhum relógio; camisa **verde-oliva** (não caqui).

**B2. Ângulos: trocar o 4º painel**: anexar a folha de ângulos e o B1 aprovado.
```
Edit this image (the four-panel sheet). Keep panels 1, 2 and 3 EXACTLY as they are. Replace only panel 4 (the full-body panel on the right) with the attached full-body photograph of the same woman, at the same size and position, against the same grey wall.
```

**B3. Sete anos atrás (26 anos, cabelo mais longo)**: anexar o retrato.
```
Edit this image: the same woman seven years younger, 26. Keep her face, her eyes, her freckles and the ONE beauty mark below her lower lip on HER LEFT side; make her skin a little younger but still real, with pores. Her dark-blond wavy hair is LONGER than today, falling well below the shoulders. Keep the background and the light.
```

**Nota sobre o rosto de Olivia (P09):** ela foi aprovada por Evelin. Se em qualquer edição o rosto se aproximar ainda mais de um rosto real conhecido, a imagem é recusada.

## Chat C: Maya e Chat D: June (depois de Claire e Olivia)

- **Maya:** é preciso um corpo inteiro no look do EP03, com o anel dourado liso e o relógio de couro marrom no pulso esquerdo. O cabelo fica como na versão realista, ondulado e acobreado na altura da mandíbula, e isso passa a ser o cânone.
- **June:** a correção é refazer o retrato e os looks **sem verde-oliva** (o verde-oliva é de Olivia). Os prompts serão escritos quando Claire e Olivia estiverem fechadas.
