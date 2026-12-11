# Plano de Qualidade e Testes — Release 3

## GameKeys \| Release 3 \| Sprint 4 (recorte desta versão) e Sprint 5 \| QA: Pedro Lucas Vaz de Andrade \| Versão 0.7 — 11/12/2026

Situação: **Sprint 4 encerrada em 10/12/2026; Sprint 5 a planejar.**

O resultado final da Sprint 4 está no [Relatório de QA da Sprint 4](sprint-4/testes/Pre-Relatorio-QA-Sprint-4.md), de 11/12/2026:

- [matriz de QA](https://docs.google.com/spreadsheets/d/14KzBixl4VSOzBkbSITEfVc2ihrQ2HK34rmzvcPPHFSg/edit) com 34/34 casos aprovados;
- smoke da homologação com 25/25 em `ad76e77` (o mesmo código de produto da versão final `245b133`);
- GK-75 com 4/5 sessões na meta, conforme o registro do aplicador;
- 0 bugs críticos ou altos. A [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189), de prioridade média, está no backlog.

Indicadores: Q-01 a Q-08 e Q-10 a Q-14 atingidos; Q-09 em 6/8 e Q-15 em 4/5. A seção 7 traz o fechamento. As seções 1 a 6 e 8 continuam como o plano da sprint, para auditoria.

Regras que continuam valendo:

- Resultados, aceites do PO e marcações da DoD só entram com evidência (data, commit, ambiente e link).
- Resultados da R2 aparecem apenas como linha de base e não contam como entrega da R3.

A versão oficial deste plano é o documento do Drive [GameKeys - Plano de Qualidade e Testes da Release 3](https://docs.google.com/document/d/1mDdxtrJHCuWBl0R0OGmVV3VwQGZiLs9ScUxhb2EYeUE/edit). Esta cópia segue as mesmas nove seções do modelo, e a [cópia em Word](Plano-de-Qualidade-e-Testes-Release-3.docx) preserva a estrutura e a paginação do Drive. Card: [GK-155](https://pedrolucas0721.atlassian.net/browse/GK-155) (subtarefas GK-187 e GK-188).

# 1\. Objetivo, papéis e escopo

**Objetivo de qualidade da Sprint 4:** comprovar que o cliente vê **somente** os próprios pedidos e chaves, que a área administrativa responde apenas ao perfil administrador, que o cancelamento de pedido não pago devolve o estoque sem inconsistência e que a busca funciona sem diferenciar maiúsculas e acentos — tudo sem regressão do fluxo de compra da R2.

Sprint Goal (Jira, Sprint 4, id 39): *"O cliente encontra jogos, consulta suas chaves e pedidos e cancela pedidos não pagos, com seus dados protegidos e acesso controlado por perfil."*

**Papéis na R3:** QA — Pedro (plano, matriz, execução, evidências, bugs, parecer). PO e DevOps — Rodrigo (aceite de negócio, CI, homologação). SM — Wagner (impedimentos, riscos de processo, acompanhamento da DoD).

**Regra de independência (GK-155, cenário 3):** quem implementa não valida a própria entrega. Como o QA também implementa nesta sprint, a validação fica assim:

| Entrega | Implementa | Validação independente | Aceite |
|---|---|---|---|
| GK-17 Biblioteca de chaves | Pedro (GK-170, GK-171) | Wagner (GK-172) | Rodrigo |
| GK-49 Isolamento dos dados | Pedro (GK-173) | Wagner (GK-174) | Rodrigo |
| GK-70 Driver acesso cruzado | Protocolo: Wagner (GK-162) | Execução: Pedro (GK-163) — revisão das evidências por Wagner | Rodrigo |
| GK-23 Histórico de pedidos | Wagner (GK-156, GK-157) | Pedro (GK-158) | Rodrigo |
| GK-19 Acesso por perfil | Wagner (GK-159, GK-160) | Pedro (GK-161) | Rodrigo |
| GK-18 Cancelar pedido não pago | Rodrigo (GK-164, GK-165) | Pedro (GK-166) | Rodrigo, com evidência independente do QA |
| GK-20 Busca e filtros | Rodrigo (GK-167, GK-168) | Pedro (GK-169) | Rodrigo, com evidência independente do QA |
| GK-75 Driver compra sem ajuda | Sessões: Pedro (GK-175) | Consolidação e revisão: Rodrigo (GK-176) | Rodrigo |

**Escopo da Sprint 4 (01 a 10/12/2026, 32 pontos autorizados em 27/11 e confirmados pela equipe em 02/12):** GK-49 (2), GK-70 (3), GK-17 (3), GK-23 (2), GK-18 (3), GK-75 (3), GK-19 (3), GK-20 (5) e os cards de gestão GK-150 a GK-155 (8).

**Fora da Sprint 4:** GK-50, GK-21, GK-22, GK-51, GK-74 (administração e lote de chaves, Sprint 5) e GK-52 (requisito de referência; recebe rastreabilidade das sessões da GK-75 sem pontuação duplicada).

# 2\. Metas da planilha oficial e forma de comprovar

Metas Q-01 a Q-15 conforme a planilha [Plano de Qualidade](https://docs.google.com/spreadsheets/d/1oFIoArPRYugK9tnwQFsLC75rlv7r4TiK/edit). A coluna "Base R2" é histórica; a R3 mede de novo no recorte correto.

| ID | Meta | Base R2 (histórico) | Como comprovar na Sprint 4 |
|---|---|---|---|
| Q-01 Senhas protegidas | 100% | Atendido; testes de hash verdes no CI | Regressão: `test_driver_senha_hash.py` e `test_sigilo_conexoes.py` verdes no CI da main; nenhuma rota nova (biblioteca, histórico, admin) devolve `senha_hash` |
| Q-02 Controle de acesso | 100% das rotas | Token ausente/inválido/expirado cobertos; perfil errado pendente (rotas admin) | Matriz rota × perfil (visitante, cliente A, cliente B, administrador) em **todas** as rotas novas: QA-R3-005, 009, 012, 017 a 024. Rotas de cadastro admin (GK-50) ficam para a Sprint 5 |
| Q-03 Chave única por pedido | 0 duplicações | 100×20 = 2.000 tentativas, 0 chaves repetidas (CI a cada push) | Manter o teste GK-129 verde; após o cancelamento (GK-18) rodar `backend/qa/sql/chave_em_mais_de_um_pedido.sql` e a disputa pagar × cancelar (QA-R3-015) |
| Q-04 Tratamento de erros | 100% dos fluxos | Checkout com rollback testado | Cancelamento com falha forçada antes do commit: pedido, itens e chaves voltam ao estado anterior (QA-R3-014) |
| Q-05 Usabilidade compra | ≥ 4/5 em ≤ 5 min | 5/5, média 186,6 s (24/11, GK-144) | Cinco **novos** participantes, tarefa inclui achar a chave na biblioteca (GK-75; protocolo no pré-relatório) |
| Q-06 Mensagens claras | 100% | 44/44 (R2) | Telas novas: biblioteca vazia, histórico vazio, cancelamento recusado, acesso negado, busca sem resultado e API indisponível em português (QA-R3-034) |
| Q-07 Bugs críticos/altos | 0 no fechamento | 0 abertos em 26/11 | Filtro Jira: `project = GK AND issuetype = Bug AND labels in (severidade-critica, severidade-alta) AND statusCategory != Done` |
| Q-08 Casos executados | 100% | — | Aba "Testes QA" da planilha de acompanhamento R3: todos os casos com status final e evidência |
| Q-09 Critérios Gherkin | 100% | — | Conferência DoR na Planning (seção 8): GK-20 sem filtros definidos e GK-18 sem regra de repetição de cancelamento |
| Q-10 Mudanças no escopo | ≤ 20% | — | Histórico da **Sprint 4** no Jira (o modelo da planilha citava a Sprint 2; corrigido em 03/12) |
| Q-11 Revisão de código | 100% dos PRs | 32/32 revisados (corte 26/11) | Aprovação formal (APPROVED) de outro integrante em cada PR mesclado na janela da Sprint 4 |
| Q-12 Estabilidade CI main | ≥ 90% | 96,88% | Execuções do workflow `ci.yml` na main entre 01/12 e 10/12 |
| Q-13 Previsibilidade | ≤ 20% desvio | 28 pts concluídos na Sprint 3 | SP planejados × concluídos da Sprint 4 (SM) |
| Q-14 Erros Ruff na main | 0 | 0 | Passos `ruff check .` e `ruff format --check .` do job backend |
| Q-15 README e docs | 100% checklist | — | README com links R3, `docs/release-3/`, contratos de API das rotas novas, Drive e Jira coerentes |

# 3\. Matriz de testes e rastreabilidade (QA)

Status válidos: PLANEJADO, BLOQUEADO, EXECUTADO/APROVADO, EXECUTADO/FALHOU, NÃO APLICÁVEL. Só marcar EXECUTADO depois de conferir comando ou gravação, resultado, commit e URL da evidência. A matriz completa (cenário, resultado esperado, dados, ambiente) está na aba "Testes QA" de [Acompanhamento-QA-R3.xlsx](Acompanhamento-QA-R3.xlsx). Os passos detalhados da GK-18 e da GK-20 estão nos [roteiros de 07/12](sprint-4/testes/GK-18-GK-20-roteiros.md).

**Dados isolados:** banco `gamekeys_teste` do CI ou banco local descartável. Massa mínima: cliente A e cliente B, cada um com um pedido pago (com chave entregue) e um aguardando pagamento; cliente C sem pedidos; um administrador **ativo** criado pela fixture (o administrador da carga de demonstração está inativo e com hash fictício, não serve para teste). Nada destrutivo na homologação compartilhada.

| Caso | História | Resumo | Tipo | Valida |
|---|---|---|---|---|
| QA-R3-001 a 005 | GK-17 | Chaves por jogo, copiar código, biblioteca vazia com convite ao catálogo, pedido não pago sem código, sem token = 401 | API + UI | Wagner |
| QA-R3-006 a 009 | GK-23 | Ordem do mais recente ao mais antigo com status e total, histórico vazio, pedido de outro cliente = 404, sem token/perfil indevido | API + UI | Pedro |
| QA-R3-010 a 016 | GK-18 | Cancelar não pago (status e estoque), recusar pago (409), pedido de outro cliente (404), cancelar duas vezes (409, decisão do PO em 07/12), rollback, disputa pagar × cancelar, histórico de status | API + banco | Pedro |
| QA-R3-017 a 021 | GK-19 | Admin acessa, cliente negado, visitante negado, token adulterado/expirado, URL direta da área admin no front | API + UI | Pedro |
| QA-R3-022 a 024 | GK-49 / GK-70 | Acesso cruzado A↔B em todas as rotas de cliente (404 em 100%, 0 dados alheios), troca de id na URL, parâmetro de cliente injetado | API + exploratório | Wagner (GK-49) / execução Pedro, revisão Wagner (GK-70) |
| QA-R3-025 a 029 | GK-20 | Busca sem maiúsculas/acentos, sem resultado, filtros por gênero, plataforma e preço inclusivo (definidos pelo PO em 07/12), `%`, `_` e aspas tratados como texto, busca com paginação | API + UI | Pedro |
| QA-R3-030 | GK-75 | Cinco sessões, ≥ 4/5 em ≤ 300 s sem ajuda, incluindo achar a chave na biblioteca | Usabilidade | Pedro executa, Rodrigo consolida |
| QA-R3-031 a 034 | Regressão / Q-06 | Suíte backend + Cypress + integração, Q-03 100×20, smoke da homologação, mensagens em português nas telas novas | CI + manual | Pedro |

# 4\. Riscos da Release 3 e como vamos tratar

Somente os riscos cuja providência está na Release 3. Os riscos já tratados em releases anteriores ficam apenas na regressão (casos QA-R3-031 a 033). Fórmula da [Análise de Riscos baseada em defeitos](https://docs.google.com/spreadsheets/d/1-V-hE9YR3ZEPaU3jr15yCcHHMzlV64ej/edit): **Risco = (6 − P) × S**; 6–12 Mitigar, 15–25 Evitar. RQ-03 é **proposta do QA** e depende de aprovação da equipe.

| ID | Atributo (dono, palavra guia) | Defeito | P | S | Risco | Estratégia | Como vamos tratar | Sprint | Cards | Casos |
|---|---|---|---|---|---|---|---|---|---|---|
| RQ-01 | Segurança (Wagner I2, "Mais") | Cliente ver chaves ou pedidos de outro cliente | 3 | 5 | 15 | Evitar | Filtrar toda consulta de pedido e chave pelo dono do token no servidor, não só na tela; responder 404 sem revelar que o dado existe; protocolo com os clientes A e B rodando no CI a cada push | 4 | GK-49, GK-17, GK-23, GK-70 | 001, 004, 008, 022 a 024 |
| RQ-02 | Segurança (Rodrigo I3, "Mais tarde") | Token vencido aceito ou cliente entrando em função de administrador | 3 | 4 | 12 | Mitigar | Uma única verificação de token e perfil para toda rota protegida; teste por rota sem token, com token vencido ou adulterado e com perfil errado. Sprint 4: área administrativa. Sprint 5: rotas de cadastro de jogos e chaves | 4 e 5 | GK-19; GK-50, GK-21, GK-22 | 017 a 021 (Sprint 4) |
| RQ-03 | Confiabilidade (proposta do QA, "Reverso") | Cancelamento não devolver a chave, devolver chave de pedido pago ou disputar com o pagamento | 3 | 4 | 12 | Mitigar | Cancelar só pedido aguardando pagamento, numa transação com bloqueio do pedido; chaves voltam a disponível e a mudança entra no histórico de status; testes de rollback, de disputa pagar × cancelar e consulta SQL de chave duplicada | 4 | GK-18 | 010 a 016 |
| RQ-04 | Confiabilidade (Rodrigo I3, "Parte de") | Só parte de um lote de chaves ser gravado quando uma linha tem erro ou chave repetida | 3 | 3 | 9 | Mitigar | Cadastro em lote numa transação única, tudo ou nada, validando duplicadas antes de gravar; teste com chave repetida no meio do lote, contando as chaves antes e depois | 5 | GK-22, GK-51, GK-74 | definir na Planning da Sprint 5 |
| RQ-05 | Usabilidade (Pedro I1, "Menos") | Cliente não concluir a compra ou não achar a chave depois | 3 | 3 | 9 | Mitigar | Cinco sessões com participantes que nunca usaram o sistema, com a tarefa "compre um jogo e mostre sua chave"; cada travamento vira US ou bug de ajuste | 4 | GK-75 (rastreia GK-52), GK-17 | 030 |

**Riscos de processo (registrar com o SM, fora da planilha de defeitos):**

- **Independência do QA:** Pedro implementa GK-17 e GK-49 e executa a GK-163. Mitigação: validação independente de Wagner (GK-172, GK-174) e revisão das evidências da GK-163 por Wagner antes do aceite.
- **Prazo da GK-75:** as sessões dependem da biblioteca integrada. Se a GK-17 não estiver em homologação até 07/12, as sessões caem para 09/12 ou passam para a Sprint 5, com registro explícito.
- **DoR incompleta:** "Dependências identificadas" está desmarcada em todas as US da sprint; GK-20 ainda sem filtros definidos; GK-155 com DoR inteira desmarcada.

# 5\. Conferência da DoD pelo QA

Conferência feita em 07/12: [DoD da Sprint 4 por história](sprint-4/testes/DoD-Sprint-4-QA.md).

DoD de referência: [DoD Sprint e Release](https://docs.google.com/spreadsheets/d/1Mr-6oT0po8POyaRGD75hCEQjqA-TzI4Q/edit) (versão 2.0 da R2, critérios preservados).

**Por história:** critérios de aceite com evidência; testes escritos e passando, com regressão do que foi afetado; CI verde no commit integrado; PR com aprovação de outra pessoa; contrato de API atualizado em `docs/tecnico/api/`; homologação quando exigida; aceite do PO registrado no Jira. Nenhuma caixa marcada por promessa ou por resultado de outra versão.

**Sprint 4:** objetivo da sprint atendido ou parcial com justificativa; itens concluídos com DoD; bugs com severidade e plano; regressão; riscos RQ-01 a RQ-03 atualizados; Q-02, Q-03, Q-06, Q-08, Q-11, Q-12 e Q-14 com valor medido; Jira e atas reais. SM organiza o fechamento, QA entrega o parecer, PO aceita ou recusa.

# 6\. Modelo curto de bug e parecer de QA

**BUG** — título `[BUG] ...`; US relacionada; release e sprint; ambiente e commit; severidade (Crítica, Alta, Média, Baixa); passos; esperado; obtido; evidência; responsável; resultado do reteste. Labels `bug`, `release-3`, `sprint-4`, `severidade-*`. Bug crítico bloqueia a Review e é corrigido no mesmo dia.

**Parecer no PR:** "Revisei [escopo]. Conferi [casos QA-R3-xxx, CI run nº]. [Aprovado para integração / Ajustes solicitados]. Pendente: [ambiente, UI, cenário ou aceite]." A aprovação formal é dada em *Review changes*; comentário isolado não conta para Q-11.

**Parecer no Jira:** "GK-NN: casos QA-R3-xxx a yyy executados no commit `abc1234` em [ambiente]; [n/n] aprovados; evidência [link]. Pendente: [...]." O aceite de negócio é do PO e fica em comentário separado.

# 7\. Evidências e pendências (fechamento da Sprint 4 em 10/12/2026)

**Fechamento (11/12/2026):**

- **Versão final e encerramento:** versão final `main` [`245b133`](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/commit/245b1333bef7b266f3907eb1c374055aa54d68c5), com CI verde ([run 48306405451](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/48306405451)) e homologação publicada no mesmo commit ([run 48306998721](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/48306998721)). O código de produto é idêntico ao `ad76e77` validado em 08/12. Review e Retrospectiva aconteceram em 09/12, e a sprint foi encerrada no Jira em 10/12, às 21h23, com 14/14 cards e 32/32 SP.
- **Entregas:** as oito entregas (GK-17, GK-18, GK-19, GK-20, GK-23, GK-49, GK-70 e GK-75) foram aceitas formalmente pelo PO em 08/12.
- **Indicadores:**
  - Q-08: 34/34;
  - Q-11: 17/17 PRs com aprovação de outro integrante;
  - Q-12: 18/18 execuções do CI verdes;
  - Q-10 e Q-13: 0%;
  - Q-07: 0 bugs críticos ou altos;
  - Q-09: 6/8, porque o Gherkin da GK-18 e o da GK-20 não incorporaram as decisões de 07/12;
  - Q-15: 4/5, porque falta subir no Drive os xlsx gerais atualizados.
- **Riscos:**
  - RQ-01 e RQ-03: mitigados;
  - RQ-02: mitigado na área admin, e as rotas de cadastro ficam para a Sprint 5;
  - RQ-04: Sprint 5;
  - RQ-05: conforme a GK-75, com a GK-189 aberta.
- **Parecer de QA** e limitações: [Relatório de QA da Sprint 4](sprint-4/testes/Pre-Relatorio-QA-Sprint-4.md), seção 7.

**Executado (registro dos cortes):**

- **GK-19 (PR #83, `7f55989`):** QA-R3-017 a 021 executados pelo QA, 5 de 5 aprovados. O QA-R3-021 foi executado nas duas partes: API no PR e tela na `main` `34124eb`, com 7 de 7 cenários aprovados. Inclui tokens adulterados, assinados com outra chave, com `alg: none` e expirados, e o perfil relido do banco a cada requisição.
- **GK-23 (PR #84, `ab0cdd7`):** QA-R3-006 a 009 executados pelo QA, 4 de 4 aprovados, mais um caso extra de paginação também aprovado. Inclui os ids de outro cliente na URL e o 404 igual ao de pedido inexistente.
- **GK-17 e GK-49 (PR #82, na `main` desde 05/12):** backend e tela da biblioteca (GK-170 e GK-171) e inventário de titularidade das 11 rotas com token (GK-173). A validação independente do Wagner foi concluída em 05/12 ([GK-172 e GK-174](sprint-4/testes/GK-172-GK-174-validacao-2026-12-05.md)): QA-R3-001 a 005, 022 e 024 aprovados.
- **GK-70 (GK-163, `main` `225d61d`):** o QA executou o protocolo completo na versão integrada: 20 controles, 4/4 recusas 404 (100%) e 0 vazamentos. A medida do driver foi atendida; a revisão das evidências fica com o Wagner. Também aprovados: QA-R3-023 (tela), 031 (regressão: 384 testes locais, CI 385/164/21) e 032 (duplicidade 0).
- **Ponto de controle de 07/12 (`main` `46a8b83`, PR #88):** CI verde ([run 47893754719](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47893754719)) com 385/164/21, protocolo GK-70 com 0 falhas e Q-03 com 0 duplicidades em 2.000 tentativas. DoD conferida por história: 13 de 24 pontos de produto na `main` com critérios validados, nenhum com aceite do PO ([DoD da Sprint 4](sprint-4/testes/DoD-Sprint-4-QA.md)).
- **GK-18 e GK-20 (PRs #92 e #91, `main` `ad76e77`, 08/12):** o QA validou com roteiros próprios ([Registro de QA de 08/12](sprint-4/testes/REGISTRO-QA-2026-12-08.md)): QA-R3-010 a 016 e 025 a 029, com 27 de 27 verificações na API e 12 de 12 na tela. Inclui rollback do cancelamento com falha injetada, 20 rodadas pagar × cancelar sem inconsistência, bordas de preço inclusivas e curingas tratados como texto. QA-R3-034 completo (12 de 12 mensagens). Regressão verde: 404 testes e GK-70 com 6/6 recusas, já com o cancelamento.
- No corte de 08/12: CI da `main` com 10 de 10 execuções verdes desde 01/12 (no fechamento, 18/18) e nenhum bug aberto no Jira (a GK-189, de prioridade média, foi aberta em 08/12). Q-08: 34 de 34 casos executados e aprovados, com o QA-R3-030 (sessões da GK-75) em 08/12; Q-11: 9 de 9 PRs com aprovação de outro integrante.
- Evidências: [Registro de QA de 03/12](sprint-4/testes/REGISTRO-QA-2026-12-03.md), [Registro de QA de 05/12](sprint-4/testes/REGISTRO-QA-2026-12-05.md), [Registro de QA de 07/12](sprint-4/testes/REGISTRO-QA-2026-12-07.md), [Registro de QA de 08/12](sprint-4/testes/REGISTRO-QA-2026-12-08.md), [Registro de homologação de 08/12](sprint-4/testes/REGISTRO-QA-2026-12-08-homologacao.md) e [pré-relatório da Sprint 4](sprint-4/testes/Pre-Relatorio-QA-Sprint-4.md).

**Pendências do corte de 08/12 e como fecharam:**

- **Homologação:** ficou bloqueada de 05/12 a 07/12 por "migrações divergentes". Na noite de 07/12 (22h56, Fortaleza) o DevOps aplicou a `0008` e a `0009`, e o `ad76e77` foi publicado ([run 47951442743](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47951442743)). Na manhã de 08/12, o QA executou o smoke QA-R3-033 com 25 de 25 ([Registro de homologação de 08/12](sprint-4/testes/REGISTRO-QA-2026-12-08-homologacao.md)). Ficam liberadas as sessões da GK-75. Detalhes no [Relatório do Pipeline R3](Relatorio-do-Pipeline-R3.md). **Fechado:** a homologação publica sem falha desde 08/12, e a versão final é `245b133`.
- **Aceites do PO:** nenhuma história da Sprint 4 tem aceite formal registrado até 08/12. O PO registrou no Jira uma validação funcional da versão publicada, limitada a quatro itens, e condicionou o aceite aos critérios restantes. GK-17, GK-18, GK-19, GK-20, GK-23 e GK-49 dependem só do aceite. O aceite é do Rodrigo, no card de cada história. **Fechado:** aceites formais das oito entregas em 08/12 ([DoD da Sprint 4](sprint-4/testes/DoD-Sprint-4-QA.md)).
- **Plano oficial no Drive:** o acesso de edição foi liberado e o [documento oficial](https://docs.google.com/document/d/1mDdxtrJHCuWBl0R0OGmVV3VwQGZiLs9ScUxhb2EYeUE/edit) foi preenchido em 03/12 com esta versão. A [planilha oficial de acompanhamento](https://docs.google.com/spreadsheets/d/14KzBixl4VSOzBkbSITEfVc2ihrQ2HK34rmzvcPPHFSg/edit) também foi preenchida no mesmo dia.
- **Decisões de DoR:** a Ata da Planning de 02/12 não registrou os pontos de DoR da seção 8. O PO registrou as decisões no Jira em 07/12 (GK-18: repetição = 409; GK-20: gênero, plataforma e preço inclusivo, com interseção). QA-R3-013 e QA-R3-027 voltaram a PLANEJADO. Falta levar os cenários para o Gherkin das descrições. **No fechamento:** continua pendente (Q-09 em 6/8), como ação para a Planning da Sprint 5.
- **GK-18 e GK-20:** validadas pelo QA e publicadas em homologação na noite de 07/12; falta o aceite. Na demonstração, o filtro de plataforma não separa nada, porque a carga de demonstração só tem jogos `PC`. **Fechado:** aceitas em 08/12.
- **GK-75:** o prazo de 07/12 venceu com a homologação bloqueada. Depois da publicação da noite de 07/12, as cinco sessões foram feitas em 08/12 na homologação: **4 de 5 sem ajuda em até 300 s, média 224,2 s**, conforme a [planilha de registro](https://docs.google.com/spreadsheets/d/1ZHFqitLCXtjkV2IGQPM3QdWpAq-RBD5tiEBKEGYqMTw/edit). A meta foi atingida. O travamento da S3 (pagamento no celular) foi registrado como Bug de prioridade média na [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189), no backlog da Sprint 5. O Rodrigo consolidou na GK-176 e registrou o aceite do PO ([Protocolo GK-75](sprint-4/testes/GK-75-usabilidade.md)).

# 8\. Cronograma de trabalho e ponto de controle

| Data | Atividade de QA |
|---|---|
| 01/12 (ter) — Planning | Apresentar este plano; levar os pontos de DoR abaixo; confirmar validadores; pedir acesso de edição aos modelos do Drive |
| 02/12 (qua) | Publicar plano e planilha no Drive; comentar nas subtarefas de validação (GK-158, 161, 166, 169) os casos de cada uma; preparar fixtures de dados isolados |
| 03 a 05/12 | Validar entregas conforme chegam aos PRs; parecer formal em cada PR |
| 07/12 (seg) — ponto de controle | Situação da matriz, Q-12 parcial, bugs abertos; confirmar GK-17 em homologação para as sessões |
| 08/12 (ter) | Sessões GK-75 (cinco participantes novos); acesso cruzado GK-163 na versão integrada |
| 09/12 (qua) | Regressão completa, consolidação dos indicadores, transformar o pré-relatório em relatório da Sprint 4 |
| 10/12 (qui) — Review | Parecer de QA, evidências e pendências reais; nada declarado sem prova |

**Como foi na prática:**

- A homologação ficou bloqueada até a noite de 07/12. Por isso, o smoke e as sessões da GK-75 foram para 08/12.
- A GK-18 e a GK-20 chegaram à `main` em 07/12 e foram validadas em 08/12.
- A Review e a Retrospectiva foram antecipadas para 09/12, às 7h.
- O encerramento no Jira foi em 10/12.

**Pontos de DoR para a Planning (QA):**

1. **GK-20:** PO define quais filtros (gênero, plataforma, faixa de preço) e como se combinam. Sem isso, QA-R3-027 fica BLOQUEADO e a história não cumpre "critérios testáveis".
2. **GK-18:** definir a resposta de cancelar um pedido já cancelado (repetir devolve o mesmo pedido, como no pagamento, ou 409) e se o cancelamento usa `POST /pedidos/{id}/cancelamento`.
3. **GK-23 / GK-49 / GK-70:** padronizar a recusa de acesso cruzado em **404** ("não encontrado", sem revelar existência), como no driver e na rota atual. O critério da GK-23 diz "acesso negado"; alinhar a redação.
4. **GK-19:** confirmar se visitante recebe 401 e cliente 403, e se o front bloqueia a URL direta, não só esconde o menu.
5. **GK-49:** ratificar os 2 pontos na Planning Poker.
6. Marcar "Dependências identificadas" em cada US só depois de conferir na reunião.

# 9\. Fontes e links oficiais

- Plano de Qualidade e Testes R3 (Drive, oficial): https://docs.google.com/document/d/1mDdxtrJHCuWBl0R0OGmVV3VwQGZiLs9ScUxhb2EYeUE/edit
- Acompanhamento QA R3 (Drive): https://docs.google.com/spreadsheets/d/14KzBixl4VSOzBkbSITEfVc2ihrQ2HK34rmzvcPPHFSg/edit — espelho no Git: [Acompanhamento-QA-R3.xlsx](Acompanhamento-QA-R3.xlsx)
- Relatório de QA da Sprint 4 (final, 11/12/2026): [sprint-4/testes/Pre-Relatorio-QA-Sprint-4.md](sprint-4/testes/Pre-Relatorio-QA-Sprint-4.md). Drive: https://docs.google.com/document/d/1F70VIrlUh0ppbFLz5rhlrTt87jBwwUU5yyhOI2yDK5s/edit
- Plano da Release 3 (Drive): https://docs.google.com/document/d/1UIElHLsm6CaOhSQMNL3ZmI_nx5MZmNiZEdSxKgUqCdA/edit
- Plano de Qualidade (Q-01 a Q-15): https://docs.google.com/spreadsheets/d/1oFIoArPRYugK9tnwQFsLC75rlv7r4TiK/edit
- Análise de Riscos baseada em defeitos: https://docs.google.com/spreadsheets/d/1-V-hE9YR3ZEPaU3jr15yCcHHMzlV64ej/edit
- DoD Sprint e Release: https://docs.google.com/spreadsheets/d/1Mr-6oT0po8POyaRGD75hCEQjqA-TzI4Q/edit
- Jira GK-155: https://pedrolucas0721.atlassian.net/browse/GK-155 \| Sprint 4: `project = GK AND sprint = 39 ORDER BY key`
