# Verificação da DoD pelo QA — Sprint 4

## GameKeys \| Release 3 \| Sprint 4 \| QA: Pedro Lucas Vaz de Andrade \| Card GK-155 (GK-188) \| Atualização de 08/12/2026

O QA conferiu cada item da DoD de cada história da Sprint 4. Cada item leva a evidência que o comprova. A regra é a do [Plano de QA R3](../../Plano-de-Qualidade-e-Testes-Release-3.md), seção 5: nada é marcado por promessa ou por resultado de outra versão. O aceite é do PO (Rodrigo) e a decisão de mover para Concluído também; este documento só diz o que está comprovado.

Legenda: **OK** comprovado; **FALTA** não atendido no corte; **N/A** não se aplica.

**Versão de aceite:** `main` em [`40a42c7`](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/commit/40a42c7), com [CI aprovado](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/48081175092) e [homologação aprovada no mesmo commit](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/48081767652), banco com migrações `0001`–`0009`, web e API publicadas. O [smoke independente QA-R3-033](https://docs.google.com/document/d/103EGiQr3JFwiN2x7BDfYXR6FcArBtN30UIgKdyrfnp0/edit) aprovou 25/25. O [PR #95](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/95), com os resultados da GK-75, já foi mesclado na `main`.

**Histórico do corte anterior:** em 07/12, `46a8b83` tinha [CI verde](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47893754719), mas a [homologação daquele commit](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47894324074) falhou por migrações divergentes. O impedimento foi resolvido para a versão de aceite acima; esse registro permanece para auditoria.

## Resumo

| Chave | Pts | Jira (08/12) | PR revisado e integrado | Critérios validados pelo QA | Testes | CI | Homologação | Documentação | Aceite PO | DoD da entrega |
|---|---|---|---|---|---|---|---|---|---|---|
| [GK-17 Biblioteca](https://pedrolucas0721.atlassian.net/browse/GK-17) | 3 | Concluído | OK | OK | OK | OK | OK | OK | OK (08/12) | Atendida |
| [GK-19 Acesso por perfil](https://pedrolucas0721.atlassian.net/browse/GK-19) | 3 | Concluído | OK | OK | OK | OK | OK | OK | OK (08/12) | Atendida |
| [GK-23 Histórico](https://pedrolucas0721.atlassian.net/browse/GK-23) | 2 | Concluído | OK (com ressalva histórica) | OK | OK | OK | OK | OK | OK (08/12) | Atendida |
| [GK-49 Isolamento](https://pedrolucas0721.atlassian.net/browse/GK-49) | 2 | Concluído | OK | OK | OK | OK | OK | OK | OK (08/12) | Atendida |
| [GK-70 Driver acesso cruzado](https://pedrolucas0721.atlassian.net/browse/GK-70) | 3 | Concluído | OK | OK (revisão de Wagner registrada) | OK | OK | N/A | OK | OK (08/12) | Atendida |
| [GK-75 Driver compra sem ajuda](https://pedrolucas0721.atlassian.net/browse/GK-75) | 3 | Concluído | N/A | OK (4/5 em 08/12) | N/A | N/A | OK | OK ([PR #95](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/95)) | OK (08/12) | Atendida, com GK-189 aberta |
| [GK-18 Cancelar não pago](https://pedrolucas0721.atlassian.net/browse/GK-18) | 3 | Concluído | OK | OK | OK | OK | OK | OK | OK (08/12) | Atendida |
| [GK-20 Busca e filtros](https://pedrolucas0721.atlassian.net/browse/GK-20) | 5 | Concluído | OK | OK | OK | OK | OK | OK | OK (08/12) | Atendida |

**Leitura para a Review:** os **24 pontos de produto e drivers** dessas oito entregas estão aceitos pelo PO e concluídos no Jira, de **32 pontos planejados para toda a Sprint 4**. O conjunto QA-R3 terminou em **34/34 aprovados**, e o smoke de homologação em **25/25** ([registro](REGISTRO-QA-2026-12-08-homologacao.md)). Na GK-75, **4/5 participantes** concluíram sem ajuda em até 300 s, com média geral de **224,2 s** ([protocolo](GK-75-usabilidade.md) e [planilha das sessões](https://docs.google.com/spreadsheets/d/1ZHFqitLCXtjkV2IGQPM3QdWpAq-RBD5tiEBKEGYqMTw/edit)). A dificuldade de pagamento no celular observada na S3 está aberta para investigação na [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189). A [planilha DoD Sprint/Release](https://docs.google.com/spreadsheets/d/1Mr-6oT0po8POyaRGD75hCEQjqA-TzI4Q/edit) registra **14 critérios da Sprint 4 e 3 da Release 3 como Sim**. Isso não encerra a Sprint Review, a Retrospectiva nem o fechamento administrativo da Sprint ou da Release.

## Detalhe por história

### GK-17 — Biblioteca de chaves

| Item | Situação | Evidência |
|---|---|---|
| PR revisado e integrado | OK | [PR #82](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/82) (autor Pedro), aprovado pelo Wagner, mesclado em 05/12 |
| Critérios validados pelo QA | OK | Validação independente do Wagner ([GK-172](https://pedrolucas0721.atlassian.net/browse/GK-172)): QA-R3-001 a 005, 5/5 ([registro](GK-172-GK-174-validacao-2026-12-05.md)) |
| Testes escritos e passando | OK | `backend/tests/test_biblioteca.py`, `test_biblioteca_banco.py`, `frontend/cypress/e2e/biblioteca.feature`; verdes no run 47893754719 |
| CI sem falhas | OK | Run 47893754719 |
| Homologação | OK | Publicada na noite de 07/12 (22h56, Fortaleza) no `ad76e77` ([run 47951442743](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47951442743)); smoke QA-R3-033 com 25/25 ([Registro de homologação 08/12](REGISTRO-QA-2026-12-08-homologacao.md)) |
| Documentação | OK | [Contrato da API](../../../tecnico/api/GK-17-biblioteca.md) e README |
| Aceite do PO | OK | [Aceite formal de 08/12 na GK-17](https://pedrolucas0721.atlassian.net/browse/GK-17?focusedCommentId=10636) |

### GK-19 — Controle de acesso por perfil

| Item | Situação | Evidência |
|---|---|---|
| PR revisado e integrado | OK | [PR #83](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/83) (autor Wagner), aprovado pelo Pedro, mesclado em 03/12 (`34124eb`) |
| Critérios validados pelo QA | OK | GK-161: QA-R3-017 a 021, 5/5; tela do QA-R3-021 com 7/7 na `main` ([Registro 03/12](REGISTRO-QA-2026-12-03.md)) |
| Testes escritos e passando | OK | `backend/tests/test_administracao.py`, `test_administracao_banco.py`, `administracao.feature`; verdes no run 47893754719 |
| CI sem falhas | OK | Run 47893754719 |
| Homologação | OK | Publicada em 03/12 no `34124eb` ([run 47171992367](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47171992367)); depois atualizada para `40a42c7` ([run 48081767652](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/48081767652)) |
| Documentação | OK | [Contrato da API](../../../tecnico/api/GK-19-acesso-por-perfil.md) e README |
| Aceite do PO | OK | [Aceite formal de 08/12 na GK-19](https://pedrolucas0721.atlassian.net/browse/GK-19?focusedCommentId=10638) |

### GK-23 — Histórico de pedidos

| Item | Situação | Evidência |
|---|---|---|
| PR revisado e integrado | OK, com ressalva | [PR #84](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/84) (autor Wagner) aprovado pelo Pedro e mesclado na branch da GK-19. O código chegou à `main` pelo [PR #87](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/87), que entrou junto com o PR #82 aprovado pelo Wagner. O #87 não tem aprovação própria |
| Critérios validados pelo QA | OK | GK-158: QA-R3-006 a 009, 4/4, mais 1 extra de paginação ([Registro 03/12](REGISTRO-QA-2026-12-03.md)); regressão na versão integrada em 05/12 |
| Testes escritos e passando | OK | `backend/tests/test_historico_pedidos.py`, `test_historico_pedidos_banco.py`, `historico.feature`; verdes no run 47893754719 |
| CI sem falhas | OK | Run 47893754719 |
| Homologação | OK | Publicada na noite de 07/12 (22h56, Fortaleza) no `ad76e77` ([run 47951442743](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47951442743)); smoke QA-R3-033 com 25/25 ([Registro de homologação 08/12](REGISTRO-QA-2026-12-08-homologacao.md)) |
| Documentação | OK | [Contrato da API](../../../tecnico/api/GK-23-historico-de-pedidos.md) e README |
| Aceite do PO | OK | [Aceite formal de 08/12 na GK-23](https://pedrolucas0721.atlassian.net/browse/GK-23?focusedCommentId=10640); a ressalva sobre a aprovação individual do PR #87 permanece |

### GK-49 — Cliente acessa só as próprias chaves e pedidos

| Item | Situação | Evidência |
|---|---|---|
| PR revisado e integrado | OK | PR #82, aprovado pelo Wagner |
| Critérios validados pelo QA | OK | Validação independente do Wagner ([GK-174](https://pedrolucas0721.atlassian.net/browse/GK-174)): QA-R3-022 e 024; protocolo da GK-70 na versão integrada |
| Testes escritos e passando | OK | `backend/tests/test_titularidade_gk49.py` (inventário das rotas com token: 11 em 07/12 e 12 com o cancelamento em 08/12; rota protegida nova fora da lista derruba o teste) |
| CI sem falhas | OK | Run 47893754719 |
| Homologação | OK | Publicada na noite de 07/12 (22h56, Fortaleza) no `ad76e77` ([run 47951442743](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47951442743)); smoke QA-R3-033 com 25/25 ([Registro de homologação 08/12](REGISTRO-QA-2026-12-08-homologacao.md)) |
| Documentação | OK | Contrato da biblioteca e [protocolo GK-70](../../../tecnico/qa/GK-70-protocolo-isolamento.md) |
| Aceite do PO | OK | [Aceite formal de 08/12 na GK-49](https://pedrolucas0721.atlassian.net/browse/GK-49?focusedCommentId=10641) |

### GK-70 — Driver DA-SEG-I2-01 (acesso cruzado)

| Item | Situação | Evidência |
|---|---|---|
| PR revisado e integrado | OK | Protocolo: [PR #85](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/85) (Wagner), aprovado pelo Pedro, na `main` pelo #87/#82. Escopo completo no CI: [PR #88](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/88), aprovado pelo Rodrigo em 07/12 |
| Medida do driver | OK | GK-163 na `main` `225d61d` (05/12): 4/4 recusas 404 (100%) e 0 vazamentos ([JSON](GK-163-isolamento-main-2026-12-05.json)). Repetida no CI de `46a8b83` (07/12): 0 falhas, `atendeu_integral: true` |
| Revisão das evidências | OK | [GK-163](https://pedrolucas0721.atlassian.net/browse/GK-163) concluída, com revisão do Wagner registrada na GK-70 em 08/12; 20 controles, 4/4 recusas 404 e zero vazamentos |
| CI sem falhas | OK | Run 47893754719 |
| Homologação | N/A | A medida do driver vale na versão integrada; o protocolo cria e apaga dados e não roda na homologação compartilhada |
| Aceite do PO | OK | [Aceite formal de 08/12 na GK-70](https://pedrolucas0721.atlassian.net/browse/GK-70?focusedCommentId=10642) |

### GK-75 — Driver DA-USA-I1-03 (compra sem ajuda)

Atualizado em 08/12. As cinco sessões foram feitas na homologação `ad76e77`: **4 de 5 concluíram sem ajuda em até 300 s, média 224,2 s**, conforme a [planilha de registro](https://docs.google.com/spreadsheets/d/1ZHFqitLCXtjkV2IGQPM3QdWpAq-RBD5tiEBKEGYqMTw/edit). A meta do driver (≥ 4 de 5) foi atingida. A S3 teve dificuldade no pagamento no celular; a investigação está aberta na [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189). Detalhes no [Protocolo GK-75](GK-75-usabilidade.md). O Rodrigo consolidou na GK-176 e registrou o [aceite formal do PO na GK-75](https://pedrolucas0721.atlassian.net/browse/GK-75?focusedCommentId=10619) em 08/12, com a ressalva da S3. O [PR #95](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/95) com esse registro já está mesclado.

### GK-18 — Cancelar pedido não pago (atualizado em 08/12)

| Item | Situação | Evidência |
|---|---|---|
| PR revisado e integrado | OK | [PR #92](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/92) (autor Rodrigo), aprovado pelo Pedro e mesclado em 07/12 (`ad76e77`) |
| Critérios validados pelo QA | OK | GK-166: QA-R3-010 a 016, 7/7, com roteiros do QA (API, SQL e tela). Inclui rollback com falha injetada e 20 rodadas pagar × cancelar ([Registro 08/12](REGISTRO-QA-2026-12-08.md)) |
| Testes escritos e passando | OK | `backend/tests/test_cancelamentos_banco.py` e `cancelamento-pedido.feature`; verdes no [run 47950771927](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47950771927) |
| CI sem falhas | OK | Run 47950771927 |
| Homologação | OK | Publicada na noite de 07/12 (22h56, Fortaleza) no `ad76e77` ([run 47951442743](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47951442743)); smoke QA-R3-033 com 25/25 ([Registro de homologação 08/12](REGISTRO-QA-2026-12-08-homologacao.md)) |
| Documentação | OK | [Contrato da API](../../../tecnico/api/GK-18-cancelamento-pedido.md) |
| Aceite do PO | OK | [Aceite formal de 08/12 na GK-18](https://pedrolucas0721.atlassian.net/browse/GK-18?focusedCommentId=10637) |

### GK-20 — Busca e filtros (atualizado em 08/12)

| Item | Situação | Evidência |
|---|---|---|
| PR revisado e integrado | OK | [PR #91](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/91) (autor Rodrigo), aprovado pelo Pedro e mesclado em 07/12 |
| Critérios validados pelo QA | OK | GK-169: QA-R3-025 a 029, 5/5, com roteiros do QA (API e tela). Inclui bordas de preço inclusivas, plataforma diferente de PC, curingas como texto e paginação ([Registro 08/12](REGISTRO-QA-2026-12-08.md)) |
| Testes escritos e passando | OK | `backend/tests/test_busca_filtros_gk20.py` e `busca-filtros.feature`; verdes no run 47950771927 |
| CI sem falhas | OK | Run 47950771927 |
| Homologação | OK | Publicada na noite de 07/12 (22h56, Fortaleza) no `ad76e77` ([run 47951442743](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47951442743)); smoke QA-R3-033 com 25/25 ([Registro de homologação 08/12](REGISTRO-QA-2026-12-08-homologacao.md)) |
| Documentação | OK | [Contrato da API](../../../tecnico/api/GK-20-busca-e-filtros.md), com a decisão do PO de 07/12 |
| Aceite do PO | OK | [Aceite formal de 08/12 na GK-20](https://pedrolucas0721.atlassian.net/browse/GK-20?focusedCommentId=10639). A observação anterior sobre sincronizar os cenários Gherkin decididos em 07/12 permanece como ponto de rastreabilidade documental, sem invalidar o aceite |

### Cards de gestão (GK-150 a GK-155)

A DoD desses cards é documental e quem acompanha é o SM. O QA confere só a GK-155 (própria) no fechamento: plano, matriz, relatório de QA (antes pré-relatório) e planilha atualizados, com evidência no repositório e no Drive.

## O que falta para fechar, por responsável

| Responsável | Ação | Libera |
|---|---|---|
| Rodrigo (DevOps) | Feito: `40a42c7` publicado com migrações `0001`–`0009` e smoke QA-R3-033 25/25 | Homologação comprovada ([run](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/48081767652)) |
| Rodrigo (PO) | Feito: aceites formais individuais de GK-17, GK-18, GK-19, GK-20, GK-23, GK-49 e GK-70; GK-75 já aceita, com ressalva | Oito entregas concluídas no Jira; 24 SP aceitos |
| Wagner | Feito: revisão das evidências da GK-163, registrada na GK-70 em 08/12 | Driver GK-70 comprovado |
| Pedro (QA) | Feito: QA-R3-030 e demais cenários, 34/34; smoke de homologação 25/25; [PR #95](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/95) mesclado | Evidências de QA publicadas |
| Equipe / cerimônias | Feito: Review e Retrospectiva em 09/12 ([Ata da Review](../Ata-Review-Sprint-4.docx) e [Ata da Retrospectiva](../Ata-Retrospectiva-Sprint-4.docx)) | Sprint 4 encerrada no Jira em 10/12, às 21h23, com 14/14 cards e 32/32 SP |
| Responsáveis pelo fechamento | Feito na Sprint 4: GK-150 a GK-155 concluídos no Jira. A Release 3 continua na Sprint 5 | A planilha DoD registra 14 critérios da Sprint 4 e 3 da Release 3 como Sim. O fechamento da Release 3 fica para o fim da Sprint 5 |
| Responsável pela triagem | Investigar a dificuldade de pagamento mobile da S3 na [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189) (Bug de prioridade média, no backlog) | Sprint 5 |

**Fechamento (11/12/2026):** a conferência do QA na GK-155 está completa. O plano está na v0.7, a matriz tem 34/34, a planilha foi atualizada e o pré-relatório virou o [Relatório de QA da Sprint 4](Pre-Relatorio-QA-Sprint-4.md), com o parecer na seção 7. A versão final é `main` `245b133`, com o mesmo código de produto do `ad76e77`, e tem CI e homologação verdes.

**Rastreabilidade documental:** a observação do corte anterior sobre incorporar aos textos Gherkin da GK-18 e da GK-20 as decisões de 07/12 (Q-09) permanece registrada. O aceite formal de 08/12 foi dado sobre os critérios e as evidências auditadas; não se apagou o histórico dessa divergência de descrição.
