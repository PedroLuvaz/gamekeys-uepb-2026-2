# Relatório Final de Qualidade — Release 3 (cópia do Drive)

## GameKeys \| Gerência de Projeto, UEPB 2026.2 \| QA: Pedro Lucas Vaz de Andrade \| Versão 0.1 (parcial) — 15/12/2026

Situação: **preenchimento parcial em 15/12/2026, primeiro dia da Sprint 5.** O modelo foi preparado pelo Wagner em 13/12. A Sprint 5 vai de 15 a 22/12. Este relatório só recebe resultado com evidência: data, commit, ambiente e link. O que ainda não foi executado está marcado como pendente. Resultados, aceites e o parecer final entram no fechamento, em 21 e 22/12. Os resultados da Sprint 4 aparecem só como histórico. O detalhe deles está no [Relatório de QA da Sprint 4](https://docs.google.com/document/d/1F70VIrlUh0ppbFLz5rhlrTt87jBwwUU5yyhOI2yDK5s/edit). O plano e a matriz desta sprint estão no [Plano de Qualidade e Testes da Sprint 5](https://docs.google.com/document/d/1_zLFxqTxFJkimlQasha9gq07ka9gVvY3Zn1Geyss2cY/edit). Card: [GK-196](https://pedrolucas0721.atlassian.net/browse/GK-196) (GK-223 e GK-224).

# 1. Identificação da versão testada

| Campo | Valor |
|---|---|
| Commit integrado | A definir no fechamento (22/12). A `main` está em `245b133` desde 09/12. Nenhum PR da Sprint 5 foi mesclado até 15/12 |
| Versões testadas na Sprint 5 | Homologação `245b133` (QA-R3-050, GK-189, em 15/12). [PR #104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104) `53f102b` (GK-22 e GK-51): só autoverificação do autor e CI. A validação independente é do Wagner |
| Ambiente e URLs | Homologação: site [gamekeys-web.vercel.app](https://gamekeys-web.vercel.app) e API [gamekeys-api.vercel.app](https://gamekeys-api.vercel.app) (versão em `/saude/versao`). CI: GitHub Actions (`ci.yml`) |
| Data da execução | Parcial: 15/12/2026 (noite, Fortaleza). Regressão, smoke e fechamento previstos para 21 e 22/12 |
| Executor | Pedro (QA) |
| Revisor independente | Wagner: valida a GK-22 e a GK-51, implementadas pelo Pedro (GK-204 e GK-206). Pedro revisa a medição do driver feita pelo Rodrigo (GK-208) |
| Release | 3 (Sprints 4 e 5) |
| Parecer e aceite do PO | Pendentes |

# 2. Resultado por história

Critérios das histórias da Sprint 5, com validação independente e aceite do PO. A autoverificação do autor aparece à parte e não conta como execução do QA.

| Chave | Casos | Aprovados / executados | Validou | PR e revisão | CI | Homologação | Aceite PO | Situação |
|---|---|---|---|---|---|---|---|---|
| [GK-21](https://pedrolucas0721.atlassian.net/browse/GK-21) Jogos | QA-R3-035 a 038 | 0 / 0 (aguarda PR) | Pedro (GK-200) | Sem PR até 15/12 | — | — | Pendente | Backlog |
| [GK-50](https://pedrolucas0721.atlassian.net/browse/GK-50) Rotas admin por perfil | QA-R3-039 a 041 | 0 / 0 (aguarda PR) | Pedro (GK-202) | Sem PR até 15/12 | — | — | Pendente | Backlog |
| [GK-22](https://pedrolucas0721.atlassian.net/browse/GK-22) Interface do lote | QA-R3-042 e 043 | 0 / 0 na validação independente. Autoverificação: Cypress 5/5 e verificação no navegador 11/11 | Wagner (GK-204) | [PR #104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104), revisão pedida ao Wagner | Verde ([run 49701780195](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/49701780195)) | Após o merge | Pendente | Em revisão |
| [GK-51](https://pedrolucas0721.atlassian.net/browse/GK-51) Lote atômico | QA-R3-044 a 047 | 0 / 0 na validação independente. Autoverificação: 17 testes novos, 428/428 no backend | Wagner (GK-206) | [PR #104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104), revisão pedida ao Wagner | Verde ([run 49701780195](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/49701780195)) | Após o merge (sem migração nova) | Pendente | Em revisão |
| [GK-74](https://pedrolucas0721.atlassian.net/browse/GK-74) Driver do lote | QA-R3-048 e 049 | 0 / 0 (medição do Rodrigo, GK-207) | Pedro revisa (GK-208) | Depende do PR #104 na `main` | — | — | Pendente | Em andamento |
| [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189) Pagamento no celular | QA-R3-050 e 051 | 050 executado em 15/12 (problema reproduzido). 051 depende de ajuste | Pedro | Sem PR | — | `245b133` | Pendente | Backlog |
| [GK-194](https://pedrolucas0721.atlassian.net/browse/GK-194) Pipeline e homologação | QA-R3-052 | 0 / 0 (smoke na versão final) | Pedro | — | — | A conferir | Pendente | Em andamento |
| [GK-197](https://pedrolucas0721.atlassian.net/browse/GK-197) Jira–GitHub e Release Notes | QA-R3-053 | 0 / 0 | Pedro | — | — | — | Pendente | Em andamento |

A regressão completa (QA-R3-054) fecha a matriz em 21/12.

# 3. Drivers arquiteturais

Driver [GK-74](https://pedrolucas0721.atlassian.net/browse/GK-74) (DA-CON-I3-02): lote de 500 chaves com uma já cadastrada na linha 250. O esperado é zero gravações, estoque igual, a linha 250 na mensagem e resposta em até 5 s. A medição oficial é do Rodrigo (GK-207), pelo [protocolo do lote atômico](https://docs.google.com/document/d/1B996g5vDRLbsYpT43BOx8P3Rt90QYOFNH1TP_t4kifM/edit), e a revisão das evidências é do Pedro (GK-208). Os resultados abaixo marcados como "autoverificação" vêm dos testes do próprio PR #104. Eles mostram que o cenário roda, mas **não substituem a medição**. Os drivers já aceitos na Sprint 4 seguem como histórico e entram na regressão.

| Caso do driver | Volume | Duplicidade | Resultado | Evidência |
|---|---|---|---|---|
| [GK-74](https://pedrolucas0721.atlassian.net/browse/GK-74) / Controle válido | 500 | Não | Medição oficial pendente. Autoverificação: 500 gravadas em menos de 5 s | `test_chaves_em_lote_banco.py` no [CI do PR #104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/49701780195) |
| [GK-74](https://pedrolucas0721.atlassian.net/browse/GK-74) / Chave existente | 500 | Linha 250 | Medição oficial pendente. Autoverificação: 409, 0 inserções, linha 250 na mensagem, menos de 5 s | `test_chaves_em_lote_banco.py` no [CI do PR #104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/49701780195) |
| [GK-74](https://pedrolucas0721.atlassian.net/browse/GK-74) / Duplicidade interna | Lote de teste | No próprio lote | Autoverificação: 409, 0 inserções, estoque igual, linha repetida apontada. Validação: Wagner (GK-206) | `test_chaves_em_lote_banco.py` |
| [GK-74](https://pedrolucas0721.atlassian.net/browse/GK-74) / Falha antes do commit | Lote de teste | Não se aplica | Autoverificação: 503 em português e rollback integral (falha injetada por gatilho temporário). Validação: Wagner (GK-206) | `test_chaves_em_lote_banco.py` |
| [GK-73](https://pedrolucas0721.atlassian.net/browse/GK-73) / Preço congelado no pedido | Histórico | Não se aplica | Concluído no Jira. Regressão: depois de editar um jogo, os pedidos antigos mantêm o preço da compra (QA-R3-037) | A registrar na regressão |
| [GK-70](https://pedrolucas0721.atlassian.net/browse/GK-70) / Acesso cruzado | Histórico S4 | Não se aplica | Aceito em 08/12: 6/6 recusas 404 e 0 vazamentos. O protocolo roda no CI a cada push | [Relatório de QA da Sprint 4](https://docs.google.com/document/d/1F70VIrlUh0ppbFLz5rhlrTt87jBwwUU5yyhOI2yDK5s/edit) |
| [GK-75](https://pedrolucas0721.atlassian.net/browse/GK-75) / Usabilidade | Histórico S4 | Não se aplica | Aceito em 08/12: 4 de 5 sem ajuda em até 300 s, média 224,2 s, conforme a planilha do aplicador ([GK-175](https://pedrolucas0721.atlassian.net/browse/GK-175)). A [GK-52](https://pedrolucas0721.atlassian.net/browse/GK-52) segue no Backlog; o fechamento dela com base na GK-75 é decisão do PO | [Planilha do aplicador](https://docs.google.com/spreadsheets/d/1ZHFqitLCXtjkV2IGQPM3QdWpAq-RBD5tiEBKEGYqMTw/edit) |
| Revisão independente | — | — | Pendente: GK-208 (Pedro confere protocolo, commit, ambiente, tempos e contagens da medição) e GK-206 (Wagner) | — |

| Verificação complementar | Referência | Condição | Resultado | Validou | Evidência | Pendência |
|---|---|---|---|---|---|---|
| Permissões nas novas rotas | [GK-50](https://pedrolucas0721.atlassian.net/browse/GK-50) | 401/403/admin | Parcial: a rota do lote está no inventário GK-49 (cliente 403, sem token 401), por autoverificação do PR #104. As rotas de jogos aguardam PR | Pedro (GK-202) | [PR #104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104) | Matriz completa (039 a 041) |
| Interface do lote | [GK-22](https://pedrolucas0721.atlassian.net/browse/GK-22) | Válido e erro integral | Autoverificação: Cypress 5/5 e navegador 11/11, inclusive em 320 px e com cliente negado | Wagner (GK-204) | [PR #104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104) | Validação independente |
| Atomicidade e rollback | [GK-51](https://pedrolucas0721.atlassian.net/browse/GK-51) | Duplicidade e falha | Autoverificação: 17 testes novos, inclusive falha injetada e dois lotes ao mesmo tempo (um 201 e um 409) | Wagner (GK-206) | [PR #104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104) | Validação independente |
| Triagem mobile | [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189) | Celular (emulação no Chromium) | Reproduzido em 15/12: "Confirmar pagamento" fica abaixo da dobra em 360 × 800 e 390 × 664, e o botão tem 41 px de altura. Não é falha técnica | Pedro | [Registro de QA 15/12](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/docs/GK-195-qa-sprint-5/docs/release-3/sprint-5/testes/REGISTRO-QA-2026-12-15.md) | Ajuste do responsável e reteste (051) |
| Homologação | [GK-194](https://pedrolucas0721.atlassian.net/browse/GK-194) | Mesmo commit API/site | A executar na versão final. Em 15/12, `/saude/versao` = `245b133` | Pedro | — | Smoke (052) |
| Jira/GitHub e Release Notes | [GK-197](https://pedrolucas0721.atlassian.net/browse/GK-197) | Branch, commit, PR e versão | A executar | Pedro | — | QA-R3-053 |

# 4. Indicadores do recorte da Sprint 5 (a consolidar)

A situação parcial é de 15/12. O resultado final entra no fechamento de 22/12.

| ID | Meta | Resultado a registrar | Evidência |
|---|---|---|---|
| Q-01 | 100% | A consolidar | Testes de senha no CI da `main` |
| Q-02 | 100% das rotas | Parcial: a rota do lote está no inventário GK-49 (PR #104, ainda fora da `main`); faltam as rotas de jogos | [PR #104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104) |
| Q-03 | 0 duplicações | A consolidar (100×20 no CI e SQL depois dos lotes) | — |
| Q-04 | 100% dos fluxos | A consolidar (rollback do lote e erros de jogos) | — |
| Q-05 | ≥ 4/5 em ≤ 5 min | Não é remedida na Sprint 5. Referência da Sprint 4: 4/5, conforme a planilha do aplicador | [Relatório de QA da Sprint 4](https://docs.google.com/document/d/1F70VIrlUh0ppbFLz5rhlrTt87jBwwUU5yyhOI2yDK5s/edit) |
| Q-06 | 100% | A consolidar (telas do lote e de jogos) | — |
| Q-07 | 0 no fechamento | Parcial: 0 críticos ou altos. A GK-189 tem prioridade média | [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189) |
| Q-08 | 100% | Parcial: 1 de 20 casos executados pelo QA (QA-R3-050) | [Registro de QA 15/12](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/docs/GK-195-qa-sprint-5/docs/release-3/sprint-5/testes/REGISTRO-QA-2026-12-15.md) |
| Q-09 | 100% | A consolidar | — |
| Q-10 | ≤ 20% | A consolidar (medição do SM) | — |
| Q-11 | 100% dos PRs | Parcial: nenhum PR da Sprint 5 mesclado até 15/12 | — |
| Q-12 | ≥ 90% | Parcial: nenhuma execução do CI na `main` na Sprint 5 até 15/12 | — |
| Q-13 | ≤ 20% desvio | A consolidar (medição do SM) | — |
| Q-14 | 0 | A consolidar | — |
| Q-15 | 100% checklist | A consolidar. Contrato da rota do lote em `docs/tecnico/api/` no PR #104 | — |

# 5. Bugs da sprint

| Chave | Título | Severidade | US | Status | Reteste |
|---|---|---|---|---|---|
| [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189) | Investigar baixa visibilidade da confirmação do pagamento no mobile (usabilidade GK-75) | Prioridade média. Problema de usabilidade, não falha técnica (o pagamento funciona) | GK-75 (fluxo de compra; tela do pedido da GK-16) | Backlog (Rodrigo). Reproduzido pelo QA em 15/12 | QA-R3-051, depois do ajuste |

# 6. Riscos (situação no fechamento)

| ID | Risco | Situação no início | Situação durante a Sprint 5 | Situação no fechamento | Evidência |
|---|---|---|---|---|---|
| RQ-02 | Token vencido aceito ou cliente em função de administrador | Aberto (12, Mitigar) | A rota do lote usa `administrador_atual` e está no inventário GK-49 (PR #104). As rotas de jogos aguardam PR | A registrar | [PR #104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104) |
| RQ-04 | Lote de chaves gravado pela metade ou com chave repetida | Aberto (9, Mitigar) | Transação única e recusa integral implementadas, com CI verde no PR #104. Validação do Wagner e medição da GK-74 pendentes | A registrar | [PR #104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104) e [protocolo GK-74](https://docs.google.com/document/d/1B996g5vDRLbsYpT43BOx8P3Rt90QYOFNH1TP_t4kifM/edit) |
| RQ-05 | Cliente não conclui a compra (pagamento no celular) | Aberto (9, Mitigar). Na Sprint 4: 4/5 na meta | GK-189 reproduzida em 15/12: o botão fica abaixo da dobra em telas de altura menor | A registrar | [Registro de QA 15/12](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/docs/GK-195-qa-sprint-5/docs/release-3/sprint-5/testes/REGISTRO-QA-2026-12-15.md) |
| RQ-06 | Desativar jogo apagar ou esconder pedidos e chaves já vendidos | Proposta do QA (16, Evitar), aguardando aprovação da equipe | GK-21 sem PR até 15/12 | A registrar | QA-R3-038 |
| RQ-07 | Rota administrativa nova esquecida fora do inventário de titularidade | Proposta do QA (12, Mitigar), aguardando aprovação da equipe | A rota do lote entrou no inventário GK-49 (PR #104) | A registrar | QA-R3-039 a 041 e 054 |

# 7. Parecer de QA

**Parecer final: pendente.** Ele só será registrado depois de verificar os resultados e os critérios da DoD que se aplicam.

Situação parcial em 15/12/2026:

- GK-22 e GK-51 estão implementadas no PR #104, com CI verde. Falta a validação independente do Wagner (GK-204 e GK-206). O QA não valida a própria entrega.
- GK-21 e GK-50 ainda não têm PR.
- GK-74 aguarda o PR #104 na `main` para a medição do Rodrigo (GK-207) e a revisão do QA (GK-208).
- GK-189 foi reproduzida: o botão de pagamento fica abaixo da dobra em telas de altura menor. Cabe ao responsável ajustar, e o QA retesta.
- Smoke da homologação, rastreabilidade Jira–GitHub e regressão completa ficam para 21/12.

# 8. Histórico

| Data | Registro | Responsável |
|---|---|---|
| 13/12/2026 | Modelo do relatório preparado | Wagner |
| 15/12/2026 (noite) | Preenchimento parcial: versão testada, situação por história, drivers com a autoverificação do PR #104 separada da medição oficial, reprodução da GK-189 (QA-R3-050), indicadores e riscos parciais. Nada foi marcado como aceito | Pedro (QA) |
| 22/12/2026 | Fechamento: resultados finais, parecer de QA e aceite do PO | A registrar |
