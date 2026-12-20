# Verificação da DoD pelo QA — Sprint 5

## GameKeys \| Release 3 \| Sprint 5 \| QA: Pedro Lucas Vaz de Andrade \| Cards GK-195 (GK-222) e GK-196 (GK-223) \| Corte parcial de 19/12/2026

O QA confere cada item da DoD das entregas de produto e drivers da Sprint 5, com a evidência que o comprova. Segue a regra do [Plano de QA da Sprint 5](Plano-QA-Sprint-5.md), seção 5: nada é marcado por promessa ou com resultado de outra versão.

- O aceite e a decisão de mover para Concluído são do PO (Rodrigo).
- Este documento só diz o que está comprovado.
- Nas entregas de autoria do Pedro (GK-22 e GK-51), a validação conta só com o Wagner (GK-204 e GK-206). O QA não marca a própria entrega como validada.

Legenda: **OK** comprovado; **PARCIAL** comprovado fora da versão integrada; **FALTA** não atendido no corte; **N/A** não se aplica.

**Versão de aceite (candidata):** `main` em `22d798a`, com todos os PRs de produto da sprint mesclados em 18/12 e com CI e [homologação](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50387717006) verdes nesse commit. A versão final é definida no fechamento.

## Resumo (19/12, 21h50)

| Chave | Pts | Jira (19/12) | PR revisado e integrado | Critérios validados | Testes | CI | Homologação | Documentação | Aceite PO | DoD da entrega |
|---|---|---|---|---|---|---|---|---|---|---|
| [GK-21 Jogos](https://pedrolucas0721.atlassian.net/browse/GK-21) | 5 | Em revisão | OK: [#106](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/106) e [#108](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/108), aprovados pelo Pedro | PARCIAL: QA-R3-035 a 038 aprovados na API e na tela (`main`). Faltam os fluxos de administrador na homologação | OK (437/437 local; Cypress no CI) | OK ([run 50387161651](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50387161651)) | PARCIAL: `22d798a` publicada; só leitura conferida | OK (contrato GK-21/GK-50) | FALTA | Não atendida (faltam homologação do administrador e aceite) |
| [GK-50 Rotas admin](https://pedrolucas0721.atlassian.net/browse/GK-50) | 2 | Em andamento | OK: [#106](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/106) | OK: QA-R3-039 a 041 na `main` `22d798a` (3/3, com a rota do lote) | OK | OK | PARCIAL: 401 conferido em `22d798a`; faltam o 403 do cliente e o administrador (smoke) | OK | FALTA | Não atendida (faltam smoke e aceite) |
| [GK-22 Interface do lote](https://pedrolucas0721.atlassian.net/browse/GK-22) | 3 | Em revisão | OK: [#104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104), aprovado pelo Wagner | OK: QA-R3-042 e 043 validados pelo Wagner ([GK-204](https://pedrolucas0721.atlassian.net/browse/GK-204), concluída) | OK (Cypress 5/5) | OK ([run 50387161651](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50387161651)) | PARCIAL: `22d798a` publicada; o lote na homologação depende da conta de administrador | OK (contrato e README) | FALTA | Não atendida (faltam homologação do lote e aceite) |
| [GK-51 Lote atômico](https://pedrolucas0721.atlassian.net/browse/GK-51) | 3 | Em revisão | OK: [#104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104) | OK: QA-R3-044 a 047 validados pelo Wagner ([GK-206](https://pedrolucas0721.atlassian.net/browse/GK-206), concluída) | OK (19/19 na regressão focada do Wagner; 437/437 local) | OK | PARCIAL: idem | OK | FALTA | Não atendida (faltam homologação e aceite) |
| [GK-74 Driver do lote](https://pedrolucas0721.atlassian.net/browse/GK-74) | 3 | Em andamento | N/A (medição) | FALTA: medição oficial do Rodrigo (GK-207) na homologação, que espera a conta de administrador, e revisão do Pedro (GK-208) | N/A | N/A | FALTA | PARCIAL: ensaio local do Rodrigo em `22d798a` (500 válidas em 0,069 s; linha 250 em 0,031 s, 0 inserções), que não substitui a medição | FALTA | Não atendida |
| [GK-189 Pagamento no celular](https://pedrolucas0721.atlassian.net/browse/GK-189) | 2 | Pronto para a Sprint | FALTA: sem PR | PARCIAL: QA-R3-050 reproduzido em 15/12. O reteste (051) depende de ajuste | FALTA | N/A | FALTA | OK ([registro 15/12](REGISTRO-QA-2026-12-15.md)) | FALTA | Não atendida |

**Leitura em 19/12:** as quatro histórias de produto (GK-21, GK-50, GK-22 e GK-51, 13 pontos) estão integradas e publicadas em `22d798a`, com PR aprovado, testes, CI e validação independente. Para fechar a DoD, faltam:

- os fluxos de administrador na homologação, que dependem da conta de administrador de teste;
- o aceite do PO.

O driver GK-74 espera a medição oficial, e a GK-189 espera o ajuste. Evidências: [Registro de QA 19/12](REGISTRO-QA-2026-12-19.md).

**Nota sobre a GK-51:** em 16/12 às 15h56, um comentário feito na conta do Pedro descreve outra implementação: branch `feature/GK-51-cadastro-chaves-lote-tudo-ou-nada`, commit `4ec3ca3`, "ainda local, sem PR", rota `POST /administracao/jogos/{jogo_id}/chaves`. O mesmo comentário moveu o card de "Em revisão" para "Em andamento". Esse branch não existe no GitHub em 17/12. A implementação em revisão é a do PR #104 (`/chaves/lote`). Este documento considera só o #104, até a equipe decidir. **Atualização de 18/12:** por decisão do Pedro, a GK-51 voltou para "Em revisão". A implementação válida é a do PR #104, e o branch local de 16/12 não segue.

## Itens fora das histórias

| Item | Situação em 19/12 | Evidência |
|---|---|---|
| Rastreabilidade Jira–GitHub ([GK-197](https://pedrolucas0721.atlassian.net/browse/GK-197)) | FALTA. Em 18/12, o painel "Desenvolvimento" continuava vazio. O Rodrigo vinculou o #104 e o #105 como links externos, mas a sincronização ainda não está configurada | [Registro de QA 19/12](REGISTRO-QA-2026-12-19.md) e comentários da GK-197 |
| Release Notes R3 no Jira ([GK-193](https://pedrolucas0721.atlassian.net/browse/GK-193)) | A versão "Release 3" existe, com data de 22/12 e link para o rascunho no Drive. Ainda não foi liberada | Campo `fixVersions` das histórias |
| Pipeline e homologação ([GK-194](https://pedrolucas0721.atlassian.net/browse/GK-194)) | Homologação em `22d798a`, a mesma versão da `main`. O CI da `main` passou em 7/7 na sprint. O smoke final (052) fica para 21/12 | `/saude/versao` e `versao.json` em 19/12; [Registro de QA 19/12](REGISTRO-QA-2026-12-19.md) |

## Próximos cortes

- Depois de cada merge: repetir os casos do QA na `main` e registrar o commit.
- 21/12: regressão completa (QA-R3-054) e smoke da homologação (QA-R3-052).
- 22/12: conferência final para a Review e o Relatório Final de Qualidade R3 (GK-196).
