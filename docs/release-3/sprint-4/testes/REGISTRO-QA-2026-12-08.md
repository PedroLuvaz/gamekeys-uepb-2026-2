# Registro de QA — 08/12/2026

## GameKeys \| Release 3 \| Sprint 4 \| QA: Pedro Lucas Vaz de Andrade \| Cards GK-166 (GK-18) e GK-169 (GK-20)

Este registro traz a validação independente da GK-18 (cancelamento de pedido não pago) e da GK-20 (busca e filtros) na versão integrada. Os PRs #91 e #92 entraram na `main` na noite de 07/12. O QA executou os [roteiros de 07/12](GK-18-GK-20-roteiros.md), que seguem as decisões do PO registradas no Jira.

Os testes automatizados dos PRs (24 testes) passam, mas foram escritos pelo desenvolvimento. Por isso a validação abaixo usa **roteiros próprios do QA**: chama a API real por HTTP, confere o banco com SQL e testa a tela no navegador. O aceite de negócio é do PO e não está registrado aqui.

## Ambiente

| Campo | Registro |
|---|---|
| Data | 08/12/2026 |
| Executor | Pedro (QA) |
| Versão | `main` em [`ad76e77`](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/commit/ad76e77e8779ad52b01e7f7d3b94385adbce3f3b) (merge do #92), com os PRs #91 (GK-20) e #92 (GK-18) |
| Banco | PostgreSQL 16 local, `gamekeys_teste`, com as migrações da `main` (inclui a `0009_cancelamento_pedido.sql`) |
| Front e API | Vite em 127.0.0.1:5173 e FastAPI em 127.0.0.1:8000, do mesmo commit |
| Dados de teste | Clientes descartáveis criados pelo roteiro. Para a GK-20, três jogos "QA GK-169" foram criados e removidos no fim: um em PS5 com `%`, `_` e aspas no nome, outro em PS5 e um inativo. Toda a carga de demonstração é PC |
| Homologação | Bloqueada durante a validação local; publicada depois, no mesmo dia (seção "Homologação e smoke QA-R3-033") |

## GK-18 — cancelamento de pedido não pago

| Caso | Verificação | Resultado | Status |
|---|---|---|---|
| QA-R3-010 | Cancelar o próprio pedido aguardando pagamento | 200, status `cancelado` e chaves vazias na resposta. As 2 chaves voltam a `disponivel` e o estoque volta ao valor anterior (por exemplo, 80 → 78 → 80). Itens e preços continuam no pedido; o vínculo das chaves é removido e `cancelado_em` é gravado. O pedido aparece como cancelado no histórico do cliente (GK-23) e as chaves não aparecem na biblioteca (GK-17) | APROVADO |
| QA-R3-010 (tela) | Botão "Cancelar pedido" | Ao desistir na confirmação, o pedido continua pendente e a API não é chamada. Ao confirmar, aparece "Pedido cancelado. As chaves voltaram ao estoque.", e os botões de pagar e cancelar somem. Em 320 px, a ação cabe sem rolagem horizontal | APROVADO |
| QA-R3-011 | Cancelar pedido pago | 409 "Este pedido já foi pago e não pode ser cancelado."; pedido e chaves inalterados. Na tela, pedido pago não mostra a opção de cancelar | APROVADO |
| QA-R3-012 | Cliente B cancelando o pedido de A; sem token; id inválido; administrador | 404 com corpo igual ao de pedido inexistente, e o pedido de A fica inalterado. Sem token: 401. Id inválido: 422. Administrador: 403 "O cancelamento é exclusivo de clientes." | APROVADO |
| QA-R3-013 | Cancelar duas vezes (decisão do PO de 07/12) | 409 "Este pedido já foi cancelado.". O estoque não muda de novo, e o histórico tem uma única linha de cancelamento | APROVADO |
| QA-R3-014 | Falha no meio do cancelamento | O QA criou um gatilho temporário que falha ao devolver uma das chaves, depois de o status e os itens já terem mudado na transação. A resposta foi 503 "Cancelamento temporariamente indisponível.", sem detalhe técnico. **O rollback foi completo:** pedido pendente, itens com chave, chaves reservadas e histórico e estoque iguais. Depois de remover o gatilho, o mesmo pedido cancela normalmente | APROVADO |
| QA-R3-015 | Pagar e cancelar ao mesmo tempo, 20 rodadas | Em todas as rodadas houve exatamente um 200 e um 409. O pagamento venceu 10 vezes e o cancelamento 10. O estado ficou coerente em todas: pago tem chaves `vendida` vinculadas, cancelado tem chaves `disponivel` sem vínculo. 0 chave em mais de um pedido | APROVADO |
| QA-R3-016 | Histórico de status | Transição `aguardando_pagamento → cancelado` registrada para o pedido | APROVADO |

## GK-20 — busca e filtros

| Caso | Verificação | Resultado | Status |
|---|---|---|---|
| QA-R3-025 | Busca sem diferenciar maiúsculas e acentos | `lamina`, `LÂMINA` e `Lamina do sertao` acham só "Lâmina do Sertão", e `cidade de neon` acha "Cidade de Neon". Jogo inativo não aparece. Na tela, `LAMINA` mostra 1 jogo | APROVADO |
| QA-R3-026 | Nenhum resultado | Termo inexistente e "Terror a partir de R$ 100" voltam 200 com lista vazia e a paginação preservada. Na tela aparece "Nenhum jogo encontrado. Tente ajustar a busca ou os filtros para encontrar outros jogos." | APROVADO |
| QA-R3-027 | Filtros combinados (decisão do PO de 07/12) | Só gênero: resultado igual à consulta SQL equivalente. Gênero `ação`, sem diferenciar maiúsculas, com preço de 140 a 199,90 traz só a interseção. **Bordas exatas inclusivas:** 149,90 e 199,90 entram. Plataforma `ps5` sozinha e combinada com busca e preço máximo. Mínimo maior que o máximo, preço negativo ou não numérico: 422. `/jogos/filtros` lista os gêneros e as plataformas dos jogos ativos. Na tela, a combinação mostra os 2 jogos, recarregar mantém os filtros, "Limpar filtros" volta ao catálogo completo e os filtros cabem em 320 px | APROVADO |
| QA-R3-028 | Caracteres especiais e limites | `%`, `_`, aspas, `100%` e `Café_` acham só o jogo que contém o caractere, sem curinga. Apóstrofo e `' or 1=1 --` voltam 200 sem resultado. 150 caracteres são aceitos e 151 recusados com 422. Nenhuma resposta 500 | APROVADO |
| QA-R3-029 | Mais de 20 resultados | 25 jogos filtrados em 2 páginas (20 + 5), sem repetir nem perder, na ordem por nome. A página 3 devolve lista vazia com o total mantido. Na tela, estando na página 2, aplicar um filtro volta à página 1 só com os filtrados | APROVADO |

## Mensagens das telas (QA-R3-034, conclusão)

Faltavam as duas telas que ainda não existiam em 06/12. Agora foram verificadas:

| Tela | Situação | Mensagem | Status |
|---|---|---|---|
| Pedido | Cancelamento recusado (o pedido foi cancelado em outra aba antes do clique) | "Este pedido já foi cancelado.", e a tela atualiza para o estado real | APROVADO |
| Catálogo | Busca sem resultado | "Nenhum jogo encontrado. Tente ajustar a busca ou os filtros para encontrar outros jogos." | APROVADO |

Com os 10 de 10 de 06/12 ([Registro 06/12](REGISTRO-QA-2026-12-06.md)), o QA-R3-034 está **completo: 12 de 12 mensagens das telas novas em português**, todas com o problema e o que fazer.

## Regressão na `main` `ad76e77`

| Verificação | Resultado |
|---|---|
| Backend (pytest local) | 404 testes aprovados, 0 falhas |
| Ruff | `check` e `format --check` sem erros |
| Build do front | sem erros |
| Protocolo GK-70 em escopo completo, já com a rota de cancelamento | 22 controles, 6 de 6 tentativas cruzadas recusadas com 404 (100%), 0 vazamentos, `atendeu_integral: true` ([JSON](GK-70-isolamento-main-2026-12-08.json)) |
| Chave em mais de um pedido, depois dos cancelamentos ([SQL](../../../../backend/qa/sql/chave_em_mais_de_um_pedido.sql)) | 0 linhas |
| CI da `main` no mesmo commit | [run 47950771927](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47950771927), verde |

**Total desta execução:**
- API: 27 de 27 verificações ([resultado](GK-166-GK-169-api-2026-12-08.json));
- tela: 12 de 12;
- regressão verde;
- nenhum defeito de produto.

Durante a execução, uma falha inicial no QA-R3-015 foi do próprio roteiro, que esperava o status "pago" depois do pagamento. O sistema entrega a chave no pagamento, então o status correto é "entregue". O roteiro foi corrigido e reexecutado.

## Homologação e smoke QA-R3-033

Na manhã de 08/12, o DevOps (Rodrigo) aplicou as migrações pendentes no banco de homologação e reexecutou o workflow. A publicação do `ad76e77` foi aprovada ([run 47951442743](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47951442743), tentativa 2, 01h56 UTC). O PO também conferiu a versão publicada.

Depois disso, o QA executou o smoke na homologação. Usou o mínimo de efeito no ambiente compartilhado: duas contas de QA descartáveis, um pedido cancelado (o estoque volta) e uma compra de R$ 19,90.

| Verificação | Resultado | Status |
|---|---|---|
| Versão publicada | `/saude/versao` devolve `ad76e77e8779ad52b01e7f7d3b94385adbce3f3b`, o mesmo commit da `main` validado acima; `/saude/banco` ok | APROVADO |
| Catálogo, busca e filtros (GK-20) | 23 jogos; `LAMINA` acha só "Lâmina do Sertão"; Ação de 149,90 a 199,90 traz os 2 jogos das bordas; termo inexistente volta vazio | APROVADO |
| Conta nova (GK-17, GK-23, GK-19) | Cadastro e login; biblioteca e histórico vazios; administração 403; biblioteca sem token 401 | APROVADO |
| Cancelamento (GK-18) | Pedido pendente vira cancelado, sem chaves; o jogo segue disponível; cancelar de novo: 409 | APROVADO |
| Compra e biblioteca | Pagamento entrega a chave; a chave aparece na biblioteca; o histórico mostra o pedido entregue e o cancelado; pedido pago não pode ser cancelado | APROVADO |
| Isolamento (GK-49, GK-70) | Outro cliente abre o pedido: 404 igual ao inexistente; a biblioteca dele continua vazia | APROVADO |
| Tela publicada | Catálogo carrega; busca `LAMINA` na tela; cadastro e login; biblioteca vazia com convite; histórico vazio em português; "Acesso restrito" na administração | APROVADO |

**QA-R3-033: 25 de 25 verificações aprovadas** (19 na API e 6 na tela).
- Evidência: [resultado da API](QA-R3-033-smoke-homologacao-2026-12-08.json).
- Roteiros: [API](qa/qa_r3_033_smoke.py) e [tela](qa/qa_r3_033_tela.cjs).

A API pública mostra só "Disponível", não a quantidade de chaves. A devolução exata do estoque no cancelamento foi medida no banco local, no QA-R3-010.

Com a publicação, o item de homologação da DoD fica atendido na GK-17, GK-23, GK-49, GK-18 e GK-20. As sessões da GK-75 (QA-R3-030) ficam liberadas, com uma [planilha de registro no Drive](https://docs.google.com/spreadsheets/d/1ZHFqitLCXtjkV2IGQPM3QdWpAq-RBD5tiEBKEGYqMTw/edit).

## Indicadores atualizados

- **Q-02:** as 5 rotas novas (`/administracao`, `GET /pedidos`, `/biblioteca`, cancelamento e busca) têm o acesso conferido. As 12 rotas com token estão no inventário. A busca é pública, por decisão do PO.
- **Q-03:** 0 duplicações, inclusive depois dos cancelamentos e da disputa pagar × cancelar.
- **Q-04:** cancelamento com falha injetada desfaz tudo (QA-R3-014).
- **Q-06:** 12 de 12 mensagens das telas novas (QA-R3-034 completo).
- **Q-08:** **33 de 34 casos executados e aprovados (97%)**, mais 1 extra. Falta só o QA-R3-030 (sessões da GK-75), liberado depois da publicação.
- **Q-11:** 9 de 9 PRs mesclados na `main` desde 01/12 com aprovação de outro integrante (#79, #83, #82, #81, #86, #88, #90, #91 e #92). O #87 entrou pelo #82.
- **Q-12:** 10 de 10 execuções do `ci.yml` na `main` verdes desde 01/12.

## Como repetir

1. `git checkout ad76e77`. Em `backend/`, rodar `python -m app.migrar` e subir a API com `DATABASE_URL` apontando para o `gamekeys_teste` local. Em `frontend/`, rodar `pnpm dev --host 127.0.0.1 --port 5173`.
2. Rodar `python qa/qa_gk166_gk169_api.py` (variáveis `BASE` e `DATABASE_URL` opcionais) e `node qa/qa_gk166_gk169_tela.cjs <pasta>`.
3. Rodar `python -m qa.gk70_isolamento --escopo completo --commit <sha>` e a consulta `backend/qa/sql/chave_em_mais_de_um_pedido.sql`.
