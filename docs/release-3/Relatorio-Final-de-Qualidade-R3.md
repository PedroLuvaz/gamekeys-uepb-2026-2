<!-- Cópia legível do relatório nativo consolidado em 21/12/2026. -->

[Documento no Drive](https://docs.google.com/document/d/1AijEOQyVUvwiC8FRqtbWKpK47e4KmJFb8jdroDj5x-4/edit)

# **Relatório Final de Qualidade \- Release 3**

## *Projeto GameKeys, Gerência de Projeto, UEPB 2026.2*

Versão 1.0 — consolidação de 21/12/2026. Parecer do QA emitido por Pedro em 20/12 e atualizado em 21/12 após o reteste da GK-189. Rodrigo aceitou o relatório e a DoD da Release 3 em 21/12. Wagner consolidou os aceites, as evidências já publicadas e as métricas verificadas após a Review de 21/12. Release v0.3.0 publicada. A Sprint 5 permanece ativa até o encerramento administrativo em 22/12. Os recortes históricos da Sprint 4 e as validações independentes foram preservados. Card GK-196 (GK-223 e GK-224).

# **1\. Identificação da versão testada**

| Campo | Valor |
| :---- | :---- |
| Commit integrado | Versão funcional validada: 2b18bc8 (21/12; CI e homologação verdes). Desde 22d798a, a alteração de produto foi a GK-189. [Release v0.3.0](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/releases/tag/v0.3.0) publicada no commit 7b5c490. Cópias de gestão integradas pelo [PR \#123](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/123) (d213c0b). |
| Versões testadas na Sprint 5 | Homologação 245b133 (QA-R3-050, 15/12). [PR \#106](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/106), [PR \#108](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/108) e [PR \#104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104) na main 22d798a (17 a 19/12). Homologação 53e3fc9: medição da GK-74 e smoke 24/24 (20/12). main a9d397f: regressão final 437/437 (20/12). e7e8f50 local e homologação 2b18bc8: QA-R3-051 (21/12) |
| Ambiente e URLs | Homologação: site [gamekeys-web.vercel.app](https://gamekeys-web.vercel.app) e API [gamekeys-api.vercel.app](https://gamekeys-api.vercel.app) (versão em /saude/versao). CI: GitHub Actions (ci.yml) |
| Data da execução | 15, 17, 19, 20 e 21/12/2026, Fortaleza. Validação do lote pelo Wagner em 18/12. Medição da GK-74 e smoke pelo Rodrigo em 20/12 |
| Executor | Pedro (QA) |
| Revisor independente | Wagner validou a GK-22 e a GK-51, implementadas pelo Pedro (GK-204 e GK-206, em 18/12). Pedro revisa a medição do driver feita pelo Rodrigo (GK-208) |
| Release | 3 (Sprints 4 e 5\) |
| Parecer e aceite do PO | Parecer do QA: aprovado com ressalvas (20/12 e atualização de 21/12). Aceite do PO registrado em 21/12 na [GK-196](https://pedrolucas0721.atlassian.net/browse/GK-196) e na ata da Review. Matriz 20/20, smoke 24/24, regressão 437/437. GK-189 retestada e aceita. |

# **2\. Resultado por história**

Critérios das histórias da Sprint 5, com validação independente e aceite do PO. A autoverificação do autor aparece à parte e não conta como execução do QA.

| Chave | Casos | Aprovados / executados | Validou | PR e revisão | CI | Homologação | Aceite PO | Situação |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| [GK-21](https://pedrolucas0721.atlassian.net/browse/GK-21) Jogos | QA-R3-035 a 038 | 4 / 4 na main e na regressão de a9d397f. Fluxo de administrador na homologação pelo smoke (24/24) | Pedro (GK-200) | [PR \#106](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/106) e [PR \#108](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/108) aprovados pelo Pedro e mesclados | Verde ([run 50684199266](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50684199266)) | OK: smoke 24/24 em 53e3fc9 | [Aceito em 21/12](https://pedrolucas0721.atlassian.net/browse/GK-21) | Concluído |
| [GK-50](https://pedrolucas0721.atlassian.net/browse/GK-50) Rotas admin por perfil | QA-R3-039 a 041 | 3 / 3 na main (401 em 36 chamadas, 403 em 6, 18 verificações de administrador). Homologação: 401, 403 e administrador no smoke | Pedro (GK-202) | [PR \#106](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/106) mesclado, aprovado pelo Pedro | Verde ([run 50684199266](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50684199266)) | OK | [Aceito em 21/12](https://pedrolucas0721.atlassian.net/browse/GK-50) | Concluído |
| [GK-22](https://pedrolucas0721.atlassian.net/browse/GK-22) Interface do lote | QA-R3-042 e 043 | 2 / 2 na validação independente (Wagner, 18/12). Cypress 5/5 | Wagner (GK-204) | [PR \#104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104) aprovado pelo Wagner e mesclado | Verde ([run 50684199266](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50684199266)) | OK: lote no smoke e na medição da GK-74 | [Aceito em 21/12](https://pedrolucas0721.atlassian.net/browse/GK-22) | Concluído |
| [GK-51](https://pedrolucas0721.atlassian.net/browse/GK-51) Lote atômico | QA-R3-044 a 047 | 4 / 4 na validação independente (Wagner, 18/12). Regressão focada 19/19 | Wagner (GK-206) | [PR \#104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104) aprovado pelo Wagner e mesclado | Verde ([run 50684199266](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50684199266)) | OK: casos A e B da GK-74 em 53e3fc9 | [Aceito em 21/12](https://pedrolucas0721.atlassian.net/browse/GK-51) | Concluído |
| [GK-74](https://pedrolucas0721.atlassian.net/browse/GK-74) Driver do lote | QA-R3-048 e 049 | 2 / 2: medição do Rodrigo (GK-207) na homologação 53e3fc9, revisada pelo Pedro (GK-208) | Pedro revisou (GK-208, concluída) | — | — | 53e3fc9 | [Aceito em 21/12](https://pedrolucas0721.atlassian.net/browse/GK-74) | Concluído |
| [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189) Pagamento no celular | QA-R3-050 e 051 | 2 / 2: 050 reproduziu o problema (15/12); 051 reprovado em e7e8f50 sem ajuste e aprovado na homologação 2b18bc8 (botão visível sem rolar, 48 px) | Pedro | [PR \#115](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/115), aprovado pelo Rodrigo (reaplica o \#114 dele) | Verde ([run 50850647433](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50850647433)) | OK: 2b18bc8 | [Aceito em 21/12](https://pedrolucas0721.atlassian.net/browse/GK-189) | Concluído |
| [GK-194](https://pedrolucas0721.atlassian.net/browse/GK-194) Pipeline e homologação | QA-R3-052 | 1 / 1: smoke 24/24 em 53e3fc9 (executado pelo Rodrigo com o roteiro do QA) | Pedro (roteiro e conferência) | [PR \#110](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/110) | Verde | a9d397f publicada | [Aceito em 21/12](https://pedrolucas0721.atlassian.net/browse/GK-194) | Concluído |
| [GK-197](https://pedrolucas0721.atlassian.net/browse/GK-197) Jira–GitHub e Release Notes | QA-R3-053 | 1/1: PR \#112 detectado automaticamente. Em 21/12, histórico das GK-22, GK-51 e GK-196 recuperado (3, 3 e 5 PRs, conforme QA). Cache residual registrado. | Pedro | [PR \#112](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/112) | Verde | — | [Aceito em 21/12](https://pedrolucas0721.atlassian.net/browse/GK-197) | Concluído |

A regressão completa (QA-R3-054) foi aprovada em 20/12 na a9d397f: 437/437, Ruff e build ok. A matriz fecha com 20 de 20 casos executados, com o reteste da GK-189 (051) em 21/12.

# **3\. Drivers arquiteturais**

Driver [GK-74](https://pedrolucas0721.atlassian.net/browse/GK-74) (DA-CON-I3-02): lote de 500 chaves com uma já cadastrada na linha 250\. O esperado é zero gravações, estoque igual, a linha 250 na mensagem e resposta em até 5 s. A medição oficial é do Rodrigo (GK-207), pelo [protocolo do lote atômico](https://docs.google.com/document/d/1B996g5vDRLbsYpT43BOx8P3Rt90QYOFNH1TP_t4kifM/edit), e a revisão das evidências é do Pedro (GK-208). Os resultados abaixo marcados como "autoverificação" vêm dos testes do próprio PR \#104. Eles mostram que o cenário roda, mas **não substituem a medição**. Os drivers já aceitos na Sprint 4 seguem como histórico e entram na regressão.

| Caso do driver | Volume | Duplicidade | Resultado | Evidência |
| :---- | :---- | :---- | :---- | :---- |
| [GK-74](https://pedrolucas0721.atlassian.net/browse/GK-74) / Controle válido | 500 | Não | Medição oficial (Rodrigo, homologação 53e3fc9): 201, 500 gravadas, estoque 0 → 500, 0,247 s. Revisada pelo Pedro (GK-208): aprovada | [JSON da medição](https://drive.google.com/file/d/1TmEF6LRpy5UJekiExYoPhdfUUPS4zunJ/view) |
| [GK-74](https://pedrolucas0721.atlassian.net/browse/GK-74) / Chave existente | 500 | Linha 250 | Medição oficial (Rodrigo, homologação 53e3fc9): 409, linha 250, 0 inserções, estoque 500 → 500, 0,183 s (meta: 5 s). Revisada pelo Pedro (GK-208): aprovada | [JSON da medição](https://drive.google.com/file/d/1TmEF6LRpy5UJekiExYoPhdfUUPS4zunJ/view) |
| [GK-74](https://pedrolucas0721.atlassian.net/browse/GK-74) / Duplicidade interna | Lote de teste | No próprio lote | Validado pelo Wagner em 18/12 (QA-R3-044 e 045): 409, linha indicada, texto preservado, estoque e contagens iguais | [GK-206](https://pedrolucas0721.atlassian.net/browse/GK-206) |
| [GK-74](https://pedrolucas0721.atlassian.net/browse/GK-74) / Falha antes do commit | Lote de teste | Não se aplica | Validado pelo Wagner em 18/12 (QA-R3-046): falha controlada na segunda inserção, 503 e nada gravado; o reenvio grava tudo | [GK-206](https://pedrolucas0721.atlassian.net/browse/GK-206) |
| [GK-73](https://pedrolucas0721.atlassian.net/browse/GK-73) / Preço congelado no pedido | Histórico | Não se aplica | Concluído no Jira. Regressão: depois de editar um jogo, os pedidos antigos mantêm o preço da compra (QA-R3-037) | QA-R3-037 e regressão a9d397f. |
| [GK-70](https://pedrolucas0721.atlassian.net/browse/GK-70) / Acesso cruzado | Histórico S4 | Não se aplica | Aceito em 08/12: 6/6 recusas 404 e 0 vazamentos. O protocolo roda no CI a cada push | [Relatório de QA da Sprint 4](https://docs.google.com/document/d/1F70VIrlUh0ppbFLz5rhlrTt87jBwwUU5yyhOI2yDK5s/edit) |
| [GK-75](https://pedrolucas0721.atlassian.net/browse/GK-75) / Usabilidade | Histórico S4 | Não se aplica | Aceito em 08/12: 4 de 5 sem ajuda em até 300 s, média 224,2 s, conforme a planilha do aplicador ([GK-175](https://pedrolucas0721.atlassian.net/browse/GK-175)). A [GK-52](https://pedrolucas0721.atlassian.net/browse/GK-52) segue no Backlog; o fechamento dela com base na GK-75 é decisão do PO | [Planilha do aplicador](https://docs.google.com/spreadsheets/d/1ZHFqitLCXtjkV2IGQPM3QdWpAq-RBD5tiEBKEGYqMTw/edit) |
| Revisão independente | — | — | GK-206 (Wagner, 18/12) e GK-208 (Pedro, 20/12): medição conferida e casos A a E repetidos em ambiente isolado no mesmo commit, 7/7. Driver atendido e aceito pelo PO em 21/12. | [revisão GK-208](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/main/docs/release-3/sprint-5/testes/GK-208-conferencia-53e3fc9-2026-12-20.json) |

| Verificação complementar | Referência | Condição | Resultado | Validou | Evidência | Pendência |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| Permissões nas novas rotas | [GK-50](https://pedrolucas0721.atlassian.net/browse/GK-50) | 401/403/admin | Aprovada em 17/12 no PR \#106, na integração com o PR \#104 e na main fa040e3: 401 em 36 chamadas sem token válido, 403 para cliente nas 6 rotas, sucesso do administrador e perda de acesso ao rebaixar. Homologação: 401 sem token | Pedro (GK-202) | [Registro de QA 17/12](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/main/docs/release-3/sprint-5/testes/REGISTRO-QA-2026-12-17.md) | Resolvida: smoke 24/24 e matriz de autorização. |
| Interface do lote | [GK-22](https://pedrolucas0721.atlassian.net/browse/GK-22) | Válido e erro integral | Aprovada pelo Wagner em 18/12 (QA-R3-042 e 043): 201, estoque de 0 para 3 sem recarregar, envio bloqueado sem jogo ou sem chaves; Cypress 5/5 | Wagner (GK-204) | [GK-204](https://pedrolucas0721.atlassian.net/browse/GK-204) e [Registro de QA 19/12](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/main/docs/release-3/sprint-5/testes/REGISTRO-QA-2026-12-19.md) | Resolvida: lote no smoke 24/24. |
| Atomicidade e rollback | [GK-51](https://pedrolucas0721.atlassian.net/browse/GK-51) | Duplicidade e falha | Aprovada pelo Wagner em 18/12 (QA-R3-044 a 047): recusa integral, 503 com rollback e dois lotes ao mesmo tempo (um 201 e um 409, chave comum gravada uma vez) | Wagner (GK-206) | [GK-206](https://pedrolucas0721.atlassian.net/browse/GK-206) e [Registro de QA 19/12](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/main/docs/release-3/sprint-5/testes/REGISTRO-QA-2026-12-19.md) | Resolvida: medição GK-74 e revisão GK-208 aprovadas. |
| Triagem mobile | [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189) | Celular (emulação no Chromium) | 15/12: "Confirmar pagamento" abaixo da dobra em 360 × 800 e 390 × 664, botão de 41 px. 21/12, depois do PR \#115: visível sem rolar e com 48 px nos 3 aparelhos, na homologação 2b18bc8 | Pedro | [Registro de QA 21/12](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/main/docs/release-3/sprint-5/testes/REGISTRO-QA-2026-12-21.md) | Nenhuma |
| Homologação | [GK-194](https://pedrolucas0721.atlassian.net/browse/GK-194) | Mesmo commit API/site | Smoke 24/24 em 53e3fc9 (Rodrigo, roteiro do QA). Em 20/12, a9d397f publicada; jogos de teste 74 e 75 inativos e fora do catálogo (23 ativos) | Pedro (conferência só de leitura) | [Registro de QA 20/12](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/main/docs/release-3/sprint-5/testes/REGISTRO-QA-2026-12-20.md) | Nenhuma: limpeza concluída em 20/12 |
| Jira/GitHub e Release Notes | [GK-197](https://pedrolucas0721.atlassian.net/browse/GK-197) | Branch, commit, PR e versão | PR \#112 detectado automaticamente. Releitura do QA em 21/12 (21h45): histórico GK-22, GK-51 e GK-196 recuperado (3, 3 e 5 PRs). Release Notes v0.3.0 publicadas e vinculadas à versão Jira 10002\. | Pedro | [Planilha de acompanhamento](https://docs.google.com/spreadsheets/d/14KzBixl4VSOzBkbSITEfVc2ihrQ2HK34rmzvcPPHFSg/edit) e [GK-197](https://pedrolucas0721.atlassian.net/browse/GK-197) | Histórico recuperado; eventual cache residual acompanhado. |

# **4\. Indicadores do recorte da Sprint 5**

Indicadores do corte de QA de 21/12, complementados com as medições do SM e planilhas atualizadas. Os recortes do parecer original de QA foram mantidos quando já consolidados.

| ID | Meta | Resultado a registrar | Evidência |
| :---- | :---- | :---- | :---- |
| Q-01 | 100% | ATINGIDA: 100% dos testes de senha aprovados na regressão 437/437 e no CI. Fonte: Plano de Qualidade e acompanhamento QA. | [Acompanhamento QA R3](https://docs.google.com/spreadsheets/d/14KzBixl4VSOzBkbSITEfVc2ihrQ2HK34rmzvcPPHFSg/edit) |
| Q-02 | 100% das rotas | Atingida: as 6 rotas novas estão no inventário GK-49; matriz 401/403/administrador aprovada na main e conferida na homologação pelo smoke | [Registro de QA 20/12](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/main/docs/release-3/sprint-5/testes/REGISTRO-QA-2026-12-20.md) |
| Q-03 | 0 duplicações | Atingida: 100×20 verde na regressão de a9d397f e no CI; lote recusa chave repetida (GK-74, casos B e C) | [run 50684199266](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50684199266) |
| Q-04 | 100% dos fluxos | Atingida: rollback do lote validado pelo Wagner (046 e 047\) e repetido na GK-208 (caso D, 503 e 0 gravações); erros de jogos aprovados em 17/12 | [revisão GK-208](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/main/docs/release-3/sprint-5/testes/GK-208-conferencia-53e3fc9-2026-12-20.json) |
| Q-05 | ≥ 4/5 em ≤ 5 min | Não é remedida na Sprint 5\. Referência da Sprint 4: 4/5, conforme a planilha do aplicador | [Relatório de QA da Sprint 4](https://docs.google.com/document/d/1F70VIrlUh0ppbFLz5rhlrTt87jBwwUU5yyhOI2yDK5s/edit) |
| Q-06 | 100% | Atingida: tela de jogos com 9 de 9 mensagens em português; tela do lote validada pelo Wagner (GK-204). O-1 e O-4 ficam como observações de baixa severidade | [GK-204](https://pedrolucas0721.atlassian.net/browse/GK-204) |
| Q-07 | 0 no fechamento | Atingida: 0 críticos ou altos. A GK-189 (prioridade média, usabilidade) foi corrigida pelo PR \#115 e passou no reteste | [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189) |
| Q-08 | 100% | ATINGIDA: 20/20 casos executados. QA-R3-053 aprovado após recuperação do histórico; QA-R3-050 é reprodução solucionada pelo reteste 051\. | [Registro de QA 21/12](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/main/docs/release-3/sprint-5/testes/REGISTRO-QA-2026-12-21.md) |
| Q-09 | 100% | ATINGIDA: 12/12 histórias (100%) com critérios Gherkin antes da Planning de 15/12, confirmados pelo SM com histórico do Jira. Driver também conferido; bug fora do denominador. | [Ata da Planning](https://docs.google.com/document/d/1WtYuP-_Crt2UGvPRpkPoPot29jLxJpwNhJuB1nxfjW0/edit) e [corte histórico](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/main/docs/release-3/sprint-5/metricas/Corte-Sprint-5-2026-12-21.json) |
| Q-10 | ≤ 20% | ATINGIDA: 0% de variação dos 14 cards / 33 SP planejados. PR \#107 (vídeo) registrado como incremento adicional aceito, sem mudança de pontos. | [Histórico do Jira e métricas](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/main/docs/release-3/sprint-5/metricas/Corte-Sprint-5-2026-12-21.json) |
| Q-11 | 100% dos PRs | Atingida: 13 de 13 (\#101 a \#108, \#110 a \#113 e \#115 com aprovação de outro integrante; \#109 e \#114 fechados sem merge) | [Registro de QA 21/12](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/main/docs/release-3/sprint-5/testes/REGISTRO-QA-2026-12-21.md) |
| Q-12 | ≥ 90% | Atingida: 12 de 12 commits da main com CI verde na sprint | [run 50850647433](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50850647433) |
| Q-13 | ≤ 20% desvio | ATINGIDA: 33/33 SP, 14/14 cards; desvio 0%. Confirmado pelo SM em 21/12. A sprint permanece ativa. | Relatório de métricas R3 / [PR \#123](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/123) |
| Q-14 | 0 | Atingida: 0 erros do Ruff no CI da main e na regressão de a9d397f | [run 50684199266](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50684199266) |
| Q-15 | 100% checklist | ATINGIDA: 5/5 itens do checklist no corte de 20/12; README, índice, contratos e documentos conferidos. Fechamento documental integrado pelo PR \#123. | [Acompanhamento QA](https://docs.google.com/spreadsheets/d/14KzBixl4VSOzBkbSITEfVc2ihrQ2HK34rmzvcPPHFSg/edit) e [PR \#123](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/123) |

# **5\. Bugs da sprint**

| Chave | Título | Severidade | US | Status | Reteste |
| :---- | :---- | :---- | :---- | :---- | :---- |
| [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189) | Investigar baixa visibilidade da confirmação do pagamento no mobile (usabilidade GK-75) | Prioridade média. Problema de usabilidade, não falha técnica (o pagamento funciona) | GK-75 (fluxo de compra; tela do pedido da GK-16) | Corrigida pelo PR \#115 em 21/12, reteste aprovado e aceite final do PO. | QA-R3-051 aprovado na homologação 2b18bc8 |

# **6\. Riscos (situação no fechamento)**

| ID | Risco | Situação no início | Situação durante a Sprint 5 | Situação no fechamento | Evidência |
| :---- | :---- | :---- | :---- | :---- | :---- |
| RQ-02 | Token vencido aceito ou cliente em função de administrador | Aberto (12, Mitigar) | As rotas de jogos e a do lote usam administrador\_atual e estão no inventário GK-49. Matriz 401/403/sucesso aprovada (QA-R3-039 a 041\) | Mitigado conforme planilhas integradas no PR \#122: matriz na main, na regressão final e no smoke da homologação | [Registro de QA 20/12](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/main/docs/release-3/sprint-5/testes/REGISTRO-QA-2026-12-20.md) |
| RQ-04 | Lote de chaves gravado pela metade ou com chave repetida | Aberto (9, Mitigar) | Transação única e recusa integral na main desde 18/12. Validação do Wagner aprovada (QA-R3-044 a 047\) | Mitigado conforme planilhas integradas no PR \#122: driver GK-74 atendido (linha 250, 0 inserções, 0,183 s) e casos C, D e E repetidos (GK-208) | [revisão GK-208](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/main/docs/release-3/sprint-5/testes/GK-208-conferencia-53e3fc9-2026-12-20.json) |
| RQ-05 | Cliente não conclui a compra (pagamento no celular) | Aberto (9, Mitigar). Na Sprint 4: 4/5 na meta | GK-189 reproduzida em 15/12: o botão fica abaixo da dobra em telas de altura menor | Mitigado conforme planilhas integradas no PR \#122: o botão aparece sem rolar e tem 48 px nos 3 aparelhos (QA-R3-051, 21/12) | [Registro de QA 21/12](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/main/docs/release-3/sprint-5/testes/REGISTRO-QA-2026-12-21.md) |
| RQ-06 | Desativar jogo apagar ou esconder pedidos e chaves já vendidos | Proposta do QA (16, Evitar), aguardando aprovação da equipe | QA-R3-038 aprovado: desativação lógica, com pedidos, histórico e biblioteca preservados | Evitado (proposta do QA): a desativação é lógica; os jogos de teste da homologação ficaram inativos, sem apagar dados | [Registro de QA 20/12](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/main/docs/release-3/sprint-5/testes/REGISTRO-QA-2026-12-20.md) |
| RQ-07 | Rota administrativa nova esquecida fora do inventário de titularidade | Proposta do QA (12, Mitigar), aguardando aprovação da equipe | Todas as rotas novas estão no inventário GK-49, e o teste falha se faltar alguma | Mitigado (proposta do QA): inventário verde na regressão final (437/437) | [Registro de QA 20/12](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/main/docs/release-3/sprint-5/testes/REGISTRO-QA-2026-12-20.md) |

# **7\. Parecer de QA**

**Parecer original do QA: APROVADO COM RESSALVAS na versão 2b18bc8, emitido em 20/12 e atualizado em 21/12. Rodrigo aceitou o parecer na GK-196 em 21/12 e confirmou os aceites de produto e do driver. A consolidação 1.0 por Wagner registra a decisão efetiva e o estado das evidências.**

Fundamentos e ressalvas (detalhes na DoD da Sprint 5, no repositório):

* Matriz final 20/20 casos executados, incluindo 053 aprovado após recuperação do histórico e 050 de reprodução resolvido por 051\. Smoke 24/24, regressão 437/437 e CI da main 12/12 no recorte original do QA. Métricas documentais posteriores verificadas no PR \#123.
* GK-21, GK-50, GK-22 e GK-51 cumprem a DoD. GK-22/GK-51 foram validadas por Wagner (independentemente do autor). O PO registrou o aceite das histórias e da GK-74 em 21/12.
* GK-74: medição do Rodrigo revisada pelo Pedro (GK-208). Driver atendido: linha 250, 0 inserções e 0,183 s na homologação; casos C, D e E com 7/7 em ambiente isolado.
* Ressalvas originalmente registradas em 21/12: O-1 e O-4 (baixa severidade) continuam observações; eventual cache Jira–GitHub e riscos de processo foram registrados para acompanhamento. A [saída original do smoke](https://drive.google.com/file/d/13pIbdKh1FfY0sUqUFuLVyUnhkrxfErlv/view) está anexada e conferida (24/24); o QA registrou recuperação dos históricos de desenvolvimento das GK-22, GK-51 e GK-196 às 21h45. GK-189 resolvida e aceita após QA-R3-051. A decisão de publicação do PO foi registrada sem bloqueio.
* Limpeza da homologação concluída em 20/12: jogos de teste 74 e 75, conta de administrador de teste e contas do smoke desativados, sem apagar dados (login da conta de teste responde 401).

# **8\. Histórico**

| Data | Registro | Responsável |
| :---- | :---- | :---- |
| 13/12/2026 | Modelo do relatório preparado | Wagner |
| 15/12/2026 (noite) | Preenchimento parcial: versão testada, situação por história, drivers com a autoverificação do PR \#104 separada da medição oficial, reprodução da GK-189 (QA-R3-050), indicadores e riscos parciais. Nada foi marcado como aceito | Pedro (QA) |
| 17/12/2026 (manhã) | GK-21 e GK-50 (PR \#106): QA-R3-035 a 041 aprovados na API, isolado e integrado ao PR \#104. Atualizados a situação por história, as permissões, Q-02, Q-07, Q-08 e os riscos RQ-02, RQ-06 e RQ-07 | Pedro (QA) |
| 17/12/2026 (noite) | PR \#106 na main (fa040e3), com CI e homologação verdes. Casos QA-R3-035 a 041 repetidos na main (7/7). Tela da GK-199 (PR \#108) validada: 21/21, mais a Q-06 com 9/9 mensagens. Observação O-4. Q-11 e Q-12 em 1/1 | Pedro (QA) |
| 17/12/2026 (22h20) | PR \#108 na main (8a0f516), com a mesma árvore validada. Pré-regressão local: 423/423 e build ok. Homologação 8a0f516 conferida só com leitura. Q-11 e Q-12 em 2/2 | Pedro (QA) |
| 19/12/2026 (noite) | Merges de 18/12 (\#101, \#103, \#104, \#105 e \#107): main e homologação em 22d798a. Validação do lote pelo Wagner (042 a 047). Regressão local 437/437. Homologação conferida só com leitura. Q-08 em 14/20, Q-11 em 8/8 e Q-12 em 7/7. Atualizados a situação por história, os drivers, Q-02, Q-04, Q-06 e RQ-04 | Pedro (QA) |
| 20/12/2026 (noite) | Medição da GK-74 (Rodrigo) revisada na GK-208, com A a E repetidos (7/7). Smoke 24/24 e regressão 437/437 em a9d397f. Integração Jira–GitHub ativa, com ressalva. Q-08 em 19/20, Q-11 em 11/11, Q-12 em 10/10. Parecer do QA: aprovado com ressalvas | Pedro (QA) |
| 21/12/2026 (tarde) | QA-R3-051: reprovado em e7e8f50 (sem ajuste); aprovado na homologação 2b18bc8 depois do PR \#115. Q-07, Q-08 (20/20), Q-11 (13/13), Q-12 (12/12), RQ-05 e parecer atualizados | Pedro (QA) |
| 21/12/2026 (consolidação) | Versão 1.0: aceites do PO, matriz e smoke conferidos, riscos e indicadores Q-09/Q-10/Q-13 consolidados pelo SM após Review. QA original e histórico preservados. | Wagner (SM), com evidência do QA e aceite do PO |

Atualização de 20/12/2026 — resultados de homologação

A versão 53e3fc9 está publicada na homologação (run \#42; CI \#538 aprovado). O smoke QA-R3-052 passou em 24/24. Evidência: https\://drive.google.com/file/d/13pIbdKh1FfY0sUqUFuLVyUnhkrxfErlv/view?usp=drivesdk

GK-74: 500 chaves válidas inseridas em 0,247 s. A duplicidade preexistente na linha 250 retornou HTTP 409 em 0,183 s, com zero inserções e estoque preservado (500→500). Evidência: https\://drive.google.com/file/d/1TmEF6LRpy5UJekiExYoPhdfUUPS4zunJ/view?usp=drivesdk

A matriz de QA permanece em 14/20. Revisão independente da GK-74 e parecer final de QA pendentes; este registro não representa aceite do PO.

Atualização do PO — 21/12/2026

Fechamento de QA confirmado por Pedro: QA-R3-052 24/24; regressão 437/437 na a9d397f; matriz 19/20; Q-11 11/11 e Q-12 10/10. GK-74 repetida nos casos A a E, 7/7. Parecer: aprovado com ressalvas. O PO confirma que a correção mobile da GK-189 está funcionando e aceita a história com ressalva; o reteste QA-R3-051 continua pendente. A Sprint 5 permanece aberta.

## **Consolidação da versão 1.0 — 21/12/2026**

Este registro complementa os cortes parciais de 20 e 21/12. Review realizada em 21/12, aceite do relatório e da DoD registrado pelo PO na GK-196, Release 3 v0.3.0 publicada e vinculada à versão Jira 10002\. QA-R3-052 e QA-R3-053 com evidências anexadas e conferidas. A Sprint 5 segue ativa. Encerramento administrativo previsto em 22/12.
