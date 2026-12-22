<!-- Cópia legível da versão nativa do Drive, 21/12/2026. -->

[Documento no Drive](https://docs.google.com/document/d/1Pvz3QL33Nh5OqpxwA-Qte-b-u_0nWsn2vCcnTabvQ5M/edit)

ATUALIZAÇÃO 21/12/2026 — Sprint 5: 14/14 cards, 33/33 SP concluídos (100%). Release 3: 65/65 SP e v0.3.0 publicada. QA final 20/20, QA-R3-051 aprovado, smoke 24/24 e regressão 437/437. Cerimônias realizadas em 21/12; encerramento administrativo previsto em 22/12.

#

#

# Relatório de Métricas R3

## *Projeto GameKeys · Gerência de Projeto · UEPB · 2026.2*

Equipe na Release 3: Wagner Tiburcio da Silva Junior (Scrum Master), Rodrigo Almeida Gomes (PO e DevOps) e Pedro Lucas Vaz de Andrade (QA)

Elaboração de Wagner Tiburcio da Silva Junior, Scrum Master. Consolidação da Sprint 4 conferida em 10/12/2026. Corte da Sprint 5 atualizado em 21/12/2026.

# **1\. Resumo**

A Sprint 4 entregou 32/32 pontos em 14 cards. Foram 24 pontos de produto e drivers, 2 de QA, 1 de DevOps, 2 de planejamento da Release 3 e 3 de gestão. Na Review de 09/12 às 7h, estavam concluídos 27/32 pontos (84,4%). Na conferência de 10/12, os 14 cards estavam concluídos no Jira, e o [quadro](https://pedrolucas0721.atlassian.net/jira/software/projects/GK/boards/34/backlog) ainda mostrava a Sprint 4 como ativa.

Na Sprint 5, o Jira confirma 14 cards principais e 33 pontos planejados. No corte de 21/12, os 14 cards e 33 pontos estão concluídos (100%). A Release 3 soma 65 pontos (32 na Sprint 4 e 33 na Sprint 5), todos concluídos (100%). As subtarefas não têm pontos próprios. A Sprint 5 permanece ativa no Jira até o encerramento pelo Scrum Master.

# **2\. Velocity**

| Sprint | Planejados | Concluídos | % | Observação |
| :---- | :---- | :---- | :---- | :---- |
| Sprint 1 (histórico) | 28 | 28 | 100% | Referência de R1. |
| Sprint 2 (histórico) | 35 | 35 | 100% | Referência de R2. |
| Sprint 3 (histórico) | 28 | 28 | 100% | Contagem histórica, não teste novo. |
| Sprint 4 | 32 | 32 | 100% | Resultado das entregas conferido em 10/12. |
| Sprint 5 | 33 | 33 | 100% | 14/14 cards principais e 33/33 SP concluídos em 21/12. Velocity da Sprint 5: 33 SP. |
| R3, recorte S4 | 32 | 32 | 100% | Não representa o escopo final da release. |
| R3, corte S4 \+ S5 | 65 | 65 | 100% | 32 pontos da S4 e 33 da S5. Release 3: 65/65 SP (100%). |

# **3\. Burndown da Sprint 4**

O saldo real permaneceu em 32 pontos até 07/12 e caiu a 5 em 08/12. A Review de 09/12 registrou esses cinco pontos ainda em aberto. As últimas transições de gestão zeraram o saldo na mesma manhã.

| Data | Concluídos no dia | Restantes | Ideal |
| :---- | :---- | :---- | :---- |
| 01/12 | Nenhum | 32 | 28 |
| 02/12 | Nenhum | 32 | 24 |
| 03/12 | Nenhum até 10h24 | 32 | 20 |
| 04/12 | Nenhum | 32 | 16 |
| 07/12 | Nenhum | 32 | 12 |
| 08/12 | 27 pontos | 5 | 8 |
| 09/12 | 5 pontos após a Review | 0 | 4 |
| 10/12 | Nenhum. Saldo conferido no [Jira](https://pedrolucas0721.atlassian.net/jira/software/projects/GK/boards/34/backlog). | 0 | 0 |

# **4\. Burndown da Sprint 5**

A Sprint 5 começou em 15/12 às 15h01 (Fortaleza). O histórico das 14 histórias e drivers, de 15 a 21/12, confirma as transições para Concluído em 21/12. Todos os 33 SP foram entregues nessa data; saldo real zero. Linha ideal linear de 33 na abertura a 0 no término previsto (22/12), arredondada a duas casas. A sprint continua ativa até encerramento pelo SM.

| Data | Concluídas no dia | Pontos restantes | Ideal |
| :---- | :---- | :---- | :---- |
| 15/12 | 0 | 33 | 33,00 |
| 16/12 | 0 | 33 | 28,29 |
| 17/12 | 0 | 33 | 23,57 |
| 18/12 | 0 | 33 | 18,86 |
| 19/12 | 0 | 33 | 14,14 |
| 20/12 | 0 | 33 | 9,43 |
| 21/12 | 33 | 0 | 4,71 |

# **5\. Impedimentos**

I-S4-01 permanece aberto. O registro central esteve acessível para leitura; nova tentativa de edição em 21/12 retornou 403\. O adendo disponível no Acompanhamento e no Git será incluído quando o proprietário liberar a edição.

| Ocorrência local | Registro | Contorno técnico | Recorrente? |
| :---- | :---- | :---- | :---- |
| Cypress local sem binário | 02/12; R08, [GK-181](https://pedrolucas0721.atlassian.net/browse/GK-181) | CI executou os cenários em 02/12. Posteriormente, o QA executou os testes de tela no Edge local. | A acompanhar |
| Conflitos de integração local | 02/12; R10, GK-181 | A integração definitiva entrou na main pelos PRs \#87 e \#82. A versão publicada passou no smoke. | Contornado |

Conta administrativa de QA e dados de teste desativados/limpos após validação. Release v0.3.0 publicada em homologação e smoke 24/24. Cache Jira–GitHub é risco residual. PR \#122 de planilhas aprovado por dois integrantes, CI verde e integrado em 82c6aa7 às 22h25 de 21/12. A configuração do Vercel segue como melhoria da R4.

# **6\. Indicadores finais da Release 3**

| Indicador | Sprint 4 | Sprint 5 | Fonte |
| :---- | :---- | :---- | :---- |
| Estabilidade do escopo | 14 cards e 32 pontos confirmados na Planning. O histórico do recorte não mostra mudança de escopo. | 14 cards e 33 SP no início e no corte final; Q-10: variação 0% em pontos. Q-13: desvio 0% (33/33 SP). PR \#107 foi um incremento fora dos cards planejados, aceito pelo PO. | Planning, histórico do Jira e PR \#107. |
| Bugs críticos ou altos em aberto | 0 bugs críticos ou altos abertos. [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189) é de prioridade média. | 0 altos ou críticos em aberto. [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189) média. | JQL de bugs não concluídos. |
| PRs mesclados com revisão independente | Q-11 do corte de QA de 08/12 pela manhã: 9/9. Apuração final ao encerrar a sprint. | 13/13 PRs revisados no recorte do Relatório Final v0.6. PR \#122, no ciclo documental posterior, aprovado e integrado. | Relatório Final v0.6 e GitHub. |
| CI verde na main | A amostra de QA registrou 10/10 execuções aprovadas. O [CI da main](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/48306405451) em 245b1333 também foi aprovado. | 12/12 verificações do CI da main aprovadas no corte de 21/12 (run \#48). | Corte de QA e homologação R3 (21/12). |
| Histórias com aceite do PO registrado | Oito cards de produto aceitos formalmente. Total de 24 pontos de produto. | 6/6 entregas de produto/driver (GK-21, 22, 50, 51, 74, 189\) aceitas; 18 SP. Todos os cards principais concluídos. | Comentários de aceite do PO no Jira. |
| Compra sem ajuda em até 300 s (Q-05) | 4/5 sem ajuda em até 300 s. Média de 224,2 s. Meta atingida. | Q-05 preservada da Sprint 4 (4/5). GK-189 com reteste aprovado nos três aparelhos (QA-R3-051). | [GK-175](https://pedrolucas0721.atlassian.net/browse/GK-175), [GK-176](https://pedrolucas0721.atlassian.net/browse/GK-176) e [PR \#95](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/95). |

# **7\. Situação da consolidação da release**

| Item | Responsável | Situação no corte |
| :---- | :---- | :---- |
| Acompanhamento e burndown S4 | Wagner (SM) | Burndown e resultados conferidos no Jira e no [Acompanhamento](https://docs.google.com/document/d/1dnJtUIsGdtrfEzQE59f_-gBvbER_oQbhG32hsmRUJ7w/edit). |
| Impedimentos e melhorias | Wagner (SM) | [Retrospectiva](https://docs.google.com/document/d/1Ta9MnN6QKAApfRMMHa7BCLmUwliqkNRF6SvET61Ja4E/edit) em 09/12 com três ações confirmadas. Publicação do adendo depende de acesso. |
| QA e evidências independentes | Pedro (QA) | Q-08 em 34/34 casos aprovados. [GK-155](https://pedrolucas0721.atlassian.net/browse/GK-155) concluída. |
| Homologação e aceite | Rodrigo (PO/DevOps) | GK-154 concluída. [CI](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/48306405451) e [homologação](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/48306998721) aprovados em 245b1333. Smoke independente 25/25 em ad76e77. |
| Consolidação e encerramento | Equipe | [Review](https://docs.google.com/document/d/1j5K4CcgdHeL0Xgp8rvVXoY77CSl5wf__Ncpmj5iIbVM/edit) e [Retrospectiva](https://docs.google.com/document/d/1Ta9MnN6QKAApfRMMHa7BCLmUwliqkNRF6SvET61Ja4E/edit) realizadas em 09/12. Release 3 prevista para 22/12. |

Sprint 5: 14/14 cards e 33/33 SP; R3: 65/65 pontos. QA: matriz 20/20, regressão 437/437, smoke 24/24, reteste QA-R3-051 aprovado, 13/13 PRs revisados e CI 12/12 no recorte do parecer v0.6. Release R3 v0.3.0 publicada e vinculada no Jira. Review e Retrospectiva realizadas em 21/12; sprint ativa até o encerramento manual.

# **8\. Leitura para a próxima release**

A média das Sprints 1–3 foi de 30,3 pontos. Com 32 SP na Sprint 4 e 33 SP na Sprint 5, a média das cinco sprints é 31,2 SP. A Sprint 5 entregou 33/33 SP; o registro administrativo da sprint segue ativo até o encerramento manual.

# **9\. Rastreabilidade e limites desta consolidação**

Consolidação do SM em 21/12/2026. Fontes: Jira (histórico dos 14 cards), planejamento confirmado em 15/12, GitHub, Relatório Final v0.6 e homologação. Q-09: 12/12 histórias com Gherkin antes da abertura, verificadas nas descrições históricas; driver e bug também possuíam critérios. Q-10 e Q-13: 0%. Velocity 33 SP e burndown real 0\. R3 65/65 SP. Sprint ativa até o encerramento manual em 22/12.
