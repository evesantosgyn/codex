# TSBU · Estado atual da produção (13/12/2026)

> Foto do momento em que o projeto foi criado. Para o que veio depois, confira o `registro-decisoes.md` no GitHub (a última decisão aqui é a **V181**).

## Onde a série está

- **EP01 (piloto):** gerado e montado (11:27). Não será refeito (V70).
- **EP02 "Familiar Strangers":** pré-produção completa no motor antigo. **Não será refeito** (P-26).
- **EP03 "The Things We Kept":** roteiro V1 aprovado e travado para produção. **Recomeçou no Google Flow** com as versões realistas das personagens (V158) e keyframes perfeitos (P-22).
- **EP04 "Almost":** roteiro V1.1 aprovado, desenvolvimento visual completo. Ainda não entrou no Flow.

## EP03 no Flow: o que está pronto

| Cena | Keyframes | Pacote do Pedro | Decisão |
|---|---|---|---|
| Cold open | completos | entregue | — |
| SC001 | completos (ChatGPT) | entregue | — |
| SC002 | completos (ChatGPT) | entregue | — |
| SC003 "Light Table" | 23 aprovados | 30 planos, 83,5 s | V177 |
| SC004 "Three Frames" | 10 (8 novos, 6 do Gemini) | 17 planos, 45,5 s | V179 |
| SC005 "Whose Story" | 9 (8 novos V04 do Gemini + SH17 da SC004) | 15 planos, 37 s | V181 |
| SC006 "The Last Strip" | 23 V04 (Gemini e ChatGPT, feitos no Projeto) + foto e negativo de Claire aos 28 dormindo (V183) | 33 planos, 93,5 s | V182, V184 |
| SC007 "Left Behind" | 15 (14 novos V04 do Gemini + SH29 da SC006) | 17 planos, 48 s | V185, V186 |
| SC007_UC01 "Morning Light" (corte ORIGINAL) | 8 V01 (Gemini; SH09 montado com a V183) | 8 planos, 36 s | V188, V189 |
| SC008 "You Left One" | 8 V04 (Gemini e ChatGPT, com retoques) | 12 planos, 33 s, 8 gerações | V190 |
| SC009 "Delivered" | 19 (15 V04/V05 novos ou retocados; 4 antigos sem rosto) | 23 planos, 71 s, 19 gerações | V191 |

O registro de todos os keyframes, com SHA-256, está em `05_STORYBOARDS/S01E03_FLOW/TSBU_S01E03_FLOW_KF-MANIFEST_V01.md`. Os pacotes de cada cena ficam em `05_STORYBOARDS/S01E03_FLOW/SC00X/`.

## O que falta no EP03

1. **Os 4 planos UNCUT de "Morning Light"** (SH03–SH06, N73): as duas na cama com o lençol entre elas, a mecha tirada do rosto de Claire (com a tatuagem), o beijo no ombro de Claire dormindo e Claire em sono profundo; depois, o pacote UNCUT da cena (12 planos, ~58 s). "Eight Minutes" está pronta, integral com a UNCUT (V192). Figurinos (V143) e cor das lembranças (V144).

As decupagens aprovadas dessas cenas estão em `05_STORYBOARDS/S01E03_UNCUT/`. Os keyframes antigos dessas cenas têm os **rostos antigos**: servem só como guia de composição, nunca como referência de rosto.

## Como trabalhamos (resumo prático)

- **Gerador de imagens:** **Gemini** (os créditos do ChatGPT acabaram). Um rosto por chat. Chat novo quando ele ignorar uma correção.
- **Referências de rosto que funcionam no Gemini:** os retratos realistas e os keyframes realistas já aprovados (Maya: `TSBU_S01E03_SC002_SH05_KF_V01.png`; June: `TSBU_S01E03_SC002_SH06_KF_V01.png`; Claire e Olivia: os closes aprovados da SC003, como `TSBU_S01E03_SC003_SH05_KF_V01.png`, `SH11`, `SH03`, `SH10` e `SH26`). **Lembranças:** Olivia aos 26 = `olivia_REALISTA_26-anos_V01.png` (V188); Claire aos 28 = `claire_REALISTA_28-anos_V01.png` (V174).
- **Nome dos novos keyframes realistas** de cenas que já tinham keyframes antigos: `_V04` (como na SC005).
- **Retoques comuns:** recortar para 16:9, desfocar quem está em primeiro plano, atenuar sardas em Claire, corrigir íris de Claire para castanho, corrigir a cor da pulseira de relógio.
- **Decisões de eixo recentes:** V171 (escritório), V182 (o escritório à noite, as duas de frente para o vidro), V185 (o refletor do salão apagado na SC007), V178 (SC004 SH17 por cima do ombro de Maya), V180 (SC005 SH13 espelhado).
- **Pendência aberta relevante:** P39 (o fundo da foto de Claire aos 28: o roteiro fala de cozinha e janela, a foto aprovada tem um bar).

## Próximo passo combinado

"Eight Minutes" (SC009_UC01) está pronta e aprovada (V192): pacote do Flow em `05_STORYBOARDS/S01E03_FLOW/SC009_UC01/`, UNCUT 219,5 s e ORIGINAL 75,0 s. Agora, os 4 planos UNCUT de **"Morning Light"** (SH03–SH06, N73), até o limite das ferramentas, e o pacote UNCUT da cena. Com ela, o EP03 inteiro fica com pacote do Flow.
