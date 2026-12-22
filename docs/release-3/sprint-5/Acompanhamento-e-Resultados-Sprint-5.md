<!-- Cópia legível da versão nativa do Drive, 21/12/2026. -->

[Documento no Drive](https://docs.google.com/document/d/1-stKNAXT62geVKOiGOXzQV8vlLp-YTHgjFFnAYg0ryU/edit)

ATUALIZAÇÃO 21/12/2026 — 14/14 cards principais, 33/33 SP aceitos, saldo 0\. Release 3 v0.3.0 publicada; QA final 20/20, smoke 24/24, regressão 437/437 e reteste mobile aprovado. Review e Retrospectiva realizadas em 21/12. A Sprint segue ativa para o encerramento manual em 22/12.

#

# **Acompanhamento e Resultados \- Sprint 5**

## *Projeto GameKeys, Gerência de Projeto, UEPB 2026.2*

Equipe na Release 3: Wagner Tiburcio da Silva Junior (Scrum Master), Rodrigo Almeida Gomes (PO e DevOps) e Pedro Lucas Vaz de Andrade (QA)

Acompanhamento de 15 a 21/12/2026. A Sprint 5 começou em 15/12 às 15h01 e tem término previsto em 22/12 às 23h30 (Fortaleza). Escopo inicial e entregue: 14 cards principais, 33 pontos.

# **1\. Visão da sprint**

| Situação | Itens | Pts. | Descrição |
| :---- | :---: | :---: | :---- |
| Planejado | 14 | 33 | Escopo autorizado em 13/12 |
| Entregue | 14 | 33 | 14 cards concluídos no Jira em 21/12, com aceite do PO. |
| Pendente | 0 | 0 | Saldo zero de pontos. Encerramento administrativo previsto para 22/12. |

# **2\. Burndown**

O saldo real deriva das transições de status dos 14 cards principais do Jira. A referência ideal é linear de 33 SP na abertura (15/12) a 0 no término previsto (22/12), arredondada a duas casas. Até 20/12, 33 SP permaneciam em aberto; os 33 foram concluídos em 21/12. Subtarefas não somam pontos.

| Data | Ideal | Real | Observação |
| :---- | :---: | :---: | :---- |
| 15/12 | 33,00 SP | 33 SP | Planning e abertura; 14 cards. |
| 16/12 | 28,29 SP | 33 SP | 14 cards em aberto; 0 pontos concluídos. |
| 17/12 | 23,57 SP | 33 SP | API integrada e tela em revisão. |
| 18/12 | 18,86 SP | 33 SP | Lote integrado e validado; três subtarefas concluídas. |
| 19/12 | 14,14 SP | 33 SP | QA independente avançou; nenhum card principal concluído. |
| 20/12 | 9,43 SP | 33 SP | Smoke 24/24; aceites em revisão. |
| 21/12 | 4,71 SP | 0 SP | 14/14 cards concluídos, 33 SP entregues. |
| 22/12 | 0 SP | — | Marco planejado de encerramento manual. |
| — | — | — | — |

# **3\. Situação das histórias**

| Chave | Entrega | Pts. | Situação | Resultado ou encaminhamento |
| :---- | :---- | :---: | :---- | :---- |
| [GK-21](https://pedrolucas0721.atlassian.net/browse/GK-21) | Cadastrar e editar jogos | 5 | Concluído | QA GK-200 concluído; cadastro, edição e desativação homologados e aceitos. PRs \#106 e \#108. |
| [GK-50](https://pedrolucas0721.atlassian.net/browse/GK-50) | Rotas de administrador protegidas | 2 | Concluído | GK-201 e GK-202 concluídas; matriz de autorização aprovada e aceite PO. |
| [GK-22](https://pedrolucas0721.atlassian.net/browse/GK-22) | Cadastrar chaves em lote | 3 | Concluído | GK-204 validou interface, duplicidades e sincronização; PR \#104 integrado e aceito. |
| [GK-51](https://pedrolucas0721.atlassian.net/browse/GK-51) | Lote tudo ou nada | 3 | Concluído | GK-206 validou recusa integral, rollback e concorrência; PR \#104 integrado e aceito. |
| [GK-74](https://pedrolucas0721.atlassian.net/browse/GK-74) | Driver de lote atômico | 3 | Concluído | 500/500 chaves válidas (0,247 s); duplicidade linha 250 (0,183 s), 0 novas chaves, estoque igual. QA e PO aprovados. |
| [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189) | Investigar pagamento mobile | 2 | Concluído | GK-189 retestada nos três aparelhos (QA-R3-051), aceite do PO e PRs \#115/\#116 integrados. |
| [GK-190](https://pedrolucas0721.atlassian.net/browse/GK-190) | Reunião da Equipe \- Sprint 5 | 1 | Concluído | Planning 15/12; Review e Retrospectiva realizadas em 21/12. Atas consolidadas. |
| [GK-191](https://pedrolucas0721.atlassian.net/browse/GK-191) | Resultados e métricas da Sprint 5 | 1 | Concluído | 33/33 SP; burndown 0; R3 65/65 SP. Consolidação atualizada. |
| [GK-192](https://pedrolucas0721.atlassian.net/browse/GK-192) | Impedimentos e ações da Retrospectiva \- Sprint 5 | 1 | Concluído | Riscos tratados e encaminhamentos da Retrospectiva registrados. I-S4-01 permanece aberto; sem permissão de edição. |
| [GK-193](https://pedrolucas0721.atlassian.net/browse/GK-193) | Fechamento e Release Notes da Release 3 | 3 | Concluído | Release Notes e plano R3 publicados; v0.3.0 vinculada à versão Jira 10002\. |
| [GK-194](https://pedrolucas0721.atlassian.net/browse/GK-194) | Pipeline e homologação \- Sprint 5 | 2 | Concluído | CI e homologação aprovados; smoke 24/24. Conta de teste desativada. |
| [GK-195](https://pedrolucas0721.atlassian.net/browse/GK-195) | Planejamento e execução de QA \- Sprint 5 | 2 | Concluído | Matriz final 20/20 e regressão 437/437; QA aceito. |
| [GK-196](https://pedrolucas0721.atlassian.net/browse/GK-196) | Relatório final de qualidade e DoD \- Release 3 | 2 | Concluído | Relatório final v0.6 aceito com ressalvas. PR \#117 e planilhas \#122 integrados. |
| [GK-197](https://pedrolucas0721.atlassian.net/browse/GK-197) | Integração Jira-GitHub e publicação das Release Notes | 3 | Concluído | Integração Jira–GitHub validada; Release Notes vinculadas. Ressalva de cache registrada. |

# **4\. Evidências**

| Evidência | Resultado | Observação |
| :---- | :---- | :---- |
| [Quadro da Sprint 5](https://pedrolucas0721.atlassian.net/jira/software/projects/GK/boards/34/backlog) | 33/33 SP; 14/14 cards | [Histórico de transições](https://pedrolucas0721.atlassian.net/browse/GK-191): 33 SP concluídos em 21/12. |
| [PR \#104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104) | Merge e CI verde na main | [PR \#104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104) integrado. Main 22d798a com [CI](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50387161651) e [homologação](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50387717006) verdes. Rota definitiva confirmada na GK-51. |
| [PR \#106](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/106) | Merge e [CI da main](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50058234082) verde | Integração em 17/12 às 09h57, horário de Fortaleza, no merge fa040e3. [QA independente](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/docs/GK-195-qa-sprint-5/docs/release-3/sprint-5/testes/REGISTRO-QA-2026-12-17.md) aprovou 7 de 7 casos da API. |
| [PR \#108](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/108) | Merge, [CI da main](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50198677184) e [homologação](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50199053545) verdes | PR \#108 integrado em 17/12 às 22h09 (merge 8a0f516). [QA aprovou](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/docs/GK-195-qa-sprint-5/docs/release-3/sprint-5/testes/REGISTRO-QA-2026-12-17.md) 21 verificações locais. API, site e saúde do banco confirmados na [versão publicada](https://gamekeys-web.vercel.app/versao.json). |
| [GK-201](https://pedrolucas0721.atlassian.net/browse/GK-201), [GK-204](https://pedrolucas0721.atlassian.net/browse/GK-204) e [GK-206](https://pedrolucas0721.atlassian.net/browse/GK-206) | 6/6 casos do lote, 5/5 no navegador, 19/19 regressão focada e 30 chamadas de autorização. | PostgreSQL 18.7, interface e API reais no commit 22d798a. Base de teste descartada. Resultados e evidências no [Plano de Qualidade](https://docs.google.com/document/d/1_zLFxqTxFJkimlQasha9gq07ka9gVvY3Zn1Geyss2cY/edit). |

# **5\. Impedimentos e riscos acompanhados**

Conferir a situação do impedimento herdado I-S4-01 antes de considerá-lo resolvido. Demais ocorrências devem ter responsável, ação, prazo e evidência de solução.

| Ref. | Risco e ação | Responsável | Data | Situação e prazo |
| :---- | :---- | :---- | :---: | :---- |
| [GK-199](https://pedrolucas0721.atlassian.net/browse/GK-199) | A API integrou a main pelo [PR \#106](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/106). A dependência de base para abrir o PR da tela foi resolvida. | WAGNER TIBURCIO DA SILVA JUNIOR (SM) acompanha a revisão. | 16/12/2026 | Resolvido em 17/12 às 09h57. O PR da tela \#108 também foi integrado no mesmo dia. |
| [GK-204](https://pedrolucas0721.atlassian.net/browse/GK-204) / [GK-206](https://pedrolucas0721.atlassian.net/browse/GK-206) | Versão definitiva do lote confirmada na GK-51; PR \#104 integrado e QA independente reaplicado na main 22d798a. | Autor do PR confirmou a versão. Wagner executou a validação independente. | 16/12/2026 | Resolvido em 18/12. GK-204 e GK-206 concluídas com todos os cenários aprovados. |
| [I-S4-01](https://pedrolucas0721.atlassian.net/browse/GK-181) | [Registro central](https://docs.google.com/document/d/1oSEonzAulY87ssaz6TzGdNFTCswyxCbSTtn1_LtVj8g/edit) acessível para leitura. O Drive retornou 403 na verificação de escrita. Solicitar edição ao proprietário e publicar o adendo da Sprint 4\. | WAGNER TIBURCIO DA SILVA JUNIOR (SM) acompanha o acesso. | 16/12/2026 | Em aberto desde 03/12. Nova tentativa em 21/12 retornou 403; registro local preservado. Responsável de acesso: proprietário do arquivo. |
| [PR \#108](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/108) | Revisão independente e integração da tela concluídas via [PR \#108](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/108). | SM acompanha. Equipe revisa. | 17/12/2026 | Resolvido em 17/12 às 22h09. CI e [publicação homologados](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50199053545). |
| GK-200 / GK-202 | Conta administrativa de teste viabilizada para QA e smoke; conta e dados temporários desativados/limpos após validação. | PO/DevOps viabiliza a conta; QA valida. | 17/12/2026 | Resolvido. GK-200/GK-202 concluídas, smoke QA-R3-052 24/24. |
| PR \#121 / \#122 | Previews Vercel ignorados nas branches docs/\*. Em \#122 dois checks aguardavam execução antes do merge. | Pedro (titular Vercel), DevOps/SM. | 21/12/2026 | PR \#122 aprovado e integrado às 22h25 de 21/12 (82c6aa7). A configuração de checks permanece como ação da próxima release. |

# **6\. Ações da Retrospectiva da Sprint 4**

| Ação | Responsável | Situação no acompanhamento | Evidência |
| :---- | :---- | :---- | :---- |
| Validar QA e registrar o aceite do PO em até dois dias úteis após cada merge. | QA da entrega e PO. O SM acompanha. | GK-204/GK-206 validadas 18/12; QA de jogos e autorização confirmado e aceites registrados em 21/12. Acompanhar o intervalo de dias úteis por merge. | PRs \#104/\#106/\#108 e Jira. |
| Concentrar publicações na primeira metade da sprint e ensaiar antes da Review. | DevOps | Publicações e smoke final antes do encerramento. Dependência do titular Vercel ficou registrada como melhoria da R4. | [Roteiro da Review](https://docs.google.com/document/d/1vGaL2AQ2UguggF1OSKoXnQM4KwtfYEF-Fn9gjK8CLFM/edit) e [GK-194](https://pedrolucas0721.atlassian.net/browse/GK-194) |
| Atualizar o Drive antes de sincronizar as cópias no Git. | WAGNER TIBURCIO DA SILVA JUNIOR (SM) | Documentos do Drive consolidados em 21/12. Cópias Git são sincronizadas pelo PR documental da Sprint 5\. | [Pasta da Sprint 5](https://drive.google.com/drive/folders/1oVCDWW1cuWwKn5j5KKDoTU6oa6TpCbiJ) e [GK-216](https://pedrolucas0721.atlassian.net/browse/GK-216) |

# **7\. Próximos passos**

| Responsável | Próximo passo | Marco |
| :---- | :---- | :---- |
| QA de jogos e PO | QA e aceites concluídos; PR \#122 integrado. Evidências das planilhas e relatório QA consolidadas. | Antes do encerramento manual da sprint. |
| QA independente e PO | GK-204 e GK-206 concluídas; aceites GK-22/GK-51 registrados pelo PO. | Validação 18/12 e aceite 21/12. |
| WAGNER TIBURCIO DA SILVA JUNIOR (SM) | Consolidar atas, métricas e impedimentos; publicar PR documental e atualizar subtarefas. | 21/12; encerramento manual em 22/12. |
| PO/DevOps e SM da R4 | Acompanhar ações de publicação, Jira–GitHub, dispositivos de reteste e DoR da Sprint 6\. | Conforme ata da Retrospectiva. |
| Proprietário do Registro de Riscos | Viabilizar edição do registro central; adendo disponível no acompanhamento e no Git. | I-S4-01 antes da próxima consolidação. |

# **8\. Review e Retrospectiva**

Review e Retrospectiva realizadas em 21/12/2026, confirmadas pelo Scrum Master. As atas registram os aceites do PO, os resultados e os encaminhamentos. A Sprint 5 permanece ativa até o encerramento manual em 22/12.

# **9\. Verificação do fechamento**

Conferência de 21/12: escopo 33/33 SP e 14/14 cards, QA independente, aceites, CI e homologação aprovados. Q-10: 0% de alteração do escopo em pontos (mesmos cards e estimativas da Planning); Q-13: 0% de desvio (33 planejados e 33 concluídos). PR \#107 acrescentou motion design fora dos cards planejados, aceito pelo PO como parte da release sem alterar os pontos do quadro.

## **10\. Atualização de 18/12**

PR \#104: aprovado por Wagner, integrado à main (a0e8a38); CI \#523 concluído com sucesso. Medição oficial da GK-74 pendente até confirmar publicação em homologação.

PR \#105: aprovado por Wagner e Rodrigo, integrado (22d798a); CI \#526 concluído com sucesso. Conta administrativa de teste segue pendente para QA-R3-052 e validações GK-200/GK-202.

PR \#107: integrado (b058566) e descrito no PR como fora do escopo planejado da Sprint. Registrar a decisão de escopo do PO na Review.

Review e Retrospectiva previstas para 22/12. Preencher a DoD após a verificação item a item na Review.

## **11\. Atualização de 20/12/2026**

PR \#109 foi fechado e substituído pelo \#110, aberto contra a main 22d798a. O CI \#533 passou; revisão independente ainda pendente. A alteração continua restrita ao roteiro QA-R3-052.

Na planilha QA, o smoke oficial permanece pendente para 21/12 e depende da conta administrativa de teste. O painel Desenvolvimento do Jira segue sem integração automática; os links manuais não comprovam sincronização

## **12\. Atualização de 20/12/2026 — corte após a aprovação dos PRs**

Jira, corte de 20/12: 14 cards e 33 SP planejados; três cards em revisão e nenhum em Concluído. O board registra 0 SP aceitos e 33 restantes neste corte. Burndown e velocity finais ficam para depois dos aceites na Review.

QA, corte de 19/12: 14/20 casos na matriz; Q-11 8/8, Q-12 7/7, casos de lote 042 a 047 em 6/6, Cypress 5/5 e regressão local 437/437 na main 22d798a.

Rodrigo aprovou os PRs \#110 e \#111, integrados em 66843e5 e 53e3fc9. CI da main passou no run \#538 para 53e3fc9. O código de produto em homologação permanece 22d798a, publicado no run \#40. Os registros de QA não substituem o smoke oficial nem a medição GK-74, que dependem da conta administrativa de teste.

A homologação continua em 22d798a, publicada no run \#40. O smoke oficial e a medição oficial da GK-74 dependem da conta administrativa de teste. Review e Retrospectiva seguem previstas para 22/12..

## **Atualização de 20/12/2026 — PO**

Homologação publicada no commit 53e3fc9 (run \#42); CI \#538 aprovado. QA-R3-052 passou em 24/24. Evidência: https\://drive.google.com/file/d/13pIbdKh1FfY0sUqUFuLVyUnhkrxfErlv/view?usp=drivesdk

GK-74: lote válido com 500/500 em 0,247 s; duplicidade na linha 250 retornou 409 em 0,183 s, com zero inserções e estoque 500→500. Evidência: https\://drive.google.com/file/d/1TmEF6LRpy5UJekiExYoPhdfUUPS4zunJ/view?usp=drivesdk

A matriz geral de QA permanece em 14/20; a revisão independente do resultado da GK-74 e o parecer final de QA ainda estão pendentes. Aceites do PO, métricas finais e repriorização ficam para a Review. Sprint 5 permanece aberta.

Quadro Jira — corte de 20/12: 14 cards e 33 SP planejados; GK-21, GK-22, GK-50 e GK-51 estão em Review. O board registra 0 SP aceitos e 33 restantes. QA-R3-053 confirmou o vínculo automático do PR \#112 à GK-197 antes do merge; CI \#545 concluiu com sucesso no commit documental a9d397f. GK-22, GK-51 e GK-196 ainda não aparecem na busca de desenvolvimento do Jira. Burndown, velocity e aceites finais ficam para a Review. Sprint 5 permanece aberta.

## **Atualização de 21/12/2026 — corte após aceite do PO**

Com os aceites de GK-21 (5 SP), GK-22 (3 SP), GK-50 (2 SP), GK-51 (3 SP) e GK-74 (3 SP), o Jira registra 16/33 SP concluídos em 5 cards. Restam 17 SP em 9 cards; nenhum card está em revisão. O corte é parcial: cerimônias, GK-189, histórias de documentação/gestão e métricas finais de burndown e velocity seguem para a Review de 22/12.

## **Atualização de 21/12/2026 — [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189)**

O [PR \#115](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/115) foi mesclado e os previews do web e da API foram publicados. A GK-189 passou para Em revisão e aguarda reteste independente QA-R3-051 pelo Pedro. O corte permanece em 16/33 SP concluídos (5 cards) e 17 SP em 9 cards pendentes; agora há um card em revisão. Não contar a GK-189 como concluída até o registro do QA

## **Atualização de 21/12/2026 — após o reteste QA-R3-051**

O QA-R3-051 passou na homologação 2b18bc8 nos três aparelhos: botão com 48 px e visível sem rolagem. GK-189 aceita e concluída. GK-21, GK-22, GK-50, GK-51 e GK-74 também estão aceitas; total do Jira: 18/33 SP em 6 cards concluídos, 15 SP em 8 cards pendentes. A matriz fechou em 20/20. Q-11: 15/15 PRs da Sprint 5 aprovados; Q-12: 14/14 commits da main com CI verde. O smoke QA-R3-052 passou 24/24 e a regressão 437/437. Evidências: \[QA-R3-051 e DoD\](https\://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/116), \[relatório final v0.6\](https\://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/117), \[smoke\](https\://drive.google.com/file/d/13pIbdKh1FfY0sUqUFuLVyUnhkrxfErlv/view?usp=drivesdk). Sprint segue aberta; sem encerramento registrado.

## **Atualização do PO em 21/12/2026**

14/14 cards e 33/33 SP concluídos; não há item pendente para devolver ao backlog.

Velocity da Sprint 5: 33 SP; saldo real do burndown: 0\.

QA final: matriz 20/20, QA-R3-051 aprovado, smoke 24/24, regressão 437/437 e 13/13 PRs revisados.

Release 3 v0.3.0 publicada e vinculada à versão Jira 10002\. Homologação run \#48 e CI da main 12/12 aprovados.

Backlog R4: GK-53, GK-54, GK-52, GK-24, GK-25, GK-26, GK-55, GK-27 e GK-28. DoR de GK-53/54/55 refinada; estimativas e capacidade serão confirmadas no Planning Poker.

PR \#112 aparece no card GK-197; cache do painel continua desatualizado. Ressalva não bloqueia a publicação.

Review e Retrospectiva realizadas em 21/12, confirmadas pelo Scrum Master. A sprint permanece ativa até o encerramento manual em 22/12.

No card GK-197, o painel Desenvolvimento exibe o PR \#112. A ressalva de cache permanece registrada. As Release Notes R3 foram publicadas em v0.3.0 e vinculadas à versão Jira 10002; aceite do PO registrado. A ressalva não bloqueia a publicação.
