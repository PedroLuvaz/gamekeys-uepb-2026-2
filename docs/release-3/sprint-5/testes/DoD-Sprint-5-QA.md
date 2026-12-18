# Verificação da DoD pelo QA — Sprint 5

## GameKeys \| Release 3 \| Sprint 5 \| QA: Pedro Lucas Vaz de Andrade \| Cards GK-195 (GK-222) e GK-196 (GK-223) \| Corte parcial de 17/12/2026

O QA confere cada item da DoD das entregas de produto e drivers da Sprint 5, com a evidência que o comprova. Segue a regra do [Plano de QA da Sprint 5](Plano-QA-Sprint-5.md), seção 5: nada é marcado por promessa ou com resultado de outra versão.

- O aceite e a decisão de mover para Concluído são do PO (Rodrigo).
- Este documento só diz o que está comprovado.
- Nas entregas de autoria do Pedro (GK-22 e GK-51), a validação conta só com o Wagner (GK-204 e GK-206). O QA não marca a própria entrega como validada.

Legenda: **OK** comprovado; **PARCIAL** comprovado fora da versão integrada; **FALTA** não atendido no corte; **N/A** não se aplica.

**Versão de aceite:** ainda não definida. A `main` está em `8a0f516` desde 17/12 às 22h09 (#106 e #108 mesclados), com CI e homologação verdes.

## Resumo (17/12, 22h20)

| Chave | Pts | Jira (17/12) | PR revisado e integrado | Critérios validados | Testes | CI | Homologação | Documentação | Aceite PO | DoD da entrega |
|---|---|---|---|---|---|---|---|---|---|---|
| [GK-21 Jogos](https://pedrolucas0721.atlassian.net/browse/GK-21) | 5 | Em andamento | OK: [#106](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/106) e [#108](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/108) aprovados pelo Pedro e mesclados (`8a0f516`) | PARCIAL: QA-R3-035 a 038 aprovados na API e na tela. Faltam os fluxos de administrador na homologação | OK (423/423 local; Cypress no CI) | OK ([run 50198677184](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50198677184)) | PARCIAL: `8a0f516` publicada; só leitura conferida | OK (contrato GK-21/GK-50) | FALTA | Não atendida (faltam homologação do administrador e aceite) |
| [GK-50 Rotas admin](https://pedrolucas0721.atlassian.net/browse/GK-50) | 2 | Em andamento | OK: [#106](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/106) aprovado e mesclado | OK: QA-R3-039 a 041 na `main` (3/3) | OK | OK | PARCIAL: 401 conferido em `8a0f516`; faltam o 403 do cliente e o administrador | OK | FALTA | Não atendida (falta aceite) |
| [GK-22 Interface do lote](https://pedrolucas0721.atlassian.net/browse/GK-22) | 3 | Em revisão | FALTA: [#104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104) sem revisão | FALTA: validação do Wagner (GK-204) | OK no PR (Cypress 5/5) | OK no PR ([run 49701780195](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/49701780195)) | FALTA | OK no PR (contrato GK-22/GK-51, README) | FALTA | Não atendida |
| [GK-51 Lote atômico](https://pedrolucas0721.atlassian.net/browse/GK-51) | 3 | Em revisão (desde 18/12) | FALTA: mesmo #104 | FALTA: validação do Wagner (GK-206) | OK no PR (17 testes novos, 428/428) | OK no PR | FALTA | OK no PR | FALTA | Não atendida |
| [GK-74 Driver do lote](https://pedrolucas0721.atlassian.net/browse/GK-74) | 3 | Em andamento | N/A (medição) | FALTA: medição do Rodrigo (GK-207) e revisão do Pedro (GK-208) | N/A | N/A | FALTA | FALTA (protocolo sem resultado) | FALTA | Não atendida |
| [GK-189 Pagamento no celular](https://pedrolucas0721.atlassian.net/browse/GK-189) | 2 | Pronto para a Sprint | FALTA: sem PR | PARCIAL: QA-R3-050 reproduzido em 15/12. O reteste (051) depende de ajuste | FALTA | N/A | FALTA | OK ([registro 15/12](REGISTRO-QA-2026-12-15.md)) | FALTA | Não atendida |

**Leitura em 17/12:** nenhuma das 6 entregas (18 dos 33 pontos) tem a DoD atendida, porque nenhuma está na `main` nem na homologação. O avanço que já tem evidência:

- GK-21 e GK-50 passaram na validação independente da API (7/7), e o PR #106 está aprovado e pronto para o merge.
- GK-22 e GK-51 têm PR com CI verde e esperam a validação do Wagner.
- A GK-74 depende do #104 na `main`.
- A GK-189 foi reproduzida e espera ajuste.

**Nota sobre a GK-51:** em 16/12 às 15h56, um comentário feito na conta do Pedro descreve outra implementação: branch `feature/GK-51-cadastro-chaves-lote-tudo-ou-nada`, commit `4ec3ca3`, "ainda local, sem PR", rota `POST /administracao/jogos/{jogo_id}/chaves`. O mesmo comentário moveu o card de "Em revisão" para "Em andamento". Esse branch não existe no GitHub em 17/12. A implementação em revisão é a do PR #104 (`/chaves/lote`). Este documento considera só o #104, até a equipe decidir. **Atualização de 18/12:** por decisão do Pedro, a GK-51 voltou para "Em revisão". A implementação válida é a do PR #104, e o branch local de 16/12 não segue.

## Itens fora das histórias

| Item | Situação em 17/12 | Evidência |
|---|---|---|
| Rastreabilidade Jira–GitHub ([GK-197](https://pedrolucas0721.atlassian.net/browse/GK-197)) | FALTA. O campo "Desenvolvimento" está vazio nos 13 cards da sprint, inclusive nos que têm PR com a chave no nome do branch. A busca JQL por `development[...]` é recusada | [Registro de QA 17/12](REGISTRO-QA-2026-12-17.md), seção 6 |
| Release Notes R3 no Jira ([GK-193](https://pedrolucas0721.atlassian.net/browse/GK-193)) | A versão "Release 3" existe, com data de 22/12 e link para o rascunho no Drive. Ainda não foi liberada | Campo `fixVersions` das histórias |
| Pipeline e homologação ([GK-194](https://pedrolucas0721.atlassian.net/browse/GK-194)) | A homologação segue em `245b133` | `/saude/versao` em 15/12 |

## Próximos cortes

- Depois de cada merge: repetir os casos do QA na `main` e registrar o commit.
- 21/12: regressão completa (QA-R3-054) e smoke da homologação (QA-R3-052).
- 22/12: conferência final para a Review e o Relatório Final de Qualidade R3 (GK-196).
