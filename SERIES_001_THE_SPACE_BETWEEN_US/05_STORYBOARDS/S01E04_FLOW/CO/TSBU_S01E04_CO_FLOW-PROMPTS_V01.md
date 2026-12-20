# TSBU · S01E04 · Cold Open "Two Seconds" · Prompts do Flow (Omni) V01

> Proposta, não é decisão até o G2. Dois cortes (N53): **UNCUT** e **ORIGINAL**. Um prompt por geração, literal (P-28). Regras: N75 e **N78** (beijo com entrega física, em quatro fases), **N76** (só o keyframe como frame inicial), **N77** (linguagem neutra e fotográfica).

> **Como gerar (N76):** sempre no modo **frames para vídeo**, com o keyframe no campo do **frame inicial**, nunca como ingrediente, e duração **8 s**. Nos planos com rosto, anexar também o retrato realista da personagem. Nos planos de mãos e corpo, anexar **só o keyframe**. **Conferir o primeiro frame de cada take:** se não for idêntico ao keyframe, ou se vier com menos de 8 s, descartar na hora. O que o Flow recusar fica com o Pedro, sem contorno (P-24).

> **Mudanças de duração em relação à decupagem (proposta, N78):** o beijo do **SH06** passa de 4 s para **8 s** (as quatro fases da N78 precisam do take inteiro). O **SH20** fica em **8 s** (a decupagem pede 10 s; se quiser os 10, o Pedro estende com o Extend do Flow). O **SH22** ganha os 2 s de pausa da decupagem (5 s).

**22 gerações.** Duração no corte: **UNCUT 106.0 s** · **ORIGINAL 41.0 s**.

| Geração | Primeiro quadro | Classe | Personagens | Cortes (usar) |
|---|---|---|---|---|
| G01 | `TSBU_S01E04_CO_SH01_KF_V02.png` | COMMON | — (sem rosto) | SH01 0,0–3,0 s |
| G02 | `TSBU_S01E04_CO_SH02_KF_V02.png` | COMMON | — (sem rosto) | SH02 0,0–3,0 s |
| G03 | `TSBU_S01E04_CO_SH03_KF_V02.png` | COMMON | CLAIRE (today, 35) | SH03 0,0–3,0 s |
| G04 | `TSBU_S01E04_CO_SH04_KF_V02.png` | COMMON | OLIVIA (today, 33) | SH04 0,0–3,0 s |
| G05 | `TSBU_S01E04_CO_SH05_KF_V02.png` | COMMON | CLAIRE (today, 35), OLIVIA (today, 33) | SH05 0,0–3,0 s |
| G06 | `TSBU_S01E04_CO_SH06_KF_V02.png` | COMMON | CLAIRE (today, 35), OLIVIA (today, 33) | SH06 0,0–8,0 s |
| G07 | `TSBU_S01E04_CO_SH07_KF_V02.png` | COMMON | CLAIRE (today, 35), OLIVIA (today, 33) | SH07 0,0–3,0 s; SH08 3,0–5,0 s (ALT_ORIGINAL) |
| G08 | `TSBU_S01E04_CO_SH09_KF_V02.png` | UNCUT_ONLY | CLAIRE (today, 35), OLIVIA (today, 33) | SH09 0,0–6,0 s |
| G09 | `TSBU_S01E04_CO_SH10_KF_V02.png` | UNCUT_ONLY | — (sem rosto) | SH10 0,0–4,0 s |
| G10 | `TSBU_S01E04_CO_SH11_KF_V02.png` | UNCUT_ONLY | OLIVIA (today, 33) | SH11 0,0–5,0 s |
| G11 | `TSBU_S01E04_CO_SH12_KF_V02.png` | UNCUT_ONLY | CLAIRE (today, 35), OLIVIA (today, 33) | SH12 0,0–6,0 s |
| G12 | `TSBU_S01E04_CO_SH13_KF_V02.png` | UNCUT_ONLY | — (sem rosto) | SH13 0,0–5,0 s |
| G13 | `TSBU_S01E04_CO_SH14_KF_V02.png` | UNCUT_ONLY | — (sem rosto) | SH14 0,0–5,0 s |
| G14 | `TSBU_S01E04_CO_SH15_KF_V02.png` | UNCUT_ONLY | CLAIRE (today, 35), OLIVIA (today, 33) | SH15 0,0–6,0 s |
| G15 | `TSBU_S01E04_CO_SH16_KF_V02.png` | UNCUT_ONLY | — (sem rosto) | SH16 0,0–5,0 s |
| G16 | `TSBU_S01E04_CO_SH17_KF_V02.png` | UNCUT_ONLY | CLAIRE (today, 35), OLIVIA (today, 33) | SH17 0,0–5,0 s |
| G17 | `TSBU_S01E04_CO_SH18_KF_V02.png` | UNCUT_ONLY | CLAIRE (today, 35) | SH18 0,0–6,0 s |
| G18 | `TSBU_S01E04_CO_SH19_KF_V02.png` | UNCUT_ONLY | — (sem rosto) | SH19 0,0–6,0 s |
| G19 | `TSBU_S01E04_CO_SH20_KF_V02.png` | UNCUT_ONLY | CLAIRE (today, 35), OLIVIA (today, 33) | SH20 0,0–8,0 s |
| G20 | `TSBU_S01E04_CO_SH21_KF_V02.png` | COMMON | CLAIRE (today, 35, waking) | SH21 0,0–4,0 s |
| G21 | `TSBU_S01E04_CO_SH22_KF_V01.png` | COMMON | — (sem rosto) | SH22 0,0–5,0 s |
| G22 | `TSBU_S01E04_CO_SH23_KF_V02.png` | COMMON | CLAIRE (today, 35, waking) | SH23 0,0–4,0 s |

## G01 · SH01 · As duas mãos no vidro: a de Olivia sobre a de Claire, e não sai (COMMON)

- **Anexar:** REF_SH01 = `TSBU_S01E04_CO_SH01_KF_V02.png` como **frame inicial** (só o keyframe, N76)
- **Cortes:** SH01 · 3.0 s · usar 0,0–3,0 s
- **Conferir (G2):** primeiro frame idêntico ao keyframe; 8 s.

```
Generate one video: exactly 8 seconds, 16:9, with Omni, using the reference frame REF_SH01 as the FIRST FRAME, EXACTLY as it is: same framing, same people, same hands, same sides. Do not edit, mirror, widen or redraw the image. Use the prompt below EXACTLY as written; do not add, change or improve anything.

CONTINUITY: The Space Between Us, episode 4, cold open "Two Seconds". The night after Claire's hand stayed under Olivia's on the light table for two seconds and she pulled it away, Claire dreams the touch again: this time Olivia's hand stays, Claire turns hers over, looks at Olivia without looking away and draws her into a kiss; the dream answers what she did not say. Then she wakes up alone on Saturday morning. This shot (SH01) is THE DREAM.
SHOT: 100mm macro on a locked tripod, from above; the camera does not move. No zoom, no cut.
COMPOSITION: Exactly the first frame: the glowing glass of the light table, a strip of film negative and a black loupe at the LEFT; Claire's RIGHT hand (dark-red silk cuff) flat on the glass; Olivia's LEFT hand (olive-green sleeve) resting over it, from the top-right.
WHO IS IN THE FRAME: hands only, framed below the faces. Nobody else.
EXPRESSION: —
PERFORMANCE, SECOND BY SECOND:
- 0.0-1.0 s: the two hands rest still on the glowing glass; Olivia's hand lies over Claire's.
- 1.0-2.0 s: still; Olivia's fingers press very lightly, the hand does not leave.
- 2.0-3.0 s: still; the hand stays.
- 3.0-8.0 s: hold: the two hands together on the glass, unchanged.
LAST FRAME: The same framing; Olivia's hand still resting over Claire's.
WHAT NEVER HAPPENS: Olivia's hand never lifts or slides away. Claire's hand does not move yet. No third hand. The loupe and the film strip stay in place. No text appears. No cut, no zoom.
DIALOGUE: none. Nobody speaks.
SETTING: A DREAM. Only one thing exists: a large light table, its frosted glass top glowing warm amber from below, in a brushed-steel frame. Everything else is pure black: no walls, no room, no windows. Claire is on the LEFT side of the table, Olivia on the RIGHT.
LIGHT: Only the warm amber glow of the light table, coming from below and lighting faces, hands and silk from underneath; deep black everywhere else.
COLOR AND TEXTURE: Cinematic 35mm film look, fine grain, warm amber dream color, deep blacks. No graphic effects, no text.
SOUND: Only the soft hum of the light table. No music generated.
AVOID: a redrawn, mirrored or edited first frame, a polite or quick kiss, stiff bodies, arms hanging at the sides, a space between their bodies in a kiss, pulling apart, copper hair on Claire, freckles on Claire, rings on Claire, a watch on Olivia, a second mole on Olivia, the tattoo on the wrong arm, walls, windows or any room around the table, readable text or brands, extra people, music, any change of face during the shot, any cut or zoom not written.
```

## G02 · SH02 · A mão de Claire vira por baixo; palma com palma (COMMON)

- **Anexar:** REF_SH02 = `TSBU_S01E04_CO_SH02_KF_V02.png` como **frame inicial** (só o keyframe, N76)
- **Cortes:** SH02 · 3.0 s · usar 0,0–3,0 s
- **Conferir (G2):** primeiro frame idêntico ao keyframe; 8 s.

```
Generate one video: exactly 8 seconds, 16:9, with Omni, using the reference frame REF_SH02 as the FIRST FRAME, EXACTLY as it is: same framing, same people, same hands, same sides. Do not edit, mirror, widen or redraw the image. Use the prompt below EXACTLY as written; do not add, change or improve anything.

CONTINUITY: The Space Between Us, episode 4, cold open "Two Seconds". The night after Claire's hand stayed under Olivia's on the light table for two seconds and she pulled it away, Claire dreams the touch again: this time Olivia's hand stays, Claire turns hers over, looks at Olivia without looking away and draws her into a kiss; the dream answers what she did not say. Then she wakes up alone on Saturday morning. This shot (SH02) is THE DREAM.
SHOT: 100mm macro on a locked tripod, from above; the camera does not move. No zoom, no cut.
COMPOSITION: Exactly the first frame: the glowing glass, the loupe and the film strip at the LEFT; Claire's RIGHT hand (dark-red silk cuff) turned palm up on the glass; Olivia's LEFT hand (olive-green sleeve) coming down into it from the top-right.
WHO IS IN THE FRAME: hands only, framed below the faces. Nobody else.
EXPRESSION: —
PERFORMANCE, SECOND BY SECOND:
- 0.0-1.0 s: Claire's open palm waits on the glass; Olivia's hand settles into it.
- 1.0-2.5 s: palm against palm; Claire's fingers close slowly around Olivia's hand.
- 2.5-4.0 s: Olivia's fingers close too; the hands hold each other.
- 4.0-8.0 s: hold: the clasped hands still on the glowing glass.
LAST FRAME: The two hands clasped palm to palm on the glass.
WHAT NEVER HAPPENS: The hands never let go. No third hand. No rings, no watch on these two hands. No text appears. No cut, no zoom.
DIALOGUE: none. Nobody speaks.
SETTING: A DREAM. Only one thing exists: a large light table, its frosted glass top glowing warm amber from below, in a brushed-steel frame. Everything else is pure black: no walls, no room, no windows. Claire is on the LEFT side of the table, Olivia on the RIGHT.
LIGHT: Only the warm amber glow of the light table, coming from below and lighting faces, hands and silk from underneath; deep black everywhere else.
COLOR AND TEXTURE: Cinematic 35mm film look, fine grain, warm amber dream color, deep blacks. No graphic effects, no text.
SOUND: Skin on glass; the hum of the light table. (Music enters here, in post.) No music generated.
AVOID: a redrawn, mirrored or edited first frame, a polite or quick kiss, stiff bodies, arms hanging at the sides, a space between their bodies in a kiss, pulling apart, copper hair on Claire, freckles on Claire, rings on Claire, a watch on Olivia, a second mole on Olivia, the tattoo on the wrong arm, walls, windows or any room around the table, readable text or brands, extra people, music, any change of face during the shot, any cut or zoom not written.
```

## G03 · SH03 · Claire levanta os olhos para Olivia e não desvia (COMMON)

- **Anexar:** CLAIRE (today, 35) = `claire_REALISTA_retrato_V02.png`; REF_SH03 = `TSBU_S01E04_CO_SH03_KF_V02.png` como **frame inicial**
- **Cortes:** SH03 · 3.0 s · usar 0,0–3,0 s
- **Conferir (G2):** primeiro frame idêntico ao keyframe; 8 s.

```
Generate one video: exactly 8 seconds, 16:9, with Omni, using the attached character CLAIRE (today, 35) and the reference frame REF_SH03 as the FIRST FRAME, EXACTLY as it is: same framing, same people, same hands, same sides. Do not edit, mirror, widen or redraw the image. Use the prompt below EXACTLY as written; do not add, change or improve anything.

CONTINUITY: The Space Between Us, episode 4, cold open "Two Seconds". The night after Claire's hand stayed under Olivia's on the light table for two seconds and she pulled it away, Claire dreams the touch again: this time Olivia's hand stays, Claire turns hers over, looks at Olivia without looking away and draws her into a kiss; the dream answers what she did not say. Then she wakes up alone on Saturday morning. This shot (SH03) is THE DREAM.
SHOT: 85mm lens on a locked tripod, slightly from below; the camera does not move. No zoom, no cut.
COMPOSITION: Exactly the first frame: Claire close, leaning over the glowing table at the LEFT of the frame, lit from below in amber, black behind; her LEFT hand with the silver watch on the glass; she looks up and to the RIGHT, off-screen, toward Olivia.
WHO IS IN THE FRAME: CLAIRE (today, 35). Nobody else.
EXPRESSION: EXP-C-18: open, unguarded, holding the gaze; lips softly parted.
PERFORMANCE, SECOND BY SECOND:
- 0.0-1.0 s: her eyes lift from the hands to Olivia, off-screen at the RIGHT.
- 1.0-3.0 s: she holds Olivia's gaze and does not look away; a slow breath through parted lips.
- 3.0-8.0 s: hold: still looking at her, steady, a little afraid and not running.
LAST FRAME: Claire still looking off-screen RIGHT, holding the gaze.
WHAT NEVER HAPPENS: She never looks away or down. She does not smile. No tears. No text appears. No cut, no zoom.
DIALOGUE: none. Nobody speaks.
CLAIRE (today, 35): Claire Bennett, 35: dark-brown wavy hair below the shoulders with curtain bangs (never copper), strong dark eyebrows, dark-brown eyes, fair skin with no freckles, wine-red lipstick; small gold hoops; ONE dark-red drop pendant on a thin gold chain; no rings. In the dream she wears a dark-red silk blouse over a black silk camisole, black trousers and a black leather belt; a silver-case white-dial watch with a black leather strap on her LEFT wrist until the watch is taken off (SH10).
SETTING: A DREAM. Only one thing exists: a large light table, its frosted glass top glowing warm amber from below, in a brushed-steel frame. Everything else is pure black: no walls, no room, no windows. Claire is on the LEFT side of the table, Olivia on the RIGHT.
LIGHT: Only the warm amber glow of the light table, coming from below and lighting faces, hands and silk from underneath; deep black everywhere else.
COLOR AND TEXTURE: Cinematic 35mm film look, fine grain, warm amber dream color, deep blacks. No graphic effects, no text.
SOUND: Her breath; the hum of the light table. No music generated.
AVOID: a redrawn, mirrored or edited first frame, a polite or quick kiss, stiff bodies, arms hanging at the sides, a space between their bodies in a kiss, pulling apart, copper hair on Claire, freckles on Claire, rings on Claire, a watch on Olivia, a second mole on Olivia, the tattoo on the wrong arm, walls, windows or any room around the table, readable text or brands, extra people, music, any change of face during the shot, any cut or zoom not written.
```

## G04 · SH04 · Olivia espera; a pergunta nos olhos (COMMON)

- **Anexar:** OLIVIA (today, 33) = `olivia_REALISTA_retrato_V01.jpg`; REF_SH04 = `TSBU_S01E04_CO_SH04_KF_V02.png` como **frame inicial**
- **Cortes:** SH04 · 3.0 s · usar 0,0–3,0 s
- **Conferir (G2):** primeiro frame idêntico ao keyframe; 8 s.

```
Generate one video: exactly 8 seconds, 16:9, with Omni, using the attached character OLIVIA (today, 33) and the reference frame REF_SH04 as the FIRST FRAME, EXACTLY as it is: same framing, same people, same hands, same sides. Do not edit, mirror, widen or redraw the image. Use the prompt below EXACTLY as written; do not add, change or improve anything.

CONTINUITY: The Space Between Us, episode 4, cold open "Two Seconds". The night after Claire's hand stayed under Olivia's on the light table for two seconds and she pulled it away, Claire dreams the touch again: this time Olivia's hand stays, Claire turns hers over, looks at Olivia without looking away and draws her into a kiss; the dream answers what she did not say. Then she wakes up alone on Saturday morning. This shot (SH04) is THE DREAM.
SHOT: 85mm lens on a locked tripod; the camera does not move. No zoom, no cut.
COMPOSITION: Exactly the first frame: Olivia close at the RIGHT of the frame, lit from below in amber, black behind, her messy bun, the olive-green shirt; she looks to the LEFT, off-screen, toward Claire.
WHO IS IN THE FRAME: OLIVIA (today, 33). Nobody else.
EXPRESSION: EXP-O-42: waiting, the question in her eyes; lips softly parted.
PERFORMANCE, SECOND BY SECOND:
- 0.0-1.5 s: she meets Claire's gaze and waits, not moving.
- 1.5-3.0 s: a question in her eyes; her lips part slightly, she does not speak.
- 3.0-8.0 s: hold: still waiting, eyes on Claire.
LAST FRAME: Olivia still looking off-screen LEFT, waiting.
WHAT NEVER HAPPENS: She does not move toward Claire yet. She does not speak. No tears. No text appears. No cut, no zoom.
DIALOGUE: none. Nobody speaks.
OLIVIA (today, 33): Olivia Hayes, 33: hazel-green eyes, natural dark-blond eyebrows, light soft freckles, ONE small mole just below her lower lip on HER LEFT side, natural lips with no lipstick; dark-blond wavy hair in a messy bun (loose and down from SH11 on); small gold hoops; ONE thin gold ring on her RIGHT hand only; ONE small fine-line camera tattoo on the inner LEFT forearm near the wrist; no watch. She wears an open olive-green utility shirt over a black tank top (the shirt comes off in SH15).
SETTING: A DREAM. Only one thing exists: a large light table, its frosted glass top glowing warm amber from below, in a brushed-steel frame. Everything else is pure black: no walls, no room, no windows. Claire is on the LEFT side of the table, Olivia on the RIGHT.
LIGHT: Only the warm amber glow of the light table, coming from below and lighting faces, hands and silk from underneath; deep black everywhere else.
COLOR AND TEXTURE: Cinematic 35mm film look, fine grain, warm amber dream color, deep blacks. No graphic effects, no text.
SOUND: Her breath; the hum of the light table. No music generated.
AVOID: a redrawn, mirrored or edited first frame, a polite or quick kiss, stiff bodies, arms hanging at the sides, a space between their bodies in a kiss, pulling apart, copper hair on Claire, freckles on Claire, rings on Claire, a watch on Olivia, a second mole on Olivia, the tattoo on the wrong arm, walls, windows or any room around the table, readable text or brands, extra people, music, any change of face during the shot, any cut or zoom not written.
```

## G05 · SH05 · Claire se levanta e puxa Olivia pelas mãos (COMMON)

- **Anexar:** CLAIRE (today, 35) = `claire_REALISTA_retrato_V02.png`; OLIVIA (today, 33) = `olivia_REALISTA_retrato_V01.jpg`; REF_SH05 = `TSBU_S01E04_CO_SH05_KF_V02.png` como **frame inicial**
- **Cortes:** SH05 · 3.0 s · usar 0,0–3,0 s
- **Conferir (G2):** primeiro frame idêntico ao keyframe; 8 s.

```
Generate one video: exactly 8 seconds, 16:9, with Omni, using the attached characters CLAIRE (today, 35) and OLIVIA (today, 33) and the reference frame REF_SH05 as the FIRST FRAME, EXACTLY as it is: same framing, same people, same hands, same sides. Do not edit, mirror, widen or redraw the image. Use the prompt below EXACTLY as written; do not add, change or improve anything.

CONTINUITY: The Space Between Us, episode 4, cold open "Two Seconds". The night after Claire's hand stayed under Olivia's on the light table for two seconds and she pulled it away, Claire dreams the touch again: this time Olivia's hand stays, Claire turns hers over, looks at Olivia without looking away and draws her into a kiss; the dream answers what she did not say. Then she wakes up alone on Saturday morning. This shot (SH05) is THE DREAM.
SHOT: 50mm lens, light handheld (only a gentle breathing drift), from the side, at table height. No zoom, no cut.
COMPOSITION: Exactly the first frame: the two women in profile over the corner of the glowing table, black around; Claire at the LEFT, Olivia at the RIGHT, their hands joined over the glass, their faces close.
WHO IS IN THE FRAME: CLAIRE (today, 35) and OLIVIA (today, 33). Nobody else.
EXPRESSION: CLAIRE EXP-C-22 and OLIVIA EXP-O-16: desire, nearly there.
PERFORMANCE, SECOND BY SECOND:
- 0.0-1.0 s: their hands joined over the glass; they look at each other, faces close.
- 1.0-2.5 s: Claire rises and pulls Olivia toward her by the hands, across the corner of the table.
- 2.5-4.0 s: their foreheads almost touch; eyes closing; the breath of both visible, lips a finger apart.
- 4.0-8.0 s: hold: almost a kiss, faces a breath apart, eyes closed.
LAST FRAME: Faces a breath apart, eyes closed, hands still joined.
WHAT NEVER HAPPENS: They do not kiss yet. They do not let go of each other's hands. Nobody else appears. No text appears. No cut, no zoom.
DIALOGUE: none. Nobody speaks.
CLAIRE (today, 35): Claire Bennett, 35: dark-brown wavy hair below the shoulders with curtain bangs (never copper), strong dark eyebrows, dark-brown eyes, fair skin with no freckles, wine-red lipstick; small gold hoops; ONE dark-red drop pendant on a thin gold chain; no rings. In the dream she wears a dark-red silk blouse over a black silk camisole, black trousers and a black leather belt; a silver-case white-dial watch with a black leather strap on her LEFT wrist until the watch is taken off (SH10).
OLIVIA (today, 33): Olivia Hayes, 33: hazel-green eyes, natural dark-blond eyebrows, light soft freckles, ONE small mole just below her lower lip on HER LEFT side, natural lips with no lipstick; dark-blond wavy hair in a messy bun (loose and down from SH11 on); small gold hoops; ONE thin gold ring on her RIGHT hand only; ONE small fine-line camera tattoo on the inner LEFT forearm near the wrist; no watch. She wears an open olive-green utility shirt over a black tank top (the shirt comes off in SH15).
SETTING: A DREAM. Only one thing exists: a large light table, its frosted glass top glowing warm amber from below, in a brushed-steel frame. Everything else is pure black: no walls, no room, no windows. Claire is on the LEFT side of the table, Olivia on the RIGHT.
LIGHT: Only the warm amber glow of the light table, coming from below and lighting faces, hands and silk from underneath; deep black everywhere else.
COLOR AND TEXTURE: Cinematic 35mm film look, fine grain, warm amber dream color, deep blacks. No graphic effects, no text.
SOUND: A chair scraping; both breathing. No music generated.
AVOID: a redrawn, mirrored or edited first frame, a polite or quick kiss, stiff bodies, arms hanging at the sides, a space between their bodies in a kiss, pulling apart, copper hair on Claire, freckles on Claire, rings on Claire, a watch on Olivia, a second mole on Olivia, the tattoo on the wrong arm, walls, windows or any room around the table, readable text or brands, extra people, music, any change of face during the shot, any cut or zoom not written.
```

## G06 · SH06 · O beijo, de perfil, contra o brilho (N75, N78) (COMMON)

- **Anexar:** CLAIRE (today, 35) = `claire_REALISTA_retrato_V02.png`; OLIVIA (today, 33) = `olivia_REALISTA_retrato_V01.jpg`; REF_SH06 = `TSBU_S01E04_CO_SH06_KF_V02.png` como **frame inicial**
- **Cortes:** SH06 · 8.0 s · usar 0,0–8,0 s
- **Conferir (G2):** primeiro frame idêntico ao keyframe; 8 s; os beijos longos e com o corpo (N78): sem separar, sem braços parados.

```
Generate one video: exactly 8 seconds, 16:9, with Omni, using the attached characters CLAIRE (today, 35) and OLIVIA (today, 33) and the reference frame REF_SH06 as the FIRST FRAME, EXACTLY as it is: same framing, same people, same hands, same sides. Do not edit, mirror, widen or redraw the image. Use the prompt below EXACTLY as written; do not add, change or improve anything.

CONTINUITY: The Space Between Us, episode 4, cold open "Two Seconds". The night after Claire's hand stayed under Olivia's on the light table for two seconds and she pulled it away, Claire dreams the touch again: this time Olivia's hand stays, Claire turns hers over, looks at Olivia without looking away and draws her into a kiss; the dream answers what she did not say. Then she wakes up alone on Saturday morning. This shot (SH06) is THE DREAM.
SHOT: 85mm lens, a very slow push-in from medium-close toward the two faces (the only camera move of the scene); profile, from the chest up. No zoom, no cut (except the push-in written above).
COMPOSITION: Exactly the first frame: the two women in profile, kissing over the glowing table, black around; Claire at the LEFT, her RIGHT hand on Olivia's jaw and neck; Olivia at the RIGHT.
WHO IS IN THE FRAME: CLAIRE (today, 35) and OLIVIA (today, 33). Nobody else.
EXPRESSION: CLAIRE EXP-C-22 and OLIVIA EXP-O-16: surrender and desire, eyes closed.
PERFORMANCE, SECOND BY SECOND:
- 0.0-1.5 s: their lips meet softly; Claire's hand on Olivia's jaw; eyes closed.
- 1.5-3.0 s: the kiss deepens without breaking; Claire leans in and presses Olivia back against the edge of the light table; their bodies close together from chest to hip.
- 3.0-5.0 s: their heads change angle slowly, lips still together; Olivia's arms go around Claire's back; Claire's hand moves from Olivia's jaw to the back of her neck, pulling her closer.
- 5.0-6.5 s: still kissing; Olivia's hand slides up Claire's back to her shoulder blades; Claire's fingers in Olivia's hair at the nape.
- 6.5-8.0 s: the kiss continues, slow and deep; their foreheads and bodies pressed together; they do not part.
LAST FRAME: Still kissing, bodies pressed together, hands in each other's hair and on the back.
WHAT NEVER HAPPENS: They never pull apart. Not a polite kiss: no stiff bodies, no arms hanging at the sides, no space between their bodies. The clothes stay on. No text appears. No cut, no zoom.
DIALOGUE: none. Nobody speaks.
CLAIRE (today, 35): Claire Bennett, 35: dark-brown wavy hair below the shoulders with curtain bangs (never copper), strong dark eyebrows, dark-brown eyes, fair skin with no freckles, wine-red lipstick; small gold hoops; ONE dark-red drop pendant on a thin gold chain; no rings. In the dream she wears a dark-red silk blouse over a black silk camisole, black trousers and a black leather belt; a silver-case white-dial watch with a black leather strap on her LEFT wrist until the watch is taken off (SH10).
OLIVIA (today, 33): Olivia Hayes, 33: hazel-green eyes, natural dark-blond eyebrows, light soft freckles, ONE small mole just below her lower lip on HER LEFT side, natural lips with no lipstick; dark-blond wavy hair in a messy bun (loose and down from SH11 on); small gold hoops; ONE thin gold ring on her RIGHT hand only; ONE small fine-line camera tattoo on the inner LEFT forearm near the wrist; no watch. She wears an open olive-green utility shirt over a black tank top (the shirt comes off in SH15).
SETTING: A DREAM. Only one thing exists: a large light table, its frosted glass top glowing warm amber from below, in a brushed-steel frame. Everything else is pure black: no walls, no room, no windows. Claire is on the LEFT side of the table, Olivia on the RIGHT.
LIGHT: Only the warm amber glow of the light table, coming from below and lighting faces, hands and silk from underneath; deep black everywhere else.
COLOR AND TEXTURE: Cinematic 35mm film look, fine grain, warm amber dream color, deep blacks. No graphic effects, no text.
SOUND: Both breathing, close. No music generated.
AVOID: a redrawn, mirrored or edited first frame, a polite or quick kiss, stiff bodies, arms hanging at the sides, a space between their bodies in a kiss, pulling apart, copper hair on Claire, freckles on Claire, rings on Claire, a watch on Olivia, a second mole on Olivia, the tattoo on the wrong arm, walls, windows or any room around the table, readable text or brands, extra people, music, any change of face during the shot, any cut or zoom not written.
```

## G07 · SH07 · Fragmento: as bocas, os olhos fechados (o SH08 sai do fim) (COMMON)

- **Anexar:** CLAIRE (today, 35) = `claire_REALISTA_retrato_V02.png`; OLIVIA (today, 33) = `olivia_REALISTA_retrato_V01.jpg`; REF_SH07 = `TSBU_S01E04_CO_SH07_KF_V02.png` como **frame inicial**
- **Cortes:** SH07 · 3.0 s · usar 0,0–3,0 s; SH08 · 2.0 s · usar 3,0–5,0 s · ALT_ORIGINAL: o âmbar cresce e engole o quadro, efeito de pós
- **Conferir (G2):** primeiro frame idêntico ao keyframe; 8 s; os beijos longos e com o corpo (N78): sem separar, sem braços parados.

```
Generate one video: exactly 8 seconds, 16:9, with Omni, using the attached characters CLAIRE (today, 35) and OLIVIA (today, 33) and the reference frame REF_SH07 as the FIRST FRAME, EXACTLY as it is: same framing, same people, same hands, same sides. Do not edit, mirror, widen or redraw the image. Use the prompt below EXACTLY as written; do not add, change or improve anything.

CONTINUITY: The Space Between Us, episode 4, cold open "Two Seconds". The night after Claire's hand stayed under Olivia's on the light table for two seconds and she pulled it away, Claire dreams the touch again: this time Olivia's hand stays, Claire turns hers over, looks at Olivia without looking away and draws her into a kiss; the dream answers what she did not say. Then she wakes up alone on Saturday morning. This shot (SH07) is THE DREAM.
SHOT: 100mm lens on a locked tripod, very close; the camera does not move. No zoom, no cut.
COMPOSITION: Exactly the first frame: an extreme close-up of the kiss: Claire's face at the LEFT, Olivia's at the RIGHT, eyes closed, lips together, Olivia's hand at Claire's jaw at the bottom, amber light from below.
WHO IS IN THE FRAME: CLAIRE (today, 35) and OLIVIA (today, 33). Nobody else.
EXPRESSION: Eyes closed, surrender.
PERFORMANCE, SECOND BY SECOND:
- 0.0-2.0 s: the kiss, slow; lips together, eyes closed.
- 2.0-4.0 s: their heads tilt slightly; the kiss deepens without breaking; a breath.
- 4.0-8.0 s: the kiss continues; Olivia's thumb moves along Claire's jaw.
LAST FRAME: Still kissing, eyes closed.
WHAT NEVER HAPPENS: The lips never part. No change of face. No tears. No text appears. No cut, no zoom.
DIALOGUE: none. Nobody speaks.
CLAIRE (today, 35): Claire Bennett, 35: dark-brown wavy hair below the shoulders with curtain bangs (never copper), strong dark eyebrows, dark-brown eyes, fair skin with no freckles, wine-red lipstick; small gold hoops; ONE dark-red drop pendant on a thin gold chain; no rings. In the dream she wears a dark-red silk blouse over a black silk camisole, black trousers and a black leather belt; a silver-case white-dial watch with a black leather strap on her LEFT wrist until the watch is taken off (SH10).
OLIVIA (today, 33): Olivia Hayes, 33: hazel-green eyes, natural dark-blond eyebrows, light soft freckles, ONE small mole just below her lower lip on HER LEFT side, natural lips with no lipstick; dark-blond wavy hair in a messy bun (loose and down from SH11 on); small gold hoops; ONE thin gold ring on her RIGHT hand only; ONE small fine-line camera tattoo on the inner LEFT forearm near the wrist; no watch. She wears an open olive-green utility shirt over a black tank top (the shirt comes off in SH15).
SETTING: A DREAM. Only one thing exists: a large light table, its frosted glass top glowing warm amber from below, in a brushed-steel frame. Everything else is pure black: no walls, no room, no windows. Claire is on the LEFT side of the table, Olivia on the RIGHT.
LIGHT: Only the warm amber glow of the light table, coming from below and lighting faces, hands and silk from underneath; deep black everywhere else.
COLOR AND TEXTURE: Cinematic 35mm film look, fine grain, warm amber dream color, deep blacks. No graphic effects, no text.
SOUND: Breath. No music generated.
AVOID: a redrawn, mirrored or edited first frame, a polite or quick kiss, stiff bodies, arms hanging at the sides, a space between their bodies in a kiss, pulling apart, copper hair on Claire, freckles on Claire, rings on Claire, a watch on Olivia, a second mole on Olivia, the tattoo on the wrong arm, walls, windows or any room around the table, readable text or brands, extra people, music, any change of face during the shot, any cut or zoom not written.
```

## G08 · SH09 · Olivia senta Claire na borda da mesa de luz; o beijo continua (N78) (UNCUT_ONLY)

- **Anexar:** CLAIRE (today, 35) = `claire_REALISTA_retrato_V02.png`; OLIVIA (today, 33) = `olivia_REALISTA_retrato_V01.jpg`; REF_SH09 = `TSBU_S01E04_CO_SH09_KF_V02.png` como **frame inicial**
- **Cortes:** SH09 · 6.0 s · usar 0,0–6,0 s
- **Conferir (G2):** primeiro frame idêntico ao keyframe; 8 s; os beijos longos e com o corpo (N78): sem separar, sem braços parados.

```
Generate one video: exactly 8 seconds, 16:9, with Omni, using the attached characters CLAIRE (today, 35) and OLIVIA (today, 33) and the reference frame REF_SH09 as the FIRST FRAME, EXACTLY as it is: same framing, same people, same hands, same sides. Do not edit, mirror, widen or redraw the image. Use the prompt below EXACTLY as written; do not add, change or improve anything.

CONTINUITY: The Space Between Us, episode 4, cold open "Two Seconds". The night after Claire's hand stayed under Olivia's on the light table for two seconds and she pulled it away, Claire dreams the touch again: this time Olivia's hand stays, Claire turns hers over, looks at Olivia without looking away and draws her into a kiss; the dream answers what she did not say. Then she wakes up alone on Saturday morning. This shot (SH09) is THE DREAM.
SHOT: 50mm lens, light handheld (only a gentle breathing drift), from the side, at waist height. No zoom, no cut.
COMPOSITION: Exactly the first frame: Claire sitting on the edge of the glowing light table at the LEFT; Olivia standing close in front of her at the RIGHT, her hands at Claire's waist; their foreheads touching; black around.
WHO IS IN THE FRAME: CLAIRE (today, 35) and OLIVIA (today, 33). Nobody else.
EXPRESSION: CLAIRE EXP-C-22 and OLIVIA EXP-O-16.
PERFORMANCE, SECOND BY SECOND:
- 0.0-1.5 s: foreheads and noses touching, eyes closed, lips a finger apart; both breathing.
- 1.5-3.0 s: Olivia closes the distance and kisses her; Claire's hands rise to Olivia's face.
- 3.0-5.5 s: the kiss deepens; Claire's legs draw Olivia closer to the table; Olivia's hands slide from Claire's waist up her back; the glow of the table rises around them.
- 5.5-8.0 s: still kissing, heads changing angle; Claire's arms around Olivia's neck; they do not part.
LAST FRAME: Still kissing, Claire on the edge of the table, arms around Olivia's neck.
WHAT NEVER HAPPENS: They never pull apart. No space between their bodies. The clothes stay on and buttoned as in the first frame. No text appears. No cut, no zoom.
DIALOGUE: none. Nobody speaks.
CLAIRE (today, 35): Claire Bennett, 35: dark-brown wavy hair below the shoulders with curtain bangs (never copper), strong dark eyebrows, dark-brown eyes, fair skin with no freckles, wine-red lipstick; small gold hoops; ONE dark-red drop pendant on a thin gold chain; no rings. In the dream she wears a dark-red silk blouse over a black silk camisole, black trousers and a black leather belt; a silver-case white-dial watch with a black leather strap on her LEFT wrist until the watch is taken off (SH10).
OLIVIA (today, 33): Olivia Hayes, 33: hazel-green eyes, natural dark-blond eyebrows, light soft freckles, ONE small mole just below her lower lip on HER LEFT side, natural lips with no lipstick; dark-blond wavy hair in a messy bun (loose and down from SH11 on); small gold hoops; ONE thin gold ring on her RIGHT hand only; ONE small fine-line camera tattoo on the inner LEFT forearm near the wrist; no watch. She wears an open olive-green utility shirt over a black tank top (the shirt comes off in SH15).
SETTING: A DREAM. Only one thing exists: a large light table, its frosted glass top glowing warm amber from below, in a brushed-steel frame. Everything else is pure black: no walls, no room, no windows. Claire is on the LEFT side of the table, Olivia on the RIGHT.
LIGHT: Only the warm amber glow of the light table, coming from below and lighting faces, hands and silk from underneath; deep black everywhere else.
COLOR AND TEXTURE: Cinematic 35mm film look, fine grain, warm amber dream color, deep blacks. No graphic effects, no text.
SOUND: Both breathing. No music generated.
AVOID: a redrawn, mirrored or edited first frame, a polite or quick kiss, stiff bodies, arms hanging at the sides, a space between their bodies in a kiss, pulling apart, copper hair on Claire, freckles on Claire, rings on Claire, a watch on Olivia, a second mole on Olivia, the tattoo on the wrong arm, walls, windows or any room around the table, readable text or brands, extra people, music, any change of face during the shot, any cut or zoom not written.
```

## G09 · SH10 · Olivia tira o relógio de Claire e o deixa no vidro (UNCUT_ONLY)

- **Anexar:** REF_SH10 = `TSBU_S01E04_CO_SH10_KF_V02.png` como **frame inicial** (só o keyframe, N76)
- **Cortes:** SH10 · 4.0 s · usar 0,0–4,0 s
- **Conferir (G2):** primeiro frame idêntico ao keyframe; 8 s.

```
Generate one video: exactly 8 seconds, 16:9, with Omni, using the reference frame REF_SH10 as the FIRST FRAME, EXACTLY as it is: same framing, same people, same hands, same sides. Do not edit, mirror, widen or redraw the image. Use the prompt below EXACTLY as written; do not add, change or improve anything.

CONTINUITY: The Space Between Us, episode 4, cold open "Two Seconds". The night after Claire's hand stayed under Olivia's on the light table for two seconds and she pulled it away, Claire dreams the touch again: this time Olivia's hand stays, Claire turns hers over, looks at Olivia without looking away and draws her into a kiss; the dream answers what she did not say. Then she wakes up alone on Saturday morning. This shot (SH10) is THE DREAM.
SHOT: 100mm macro on a locked tripod, at table height; the camera does not move. No zoom, no cut.
COMPOSITION: Exactly the first frame: Claire's LEFT hand flat on the glowing glass at the LEFT (dark-red silk cuff); Olivia's hand from the TOP-RIGHT holding the silver watch with the black strap, lifting it off Claire's hand; black behind.
WHO IS IN THE FRAME: hands only, framed below the faces. Nobody else.
EXPRESSION: —
PERFORMANCE, SECOND BY SECOND:
- 0.0-1.5 s: Olivia's fingers hold the open watch above Claire's hand.
- 1.5-3.0 s: she lifts it slowly clear of Claire's fingers.
- 3.0-4.5 s: she sets the watch down on the glowing glass beside Claire's hand, gently.
- 4.5-8.0 s: hold: the watch lying on the glass; Claire's hand still.
LAST FRAME: The watch lying on the glass beside Claire's hand.
WHAT NEVER HAPPENS: No third hand. The watch does not fall or break. No ring on Olivia's hand in this shot (as in the first frame). No text appears. No cut, no zoom.
DIALOGUE: none. Nobody speaks.
SETTING: A DREAM. Only one thing exists: a large light table, its frosted glass top glowing warm amber from below, in a brushed-steel frame. Everything else is pure black: no walls, no room, no windows. Claire is on the LEFT side of the table, Olivia on the RIGHT.
LIGHT: Only the warm amber glow of the light table, coming from below and lighting faces, hands and silk from underneath; deep black everywhere else.
COLOR AND TEXTURE: Cinematic 35mm film look, fine grain, warm amber dream color, deep blacks. No graphic effects, no text.
SOUND: The clasp of the watch; metal touching glass. No music generated.
AVOID: a redrawn, mirrored or edited first frame, a polite or quick kiss, stiff bodies, arms hanging at the sides, a space between their bodies in a kiss, pulling apart, copper hair on Claire, freckles on Claire, rings on Claire, a watch on Olivia, a second mole on Olivia, the tattoo on the wrong arm, walls, windows or any room around the table, readable text or brands, extra people, music, any change of face during the shot, any cut or zoom not written.
```

## G10 · SH11 · Claire tira o grampo; o cabelo de Olivia cai (UNCUT_ONLY)

- **Anexar:** OLIVIA (today, 33) = `olivia_REALISTA_retrato_V01.jpg`; REF_SH11 = `TSBU_S01E04_CO_SH11_KF_V02.png` como **frame inicial**
- **Cortes:** SH11 · 5.0 s · usar 0,0–5,0 s
- **Conferir (G2):** primeiro frame idêntico ao keyframe; 8 s.

```
Generate one video: exactly 8 seconds, 16:9, with Omni, using the attached character OLIVIA (today, 33) and the reference frame REF_SH11 as the FIRST FRAME, EXACTLY as it is: same framing, same people, same hands, same sides. Do not edit, mirror, widen or redraw the image. Use the prompt below EXACTLY as written; do not add, change or improve anything.

CONTINUITY: The Space Between Us, episode 4, cold open "Two Seconds". The night after Claire's hand stayed under Olivia's on the light table for two seconds and she pulled it away, Claire dreams the touch again: this time Olivia's hand stays, Claire turns hers over, looks at Olivia without looking away and draws her into a kiss; the dream answers what she did not say. Then she wakes up alone on Saturday morning. This shot (SH11) is THE DREAM.
SHOT: 85mm lens on a locked tripod; the camera does not move. No zoom, no cut.
COMPOSITION: Exactly the first frame: Olivia close at the CENTER, her back to the glow, looking up and to the LEFT at Claire; Claire's hand (dark-red silk cuff) at the TOP-RIGHT pulling the clip from Olivia's bun; Claire's dark hair soft at the LEFT edge.
WHO IS IN THE FRAME: OLIVIA (today, 33). Nobody else.
EXPRESSION: EXP-O-16: desire, open.
PERFORMANCE, SECOND BY SECOND:
- 0.0-1.5 s: Claire's fingers draw the clip out of the bun.
- 1.5-3.5 s: Olivia's dark-blond hair falls loose over her shoulders in a slow wave.
- 3.5-5.0 s: Olivia lets out a breath, her eyes on Claire.
- 5.0-8.0 s: hold: her hair loose, looking at Claire.
LAST FRAME: Olivia with her hair loose, looking up at Claire.
WHAT NEVER HAPPENS: Her face does not change. No second clip appears. No tears. No text appears. No cut, no zoom.
DIALOGUE: none. Nobody speaks.
OLIVIA (today, 33): Olivia Hayes, 33: hazel-green eyes, natural dark-blond eyebrows, light soft freckles, ONE small mole just below her lower lip on HER LEFT side, natural lips with no lipstick; dark-blond wavy hair in a messy bun (loose and down from SH11 on); small gold hoops; ONE thin gold ring on her RIGHT hand only; ONE small fine-line camera tattoo on the inner LEFT forearm near the wrist; no watch. She wears an open olive-green utility shirt over a black tank top (the shirt comes off in SH15).
SETTING: A DREAM. Only one thing exists: a large light table, its frosted glass top glowing warm amber from below, in a brushed-steel frame. Everything else is pure black: no walls, no room, no windows. Claire is on the LEFT side of the table, Olivia on the RIGHT.
LIGHT: Only the warm amber glow of the light table, coming from below and lighting faces, hands and silk from underneath; deep black everywhere else.
COLOR AND TEXTURE: Cinematic 35mm film look, fine grain, warm amber dream color, deep blacks. No graphic effects, no text.
SOUND: The clip; the hair falling. No music generated.
AVOID: a redrawn, mirrored or edited first frame, a polite or quick kiss, stiff bodies, arms hanging at the sides, a space between their bodies in a kiss, pulling apart, copper hair on Claire, freckles on Claire, rings on Claire, a watch on Olivia, a second mole on Olivia, the tattoo on the wrong arm, walls, windows or any room around the table, readable text or brands, extra people, music, any change of face during the shot, any cut or zoom not written.
```

## G11 · SH12 · Olivia deita Claire no vidro aceso (UNCUT_ONLY)

- **Anexar:** CLAIRE (today, 35) = `claire_REALISTA_retrato_V02.png`; OLIVIA (today, 33) = `olivia_REALISTA_retrato_V01.jpg`; REF_SH12 = `TSBU_S01E04_CO_SH12_KF_V02.png` como **frame inicial**
- **Cortes:** SH12 · 6.0 s · usar 0,0–6,0 s
- **Conferir (G2):** primeiro frame idêntico ao keyframe; 8 s.

```
Generate one video: exactly 8 seconds, 16:9, with Omni, using the attached characters CLAIRE (today, 35) and OLIVIA (today, 33) and the reference frame REF_SH12 as the FIRST FRAME, EXACTLY as it is: same framing, same people, same hands, same sides. Do not edit, mirror, widen or redraw the image. Use the prompt below EXACTLY as written; do not add, change or improve anything.

CONTINUITY: The Space Between Us, episode 4, cold open "Two Seconds". The night after Claire's hand stayed under Olivia's on the light table for two seconds and she pulled it away, Claire dreams the touch again: this time Olivia's hand stays, Claire turns hers over, looks at Olivia without looking away and draws her into a kiss; the dream answers what she did not say. Then she wakes up alone on Saturday morning. This shot (SH12) is THE DREAM.
SHOT: 35mm lens on a locked tripod, high angle over the table; the camera does not move. No zoom, no cut.
COMPOSITION: Exactly the first frame: seen from above, Claire lying on her back on the glowing glass, her dark hair spread around her head, film strips under her shoulders, the silver watch on the glass near her head; Olivia leaning over her from the RIGHT, her hair loose, one hand on the glass.
WHO IS IN THE FRAME: CLAIRE (today, 35) and OLIVIA (today, 33). Nobody else.
EXPRESSION: CLAIRE EXP-C-41.
PERFORMANCE, SECOND BY SECOND:
- 0.0-2.0 s: Olivia leans down slowly over Claire; their eyes on each other.
- 2.0-4.0 s: Claire's hand rises to Olivia's face; Olivia's face comes closer.
- 4.0-6.0 s: their foreheads touch; eyes close.
- 6.0-8.0 s: hold, close, breathing.
LAST FRAME: Olivia leaning close over Claire on the glowing glass, foreheads touching.
WHAT NEVER HAPPENS: Nobody else appears. The clothes stay on. The watch stays where it is on the glass. No text appears. No cut, no zoom.
DIALOGUE: none. Nobody speaks.
CLAIRE (today, 35): Claire Bennett, 35: dark-brown wavy hair below the shoulders with curtain bangs (never copper), strong dark eyebrows, dark-brown eyes, fair skin with no freckles, wine-red lipstick; small gold hoops; ONE dark-red drop pendant on a thin gold chain; no rings. In the dream she wears a dark-red silk blouse over a black silk camisole, black trousers and a black leather belt; a silver-case white-dial watch with a black leather strap on her LEFT wrist until the watch is taken off (SH10).
OLIVIA (today, 33): Olivia Hayes, 33: hazel-green eyes, natural dark-blond eyebrows, light soft freckles, ONE small mole just below her lower lip on HER LEFT side, natural lips with no lipstick; dark-blond wavy hair in a messy bun (loose and down from SH11 on); small gold hoops; ONE thin gold ring on her RIGHT hand only; ONE small fine-line camera tattoo on the inner LEFT forearm near the wrist; no watch. She wears an open olive-green utility shirt over a black tank top (the shirt comes off in SH15).
SETTING: A DREAM. Only one thing exists: a large light table, its frosted glass top glowing warm amber from below, in a brushed-steel frame. Everything else is pure black: no walls, no room, no windows. Claire is on the LEFT side of the table, Olivia on the RIGHT.
LIGHT: Only the warm amber glow of the light table, coming from below and lighting faces, hands and silk from underneath; deep black everywhere else.
COLOR AND TEXTURE: Cinematic 35mm film look, fine grain, warm amber dream color, deep blacks. No graphic effects, no text.
SOUND: Both breathing; the glass. No music generated.
AVOID: a redrawn, mirrored or edited first frame, a polite or quick kiss, stiff bodies, arms hanging at the sides, a space between their bodies in a kiss, pulling apart, copper hair on Claire, freckles on Claire, rings on Claire, a watch on Olivia, a second mole on Olivia, the tattoo on the wrong arm, walls, windows or any room around the table, readable text or brands, extra people, music, any change of face during the shot, any cut or zoom not written.
```

## G12 · SH13 · A blusa vermelha abre botão a botão sobre a seda preta (UNCUT_ONLY)

- **Anexar:** REF_SH13 = `TSBU_S01E04_CO_SH13_KF_V02.png` como **frame inicial** (só o keyframe, N76)
- **Cortes:** SH13 · 5.0 s · usar 0,0–5,0 s
- **Conferir (G2):** primeiro frame idêntico ao keyframe; 8 s.

```
Generate one video: exactly 8 seconds, 16:9, with Omni, using the reference frame REF_SH13 as the FIRST FRAME, EXACTLY as it is: same framing, same people, same hands, same sides. Do not edit, mirror, widen or redraw the image. Use the prompt below EXACTLY as written; do not add, change or improve anything.

CONTINUITY: The Space Between Us, episode 4, cold open "Two Seconds". The night after Claire's hand stayed under Olivia's on the light table for two seconds and she pulled it away, Claire dreams the touch again: this time Olivia's hand stays, Claire turns hers over, looks at Olivia without looking away and draws her into a kiss; the dream answers what she did not say. Then she wakes up alone on Saturday morning. This shot (SH13) is THE DREAM.
SHOT: 100mm lens on a locked tripod, close-up at the waist; the camera does not move. No zoom, no cut.
COMPOSITION: Exactly the first frame: Claire lying on the glowing glass, framed from below the chest to the belt; the dark-red silk blouse half open over the black silk camisole; Olivia's ONE hand (olive-green sleeve) from the TOP at a button.
WHO IS IN THE FRAME: framed below the faces. Nobody else.
EXPRESSION: —
PERFORMANCE, SECOND BY SECOND:
- 0.0-2.0 s: Olivia's fingers undo the button.
- 2.0-4.0 s: they move down to the next button and undo it slowly.
- 4.0-5.0 s: the red silk falls open to both sides over the black camisole.
- 5.0-8.0 s: hold: the hand resting on the red silk.
LAST FRAME: The blouse open over the black camisole, Olivia's hand on the silk.
WHAT NEVER HAPPENS: Only Olivia's one hand in the frame. The black camisole stays on and smooth. No faces. No text appears. No cut, no zoom.
DIALOGUE: none. Nobody speaks.
SETTING: A DREAM. Only one thing exists: a large light table, its frosted glass top glowing warm amber from below, in a brushed-steel frame. Everything else is pure black: no walls, no room, no windows. Claire is on the LEFT side of the table, Olivia on the RIGHT.
LIGHT: Only the warm amber glow of the light table, coming from below and lighting faces, hands and silk from underneath; deep black everywhere else.
COLOR AND TEXTURE: Cinematic 35mm film look, fine grain, warm amber dream color, deep blacks. No graphic effects, no text.
SOUND: The silk; the buttons. No music generated.
AVOID: a redrawn, mirrored or edited first frame, a polite or quick kiss, stiff bodies, arms hanging at the sides, a space between their bodies in a kiss, pulling apart, copper hair on Claire, freckles on Claire, rings on Claire, a watch on Olivia, a second mole on Olivia, the tattoo on the wrong arm, walls, windows or any room around the table, readable text or brands, extra people, music, any change of face during the shot, any cut or zoom not written.
```

## G13 · SH14 · A boca de Olivia na base do pescoço de Claire (UNCUT_ONLY)

- **Anexar:** REF_SH14 = `TSBU_S01E04_CO_SH14_KF_V02.png` como **frame inicial** (só o keyframe, N76)
- **Cortes:** SH14 · 5.0 s · usar 0,0–5,0 s
- **Conferir (G2):** primeiro frame idêntico ao keyframe; 8 s.

```
Generate one video: exactly 8 seconds, 16:9, with Omni, using the reference frame REF_SH14 as the FIRST FRAME, EXACTLY as it is: same framing, same people, same hands, same sides. Do not edit, mirror, widen or redraw the image. Use the prompt below EXACTLY as written; do not add, change or improve anything.

CONTINUITY: The Space Between Us, episode 4, cold open "Two Seconds". The night after Claire's hand stayed under Olivia's on the light table for two seconds and she pulled it away, Claire dreams the touch again: this time Olivia's hand stays, Claire turns hers over, looks at Olivia without looking away and draws her into a kiss; the dream answers what she did not say. Then she wakes up alone on Saturday morning. This shot (SH14) is THE DREAM.
SHOT: 100mm lens on a locked tripod, close; the camera does not move. No zoom, no cut.
COMPOSITION: Exactly the first frame: Claire's neck and collarbone, the dark-red drop pendant, the open red silk collar and the black camisole; at the TOP-LEFT only Olivia's lips and nose against the base of Claire's neck, her blond hair falling over.
WHO IS IN THE FRAME: framed below the faces. Nobody else.
EXPRESSION: —
PERFORMANCE, SECOND BY SECOND:
- 0.0-1.0 s: Olivia's lips press softly on the base of Claire's neck.
- 1.0-4.0 s: a long, slow kiss along the neck toward the collarbone, the lips staying on the skin; Claire's throat moves with a breath.
- 4.0-5.0 s: the lips resting on the collarbone.
- 5.0-8.0 s: hold, the lips still on the skin.
LAST FRAME: Olivia's lips resting at the base of Claire's neck.
WHAT NEVER HAPPENS: The lips stay on the skin until 5.0 s. Olivia's eyes stay outside the top of the frame. The camisole and blouse stay as in the first frame. No text appears. No cut, no zoom.
DIALOGUE: none. Nobody speaks.
SETTING: A DREAM. Only one thing exists: a large light table, its frosted glass top glowing warm amber from below, in a brushed-steel frame. Everything else is pure black: no walls, no room, no windows. Claire is on the LEFT side of the table, Olivia on the RIGHT.
LIGHT: Only the warm amber glow of the light table, coming from below and lighting faces, hands and silk from underneath; deep black everywhere else.
COLOR AND TEXTURE: Cinematic 35mm film look, fine grain, warm amber dream color, deep blacks. No graphic effects, no text.
SOUND: Claire's breath. No music generated.
AVOID: a redrawn, mirrored or edited first frame, a polite or quick kiss, stiff bodies, arms hanging at the sides, a space between their bodies in a kiss, pulling apart, copper hair on Claire, freckles on Claire, rings on Claire, a watch on Olivia, a second mole on Olivia, the tattoo on the wrong arm, walls, windows or any room around the table, readable text or brands, extra people, music, any change of face during the shot, any cut or zoom not written.
```

## G14 · SH15 · Claire tira a camisa verde-oliva dos ombros de Olivia; a tatuagem (UNCUT_ONLY)

- **Anexar:** CLAIRE (today, 35) = `claire_REALISTA_retrato_V02.png`; OLIVIA (today, 33) = `olivia_REALISTA_retrato_V01.jpg`; REF_SH15 = `TSBU_S01E04_CO_SH15_KF_V02.png` como **frame inicial**
- **Cortes:** SH15 · 6.0 s · usar 0,0–6,0 s
- **Conferir (G2):** primeiro frame idêntico ao keyframe; 8 s.

```
Generate one video: exactly 8 seconds, 16:9, with Omni, using the attached characters CLAIRE (today, 35) and OLIVIA (today, 33) and the reference frame REF_SH15 as the FIRST FRAME, EXACTLY as it is: same framing, same people, same hands, same sides. Do not edit, mirror, widen or redraw the image. Use the prompt below EXACTLY as written; do not add, change or improve anything.

CONTINUITY: The Space Between Us, episode 4, cold open "Two Seconds". The night after Claire's hand stayed under Olivia's on the light table for two seconds and she pulled it away, Claire dreams the touch again: this time Olivia's hand stays, Claire turns hers over, looks at Olivia without looking away and draws her into a kiss; the dream answers what she did not say. Then she wakes up alone on Saturday morning. This shot (SH15) is THE DREAM.
SHOT: 85mm lens on a locked tripod; the camera does not move. No zoom, no cut.
COMPOSITION: Exactly the first frame: Claire lying on the glowing glass at the LEFT, her blouse open over the black camisole, her arms up; Olivia leaning over her at the RIGHT in the black tank top, the olive-green shirt sliding off her shoulders; the camera tattoo on Olivia's inner LEFT forearm beside the red silk.
WHO IS IN THE FRAME: CLAIRE (today, 35) and OLIVIA (today, 33). Nobody else.
EXPRESSION: CLAIRE EXP-C-18.
PERFORMANCE, SECOND BY SECOND:
- 0.0-2.0 s: Claire's hands push the olive-green shirt off Olivia's shoulders.
- 2.0-4.0 s: the shirt slides down Olivia's arms; she lets it fall.
- 4.0-6.0 s: Olivia's bare arms come down on either side of Claire; their faces close.
- 6.0-8.0 s: hold, looking at each other, breathing.
LAST FRAME: Olivia in the black tank top over Claire, faces close.
WHAT NEVER HAPPENS: The black tank top and the black camisole stay on. The tattoo stays small, on the inner LEFT forearm. Nobody else appears. No text appears. No cut, no zoom.
DIALOGUE: none. Nobody speaks.
CLAIRE (today, 35): Claire Bennett, 35: dark-brown wavy hair below the shoulders with curtain bangs (never copper), strong dark eyebrows, dark-brown eyes, fair skin with no freckles, wine-red lipstick; small gold hoops; ONE dark-red drop pendant on a thin gold chain; no rings. In the dream she wears a dark-red silk blouse over a black silk camisole, black trousers and a black leather belt; a silver-case white-dial watch with a black leather strap on her LEFT wrist until the watch is taken off (SH10).
OLIVIA (today, 33): Olivia Hayes, 33: hazel-green eyes, natural dark-blond eyebrows, light soft freckles, ONE small mole just below her lower lip on HER LEFT side, natural lips with no lipstick; dark-blond wavy hair in a messy bun (loose and down from SH11 on); small gold hoops; ONE thin gold ring on her RIGHT hand only; ONE small fine-line camera tattoo on the inner LEFT forearm near the wrist; no watch. She wears an open olive-green utility shirt over a black tank top (the shirt comes off in SH15).
SETTING: A DREAM. Only one thing exists: a large light table, its frosted glass top glowing warm amber from below, in a brushed-steel frame. Everything else is pure black: no walls, no room, no windows. Claire is on the LEFT side of the table, Olivia on the RIGHT.
LIGHT: Only the warm amber glow of the light table, coming from below and lighting faces, hands and silk from underneath; deep black everywhere else.
COLOR AND TEXTURE: Cinematic 35mm film look, fine grain, warm amber dream color, deep blacks. No graphic effects, no text.
SOUND: The fabric. No music generated.
AVOID: a redrawn, mirrored or edited first frame, a polite or quick kiss, stiff bodies, arms hanging at the sides, a space between their bodies in a kiss, pulling apart, copper hair on Claire, freckles on Claire, rings on Claire, a watch on Olivia, a second mole on Olivia, the tattoo on the wrong arm, walls, windows or any room around the table, readable text or brands, extra people, music, any change of face during the shot, any cut or zoom not written.
```

## G15 · SH16 · A mão de Olivia na seda preta, na cintura (UNCUT_ONLY)

- **Anexar:** REF_SH16 = `TSBU_S01E04_CO_SH16_KF_V02.png` como **frame inicial** (só o keyframe, N76)
- **Cortes:** SH16 · 5.0 s · usar 0,0–5,0 s
- **Conferir (G2):** primeiro frame idêntico ao keyframe; 8 s.

```
Generate one video: exactly 8 seconds, 16:9, with Omni, using the reference frame REF_SH16 as the FIRST FRAME, EXACTLY as it is: same framing, same people, same hands, same sides. Do not edit, mirror, widen or redraw the image. Use the prompt below EXACTLY as written; do not add, change or improve anything.

CONTINUITY: The Space Between Us, episode 4, cold open "Two Seconds". The night after Claire's hand stayed under Olivia's on the light table for two seconds and she pulled it away, Claire dreams the touch again: this time Olivia's hand stays, Claire turns hers over, looks at Olivia without looking away and draws her into a kiss; the dream answers what she did not say. Then she wakes up alone on Saturday morning. This shot (SH16) is THE DREAM.
SHOT: 100mm macro on a locked tripod, close-up at the waist; the camera does not move. No zoom, no cut.
COMPOSITION: Exactly the first frame: Claire lying on the glowing glass, framed from below the chest to the hip: the open red silk blouse, the black silk camisole, the black belt and trousers; ONE hand, Olivia's LEFT, from the TOP-RIGHT, palm flat on the camisole at the waist, the small camera tattoo near the wrist.
WHO IS IN THE FRAME: framed below the faces. Nobody else.
EXPRESSION: —
PERFORMANCE, SECOND BY SECOND:
- 0.0-2.0 s: the hand rests flat on the black silk at the waist; only the fingertips press lightly.
- 2.0-4.0 s: the hand slides slowly down toward the hip, the palm flat on the silk.
- 4.0-5.0 s: it stops at the hip; Claire's waist rises with one deep breath.
- 5.0-8.0 s: hold: the hand still on the hip.
LAST FRAME: Olivia's hand resting on the black silk at Claire's hip.
WHAT NEVER HAPPENS: Only one hand. It never changes side, never leaves the frame, never goes under the silk or the belt. No faces. The silk and the blouse do not move. No text appears. No cut, no zoom.
DIALOGUE: none. Nobody speaks.
SETTING: A DREAM. Only one thing exists: a large light table, its frosted glass top glowing warm amber from below, in a brushed-steel frame. Everything else is pure black: no walls, no room, no windows. Claire is on the LEFT side of the table, Olivia on the RIGHT.
LIGHT: Only the warm amber glow of the light table, coming from below and lighting faces, hands and silk from underneath; deep black everywhere else.
COLOR AND TEXTURE: Cinematic 35mm film look, fine grain, warm amber dream color, deep blacks. No graphic effects, no text.
SOUND: The silk; a breath. No music generated.
AVOID: a redrawn, mirrored or edited first frame, a polite or quick kiss, stiff bodies, arms hanging at the sides, a space between their bodies in a kiss, pulling apart, copper hair on Claire, freckles on Claire, rings on Claire, a watch on Olivia, a second mole on Olivia, the tattoo on the wrong arm, walls, windows or any room around the table, readable text or brands, extra people, music, any change of face during the shot, any cut or zoom not written.
```

## G16 · SH17 · As costas de Claire sobem do vidro (UNCUT_ONLY)

- **Anexar:** CLAIRE (today, 35) = `claire_REALISTA_retrato_V02.png`; OLIVIA (today, 33) = `olivia_REALISTA_retrato_V01.jpg`; REF_SH17 = `TSBU_S01E04_CO_SH17_KF_V02.png` como **frame inicial**
- **Cortes:** SH17 · 5.0 s · usar 0,0–5,0 s
- **Conferir (G2):** primeiro frame idêntico ao keyframe; 8 s.

```
Generate one video: exactly 8 seconds, 16:9, with Omni, using the attached characters CLAIRE (today, 35) and OLIVIA (today, 33) and the reference frame REF_SH17 as the FIRST FRAME, EXACTLY as it is: same framing, same people, same hands, same sides. Do not edit, mirror, widen or redraw the image. Use the prompt below EXACTLY as written; do not add, change or improve anything.

CONTINUITY: The Space Between Us, episode 4, cold open "Two Seconds". The night after Claire's hand stayed under Olivia's on the light table for two seconds and she pulled it away, Claire dreams the touch again: this time Olivia's hand stays, Claire turns hers over, looks at Olivia without looking away and draws her into a kiss; the dream answers what she did not say. Then she wakes up alone on Saturday morning. This shot (SH17) is THE DREAM.
SHOT: 50mm lens on a locked tripod, low side view at table height; the camera does not move. No zoom, no cut.
COMPOSITION: Exactly the first frame: side view along the glowing glass; Claire lying on her back on the table, her red blouse open over the black camisole, her head toward the RIGHT; Olivia in the black tank top leaning over her from behind the table; black around.
WHO IS IN THE FRAME: CLAIRE (today, 35) and OLIVIA (today, 33). Nobody else.
EXPRESSION: —
PERFORMANCE, SECOND BY SECOND:
- 0.0-2.0 s: Claire lies still, eyes closed; Olivia's face close above hers.
- 2.0-5.0 s: Claire's back lifts slowly off the glass in one long, deep breath, her chest rising, her head tilting back, her hair spilling over the glowing edge.
- 5.0-6.5 s: she sinks slowly back onto the glass.
- 6.5-8.0 s: hold, both still, breathing.
LAST FRAME: Claire lying on the glass again, Olivia close above her.
WHAT NEVER HAPPENS: The clothes stay on. Nobody else appears. No camera move. No text appears. No cut, no zoom.
DIALOGUE: none. Nobody speaks.
CLAIRE (today, 35): Claire Bennett, 35: dark-brown wavy hair below the shoulders with curtain bangs (never copper), strong dark eyebrows, dark-brown eyes, fair skin with no freckles, wine-red lipstick; small gold hoops; ONE dark-red drop pendant on a thin gold chain; no rings. In the dream she wears a dark-red silk blouse over a black silk camisole, black trousers and a black leather belt; a silver-case white-dial watch with a black leather strap on her LEFT wrist until the watch is taken off (SH10).
OLIVIA (today, 33): Olivia Hayes, 33: hazel-green eyes, natural dark-blond eyebrows, light soft freckles, ONE small mole just below her lower lip on HER LEFT side, natural lips with no lipstick; dark-blond wavy hair in a messy bun (loose and down from SH11 on); small gold hoops; ONE thin gold ring on her RIGHT hand only; ONE small fine-line camera tattoo on the inner LEFT forearm near the wrist; no watch. She wears an open olive-green utility shirt over a black tank top (the shirt comes off in SH15).
SETTING: A DREAM. Only one thing exists: a large light table, its frosted glass top glowing warm amber from below, in a brushed-steel frame. Everything else is pure black: no walls, no room, no windows. Claire is on the LEFT side of the table, Olivia on the RIGHT.
LIGHT: Only the warm amber glow of the light table, coming from below and lighting faces, hands and silk from underneath; deep black everywhere else.
COLOR AND TEXTURE: Cinematic 35mm film look, fine grain, warm amber dream color, deep blacks. No graphic effects, no text.
SOUND: Claire's breath, released. No music generated.
AVOID: a redrawn, mirrored or edited first frame, a polite or quick kiss, stiff bodies, arms hanging at the sides, a space between their bodies in a kiss, pulling apart, copper hair on Claire, freckles on Claire, rings on Claire, a watch on Olivia, a second mole on Olivia, the tattoo on the wrong arm, walls, windows or any room around the table, readable text or brands, extra people, music, any change of face during the shot, any cut or zoom not written.
```

## G17 · SH18 · Claire, olhos fechados, o âmbar nos lábios (UNCUT_ONLY)

- **Anexar:** CLAIRE (today, 35) = `claire_REALISTA_retrato_V02.png`; REF_SH18 = `TSBU_S01E04_CO_SH18_KF_V02.png` como **frame inicial**
- **Cortes:** SH18 · 6.0 s · usar 0,0–6,0 s
- **Conferir (G2):** primeiro frame idêntico ao keyframe; 8 s.

```
Generate one video: exactly 8 seconds, 16:9, with Omni, using the attached character CLAIRE (today, 35) and the reference frame REF_SH18 as the FIRST FRAME, EXACTLY as it is: same framing, same people, same hands, same sides. Do not edit, mirror, widen or redraw the image. Use the prompt below EXACTLY as written; do not add, change or improve anything.

CONTINUITY: The Space Between Us, episode 4, cold open "Two Seconds". The night after Claire's hand stayed under Olivia's on the light table for two seconds and she pulled it away, Claire dreams the touch again: this time Olivia's hand stays, Claire turns hers over, looks at Olivia without looking away and draws her into a kiss; the dream answers what she did not say. Then she wakes up alone on Saturday morning. This shot (SH18) is THE DREAM.
SHOT: 85mm lens on a locked tripod, close-up from slightly above; the camera does not move. No zoom, no cut.
COMPOSITION: Exactly the first frame: Claire's face close, lying on the glowing glass, head tilted back, eyes closed, lips parted, her dark hair spread on the bright glass; the open red collar, the black camisole strap and the drop pendant at the bottom.
WHO IS IN THE FRAME: CLAIRE (today, 35). Nobody else.
EXPRESSION: EXP-C-18 at its limit: surrender.
PERFORMANCE, SECOND BY SECOND:
- 0.0-2.0 s: eyes closed, lips parted; one slow breath.
- 2.0-4.0 s: her brow tightens a little and releases; her head tilts further back.
- 4.0-6.0 s: a long breath out through parted lips; her face softens.
- 6.0-8.0 s: hold, eyes closed, lips parted.
LAST FRAME: Claire's face, eyes closed, lips parted, lit from below.
WHAT NEVER HAPPENS: Her eyes stay closed. No tears. Nobody else's face enters the frame. No text appears. No cut, no zoom.
DIALOGUE: none. Nobody speaks.
CLAIRE (today, 35): Claire Bennett, 35: dark-brown wavy hair below the shoulders with curtain bangs (never copper), strong dark eyebrows, dark-brown eyes, fair skin with no freckles, wine-red lipstick; small gold hoops; ONE dark-red drop pendant on a thin gold chain; no rings. In the dream she wears a dark-red silk blouse over a black silk camisole, black trousers and a black leather belt; a silver-case white-dial watch with a black leather strap on her LEFT wrist until the watch is taken off (SH10).
SETTING: A DREAM. Only one thing exists: a large light table, its frosted glass top glowing warm amber from below, in a brushed-steel frame. Everything else is pure black: no walls, no room, no windows. Claire is on the LEFT side of the table, Olivia on the RIGHT.
LIGHT: Only the warm amber glow of the light table, coming from below and lighting faces, hands and silk from underneath; deep black everywhere else.
COLOR AND TEXTURE: Cinematic 35mm film look, fine grain, warm amber dream color, deep blacks. No graphic effects, no text.
SOUND: Claire's breath, not held back. No music generated.
AVOID: a redrawn, mirrored or edited first frame, a polite or quick kiss, stiff bodies, arms hanging at the sides, a space between their bodies in a kiss, pulling apart, copper hair on Claire, freckles on Claire, rings on Claire, a watch on Olivia, a second mole on Olivia, the tattoo on the wrong arm, walls, windows or any room around the table, readable text or brands, extra people, music, any change of face during the shot, any cut or zoom not written.
```

## G18 · SH19 · As mãos entrelaçadas no vidro; o brilho estoura para o branco (UNCUT_ONLY)

- **Anexar:** REF_SH19 = `TSBU_S01E04_CO_SH19_KF_V02.png` como **frame inicial** (só o keyframe, N76)
- **Cortes:** SH19 · 6.0 s · usar 0,0–6,0 s
- **Conferir (G2):** primeiro frame idêntico ao keyframe; 8 s.

```
Generate one video: exactly 8 seconds, 16:9, with Omni, using the reference frame REF_SH19 as the FIRST FRAME, EXACTLY as it is: same framing, same people, same hands, same sides. Do not edit, mirror, widen or redraw the image. Use the prompt below EXACTLY as written; do not add, change or improve anything.

CONTINUITY: The Space Between Us, episode 4, cold open "Two Seconds". The night after Claire's hand stayed under Olivia's on the light table for two seconds and she pulled it away, Claire dreams the touch again: this time Olivia's hand stays, Claire turns hers over, looks at Olivia without looking away and draws her into a kiss; the dream answers what she did not say. Then she wakes up alone on Saturday morning. This shot (SH19) is THE DREAM.
SHOT: 100mm macro on a locked tripod; the camera does not move. No zoom, no cut.
COMPOSITION: Exactly the first frame: the two hands clasped tight on the glowing glass, Claire's with the dark-red silk cuff from the LEFT, Olivia's from the TOP-RIGHT; the watch lying on the glass at the RIGHT.
WHO IS IN THE FRAME: hands only, framed below the faces. Nobody else.
EXPRESSION: —
PERFORMANCE, SECOND BY SECOND:
- 0.0-2.0 s: the hands hold tight, fingers laced.
- 2.0-4.0 s: they squeeze harder; neither lets go.
- 4.0-6.0 s: the glow of the glass rises, brighter and brighter, washing over the hands.
- 6.0-8.0 s: the glow blooms into pure white and fills the frame.
LAST FRAME: Pure white.
WHAT NEVER HAPPENS: The hands never let go. No third hand. No ring on Olivia's hand in this shot (as in the first frame). No text appears. No cut, no zoom.
DIALOGUE: none. Nobody speaks.
SETTING: A DREAM. Only one thing exists: a large light table, its frosted glass top glowing warm amber from below, in a brushed-steel frame. Everything else is pure black: no walls, no room, no windows. Claire is on the LEFT side of the table, Olivia on the RIGHT.
LIGHT: Only the warm amber glow of the light table, coming from below and lighting faces, hands and silk from underneath; deep black everywhere else.
COLOR AND TEXTURE: Cinematic 35mm film look, fine grain, warm amber dream color, deep blacks. No graphic effects, no text.
SOUND: Silence at the white (the music cuts in post). No music generated.
AVOID: a redrawn, mirrored or edited first frame, a polite or quick kiss, stiff bodies, arms hanging at the sides, a space between their bodies in a kiss, pulling apart, copper hair on Claire, freckles on Claire, rings on Claire, a watch on Olivia, a second mole on Olivia, the tattoo on the wrong arm, walls, windows or any room around the table, readable text or brands, extra people, music, any change of face during the shot, any cut or zoom not written.
```

## G19 · SH20 · Depois: Claire junto a Olivia; "Wake up, Claire." (UNCUT_ONLY)

- **Anexar:** CLAIRE (today, 35) = `claire_REALISTA_retrato_V02.png`; OLIVIA (today, 33) = `olivia_REALISTA_retrato_V01.jpg`; REF_SH20 = `TSBU_S01E04_CO_SH20_KF_V02.png` como **frame inicial**
- **Cortes:** SH20 · 8.0 s · usar 0,0–8,0 s
- **Conferir (G2):** primeiro frame idêntico ao keyframe; 8 s.

```
Generate one video: exactly 8 seconds, 16:9, with Omni, using the attached characters CLAIRE (today, 35) and OLIVIA (today, 33) and the reference frame REF_SH20 as the FIRST FRAME, EXACTLY as it is: same framing, same people, same hands, same sides. Do not edit, mirror, widen or redraw the image. Use the prompt below EXACTLY as written; do not add, change or improve anything.

CONTINUITY: The Space Between Us, episode 4, cold open "Two Seconds". The night after Claire's hand stayed under Olivia's on the light table for two seconds and she pulled it away, Claire dreams the touch again: this time Olivia's hand stays, Claire turns hers over, looks at Olivia without looking away and draws her into a kiss; the dream answers what she did not say. Then she wakes up alone on Saturday morning. This shot (SH20) is THE DREAM.
SHOT: 50mm lens on a locked tripod, high angle over the table; the camera does not move. No zoom, no cut.
COMPOSITION: Exactly the first frame: seen from above, the two women lying side by side on the glowing glass; Claire at the bottom, eyes closed, at peace, her red blouse loose on her shoulders over the black camisole; Olivia above her in the black tank top, her arm behind Claire's head, her fingers in Claire's hair, her lips at Claire's ear.
WHO IS IN THE FRAME: CLAIRE (today, 35) and OLIVIA (today, 33). Nobody else.
EXPRESSION: CLAIRE EXP-C-54; OLIVIA EXP-O-50: tender, a little sad.
PERFORMANCE, SECOND BY SECOND:
- 0.0-3.0 s: stillness; Olivia's fingers move slowly in Claire's hair; Claire breathes, a faint smile.
- 3.0-5.0 s: Olivia brings her lips to Claire's ear.
- 5.0-7.0 s: Olivia whispers, very softly, into her ear: "Wake up, Claire."
- 7.0-8.0 s: hold; Claire's smile fades a little, her eyes still closed.
LAST FRAME: Olivia's lips at Claire's ear; Claire's eyes closed.
WHAT NEVER HAPPENS: Claire does not open her eyes. Nobody else speaks. The clothes stay as in the first frame. No text appears. No cut, no zoom.
DIALOGUE: OLIVIA whispers once, at 5.0-7.0 s: "Wake up, Claire." Nobody else speaks.
CLAIRE (today, 35): Claire Bennett, 35: dark-brown wavy hair below the shoulders with curtain bangs (never copper), strong dark eyebrows, dark-brown eyes, fair skin with no freckles, wine-red lipstick; small gold hoops; ONE dark-red drop pendant on a thin gold chain; no rings. In the dream she wears a dark-red silk blouse over a black silk camisole, black trousers and a black leather belt; a silver-case white-dial watch with a black leather strap on her LEFT wrist until the watch is taken off (SH10).
OLIVIA (today, 33): Olivia Hayes, 33: hazel-green eyes, natural dark-blond eyebrows, light soft freckles, ONE small mole just below her lower lip on HER LEFT side, natural lips with no lipstick; dark-blond wavy hair in a messy bun (loose and down from SH11 on); small gold hoops; ONE thin gold ring on her RIGHT hand only; ONE small fine-line camera tattoo on the inner LEFT forearm near the wrist; no watch. She wears an open olive-green utility shirt over a black tank top (the shirt comes off in SH15).
SETTING: A DREAM. Only one thing exists: a large light table, its frosted glass top glowing warm amber from below, in a brushed-steel frame. Everything else is pure black: no walls, no room, no windows. Claire is on the LEFT side of the table, Olivia on the RIGHT.
LIGHT: Only the warm amber glow of the light table, coming from below and lighting faces, hands and silk from underneath; deep black everywhere else.
COLOR AND TEXTURE: Cinematic 35mm film look, fine grain, warm amber dream color, deep blacks. No graphic effects, no text.
SOUND: OLIVIA (whisper, right at the ear): "Wake up, Claire." Breathing. No music generated.
AVOID: a redrawn, mirrored or edited first frame, a polite or quick kiss, stiff bodies, arms hanging at the sides, a space between their bodies in a kiss, pulling apart, copper hair on Claire, freckles on Claire, rings on Claire, a watch on Olivia, a second mole on Olivia, the tattoo on the wrong arm, walls, windows or any room around the table, readable text or brands, extra people, music, any change of face during the shot, any cut or zoom not written.
```

## G20 · SH21 · Corte seco: Claire acorda; a manhã fria (COMMON)

- **Anexar:** CLAIRE (today, 35, waking) = `claire_REALISTA_retrato_V02.png`; REF_SH21 = `TSBU_S01E04_CO_SH21_KF_V02.png` como **frame inicial**
- **Cortes:** SH21 · 4.0 s · usar 0,0–4,0 s
- **Conferir (G2):** primeiro frame idêntico ao keyframe; 8 s.

```
Generate one video: exactly 8 seconds, 16:9, with Omni, using the attached character CLAIRE (today, 35, waking) and the reference frame REF_SH21 as the FIRST FRAME, EXACTLY as it is: same framing, same people, same hands, same sides. Do not edit, mirror, widen or redraw the image. Use the prompt below EXACTLY as written; do not add, change or improve anything.

CONTINUITY: The Space Between Us, episode 4, cold open "Two Seconds". The night after Claire's hand stayed under Olivia's on the light table for two seconds and she pulled it away, Claire dreams the touch again: this time Olivia's hand stays, Claire turns hers over, looks at Olivia without looking away and draws her into a kiss; the dream answers what she did not say. Then she wakes up alone on Saturday morning. This shot (SH21) is THE WAKING, Saturday morning.
SHOT: 85mm lens on a locked tripod, at pillow level; the camera does not move. No zoom, no cut.
COMPOSITION: Exactly the first frame: Claire's face close on the white pillow, the black silk pajama at the RIGHT, cold morning light.
WHO IS IN THE FRAME: CLAIRE (today, 35, waking). Nobody else.
EXPRESSION: EXP-C-52.
PERFORMANCE, SECOND BY SECOND:
- 0.0-1.0 s: her eyes are open, heavy, still in the dream.
- 1.0-3.0 s: she understands: a slow blink; her lips close.
- 3.0-4.0 s: a held breath; her eyes stay on nothing.
- 4.0-8.0 s: hold, still.
LAST FRAME: Claire awake on the pillow, eyes open, holding it in.
WHAT NEVER HAPPENS: No tears fall. She does not sit up. Nobody else is in the room. No text appears. No cut, no zoom.
DIALOGUE: none. Nobody speaks.
CLAIRE (today, 35, waking): Claire Bennett, 35, just woken: the same face, dark-brown wavy hair with curtain bangs, messy from sleep; no lipstick, no makeup; fair skin with no freckles; a black silk pajama with white piping; the silver-case white-dial watch with a black leather strap on her LEFT wrist.
SETTING: Saturday morning, October 25: Claire's bedroom high in a Manhattan apartment tower: white pillows and white bedding; a dark wooden nightstand with a glass of water and a short strip of orange film negative (three square frames) on it; a window behind with soft, far city light.
LIGHT: Cold, clear morning light from the window, bluish-white and soft (a clear, cold autumn day, 9 °C); no golden light, no warm lamp.
COLOR AND TEXTURE: Photorealistic, natural skin texture, cool tones, fine 35mm grain. No graphic effects, no text.
SOUND: The silence of the room; the city far away. No music generated.
AVOID: a redrawn, mirrored or edited first frame, a polite or quick kiss, stiff bodies, arms hanging at the sides, a space between their bodies in a kiss, pulling apart, copper hair on Claire, freckles on Claire, rings on Claire, a watch on Olivia, a second mole on Olivia, the tattoo on the wrong arm, golden or warm light, readable text or brands, extra people, music, any change of face during the shot, any cut or zoom not written.
```

## G21 · SH22 · A mão espalmada no lado vazio da cama (COMMON)

- **Anexar:** REF_SH22 = `TSBU_S01E04_CO_SH22_KF_V01.png` como **frame inicial** (só o keyframe, N76)
- **Cortes:** SH22 · 5.0 s · usar 0,0–5,0 s
- **Conferir (G2):** primeiro frame idêntico ao keyframe; 8 s.

```
Generate one video: exactly 8 seconds, 16:9, with Omni, using the reference frame REF_SH22 as the FIRST FRAME, EXACTLY as it is: same framing, same people, same hands, same sides. Do not edit, mirror, widen or redraw the image. Use the prompt below EXACTLY as written; do not add, change or improve anything.

CONTINUITY: The Space Between Us, episode 4, cold open "Two Seconds". The night after Claire's hand stayed under Olivia's on the light table for two seconds and she pulled it away, Claire dreams the touch again: this time Olivia's hand stays, Claire turns hers over, looks at Olivia without looking away and draws her into a kiss; the dream answers what she did not say. Then she wakes up alone on Saturday morning. This shot (SH22) is THE WAKING, Saturday morning.
SHOT: 100mm macro on a locked tripod; the camera does not move. No zoom, no cut.
COMPOSITION: Exactly the first frame: Claire's LEFT hand flat on the empty white sheet, the silver watch on her wrist, the black pajama cuff with white piping at the RIGHT.
WHO IS IN THE FRAME: hands only, framed below the faces. Nobody else.
EXPRESSION: —
PERFORMANCE, SECOND BY SECOND:
- 0.0-2.0 s: the hand rests flat on the empty side of the bed, exactly as it lay on the glass.
- 2.0-3.5 s: the fingers press very lightly into the sheet.
- 3.5-8.0 s: hold, still.
LAST FRAME: The hand flat on the empty sheet.
WHAT NEVER HAPPENS: No other hand appears. The hand does not leave the sheet. No text appears. No cut, no zoom.
DIALOGUE: none. Nobody speaks.
SETTING: Saturday morning, October 25: Claire's bedroom high in a Manhattan apartment tower: white pillows and white bedding; a dark wooden nightstand with a glass of water and a short strip of orange film negative (three square frames) on it; a window behind with soft, far city light.
LIGHT: Cold, clear morning light from the window, bluish-white and soft (a clear, cold autumn day, 9 °C); no golden light, no warm lamp.
COLOR AND TEXTURE: Photorealistic, natural skin texture, cool tones, fine 35mm grain. No graphic effects, no text.
SOUND: The sheet. No music generated.
AVOID: a redrawn, mirrored or edited first frame, a polite or quick kiss, stiff bodies, arms hanging at the sides, a space between their bodies in a kiss, pulling apart, copper hair on Claire, freckles on Claire, rings on Claire, a watch on Olivia, a second mole on Olivia, the tattoo on the wrong arm, golden or warm light, readable text or brands, extra people, music, any change of face during the shot, any cut or zoom not written.
```

## G22 · SH23 · O criado-mudo: a tira; a mão de Claire se fecha no lençol → TITLE (COMMON)

- **Anexar:** CLAIRE (today, 35, waking) = `claire_REALISTA_retrato_V02.png`; REF_SH23 = `TSBU_S01E04_CO_SH23_KF_V02.png` como **frame inicial**
- **Cortes:** SH23 · 4.0 s · usar 0,0–4,0 s
- **Conferir (G2):** primeiro frame idêntico ao keyframe; 8 s.

```
Generate one video: exactly 8 seconds, 16:9, with Omni, using the attached character CLAIRE (today, 35, waking) and the reference frame REF_SH23 as the FIRST FRAME, EXACTLY as it is: same framing, same people, same hands, same sides. Do not edit, mirror, widen or redraw the image. Use the prompt below EXACTLY as written; do not add, change or improve anything.

CONTINUITY: The Space Between Us, episode 4, cold open "Two Seconds". The night after Claire's hand stayed under Olivia's on the light table for two seconds and she pulled it away, Claire dreams the touch again: this time Olivia's hand stays, Claire turns hers over, looks at Olivia without looking away and draws her into a kiss; the dream answers what she did not say. Then she wakes up alone on Saturday morning. This shot (SH23) is THE WAKING, Saturday morning.
SHOT: 50mm lens on a locked tripod; the camera does not move; focus stays on the strip of film. No zoom, no cut.
COMPOSITION: Exactly the first frame: the dark wooden nightstand in the foreground with the short orange strip of film negative in focus and a glass of water at the LEFT; behind, slightly soft, Claire lying in bed in the black pajama, her LEFT hand with the silver watch gripping the sheet, her eyes on the strip.
WHO IS IN THE FRAME: CLAIRE (today, 35, waking). Nobody else.
EXPRESSION: EXP-C-41.
PERFORMANCE, SECOND BY SECOND:
- 0.0-2.0 s: Claire looks at the strip; still.
- 2.0-3.5 s: her hand closes slowly on the sheet.
- 3.5-4.0 s: still.
- 4.0-8.0 s: hold.
LAST FRAME: The strip in focus; Claire's hand closed on the sheet behind.
WHAT NEVER HAPPENS: The focus stays on the strip. The strip does not move. No tears fall. No text appears. No cut, no zoom.
DIALOGUE: none. Nobody speaks.
CLAIRE (today, 35, waking): Claire Bennett, 35, just woken: the same face, dark-brown wavy hair with curtain bangs, messy from sleep; no lipstick, no makeup; fair skin with no freckles; a black silk pajama with white piping; the silver-case white-dial watch with a black leather strap on her LEFT wrist.
SETTING: Saturday morning, October 25: Claire's bedroom high in a Manhattan apartment tower: white pillows and white bedding; a dark wooden nightstand with a glass of water and a short strip of orange film negative (three square frames) on it; a window behind with soft, far city light.
LIGHT: Cold, clear morning light from the window, bluish-white and soft (a clear, cold autumn day, 9 °C); no golden light, no warm lamp.
COLOR AND TEXTURE: Photorealistic, natural skin texture, cool tones, fine 35mm grain. No graphic effects, no text.
SOUND: The sheet; the silence. No music generated.
AVOID: a redrawn, mirrored or edited first frame, a polite or quick kiss, stiff bodies, arms hanging at the sides, a space between their bodies in a kiss, pulling apart, copper hair on Claire, freckles on Claire, rings on Claire, a watch on Olivia, a second mole on Olivia, the tattoo on the wrong arm, golden or warm light, readable text or brands, extra people, music, any change of face during the shot, any cut or zoom not written.
```
