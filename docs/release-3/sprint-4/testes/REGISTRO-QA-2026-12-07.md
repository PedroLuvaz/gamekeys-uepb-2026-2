# Registro de QA — 07/12/2026 (ponto de controle)

## GameKeys \| Release 3 \| Sprint 4 \| QA: Pedro Lucas Vaz de Andrade \| Card GK-155 (GK-188)

Ponto de controle de 07/12, previsto no plano (seção 8): situação da matriz, CI, homologação, bugs e prazo da GK-75. Inclui a conferência da DoD por história ([DoD da Sprint 4](DoD-Sprint-4-QA.md)) e os roteiros da GK-18 e da GK-20, prontos depois das decisões do PO de hoje ([roteiros](GK-18-GK-20-roteiros.md)).

## Ambiente

| Campo | Registro |
|---|---|
| Data | 07/12/2026, tarde |
| Executor | Pedro (QA) |
| Versão | `main` em [`46a8b83`](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/commit/46a8b83e69ae03b095598fc00b049b97934d3a3f), merge do PR #88 (Rodrigo, 15h42). Em relação ao `225d61d` testado em 05/12, mudaram só documentos e o passo do CI que roda o protocolo da GK-70 em escopo completo: o código da API e da tela é o mesmo |
| Evidência usada | [CI run 47893754719](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47893754719), conferido no log. Não houve execução local com banco neste corte |

## Resultado do CI na `main` `46a8b83`

| Verificação | Resultado |
|---|---|
| Testes do backend (pytest) | 385 aprovados, 0 falhas |
| Interface (Cypress/Cucumber) | 164 de 164 |
| Integração tela + API + PostgreSQL | 21 de 21 |
| Protocolo GK-70 (QA-R3-022) | `falhas: 0`, `atendeu_integral: true`, `biblioteca_verificada: true`, dados fictícios removidos |
| GK-129 (Q-03, QA-R3-032) | 100 rodadas × 20 compras = 2.000 tentativas, 0 duplicidades |
| Ruff (Q-14) | sem erros |

## Homologação

Continua bloqueada. A publicação do `225d61d` (07/12, 09h13) e a do `46a8b83` (07/12, 15h45) pararam no mesmo passo: "Migrações divergentes: aplique e confira as migrações antes de republicar" ([run 47817846270](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47817846270) e [run 47894324074](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47894324074)). Desde 01/12, a homologação publicou 1 de 7 vezes (a GK-19, em 03/12). Continuam bloqueados: o smoke QA-R3-033, as sessões da GK-75 e o item de homologação da DoD da GK-17, da GK-23 e da GK-49. A ação é do DevOps (Rodrigo, GK-154): aplicar a `0008_historico_pedidos.sql` no banco de homologação.

## Decisões do PO que liberam casos

Em 07/12, às 16h18, o PO registrou no Jira os critérios que faltavam desde a Planning:

| Caso | Antes | Decisão do PO | Agora |
|---|---|---|---|
| QA-R3-013 (GK-18) | BLOQUEADO: faltava a resposta para cancelar duas vezes | 409 com mensagem em português; nada muda de novo. Pedido pago também 409; de outro cliente ou inexistente, 404 | PLANEJADO |
| QA-R3-027 (GK-20) | BLOQUEADO: faltavam os filtros | Gênero, plataforma e intervalo de preço inclusivo; combinação por interseção; limpar filtros; mensagem de nenhum resultado | PLANEJADO |

As duas histórias seguem sem PR. As decisões estão nos comentários do PO; a descrição (Gherkin) dos cards ainda não foi atualizada.

**Achados do QA ao preparar os roteiros (para o Rodrigo, que implementa):**

1. Os 24 jogos da carga de demonstração são todos `PC`. O filtro de plataforma não separa nada com essa carga: o teste precisa de um jogo de outra plataforma criado só no banco de teste, e na Review o filtro vai mostrar sempre os mesmos jogos.
2. O banco não tem a extensão `unaccent`. Se a busca sem acento usar uma migração nova, ela também vai esbarrar no bloqueio da homologação.

## GK-75 — prazo das sessões

O plano (seção 4) previa: se a biblioteca não estivesse em homologação até 07/12, as sessões passariam para 09/12 ou para a Sprint 5. O prazo passou com a homologação bloqueada.

**Proposta do QA ao PO, para decidir até 08/12:**

- **Opção A (preferida pelo QA):** se a homologação for liberada até 08/12, fazer as cinco sessões em 09/12 na homologação, como no protocolo.
- **Opção B:** se não for, fazer as sessões em 09/12 no notebook do QA, com a `main` `46a8b83` rodando localmente (mesmo commit e mesmo banco nas cinco sessões). Isso precisa ficar registrado como desvio de ambiente no relatório.
- **Opção C:** passar o driver para a Sprint 5 e registrar a GK-75 como não entregue na Sprint 4.

Até a decisão, a GK-75 (3 pontos) não pode ser contada como concluída e o RQ-05 continua "Aguardando".

## Indicadores atualizados neste corte

| ID | Antes (05 e 06/12) | Agora (07/12) |
|---|---|---|
| Q-08 | 19 de 34 executados e aprovados; 4 bloqueados (013, 027, 030 e 033) | 19 de 34 executados e aprovados (56%); 2 bloqueados (030 e 033, homologação); 013 e 027 liberados |
| Q-09 | Em risco: decisões de DoR não registradas | Parcial: decisões registradas pelo PO em 07/12 nos comentários; Gherkin das descrições ainda não atualizado; "Dependências identificadas" desmarcada nas duas |
| Q-11 | 5 de 5 PRs mesclados na `main` com aprovação de outro integrante | 6 de 6 (#79, #83, #82, #81, #86 e #88). O #87 entrou pelo #82 |
| Q-12 | 5 de 5 execuções do `ci.yml` verdes na `main` | 7 de 7 (100%). Uma delas (07/12, 09h10) rodou só porque a `main` foi reenviada na correção de autoria; o código era o mesmo do `225d61d` |
| Q-07 | 0 bugs abertos | 0 bugs abertos no Jira (nenhum issue do tipo Bug na Sprint 4) |

## Correção de autoria de 07/12 e rastreabilidade dos hashes

Em 07/12, o histórico da `main` e de três branches (`claude/zealous-shannon-gj9qu3`, `feature/GK-17-biblioteca-de-chaves` e `fix/GK-23-GK-162-integrar-main`) foi reescrito. Commits feitos por sessões de IA em nome do Pedro saíam com autor "Claude". O conteúdo dos arquivos não mudou, mas 33 commits trocaram de hash. Os documentos do repositório foram atualizados para os hashes novos, inclusive os `.docx` e `.xlsx`. **Os runs do CI de 05/12 e os comentários do Jira mostram os hashes antigos.** Para conferir uma evidência antiga, use esta tabela:

| Antigo (aparece no run ou no Jira) | Novo (aparece no repositório) | O que é |
|---|---|---|
| `04870dc` | `225d61d` | `main` testada em 05/12 (GK-163, QA-R3-023, 031 e 032) |
| `fbb6109` | `736aefb` | PR #82 validado pelo Wagner (GK-172, GK-174) |
| `6a16781` | `1d60c8f` | Merge do PR #82 |
| `35325a9` | `b1336c5` | Merge do PR #81 |
| `d626b44` | `216aaeb` | Tela da biblioteca (GK-171) |
| `3dd445f` | `8312ccb` | Ajuste do menu (GK-171) |
| `2c45694` | `596124f` | Backend da biblioteca (GK-170), usado na combinação local da GK-70 |
| `8ec43a9` | `3220ba2` | PR #87 |

Não mudaram: `34124eb` (GK-19 na `main` e em homologação), `94ab68e` (PR #79), `7f55989` (PR #83) e `ab0cdd7` (PR #84). As cópias no Drive ainda citam os hashes antigos até a próxima sincronização.
