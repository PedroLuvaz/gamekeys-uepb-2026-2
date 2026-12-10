# Pré-relatório de QA — Sprint 4

## Consolidação de 10/12/2026

A [matriz de QA](https://docs.google.com/spreadsheets/d/14KzBixl4VSOzBkbSITEfVc2ihrQ2HK34rmzvcPPHFSg/edit) registra 34/34 casos aprovados. O smoke independente em `ad76e77` aprovou 25/25 verificações. Quatro de cinco sessões atingiram a meta de usabilidade, com média observada de 224,2 s. A dificuldade de pagamento no Android está na [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189). A revisão de layout e a consolidação por história estão na [exportação do Drive](Pre-Relatorio-QA-Sprint-4.docx).

## Histórico dos cortes

## GameKeys \| Release 3 \| Sprint 4 (01 a 10/12/2026) \| QA: Pedro Lucas Vaz de Andrade \| Estrutura preparada em 28/11/2026

Situação: **em preenchimento. Corte original em 03/12/2026 (manhã), complementado em 03/12 à tarde e no fim do dia, em 05/12 (tarde e noite), em 06/12, no ponto de controle de 07/12 e em 08/12.** O que ainda não foi medido segue como "a medir". Só preencher com evidência conferida (data, commit, ambiente, link). Na Review de 10/12 este arquivo passa a ser o Relatório de QA da Sprint 4. Plano de referência: [Plano de Qualidade e Testes R3](../../Plano-de-Qualidade-e-Testes-Release-3.md). Card: GK-155 / GK-188.

**Adendo de 08/12, após os cortes documentados abaixo:** a [DoD atualizada](DoD-Sprint-4-QA.md) registra GK-17, GK-18, GK-19, GK-20, GK-23, GK-49, GK-70 e GK-75 como concluídas e aceitas formalmente pelo PO: 24/32 SP planejados para toda a Sprint 4. O QA-R3 terminou em 34/34 e o smoke de homologação em 25/25. O [PR #95](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/95) foi mesclado; a dificuldade de pagamento mobile da S3 está aberta na [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189). As tabelas abaixo conservam os estados de seus cortes originais para auditoria. Review, Retrospectiva e fechamento administrativo permanecem pendentes.

## 1\. Identificação da versão testada

| Campo | Valor |
|---|---|
| Commit da main no corte | Corte original (03/12, manhã): `26e3354`, sem mudança desde 26/11. Complemento: em 03/12 às 13h22 (Fortaleza) o PR #79 (GK-150 e GK-177, só documentos) entrou na `main` como `94ab68e`, com CI verde ([run 47149778910](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47149778910)). Às 15h13 o PR #83 (GK-19) entrou na `main` como `34124eb`, com CI verde ([run 47171376686](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47171376686)). Em 05/12 às 18h54 entraram os PRs #82 (com o #87) e #81, e às 19h33 o #86. Com isso, a `main` ficou em `225d61d`, com CI verde ([run 47577590088](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47577590088)). Em 07/12 às 15h42 o PR #88 (protocolo da GK-70 em escopo completo no CI e documentos de QA) entrou na `main` como `46a8b83`, com CI verde ([run 47893754719](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47893754719)); o código da API e da tela é o mesmo do `225d61d`. Na noite de 07/12 entraram o PR #90 (documentos do ponto de controle, `ec2d22b`), o #91 (GK-20) e o #92 (GK-18). A `main` ficou em `ad76e77`, com CI verde ([run 47950771927](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47950771927)) |
| Versões testadas no corte de 03/12 | PR #83 `7f55989` (GK-19) e PR #84 `ab0cdd7` (GK-23), em PostgreSQL local isolado. Detalhes no [Registro de QA de 03/12](REGISTRO-QA-2026-12-03.md). Em 05/12: `main` `225d61d` (versão integrada), em PostgreSQL local isolado. Detalhes no [Registro de QA de 05/12](REGISTRO-QA-2026-12-05.md). Em 07/12: CI da `main` `46a8b83` conferido no log ([Registro de QA de 07/12](REGISTRO-QA-2026-12-07.md)). Em 08/12: `main` `ad76e77`, com a GK-18 e a GK-20, em PostgreSQL local isolado ([Registro de QA de 08/12](REGISTRO-QA-2026-12-08.md)) |
| Versão (`/saude/versao`) | homologação em `ad76e77` desde a noite de 07/12 (conferido pelo QA no smoke QA-R3-033); antes, 1 publicação (`34124eb`, 03/12) e bloqueios por migrações divergentes |
| Run do CI no commit | PR #83 [46997749231](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/46997749231); PR #84 [47000353505](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47000353505); PR #82 `736aefb` [47571112446](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47571112446) (com o #87 integrado); `main` `225d61d` [47577590088](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47577590088); `main` `46a8b83` [47893754719](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47893754719); `main` `ad76e77` [47950771927](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47950771927) |
| Homologação (web e API) | publicada só a GK-19 (`34124eb`, 03/12). As publicações de 05/12 e de 07/12 foram bloqueadas por migrações divergentes ([run 47577870905](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47577870905), [run 47817846270](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47817846270), [run 47894324074](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47894324074), [run 47913130928](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47913130928), [run 47951204737](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47951204737), [run 47951442743](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47951442743)). Na noite de 07/12 (22h56, Fortaleza) o DevOps aplicou as migrações e o `ad76e77` foi publicado ([run 47951442743](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47951442743)); smoke QA-R3-033 com 25/25 ([Registro de homologação 08/12](REGISTRO-QA-2026-12-08-homologacao.md)) |
| Data e hora do corte | 03/12/2026; complementos em 05/12/2026, 19h40, em 07/12/2026, 16h50, e em 08/12/2026 (Fortaleza) |

## 2\. Resultado por história

A conferência item a item da DoD de cada história está em [DoD da Sprint 4](DoD-Sprint-4-QA.md) (corte de 07/12; GK-18 e GK-20 em 08/12).

| Chave | Casos | Aprovados / executados | Validou | PR e revisão | CI | Homologação | Aceite PO | Situação |
|---|---|---|---|---|---|---|---|---|
| GK-17 Biblioteca | QA-R3-001 a 005 | **5 / 5** | Wagner (GK-172), 05/12 | PR #82 aprovado e integrado à `main` em 05/12 | Verde | Publicada (`ad76e77`, 07/12) | — | Na `main`, validada e publicada em homologação; falta o aceite do PO |
| GK-23 Histórico | QA-R3-006 a 009 + extra | **5 / 5** | Pedro (GK-158), 03/12 | Integrado à `main` em 05/12 pelo #82, que incluía o #87 | Verde | Publicada (`ad76e77`, 07/12) | — | Na `main`, validada e publicada em homologação; falta o aceite do PO |
| GK-18 Cancelar não pago | QA-R3-010 a 016 | **7 / 7** | Pedro (GK-166), 08/12 | PR #92 aprovado e integrado à `main` em 07/12 (`ad76e77`) | Verde | Publicada (`ad76e77`, 07/12) | — | Na `main`, validada pelo QA ([Registro 08/12](REGISTRO-QA-2026-12-08.md)) e publicada em homologação; falta o aceite do PO |
| GK-19 Acesso por perfil | QA-R3-017 a 021 | **5 / 5** (QA-R3-021 em API e tela) | Pedro (GK-161), 03/12 | PR #83 aprovado e integrado à `main` em 03/12 (`34124eb`) | Verde | Publicada (`34124eb`; `ad76e77` em 07/12) | — | Na `main` e em homologação; falta o aceite do PO |
| GK-49 Isolamento | QA-R3-022 a 024 | **3 / 3** | Wagner (GK-174), 05/12 | PR #82 aprovado e integrado à `main` em 05/12 | Verde | Publicada (`ad76e77`, 07/12) | — | Inventário de titularidade nas 12 rotas com token; validada e publicada em homologação; falta o aceite do PO |
| GK-70 Driver acesso cruzado | QA-R3-022 a 024 (versão integrada) | **3 / 3** | Execução Pedro (GK-163), 05/12; revisão Wagner | Protocolo na `main` desde 05/12 | Verde | — | — | Medida atendida na `main` `225d61d`: 4/4 recusas 404 (100%) e 0 vazamentos. Repetida no CI da `main` `46a8b83` em 07/12 (0 falhas). Falta a revisão das evidências |
| GK-20 Busca e filtros | QA-R3-025 a 029 | **5 / 5** | Pedro (GK-169), 08/12 | PR #91 aprovado e integrado à `main` em 07/12 | Verde | Publicada (`ad76e77`, 07/12) | — | Na `main`, validada pelo QA ([Registro 08/12](REGISTRO-QA-2026-12-08.md)) e publicada em homologação; falta o aceite do PO |
| GK-75 Driver compra sem ajuda | QA-R3-030 | **4 / 5 sessões** | Pedro executou (08/12); Rodrigo consolidou (GK-176) | N/A | N/A | Publicada (`ad76e77`, 07/12) | Bug a abrir (S3) | Meta atingida conforme a [planilha de registro](https://docs.google.com/spreadsheets/d/1ZHFqitLCXtjkV2IGQPM3QdWpAq-RBD5tiEBKEGYqMTw/edit): 4 de 5 sem ajuda em até 300 s, média 224,2 s ([Protocolo GK-75](GK-75-usabilidade.md)). GK-176 consolidada e aceite do PO registrado em 08/12 |

## 3\. Drivers arquiteturais

**GK-70 — DA-SEG-I2-01.** Medida: 100% das tentativas de acesso cruzado recusadas com 404 e 0 dados de outro cliente. A medida do driver só vale na versão integrada (GK-163), executada pelo QA em 05/12 na `main` `225d61d` ([evidência JSON](GK-163-isolamento-main-2026-12-05.json), [Registro 05/12](REGISTRO-QA-2026-12-05.md)).

| Rota | A → B | B → A | Dado alheio exposto? | Evidência |
|---|---|---|---|---|
| `GET /pedidos/{id}` | 404 igual ao de inexistente | 404 igual ao de inexistente | Não | [Registro 05/12](REGISTRO-QA-2026-12-05.md) |
| `POST /pedidos/{id}/pagamento` | 404, sem pagar | 404, sem pagar | Não | [Registro 05/12](REGISTRO-QA-2026-12-05.md) |
| Cancelamento do pedido (GK-18) | 404 igual ao de inexistente, sem cancelar | idem | Não | [Registro 08/12](REGISTRO-QA-2026-12-08.md) |
| Listagem de pedidos (GK-23) | só os próprios pedidos, ids de B na URL ignorados | idem | Não | [Registro 05/12](REGISTRO-QA-2026-12-05.md) |
| Biblioteca de chaves (GK-17) | só as próprias chaves, ids de B na URL ignorados | idem | Não | [Registro 05/12](REGISTRO-QA-2026-12-05.md) |
| Carrinho (`/carrinho/itens/{id}`) | carrinho de B inalterado | — | Não | inventário de titularidade (`backend/tests/test_titularidade_gk49.py`) |
| **Total** | **4 / 4 recusas 404 (100%)** em 05/12; **6 / 6** em 08/12, já com o cancelamento | | **0 vazamentos** | 20 controles em 05/12; 22 em 08/12 ([JSON](GK-70-isolamento-main-2026-12-08.json)) |

**GK-75 — DA-USA-I1-03.** Medida: ≥ 4 de 5 participantes concluem em até 300 s sem ajuda. Tarefa lida ao participante: *"Crie uma conta, compre um jogo de sua escolha e mostre onde está a chave que você comprou."*

| Sessão | Participante (código) | Nunca usou o sistema? | Tempo (s) | Concluiu sem ajuda? | Onde travou | Ajuste aberto |
|---|---|---|---|---|---|---|
| S1 | P1 | Sim | 184 | Sim | Nenhum | Não |
| S2 | P2 | Sim | 142 | Sim | Nenhum | Não |
| S3 | P3 | Sim | 348 | Não: pediu orientação e passou de 300 s | Finalização e pagamento (botão "Confirmar pagamento" no celular) | Bug a abrir |
| S4 | P4 | Sim | 236 | Sim | Nenhum | Não |
| S5 | P5 | Sim | 211 | Sim | Nenhum | Não |
| **Resultado** | | | **média 224,2** | **4 / 5** | | |

Sessões de 08/12/2026 na homologação (`ad76e77`), transcritas da [planilha de registro](https://docs.google.com/spreadsheets/d/1ZHFqitLCXtjkV2IGQPM3QdWpAq-RBD5tiEBKEGYqMTw/edit) e detalhadas no [Protocolo GK-75](GK-75-usabilidade.md). **Meta atingida: 4 de 5 (80%), conforme os registros do aplicador.**

Regras do protocolo: participantes diferentes dos cinco da R2; ambiente e commit iguais nas cinco sessões; cronômetro começa ao abrir a página inicial e para quando a chave aparece na biblioteca; qualquer pergunta respondida conta como ajuda; nome real fica fora do repositório (só o código P1 a P5). Base histórica da R2 (não substitui): 5/5, média 186,6 s.

## 4\. Indicadores do recorte da Sprint 4

| ID | Meta | Resultado Sprint 4 | Evidência |
|---|---|---|---|
| Q-01 | 100% | parcial em 05/12: testes de senha verdes no CI da `main` `225d61d`; nenhum schema da API devolve `senha_hash` (conferido no OpenAPI) | [run 47577590088](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47577590088) |
| Q-02 | 100% das rotas | parcial em 08/12: as 5 rotas novas (`/administracao`, `GET /pedidos`, `/biblioteca`, cancelamento e busca) conferidas; as 12 rotas com token estão no inventário de titularidade; a busca é pública por decisão do PO | [Registro 08/12](REGISTRO-QA-2026-12-08.md) |
| Q-03 | 0 duplicações | parcial em 08/12: 0 duplicações depois dos cancelamentos e de 20 rodadas pagar × cancelar; 100×20 verde no CI da `main` `ad76e77` | [Registro 08/12](REGISTRO-QA-2026-12-08.md) |
| Q-04 | 100% dos fluxos | parcial em 08/12: cancelamento com falha injetada desfaz tudo (QA-R3-014); checkout com rollback testado desde a R2 | [Registro 08/12](REGISTRO-QA-2026-12-08.md) |
| Q-05 | ≥ 4/5 em ≤ 5 min | 4 de 5 sem ajuda em até 300 s (80%), média 224,2 s (08/12, homologação `ad76e77`) | [Protocolo GK-75](GK-75-usabilidade.md) e [planilha](https://docs.google.com/spreadsheets/d/1ZHFqitLCXtjkV2IGQPM3QdWpAq-RBD5tiEBKEGYqMTw/edit) |
| Q-06 | 100% | 12 de 12 mensagens das telas novas em português, incluindo a API fora do ar, o cancelamento recusado e a busca sem resultado (QA-R3-034 completo) | [Registro 06/12](REGISTRO-QA-2026-12-06.md) e [Registro 08/12](REGISTRO-QA-2026-12-08.md) |
| Q-07 | 0 no fechamento | 0 bugs abertos em 07/12 (nenhum Bug criado na Sprint 4) | Filtro de bugs do Jira |
| Q-08 | 100% | 34 de 34 casos executados e aprovados em 08/12 (100%), mais 1 extra; o QA-R3-030 (sessões da GK-75) foi aprovado com 4 de 5 | [Registro de homologação 08/12](REGISTRO-QA-2026-12-08-homologacao.md) e [Protocolo GK-75](GK-75-usabilidade.md) |
| Q-09 | 100% | parcial em 07/12: o PO registrou as decisões da GK-18 e da GK-20 nos comentários do Jira; o Gherkin das descrições ainda tem só os 2 cenários originais e "Dependências identificadas" segue desmarcada | Comentários do PO na GK-18 e na GK-20, 07/12 |
| Q-10 | ≤ 20% | a medir (SM/PO) | — |
| Q-11 | 100% dos PRs | parcial em 08/12: 9 de 9 PRs mesclados na `main` com aprovação de outro integrante (#79, #83, #82, #81, #86, #88, #90, #91 e #92); o #87 entrou pelo #82 | GitHub |
| Q-12 | ≥ 90% | parcial em 08/12: 10 de 10 execuções do `ci.yml` verdes na `main` desde 01/12 (100%). Fora da Q-12: a homologação publicou o `ad76e77` na noite de 07/12, depois de 9 tentativas bloqueadas desde 03/12 | [run 47950771927](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47950771927) |
| Q-13 | ≤ 20% desvio | a medir (SM) | — |
| Q-14 | 0 | parcial em 07/12: 0 erros do Ruff em todas as execuções da `main`, até `46a8b83` | [run 47893754719](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47893754719) |
| Q-15 | 100% checklist | parcial em 06/12: 4 de 5 itens (README com a R3, índice, contratos das 3 rotas novas, 0 links quebrados, Drive e Git iguais nos documentos da R3); falta subir no Drive o Plano de Qualidade.xlsx e a Análise de Riscos atualizados | [README](../../../../README.md) |

## 5\. Bugs da sprint

| Chave | Título | Severidade | US | Status | Reteste |
|---|---|---|---|---|---|
| — | nenhum registrado até o corte | — | — | — | — |

## 6\. Riscos (situação no fechamento)

| ID | Risco | Situação no início | Situação no corte (08/12) | Situação no fechamento | Evidência |
|---|---|---|---|---|---|
| RQ-01 | Acesso cruzado a pedidos e chaves | Aberto (15, Evitar) | Tratado na `main`: GK-163 com 4/4 recusas 404 e 0 vazamentos, repetido no CI de 07/12; GK-174 validada pelo Wagner; publicada em homologação na noite de 07/12 e conferida no smoke de 08/12 (404 para outro cliente) | a preencher | [Registro 05/12](REGISTRO-QA-2026-12-05.md) |
| RQ-02 | Perfil indevido em função de administrador | Parcial (12, Mitigar) | Tratado na Sprint 4: área admin validada pelo QA (QA-R3-017 a 021), na `main` e em homologação desde 03/12; rotas de cadastro na Sprint 5 | a preencher | [Registro 03/12](REGISTRO-QA-2026-12-03.md) |
| RQ-03 | Cancelamento inconsistente (proposta do QA) | Novo (12, Mitigar) | Tratado na `main` em 08/12: 409 na repetição e no pago, 404 para outro cliente, rollback completo com falha injetada e 20 rodadas pagar × cancelar com uma só transição e publicado em homologação (smoke de 08/12) | a preencher | [Registro de homologação 08/12](REGISTRO-QA-2026-12-08-homologacao.md) |
| RQ-04 | Lote de chaves gravado pela metade | Aberto (9, Mitigar) | Fora da Sprint 4 | Fora da Sprint 4 (tratado na Sprint 5) | — |
| RQ-05 | Cliente não conclui a compra ou não acha a chave | Aberto (9, Mitigar) | Tratado em 08/12: 4 de 5 participantes compraram e acharam a chave na biblioteca sem ajuda em até 300 s. O travamento da S3 (pagamento no celular) vira Bug, ainda a abrir | a preencher | [Protocolo GK-75](GK-75-usabilidade.md) |

## 7\. Parecer de QA

A preencher na Review de 10/12: o que foi comprovado, o que ficou pendente e as limitações que o PO precisa conhecer antes do aceite (GK-155, cenário 3).

## 8\. Histórico

| Data | Registro | Responsável |
|---|---|---|
| 28/11/2026 | Estrutura do pré-relatório preparada; nenhum resultado medido | Pedro (QA) |
| 03/12/2026 (manhã) | Corte parcial: GK-19 e GK-23 validadas pelo QA nos PRs (9 casos da matriz e 1 extra, todos aprovados); indicadores parciais; riscos com situação de 03/12 | Pedro (QA) |
| 03/12/2026 (tarde) | Complemento: PR #79 integrado à `main` às 13h22 (Fortaleza); primeira amostra da Q-11 e da Q-12; cobertura do QA-R3-021 separada entre API e tela, conforme a revisão do Wagner no PR #81 | Pedro (QA) |
| 03/12/2026 (fim do dia) | PR #83 (GK-19) integrado à `main` às 15h13; #84 e #85 mesclados em branches de base e encaminhados à `main` pelo PR #87; Q-11 e Q-12 em 2 de 2; plano oficial e planilha oficial do Drive preenchidos. Tela do QA-R3-021 executada pelo QA na `main` (7 de 7 aprovados), com uma observação de aparência no menu | Pedro (QA) |
| 05/12/2026 | PR #82 com a tela da biblioteca (GK-171), o inventário de titularidade (GK-173) e o #87 integrado; CI verde (385/164/21); ordem #87 → #82 → #81 → #86 testada sem conflito | Pedro (QA) |
| 05/12/2026 (noite) | PRs #82 (com o #87), #81 e #86 na `main` (`225d61d`). Wagner validou a GK-172 e a GK-174. QA executou a GK-163 (driver atendido: 4/4 recusas 404, 0 vazamentos), o QA-R3-023, a regressão (031) e a duplicidade (032). Homologação bloqueada pela migração 0008. Q-08 19/34, Q-11 5/5, Q-12 5/5 | Pedro (QA) |
| 06/12/2026 | QA-R3-034 (Q-06) executado em parte na versão integrada: 10/10 mensagens aprovadas nas telas existentes, incluindo API fora do ar. O caso segue aberto até existirem as telas de cancelamento e busca. Q-01 atualizado com o CI da `main` | Pedro (QA) |
| 06/12/2026 (noite) | Q-15 conferida (4 de 5 itens; falta o upload dos xlsx gerais no Drive). README da raiz atualizado com a situação da R3 | Pedro (QA) |
| 07/12/2026 | Ponto de controle: PR #88 na `main` (`46a8b83`), CI verde e homologação bloqueada de novo. DoD conferida por história (13 de 24 pontos de produto na `main` com critérios validados; nenhum aceite do PO). Decisões do PO liberaram o QA-R3-013 e o 027; roteiros da GK-18 e da GK-20 prontos. Prazo da GK-75 vencido, com proposta ao PO. Q-08 19/34, Q-11 6/6, Q-12 7/7 | Pedro (QA) |
| 08/12/2026 | PRs #91 (GK-20) e #92 (GK-18) na `main` (`ad76e77`). QA validou a GK-18 (QA-R3-010 a 016) e a GK-20 (QA-R3-025 a 029) com roteiros próprios: 27/27 na API e 12/12 na tela; QA-R3-034 completo (12/12). Regressão verde (404 testes; GK-70 6/6 com o cancelamento). Q-08 em 32/34; homologação bloqueada pelas migrações 0008 e 0009 | Pedro (QA) |
| 08/12/2026 (manhã) | Homologação publicada pelo DevOps no `ad76e77` na noite de 07/12. QA executou o smoke QA-R3-033: 25/25 (API e tela). Homologação da DoD atendida em GK-17, GK-23, GK-49, GK-18 e GK-20. Q-08 em 33/34; falta o QA-R3-030 (sessões da GK-75), com planilha de registro pronta no Drive | Pedro (QA) |
| 08/12/2026 (tarde) | Sessões da GK-75 (QA-R3-030) na homologação `ad76e77`: 4 de 5 sem ajuda em até 300 s, média 224,2 s; meta do driver atingida conforme a [planilha](https://docs.google.com/spreadsheets/d/1ZHFqitLCXtjkV2IGQPM3QdWpAq-RBD5tiEBKEGYqMTw/edit). S3 travou no pagamento no celular (Bug a abrir). Q-05 4/5, Q-08 34/34. Rodrigo consolidou na GK-176 e registrou o aceite do PO na GK-75 | Pedro (QA) |
