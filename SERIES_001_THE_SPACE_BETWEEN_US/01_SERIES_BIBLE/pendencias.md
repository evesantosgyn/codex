# Pendências e contradições abertas

O agente **não resolve estes itens sozinho**. Cada um precisa de decisão do responsável e, depois, de registro em `registro-decisoes.md`. Quando um item for resolvido, mova-o para a seção "Resolvidas" com a decisão e a data. Novas pendências usam o próximo número livre (**P37**).

## Abertas

### P39 — Fundo da foto de Claire aos 28: roteiro × V175 (2026-12-13)
- **Roteiro do EP03 (SC003):** a foto mostra "a kitchen table. A window."
- **Foto aprovada (V175):** fundo de bar à noite.
- **Impacto hoje:** nenhum; nenhuma fala cita o lugar. Decidir antes de qualquer cena que mencione onde a foto foi tirada (lembrança ou diálogo).


### P35 — Nomes: REF e LOC (2026-12-10)
- **FLOW:** `REF_<cena>_<eixo>.png` e `LOC<nº>_<LUGAR>_<LUZ>`.
- **Proposta (adaptação §12):** `TSBU_S01E04_SC001_REF_A.png` (com o episódio no nome, para não colidir entre episódios); fotos `LOC01_…`, com a numeração da adaptação §6.

### P11 — Pipeline técnico (PARCIAL)
- ✅ Vídeo: **MiniMax H3 (Hailuo 3)**. ✅ Consistência: **LoRA** por personagem (decisão de 2026-11-12; ver `00_ESTUDIO/04_manual-ferramentas.md`).
- Falta: modelo-base das LoRAs e onde rodam; quais personagens já têm LoRA; ferramenta de imagem/keyframe; origem das vozes ✅ (áudio nativo do H3); montagem; legendas; workflows do ComfyUI; se o 3868×2160 do teste veio de upscale.
- Frameworks e prompts de execução existentes: **aguardando envio**.
- **2026-12-10:** o motor proposto passa a ser o **Google Flow (Omni 1.2 Flash)**, pela bíblia FLOW 1.0. O H3 e as LoRAs ficam como histórico. Ver P29–P35.

### P12 — Materiais e referências ainda não recebidos
- ~~Os 18 keyframes travados da Cena 003~~: **dispensados** (N18: a produção da SC003 será refeita). Pinta, tatuagem e casaco da Olivia **definidos** (V26, V27).
- Prancha atualizada do escritório com as áreas da Planta A sobre a Planta B (opcional; a ficha já descreve em texto).
- Sala de conferência da SC006 (pode ser a sala de reuniões de vidro da planta oficial).
- Equipe de redevelopment da SC006: 2 figurantes sem referência visual.
- Voice Identity Packs: ferramenta definida (**áudio nativo do MiniMax H3**). ✅ Clipes de referência de **Claire** e **Maya** extraídos da SC001 (2026-11-12); ampliados na v02 (Claire 5,6 s; Maya 6,85 s). Falta definir as vozes de **Olivia** (SC003) e **June** (SC005).

### P37 — A distância entre Claire e Olivia no salão: "ten feet" × a arrumação das imagens (2026-12-10) ✅ RESOLVIDA (2026-12-10, V161: opção a)
- **O roteiro travado** diz "ten feet" (~3 m): Olivia "looks up at Claire, ten feet away"; Maya: "You're ten feet apart." A decupagem aprovada repete "a três metros".
- **As imagens aprovadas** põem o cavalete junto à parede da esquerda e as caixas com a lâmpada junto à parede da direita, do outro lado do salão: os keyframes antigos (HALL-WS, WS-DISTANCE, V85) e as vistas novas GERAL e CAIXAS (EP03 no Flow). Assim, Claire e Olivia ficam bem mais longe que 3 m.
- **Opções:**
  - (a) Manter a arrumação das imagens e ler "ten feet" como a piada seca de Maya, um número redondo; na planta, Claire e Olivia ficam a ~5 m, as duas um pouco mais para o meio do salão. Nada a refazer.
  - (b) Levar as caixas e a lâmpada para o meio do salão, a ~3 m do cavalete; refazer a GERAL e a CAIXAS.
- **Recomendação:** (a). A distância maior já estava nos keyframes aprovados do EP03 (V85) e a piada funciona igual.

## Resolvidas

### P38 — A foto de Claire aos 28 rindo (V55) × as personagens realistas (V158) (2026-12-13) ✅ RESOLVIDA (2026-12-13, V173: refazer a foto com a Claire de 28 realista)
- **V55 / V81:** a foto antiga de Claire rindo, sem franja, e o negativo dela foram feitos com o rosto antigo (não realista). Ela aparece pequena na parede do ateliê no EP02 (que não será refeito, P-26).
- **SC003 do EP03 no Flow:** a mesma foto aparece em tela cheia no laptop (SH23), em negativo pela lupa (SH20) e na conversa central ("I have this one."), ao lado da Claire realista de 35 anos.
- **O conflito:** com o rosto antigo, a Claire de 28 não é a mesma mulher da Claire realista; com um rosto novo, a foto do EP03 fica diferente da parede do EP02.
- **Ligado a:** o A4 de `02_CHARACTERS/REALISTAS_prompts-correcao_V01.md` (Claire aos 28 realista) ainda não foi feito.
- **Decisão:** V173.


> **P29–P35 nascem da adaptação ao Google Flow** (`flow-adaptacao-TSBU_V01.md`, 2026-12-10). A bíblia do Flow (`00_ESTUDIO/10_FLOW-1.0_biblia-producao-google-flow.md`) foi aprovada por Evelin para o estúdio; estas são as decisões que faltam para aplicá-la à TSBU sem contradizer o cânone.


### P36 — Versões realistas das personagens principais (2026-12-10) ✅ RESOLVIDA (V158: aprovadas a partir do EP03, com correções; o EP02 não será refeito, P-26)
- Evelin mandou novas imagens, mais realistas, de Claire, Olivia, Maya e June (Drive; cópias em `02_CHARACTERS/<NOME>/*_REALISTA_*_V01.jpg`). Avaliação em `02_CHARACTERS/REALISTAS_avaliacao_V01.md`.
- **Mudam rostos TRAVADOS** (V04, V05), então a troca precisa de aprovação explícita e registro.
- **Consequências:**
  - o EP01 montado (V70, não será refeito) fica com os rostos antigos;
  - os keyframes aprovados do EP02 ao EP04 precisam ser refeitos com os rostos novos (já previsto em P-22 e P-25);
  - a semelhança com pessoas reais (P09) precisa ser verificada de novo, porque o realismo aumenta a semelhança.
- **Ajustes antes de travar:**
  - cabelo de Claire com pontas claras;
  - June de verde-oliva;
  - o rosto de Olivia no corpo inteiro é de outra mulher;
  - Claire com dois colares.

### P29 — Papéis no Flow × HPS (2026-12-10) ✅ RESOLVIDA (2026-12-10, P-20: papéis da FLOW adotados)
- **FLOW §1:** Claude escreve os prompts, aprova cada take (G2) e mantém o Continuity Log; Pedro cuida da conta do Flow, dos créditos, da entrega e do master.
- **HPS / P-17:** Pedro escolhe o motor, escreve os adaptadores técnicos e cuida de vídeo, vozes, lip sync, restauração, SFX e cor.
- **Pergunta:** os papéis do FLOW valem para a TSBU? Pedro concorda? Quem gera no Flow: Pedro ou Evelin?

### P30 — Vozes: voz do Flow × V115 e as referências aprovadas (2026-12-10) ✅ RESOLVIDA (2026-12-10, P-21: as vozes já escolhidas são mantidas)
- **FLOW:** a voz é escolhida na personagem do Flow, e o Omni fala no take (lip sync nativo).
- **TSBU:** V115 (Pedro faz as vozes, por conversão); referências aprovadas de Claire e Maya (v02, 2026-11-12); o EP01 já está montado com essas vozes.
- **Risco:** com a voz pronta do Flow, Claire e Maya soam diferentes do EP01.
- **Recomendação:** escolher no Flow a voz mais próxima de cada referência, para o lip sync e a interpretação, e manter a conversão para a voz aprovada na pós (Pedro). Assim a série continua com a mesma voz e o Omni continua atuando a fala.

### P31 — O papel dos keyframes aprovados no Flow (2026-12-10) ✅ RESOLVIDA (2026-12-10, P-22: keyframes perfeitos para todos os planos; os detalhes são aprovados no keyframe)
- **FLOW:** não usa primeiro quadro; anexa a personagem e a foto de locação ou o frame REF.
- **TSBU:** keyframes aprovados do EP02, do EP03 e do EP04 (CO e SC001).
- **Proposta (adaptação §7):** os keyframes viram a direção visual que o prompt reproduz e o G2 confere, e a fonte das fotos de locação (keyframe sem as pessoas). Também serão o primeiro quadro, se o Flow aceitar isso com o Omni, mas essa capacidade não foi verificada e precisa de teste.

### P32 — Duração: take de 8 s × duração do card e planos de 6 a 12 s (2026-12-10) ✅ RESOLVIDA (2026-12-10, P-23: duração pela lógica das emoções, calculada keyframe a keyframe)
- **FLOW:** todo take tem exactly 8 s, cortado pela janela "usar".
- **TSBU:** o card define 2–12 s; a N60 prevê planos de 6 a 12 s nas cenas de amor.
- **Proposta (adaptação §8):** o card passa a definir a janela "usar"; planos acima de 8 s são divididos em A e B; um take pode cobrir dois planos do mesmo setup com a fala contínua (SC001 SH10 + SH12).

### P33 — UNCUT no Omni (2026-12-10) ✅ RESOLVIDA (2026-12-10, P-24: UNCUT a cargo do Pedro, pela plataforma possível)
- A política do Google Flow para as cenas de amor (R0–R4, closes de corpo sem rosto, roupa íntima opaca, gemidos) não foi testada.
- **Pergunta:** testar com um plano COMMON do sonho do CO do EP04 antes de qualquer UNCUT_ONLY? Se o Omni recusar, para qual motor vão esses planos? Contornar a recusa não é opção.

### P34 — Calendário e clima da série (2026-12-10) ✅ RESOLVIDA (2026-12-10, N70 e P-25: calendário aprovado; o EP03 recomeça no Flow)
- **FLOW L12:** cada cena precisa de data, hora, temperatura e céu.
- **TSBU:** não há calendário canônico. Só Manhattan, a chuva e os casacos de lã do EP03–EP04.
- **Proposta (adaptação §11):** o EP04 se passa no fim de outubro, cerca de 10 °C, com céu claro e frio no sábado de manhã. Falta aprovar e estender ao resto da temporada; nada será inventado como cânone.


### P28 — Quem é o cliente do projeto atual da fábrica? (2026-12-02) ✅ RESOLVIDA (N67: a cliente atual é uma fundação cultural; Harlow Yards é outro projeto da Whitcombe; no EP05, Claire descobre que Hollis indicou o estúdio dela)
- Se a **Whitcombe Development Group** (N65) é a dona do empreendimento de hoje, Claire já sabia que Hollis estava no bairro; se não é, quem contratou o estúdio dela para a fase cultural da fábrica?
- Ligado a isso: **"Harlow Yards"** (EP04, SC008), o primeiro grande projeto de Claire, sete anos atrás, é ou não o mesmo empreendimento do bairro da fábrica?
- Não muda o EP04. **Decidir antes do EP05** ("What You Didn't Know").


### P27 — A foto de duas pessoas no corredor, sete anos atrás (2026-12-01) ✅ RESOLVIDA (V151: não precisa definir; a foto é de fundo, anônima)
- No SH10 de "Eight Minutes", uma das fotos P&B do corredor mostra duas pessoas de cabelo escuro. Não está definido quem são.
- Até decidir: a foto nunca aparece em close.


### P26 — A maçaneta da porta de Claire: sete anos atrás × hoje (2026-12-01) ✅ RESOLVIDA (N63: Claire trocou o modelo da maçaneta, não a fechadura; a chave de Olivia ainda abre a porta, e ela não sabe)
- "Eight Minutes" (SH05, keyframe aprovado) mostra **maçaneta redonda de latão** com fechadura; o piloto (SC002, SC003) mostra **puxador de alavanca de bronze**.
- Proposta: diferença de época. Leitura possível, ainda não cânone: Claire trocou a fechadura depois da partida, e Olivia ficou com uma chave que não abre mais nada.
- Ver `03_LOCATIONS/APARTAMENTO_CLAIRE/mapa-hoje-e-sete-anos_V01.md` §4.

### P24 — Sete anos atrás: elas moravam juntas? (2026-11-30) ✅ RESOLVIDA (N54: moravam juntas, no apartamento de Claire)
- A última mensagem diz "I'll be home in 8 minutes" (N52), e a foto de Claire dormindo é "the morning you left" (V80). Nenhum documento aprovado diz se "home" era o apartamento de Claire (o mesmo de hoje, P15) **dividido** pelas duas, ou se Olivia tinha a própria casa.
- **Afeta as lembranças da regra N53:** se Olivia abre a porta com a própria chave ou toca a campainha; de quem é a cama da foto; onde ficavam as coisas dela.
- Não decidir sem Evelin.

### P25 — A tatuagem de Olivia já existia há sete anos? (2026-11-30) ✅ RESOLVIDA (V142: já existia)
- A tatuagem de câmera (V27) é traço fixo no presente. Não há registro de quando foi feita. Nas lembranças o antebraço esquerdo aparece (abraços, mãos), então precisa de resposta antes do primeiro keyframe do passado.

### P23 — EP02 aprovado × limites das Character Bibles (2026-11-28)
O EP02 foi decupado e gerado antes das bíblias (V93–V127). Ao refazer as decupagens cinematográficas do EP02, três planos aprovados contrariam limites aprovados depois:
- **(a) Olivia, SC004 SH24:** o pacote do EP02 (V70) pede **uma lágrima que cai** no rosto de Olivia. A bíblia dela (V105) diz: **lágrima caindo só a partir do EP05** (EXP-O-33).
- **(b) Claire, SC009 SH20:** o pacote pede, no escuro, **uma lágrima que escorre e ela enxuga** (nível 2). A bíblia de Claire diz: **nível 2 só na SC006 do EP03** (EXP-C-26).
- **(c) Claire, SC009 SH09 (KF-BROLL):** Claire **ri de verdade, de cabeça para trás**, no plano de cobertura gravado naquela manhã. A bíblia diz: **riso aberto nunca na T1**.
- **Decidir, item a item:** manter o EP02 como está e registrar o plano como exceção aprovada na bíblia, **ou** ajustar na remontagem (correção A). Opções possíveis: em (a), cortar antes da lágrima cair (O-29); em (b), ir ao preto antes da lágrima (C-25); em (c), não há corte possível sem perder o gancho, e a exceção precisaria ser registrada.
- **Recomendação do Showrunner:** (a) e (b), cortar antes da lágrima na remontagem, o que preserva a primeira lágrima de Olivia para o EP05 e a única de Claire para a SC006 do EP03; (c), registrar como exceção, porque é imagem gravada e é o gancho do episódio.
- ✅ **Resolvida (2026-11-28, V134):** as três recomendações: (a) e (b) cortadas na remontagem antes da lágrima; (c) exceção registrada na bíblia de Claire

### P20 — HPS 1.0: H3 suspenso × pipeline aprovado no H3 (2026-11-25)
- O **HPS 1.0** (`00_ESTUDIO/05_HPS-1.0_padrao-producao.md`) diz: **"H3 suspenso até esclarecimento de licença"**; LTX em validação; o pacote de cena **nunca depende de um só modelo** (prompt neutro + adaptador por motor).
- Decisões aprovadas que dependem do H3: **P-06** (vídeo no H3), **P-07** e **P-13** (vozes nativas do H3 com `@VOZ_`), os pacotes "pacote-H3" do EP03 (CO–SC004, V84–V89) e a **correção B do EP02** (V90: regerar 10 falas de Olivia com `@VOZ_OLIVIA` no H3).
- **Decidir:** o HPS substitui essas decisões? Os pacotes do EP03 já entregues viram "adaptador H3" (válido só se a licença for liberada)? E a correção B do EP02 espera o motor definitivo?
- ✅ **Resolvida (2026-11-25, P-17):** documento criativo neutro + adaptadores do Pedro por motor; pacotes H3 do CO–SC004 preservados e convertidos quando entrarem em produção; H3 suspenso; LTX não aprovado até os benchmarks; correção B do EP02 espera o motor

### P21 — HPS 1.0: convenção de nomes de arquivo (2026-11-25)
- HPS: `TSBU_S01E03_SC001_SH01_KF_V01.png` (prefixo da série, keyframe **por plano**, e também RAW, RST, VOX, WF, MASTER).
- Hoje: `S01E03_SC004_KF-C-GAP_V01.png` (keyframe **por ID**, reaproveitado em vários planos), conforme o `CLAUDE.md`.
- O HPS manda **não mover arquivos antigos sem autorização**. **Decidir:** adotar o padrão do HPS só para arquivos novos (a partir da SC005) e como o keyframe reaproveitado é nomeado (por plano de origem ou por ID).
- ✅ **Resolvida (2026-11-25, P-18):** padrão do HPS para arquivos novos; o keyframe leva o número do primeiro plano em que aparece

### P22 — HPS 1.0: status do documento (2026-11-25)
- O documento é a **"Versão 1.0 para aprovação dos sócios"**, com as assinaturas de Evelin e Pedro em branco. A responsável o enviou como **indispensável** para os próximos passos.
- **Decidir:** o HPS está aprovado pelos dois sócios (entra no registro como decisão) ou é aplicado como proposta até a assinatura?
- ✅ **Resolvida (2026-11-25, P-16):** aprovado pelos dois sócios; adotado oficialmente a partir da SC005 do EP03

### P19 — Anéis e colar de Claire: `continuidade.yaml` × decisões do EP02/EP03
- O `continuidade.yaml` (assinatura de Claire, versão do piloto) lista **"anéis finos dourados"** e **"colar duplo dourado (pingente escuro + pingente circular)"**.
- As decisões do EP02 e do EP03 pedem **sem anéis** e **UM pingente vermelho-escuro**: V66 (o C11 refeito "sem anel e sem a segunda corrente") e V75 ("NO rings" nos keyframes do EP03). Os pacotes do EP02 e do EP03 já seguem isso.
- **Decidir:** (a) do EP02 em diante Claire usa **sem anéis e um pingente só**, e o `continuidade.yaml` é atualizado; ou (b) anéis e colar duplo continuam valendo e os pacotes mudam. A bíblia visual do Projeto do ChatGPT foi escrita com (a), marcada como pendente.
- ✅ **Resolvida (2026-11-23, V83): opção (a).** Do EP02 em diante, Claire **sem anéis** e com **um pingente vermelho-escuro só**; `continuidade.yaml` atualizado.


| # | Tema | Decisão | Data |
|---|---|---|---|
| P18 | "Blouse" no roteiro do EP02 × gola alta (V54) | A peça de cima de Claire vira **"turtleneck"** no cold open, na SC002 e na SC004; roteiro promovido a **V1.2** | 2026-11-17 |
| P01 | Idade de June Park | **34 anos**; roteiro corrigido (V3.1) | 2026-11-12 |
| P02 | Profissão de Maya | **Arquiteta sênior que gerencia os projetos do estúdio**; SC001 corrigida (V3.1) | 2026-11-12 |
| P03 | Aparência de Maya | **Prancha**: olhos verdes, cabelo ondulado na altura do queixo | 2026-11-12 |
| P04 | Plantas do escritório | **Planta B oficial** + áreas da Planta A (sala de Claire, sala de reuniões, lounge) e janelas a oeste | 2026-11-12 |
| P05 | Planta do apartamento | **Corrigida só em texto** (ver `03_LOCATIONS/APARTAMENTO_CLAIRE/ficha.md`): o "3" noroeste é a cozinha (4); o bloco central de estantes é o escritório (8). A imagem é mantida. Conferir com os keyframes da SC003 quando chegarem (P12) | 2026-11-12 |
| P06 | "You cut your hair" | **A franja é nova.** Há sete anos: cabelo longo e ondulado, sem franja | 2026-11-12 |
| P07 | Numeração de planos | **Recomeça em cada cena** (SH01…). SH29–SH34 da SC001 serão renumerados | 2026-11-12 |
| P08 | Nome do café | **"The Quiet Hour"** | 2026-11-12 |
| P09 | Semelhança com pessoas reais | Verificado pelo responsável. **Rostos de Claire e Olivia TRAVADOS** | 2026-11-12 |
| P10 | Aprovações formais | **Aprovados**: conexão profissional (N05), roteiro (N08, agora V3.2), Maya e June recorrentes (N09) | 2026-11-12 |
| P13 | Cronologia | **"It's Thursday"** na SC002: SC001–SC003 na quinta, SC004–SC009 na sexta | 2026-11-12 |
| P17 | Pulso do relógio de Claire | **Esquerdo** daqui em diante; a SC001 (direito) fica como divergência aceita | 2026-11-12 |
| P16 | Fala fora de quadro (V.O.) | Planos-fonte no H3 com referência de voz; só o áudio, com EQ de celular | 2026-11-12 |
| P14 | Olivia sabia que o estúdio era o de Claire? | **Sim.** Sabia antes de bater na porta e não contou | 2026-11-12 |
| P15 | Claire já morava no apartamento há sete anos? | **Sim.** Olivia conhece o prédio e o porteiro | 2026-11-12 |
| — | Gesto da SC004 (escaleta × roteiro) | **Entra como gesto mudo**: Claire abre o contato antigo de Olivia, hesita e bloqueia a tela | 2026-11-12 |
