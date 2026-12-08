# Verificação da DoD pelo QA — Sprint 4

## GameKeys \| Release 3 \| Sprint 4 \| QA: Pedro Lucas Vaz de Andrade \| Card GK-155 (GK-188) \| Corte de 07/12/2026, 16h50 (Fortaleza); GK-18 e GK-20 e homologação atualizadas em 08/12/2026

O QA conferiu cada item da DoD de cada história da Sprint 4. Cada item leva a evidência que o comprova. A regra é a do [Plano de QA R3](../../Plano-de-Qualidade-e-Testes-Release-3.md), seção 5: nada é marcado por promessa ou por resultado de outra versão. O aceite é do PO (Rodrigo) e a decisão de mover para Concluído também; este documento só diz o que está comprovado.

Legenda: **OK** comprovado; **FALTA** não atendido no corte; **N/A** não se aplica.

**Versão conferida:** `main` em [`46a8b83`](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/commit/46a8b83e69ae03b095598fc00b049b97934d3a3f) (merge do PR #88, 07/12). [CI run 47893754719](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47893754719) verde: 385 testes do backend, 164 cenários de interface, 21 de integração real, protocolo GK-70 com 0 falhas e 2.000 tentativas da GK-129 com 0 duplicidades. Homologação bloqueada nesse commit ([run 47894324074](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47894324074), "migrações divergentes").

## Resumo

| Chave | Pts | Jira (07/12) | PR revisado e integrado | Critérios validados pelo QA | Testes | CI | Homologação | Documentação | Aceite PO | Pode ir para Concluído? |
|---|---|---|---|---|---|---|---|---|---|---|
| GK-17 Biblioteca | 3 | Em andamento | OK | OK | OK | OK | OK | OK | FALTA | Só falta o aceite |
| GK-19 Acesso por perfil | 3 | Em revisão | OK | OK | OK | OK | OK | OK | FALTA | Só falta o aceite |
| GK-23 Histórico | 2 | Em revisão | OK (com ressalva) | OK | OK | OK | OK | OK | FALTA | Só falta o aceite |
| GK-49 Isolamento | 2 | Em andamento | OK | OK | OK | OK | OK | OK | FALTA | Só falta o aceite |
| GK-70 Driver acesso cruzado | 3 | Em andamento | OK | OK (falta a revisão do Wagner) | OK | OK | N/A | OK | FALTA | Não: revisão das evidências e aceite |
| GK-75 Driver compra sem ajuda | 3 | Em andamento | N/A | OK (4/5 em 08/12) | N/A | N/A | OK | OK (protocolo e resultado) | OK (08/12) | Sim, depois do merge do registro no repositório. A decisão é do PO |
| GK-18 Cancelar não pago | 3 | Backlog (08/12) | OK | OK | OK | OK | OK | OK | FALTA | Só falta o aceite |
| GK-20 Busca e filtros | 5 | Em andamento (08/12) | OK | OK | OK | OK | OK | OK | FALTA | Só falta o aceite |

**Leitura para a Review:** dos 24 pontos de produto, **21 estão na `main` com critérios validados e publicados em homologação** (GK-17, GK-19, GK-23, GK-49, GK-70, GK-18 e GK-20). A homologação foi publicada na noite de 07/12 (22h56, Fortaleza) no `ad76e77`, e o smoke QA-R3-033 deu 25/25 ([Registro de homologação 08/12](REGISTRO-QA-2026-12-08-homologacao.md)). A GK-75 (3 pontos) foi medida em 08/12: 4 de 5 sessões dentro da meta ([Protocolo GK-75](GK-75-usabilidade.md)); o Rodrigo consolidou na GK-176 e registrou o aceite do PO. **Nenhum aceite do PO está registrado nos cards** até o corte; o PO informou à equipe que conferiu a versão publicada. Todas as histórias validadas dependem agora só do aceite, e a GK-70 também da revisão das evidências.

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
| Aceite do PO | FALTA | Nenhum registro no card |

### GK-19 — Controle de acesso por perfil

| Item | Situação | Evidência |
|---|---|---|
| PR revisado e integrado | OK | [PR #83](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/83) (autor Wagner), aprovado pelo Pedro, mesclado em 03/12 (`34124eb`) |
| Critérios validados pelo QA | OK | GK-161: QA-R3-017 a 021, 5/5; tela do QA-R3-021 com 7/7 na `main` ([Registro 03/12](REGISTRO-QA-2026-12-03.md)) |
| Testes escritos e passando | OK | `backend/tests/test_administracao.py`, `test_administracao_banco.py`, `administracao.feature`; verdes no run 47893754719 |
| CI sem falhas | OK | Run 47893754719 |
| Homologação | OK | Publicada em 03/12 no `34124eb` ([run 47171992367](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47171992367)); a homologação continua nesse commit |
| Documentação | OK | [Contrato da API](../../../tecnico/api/GK-19-acesso-por-perfil.md) e README |
| Aceite do PO | FALTA | Nenhum registro no card |

### GK-23 — Histórico de pedidos

| Item | Situação | Evidência |
|---|---|---|
| PR revisado e integrado | OK, com ressalva | [PR #84](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/84) (autor Wagner) aprovado pelo Pedro e mesclado na branch da GK-19. O código chegou à `main` pelo [PR #87](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/87), que entrou junto com o PR #82 aprovado pelo Wagner. O #87 não tem aprovação própria |
| Critérios validados pelo QA | OK | GK-158: QA-R3-006 a 009, 4/4, mais 1 extra de paginação ([Registro 03/12](REGISTRO-QA-2026-12-03.md)); regressão na versão integrada em 05/12 |
| Testes escritos e passando | OK | `backend/tests/test_historico_pedidos.py`, `test_historico_pedidos_banco.py`, `historico.feature`; verdes no run 47893754719 |
| CI sem falhas | OK | Run 47893754719 |
| Homologação | OK | Publicada na noite de 07/12 (22h56, Fortaleza) no `ad76e77` ([run 47951442743](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47951442743)); smoke QA-R3-033 com 25/25 ([Registro de homologação 08/12](REGISTRO-QA-2026-12-08-homologacao.md)) |
| Documentação | OK | [Contrato da API](../../../tecnico/api/GK-23-historico-de-pedidos.md) e README |
| Aceite do PO | FALTA | Nenhum registro no card |

### GK-49 — Cliente acessa só as próprias chaves e pedidos

| Item | Situação | Evidência |
|---|---|---|
| PR revisado e integrado | OK | PR #82, aprovado pelo Wagner |
| Critérios validados pelo QA | OK | Validação independente do Wagner ([GK-174](https://pedrolucas0721.atlassian.net/browse/GK-174)): QA-R3-022 e 024; protocolo da GK-70 na versão integrada |
| Testes escritos e passando | OK | `backend/tests/test_titularidade_gk49.py` (inventário das rotas com token: 11 em 07/12 e 12 com o cancelamento em 08/12; rota protegida nova fora da lista derruba o teste) |
| CI sem falhas | OK | Run 47893754719 |
| Homologação | OK | Publicada na noite de 07/12 (22h56, Fortaleza) no `ad76e77` ([run 47951442743](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47951442743)); smoke QA-R3-033 com 25/25 ([Registro de homologação 08/12](REGISTRO-QA-2026-12-08-homologacao.md)) |
| Documentação | OK | Contrato da biblioteca e [protocolo GK-70](../../../tecnico/qa/GK-70-protocolo-isolamento.md) |
| Aceite do PO | FALTA | Nenhum registro no card |

### GK-70 — Driver DA-SEG-I2-01 (acesso cruzado)

| Item | Situação | Evidência |
|---|---|---|
| PR revisado e integrado | OK | Protocolo: [PR #85](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/85) (Wagner), aprovado pelo Pedro, na `main` pelo #87/#82. Escopo completo no CI: [PR #88](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/88), aprovado pelo Rodrigo em 07/12 |
| Medida do driver | OK | GK-163 na `main` `225d61d` (05/12): 4/4 recusas 404 (100%) e 0 vazamentos ([JSON](GK-163-isolamento-main-2026-12-05.json)). Repetida no CI de `46a8b83` (07/12): 0 falhas, `atendeu_integral: true` |
| Revisão das evidências | FALTA | GK-163 está em revisão; falta o parecer do Wagner |
| CI sem falhas | OK | Run 47893754719 |
| Homologação | N/A | A medida do driver vale na versão integrada; o protocolo cria e apaga dados e não roda na homologação compartilhada |
| Aceite do PO | FALTA | Nenhum registro no card |

### GK-75 — Driver DA-USA-I1-03 (compra sem ajuda)

Atualizado em 08/12. As cinco sessões foram feitas em 08/12 na homologação `ad76e77`: **4 de 5 concluíram sem ajuda em até 300 s, média 224,2 s**, conforme a [planilha de registro](https://docs.google.com/spreadsheets/d/1ZHFqitLCXtjkV2IGQPM3QdWpAq-RBD5tiEBKEGYqMTw/edit). A meta do driver (≥ 4 de 5) foi atingida. A S3 travou no pagamento no celular, e o Bug correspondente ainda será aberto. Detalhes no [Protocolo GK-75](GK-75-usabilidade.md). O Rodrigo consolidou na GK-176 e registrou o aceite do PO em 08/12 ([comentário do PO na GK-75](https://pedrolucas0721.atlassian.net/browse/GK-75)), com a ressalva da S3.

### GK-18 — Cancelar pedido não pago (atualizado em 08/12)

| Item | Situação | Evidência |
|---|---|---|
| PR revisado e integrado | OK | [PR #92](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/92) (autor Rodrigo), aprovado pelo Pedro e mesclado em 07/12 (`ad76e77`) |
| Critérios validados pelo QA | OK | GK-166: QA-R3-010 a 016, 7/7, com roteiros do QA (API, SQL e tela). Inclui rollback com falha injetada e 20 rodadas pagar × cancelar ([Registro 08/12](REGISTRO-QA-2026-12-08.md)) |
| Testes escritos e passando | OK | `backend/tests/test_cancelamentos_banco.py` e `cancelamento-pedido.feature`; verdes no [run 47950771927](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47950771927) |
| CI sem falhas | OK | Run 47950771927 |
| Homologação | OK | Publicada na noite de 07/12 (22h56, Fortaleza) no `ad76e77` ([run 47951442743](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47951442743)); smoke QA-R3-033 com 25/25 ([Registro de homologação 08/12](REGISTRO-QA-2026-12-08-homologacao.md)) |
| Documentação | OK | [Contrato da API](../../../tecnico/api/GK-18-cancelamento-pedido.md) |
| Aceite do PO | FALTA | Nenhum registro no card |

### GK-20 — Busca e filtros (atualizado em 08/12)

| Item | Situação | Evidência |
|---|---|---|
| PR revisado e integrado | OK | [PR #91](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/91) (autor Rodrigo), aprovado pelo Pedro e mesclado em 07/12 |
| Critérios validados pelo QA | OK | GK-169: QA-R3-025 a 029, 5/5, com roteiros do QA (API e tela). Inclui bordas de preço inclusivas, plataforma diferente de PC, curingas como texto e paginação ([Registro 08/12](REGISTRO-QA-2026-12-08.md)) |
| Testes escritos e passando | OK | `backend/tests/test_busca_filtros_gk20.py` e `busca-filtros.feature`; verdes no run 47950771927 |
| CI sem falhas | OK | Run 47950771927 |
| Homologação | OK | Publicada na noite de 07/12 (22h56, Fortaleza) no `ad76e77` ([run 47951442743](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47951442743)); smoke QA-R3-033 com 25/25 ([Registro de homologação 08/12](REGISTRO-QA-2026-12-08-homologacao.md)) |
| Documentação | OK | [Contrato da API](../../../tecnico/api/GK-20-busca-e-filtros.md), com a decisão do PO de 07/12 |
| Aceite do PO | FALTA | Nenhum registro no card. A descrição (Gherkin) dos cards ainda não traz os cenários decididos em 07/12 (Q-09) |

### Cards de gestão (GK-150 a GK-155)

A DoD desses cards é documental e quem acompanha é o SM. O QA confere só a GK-155 (própria) no fechamento: plano, matriz, pré-relatório e planilha atualizados, com evidência no repositório e no Drive.

## O que falta para fechar, por responsável

| Responsável | Ação | Libera |
|---|---|---|
| Rodrigo (DevOps) | Feito na noite de 07/12: migrações aplicadas e `ad76e77` publicado | Homologação de todas as histórias validadas; QA-R3-033 executado |
| Rodrigo (PO) | Registrar o aceite (ou a recusa) em cada card, com base nesta tabela | Item "Aceite do PO" de todas as histórias |
| Rodrigo (PO) | Levar para a descrição da GK-18 e da GK-20 os cenários decididos em 07/12 | Q-09 |
| Wagner | Revisar as evidências da GK-163 | Driver GK-70 |
| Pedro (QA) | Sessões da GK-75 (QA-R3-030), com a [planilha de registro](https://docs.google.com/spreadsheets/d/1ZHFqitLCXtjkV2IGQPM3QdWpAq-RBD5tiEBKEGYqMTw/edit) | Q-05 e GK-176 |
