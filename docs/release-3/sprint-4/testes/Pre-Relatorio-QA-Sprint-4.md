# Pré-relatório de QA — Sprint 4

## GameKeys \| Release 3 \| Sprint 4 (01 a 10/12/2026) \| QA: Pedro Lucas Vaz de Andrade \| Estrutura preparada em 28/11/2026

Situação: **em preenchimento. Corte original em 03/12/2026 (manhã), complementado em 03/12 à tarde e no fim do dia e em 05/12.** O que ainda não foi medido segue como "a medir". Só preencher com evidência conferida (data, commit, ambiente, link). Na Review de 10/12 este arquivo passa a ser o Relatório de QA da Sprint 4. Plano de referência: [Plano de Qualidade e Testes R3](../../Plano-de-Qualidade-e-Testes-Release-3.md). Card: GK-155 / GK-188.

## 1\. Identificação da versão testada

| Campo | Valor |
|---|---|
| Commit da main no corte | Corte original (03/12, manhã): `26e3354`, sem mudança desde 26/11. Complemento: em 03/12 às 13h22 (Fortaleza) o PR #79 (GK-150 e GK-177, só documentos) entrou na `main` como `94ab68e`, com CI verde ([run 47149778910](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47149778910)). Às 15h13 o PR #83 (GK-19) entrou na `main` como `34124eb`, com CI verde ([run 47171376686](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47171376686)) |
| Versões testadas no corte de 03/12 | PR #83 `7f55989` (GK-19) e PR #84 `ab0cdd7` (GK-23), em PostgreSQL local isolado. Detalhes no [Registro de QA de 03/12](REGISTRO-QA-2026-12-03.md) |
| Versão (`/saude/versao`) | a preencher no corte final, depois dos merges |
| Run do CI no commit | PR #83 [46997749231](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/46997749231); PR #84 [47000353505](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47000353505); PR #82 `736aefb` [47571112446](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47571112446) (com o #87 integrado) |
| Homologação (web e API) | não usada: as entregas da Sprint 4 ainda não foram publicadas |
| Data e hora do corte | 03/12/2026 |

## 2\. Resultado por história

| Chave | Casos | Aprovados / executados | Validou | PR e revisão | CI | Homologação | Aceite PO | Situação |
|---|---|---|---|---|---|---|---|---|
| GK-17 Biblioteca | QA-R3-001 a 005 | — / 5 (validação independente pendente) | Wagner (GK-172) | PR #82 aguardando nova aprovação (o backend foi aprovado no `4662f26`) | Verde | — | — | Backend e tela prontos (GK-170 e GK-171). Os testes do autor cobrem 001 a 005 na API e na tela |
| GK-23 Histórico | QA-R3-006 a 009 + extra | **5 / 5** | Pedro (GK-158), 03/12 | PR #84 mesclado por engano na branch de base; vai para a `main` pelo PR #87 (CI verde, aguarda revisão) | Verde | — | — | Validado pelo QA; aguarda o #87 e o aceite |
| GK-18 Cancelar não pago | QA-R3-010 a 016 | — / 7 | Pedro (GK-166) | sem PR | — | — | — | Não iniciado no Jira; QA-R3-013 aguarda decisão do PO |
| GK-19 Acesso por perfil | QA-R3-017 a 021 | **5 / 5** (QA-R3-021 em API e tela) | Pedro (GK-161), 03/12 | PR #83 aprovado e integrado à `main` em 03/12 (`34124eb`) | Verde | — | — | Na `main`; validado pelo QA em API e tela; falta o aceite do PO |
| GK-49 Isolamento | QA-R3-022 a 024 | — / 3 (validação independente pendente) | Wagner (GK-174) | PR #82 | Verde | — | — | Inventário de titularidade (GK-173): as 11 rotas com token testadas com dois clientes reais; o cancelamento entra quando a rota existir |
| GK-70 Driver acesso cruzado | QA-R3-022 a 024 (versão integrada) | — / 3 | Execução Pedro (GK-163), revisão Wagner | Protocolo (GK-162) do PR #85 segue para a `main` pelo PR #87 | Verde | — | — | Protocolo pronto, já incluído no #82; a execução oficial depende da versão integrada na `main` |
| GK-20 Busca e filtros | QA-R3-025 a 029 | — / 5 | Pedro (GK-169) | sem PR | — | — | — | Em andamento no Jira; QA-R3-027 aguarda a definição dos filtros |
| GK-75 Driver compra sem ajuda | QA-R3-030 | — / 5 sessões | Pedro executa, Rodrigo consolida (GK-176) | N/A | N/A | — | — | a medir |

## 3\. Drivers arquiteturais

**GK-70 — DA-SEG-I2-01.** Medida: 100% das tentativas de acesso cruzado recusadas com 404 e 0 dados de outro cliente. A medida do driver só vale na versão integrada (GK-163). Os resultados de 03/12 abaixo são uma prévia nos PRs.

| Rota | A → B | B → A | Dado alheio exposto? | Evidência |
|---|---|---|---|---|
| `GET /pedidos/{id}` | prévia: 404 igual ao de inexistente (PR #84, QA-R3-008) | — | Não | [Registro 03/12](REGISTRO-QA-2026-12-03.md) |
| `POST /pedidos/{id}/pagamento` | — | — | — | — |
| Cancelamento do pedido (GK-18) | — | — | — | — |
| Listagem de pedidos (GK-23) | prévia: ids de B na URL ignorados (PR #84, QA-R3-008) | — | Não | [Registro 03/12](REGISTRO-QA-2026-12-03.md) |
| Biblioteca de chaves (GK-17) | — | — | — | — |
| Carrinho (`/carrinho/itens/{id}`) | — | — | — | — |
| **Total** | **— / —** | | **—** | |

**GK-75 — DA-USA-I1-03.** Medida: ≥ 4 de 5 participantes concluem em até 300 s sem ajuda. Tarefa lida ao participante: *"Crie uma conta, compre um jogo de sua escolha e mostre onde está a chave que você comprou."*

| Sessão | Participante (código) | Nunca usou o sistema? | Tempo (s) | Concluiu sem ajuda? | Onde travou | Ajuste aberto |
|---|---|---|---|---|---|---|
| S1 | P1 | — | — | — | — | — |
| S2 | P2 | — | — | — | — | — |
| S3 | P3 | — | — | — | — | — |
| S4 | P4 | — | — | — | — | — |
| S5 | P5 | — | — | — | — | — |
| **Resultado** | | | **média —** | **— / 5** | | |

Regras do protocolo: participantes diferentes dos cinco da R2; ambiente e commit iguais nas cinco sessões; cronômetro começa ao abrir a página inicial e para quando a chave aparece na biblioteca; qualquer pergunta respondida conta como ajuda; nome real fica fora do repositório (só o código P1 a P5). Base histórica da R2 (não substitui): 5/5, média 186,6 s.

## 4\. Indicadores do recorte da Sprint 4

| ID | Meta | Resultado Sprint 4 | Evidência |
|---|---|---|---|
| Q-01 | 100% | parcial em 03/12: testes de senha verdes nos PRs #82 a #84; nenhuma rota nova devolve senha | CI dos PRs |
| Q-02 | 100% das rotas | parcial em 03/12: 3 de 5 rotas novas com teste de acesso negado (`/administracao`, `GET /pedidos`, `/biblioteca`); cancelamento e busca ainda sem rota | [Registro 03/12](REGISTRO-QA-2026-12-03.md), PR #82 |
| Q-03 | 0 duplicações | parcial em 03/12: teste 100×20 verde no CI dos PRs #82 a #85; nova medição depois do cancelamento (GK-18) | CI dos PRs |
| Q-04 | 100% dos fluxos | a medir | — |
| Q-05 | ≥ 4/5 em ≤ 5 min | a medir | — |
| Q-06 | 100% | a medir | — |
| Q-07 | 0 no fechamento | 0 bugs abertos em 03/12 | Filtro de bugs do Jira |
| Q-08 | 100% | parcial em 03/12: 9 de 34 casos da matriz executados pelo QA (26%), todos aprovados, mais 1 caso extra de paginação. O QA-R3-021 foi executado nas duas partes: API à tarde, no PR, e tela à noite, na `main` `34124eb` (7 de 7 aprovados) | [Registro 03/12](REGISTRO-QA-2026-12-03.md) |
| Q-09 | 100% | em risco: a Ata da Planning não registrou as decisões de DoR (filtros da GK-20 e cancelamento repetido da GK-18) | Ata da Planning, 02/12 |
| Q-10 | ≤ 20% | a medir (SM/PO) | — |
| Q-11 | 100% dos PRs | parcial em 03/12 (fim do dia): 2 de 2 PRs integrados à `main` na sprint com aprovação de outro integrante (#79, de Wagner, aprovado por Rodrigo; #83, de Wagner, aprovado por Pedro). Os #84 e #85 foram mesclados em branches de base, não na `main`, e não entram na conta | GitHub |
| Q-12 | ≥ 90% | parcial em 03/12 (fim do dia): 2 de 2 execuções do `ci.yml` verdes na `main` desde 01/12 (pushes do #79 e do #83), amostra pequena. Fora da Q-12: o workflow de homologação falhou no `94ab68e` e voltou a verde no `34124eb` | [run 47149778910](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47149778910), [run 47171376686](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47171376686), [homologação 47150412745](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47150412745) |
| Q-13 | ≤ 20% desvio | a medir (SM) | — |
| Q-14 | 0 | parcial em 03/12: 0 erros do Ruff nos PRs #82 a #84 e na `main` `94ab68e` e `34124eb` | CI dos PRs, runs 47149778910 e 47171376686 e execução local |
| Q-15 | 100% checklist | a medir | — |

## 5\. Bugs da sprint

| Chave | Título | Severidade | US | Status | Reteste |
|---|---|---|---|---|---|
| — | nenhum registrado até o corte | — | — | — | — |

## 6\. Riscos (situação no fechamento)

| ID | Risco | Situação no início | Situação em 03/12 | Situação no fechamento | Evidência |
|---|---|---|---|---|---|
| RQ-01 | Acesso cruzado a pedidos e chaves | Aberto (15, Evitar) | Em tratamento: biblioteca e histórico isolados, com testes A↔B; inventário de titularidade no PR #82; nada integrado ainda | a preencher | PR #82, [Registro 03/12](REGISTRO-QA-2026-12-03.md) |
| RQ-02 | Perfil indevido em função de administrador | Parcial (12, Mitigar) | Em tratamento: área admin validada pelo QA no PR #83 (QA-R3-017 a 021); rotas de cadastro na Sprint 5 | a preencher | [Registro 03/12](REGISTRO-QA-2026-12-03.md) |
| RQ-03 | Cancelamento inconsistente (proposta do QA) | Novo (12, Mitigar) | Sem tratamento: GK-18 no Backlog; aprovação do risco pela equipe ainda não registrada | a preencher | — |
| RQ-04 | Lote de chaves gravado pela metade | Aberto (9, Mitigar) | Fora da Sprint 4 | Fora da Sprint 4 (tratado na Sprint 5) | — |
| RQ-05 | Cliente não conclui a compra ou não acha a chave | Aberto (9, Mitigar) | Aguardando: a tela da biblioteca está pronta no PR #82; as sessões da GK-75 dependem do merge e da publicação em homologação (prazo 07/12) | a preencher | [Protocolo GK-75](GK-75-usabilidade.md) |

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
