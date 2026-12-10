# Bíblia de Produção no Google Flow (FLOW 1.0)

> **Origem:** "Bíblia de Produção no Google Flow", The Long Harvest · Herframe Pictures, Évelin, 2026-12-09 (PDF de 17 páginas, recebido em 2026-12-10). Foi validada no teste da SC003 do S01E01 de *The Long Harvest* (TLH), em dezembro de 2026.
> **Transcrição fiel para o repositório**, em português, com os exemplos da TLH preservados como exemplos. A adaptação de cada série fica na pasta dela: TSBU em `SERIES_001_THE_SPACE_BETWEEN_US/01_SERIES_BIBLE/flow-adaptacao-TSBU_V01.md`.
> **Status no estúdio:** padrão de produção de **vídeo** da Herframe no Google Flow, com o modelo **Omni 1.2 Flash**. Vale para a TLH e para qualquer série que siga o mesmo fluxo. A relação com o HPS 1.0 está na seção 12.

## 1. Escopo e responsáveis

| Papel | Quem | Responsabilidade |
|---|---|---|
| Direção criativa | Evelin | Roteiro, visão, aprovação final do corte |
| Direção técnica | Pedro | Conta do Flow, créditos, entrega e masterização |
| Direção de prompts e continuidade | Claude | Escreve os prompts, aprova cada take (G2), mantém o Continuity Log |

**Os quatro gates**
1. **G1, pré-produção:** as personagens criadas no Flow e as fotos de locação aprovadas na luz de cada cena.
2. **G2, take:** cada vídeo gerado passa pela checklist da seção 8 antes de entrar no corte.
3. **G3, corte:** a cena montada é vista inteira, conferindo o olhar, o fundo, a luz e o ritmo entre os planos.
4. **G4, entrega:** master em 1080p a 24 fps. O 4K só vem depois que o episódio for validado.

**Documentos ligados:** as Bíblias HPS 1.0 (personagem, locação, figurino), o Continuity Log e os pacotes de prompts por episódio, no Drive, na pasta `VEO3_FLOW/PROMPTS`.

## 2. Preparação no Flow (G1)

Nada é gerado antes de as personagens existirem no Flow e de as fotos de locação estarem na luz certa de cada cena.

**Personagens (aba Personagens)**
1. Criar uma personagem por pessoa da série, com o mesmo nome do roteiro.
2. Anexar o retrato canônico de frente e a foto de corpo inteiro com o figurino principal.
3. Escolher a voz e salvar o texto de interpretação.
4. Preencher a info com a ficha de identidade da Bíblia de Personagem.

(TLH: Camille, voz Erinome, criada; Teresa, voz Despina, criada; Amélia, Rui e Jess a criar.)

**Locações (Biblioteca, pasta LOCAÇÕES)**
- Cada locação tem uma foto por condição de luz: meio-dia, golden hour, noite e assim por diante.
- A foto anexada manda mais que o texto (regra L11). Por isso nunca se anexa a versão dourada numa cena de meio-dia.
- As fotos são feitas com o Nano Banana 2.1 e aprovadas antes de qualquer vídeo.
- **Nome da foto:** `LOC<número>_<LUGAR>_<LUZ>`, por exemplo `LOC05_VINHAS_MEIODIA`.
- **Contraplano:** o lado oposto leva `_CONTRA`, por exemplo `LOC05_VINHAS_CONTRA_MEIODIA`.
- **Estado da cena:** a foto já mostra o lugar como ele está na cena. Exemplo: o lagar vazio e molhado na SC005; a adega com uma lamparina só na SC006.

**Nomes de arquivo (TLH)**

| Tipo | Padrão | Exemplo |
|---|---|---|
| Take bruto | `TLH_S01E01_<cena>_<plano>_RAW_V<nn>.mp4` | `TLH_S01E01_SC003_SH14_RAW_V02.mp4` |
| Frame de referência | `REF_<cena>_<eixo>.png` | `REF_SC003_A.png` |
| Corte de cena | `TLH_S01E01_<cena>_CORTE_V<nn>.mp4` | `TLH_S01E01_SC003_CORTE_V01.mp4` |
| Teste | acrescentar `_TESTE` | `TLH_S01E01_SC003_TESTE_CORTE_SH06-SH08-SH14.mp4` |

## 3. Como o Omni pensa: os sete princípios

O Omni não entende a história. Ele transforma cada palavra do prompt em algo visível ou audível e inventa o que ficou faltando.

1. **Toda palavra vira imagem.** O Omni não separa a instrução de cena do resto. Se o prompt diz "tripod", aparece um tripé. Se diz "summer", o céu fica azul de cartão-postal. Antes de escrever uma palavra, pergunte: "se isso aparecer na tela, está certo?"
2. **O que não foi dito é inventado.** Um ombro sem dono vira um ombro nu. Um fundo sem descrição muda a cada plano. Uma fala sem ritmo sai corrida. O prompt fecha todas as portas que importam no plano: quem, onde, quando, como e o que não pode acontecer.
3. **A imagem anexada vence o texto.** Quando a foto e o texto discordam, a foto ganha. A luz, a paleta e o cenário vêm do anexo. O texto só consegue reforçar o anexo, nunca desmenti-lo.
4. **O Omni mostra ações, não sentimentos.** "Ela está magoada" não tem imagem. "As mãos param, o maxilar trava, os olhos seguram um segundo a mais e saem" tem. Toda emoção é traduzida em corpo, rosto, respiração e voz.
5. **O tempo precisa ser dito.** Oito segundos sem roteiro viram uma ação só, repetida. Marcar o que acontece em cada trecho (0–2 s, 2–5 s, 5–8 s) dá começo, meio e fim ao plano, e deixa espaço para a emoção antes e depois da fala.
6. **Proibir nomeia o que se quer evitar, e por isso o AVOID é o último bloco.** No corpo do prompt, escreva sempre no positivo o que deve acontecer ("fixed framing", "full 16:9 image"). Os erros prováveis vão só no AVOID, no fim, em forma de lista.
7. **Cada plano nasce sozinho.** O Omni não lembra o plano anterior. Tudo o que tem de ser igual entre os planos (rosto, figurino, luz, fundo, olhar) é repetido em todo prompt ou vem de um anexo. Continuidade é trabalho do prompt, não do modelo.

## 4. Do roteiro ao prompt: o método em oito passos

Primeiro se decide o que o plano significa, depois o que se vê, depois o que se ouve, e só então se escreve.

1. **Entender o momento.** Qual é a função deste plano na cena? O que a personagem quer e o que esconde? Quem ganha e quem perde o poder aqui? → **STORY MOMENT**.
2. **Definir o que se vê.** Quem está em quadro, que parte de cada corpo, onde na tela, quem está em foco? Que enquadramento serve à emoção (o close mostra os olhos, o plano médio mostra as mãos, o plano aberto mostra a solidão)? → **SHOT**, **WHO IS IN THE FRAME** e **EYELINE**.
3. **Traduzir a emoção em corpo.** Que código EXP e que intensidade? Pela assinatura da personagem, onde a emoção aparece primeiro: nas mãos, nos olhos, na respiração? → primeira linha do **PERFORMANCE**.
4. **Dividir os 8 segundos.** O que acontece antes da fala (a preparação), durante (a fala) e depois (a reação)? Onde está a janela que vai para o corte? → linhas com tempo do **PERFORMANCE**.
5. **Desenhar a fala.** Para que serve a fala? Onde fica o silêncio: antes, dentro ou depois? Qual é a palavra de peso? A entonação sobe ou cai? Como a personagem sai da fala? → **DIALOGUE** e **DELIVERY**.
6. **Travar a continuidade.** Que rosto, figurino e estado do corpo a cena exige (suor, poeira, queimadura)? Que fundo e que anexo: a foto de locação ou o frame de referência do eixo? → **FACE**, **WARDROBE** e **SETTING**.
7. **Fechar o mundo.** Que dia, hora, temperatura, céu e som a Bíblia dá para esta cena? → **CLIMATE AND LIGHT**, **COLOR** e **SOUND**.
8. **Prever o erro.** O que o Omni vai inventar se puder? Olhe a tabela de erros conhecidos e pense no plano: uma pessoa a mais, o olhar para a lente, a pausa no lugar errado, uma palavra extra. → **AVOID**.

**Teste final antes de gerar:** leia o prompt como se você fosse o Omni e não conhecesse a história. Troque toda palavra que poderia virar algo errado na tela. Preencha todo lugar vazio que poderia ser inventado.

### Exemplo resolvido (TLH SC003 SH14)

Linha do roteiro: *"Teresa stops working, faces her fully, calm and final: Not before the harvest."*

| Passo | Decisão | Por quê |
|---|---|---|
| 1 | STORY MOMENT: "This line is NOT a wound like Teresa's earlier 'You don't remember me': this time Teresa is in full control. It is a wall, a fact, the rule of this land. … The person who is thrown is Camille." | Sem dizer que não é uma ferida, o Omni repete a emoção do plano mais forte da cena e Teresa sai com os olhos molhados |
| 2 | Over-the-shoulder: "Camille, out of focus, seen from behind: only the back of her head and her right shoulder, filling the right fifth of the frame … Fully clothed, no bare skin. Her face is never visible; she does not turn around." | Cada detalhe fecha uma porta que o Omni já tinha aberto num take anterior (o ombro nu; Camille ao lado em vez de à frente) |
| 3 | EXP-TER-04, limite, intensidade 1; pela assinatura de Teresa, a emoção aparece primeiro nas mãos: elas param | |
| 4 | 0,0–1,5 s: trabalha na videira, olhos baixos, os lábios se apertam um pouco (a paciência acabando) · 1,5–2,5 s: as mãos param, o barbante cai, ela endireita o corpo e olha (o silêncio que corta Camille) · 2,5–4,5 s: a fala (o muro) · 4,5–6,5 s: sustenta o olhar, um piscar lento; o ombro de Camille sobe (quem perdeu o chão) · 6,5–8,0 s: volta ao trabalho ("a conversa acabou") | A fala sozinha dura 2 s. Os outros 6 s contam a história e dão ao montador a janela de corte (1–7 s) |
| 5 | "DELIVERY OF THIS LINE: Function: a limit: the rule of this land, not a wound. Silence: the silence of her hands stopping comes BEFORE the line; NO pause inside it. Pace: measured, normal, in one breath. Weight word: harvest. Intonation: clean, level, falling and final." | A versão antiga, "Not before… the harvest.", fazia Teresa hesitar. Hesitação é fraqueza, o contrário do que a cena pede |
| 6 | O rosto e o figurino T01 no estado da cena: suor, poeira, fios presos na têmpora, "absolutely NO freckles". O fundo vem do frame de referência da SH08, com cada elemento descrito na sua posição | |
| 7 | O bloco de clima do dia 1: fim de agosto, 38 °C, céu branco de calor, cigarras, sem pássaros | |
| 8 | AVOID: pausa no meio da fala, voz tremendo, olhos molhados, Teresa desviando o olhar primeiro, o rosto de Camille, Camille ao lado em vez de à frente, uma terceira pessoa | |

**Resultado do teste:** a atuação foi aprovada, com a fala exata, sem pausa e com autoridade. O fundo falhou porque o passo 6 ainda não descrevia a luz por escrito. Essa lição virou a regra L13b.

## 5. Como escrever cada frase

A frase certa é concreta, visível e tem posição. A frase errada é abstrata, deixa espaço vazio ou cita algo que não deveria aparecer.

| Assunto | Falha | Funciona |
|---|---|---|
| Plano parado | "Static camera on a tripod" | "Fixed framing: the frame never moves" |
| Outra pessoa | "A sliver of Camille's shoulder" | "Camille, out of focus, seen from behind: the back of her head and her right shoulder, filling the right fifth of the frame" |
| Olhar | "She looks at Camille" | "She looks just right of the lens, at Camille's eye height. She never looks into the lens" |
| Emoção | "She is hurt" | "Her hands stop; her jaw tightens; she holds the look one second too long, then looks away" |
| Choro contido | "Emotional, almost crying" | "A thin wet shine on her lower lids, no tear" |
| Ritmo da fala | "She speaks slowly" | "Silence BEFORE the line; one real pause after 'You…'; no other pauses" |
| Fala rápida | "Fast" | "Fast, crisp, rehearsed, like a boardroom; only quick breaths at the full stops" |
| Clima | "Summer day" | "Late August, 38 degrees, white-hot pale sky, NOT blue, hard high sun, short sharp shadows" |
| Corpo na cena | "She is hot" | "A sheen of sweat on her forehead and upper lip, strands stuck to her temples, dust on one cheek" |
| Fundo | "Vineyard background" | "Left edge: a schist wall with orange crates. Upper left: the quinta house. Right: the river curving down" |
| Luz | "Same light as before" | "Warm low sun from the left; golden rim on her hair; the right side of her face in soft shade" |
| Idioma | "In Portuguese" | "In European Portuguese with a native northern-Portugal accent (NOT Brazilian Portuguese)" |

**Cinco hábitos de escrita**
- **Posição sempre:** todo elemento importante ganha um lugar na tela (esquerda, direita, canto, quinto do quadro).
- **Tempo sempre:** toda ação tem um trecho em segundos.
- **Maiúsculas só no essencial:** "NO freckles", "NOT blue", "BEFORE the line". Usadas demais, perdem o peso.
- **Repetir e não resumir:** a ficha de identidade e o figurino vão inteiros em todo prompt, mesmo que pareçam repetidos.
- **Inglês simples:** frases curtas, uma ideia por frase. Só a fala fica no idioma da cena.

## 6. Diagnóstico: do erro à causa

Quando um take falha, a causa está quase sempre no prompt, não no azar. Três perguntas, nesta ordem:
1. **Alguma palavra do prompt criou isso?** (princípio 1; ex.: o tripé veio de "on a tripod")
2. **Ficou algum espaço vazio que o Omni preencheu?** (princípio 2; ex.: o ombro nu veio de um ombro sem dono e sem figurino)
3. **O anexo contradiz o texto?** (princípio 3; ex.: a luz dourada veio da foto dourada)

| O que saiu errado | Bloco a revisar |
|---|---|
| Pessoa a mais, corpo errado, posição errada | WHO IS IN THE FRAME |
| Olhar para a lente ou para o lado errado | EYELINE |
| Rosto sem emoção ou com a emoção errada | PERFORMANCE (assinatura, código, intensidade, tempos) |
| Fala corrida, pausa errada, palavra a mais | DIALOGUE, DELIVERY e VOICE |
| Rosto, cabelo ou figurino diferente | FACE e WARDROBE, e a personagem anexada |
| Fundo ou luz diferente do plano anterior | SETTING, CLIMATE e o anexo |
| Objeto, equipamento, texto ou tarja na imagem | Procurar a palavra no prompt e reforçar o AVOID |

**Como corrigir:** mudar só o ponto do erro (o resto do prompt já funcionou; reescrever tudo traz erros novos); uma correção por vez (se dois blocos mudam juntos, não dá para saber qual resolveu); se o erro pode se repetir em outro plano, a correção vira regra no Continuity Log e entra em todos os prompts do pacote.

## 7. Anatomia do prompt

Todo prompt tem os mesmos blocos, sempre na mesma ordem e sempre em inglês. Só a fala sai no idioma da cena. A geração é feita no **painel do agente, à direita**. O editor de Cenas só monta clipes que já existem.

| Ordem | Bloco | O que leva |
|---|---|---|
| 1 | Cabeçalho | Exatamente 8 s, 16:9, Omni, o que está anexado e a ordem de usar o texto palavra por palavra |
| 2 | CONTINUITY | Só quando o anexo é um frame de referência: o plano tem de cortar com ele |
| 3 | SHOT | Episódio, cena, plano, dia da história, hora, "ficção, não entrevista", enquadramento, lente, foco |
| 4 | WHO IS IN THE FRAME | Cada corpo em quadro: quem, que parte, onde na tela, foco, ação. E "ninguém mais" |
| 5 | EYELINE | Para onde cada uma olha em relação à lente. Nunca para a lente |
| 6 | STORY MOMENT | O que está em jogo na cena, em duas ou três frases |
| 7 | PERFORMANCE | Assinatura emocional, código EXP com intensidade e ações com tempo marcado |
| 8 | DIALOGUE + DELIVERY | A fala exata e o perfil de entonação dela |
| 9 | VOICE | A voz da personagem e "só ela fala" |
| 10 | FACE / WARDROBE | Trava de identidade e figurino, com o estado do corpo na cena |
| 11 | SETTING / BACKGROUND | Elementos do fundo, cada um com sua posição na tela |
| 12 | CLIMATE AND LIGHT | Data, hora, temperatura, céu, sol, vegetação, ar |
| 13 | COLOR AND TEXTURE | Paleta da cena e o padrão de textura de filme |
| 14 | SOUND | Ambiente da cena, sem música |
| 15 | AVOID | Os erros prováveis deste plano e as proibições fixas |

**Modelo para copiar** (troque o que está entre `< >`): ver `templates/prompt-flow-omni.md`.

**Regras do cabeçalho**
- **Duração:** sempre "exactly 8 seconds". Pedir "a maior duração possível" gerou um clipe de 15 s.
- **Texto literal:** sempre "word for word". Sem isso, o agente do Flow reescreve e encurta o prompt.
- **Anexos:** nomear o que vai anexado (personagem, foto de locação ou frame de referência). Cada personagem em quadro vai anexada pelo nome do Flow.

## 8. Regras de direção

| Regra | O que exige | Erro que corrige |
|---|---|---|
| **E12 · Emoção em ação** | Assinatura emocional, código EXP, intensidade de 0 a 3 e ações com tempo marcado, sempre no positivo | Teresa sem emoção na primeira SH08 |
| **E13 · Entonação por fala** | Perfil próprio para cada fala: função, silêncio, ritmo, palavra de peso, entonação e saída | A mesma pausa em todas as falas de Teresa |
| **L10 · Todo corpo em quadro é dirigido** | Para cada pessoa em quadro: quem, que parte, onde, figurino, foco e ação | Ombro nu solto, depois Camille ao lado de Teresa |
| **L11 · A foto manda na luz** | A foto anexada já vem na luz e no clima da cena | Luz dourada numa cena de meio-dia |
| **L12 · Clima por cena** | Data, hora, temperatura, céu, sol, vegetação, corpo e som tirados da Bíblia | "Verão, céu azul" contra o cânone de fim de agosto |
| **L13 · Frame de referência por eixo** | O primeiro take aprovado de cada lado vira `REF_<cena>_<eixo>.png` e é anexado nos planos seguintes | O fundo mudando entre os planos |
| **L13b · Luz e posições por escrito** | Mesmo com o frame anexado, o prompt descreve a luz e o lugar de cada elemento | Na SH14, o rio trocou de lado e a casa sumiu |
| **L14 · Nada de equipamento** | Nunca escrever tripé, câmera como objeto ou microfone. Usar "Fixed framing" | Uma câmera num tripé apareceu dentro da SH06 |

**E12, como escrever a emoção.** A emoção vira ação visível com hora marcada. Nunca "ela está triste", e sim o que o corpo faz e quando.
- Assinatura de Teresa (TLH): "Her feeling lives in her hands and her eyes: the hands stop working first, then the eyes hold a second too long and leave; the mouth stays still."
- Assinatura de Camille (TLH): "Her armor is speed: when something hits her she talks faster and more politely; the truth shows in a caught breath, eyes that drop, a voice that goes lower."
- Exemplo certo (SC003 SH08): "0.0-1.5 s: her hands stop first. 1.5-3.0 s: she slowly lifts her eyes to Camille, her jaw tightens. 6.0-8.0 s: she holds Camille's eyes one second too long; a thin wet shine on her lower lids, no tear; then her eyes leave."
- **Intensidade:** 0 é neutra, 1 é contida, 2 é visível sem lágrima e 3 é choro ou explosão. (No E01 da TLH o choro máximo é o nível 2.)
- **Catálogo EXP:** fica na Bíblia de Personagem, com as pranchas de expressão.

**E13, como escrever a entonação.** Cada fala tem uma função na história, e o silêncio fica onde essa função pede. As reticências só entram onde há uma pausa real.

| Fala (TLH) | Função | Onde fica o silêncio |
|---|---|---|
| "You… don't remember me." | A ferida dita em voz alta | Antes da fala e depois de "You" |
| "Not before the harvest." | Um limite, não uma ferida | Antes da fala. Nenhuma pausa dentro |
| "I'm the office." | Humor seco, sem sorriso | Um instante antes. Nenhuma pausa dentro |
| "Should I?" | Negação rápida demais | Dois segundos de cigarras antes. A fala sai rápida |

**L10, como dirigir mais de um corpo.** A série não fica presa a plano e contraplano. Over-the-shoulder, plano a dois e corpo em primeiro plano são bem-vindos, desde que cada corpo seja descrito por inteiro.

**Olhares fixos:** cada série define de que lado da lente cada personagem olha, por cena. (TLH E01: Teresa olha à direita da lente e Camille à esquerda; no lagar, SC005, a geografia se inverte porque a porta fica à esquerda.)

## 9. Geração e aprovação de take (G2)

Cada take passa pela checklist abaixo antes de entrar no corte, e um item reprovado reprova o take. O primeiro take aprovado de cada eixo vira o frame de referência da cena.

**Ordem de geração dentro de uma cena**
1. Gerar primeiro um plano de cada eixo, anexando a foto de locação.
2. Aprovar esse take e extrair um frame dele, sem ninguém na frente do fundo, como `REF_<cena>_<eixo>.png`. O frame vai para o Drive.
3. Gerar o resto da cena anexando o frame de referência no lugar da foto, com o bloco CONTINUITY.
4. Gerar os insertos (mãos, objetos, paisagem) por último, com a foto de detalhe da locação.

Fluxo: fotos e personagens aprovadas (G1) → 1º plano do eixo com a foto de locação → passa no G2? (não: corrigir o prompt no ponto do erro) → extrair o frame REF do eixo → resto da cena com o frame REF (cada take também passa no G2) → corte da cena (G3) → entrega (G4). Só o primeiro take aprovado de cada eixo gera o frame de referência.

**Checklist G2**

| Item | Aprovado quando |
|---|---|
| Identidade | Rosto, cabelo e marcas iguais à personagem |
| Figurino | Look certo, com o estado da cena (poeira, suor, blazer tirado) |
| Quem está em quadro | Só os corpos descritos, nas posições descritas. Nenhuma pessoa a mais |
| Equipamento | Nenhuma câmera, tripé, microfone ou equipe na imagem |
| Olhar | Do lado certo da lente e nunca para a lente |
| Fala | As palavras exatas, nada antes ou depois, no idioma e sotaque certos |
| Entonação | Os silêncios e o ritmo do perfil E13 |
| Emoção | As ações com tempo marcado aparecem e se leem no rosto e no corpo |
| Luz e clima | Iguais ao bloco de clima da cena e ao frame de referência |
| Fundo | Cada elemento no lugar do frame de referência |
| Imagem | 16:9 cheio, sem tarjas pretas, sem texto, sem música |

**Como medir a fala:** a fala é medida, não só ouvida. Com o ffmpeg, o filtro `silencedetect` a −35 dB mostra onde começa e termina cada trecho de voz. Esse tempo é comparado com o roteiro de segundos do prompt. Uma folha de contato com um frame a cada meio segundo mostra a ação inteira de uma vez.

**Quando reprovar:** um take reprovado volta com o prompt corrigido no ponto exato do erro, sem reescrever o resto. A correção vira regra quando o mesmo erro pode se repetir em outros planos, e a regra entra no Continuity Log.

## 10. Edição e montagem

Todo plano é gerado com 8 s e cortado na montagem. A coluna "usar" do pacote de prompts diz qual trecho entra no corte.

**Do take ao corte**
1. Baixar o take aprovado do Flow e renomear para `..._RAW_V<nn>.mp4`.
2. Subir no Drive, na pasta `06_GENERATED_ASSETS/VIDEO`.
3. Cortar só a janela "usar". O prompt já deixa respiro antes e depois da ação principal para o corte.
4. Montar a cena em ordem e assistir inteira (G3): olhar, fundo, luz e ritmo entre os planos.
5. Exportar o corte da cena como `..._CORTE_V<nn>.mp4`.

**Regras de corte**
- **Pontos de corte:** cortar no olhar ou no gesto, nunca no meio de uma palavra.
- **Reações:** os planos de reação (sufixo R, como SH08R) existem para dar tempo ao silêncio. Usar entre as falas, não depois de todas.
- **Ritmo:** por personagem (TLH: cortes mais rápidos nas cenas de Camille; o plano respira nas de Teresa).
- **Som:** o ambiente de cada take é mantido. Um ambiente contínuo da cena entra por baixo de tudo para esconder as emendas.
- **Pós-produção:** texto de documentos, fotos antigas, telas de celular e o título entram aqui, **nunca gerados no Flow**.

**Recorte de emergência:** quando um take tem um erro na borda (uma pessoa a mais, um objeto, tarjas pretas) e não há crédito para refazer, dá para recortar o quadro e escalar de volta para 1280×720 (salvou a SH06 no teste). O recorte amplia até cerca de 1,5×, perde nitidez e pode cortar ações da borda. É solução só para teste ou último recurso, **nunca para o master**.

**Entrega (G4):** master em 1080p, escalado dos takes de 1280×720; 24 fps; AAC estéreo, 48 kHz; 4K só depois que o episódio for validado.

## 11. Erros conhecidos do Omni

O Omni lê o prompt ao pé da letra e preenche sozinho tudo o que não foi dito. Quase todo erro vem de uma palavra a mais ou de um detalhe a menos.

| Sintoma | Causa | Correção |
|---|---|---|
| Câmera num tripé dentro da cena | O prompt dizia "on a tripod" | "Fixed framing" + equipamento no AVOID (L14) |
| Clipe de 15 s | Pedido de "a maior duração possível" | Sempre "exactly 8 seconds" |
| Ombro nu solto no quadro | "Sliver of a shoulder" sem dizer de quem nem onde | Descrever o corpo inteiro (L10) |
| A outra personagem ao lado, e não à frente | Faltava dizer o lugar na tela e o foco | Posição, fração do quadro, de costas e fora de foco |
| Luz dourada no meio-dia | Foto de locação na luz errada | Foto na luz da cena (L11) |
| Céu azul de verão | O texto dizia "summer" | Bloco de clima do cânone (L12) |
| Fundo diferente a cada plano | Só a foto de locação como referência | Frame de referência por eixo (L13) |
| Rio do lado errado, casa sumida | O frame anexado foi tratado como referência solta | Luz e posições por escrito (L13b) |
| Fala corrida demais | Nenhuma indicação de silêncio | Perfil de entonação (E13) |
| A mesma pausa em todas as falas | Reticências aplicadas por fórmula | Pausa só onde a função da fala pede (E13) |
| Rosto sem emoção | Emoção descrita como adjetivo | Ações com tempo marcado (E12) |
| Sardas na Teresa | O modelo puxa traços da outra personagem | "Absolutely NO freckles" na ficha e no AVOID |
| Cabelo preso no alto da cabeça | Penteado descrito de forma vaga | "Loose low ponytail falling over one shoulder" |
| Tarjas pretas em cima e embaixo | Enquadramento "cinema" interpretado como letterbox | "Full 16:9 image, no black bars" |
| Sotaque brasileiro nas falas em português | Idioma sem região | "European Portuguese, northern-Portugal accent, NOT Brazilian" |

**Erros da interface**
- O "+" do editor de Cenas só escolhe clipes existentes. A geração é pelo painel do agente, à direita.
- Arquivos mandados pelo chat não baixam no iPhone. Tudo o que precisa ser baixado vai pelo Drive.

## 12. Créditos

| Item | Créditos |
|---|---|
| Plano de 8 s | 24 |
| Plano de 4 s | 12 |
| E01 da TLH, uma tentativa por plano (95 × 24) | 2.280 |
| E01 da TLH, com uma refeita a cada dois planos (estimativa) | cerca de 3.420 |

**Como economizar sem perder qualidade**
- **Antes do vídeo:** aprovar as fotos de locação e as personagens antes de gerar, porque um erro de luz ou de identidade só aparece no vídeo e custa um take inteiro.
- **Plano de abertura:** gerar primeiro o plano que define o eixo de cada cena. Os outros herdam o fundo e erram menos.
- **Prompt em vez de sorte:** quando um take falha, corrigir o prompt no ponto exato antes de gerar de novo. Gerar de novo o mesmo texto raramente resolve.
- **Teste em uma cena:** testar regras novas numa cena curta antes de aplicar no episódio inteiro.

**Em aberto:** o custo das imagens do Nano Banana 2.1 no Flow ainda não foi medido.

## 13. Relação com o HPS 1.0 (nota do repositório)

A bíblia do Flow **não substitui** o HPS 1.0. Ela é o **adaptador técnico** do motor Omni no Google Flow, o que o HPS chama de "adaptador substituível por motor" (P-17). Continuam valendo: o documento criativo como fonte da intenção, o Scene Production Package, o Shot Production Card em JSON, as Character Bibles com os IDs `EXP-*`, os gates G1–G4 (agora com o conteúdo desta bíblia) e as regras criativas de cada série. O que muda em cada série está registrado no documento de adaptação dela.
