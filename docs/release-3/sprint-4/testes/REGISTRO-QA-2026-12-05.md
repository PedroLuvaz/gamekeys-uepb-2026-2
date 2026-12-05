# Registro de QA — 05/12/2026

## GameKeys \| Release 3 \| Sprint 4 \| QA: Pedro Lucas Vaz de Andrade \| Cards GK-163, GK-155 e GK-188

Primeira execução do QA na versão integrada. Em 05/12, os PRs #82 (biblioteca, com o #87 incluído), #81 e #86 entraram na `main`. O commit testado é o `225d61d`, o último da `main` no momento da execução. O aceite de negócio é do PO (Rodrigo) e não está registrado aqui.

## Ambiente

| Campo | Registro |
|---|---|
| Data | 05/12/2026, noite |
| Executor | Pedro (QA) |
| Versão | `main` em [`225d61d`](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/commit/225d61d737f7e1201896829f3248bb83448e71d8), que contém os PRs #82, #87, #81 e #86 |
| Banco | PostgreSQL 16 local, `gamekeys_teste` em 127.0.0.1, com as migrações da `main` aplicadas (inclui a `0008_historico_pedidos.sql`) |
| Front e API | Vite em 127.0.0.1:5173 e FastAPI em 127.0.0.1:8000, do mesmo commit |
| Homologação | Não usada: a publicação da `main` está bloqueada (ver "Homologação" abaixo) |

## Resultado

| Caso | Cenário | Esperado | Obtido | Status |
|---|---|---|---|---|
| QA-R3-022 (GK-163) | Protocolo da GK-70 em escopo completo: clientes A e B, cada um com pedido pago, tentam ver o pedido, pagar e listar pedidos e chaves um do outro | 404 em 100% das tentativas cruzadas, 0 dados alheios | 20 controles aprovados; 4 de 4 tentativas cruzadas recusadas com 404 (100%); 0 vazamentos; dados fictícios removidos; `atendeu_integral: true` | EXECUTADO/APROVADO |
| QA-R3-023 | Cliente A troca o id na URL do navegador: pedido de B, biblioteca e histórico com ids de B | "Pedido não encontrado"; nada de B exibido | Igual ao esperado nos 4 cenários; B continua vendo o próprio pedido | EXECUTADO/APROVADO |
| QA-R3-024 | Histórico e biblioteca com `usuario_id`, `cliente_id` e `pedido_id` de B na URL | Parâmetros ignorados | Protocolo (2 controles por cliente) e tela: só os dados de A | EXECUTADO/APROVADO |
| QA-R3-031 | Regressão no commit integrado | Suíte verde, sem falha nova da R1/R2 | Local: 384 testes de backend passaram e 1 foi ignorado; Ruff sem erros; build do front sem erros. CI da `main` no mesmo commit: [run 47577590088](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47577590088), com os jobs frontend, backend e imagens Docker verdes | EXECUTADO/APROVADO |
| QA-R3-032 | Concorrência 100×20 e consulta de chave em mais de um pedido | 0 chaves repetidas | Passo da GK-129 verde no CI da `main`; [`chave_em_mais_de_um_pedido.sql`](../../../../backend/qa/sql/chave_em_mais_de_um_pedido.sql) retornou 0 linhas | EXECUTADO/APROVADO |
| QA-R3-033 | Smoke da homologação | Fluxo publicado responde | A homologação não recebeu a versão integrada | BLOQUEADO |

Total desta execução: **5 casos aprovados e 1 bloqueado**. Não foram encontrados defeitos de produto.

Evidência do protocolo: [GK-163-isolamento-main-2026-12-05.json](GK-163-isolamento-main-2026-12-05.json). O relatório traz só o resultado de cada controle; tokens, ids pessoais e códigos de chave ficam de fora. Roteiro da tela: [qa/qa_r3_023_tela.cjs](qa/qa_r3_023_tela.cjs).

## Validação independente da biblioteca (Wagner)

O Wagner validou a GK-17 e a GK-49 em 05/12, no commit `736aefb` do PR #82: [registro GK-172 e GK-174](GK-172-GK-174-validacao-2026-12-05.md). Com isso, os casos QA-R3-001 a 005, 022 e 024 têm validação de quem não é o autor. A execução acima, feita pelo QA na `main`, é a GK-163, que fecha a medida do driver GK-70. A revisão das evidências é do Wagner.

## Homologação

| Execução | Commit | Resultado | Motivo registrado pelo workflow |
|---|---|---|---|
| [47150412745](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47150412745) | `94ab68e` (03/12) | Bloqueado | "Publicação recusada; versões anteriores restauradas." |
| [47171992367](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47171992367) | `34124eb` (03/12) | Aprovado | Web e API publicadas |
| [47574106311](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47574106311) e [47574138023](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47574138023) | `b1336c5` (05/12) | Bloqueado | "Migrações divergentes: aplique e confira as migrações antes de republicar." |
| [47577870905](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47577870905) | `225d61d` (05/12) | Bloqueado | Mesmo motivo |

A homologação continua servindo o `34124eb`, que só tem a GK-19. A migração `0008_historico_pedidos.sql` (GK-23) precisa ser aplicada no banco de homologação antes de republicar. Isso exige o acesso de DevOps ao banco. Enquanto isso, ficam bloqueados o smoke (QA-R3-033), as sessões da GK-75 (QA-R3-030) e o item de homologação da DoD da GK-17, GK-23 e GK-49.

## Indicadores atualizados

- **Q-08:** 19 de 34 casos executados e aprovados (56%), mais 1 extra:
  - 006 a 009 e 017 a 021 pelo QA;
  - 001 a 005 pelo Wagner;
  - 022 a 024, 031 e 032 nesta execução.
- **Q-11:** 5 de 5 PRs mesclados na `main` durante a sprint com aprovação de outro integrante: #79, #83, #82, #81 e #86. O #87 entrou pelo #82.
- **Q-12:** 5 de 5 execuções do `ci.yml` na `main` verdes desde 01/12 (100%).
- **Q-14:** 0 erros do Ruff na `main` `225d61d`.

## Como repetir

1. `git checkout 225d61d` e, em `backend/`, `python -m app.migrar` com `DATABASE_URL` apontando para o `gamekeys_teste` local.
2. `python -m qa.gk70_isolamento --escopo completo --commit 225d61d737f7e1201896829f3248bb83448e71d8`, com `TEST_DATABASE_URL` no mesmo banco.
3. `pytest`, `ruff check .` e `ruff format --check .`; em `frontend/`, `pnpm build`.
4. Para a tela, suba a API e o Vite e rode `node qa/qa_r3_023_tela.cjs <pasta>`.
