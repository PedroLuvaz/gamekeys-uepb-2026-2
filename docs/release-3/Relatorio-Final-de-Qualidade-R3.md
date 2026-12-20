# Relatório Final de Qualidade — Release 3 (cópia do Drive)

## GameKeys \| Gerência de Projeto, UEPB 2026.2 \| QA: Pedro Lucas Vaz de Andrade \| Versão 0.4 (parcial) — 19/12/2026 (noite)

Situação: **preenchimento parcial, atualizado na noite de 19/12/2026.** O modelo foi preparado pelo Wagner em 13/12. A Sprint 5 vai de 15 a 22/12. Este relatório só recebe resultado com evidência: data, commit, ambiente e link. O que ainda não foi executado está marcado como pendente. Resultados, aceites e o parecer final entram no fechamento, em 21 e 22/12. Os resultados da Sprint 4 aparecem só como histórico. O detalhe deles está no [Relatório de QA da Sprint 4](https://docs.google.com/document/d/1F70VIrlUh0ppbFLz5rhlrTt87jBwwUU5yyhOI2yDK5s/edit). O plano e a matriz desta sprint estão no [Plano de Qualidade e Testes da Sprint 5](https://docs.google.com/document/d/1_zLFxqTxFJkimlQasha9gq07ka9gVvY3Zn1Geyss2cY/edit). Card: [GK-196](https://pedrolucas0721.atlassian.net/browse/GK-196) (GK-223 e GK-224).

# 1. Identificação da versão testada

| Campo | Valor |
|---|---|
| Commit integrado | Parcial: a `main` está em `22d798a` desde 18/12, às 17h59 (#101 a #108 mesclados), com [CI](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50387161651) e [homologação](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50387717006) verdes. A versão final será definida em 22/12 |
| Versões testadas na Sprint 5 | Homologação `245b133` (QA-R3-050, GK-189, em 15/12). [PR #106](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/106) `590d9e1` (GK-21 e GK-50): QA-R3-035 a 041 na API em 17/12. [PR #108](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/108) `4cc075c` (GK-199): tela validada em 17/12. [PR #104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104) (GK-22 e GK-51): validação independente do Wagner na `main` `22d798a`, em 18/12. `main` `22d798a`: QA-R3-035 a 041 repetidos e regressão local 437/437 em 19/12. Homologação `22d798a`: conferida só com leitura em 19/12 |
| Ambiente e URLs | Homologação: site [gamekeys-web.vercel.app](https://gamekeys-web.vercel.app) e API [gamekeys-api.vercel.app](https://gamekeys-api.vercel.app) (versão em `/saude/versao`). CI: GitHub Actions (`ci.yml`) |
| Data da execução | Parcial: 15/12/2026 (noite), 17/12/2026 (manhã e noite) e 19/12/2026 (noite), Fortaleza. Validação do lote pelo Wagner em 18/12. Smoke, regressão final e fechamento previstos para 21 e 22/12 |
| Executor | Pedro (QA) |
| Revisor independente | Wagner validou a GK-22 e a GK-51, implementadas pelo Pedro (GK-204 e GK-206, em 18/12). Pedro revisa a medição do driver feita pelo Rodrigo (GK-208) |
| Release | 3 (Sprints 4 e 5) |
| Parecer e aceite do PO | Pendentes |

# 2. Resultado por história

Critérios das histórias da Sprint 5, com validação independente e aceite do PO. A autoverificação do autor aparece à parte e não conta como execução do QA.

| Chave | Casos | Aprovados / executados | Validou | PR e revisão | CI | Homologação | Aceite PO | Situação |
|---|---|---|---|---|---|---|---|---|
| [GK-21](https://pedrolucas0721.atlassian.net/browse/GK-21) Jogos | QA-R3-035 a 038 | API e tela: 4 / 4, repetidos na `main` `22d798a` em 19/12. Faltam os fluxos de administrador na homologação | Pedro (GK-200) | [PR #106](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/106) e [PR #108](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/108) aprovados pelo Pedro e mesclados | Verde na `main` ([run 50387161651](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50387161651)) | `22d798a` publicada; fluxos de administrador a conferir | Pendente | Em andamento |
| [GK-50](https://pedrolucas0721.atlassian.net/browse/GK-50) Rotas admin por perfil | QA-R3-039 a 041 | 3 / 3 na `main` `22d798a`, já com a rota do lote (401 em 36 chamadas, 403 em 6, 18 verificações de administrador). Homologação: 401 sem token | Pedro (GK-202) | [PR #106](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/106) mesclado, aprovado pelo Pedro | Verde na `main` ([run 50387161651](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50387161651)) | 401 conferido em `22d798a`; 403 e administrador ficam para o smoke | Pendente | Em andamento |
| [GK-22](https://pedrolucas0721.atlassian.net/browse/GK-22) Interface do lote | QA-R3-042 e 043 | 2 / 2 na validação independente (Wagner, em 18/12, na `main` `22d798a`). Cypress 5/5 | Wagner (GK-204) | [PR #104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104) aprovado pelo Wagner e mesclado | Verde na `main` ([run 50387161651](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50387161651)) | `22d798a` publicada; tela do lote na homologação depende da conta de administrador | Pendente | Em revisão |
| [GK-51](https://pedrolucas0721.atlassian.net/browse/GK-51) Lote atômico | QA-R3-044 a 047 | 4 / 4 na validação independente (Wagner, em 18/12, na `main` `22d798a`). Regressão focada 19/19 | Wagner (GK-206) | [PR #104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104) aprovado pelo Wagner e mesclado | Verde na `main` ([run 50387161651](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50387161651)) | `22d798a` publicada (sem migração nova); 401 na rota do lote | Pendente | Em revisão |
| [GK-74](https://pedrolucas0721.atlassian.net/browse/GK-74) Driver do lote | QA-R3-048 e 049 | 0 / 0. Medição oficial do Rodrigo (GK-207) aguarda a conta de administrador de teste na homologação | Pedro revisa (GK-208) | PR #104 na `main` desde 18/12 | — | — | Pendente | Em andamento |
| [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189) Pagamento no celular | QA-R3-050 e 051 | 050 executado em 15/12 (problema reproduzido). 051 depende de ajuste | Pedro | Sem PR | — | `245b133` | Pendente | Backlog |
| [GK-194](https://pedrolucas0721.atlassian.net/browse/GK-194) Pipeline e homologação | QA-R3-052 | 0 / 0 (smoke na versão final) | Pedro | — | — | A conferir | Pendente | Em andamento |
| [GK-197](https://pedrolucas0721.atlassian.net/browse/GK-197) Jira–GitHub e Release Notes | QA-R3-053 | 0 / 0 | Pedro | — | — | — | Pendente | Em andamento |

A regressão completa (QA-R3-054) fecha a matriz em 21/12.

# 3. Drivers arquiteturais

Driver [GK-74](https://pedrolucas0721.atlassian.net/browse/GK-74) (DA-CON-I3-02): lote de 500 chaves com uma já cadastrada na linha 250. O esperado é zero gravações, estoque igual, a linha 250 na mensagem e resposta em até 5 s. A medição oficial é do Rodrigo (GK-207), pelo [protocolo do lote atômico](https://docs.google.com/document/d/1B996g5vDRLbsYpT43BOx8P3Rt90QYOFNH1TP_t4kifM/edit), e a revisão das evidências é do Pedro (GK-208). Os resultados abaixo marcados como "autoverificação" vêm dos testes do próprio PR #104. Eles mostram que o cenário roda, mas **não substituem a medição**. Os drivers já aceitos na Sprint 4 seguem como histórico e entram na regressão.

| Caso do driver | Volume | Duplicidade | Resultado | Evidência |
|---|---|---|---|---|
| [GK-74](https://pedrolucas0721.atlassian.net/browse/GK-74) / Controle válido | 500 | Não | Medição oficial pendente. Ensaio local do Rodrigo em `22d798a` (não oficial): 500 gravadas em 0,069 s. Autoverificação: 500 gravadas em menos de 5 s | `test_chaves_em_lote_banco.py` no [CI do PR #104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/49701780195) |
| [GK-74](https://pedrolucas0721.atlassian.net/browse/GK-74) / Chave existente | 500 | Linha 250 | Medição oficial pendente. Ensaio local do Rodrigo em `22d798a` (não oficial): recusa na linha 250 em 0,031 s, 0 inserções. Autoverificação: 409, 0 inserções, linha 250 na mensagem, menos de 5 s | `test_chaves_em_lote_banco.py` no [CI do PR #104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/49701780195) |
| [GK-74](https://pedrolucas0721.atlassian.net/browse/GK-74) / Duplicidade interna | Lote de teste | No próprio lote | Validado pelo Wagner em 18/12 (QA-R3-044 e 045): 409, linha indicada, texto preservado, estoque e contagens iguais | [GK-206](https://pedrolucas0721.atlassian.net/browse/GK-206) |
| [GK-74](https://pedrolucas0721.atlassian.net/browse/GK-74) / Falha antes do commit | Lote de teste | Não se aplica | Validado pelo Wagner em 18/12 (QA-R3-046): falha controlada na segunda inserção, 503 e nada gravado; o reenvio grava tudo | [GK-206](https://pedrolucas0721.atlassian.net/browse/GK-206) |
| [GK-73](https://pedrolucas0721.atlassian.net/browse/GK-73) / Preço congelado no pedido | Histórico | Não se aplica | Concluído no Jira. Regressão: depois de editar um jogo, os pedidos antigos mantêm o preço da compra (QA-R3-037) | A registrar na regressão |
| [GK-70](https://pedrolucas0721.atlassian.net/browse/GK-70) / Acesso cruzado | Histórico S4 | Não se aplica | Aceito em 08/12: 6/6 recusas 404 e 0 vazamentos. O protocolo roda no CI a cada push | [Relatório de QA da Sprint 4](https://docs.google.com/document/d/1F70VIrlUh0ppbFLz5rhlrTt87jBwwUU5yyhOI2yDK5s/edit) |
| [GK-75](https://pedrolucas0721.atlassian.net/browse/GK-75) / Usabilidade | Histórico S4 | Não se aplica | Aceito em 08/12: 4 de 5 sem ajuda em até 300 s, média 224,2 s, conforme a planilha do aplicador ([GK-175](https://pedrolucas0721.atlassian.net/browse/GK-175)). A [GK-52](https://pedrolucas0721.atlassian.net/browse/GK-52) segue no Backlog; o fechamento dela com base na GK-75 é decisão do PO | [Planilha do aplicador](https://docs.google.com/spreadsheets/d/1ZHFqitLCXtjkV2IGQPM3QdWpAq-RBD5tiEBKEGYqMTw/edit) |
| Revisão independente | — | — | GK-206 concluída pelo Wagner em 18/12. Pendente: GK-208 (Pedro confere protocolo, commit, ambiente, tempos e contagens da medição oficial) | — |

| Verificação complementar | Referência | Condição | Resultado | Validou | Evidência | Pendência |
|---|---|---|---|---|---|---|
| Permissões nas novas rotas | [GK-50](https://pedrolucas0721.atlassian.net/browse/GK-50) | 401/403/admin | Aprovada em 17/12 no PR #106, na integração com o PR #104 e na `main` `fa040e3`: 401 em 36 chamadas sem token válido, 403 para cliente nas 6 rotas, sucesso do administrador e perda de acesso ao rebaixar. Homologação: 401 sem token | Pedro (GK-202) | [Registro de QA 17/12](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/docs/GK-195-qa-sprint-5/docs/release-3/sprint-5/testes/REGISTRO-QA-2026-12-17.md) | 403 e administrador na homologação (smoke) |
| Interface do lote | [GK-22](https://pedrolucas0721.atlassian.net/browse/GK-22) | Válido e erro integral | Aprovada pelo Wagner em 18/12 (QA-R3-042 e 043): 201, estoque de 0 para 3 sem recarregar, envio bloqueado sem jogo ou sem chaves; Cypress 5/5 | Wagner (GK-204) | [GK-204](https://pedrolucas0721.atlassian.net/browse/GK-204) e [Registro de QA 19/12](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/docs/GK-195-qa-sprint-5-19-12/docs/release-3/sprint-5/testes/REGISTRO-QA-2026-12-19.md) | Tela na homologação (smoke) |
| Atomicidade e rollback | [GK-51](https://pedrolucas0721.atlassian.net/browse/GK-51) | Duplicidade e falha | Aprovada pelo Wagner em 18/12 (QA-R3-044 a 047): recusa integral, 503 com rollback e dois lotes ao mesmo tempo (um 201 e um 409, chave comum gravada uma vez) | Wagner (GK-206) | [GK-206](https://pedrolucas0721.atlassian.net/browse/GK-206) e [Registro de QA 19/12](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/docs/GK-195-qa-sprint-5-19-12/docs/release-3/sprint-5/testes/REGISTRO-QA-2026-12-19.md) | Medição oficial da GK-74 |
| Triagem mobile | [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189) | Celular (emulação no Chromium) | Reproduzido em 15/12: "Confirmar pagamento" fica abaixo da dobra em 360 × 800 e 390 × 664, e o botão tem 41 px de altura. Não é falha técnica | Pedro | [Registro de QA 15/12](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/docs/GK-195-qa-sprint-5/docs/release-3/sprint-5/testes/REGISTRO-QA-2026-12-15.md) | Ajuste do responsável e reteste (051) |
| Homologação | [GK-194](https://pedrolucas0721.atlassian.net/browse/GK-194) | Mesmo commit API/site | Em 19/12, API e site em `22d798a`, banco ok e 401 nas rotas de administração (só leitura). A homologação não expõe `/openapi.json`; o roteiro do smoke foi ajustado no [PR #110](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/110) | Pedro | [Registro de QA 19/12](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/docs/GK-195-qa-sprint-5-19-12/docs/release-3/sprint-5/testes/REGISTRO-QA-2026-12-19.md) | Smoke (052) com a conta de administrador |
| Jira/GitHub e Release Notes | [GK-197](https://pedrolucas0721.atlassian.net/browse/GK-197) | Branch, commit, PR e versão | A executar | Pedro | — | QA-R3-053 |

# 4. Indicadores do recorte da Sprint 5 (a consolidar)

A situação parcial é de 19/12. O resultado final entra no fechamento de 22/12.

| ID | Meta | Resultado a registrar | Evidência |
|---|---|---|---|
| Q-01 | 100% | A consolidar | Testes de senha no CI da `main` |
| Q-02 | 100% das rotas | Parcial: as 5 rotas de jogos e a do lote estão na `main` e no inventário GK-49. Matriz 401/403/administrador aprovada na `main` `22d798a` em 19/12 | [Registro de QA 19/12](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/docs/GK-195-qa-sprint-5-19-12/docs/release-3/sprint-5/testes/REGISTRO-QA-2026-12-19.md) |
| Q-03 | 0 duplicações | A consolidar (100×20 no CI e SQL depois dos lotes) | — |
| Q-04 | 100% dos fluxos | Parcial: rollback do lote validado pelo Wagner (QA-R3-046 e 047); erros de jogos aprovados em 17/12. Falta consolidar no fechamento | [GK-206](https://pedrolucas0721.atlassian.net/browse/GK-206) |
| Q-05 | ≥ 4/5 em ≤ 5 min | Não é remedida na Sprint 5. Referência da Sprint 4: 4/5, conforme a planilha do aplicador | [Relatório de QA da Sprint 4](https://docs.google.com/document/d/1F70VIrlUh0ppbFLz5rhlrTt87jBwwUU5yyhOI2yDK5s/edit) |
| Q-06 | 100% | Parcial: tela de jogos com 9 de 9 mensagens em português (ressalvas O-1 e O-4, de baixa severidade). Tela do lote validada pelo Wagner (GK-204) | [Registro de QA 17/12](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/docs/GK-195-qa-sprint-5/docs/release-3/sprint-5/testes/REGISTRO-QA-2026-12-17.md) e [GK-204](https://pedrolucas0721.atlassian.net/browse/GK-204) |
| Q-07 | 0 no fechamento | Parcial: 0 críticos ou altos. A GK-189 tem prioridade média. As observações O-1 (PR #106) e O-4 (PR #108) são de baixa severidade | [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189) |
| Q-08 | 100% | Parcial: 14 de 20 casos executados. 035 a 041 pelo QA na `main`; 042 a 047 pelo validador independente (Wagner); 050 executado | [Registro de QA 19/12](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/docs/GK-195-qa-sprint-5-19-12/docs/release-3/sprint-5/testes/REGISTRO-QA-2026-12-19.md) |
| Q-09 | 100% | A consolidar | — |
| Q-10 | ≤ 20% | A consolidar (medição do SM) | — |
| Q-11 | 100% dos PRs | Parcial: 8 de 8 (#101 a #108 mesclados com aprovação de outro integrante) | [Registro de QA 19/12](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/docs/GK-195-qa-sprint-5-19-12/docs/release-3/sprint-5/testes/REGISTRO-QA-2026-12-19.md) |
| Q-12 | ≥ 90% | Parcial: 7 de 7 (CI da `main` verde em `fa040e3`, `8a0f516`, `2cbcf64`, `a0e8a38`, `b058566`, `49162c4` e `22d798a`) | [run 50387161651](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50387161651) |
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
| RQ-02 | Token vencido aceito ou cliente em função de administrador | Aberto (12, Mitigar) | As rotas de jogos (PR #106) e a do lote (PR #104) usam `administrador_atual` e estão no inventário GK-49. Matriz 401/403/sucesso aprovada em 17/12 (QA-R3-039 a 041) | A registrar | [PR #104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104) |
| RQ-04 | Lote de chaves gravado pela metade ou com chave repetida | Aberto (9, Mitigar) | Transação única e recusa integral na `main` desde 18/12. Validação do Wagner aprovada (QA-R3-044 a 047). Medição oficial da GK-74 pendente | A registrar | [GK-206](https://pedrolucas0721.atlassian.net/browse/GK-206) e [protocolo GK-74](https://docs.google.com/document/d/1B996g5vDRLbsYpT43BOx8P3Rt90QYOFNH1TP_t4kifM/edit) |
| RQ-05 | Cliente não conclui a compra (pagamento no celular) | Aberto (9, Mitigar). Na Sprint 4: 4/5 na meta | GK-189 reproduzida em 15/12: o botão fica abaixo da dobra em telas de altura menor | A registrar | [Registro de QA 15/12](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/docs/GK-195-qa-sprint-5/docs/release-3/sprint-5/testes/REGISTRO-QA-2026-12-15.md) |
| RQ-06 | Desativar jogo apagar ou esconder pedidos e chaves já vendidos | Proposta do QA (16, Evitar), aguardando aprovação da equipe | QA-R3-038 aprovado na API em 17/12: desativação lógica, com pedidos, histórico e biblioteca preservados | A registrar | [Registro de QA 17/12](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/docs/GK-195-qa-sprint-5/docs/release-3/sprint-5/testes/REGISTRO-QA-2026-12-17.md) |
| RQ-07 | Rota administrativa nova esquecida fora do inventário de titularidade | Proposta do QA (12, Mitigar), aguardando aprovação da equipe | Todas as rotas novas (PR #106 e PR #104) estão no inventário GK-49, e o teste falha se faltar alguma | A registrar | QA-R3-039 a 041 e 054 |

# 7. Parecer de QA

**Parecer final: pendente.** Ele só será registrado depois de verificar os resultados e os critérios da DoD que se aplicam.

Situação parcial em 19/12/2026:

- GK-22 e GK-51: PR #104 mesclado em 18/12 e validado pelo Wagner na `main` (6 de 6, GK-204 e GK-206). O QA não valida a própria entrega.
- GK-21 e GK-50: QA-R3-035 a 041 aprovados na `main` `22d798a` (7 de 7), com regressão local 437/437. Faltam os fluxos de administrador na homologação.
- GK-74 aguarda a conta de administrador de teste na homologação para a medição oficial do Rodrigo (GK-207) e a revisão do QA (GK-208).
- GK-189 foi reproduzida: o botão de pagamento fica abaixo da dobra em telas de altura menor. Cabe ao responsável ajustar, e o QA retesta.
- Smoke da homologação, rastreabilidade Jira–GitHub e regressão completa ficam para 21/12.

# 8. Histórico

| Data | Registro | Responsável |
|---|---|---|
| 13/12/2026 | Modelo do relatório preparado | Wagner |
| 15/12/2026 (noite) | Preenchimento parcial: versão testada, situação por história, drivers com a autoverificação do PR #104 separada da medição oficial, reprodução da GK-189 (QA-R3-050), indicadores e riscos parciais. Nada foi marcado como aceito | Pedro (QA) |
| 17/12/2026 (manhã) | GK-21 e GK-50 (PR #106): QA-R3-035 a 041 aprovados na API, isolado e integrado ao PR #104. Atualizados a situação por história, as permissões, Q-02, Q-07, Q-08 e os riscos RQ-02, RQ-06 e RQ-07 | Pedro (QA) |
| 17/12/2026 (noite) | PR #106 na `main` (`fa040e3`), com CI e homologação verdes. Casos QA-R3-035 a 041 repetidos na `main` (7/7). Tela da GK-199 (PR #108) validada: 21/21, mais a Q-06 com 9/9 mensagens. Observação O-4. Q-11 e Q-12 em 1/1 | Pedro (QA) |
| 17/12/2026 (22h20) | PR #108 na `main` (`8a0f516`), com a mesma árvore validada. Pré-regressão local: 423/423 e build ok. Homologação `8a0f516` conferida só com leitura. Q-11 e Q-12 em 2/2 | Pedro (QA) |
| 19/12/2026 (noite) | Merges de 18/12 (#101, #103, #104, #105 e #107): `main` e homologação em `22d798a`. Validação do lote pelo Wagner (042 a 047). Regressão local 437/437. Homologação conferida só com leitura. Q-08 em 14/20, Q-11 em 8/8 e Q-12 em 7/7. Atualizados a situação por história, os drivers, Q-02, Q-04, Q-06 e RQ-04 | Pedro (QA) |
| 22/12/2026 | Fechamento: resultados finais, parecer de QA e aceite do PO | A registrar |
