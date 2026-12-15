# HERFRAME Pictures | The Space Between Us
## Guia de produção para Canva H3 Max · V1.0
15 dez 2026 • Uso interno • Estúdio, direção e montagem

**Planeje a emoção por bloco. Divida a geração onde a ação permitir. Aprove a sequência montada.**

### 01 | O que o estúdio entrega
Para cada cena, entregar roteiro e decupagem vigentes, storyboard, animatic, shots.json original, keyframes completos, referências de personagem e locação. Acrescentar BLOCOS.md, PLANO_H3.json e CONTROLE.csv conforme os modelos deste pacote. Identificar episódio, cena e versão em todos os arquivos. Manter versões anteriores separadas.

1. Ler a cena anterior e a seguinte. Anotar o que o público já sabe e o que só descobrirá depois. Conferir falas no roteiro e listar conflitos com a decupagem. Preservar planos com sufixo, como SH12B.
2. Assistir ao animatic. Marcar estímulo, reação, mudança de intenção e silêncio necessário. Abrir outro bloco quando mudar o objetivo dramático. Um contracampo pode pertencer ao mesmo bloco.
3. Inventariar os vídeos existentes. Registrar em CONTROLE.csv o que está aprovado, o que pode ser remontado e o que precisa de geração. Manter tomadas aprovadas intactas.
4. Escrever as ações em inglês e as notas de montagem em português. Copiar cada fala literalmente no campo dialogue de seu plano. Manter textos de telas separados das falas.
5. Entregar a sequência montada com alguns segundos dos blocos vizinhos para conferir as emendas. Registrar a duração final medida.

### 02 | Limites do perfil consultado
Fonte técnica • Canva, integração de vídeo, guia generic / h3max, revisão eb3579efe49e8db0de21d7fd. Reconsultar get_video_production_guide na conta de produção antes de adaptar a requisição. As regras abaixo se aplicam a cada geração.

| Parâmetro | Aplicação |
|---|---|
| Duração e cortes | 5 a 15 s, de 1 a 5 planos. Tempos consecutivos desde zero até o fim, sem lacunas ou sobreposição. |
| Câmera | Um enquadramento, uma ação com resultado observável e até um movimento de câmera por plano. Uma mudança de plano representa um corte real. |
| Fala | Até 40 palavras no clipe e até 3 palavras por segundo em cada plano. Cada fala começa e termina no mesmo plano. Terminar a última fala pelo menos 3 s antes do fim. |
| Áudio | Um modo por clipe entre on-camera, voice-over e none. Para fala em quadro incluir uma referência presenter. Planos silenciosos podem integrar uma tomada falada. |
| Referências | Usar imagens do projeto com identificadores únicos. O papel presenter aparece no máximo uma vez por geração. Conferir os papéis aceitos na integração. |
| Imagem | Selecionar 16:9, 768p. A série usa YouTube horizontal. Conferir dimensões efetivas no arquivo recebido. |

**Como calcular** — Dividir o número de palavras por três dá o mínimo teórico de fala. Somar respirações, pausas, gestos e a margem final. Para “I know.” e “You have the only print.” são sete palavras, 1,5 s de pausa e 3 s de margem. O piso fica em 6,84 s arredondado para cima em centésimos. Planejar 8–9 s para Olivia e ouvir antes de cortar. Se ultrapassar 15 s, separar em uma reação ou pausa entre falas completas. Ajustar a duração da cena sempre que necessário.

### 03 | Escolha de imagens e atuação
- Conservar todos os keyframes no pacote. Enviar na tomada apenas os que identificam o rosto, cenário, objeto ou estado final necessário. Nomear o arquivo e a função. Se o enquadramento reaparece, especificar a nova atuação.
- Uma imagem END orienta a expressão de chegada. Conferir visualmente o resultado. Evitar prometer correspondência exata do último quadro.
- Para diálogo alternado, testar uma tomada por falante quando houver risco de troca de rosto ou voz. Preservar a escuta no contracampo e montar o bloco inteiro. Fixar eixo, altura do olhar, posição de mãos e objetos, roupa, acessórios e direção da luz.
- Descrever uma mudança observável. Em vez de pedir “mais emoção”, indicar o instante em que o polegar para, o olhar sobe ou o sorriso desaparece. Deixar quem escuta respirar sem articular a fala alheia.
- Manter fotografia impressa imóvel. Para telas, mensagens, marcas exatas e negativos, reservar composição local quando for necessário garantir legibilidade ou posição. Guardar o texto literal e a duração de leitura.

### 04 | Voz e som
| Personagem | Direção em inglês |
|---|---|
| Claire | Low, steady, precise. Finish consonants cleanly. Let control slip in the eyes before the voice. |
| Olivia | Warm, lightly breathy, a trace of grain. Give the last word space. |
| Maya | Bright, quick, playful. Let the question land without pushing the joke. |
| June | Dry, understated, conversational. Deliver the information casually and keep moving. |

Comparar com o primeiro episódio, incluindo June na cafeteria. Conferir ritmo, timbre e pronúncia com as guias aprovadas. A semelhança vocal é aproximada. Direcionar mandíbula, queixo, olhos e respiração em conjunto. Evitar sobrepor uma boca animada em um rosto parado. Separar som ambiente, efeitos pontuais e música prevista no roteiro. Na SC003, manter o ambiente sem trilha. Outras cenas seguem a própria decupagem.

### 05 | Modelo de prompt por tomada
Preencher o texto abaixo e mapear o diálogo para o campo de cada plano. O JSON acompanha o planejamento editorial. O operador deve associar referências da conta e adaptar o plano ao formato atual do Canva.

```text
Scene [ID], block [ID], take [ID]. [Duration] seconds, landscape 16:9.
Emotional turn: [trigger] leads to [visible reaction]. Hold [specific end state].
References: [ID and role]. Match [identity, wardrobe, prop, location].
Continuity: [screen positions, eyelines, light, hand and prop at entry].
[Start–end] [Shot ID]. [Framing and camera]. [Action and visible outcome].
Speaker and delivery: [name, language, cadence, breathing]. Listener: [silent response].
Sound: [room tone, timed practical cue, music decision].
Exit: [last visible state and matching detail for next cut].
```

### 06 | Exemplo de direção · SC003
No bloco SH05–10, Claire identifica os negativos e repete um gesto aprendido com Olivia. O X torna o passado visível. O exemplo JSON detalha apenas a segunda metade, SH08–10. É uma proposta de geração para estudo. A montagem V08 já está aprovada.

- SH05–07 • Manter a lupa na mão correta. Encaixar o negativo SH06 em pós. Claire conclui “These are the originals.” antes do corte.
- SH08–10 • Olivia termina a fala. O lápis completa o X. Olivia reconhece o gesto, olha para Claire e sorri discretamente ao baixar os olhos. Conservar a ordem. A versão aprovada preservou 85 quadros de reação.
- SH11 • Claire percebe o olhar. Ver a emenda sem som. Se o sorriso parecer dirigido ao papel, recuperar o olhar para Claire antes de encurtar o plano.

### 07 | Aprovação e entrega
- [ ] Conferir todos os SH do roteiro contra o mapa, inclusive inserts e reações. Verificar se as referências existem.
- [ ] Ouvir em velocidade normal. Conferir cada palavra e o fim das frases, especialmente “Fourth roll.”. Corrigir o ponto de corte antes de gerar de novo.
- [ ] Rever olhos, boca, dedos e acessórios quadro a quadro. No scanner do SH22, acompanhar a mão durante toda a entrada da tira.
- [ ] Assistir à passagem de um bloco ao outro. Remover só a sobra técnica que não carrega intenção. Preservar a reação quando ela muda o sentido da cena.
- [ ] Exportar MP4 H.264, 1920 × 1080, 24 fps, AAC 48 kHz. Para fonte 1344 × 768, verificar se o recorte de seis pixels acima e abaixo preserva a composição antes de ampliar. Evitar esticar a imagem. A ampliação não cria detalhe nativo.
- [ ] Nomear TSBU_S01E03_SCxxx_Bxx_SHxx-SHyy_Vxx_YouTube.mp4. Registrar versão, duração, correções e responsável pela aprovação. Guardar o original.

### 08 | Piloto SC007
Usar a versão mais recente confirmada pelo estúdio. Conferir o SH17 V04 citado na captura contra o manifesto. Escolher um bloco com fala e reação, preparar a ficha e comparar com a decupagem antes de gerar. Avaliar a fala completa, a leitura emocional sem som e a continuidade na emenda. Registrar quantas gerações e correções foram necessárias antes de adotar o formato nas demais cenas.
