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

## Lições do EP04 montado (N98): regras fixas

Vieram da análise da Parte 1 do EP04 (8:02, 127 planos). Valem para todo pacote novo, de imagem e de vídeo.

### 1. Objeto que muda de estado: nunca o gesto inteiro num plano só

Relógio que sai do pulso, porta que fecha, luz que acende, embrulho que abre, cartão que vira. O motor às vezes mostra o estado final cedo demais, e a mão continua o gesto sobre o nada (o relógio do EP04, que "dançou" já fora do pulso).

- Cada plano mostra **até** a mudança **ou a partir** dela. O corte esconde a passagem.
- O motor tende a **inverter** a ação: no bruto do cold open do EP04 (0:32–0:35), o plano de tirar o relógio saiu com o relógio já fora, pendurado na mão, **voltando** para o pulso. Por isso, o estado inicial é escrito no primeiro segundo (*"0.0 s: the watch is ON her LEFT wrist, strap buckled"*) e o final no último.
- O estado fica travado em WHAT NEVER HAPPENS, com o lado e o objeto: *"The watch stays ON her LEFT wrist for the whole shot; it is never taken off in this shot."*
- Se o gesto precisa aparecer, a geração termina **no começo** do gesto, e o plano seguinte começa com o estado novo, com o seu próprio keyframe.
- Quando o estado muda dentro do plano de propósito, escrever o segundo exato e o estado antes e depois: *"0.0–3.0 s: the window is dark. 3.0 s: a click; from then on the window glows."*

### 2. O rosto não pode mudar entre as cenas nem dentro do plano

No EP04, Claire saiu com outro rosto na SC001 (mais fino, mais velho, sobrancelhas fracas, sem franja), e com o rosto certo no cold open, na SC004 e na SC005.

- **Anexar a referência da personagem em todo plano em que o rosto se lê**, inclusive nos médios e gerais, não só nos closes.
- A linha de identidade começa pelos **traços que mais derivam**, antes do figurino:
    - **Claire:** sobrancelhas escuras grossas e retas, franja (hoje), rosto cheio de maçãs marcadas, sem sardas;
    - **Olivia:** sardas, a pinta no queixo, cabelo loiro-escuro ondulado;
    - **Maya:** cachos curtos castanhos, olhos verdes, sardas leves;
    - **June:** cabelo liso escuro na altura da clavícula, sardas leves.
- Frase fixa em todo prompt com rosto: *"Same face as the attached <NAME> from the first to the last frame: the face does not age, thin, soften or change; the brows, the nose and the jaw stay exactly the same."*
- **G2:** comparar o primeiro, o meio e o último quadro de cada take com o retrato, lado a lado. Se uma cena inteira derivar, refazer a cena toda com a referência, não plano a plano.

### 3. Cortes limpos: nada de quadro intruso

No EP04 entraram 6 quadros (0,2 s) de outro plano aos 0:45.

- O LAST FRAME de todo prompt termina num **quadro parado de 1 a 2 s**, sem ação, para o montador ter onde cortar.
- **QC do corte (G3):** antes de exportar, rodar a detecção de cortes; **nenhum plano com menos de 0,5 s** sem estar escrito na decupagem.

### 4. Som: o silêncio também é escrito

No EP04, o silêncio da vinheta (1:31 a 1:43) é **escolha artística da casa**: a música cresce e se prolonga no fim, e o silêncio do título é a pausa antes. O público gostou. Fica como assinatura.

- O handoff diz, trecho a trecho, onde há **música, ambiente ou silêncio de propósito**, incluindo o silêncio da vinheta.
- **QC do corte (G3):** um silêncio acima de 3 s que não estiver escrito no handoff vira pergunta para a Evelin, não correção automática.

### 5. Beijo e intimidade: nunca tímido

No cold open do EP04, os beijos saíram curtos e contidos perto da série de referência. A correção já virou regra (N75, N78, N83, N97) e entra em todo prompt de beijo:

- **Duração:** em cada geração de 8 s, os lábios ficam juntos **de 4 a 5 s ou mais**, escrito segundo a segundo. Um beijo de cena principal tem **take A + take B** (16 s), com o B feito com **Estender** a partir do A aprovado.
- **Corpo, não só lábios (N78):** quatro fases escritas no prompt: (1) o quase-beijo, testas e respiração; (2) o primeiro contato, lento; (3) o aprofundamento, com as cabeças mudando de ângulo e as mãos se movendo (rosto, maxilar, nuca, cabelo, a roupa puxada para perto); (4) a separação lenta, as testas ainda encostadas.
- **O depois também é plano (N97):** testas encostadas, olhos fechados, o sorriso pequeno. É onde o público respira com elas.
- **Linguagem neutra e fotográfica (N77):** descrever o que está no quadro, sem as palavras que disparam o filtro.
- **Proibido:** *"a short kiss", "a peck", "a quick kiss"*, e separar antes do segundo 6.
- **G2:** medir no take quantos segundos os lábios ficam juntos. Menos de 4 s, refazer.

## Lições das correções do EP04 na pós (N99)

Vieram das correções que a Evelin pediu ao Pedro na Parte 1 do EP04 (prints do WhatsApp). Cada uma foi um defeito que o prompt deveria ter evitado.

### 6. A mesma pessoa duas vezes no quadro

Na SC005 (6:53, 7:13 e 7:23), Olivia apareceu duas vezes: no centro e no ombro desfocado do primeiro plano, que era de Claire. A pós resolveu com zoom para empurrar a sobra para fora do quadro.

- Em todo plano **por cima do ombro**, o ombro do primeiro plano é nomeado com a pessoa e os traços que a separam: *"The blurred shoulder and hair on the LEFT edge belong to CLAIRE: long dark-brown hair, dark charcoal coat. It is NOT Olivia."*
- WHO IS IN THE FRAME diz o número exato: *"Exactly two people: Claire (foreground, back of her head and shoulder only) and Olivia. There is only ONE Olivia in the frame."*
- WHAT NEVER HAPPENS: *"Olivia never appears twice; no second copy of any person."*
- Preferir o ombro do primeiro plano **escuro e bem desfocado**, ocupando no máximo um quinto do quadro.

### 7. A boca fora do som

Na SC005 (6:56) e na van (3:27), a boca se mexeu antes ou depois da voz. A pós atrasou ou adiantou o som.

- A fala começa num **segundo exato, nunca antes de 1,0 s**, e a boca fica **fechada até lá**: *"0.0–1.5 s: her lips stay closed. 1.5–3.5 s: she says: '...'. 3.5–8.0 s: her lips close and stay closed."*
- Uma fala por geração, curta o bastante para caber na faixa escrita.
- **G2:** medir a defasagem entre a boca e a voz. Até 3 quadros, a pós corrige deslizando o som; acima disso, refazer.

### 8. Gente que aparece do nada

Na porta de saída da SC004 (5:25), uma figura escura de capuz surgiu atrás de Olivia ("o espírito obsessor").

- Em todo plano com porta, corredor, janela ou fundo escuro: *"Nobody else is in the frame at any moment. No figure appears in the background, in the doorway or in the shadows; nobody enters."*
- Fundos escuros com cabideiro, casacos pendurados ou silhuetas viram gente: descrever o fundo com objetos nomeados (*"coats hanging on hooks, empty, no one wearing them"*).

### 9. O objeto muda de forma entre os planos

No take bruto do cold open do EP04, a mesa de luz era **retangular** nos planos gerais e **redonda** nos inserts do relógio e das mãos (0:33 e 1:20 do bruto). Esses inserts saíram no corte final.

- Todo objeto que aparece em mais de um plano leva **forma, material e medida** em todos os prompts, inclusive nos inserts: *"the light table: a RECTANGULAR glowing glass top, about 120 × 80 cm, with a brushed steel frame and square corners; never round."*
- Nos inserts, anexar o keyframe do insert **e** dizer de qual plano geral ele é parte.
- **G2:** comparar a forma do objeto no insert com a do plano geral.

## Teste final antes de gerar

Leia o prompt como se você fosse o Omni e não conhecesse a história. Troque toda palavra que poderia virar algo errado na tela e preencha todo lugar vazio que poderia ser inventado.

## Trilha incidental (N100)

Todo pacote do Flow leva, no handoff, uma **folha de cues** da trilha incidental para o **Pedro**, que faz e coloca a música incidental na montagem (N102). As canções são da Evelin. **Nenhuma música entra no prompt do Flow.**

| Cue | Planos | Entra (s) | Sai (s) | Clima | Instrumentação | Andamento | Dinâmica / respiro |
|---|---|---|---|---|---|---|---|

- Marcar os silêncios escolhidos (a vinheta em silêncio é assinatura da casa).
- Marcar onde a música cresce e se prolonga no fim.
- Nunca nomear faixa de terceiros; descrever o som.

## Beijo como diálogo (N103)

10. **Troca de iniciativa.** Antes do contato, a decisão em quadro (largar o objeto, procurar a outra). Cada fase muda algo: outro ângulo de cabeça, outra mão, outro ponto de contato (nuca, roupa, rosto); nunca a mesma posição depois da pausa. Uma inicia, a outra procura o beijo seguinte, e o gesto de uma muda o que a outra faz. A mão continua de onde parou: escrever a posição dela no LAST FRAME de um take e no FIRST FRAME do seguinte. Fechar com a reação de quem recebeu a iniciativa. No prompt, dizer quem inicia cada beijo. **G2 sem som:** quem iniciou o primeiro? quem procurou o segundo? que gesto mudou a outra? a mão continuou no lugar?
