# Verificação da DoD pelo QA — Sprint 5

## GameKeys \| Release 3 \| Sprint 5 \| QA: Pedro Lucas Vaz de Andrade \| Cards GK-195 (GK-222) e GK-196 (GK-223) \| Corte de 21/12/2026 (parecer do QA)

O QA confere cada item da DoD das entregas de produto e drivers da Sprint 5, com a evidência que o comprova. Segue a regra do [Plano de QA da Sprint 5](Plano-QA-Sprint-5.md), seção 5: nada é marcado por promessa ou com resultado de outra versão.

- O aceite e a decisão de mover para Concluído são do PO (Rodrigo).
- Este documento só diz o que está comprovado.
- Nas entregas de autoria do Pedro (GK-22 e GK-51), a validação conta só com o Wagner (GK-204 e GK-206). O QA não marca a própria entrega como validada.

Legenda: **OK** comprovado; **PARCIAL** comprovado fora da versão integrada; **FALTA** não atendido no corte; **N/A** não se aplica.

**Versão de aceite (candidata):** `main` em `2b18bc8` (21/12), com CI [#558](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50850647433) e homologação [#45](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50851250390) verdes. Desde `22d798a` (18/12), o único código de produto que mudou foi o ajuste da GK-189 ([PR #115](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/115): `Pedido.tsx` e `styles.css`). O resto foi documentação e roteiros de QA.

## Resumo (21/12, 15h30)

| Chave | Pts | Jira (20/12) | PR revisado e integrado | Critérios validados | Testes | CI | Homologação | Documentação | Aceite PO | DoD da entrega |
|---|---|---|---|---|---|---|---|---|---|---|
| [GK-21 Jogos](https://pedrolucas0721.atlassian.net/browse/GK-21) | 5 | Em revisão | OK: [#106](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/106) e [#108](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/108), aprovados pelo Pedro | OK: QA-R3-035 a 038 na `main`; fluxo de administrador na homologação pelo smoke (052) | OK (437/437 em `a9d397f`; CI #558 verde em `2b18bc8`; Cypress no CI) | OK ([#545](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50684199266)) | OK: smoke 24/24 em `53e3fc9` | OK (contrato GK-21/GK-50) | FALTA | Atendida pelo QA; falta o aceite |
| [GK-50 Rotas admin](https://pedrolucas0721.atlassian.net/browse/GK-50) | 2 | Em revisão | OK: [#106](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/106) | OK: QA-R3-039 a 041 (3/3, com a rota do lote) | OK | OK | OK: 401, 403 e administrador no smoke | OK | FALTA | Atendida pelo QA; falta o aceite |
| [GK-22 Interface do lote](https://pedrolucas0721.atlassian.net/browse/GK-22) | 3 | Em revisão | OK: [#104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104), aprovado pelo Wagner | OK: QA-R3-042 e 043 validados pelo Wagner ([GK-204](https://pedrolucas0721.atlassian.net/browse/GK-204)) | OK (Cypress 5/5) | OK | OK: lote de 3 chaves no smoke e medição da GK-74 | OK (contrato e README) | FALTA | Atendida pela validação independente; falta o aceite |
| [GK-51 Lote atômico](https://pedrolucas0721.atlassian.net/browse/GK-51) | 3 | Em revisão | OK: [#104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104) | OK: QA-R3-044 a 047 validados pelo Wagner ([GK-206](https://pedrolucas0721.atlassian.net/browse/GK-206)) | OK (19/19 do Wagner; 437/437) | OK | OK: casos A e B da GK-74 | OK | FALTA | Atendida pela validação independente; falta o aceite |
| [GK-74 Driver do lote](https://pedrolucas0721.atlassian.net/browse/GK-74) | 3 | Em andamento | N/A (medição) | OK: medição do Rodrigo ([GK-207](https://pedrolucas0721.atlassian.net/browse/GK-207)) em `53e3fc9` na homologação, revisada pelo Pedro ([GK-208](https://pedrolucas0721.atlassian.net/browse/GK-208)): 048 e 049 aprovados; C, D e E repetidos em ambiente isolado (7/7) | N/A | N/A | OK | OK ([protocolo](https://docs.google.com/document/d/1B996g5vDRLbsYpT43BOx8P3Rt90QYOFNH1TP_t4kifM/edit), [revisão](GK-208-conferencia-53e3fc9-2026-12-20.json)) | FALTA | Atendida pelo QA; falta o aceite |
| [GK-189 Pagamento no celular](https://pedrolucas0721.atlassian.net/browse/GK-189) | 2 | Pronto para a Sprint (aceite do PO com ressalva, 21/12) | OK: [#115](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/115), aprovado pelo Rodrigo (reaplica o #114 dele) | OK: QA-R3-050 reproduzido em 15/12; QA-R3-051 reprovado em `e7e8f50` (sem ajuste) e aprovado em `2b18bc8` na homologação (botão visível sem rolar, 48 px, nos 3 aparelhos) | OK (Cypress `checkout-real` no CI #558) | OK ([#558](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50850647433)) | OK: `2b18bc8` publicada | OK ([registro 21/12](REGISTRO-QA-2026-12-21.md)) | PARCIAL: aceite com ressalva antes do reteste | Atendida pelo QA; o PO confirma o aceite com o reteste aprovado |

**Leitura em 20/12:**
- As quatro histórias de produto (GK-21, GK-50, GK-22 e GK-51, 13 pontos) e o driver GK-74 cumprem, pelo QA, todos os itens da DoD até a homologação. Falta só o aceite do PO.
- A GK-189 foi ajustada pelo PR #115 e passou no reteste QA-R3-051 em 21/12.
- Evidências: [Registro de QA 20/12](REGISTRO-QA-2026-12-20.md), seções 5 a 11.

## Parecer de QA (20/12/2026, 20h; atualizado em 21/12, 15h30, Fortaleza)

**Parecer: APROVADO COM RESSALVAS para a Review da Sprint 5, na versão `2b18bc8`.**

**Fundamentos:**
- **Matriz:** 20 de 20 casos executados. São 18 aprovados, 1 aprovado com ressalva (053) e 1 de reprodução (050), resolvido pelo 051.
- **Driver GK-74:** atendido, com revisão independente (GK-208).
- **Smoke da homologação:** 24 de 24.
- **Regressão final:** 437 de 437, com build e CI verdes.
- **Indicadores:**
  - Q-07: 0 defeitos críticos ou altos abertos;
  - Q-11: 13 de 13 PRs revisados por outro integrante;
  - Q-12: 12 de 12 commits da `main` com CI verde.

**Ressalvas (nenhuma bloqueia as histórias da sprint):**
1. **GK-189:** resolvida em 21/12. O PR #115 foi mesclado, e o QA-R3-051 foi aprovado na homologação `2b18bc8`.
2. **QA-R3-053:** os vínculos novos entre Jira e GitHub funcionam, mas a GK-22, a GK-51 e a GK-196 não mostram o histórico. Basta reiniciar a sincronização do histórico no app.
3. **Observações O-1 e O-4:** de baixa severidade, mantidas sem card por decisão registrada em 18/12.
4. **Evidências a completar:** anexar a saída do smoke (052).
5. **Limpeza da homologação:** concluída em 20/12. A conta de administrador de teste e as contas do smoke foram desativadas, e o login da conta de teste responde 401. Os jogos de teste ficaram inativos.

O aceite de cada história e do driver é do PO, na Review. O QA não move histórias nem o driver para Concluído; só a própria subtarefa de revisão (GK-208).

**Nota sobre a GK-51:** em 16/12 às 15h56, um comentário feito na conta do Pedro descreve outra implementação: branch `feature/GK-51-cadastro-chaves-lote-tudo-ou-nada`, commit `4ec3ca3`, "ainda local, sem PR", rota `POST /administracao/jogos/{jogo_id}/chaves`. O mesmo comentário moveu o card de "Em revisão" para "Em andamento". Esse branch não existe no GitHub em 17/12. A implementação em revisão é a do PR #104 (`/chaves/lote`). Este documento considera só o #104, até a equipe decidir. **Atualização de 18/12:** por decisão do Pedro, a GK-51 voltou para "Em revisão". A implementação válida é a do PR #104, e o branch local de 16/12 não segue.

## Itens fora das histórias

| Item | Situação em 20/12 | Evidência |
|---|---|---|
| Rastreabilidade Jira–GitHub ([GK-197](https://pedrolucas0721.atlassian.net/browse/GK-197)) | OK com ressalva: o GitHub for Atlassian foi instalado em 20/12, e o PR #112 apareceu na GK-197 em 2 minutos. A GK-22, a GK-51 e a GK-196 continuam sem o histórico | [Registro de QA 20/12](REGISTRO-QA-2026-12-20.md), seções 3, 4 e 9 |
| Release Notes R3 no Jira ([GK-193](https://pedrolucas0721.atlassian.net/browse/GK-193)) | A versão "Release 3" existe, com data de 22/12. Ainda não foi liberada | Campo `fixVersions` das histórias |
| Pipeline e homologação ([GK-194](https://pedrolucas0721.atlassian.net/browse/GK-194)) | OK: a homologação está em `2b18bc8`, a mesma versão da `main`. CI da `main` 12/12 na sprint. Smoke 24/24 em `53e3fc9` | [Registro de QA 20/12](REGISTRO-QA-2026-12-20.md), seções 5, 7 e 10 |

## Próximos passos

- **22/12:** Review e aceite do PO. Depois, fechar o Relatório Final de Qualidade R3 ([GK-196](https://pedrolucas0721.atlassian.net/browse/GK-196)).

## Consolidação final em 21/12/2026 — Scrum Master

O quadro e os comentários do PO confirmam os aceites efetivos das seis entregas da Sprint 5. A Review e a Retrospectiva ocorreram em 21/12, conforme a ata. Foram preservados o parecer do QA (aprovado com ressalvas) e os cortes anteriores acima.

| Entrega | Critérios e evidências | Aceite PO e situação final |
|---|---|---|
| GK-21 | QA-R3-035 a 038, smoke 24/24, PRs #106/#108 | Aceito em 21/12; Concluído |
| GK-50 | QA-R3-039 a 041, matriz 401/403/administrador | Aceito em 21/12; Concluído |
| GK-22 | QA-R3-042 e 043, validação independente GK-204 | Aceito em 21/12; Concluído |
| GK-51 | QA-R3-044 a 047, validação independente GK-206 | Aceito em 21/12; Concluído |
| GK-74 | 500 chaves, linha 250 recusada em 0,183 s, revisão GK-208 7/7 | Aceito em 21/12; Concluído |
| GK-189 | QA-R3-051 aprovado em três aparelhos, PR #115 | Aceito após reteste em 21/12; Concluído |

- **Smoke QA-R3-052:** [saída oficial em JSON](QA-R3-052-smoke-2026-12-20.json), 24/24 verificações verdadeiras em `53e3fc9`, conforme [artefato original do Drive](https://drive.google.com/file/d/13pIbdKh1FfY0sUqUFuLVyUnhkrxfErlv/view). Saída anexada e conferida pelo QA em 21/12; conta e dados de teste desativados após execução.
- **QA-R3-053:** recuperação do histórico de GK-22, GK-51 e GK-196 confirmada pelo QA na planilha em 21/12 às 21h45; eventual cache residual segue acompanhado. Os casos 052 e 053 estão aprovados na planilha integrada pelo [PR #122](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/122).
- **Métricas:** Q-09 12/12 histórias (100% antes da Planning); Q-10 0% de variação do escopo em pontos/cards; Q-13 0% de desvio (33/33 SP), conforme a [consolidação do SM](../metricas/Corte-Sprint-5-2026-12-21.json) e o [PR #123](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/123).
- **Relatório:** [versão 1.0](../../Relatorio-Final-de-Qualidade-R3.md), consolidada após o aceite registrado pelo PO na GK-196. Matriz 20/20, smoke 24/24 e regressão 437/437. Observações de baixa severidade O-1 e O-4 e riscos de processo seguem no acompanhamento.

Release 3 v0.3.0 publicada. A Sprint 5 permanece ativa até o encerramento manual pelo Scrum Master.
