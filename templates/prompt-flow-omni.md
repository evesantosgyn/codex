# Modelo de prompt: Google Flow · Omni (FLOW 1.0)

> Padrão: `00_ESTUDIO/10_FLOW-1.0_biblia-producao-google-flow.md` §7. Sempre em inglês; só a fala fica no idioma da cena.
> Os blocos seguem sempre esta ordem. O bloco CONTINUITY só entra quando o anexo é um frame de referência. Troque o que está entre `< >`.
> Gere no **painel do agente, à direita**, sempre com "exactly 8 seconds" e "word for word".

```
Generate one video: exactly 8 seconds, 16:9, with Omni, using the attached <characters by their Flow names> and <the location photo LOC.. / the reference frame REF..>. Use the prompt below EXACTLY as written, word for word. Do not rewrite, shorten, translate or improve it.

CONTINUITY: <only with a REF frame: this shot must cut with the attached reference frame; the background, the light and every element stay exactly where they are in it>.

SHOT: <Series> S<nn>E<nn>, scene <n>, shot <n>. Story day <n>, <date>, <time>. A fiction drama scene, not an interview, not a vlog, not a behind-the-scenes clip. <Framing>. Fixed framing: the frame never moves, no zoom, no pan, no shake. Eye-level, <85mm> lens look, shallow depth of field.

WHO IS IN THE FRAME:
<Character>, <body part>, <position on screen>, <focus>, <action>.
Nobody else is in the frame.

EYELINE: <Character> looks at <other>, just <right/left> of the lens. Never into the lens.

STORY MOMENT: <what is at stake, two or three sentences, including what this line is NOT>.

PERFORMANCE, SECOND BY SECOND:
<Emotional signature>. Emotion: <EXP-X-nn>, <label>, intensity <0-3> on a 0-3 scale.
0.0-<t> s: <physical action before the line>
<t>-<t> s: <the line>
<t>-8.0 s: <reaction and exit>

DIALOGUE: <Character> says: "<exact line>"
DELIVERY OF THIS LINE: Function: <...>. Silence: <...>. Pace: <...>. Weight word: <...>. Intonation: <...>. Exit: <...>.
VOICE: <voice>. Only <Character> speaks in this shot.

<NAME>, FACE AND BODY (identity lock, match the attached character exactly):
<identity card + state in the scene>
<NAME>, WARDROBE (look <code>): <wardrobe + state>

SETTING (use the attached location image; keep its elements where they are):
<element + position, one per line>

CLIMATE AND LIGHT: <the scene's climate block>

COLOR AND TEXTURE: <palette>. Photorealistic cinematic drama, 35mm film look with fine natural grain, real skin texture with pores, no beauty retouching, no smoothing. Natural contrast, no oversaturation. Full 16:9 image, no black bars.

SOUND: <ambience>. No music.

AVOID: <this shot's likely errors>; any camera, tripod, microphone, light stand, film crew or filming equipment visible anywhere in the frame; an interview or vlog setup; letterbox black bars; subtitles, captions, logos or any on-screen text; music.
```

## Coluna "usar" do pacote

Todo plano é gerado com 8 s. O pacote de prompts diz qual janela entra no corte (ex.: `usar 1,5–5,5 s`). A duração do card HPS (`direction.duration_s`) é a duração da janela "usar", não a da geração.

## Prompt literal (P-28): blocos obrigatórios a mais

O Omni executa o que está escrito e inventa o que falta. Depois de SHOT, acrescente sempre:

- **Câmera:** lente, altura, distância, foco (o que fica nítido) e movimento ("completely still… no pan, no tilt, no zoom").
- **COMPOSITION:** a posição de cada pessoa e de cada objeto na tela (left/right/center **of the frame**); a mão de cada personagem pelo lado dela (her LEFT hand).
- **FACE VISIBILITY:** como o rosto aparece e que **fica assim o plano inteiro**, ou, se muda, o keyframe de fim (P-27). Plano sem rosto: "NO face is in the frame at any moment".
- **FIRST FRAME** e **LAST FRAME.**
- **PERFORMANCE** com cabeça, olhos, boca e mãos em cada faixa de segundos.
- **WHAT NEVER HAPPENS IN THIS SHOT.**
- O rosto, o corpo, as mãos, as marcas (tatuagem, pinta), as joias e o figurino **por inteiro em todo plano**, mesmo nos planos sem rosto.
- Objetos com medidas, posições e o texto legível exato.

Exemplo completo: `SERIES_001_THE_SPACE_BETWEEN_US/05_STORYBOARDS/S01E03_FLOW/CO/TSBU_S01E03_CO_FLOW-PROMPTS_V02.md`.

## Rosto que muda no plano (P-27)

Se o rosto muda de posição no plano (levanta, vira, sai da sombra), anexe o keyframe de fim (`_KF-END_`) como último quadro. Se não muda, trave em PERFORMANCE e em AVOID: "Her head stays <lowered/in profile> for the whole shot; she never turns her face toward the camera." No G2, compare o último quadro com o retrato.

## Teste final antes de gerar

Leia o prompt como se você fosse o Omni e não conhecesse a história. Troque toda palavra que poderia virar algo errado na tela e preencha todo lugar vazio que poderia ser inventado.
