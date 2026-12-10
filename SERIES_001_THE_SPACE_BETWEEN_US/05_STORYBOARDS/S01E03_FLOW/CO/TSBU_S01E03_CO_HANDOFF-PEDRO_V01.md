# TSBU · S01E03 · Cold open "Unpacked" · Entrega para o Pedro (teste do Google Flow) V01

> **Material de teste, não é decisão.** É o primeiro teste do EP03 no Flow (P-20), com Olivia realista (V158) e keyframes perfeitos (P-22). Bíblia: `00_ESTUDIO/10_FLOW-1.0_biblia-producao-google-flow.md`. Adaptação da série: `01_SERIES_BIBLE/flow-adaptacao-TSBU_V01.md`.

## 1. O que é a cena

Amanhecer de sexta-feira, 24 de outubro, céu encoberto e seco, 11 °C. Olivia não dormiu. No quarto alugado em que nunca desfez as malas, ela puxa de debaixo da cama a caixa de negativos, ergue uma tira contra a janela, olha um segundo a mais, guarda de volta e fica parada. Ninguém fala. Corte seco para o preto e a cartela "THE SPACE BETWEEN US".

O que a cena precisa entregar: **ela guardou tudo, e ainda não decidiu ficar**. O público nunca vê a imagem da tira.

## 2. O que vai no pacote

| Arquivo | O que é |
|---|---|
| `TSBU_S01E03_CO_FLOW-PROMPTS_V01.md` | Os 11 prompts do Flow, no modelo de 15 blocos, prontos para colar |
| `TSBU_S01E03_CO_ANIMATIC-FLOW_V01.mp4` | Animatic de 0:46 com as durações do corte |
| `TSBU_S01E03_CO_STORYBOARD-FLOW_V01.jpg` | Storyboard dos 11 planos |
| `KEYFRAMES/` | Os 10 keyframes aprovados (SH01–SH09, SH04B, SH11) |
| `REFERENCIAS/` | P03 (retrato realista de Olivia), P04 (ângulos; **ignore o 4º painel**), F02 (figurino L1), O01 (a caixa e o filme) |
| `TSBU_S01E03_FLOW_KF-MANIFEST_V01.md` | O registro dos keyframes, com SHA-256 e o placar ChatGPT × Gemini |

## 3. G1: preparar o Flow antes de gerar

1. **Criar o personagem OLIVIA** no Flow com o P03 (rosto) e o F02 (corpo e roupa). Se o Flow pedir mais ângulos, use os três primeiros painéis do P04. O 4º painel tem o rosto de outra mulher.
2. **Foto de locação vazia, `LOC01_QUARTO-OLIVIA_AMANHECER`.** Ainda não existe. Proposta: tirar Olivia do keyframe SH01 no ChatGPT, com este pedido, e eu avalio antes de usar:

   ```
   EDIT THIS EXACT IMAGE. Remove the woman completely: the iron bed is empty, its white sheets slightly rumpled where someone sat. Keep everything else exactly the same: the door frame, the two open suitcases, the chair with the jacket, the radiator, the window, the roller blind, the fire escape, the cold overcast light, the framing.
   ```

   Enquanto ela não existir, gere só com o personagem e o REF.
3. **Teste que decide o método (P31):** o Flow aceita o keyframe como **primeiro quadro**? Faça o SH02 (sem rosto, o mais simples) das duas formas: keyframe como primeiro quadro e keyframe como imagem de referência. Anote qual segura melhor a imagem aprovada. O resultado vale para o episódio inteiro.

## 4. Ordem de geração recomendada

1. **SH02** (o teste do método; sem rosto).
2. **SH04, SH05, SH09, SH10** (mãos e caixa; testam o filme e os adesivos).
3. **SH01, SH03, SH06, SH11** (Olivia de corpo e de perfil).
4. **SH07, SH08** (os closes; os mais difíceis de identidade, deixe para quando o personagem estiver acertado).

## 5. G2: o que conferir em cada take

Antes de mandar, confira, e eu aprovo cada take:

- **Identidade:** o rosto do P03; olhos verde-avelã; **uma pinta abaixo do lábio, do lado esquerdo dela** (à direita da imagem); sardas; cabelo loiro escuro solto; sem batom; sem relógio.
- **Mãos:** finas, de 33 anos. O Flow, como o ChatGPT, tende a envelhecer as mãos.
- **Tatuagem:** só no lado **interno** do antebraço esquerdo, e só quando esse lado aparece.
- **O filme:** quadros **quadrados**, **sem furos**, base **laranja**, imagem **ilegível**. Nunca 35 mm.
- **A caixa:** os adesivos do SH04; só LISBON, DETROIT e MANILA legíveis, escritos certo.
- **O quarto:** paredes vazias; a janela escura com a persiana de rolo e a escada de incêndio; o aquecedor.
- **Clima:** céu cinza e **seco**. Nada de chuva, sol, céu rosa ou lâmpada acesa.
- **Nada de equipamento** de filmagem, legenda ou texto na tela.
- **Emoção:** no SH07, os olhos enchem e **nenhuma lágrima cai**.
- **A janela "usar"** do take tem a ação certa no tempo certo.

## 6. Som (quatro camadas, na montagem)

- **Diálogo:** nenhum.
- **Ambiência:** a cidade acordando ao longe; o tom de um prédio antigo de madrugada; o aquecedor estalando.
- **Efeitos:** o metal da caixa arrastando no assoalho (SH03); a trava de latão e a tampa (SH04, SH10); o papel dos envelopes (SH05, SH06, SH09); a respiração dela (SH01, SH07, SH11).
- **Música:** nenhuma. O silêncio é a cena. Depois do SH11, 1 s de preto, a cartela.

## 7. Créditos (estimativa)

11 planos × 24 créditos = **264 créditos por rodada**. Com o teste do SH02 em dois métodos e uma regeneração média por plano, conte com **cerca de 550 créditos**. Nada de geração paga sem a sua autorização, Evelin.

## 8. O que voltar para mim

- Cada take com o nome `TSBU_S01E03_CO_SH##_RAW_V##.mp4`.
- O resultado do teste do primeiro quadro (SH02).
- Os takes recusados também, com uma linha do motivo: eles entram no placar e nas lições do Flow.
