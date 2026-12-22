# TSBU · S01E05 · SC001 "Unread" · Handoff para o Pedro · V01

**Pacote APROVADO (Evelin, 2026-12-22).** É a primeira cena do EP05, depois do cold open. Está salvo no Drive, na pasta do pacote da SC001 (`1fxywzpAh26N9MsU4kNUDmQBvXYhMoY_L`), com as subpastas `KEYFRAMES/` e `PERSONAGENS/`.

> Proposta, não é decisão até o G2. Os keyframes estão no manifesto `TSBU_S01E05_SC001_KF-MANIFEST_V01.md`: 11 novos, e o SH08 reaproveita o SH03. A decupagem é `05_STORYBOARDS/S01E05_SC001/TSBU_S01E05_SC001_DECUPAGEM-CINEMATOGRAFICA_V01.md` (N91). **Uma versão só (N87).**

## O que está no pacote

| Arquivo | Para quê |
|---|---|
| `TSBU_S01E05_SC001_DECUPAGEM-CINEMATOGRAFICA_V01.md` | A decupagem aprovada: a intenção, plano a plano, o som e as travas |
| `TSBU_S01E05_SC001_FLOW-PROMPTS_V01.md` | 12 gerações (G01–G12), um prompt literal por plano, com o que anexar e o trecho a usar |
| `shots.json` | As gerações e as durações |
| `TSBU_S01E05_SC001_STORYBOARD-FLOW_V01.jpg` | O storyboard |
| `TSBU_S01E05_SC001_ANIMATIC_V01.mp4` | A cena com os keyframes (40 s) |
| `TSBU_S01E05_SC001_KF-MANIFEST_V01.md` | Os keyframes, com SHA, origem e desvios aceitos |
| `TSBU_S01E05_SC001_KEYFRAMES-REALISTAS_V01.md` | Os prompts das imagens |
| `KEYFRAMES/` e `PERSONAGENS/` | Os 11 keyframes, o retrato de Claire hoje (V02) e o look de segunda (V212) |

## Como gerar (N76, N77)

1. Sempre em **frames para vídeo**, com o keyframe no **frame inicial**, **8 s**.
2. Nos planos com rosto, anexar também **o retrato de Claire hoje** (`claire_REALISTA_retrato_V02.png`): SH01, SH03, SH06, SH08, SH09 e SH11.
3. Nos inserts (SH02, SH04, SH05, SH07, SH10, SH12), **só o keyframe**.
4. **O SH08 usa o keyframe do SH03.** O prompt muda: no SH08 ela respira, não olha a tela.
5. Se o primeiro frame não for igual ao keyframe, ou o take tiver menos de 8 s, descartar.

## O texto da tela (V152)

Os inserts do celular têm texto que **não pode mudar** durante o take:
- **SH02 e SH04:** "7:02", "Monday", "Olivia", "Saturday, 7:48 PM", sem prévia da mensagem;
- **SH05 e SH07:** "Olivia", "Saturday 7:48 PM" e *"Not part of it. / All of it. / When you ask."*

Se o Flow trocar ou embaralhar alguma letra, use só o trecho em que o texto está certo. Se não houver trecho bom, segure o keyframe parado na montagem.

## Notas de edição (combinadas na aprovação dos keyframes)

- **SH07:** o polegar fica no ar, acima das teclas. **Nenhuma letra entra no campo.** Descarte o take se aparecer qualquer letra.
- **SH10:** os dedos encostam na carta e saem. **A carta não sai do bolso.** No keyframe, o bolso está do lado direito do corpo, como no EP04.
- **SH11:** com os olhos fechados, o gole pode parecer prazer. O gesto pedido é seco: ela bebe, pousa a xícara e pronto.
- **SH12:** a cozinha fica vazia. Os passos dela e a porta lá longe são **som da montagem**.

## Luz e cor

Segunda-feira, 27 de outubro, céu encoberto. **Luz cinza e fria** pela janela, sem sol e sem dourado, com os pendentes apagados. Cor fria e contida, grão leve. Nos inserts da tela, um brilho frio e fraco do celular. A câmera fica **parada** em todos os planos.

## Música

**Nenhuma.** O ato 1 não tem trilha. A primeira música do episódio entra na lágrima da SC004.

## Ritmo e som

- **SH01–SH03:** o zumbido da geladeira, a cidade abafada pelo vidro, a xícara no pires.
- **SH04–SH08:** **o toque do polegar no vidro**, depois silêncio. Nenhuma notificação toca. Nenhum clique de teclado. No SH08, **um fôlego**.
- **SH09–SH10:** o tecido do casaco e **o papel sob os dedos**.
- **SH11–SH12:** o gole, **a xícara no pires**, os passos se afastando, uma porta longe, e a geladeira de novo.

## Durações

As mesmas da decupagem. A cena tem **40 s** de imagem.

## Continuidade e desvios aceitos

- **Claire hoje (34):** franja, cabelo castanho-escuro ondulado e solto, batom vinho, argolas, **o pingente vermelho em gota**. O **relógio de mostrador branco e pulseira preta fica só no pulso esquerdo**. Sem anéis.
- **O look de segunda (V212):** casaco cinza-chumbo **abotoado**, gola alta preta de tricô fino, calça preta de alfaiataria. Vale da SC001 à SC005 e na SC008.
- **Ela não se senta. Não responde.**
- Desvios aceitos:
    - **SH01:** ela olha o café, não o celular. Há uma luzinha azul na cafeteira.
    - **SH02:** não aparece a barra de sinal e bateria.
    - **SH03 e SH06:** sardas muito leves.
    - **SH05:** o celular está um pouco mais em pé na mão do que no SH04.
    - **SH07:** as letras do teclado estão nítidas.
    - **SH10:** o bolso está do lado do EP04, não do lado que se entrevê no SH09.
    - **SH11:** a fruteira fica fora do quadro.

## QC (G2)

- [ ] Primeiro frame idêntico; 8 s
- [ ] Texto da tela exato do começo ao fim
- [ ] **Nenhuma letra digitada; nenhuma resposta enviada**
- [ ] A carta não sai do bolso; nada escrito à vista
- [ ] Relógio só no pulso esquerdo; sem anéis; franja
- [ ] Ninguém fala; nenhuma música gerada; nenhum som de notificação
- [ ] O rosto não muda durante o plano

**O que volta para a Evelin:** os takes candidatos com ID (`TSBU_S01E05_SC001_SH##_RAW_V##.mp4`), as observações de atuação e continuidade, e o corte da cena com timecode.
