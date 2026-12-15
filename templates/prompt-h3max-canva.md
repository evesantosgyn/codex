# Adaptador de prompt • Canva H3 Max (via Codex) • V01

> **ARQUIVADO, NÃO ADOTADO (V187, 2026-12-15).** O motor da série continua sendo o Google Flow. Este material é só referência.


> **PROPOSTA, não é decisão.** Pelo HPS, os adaptadores por motor são do Pedro. Este fica ao lado de `prompt-flow-omni.md` e não muda o documento criativo neutro: a decupagem, os cards, os keyframes e as durações aprovadas continuam os mesmos.
> Fonte: o guia `00_ESTUDIO/11_H3MAX_canva/GUIA_HERFRAME_H3_MAX.md`, conferido em 2026-12-15 contra o guia que o Canva publica (`get-video-production-guide`, generic/h3max, revisão eb3579efe49e8db0de21d7fd). Reconsultar antes de cada cena.

## 1. O que muda em relação ao Flow

| | Flow (Omni) | H3 Max |
|---|---|---|
| Unidade de geração | 1 plano, 8 s | 1 **tomada** de 5 a 15 s com 1 a 5 planos e cortes reais |
| Keyframe | primeiro quadro (P-22) | **referência** por ID e papel. Não há primeiro quadro: o enquadramento pode desviar. |
| Rosto | o keyframe | papel `presenter`, **no máximo um por tomada** |
| Fala | por plano | até 40 palavras por tomada e 3 palavras/s por plano. A fala não cruza um corte e termina **3 s antes do fim**. |
| Música | não gera | o guia do Canva **acrescenta uma trilha** se o prompt não disser "No music" |
| Resolução | 720p/1080p | **768p** (1344 × 768): pede ampliação para 1080p na pós |

## 2. Como montar as tomadas a partir da decupagem
1. Agrupar os planos por **bloco dramático**: um bloco novo quando muda o objetivo da cena.
2. Dentro do bloco, juntar numa tomada os planos **do mesmo rosto**: um presenter por tomada. Os planos podem estar separados no corte; a montagem intercala.
3. Planos curtos demais (menos de 5 s) se juntam a outro do mesmo rosto, ou ganham uma sobra marcada para corte.
4. Dois planos com o **mesmo enquadramento**, um antes e outro depois de uma ação (a tira sozinha e as mãos pegando a tira), viram **um plano contínuo** que a montagem corta.
5. Fala: calcular palavras ÷ 3, somar respiração e pausas e reservar **3 s de sobra** no fim. A sobra não entra no corte.

## 3. Modelo do prompt (uma tomada)
```text
Scene [S01E0X_SCxxx], block [Bxx], take [Bxx-Txx]. [N] seconds, landscape 16:9.
Emotional turn: [trigger] leads to [visible reaction].
References: [ID (role) = what it fixes]; ...
Identity: [canon of each face present, hands and accessories; or "NO face appears in this take: ..."]. Identical in every frame and after every cut.
Place and light: [the location, the time, the only light sources; what is OFF].
Continuity: [screen positions, eyelines, hands, props at entry].
[a–b] s SHxx. [framing, lens, camera]. [one action]. [expression in words, never only the EXP code]. End: [visible end state].
Speaker and delivery: [name, English, cadence, breath]. Listener: [silent response].   (or)   Speech: nobody speaks; no voice-over, no dialogue, no whispered words.
Sound: [room tone, timed practical cues]. No music.
Exit: [last visible state].
No captions, subtitles, titles, watermarks or lettering anywhere in the frame.
```
Junto vai o JSON `HERFRAME editorial 1.0` (modelo `PLANO_H3.json`), com o prompt no campo `prompt` e as notas de montagem em `edit_note`.

## 4. Riscos e decisões pendentes
1. **Composição:** sem primeiro quadro, o H3 não garante o enquadramento do keyframe. O keyframe serve de referência de rosto (presenter), de lugar (scene) e de objeto (detail). Conferir a composição no G2.
2. **Duas pessoas na mesma tomada:** há um só presenter. A segunda pessoa só aparece de costas, desfocada ou pequena (como o SH07 da SC007). Um campo e contracampo com dois rostos nítidos vira duas tomadas.
3. **Mãos:** o guia do Canva conta como risco conhecido. Relógio, anel e qual mão segura o quê ficam escritos em todas as tomadas e são conferidos quadro a quadro.
4. **Voz:** com `on-camera`, o H3 gera a voz dele, que não é a voz escolhida (V115). Opções para o Pedro decidir:
   - (a) gerar `on-camera` pela boca sincronizada e converter a voz na pós;
   - (b) gerar sem fala e fazer o lip sync depois.
5. **Custo:** o custo por geração no Canva não está verificado aqui. O Pedro registra no piloto.
6. **Texto em tela, negativos legíveis e telas:** continuam como composição local na pós, como no Flow.
