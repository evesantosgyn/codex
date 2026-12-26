# Engenharia de takes e cenas amorosas, V01

> **Estúdio GL / HERFRAME Pictures. Regra do estúdio, vale para todas as séries.**
> **Aprovado por Evelin em 2026-12-25** (origem: N103 e N104 do registro da SERIES_001; testes T01, T02 e T05).
> Documento autônomo: pode ser colado no projeto de qualquer série nova. Ao entrar no projeto, registre-o como decisão no registro da série (ex.: "N0xx — adota o 11_ENGENHARIA-DE-TAKES").

---

## 1. Por que esta regra existe

- O primeiro beijo longo que geramos (12 s, um só plano) tinha identidade e luz certas, mas **nada mudava**: mãos paradas, ângulo fixo, boca colada do começo ao fim. Parecia tímido mesmo durando muito.
- No teste seguinte, montamos o mesmo beijo com **quatro ângulos em 30 s**: começou com espaço entre as duas, as mãos evoluíram, o corpo se inclinou, as emendas ficaram limpas. Foi muito superior. Os defeitos que sobraram vieram de **poucos keyframes**: o ângulo aberto teve que voltar quatro vezes e a troca de iniciativa ficou sem plano próprio.
- Decupamos três cenas amorosas de uma série de referência do gênero (só a técnica, nada do conteúdo): **um corte a cada ~3 s**, cerca de **um terço dos planos sem rosto** (mãos, objetos, clima) e um só plano longo, guardado para o beijo principal.

**Conclusão:** a qualidade da cena amorosa vem da **riqueza de takes**, e a riqueza de takes vem de **mandar os keyframes certos** já na decupagem.

---

## 2. Engenharia de takes (vale para todas as cenas)

1. **Planos de 2 a 4 s.** Um só plano longo (6 a 8 s) por momento principal da cena.
2. **Cada geração de 8 s rende 1 a 2 planos utilizáveis.** Planeje as gerações pela quantidade de planos que a montagem precisa, não o contrário.
3. **Em cada plano, alguma coisa muda:** tamanho (aberto, médio, close, close extremo), ângulo ou ponto de vista (contraplano, por cima do ombro, reflexo), mão, ponto de contato ou objeto.
4. **Proibido encher tempo:** nada de reciclar quadros, repetir a aproximação, desacelerar a imagem ou voltar ao mesmo ângulo mais de duas vezes seguidas sem algo novo.
5. **Um keyframe por ângulo e por insert, já na decupagem.** Cada keyframe é marcado como **partida, passagem ou chegada**, com estado inicial, ação observável e estado final.
6. **Diálogo íntimo com cerca de 1/3 de inserts sem rosto** (mãos, objetos, clima), com a fala passando por cima. Isso dá ritmo, economiza créditos e reduz a deriva de rosto.
7. **Pressão de fora:** se a história tem algo que ameaça o momento (um relógio, alguém que vigia, um telefone), a sequência fecha com um corte para isso.

---

## 3. Sequência amorosa principal

**Uma por episódio: 30 a 45 s úteis, 12 a 15 planos, 8 a 10 gerações** (≈15 com as perdas).

### 3.1 Os cinco momentos (cada um com take próprio)
1. **Aproximação:** a decisão aparece **antes** do contato (olhar, respiração, uma hesitação, espaço visível entre as duas).
2. **Resposta:** a outra corresponde; dá para ver quem começou.
3. **Troca de iniciativa:** quem recebeu passa a conduzir.
4. **Intensificação:** o contato aprofunda (ângulo novo, mão nova, corpo que se inclina).
5. **Consequência:** a reação de quem recebeu a última iniciativa (testa com testa, sorriso, respiração, olhar).

### 3.2 Mistura de planos (referência)
| Tipo | Parte da sequência | Exemplos |
|---|---|---|
| Rostos | ~40% | close de cada uma, close extremo de olhos e bocas |
| Planos a duas | ~25% | lateral, aberto, reflexo em espelho ou vidro, por cima do ombro |
| Inserts de mãos e corpo | ~20% | mão na nuca, no rosto, na roupa, mãos dadas |
| Clima e objetos | ~15% | fogo, vela, janela, e um objeto da história que traga pressão ou significado |

### 3.3 Exemplo de estrutura (≈36 s)
| # | Plano | Momento | Dura |
|---|---|---|---|
| 1 | Plano a duas, aberto, espaço entre elas | aproximação | 3 s |
| 2 | Close de A, olhar desce para a boca de B | aproximação | 2,5 s |
| 3 | Close de B, respira, não recua | aproximação | 2,5 s |
| 4 | Lateral, A inicia o beijo | resposta | 4 s |
| 5 | Insert: mão de B sobe para a nuca de A | resposta | 2 s |
| 6 | Três quartos de B, ela se afasta um centímetro e espera | troca | 3 s |
| 7 | Close de B, decide; B retoma o beijo | troca | 3 s |
| 8 | Contraplano de A, os ombros cedem | intensificação | 3 s |
| 9 | Reflexo no vidro, as duas mais próximas | intensificação | 3 s |
| 10 | Close extremo das bocas | intensificação | 2 s |
| 11 | Insert de clima (fogo, vela, janela) | respiro | 2 s |
| 12 | Plano longo do beijo, mãos no rosto | intensificação | 6 s |
| 13 | Testa com testa, B sorri primeiro, A percebe e sorri | consequência | 3 s |

---

## 4. O beijo como diálogo

- **Cada fase muda algo:** ângulo, mão ou ponto de contato.
- **A iniciativa troca de lado** ao menos uma vez na sequência principal.
- **A mão continua de onde parou** no plano anterior. Escreva a posição das mãos no LAST FRAME de um take e no FIRST FRAME do seguinte.
- **Fecha na reação de quem recebeu a última iniciativa.**
- **Os prompts dizem quem inicia cada beijo** e o que a outra percebe antes de responder.
- **Planos longos viram take A + take B de 8 s**, com o FIRST FRAME do B igual ao LAST FRAME do A.

### Ressalva: nunca é fórmula
Ternura, urgência e hesitação pedem ritmos distintos. Não impor dois beijos, um sorriso ou uma alternância mecânica em todos os encontros. **Encontros menores continuam mais curtos**, cada um no seu ritmo; a sequência de 30 a 45 s é para o momento principal do episódio.

---

## 5. Na decupagem e no prompt (checklist)

- [ ] Anotei o que cada personagem precisa da outra e o risco de demonstrar.
- [ ] Defini a intensidade da cena (ternura, urgência, hesitação).
- [ ] Mapeei os momentos que servem a esta cena (aproximação, resposta, troca, intensificação, consequência).
- [ ] Tenho 12 a 15 planos e um keyframe por ângulo e por insert.
- [ ] Cada keyframe está marcado como partida, passagem ou chegada.
- [ ] Cada prompt diz quem inicia, o que a outra percebe e quando responde.
- [ ] FIRST e LAST FRAME de cada take descrevem a posição das mãos e da cabeça.
- [ ] A mistura de planos está perto de 40/25/20/15.
- [ ] Nenhum ângulo volta mais de duas vezes seguidas sem algo novo.
- [ ] Há margem antes e depois de cada gesto para a montagem.
- [ ] Sem música no prompt; a trilha entra na pós.

---

## 6. Revisão (G2 do bruto montado)

1. **Ver sem som:** quem iniciou o primeiro beijo? Quem buscou o segundo? Que gesto de uma mudou a outra? A mão ficou onde estava?
2. **Ver com som:** respiração, pausas, o tempo de cada reação.
3. **Emendas:** conferir 12 quadros de cada lado de cada corte (mãos, expressão, cabelo, direção do corpo). Se a ação recomeça no corte, corrigir a continuidade antes de alongar.
4. **Identidade:** rejeitar deformação ou perda de rosto, mesmo quando a intenção estiver boa.
5. **Cobertura:** somar os segundos realmente aproveitáveis. Se faltar tempo ou ligação, gerar o take complementar (nunca desacelerar ou repetir).
6. **Correção mais barata primeiro:** cortar, reenquadrar, espelhar, desfocar, mover áudio, reordenar; regerar só em último caso.

---

## 7. Custo

| Item | Gerações |
|---|---|
| Sequência amorosa principal | 8 a 10 (≈15 com perdas) |
| Encontro menor | 2 a 4 |
| Inserts de clima e objeto | baratos, sem risco de identidade; prefira-os para dar ritmo |

---

## 8. Complemento V12 do produtor (aprovado por Evelin em 2026-12-25, N105)

1. **ID de momento.** Ângulos diferentes do mesmo instante recebem o mesmo ID de momento (ex.: M03 para SH03 e SH03B). O ângulo alternativo **não soma tempo** na previsão dos 30–45 s; a montagem escolhe um ou intercala os dois. Diferencie cobertura alternativa de ação nova.
2. **Ângulo alternativo da troca de iniciativa.** Todo momento de troca de iniciativa recebe dois ângulos do mesmo gesto, com entrada e saída compatíveis.
3. **Conferência de contraplano:** lado de tela, direção dos olhos, altura, qual mão é de quem e ponto de contato, antes de fechar o keyframe.
4. **A fase do keyframe é conferida contra a imagem.** Se o prompt diz que a mão "chega" ao rosto, o keyframe de partida não pode já ter a mão no rosto (isso é chegada). Keyframe e prompt dizem o mesmo estado inicial; senão o motor tenta repetir a ação e a mão dança.
5. **Não presuma que a referência será reproduzida no primeiro quadro:** o prompt descreve a posição inicial mesmo com keyframe.
6. **Não prolongue um beijo breve previsto no roteiro.** A sequência longa existe só quando a cena pede.
7. **Quem escuta também atua:** a reação de quem ouve em silêncio é marcada como obrigatória no plano.
8. **Emenda planejada:** a posição final de um plano precisa permitir a entrada do seguinte; deixe margem antes e depois de cada gesto.
9. **Resolução:** keyframes em 16:9, de preferência 1920×1080 ou maiores (mínimo aceitável ~1672×941).

### Campos extras na planilha de planos
`Bloco · Momento (ID) · Função (principal / alternativa simultânea / insert) · Obrigatório · Tempo útil estimado (alternativas = 0) · Fase do keyframe · Entrada · Gatilho · Ação e tempos · Reação · Saída e emenda`
