# Relatório de QA — Sprint 4

## GameKeys \| Release 3 \| Sprint 4 (01 a 10/12/2026) \| QA: Pedro Lucas Vaz de Andrade \| Relatório final de 11/12/2026

Situação: **final.** Este arquivo foi o pré-relatório da Sprint 4. A estrutura foi preparada em 28/11/2026 e preenchida nos cortes de 03, 05, 06, 07 e 08/12. Com a Review e a Retrospectiva de 09/12 e o encerramento da sprint no Jira em 10/12/2026, às 21h23 (Fortaleza), passa a ser o **Relatório de QA da Sprint 4**. O nome do arquivo e o link do Drive foram mantidos para não quebrar referências.

**Versão final:** `main` em [`245b133`](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/commit/245b1333bef7b266f3907eb1c374055aa54d68c5), com CI aprovado ([run 48306405451](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/48306405451)) e homologação publicada no mesmo commit ([run 48306998721](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/48306998721)). Em 11/12, o QA conferiu que `/saude/versao` devolve `245b133`. Desde o `ad76e77`, validado pelo QA em 08/12, só mudaram o workflow de publicação (GK-136) e documentos. O código da API, da tela e das migrações é idêntico.

**Resumo:**

- **Entregas:** 8 entregas de produto e drivers (24 SP), concluídas e aceitas formalmente pelo PO em 08/12. A sprint fechou com 14 de 14 cards e 32 de 32 SP no Jira ([Relatório de Métricas R3](../../Relatorio-de-Metricas-R3.docx)).
- **Testes:** QA-R3 com 34 de 34 casos executados e aprovados (Q-08). Smoke independente da homologação com 25 de 25 ([Registro de homologação 08/12](REGISTRO-QA-2026-12-08-homologacao.md)).
- **Usabilidade:** a GK-75 registra 4 de 5 sessões na meta, com média de 224,2 s, conforme a [planilha do aplicador](https://docs.google.com/spreadsheets/d/1ZHFqitLCXtjkV2IGQPM3QdWpAq-RBD5tiEBKEGYqMTw/edit).
- **Bugs:** 0 críticos ou altos. Um bug de prioridade média, a [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189), está no backlog.

A exportação do Drive está em [Pre-Relatorio-QA-Sprint-4.docx](Pre-Relatorio-QA-Sprint-4.docx). Plano de referência: [Plano de Qualidade e Testes R3](../../Plano-de-Qualidade-e-Testes-Release-3.md). Card: GK-155 / GK-188.

As tabelas das seções 1 a 6 trazem a coluna ou a linha do fechamento e preservam os valores dos cortes anteriores para auditoria. Regra mantida: só entra resultado com evidência conferida (data, commit, ambiente e link).

## 1\. Identificação da versão testada

| Campo | Valor |
|---|---|
| Commit da main no corte | Corte original (03/12, manhã): `26e3354`, sem mudança desde 26/11. Complemento: em 03/12 às 13h22 (Fortaleza) o PR #79 (GK-150 e GK-177, só documentos) entrou na `main` como `94ab68e`, com CI verde ([run 47149778910](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47149778910)). Às 15h13 o PR #83 (GK-19) entrou na `main` como `34124eb`, com CI verde ([run 47171376686](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47171376686)). Em 05/12 às 18h54 entraram os PRs #82 (com o #87) e #81, e às 19h33 o #86. Com isso, a `main` ficou em `225d61d`, com CI verde ([run 47577590088](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47577590088)). Em 07/12 às 15h42 o PR #88 (protocolo da GK-70 em escopo completo no CI e documentos de QA) entrou na `main` como `46a8b83`, com CI verde ([run 47893754719](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47893754719)); o código da API e da tela é o mesmo do `225d61d`. Na noite de 07/12 entraram o PR #90 (documentos do ponto de controle, `ec2d22b`), o #91 (GK-20) e o #92 (GK-18). A `main` ficou em `ad76e77`, com CI verde ([run 47950771927](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47950771927)) |
| Versões testadas no corte de 03/12 | PR #83 `7f55989` (GK-19) e PR #84 `ab0cdd7` (GK-23), em PostgreSQL local isolado. Detalhes no [Registro de QA de 03/12](REGISTRO-QA-2026-12-03.md). Em 05/12: `main` `225d61d` (versão integrada), em PostgreSQL local isolado. Detalhes no [Registro de QA de 05/12](REGISTRO-QA-2026-12-05.md). Em 07/12: CI da `main` `46a8b83` conferido no log ([Registro de QA de 07/12](REGISTRO-QA-2026-12-07.md)). Em 08/12: `main` `ad76e77`, com a GK-18 e a GK-20, em PostgreSQL local isolado ([Registro de QA de 08/12](REGISTRO-QA-2026-12-08.md)) |
| Versão (`/saude/versao`) | homologação em `ad76e77` desde a noite de 07/12 (conferido pelo QA no smoke QA-R3-033); antes, 1 publicação (`34124eb`, 03/12) e bloqueios por migrações divergentes |
| Run do CI no commit | PR #83 [46997749231](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/46997749231); PR #84 [47000353505](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47000353505); PR #82 `736aefb` [47571112446](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47571112446) (com o #87 integrado); `main` `225d61d` [47577590088](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47577590088); `main` `46a8b83` [47893754719](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47893754719); `main` `ad76e77` [47950771927](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47950771927) |
| Homologação (web e API) | publicada só a GK-19 (`34124eb`, 03/12). As publicações de 05/12 e de 07/12 foram bloqueadas por migrações divergentes ([run 47577870905](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47577870905), [run 47817846270](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47817846270), [run 47894324074](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47894324074), [run 47913130928](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47913130928), [run 47951204737](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47951204737), [run 47951442743](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47951442743)). Na noite de 07/12 (22h56, Fortaleza) o DevOps aplicou as migrações e o `ad76e77` foi publicado ([run 47951442743](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47951442743)); smoke QA-R3-033 com 25/25 ([Registro de homologação 08/12](REGISTRO-QA-2026-12-08-homologacao.md)) |
| Data e hora do corte | 03/12/2026; complementos em 05/12/2026, 19h40, em 07/12/2026, 16h50, e em 08/12/2026 (Fortaleza) |
| **Versão final (fechamento)** | `main` em [`245b133`](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/commit/245b1333bef7b266f3907eb1c374055aa54d68c5) (09/12, PR #100, só documentos). CI verde ([run 48306405451](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/48306405451)) e homologação publicada no mesmo commit ([run 48306998721](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/48306998721)); `/saude/versao` conferido pelo QA em 11/12. `git diff ad76e77 245b133 -- backend/app backend/migracoes frontend/src` vazio: o código de produto é o validado em 08/12 |
| **Encerramento da sprint** | Review e Retrospectiva em 09/12/2026, às 7h ([Ata da Review](../Ata-Review-Sprint-4.docx) e [Ata da Retrospectiva](../Ata-Retrospectiva-Sprint-4.docx)). Sprint encerrada no Jira em 10/12/2026, às 21h23 (Fortaleza), com 14/14 cards concluídos |

## 2\. Resultado por história

A conferência item a item da DoD de cada história está em [DoD da Sprint 4](DoD-Sprint-4-QA.md) (corte de 07/12, atualizada em 08/12 com GK-18, GK-20 e os aceites do PO). Situação no fechamento: as oito entregas estão concluídas no Jira e aceitas pelo PO.

| Chave | Casos | Aprovados / executados | Validou | PR e revisão | CI | Homologação | Aceite PO | Situação |
|---|---|---|---|---|---|---|---|---|
| GK-17 Biblioteca | QA-R3-001 a 005 | **5 / 5** | Wagner (GK-172), 05/12 | PR #82 aprovado e integrado à `main` em 05/12 | Verde | Publicada (`ad76e77`, 07/12) | [Aceito em 08/12](https://pedrolucas0721.atlassian.net/browse/GK-17?focusedCommentId=10636) | **Concluída e aceita.** Na `main`, validada e publicada em homologação |
| GK-23 Histórico | QA-R3-006 a 009 + extra | **5 / 5** | Pedro (GK-158), 03/12 | Integrado à `main` em 05/12 pelo #82, que incluía o #87 | Verde | Publicada (`ad76e77`, 07/12) | [Aceito em 08/12](https://pedrolucas0721.atlassian.net/browse/GK-23?focusedCommentId=10640) | **Concluída e aceita.** Na `main`, validada e publicada em homologação |
| GK-18 Cancelar não pago | QA-R3-010 a 016 | **7 / 7** | Pedro (GK-166), 08/12 | PR #92 aprovado e integrado à `main` em 07/12 (`ad76e77`) | Verde | Publicada (`ad76e77`, 07/12) | [Aceito em 08/12](https://pedrolucas0721.atlassian.net/browse/GK-18?focusedCommentId=10637) | **Concluída e aceita.** Na `main`, validada e publicada em homologação |
| GK-19 Acesso por perfil | QA-R3-017 a 021 | **5 / 5** (QA-R3-021 em API e tela) | Pedro (GK-161), 03/12 | PR #83 aprovado e integrado à `main` em 03/12 (`34124eb`) | Verde | Publicada (`34124eb`; `ad76e77` em 07/12) | [Aceito em 08/12](https://pedrolucas0721.atlassian.net/browse/GK-19?focusedCommentId=10638) | **Concluída e aceita.** Na `main`, validada e publicada em homologação |
| GK-49 Isolamento | QA-R3-022 a 024 | **3 / 3** | Wagner (GK-174), 05/12 | PR #82 aprovado e integrado à `main` em 05/12 | Verde | Publicada (`ad76e77`, 07/12) | [Aceito em 08/12](https://pedrolucas0721.atlassian.net/browse/GK-49?focusedCommentId=10641) | **Concluída e aceita.** Na `main`, validada e publicada em homologação |
| GK-70 Driver acesso cruzado | QA-R3-022 a 024 (versão integrada) | **3 / 3** | Execução Pedro (GK-163), 05/12; revisão Wagner | Protocolo na `main` desde 05/12 | Verde | Conferida no smoke de 08/12 (404 para outro cliente) | [Aceito em 08/12](https://pedrolucas0721.atlassian.net/browse/GK-70?focusedCommentId=10642) | **Concluída e aceita.** Medida atendida na `main` `225d61d` (4/4 recusas 404, 0 vazamentos) e em 08/12 com o cancelamento (6/6). Roda no CI a cada push. Revisão das evidências pelo Wagner registrada na GK-70 em 08/12 |
| GK-20 Busca e filtros | QA-R3-025 a 029 | **5 / 5** | Pedro (GK-169), 08/12 | PR #91 aprovado e integrado à `main` em 07/12 | Verde | Publicada (`ad76e77`, 07/12) | [Aceito em 08/12](https://pedrolucas0721.atlassian.net/browse/GK-20?focusedCommentId=10639) | **Concluída e aceita.** Na `main`, validada e publicada em homologação |
| GK-75 Driver compra sem ajuda | QA-R3-030 | **4 / 5 sessões** | Pedro executou (08/12); Rodrigo consolidou (GK-176) | N/A | N/A | Publicada (`ad76e77`, 07/12) | [Aceito em 08/12](https://pedrolucas0721.atlassian.net/browse/GK-75?focusedCommentId=10619), com ressalva da S3 | **Concluída e aceita.** Resultado registrado na [planilha do aplicador](https://docs.google.com/spreadsheets/d/1ZHFqitLCXtjkV2IGQPM3QdWpAq-RBD5tiEBKEGYqMTw/edit): 4 de 5 sem ajuda em até 300 s, média 224,2 s ([Protocolo GK-75](GK-75-usabilidade.md)). Consolidação do Rodrigo na GK-176. A dificuldade da S3 está na [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189) |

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
| S3 | P3 | Sim | 348 | Não: pediu orientação e passou de 300 s | Finalização e pagamento (botão "Confirmar pagamento" no celular) | [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189) |
| S4 | P4 | Sim | 236 | Sim | Nenhum | Não |
| S5 | P5 | Sim | 211 | Sim | Nenhum | Não |
| **Resultado** | | | **média 224,2** | **4 / 5** | | |

Sessões de 08/12/2026 na homologação (`ad76e77`), transcritas da [planilha de registro](https://docs.google.com/spreadsheets/d/1ZHFqitLCXtjkV2IGQPM3QdWpAq-RBD5tiEBKEGYqMTw/edit) e detalhadas no [Protocolo GK-75](GK-75-usabilidade.md). **Meta atingida: 4 de 5 (80%), conforme os registros do aplicador.**

Regras do protocolo: participantes diferentes dos cinco da R2; ambiente e commit iguais nas cinco sessões; cronômetro começa ao abrir a página inicial e para quando a chave aparece na biblioteca; qualquer pergunta respondida conta como ajuda; nome real fica fora do repositório (só o código P1 a P5). Base histórica da R2 (não substitui): 5/5, média 186,6 s.

## 4\. Indicadores do recorte da Sprint 4 (fechamento em 10/12/2026)

| ID | Meta | Resultado Sprint 4 | Evidência |
|---|---|---|---|
| Q-01 | 100% | **Atingida.** 100% dos testes de senha verdes em 18 de 18 execuções do CI da `main` de 01 a 10/12. Nenhuma rota nova devolve `senha_hash` (OpenAPI e QA-R3-031) | [run 48306405451](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/48306405451) |
| Q-02 | 100% das rotas | **Atingida no recorte.** 12 de 12 rotas com token cobertas pelo inventário de titularidade, que falha no CI se uma rota nova não declarar como isola o dono. 5 de 5 rotas novas com recusa testada pelo QA: sem token 401, outro cliente 404, perfil errado 403. A busca é pública por decisão do PO. As rotas de cadastro do admin só existem na Sprint 5 | [Registro 08/12](REGISTRO-QA-2026-12-08.md) e `backend/tests/test_titularidade_gk49.py` |
| Q-03 | 0 duplicações | **Atingida.** 0 chaves em mais de um pedido: 100×20 verde em todas as execuções do CI, consulta SQL vazia depois dos cancelamentos e 20 rodadas de pagar × cancelar | [Registro 08/12](REGISTRO-QA-2026-12-08.md) |
| Q-04 | 100% dos fluxos | **Atingida no recorte.** O único fluxo novo que grava dados, o cancelamento, tem rollback completo com falha injetada (QA-R3-014) e responde 503 em português, sem detalhe técnico. As outras entregas só leem dados. Os fluxos de escrita da R2 seguem na regressão verde | [Registro 08/12](REGISTRO-QA-2026-12-08.md) |
| Q-05 | ≥ 4/5 em ≤ 5 min | **4 de 5 sem ajuda em até 300 s (80%), média 224,2 s**, conforme a planilha do aplicador (08/12, homologação `ad76e77`). A S3 está na GK-189 | [Protocolo GK-75](GK-75-usabilidade.md) e [planilha](https://docs.google.com/spreadsheets/d/1ZHFqitLCXtjkV2IGQPM3QdWpAq-RBD5tiEBKEGYqMTw/edit) |
| Q-06 | 100% | **Atingida.** 12 de 12 mensagens das telas novas em português, incluindo a API fora do ar, o cancelamento recusado e a busca sem resultado (QA-R3-034 completo) | [Registro 06/12](REGISTRO-QA-2026-12-06.md) e [Registro 08/12](REGISTRO-QA-2026-12-08.md) |
| Q-07 | 0 no fechamento | **Atingida.** 0 bugs críticos ou altos abertos no fechamento. Um Bug de prioridade média foi aberto em 08/12 e está no backlog: a [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189), relato de usabilidade da S3 ainda não reproduzido | Filtro de bugs do Jira |
| Q-08 | 100% | **Atingida.** 34 de 34 casos executados e aprovados (100%), mais 1 extra. 33 têm execução e evidência do QA, e o QA-R3-030 vem das sessões da GK-75 | [Registro de homologação 08/12](REGISTRO-QA-2026-12-08-homologacao.md) e [Protocolo GK-75](GK-75-usabilidade.md) |
| Q-09 | 100% | **Não atingida: 6 de 8 histórias (75%).** As 8 histórias têm Gherkin, mas o da GK-18 e o da GK-20 seguem com os 2 cenários originais. As decisões que liberaram os casos 013 e 027 (cancelar de novo = 409; filtros por gênero, plataforma e preço inclusivo) estão só nos comentários do PO de 07/12. Em todas as histórias, "Dependências identificadas" segue desmarcada. Ação para a Planning da Sprint 5 | Descrições e comentários da GK-18 e da GK-20 no Jira |
| Q-10 | ≤ 20% | **Atingida: 0%.** 0 de 14 cards incluídos ou retirados depois da Planning, com os 32 SP mantidos. GK-18 e GK-20 tiveram critérios detalhados pelo PO em 07/12, sem mudar escopo nem pontos (medição do SM) | [Relatório de Métricas R3](../../Relatorio-de-Metricas-R3.docx), seção 6 |
| Q-11 | 100% dos PRs | **Atingida.** 17 de 17 PRs mesclados na `main` de 01 a 10/12 com aprovação de outro integrante: #79, #81, #82, #83, #86, #88, #90 a #100. O #84 e o #85 entraram pelo #87, e o #87 pelo #82, com a ressalva registrada na DoD | GitHub |
| Q-12 | ≥ 90% | **Atingida.** 18 de 18 execuções do `ci.yml` verdes na `main` de 01 a 10/12 (100%). Fora da Q-12: a homologação teve 9 tentativas bloqueadas por migrações divergentes entre 03 e 07/12 e publica sem falha desde 08/12 | [run 48306405451](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/48306405451) |
| Q-13 | ≤ 20% desvio | **Atingida: 0%.** 32 de 32 SP concluídos. Na Review de 09/12 eram 27 de 32 (84,4%); os 5 SP de gestão fecharam no mesmo dia (medição do SM) | [Relatório de Métricas R3](../../Relatorio-de-Metricas-R3.docx), seções 2 e 3 |
| Q-14 | 0 | **Atingida.** 0 erros do Ruff (`ruff check` e `ruff format --check`) nas 18 execuções da `main` de 01 a 10/12 | [run 48306405451](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/48306405451) |
| Q-15 | 100% checklist | **4 de 5 itens.** Atendidos: README com a situação da R3; índice dos documentos; contratos das 5 rotas novas em `docs/tecnico/api/` (GK-17, GK-18, GK-19, GK-20 e GK-23); 0 links relativos quebrados nos documentos da R3 e no README (conferido em 11/12). Falta 1: subir no Drive as versões novas da Análise de Riscos e do Plano de Qualidade (xlsx). O conector não tem permissão de edição nesses dois arquivos, então o envio é manual | [README](../../../../README.md) |

## 5\. Bugs da sprint

| Chave | Título | Severidade | US | Status | Reteste |
|---|---|---|---|---|---|
| [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189) | Investigar baixa visibilidade da confirmação do pagamento no mobile (usabilidade GK-75) | Prioridade média. Relato de usabilidade da S3, não é falha técnica comprovada | GK-75 (fluxo de compra; tela de pedido da GK-16) | Backlog, aberto em 08/12 | Ainda não reproduzido. Para a Sprint 5: reproduzir no Android, corrigir se reproduzir e retestar sem ajuda |

## 6\. Riscos (situação no fechamento)

| ID | Risco | Situação no início | Situação no corte (08/12) | Situação no fechamento | Evidência |
|---|---|---|---|---|---|
| RQ-01 | Acesso cruzado a pedidos e chaves | Aberto (15, Evitar) | Tratado na `main`: GK-163 com 4/4 recusas 404 e 0 vazamentos, repetido no CI de 07/12; GK-174 validada pelo Wagner; publicada em homologação na noite de 07/12 e conferida no smoke de 08/12 (404 para outro cliente) | **Mitigado** (fechamento de 10/12): biblioteca e histórico filtram pelo dono do token. GK-70 com 6/6 recusas e 0 vazamentos em 08/12. O protocolo roda no CI a cada push e o 404 para outro cliente foi conferido no smoke da homologação. Acompanhar só na regressão | [Registro 05/12](REGISTRO-QA-2026-12-05.md) |
| RQ-02 | Perfil indevido em função de administrador | Parcial (12, Mitigar) | Tratado na Sprint 4: área admin validada pelo QA (QA-R3-017 a 021), na `main` e em homologação desde 03/12; rotas de cadastro na Sprint 5 | **Mitigado na área admin** (GK-19 com token adulterado, `alg none`, vencido e perfil errado). **Segue aberto para a Sprint 5:** rotas de cadastro de jogos e chaves (GK-50, GK-21 e GK-22) | [Registro 03/12](REGISTRO-QA-2026-12-03.md) |
| RQ-03 | Cancelamento inconsistente (proposta do QA) | Novo (12, Mitigar) | Tratado na `main` em 08/12: 409 na repetição e no pago, 404 para outro cliente, rollback completo com falha injetada e 20 rodadas pagar × cancelar com uma só transição e publicado em homologação (smoke de 08/12) | **Mitigado:** 409 no pedido pago ou já cancelado, 404 para outro cliente, rollback completo com falha injetada e 20 rodadas de pagar × cancelar com um só vencedor. Conferido na homologação no smoke de 08/12 | [Registro de homologação 08/12](REGISTRO-QA-2026-12-08-homologacao.md) |
| RQ-04 | Lote de chaves gravado pela metade | Aberto (9, Mitigar) | Fora da Sprint 4 | **Aberto, para a Sprint 5** (GK-22, GK-51 e GK-74). Casos de teste a definir na Planning da Sprint 5 | Plano R3, seção 4 |
| RQ-05 | Cliente não conclui a compra ou não acha a chave | Aberto (9, Mitigar) | Tratado em 08/12: 4 de 5 participantes compraram e acharam a chave na biblioteca sem ajuda em até 300 s. O travamento da S3 (pagamento no celular) vira Bug, ainda a abrir | Conforme o registro da GK-75: 4/5 na meta (Q-05). A dificuldade da S3 segue na GK-189, no backlog da Sprint 5 | [Protocolo GK-75](GK-75-usabilidade.md) e [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189) |

## 7\. Parecer de QA

**Parecer de QA da Sprint 4 (fechamento em 10/12/2026, versão final `main` `245b133`).**

**Comprovado pelo QA, com evidência:**

- As seis histórias de produto estão integradas à `main` e publicadas em homologação: GK-19, GK-23, GK-17, GK-49, GK-18 e GK-20. O código de produto publicado é o validado em 08/12 (`ad76e77`), e o CI ficou verde em 18 de 18 execuções da `main` na sprint.
- Validação independente, sempre por quem não implementou:
  - GK-19: 5/5;
  - GK-23: 4/4, mais 1 extra;
  - GK-18: 7/7;
  - GK-20: 5/5, com roteiros próprios do QA: 27/27 verificações na API e 12/12 na tela;
  - GK-17 e GK-49: Wagner (GK-172 e GK-174), porque o QA implementou essas duas.
- **Driver GK-70 atendido na versão integrada:** 4/4 recusas em 05/12 e 6/6 em 08/12, já com o cancelamento, com 0 vazamentos. O protocolo roda no CI a cada push, e o Wagner revisou as evidências.
- Smoke independente da homologação: 25/25. Mensagens das telas novas: 12/12 em português, inclusive com a API fora do ar. 0 chaves em mais de um pedido. Rollback do cancelamento comprovado com falha injetada.
- **Indicadores atingidos:** Q-01, Q-02, Q-03, Q-04, Q-06, Q-07, Q-08, Q-10, Q-11, Q-12, Q-13 e Q-14.

**Registrado por outras fontes:**

- GK-75 (Q-05 e QA-R3-030): 4 de 5 na meta, com média de 224,2 s, conforme a planilha do aplicador e o [PR #95](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/95). Consolidação do Rodrigo na GK-176. A S3 está na GK-189.
- Aceites formais do PO nas oito entregas, em 08/12, nos comentários de cada card.

**Não atingido ou pendente:**

- **Q-09:** 6 de 8 histórias. O Gherkin da GK-18 e o da GK-20 não incorporaram as decisões do PO de 07/12. As decisões estão registradas, mas fora dos critérios da história.
- **Q-15:** 4 de 5. Falta subir no Drive as versões novas da Análise de Riscos e do Plano de Qualidade (xlsx). O envio é manual, porque o conector não edita esses arquivos.
- **GK-189:** prioridade média, no backlog e ainda não reproduzido.
- **RQ-04 e a parte de cadastro do RQ-02:** ficam para a Sprint 5.

**Limitações que a equipe precisa conhecer:**

- A biblioteca, o histórico, o cancelamento e a busca foram validados pelo QA em PostgreSQL local, com o mesmo código da `main`. Na homologação, o QA executou o smoke de 25 verificações, não a matriz inteira.
- Em 09/12 e 11/12, a homologação foi reconferida só com leitura, porque o commit mudou sem mudança de produto. A primeira publicação com código novo da Sprint 5 precisa de um novo smoke, ainda mais com o workflow alterado pela GK-136 (PRs #97 e #98).
- A evidência da GK-75 é a planilha de registro do aplicador. Não há validação independente das sessões.
- Na demonstração, o filtro de plataforma não separa nada, porque a carga de demonstração só tem jogos `PC`. Ele foi testado com dados próprios do QA.
- Com a API fora do ar, a mensagem repete o título e não diz a causa provável. Isso é sugestão para a Sprint 5, não defeito.

**Recomendação do QA:** a Sprint 4 pode ser considerada encerrada do ponto de vista de qualidade, com as oito entregas aceitas e sem bug crítico ou alto. Levar para a Planning da Sprint 5:

1. Atualizar o Gherkin da GK-18 e da GK-20 e marcar a DoR completa antes de começar (Q-09).
2. Reproduzir e tratar a GK-189.
3. Definir os casos do RQ-04 e das rotas de cadastro do admin (RQ-02).
4. Repetir o smoke QA-R3-033 na primeira publicação com código novo.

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
| 09/12/2026 | Review e Retrospectiva da Sprint 4 (7h). Resultados apresentados com 27/32 SP no corte da Review; os 5 SP de gestão fecharam no mesmo dia. `main` em `245b133` (PR #100, só documentos), com CI e homologação verdes | Pedro (QA) |
| 10/12/2026 | Sprint 4 encerrada no Jira às 21h23 (Fortaleza): 14/14 cards e 32/32 SP | Wagner (SM) |
| 11/12/2026 | **Relatório final.** O pré-relatório virou Relatório de QA da Sprint 4. Indicadores fechados: Q-01 a Q-08 e Q-10 a Q-14 atingidos; Q-09 em 6/8; Q-15 em 4/5. Também: GK-189 na seção de bugs, situação de fechamento dos riscos, parecer de QA (seção 7) e versão final `245b133` conferida na homologação | Pedro (QA) |
