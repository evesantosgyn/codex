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

O registro de todos os keyframes, com SHA-256, está em `05_STORYBOARDS/S01E03_FLOW/TSBU_S01E03_FLOW_KF-MANIFEST_V01.md`. Os pacotes de cada cena ficam em `05_STORYBOARDS/S01E03_FLOW/SC00X/`.

## O que falta no EP03

1. **SC007** (17 planos, N50, a porta de vidro do escritório).
2. **SC008** (12 planos, N51).
3. **SC009** (23 planos, N52, a última mensagem de Olivia sete anos atrás: lembrança).
4. **Cenas extras** "Morning Light" (depois da SC007) e "Eight Minutes" (depois da SC009): entram no episódio original **só no corte ORIGINAL** (N71); os planos UNCUT_ONLY ficam para depois. Figurinos (V143) e cor das lembranças (V144).

As decupagens aprovadas dessas cenas estão em `05_STORYBOARDS/S01E03_SC007/` a `S01E03_SC009/` e `S01E03_UNCUT/`. Os keyframes antigos dessas cenas têm os **rostos antigos**: servem só como guia de composição, nunca como referência de rosto.

## Como trabalhamos (resumo prático)

- **Gerador de imagens:** **Gemini** (os créditos do ChatGPT acabaram). Um rosto por chat. Chat novo quando ele ignorar uma correção.
- **Referências de rosto que funcionam no Gemini:** os retratos realistas e os keyframes realistas já aprovados (Maya: `TSBU_S01E03_SC002_SH05_KF_V01.png`; June: `TSBU_S01E03_SC002_SH06_KF_V01.png`; Claire e Olivia: os closes aprovados da SC003, como `TSBU_S01E03_SC003_SH05_KF_V01.png`, `SH11`, `SH03`, `SH10` e `SH26`).
- **Nome dos novos keyframes realistas** de cenas que já tinham keyframes antigos: `_V04` (como na SC005).
- **Retoques comuns:** recortar para 16:9, desfocar quem está em primeiro plano, atenuar sardas em Claire, corrigir íris de Claire para castanho, corrigir a cor da pulseira de relógio.
- **Decisões de eixo recentes:** V171 (escritório), V182 (o escritório à noite, as duas de frente para o vidro), V185 (o refletor do salão apagado na SC007), V178 (SC004 SH17 por cima do ombro de Maya), V180 (SC005 SH13 espelhado).
- **Pendência aberta relevante:** P39 (o fundo da foto de Claire aos 28: o roteiro fala de cozinha e janela, a foto aprovada tem um bar).

## Próximo passo combinado

Gerar os **keyframes da SC007** no Gemini pelo pacote `05_STORYBOARDS/S01E03_FLOW/SC007/TSBU_S01E03_SC007_PACOTE-GEMINI_V01.md` (14 keyframes V04 em 4 chats, a partir dos keyframes aprovados da SC006), começando pelo Chat 1, SH01.
