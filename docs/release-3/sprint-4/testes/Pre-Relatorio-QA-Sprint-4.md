# Pré-relatório de QA — Sprint 4

## GameKeys \| Release 3 \| Sprint 4 (01 a 10/12/2026) \| QA: Pedro Lucas Vaz de Andrade \| Estrutura preparada em 28/11/2026

Situação: **estrutura para preenchimento durante a sprint.** Todos os campos estão "a medir". Só preencher com evidência conferida (data, commit, ambiente, link). Na Review de 10/12 este arquivo passa a ser o Relatório de QA da Sprint 4. Plano de referência: [Plano de Qualidade e Testes R3](../../Plano-de-Qualidade-e-Testes-Release-3.md). Card: GK-155 / GK-188.

## 1\. Identificação da versão testada

| Campo | Valor |
|---|---|
| Commit da main no corte | a preencher |
| Versão (`/saude/versao`) | a preencher |
| Run do CI no commit | a preencher |
| Homologação (web e API) | a preencher |
| Data e hora do corte | a preencher |

## 2\. Resultado por história

| Chave | Casos | Aprovados / executados | Validou | PR e revisão | CI | Homologação | Aceite PO | Situação |
|---|---|---|---|---|---|---|---|---|
| GK-17 Biblioteca | QA-R3-001 a 005 | — / 5 | Wagner (GK-172) | — | — | — | — | a medir |
| GK-23 Histórico | QA-R3-006 a 009 | — / 4 | Pedro (GK-158) | — | — | — | — | a medir |
| GK-18 Cancelar não pago | QA-R3-010 a 016 | — / 7 | Pedro (GK-166) | — | — | — | — | a medir |
| GK-19 Acesso por perfil | QA-R3-017 a 021 | — / 5 | Pedro (GK-161) | — | — | — | — | a medir |
| GK-49 Isolamento | QA-R3-022 a 024 | — / 3 | Wagner (GK-174) | — | — | — | — | a medir |
| GK-70 Driver acesso cruzado | QA-R3-022 a 024 (versão integrada) | — / 3 | Execução Pedro (GK-163), revisão Wagner | — | — | — | — | a medir |
| GK-20 Busca e filtros | QA-R3-025 a 029 | — / 5 | Pedro (GK-169) | — | — | — | — | a medir |
| GK-75 Driver compra sem ajuda | QA-R3-030 | — / 5 sessões | Pedro executa, Rodrigo consolida (GK-176) | N/A | N/A | — | — | a medir |

## 3\. Drivers arquiteturais

**GK-70 — DA-SEG-I2-01.** Medida: 100% das tentativas de acesso cruzado recusadas com 404 e 0 dados de outro cliente.

| Rota | A → B | B → A | Dado alheio exposto? | Evidência |
|---|---|---|---|---|
| `GET /pedidos/{id}` | — | — | — | — |
| `POST /pedidos/{id}/pagamento` | — | — | — | — |
| Cancelamento do pedido (GK-18) | — | — | — | — |
| Listagem de pedidos (GK-23) | — | — | — | — |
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
| Q-01 | 100% | a medir | — |
| Q-02 | 100% das rotas | a medir | — |
| Q-03 | 0 duplicações | a medir | — |
| Q-04 | 100% dos fluxos | a medir | — |
| Q-05 | ≥ 4/5 em ≤ 5 min | a medir | — |
| Q-06 | 100% | a medir | — |
| Q-07 | 0 no fechamento | a medir | — |
| Q-08 | 100% | a medir (— de 34 casos) | — |
| Q-09 | 100% | a medir | — |
| Q-10 | ≤ 20% | a medir (SM/PO) | — |
| Q-11 | 100% dos PRs | a medir | — |
| Q-12 | ≥ 90% | a medir | — |
| Q-13 | ≤ 20% desvio | a medir (SM) | — |
| Q-14 | 0 | a medir | — |
| Q-15 | 100% checklist | a medir | — |

## 5\. Bugs da sprint

| Chave | Título | Severidade | US | Status | Reteste |
|---|---|---|---|---|---|
| — | nenhum registrado até o corte | — | — | — | — |

## 6\. Riscos (situação no fechamento)

| ID | Risco | Situação no início | Situação no fechamento | Evidência |
|---|---|---|---|---|
| RQ-01 | Acesso cruzado a pedidos e chaves | Aberto (15, Evitar) | a preencher | — |
| RQ-02 | Perfil indevido em função de administrador | Parcial (12, Mitigar) | a preencher (área admin; rotas de cadastro na Sprint 5) | — |
| RQ-03 | Cancelamento inconsistente (proposta do QA) | Novo (12, Mitigar) | a preencher | — |
| RQ-04 | Lote de chaves gravado pela metade | Aberto (9, Mitigar) | Fora da Sprint 4 (tratado na Sprint 5) | — |
| RQ-05 | Cliente não conclui a compra ou não acha a chave | Aberto (9, Mitigar) | a preencher | — |

## 7\. Parecer de QA

A preencher na Review de 10/12: o que foi comprovado, o que ficou pendente e as limitações que o PO precisa conhecer antes do aceite (GK-155, cenário 3).

## 8\. Histórico

| Data | Registro | Responsável |
|---|---|---|
| 28/11/2026 | Estrutura do pré-relatório preparada; nenhum resultado medido | Pedro (QA) |
