# Registro de testes do estúdio

> Onde cada ideia nova (regra, motor, método) é testada antes de entrar no motor do estúdio.
> **Nada entra no motor só por parecer bom:** precisa de teste, comparação e decisão da Evelin.

## Como funciona
1. **Proposta:** a ideia entra aqui com ID (T01, T02…), origem e hipótese ("se fizermos X, melhora Y").
2. **Teste:** A/B com a mesma duração, o mesmo tamanho e a mesma velocidade; **uma variável por rodada**; guardar a referência, o prompt exato, o take bruto, o trecho usado e a decisão.
3. **Avaliação (Claude + Evelin):** primeiro sem som (a intenção se lê?), depois com som; identidade, mãos, emendas (12 quadros de cada lado), custo em créditos e tempo.
4. **Decisão:** ADOTAR (vira regra no registro e no motor), AJUSTAR (nova rodada), DESCARTAR (fica aqui com o motivo). Um resultado isolado não prova ganho geral: o ideal é confirmar em duas cenas.

Status: PROPOSTO · EM TESTE · ADOTADO · DESCARTADO

## Testes

| ID | Data | Origem | Hipótese | Variável testada | Status | Resultado e decisão |
|---|---|---|---|---|---|---|
| T01 | 2026-12-25 | Estudo de direção do beijo de Natal + pacote HERFRAME V12 | Um plano contínuo com troca de iniciativa (Olivia inicia e espera, Claire retoma, mão contínua, sorriso em sequência) lê melhor que o beijo imóvel do original | Atuação do beijo: A = original do especial (03:22, 12 s) × B = tomada única de 12 s no H3 Max, mesma referência de proximidade | **ADOTADO** (N104) | Montagem V02 (30,5 s, quatro ângulos): começo com espaço, mãos que evoluem, corpo que se inclina, emendas limpas, identidade certa. Pontos a melhorar resolvidos pela engenharia de takes (ângulo aberto voltando 4 vezes; troca de iniciativa sem plano próprio; fim sem consequência). A original conferido pelo Claude: identidade e luz certas, lábios juntos 12 s (N83 cumprida), mas nada muda (mãos e ângulo fixos). B aguardando geração. **Atenção:** H3/Canva suspenso por licença (P-17, V187); serve como comparação, não como produção, até confirmar os direitos |
| T02 | 2026-12-25 | HERFRAME V12, DIRECAO.md | A troca de iniciativa (N103) não pode virar fórmula: cada encontro escolhe os momentos (intenção, iniciativa, reciprocidade, pausa, nova iniciativa, consequência) conforme a história | Ressalva à N103 | **ADOTADO** (N104, item 2) | Encontros menores no seu ritmo; nada de fórmula |
| T03 | 2026-12-25 | HERFRAME V12, AGENTS.md | Revisão de emendas com 12 quadros de cada lado + classificação OK / INTEGRADO / PARCIAL / AUSENTE / NÃO VERIFICADO + planilha de controle por plano pega erros que o G2 atual deixa passar | Método do G2 no bruto montado | PROPOSTO | Testar no próximo bruto que chegar (comparar o que cada método encontra) |
| T04 | 2026-12-25 | HERFRAME V12, AGENTS.md e DIRECAO.md | Marcar se cada keyframe é partida, passagem ou chegada, com estado inicial, ação e estado final, reduz ações perdidas ou invertidas | Campo novo na decupagem e no prompt | PROPOSTO | Testar na decupagem do EP05 SC004 |
| T05 | 2026-12-25 | Decupagem técnica de três cenas amorosas de uma série de referência (só técnica) | Cenas ricas em takes (planos de 2–4 s, ~1/3 de inserts sem rosto, um keyframe por ângulo) dão ritmo e progressão | Engenharia de takes | **ADOTADO** (N104) | Elevador 10 planos/3,6 s; lareira 30 planos/3,2 s; despedida 12 planos/2,7 s. Confirmar na primeira sequência do EP05 |
