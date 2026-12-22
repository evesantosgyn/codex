# TSBU · S01E04 · SC008 "The Announcement" · Handoff para o Pedro · V01

**Pacote APROVADO (Evelin, 2026-12-22).** É a última cena do EP04. Salvo no Drive na pasta do pacote da SC008 (`1ML_Nlolq4TJmUz3TjLUNC4ocTwnbR8Wi`), com `KEYFRAMES/` e `PERSONAGENS/`.

> Proposta, não é decisão até o G2. Os 13 keyframes estão no manifesto `TSBU_S01E04_SC008_KF-MANIFEST_V01.md` (12 novos e o SH21 da SC009 do EP03 reaproveitado no SH12). A decupagem é `05_STORYBOARDS/S01E04_SC008/TSBU_S01E04_SC008_DECUPAGEM-CINEMATOGRAFICA_V01.md` (N86).

## O que está no pacote

| Arquivo | Para quê |
|---|---|
| `TSBU_S01E04_SC008_DECUPAGEM-CINEMATOGRAFICA_V01.md` | A decupagem aprovada: a intenção, plano a plano, o som e as travas |
| `TSBU_S01E04_SC008_FLOW-PROMPTS_V01.md` | 15 gerações (G01–G15), um prompt literal por plano, com o que anexar e o trecho a usar |
| `shots.json` | As gerações e as durações |
| `TSBU_S01E04_SC008_STORYBOARD-FLOW_V01.jpg` | O storyboard |
| `TSBU_S01E04_SC008_ANIMATIC_V01.mp4` | A cena com os keyframes (53 s) e 3 s de preto no fim |
| `TSBU_S01E04_SC008_KF-MANIFEST_V01.md` | Os keyframes, com SHA, origem, retoques e desvios aceitos |
| `KEYFRAMES/` e `PERSONAGENS/` | Os 13 keyframes e o retrato realista de Claire |

## Como gerar (N76, N77)

1. Sempre em **frames para vídeo**, com o keyframe no **frame inicial**, **8 s**.
2. Planos com o rosto de Claire (SH01, SH04, SH05, SH09, SH11, SH14, SH15): anexar também `claire_REALISTA_retrato_V02.png`. Inserts e telas (SH02, SH03, SH06, SH07, SH08, SH10, SH12, SH13): **só o keyframe**.
3. Primeiro frame diferente do keyframe, ou take com menos de 8 s: descartar.
4. **Nenhuma fala.** A cena é muda: só o som do apartamento.

## Os textos de tela (a trava mais importante)

Não podem mudar uma letra em nenhum frame:
- SH06 e SH07: **Hollis Whitcombe**
- SH08: **Whitcombe Development Group names Claire Bennett, 28, lead architect of Harlow Yards.** e **May 6**
- SH10: **May 6** (sem ano)
- SH13: **7:48**, **Saturday** e **Olivia** (sem mensagem)

Se o Flow mexer em qualquer letra, usar o **próprio keyframe como plano parado** (com um leve push in na edição). As telas já estão certas nos keyframes.

## Keyframes reaproveitados

- **SH11 = SH09 (o close na luz do laptop):** o tempo longo, 5 s. *Maio. O mês em que Olivia foi embora.* Ela não se mexe.
- **SH14 = SH04 (o close na luz do abajur):** a luz fria do celular sobe no rosto por baixo; os olhos vão para o celular.
- **SH12 = o SH21 da SC009 do EP03:** a mesma parede que o público já viu, com o retângulo mais claro e o alfinete onde ficava a foto.

## Luz

Noite. O abajur quente é a luz principal; o resto do ateliê no escuro. Nos SH09/SH11 a luz fria do laptop; nas telas, o brilho branco-azulado com o reflexo do abajur no vidro. Igualar no grade o SH12 (do EP03, mais quente) com o SH01.

## Música (N86, V206)

**Nenhuma dentro da cena.** A trilha entra **no preto**, na última vibração do celular (fim do SH15), e leva para os créditos. O tema do fim do episódio fica com o Pedro.

## Ritmo e som

- **SH01–SH04:** Claire chega; a carta sai do casaco e vai para a mesa, ao lado da tira; os olhos nas duas coisas.
- **SH05–SH10, a busca:** o laptop, **as teclas**, o trackpad; os resultados; a foto e a legenda; **May 6**.
- **SH11–SH12:** o tempo longo; a parede com o espaço vazio.
- **SH13–SH15:** **a vibração do celular na madeira**; ela olha; **não abre**; a tela apaga sozinha → **CUT TO BLACK**.
- Foley: os passos (SH01); o forro do casaco e o papel (SH02–SH03); a tampa do laptop (SH05); as teclas (SH06); o trackpad (SH07); a vibração na madeira (SH13–SH15).

## Durações

Como na decupagem. Cena: **53 s** de imagem, mais o preto com a trilha.

## Continuidade e desvios aceitos

- **Claire:** franja, sem sardas, batom vinho, casaco cinza-chumbo **aberto**, suéter **marrom-chocolate**, argolas, o pingente vermelho em gota, **relógio só no pulso esquerdo**, **sem anéis**. **Os olhos secos a cena inteira.**
- **A mesa:** a foto emoldurada deitada (Claire aos 28 rindo), a tira de três negativos e a carta dobrada, lado a lado.
- Aceitos:
    - **SH01 e SH15:** o suéter retocado do vinho para o marrom-chocolate;
    - **SH05:** a foto da moldura desfocada (vinha com outra moça);
    - **SH03 e SH15:** a carta lê como papel pardo, e no SH15 como envelope fechado;
    - **SH07:** o rosto de Hollis um pouco mais comprido e a barba mais cheia que no retrato;
    - **SH08:** Claire sorri de boca fechada (na V202 mostra os dentes);
    - **SH13:** a carta cortada na borda do quadro.

## QC (G2)

- [ ] Primeiro frame idêntico; 8 s
- [ ] **Os textos de tela sem mudar uma letra**
- [ ] Claire **não toca no celular** e **não abre** a mensagem; a tela apaga sozinha no SH15
- [ ] Os olhos secos; nenhuma lágrima
- [ ] O suéter marrom-chocolate (não vinho); o casaco aberto
- [ ] Relógio só no pulso esquerdo; sem anéis
- [ ] O espaço vazio na parede continua vazio
- [ ] Nenhuma fala; nenhuma música gerada

**O que volta para a Evelin:** os takes candidatos com ID (`TSBU_S01E04_SC008_SH##_RAW_V##.mp4`), as observações de atuação e continuidade, e o corte da cena com timecode.