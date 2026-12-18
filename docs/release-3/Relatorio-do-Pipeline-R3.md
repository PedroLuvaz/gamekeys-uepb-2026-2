# Relatório do Pipeline R3

## Consolidação da Sprint 4

O [CI da main](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/48306405451) e a [homologação](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/48306998721) aprovaram `245b1333` em 09/12, após o PR #100. A homologação de `222456d6` pertence ao corte de produto de 08/12. O smoke independente de 25/25 foi executado em `ad76e77`. O [relatório do Drive](https://docs.google.com/document/d/13KxG-uAs2i4-YQUP_LTSt563xYzDFdg1sOwfpxu6Uro/edit) reúne as execuções e as evidências.

## Histórico dos cortes

## Projeto GameKeys · Gerência de Projeto · UEPB · 2026.2

Equipe na Release 3: Wagner Tiburcio da Silva Junior (Scrum Master), Rodrigo Almeida Gomes (PO e DevOps) e Pedro Lucas Vaz de Andrade (QA).

Responsável pelo relatório: **Pedro Lucas Vaz de Andrade (QA)**, que assumiu o documento em 05/12/2026. A operação da homologação e as credenciais continuam com o DevOps (Rodrigo). Corte: **05/12/2026, 19h40 (Fortaleza)**, `main` em [`225d61d`](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/commit/225d61d737f7e1201896829f3248bb83448e71d8). Card: [GK-154](https://pedrolucas0721.atlassian.net/browse/GK-154).

# 1\. Visão geral

O pipeline tem dois workflows do GitHub Actions:

- **CI** ([`ci.yml`](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/main/.github/workflows/ci.yml)): roda em todo push, em todo pull request e sob demanda. Três jobs em paralelo: `frontend`, `backend` e `imagens Docker`. Os três são obrigatórios para entrar na `main`, junto com as prévias do Vercel da API e do front.
- **Homologação** ([`homologacao.yml`](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/blob/main/.github/workflows/homologacao.yml)): dispara depois de um CI verde de push na `main`, ou manualmente. Antes de publicar, confere o CI do mesmo commit e se as migrações do banco de homologação são exatamente as do repositório. Só então promove a API e o front no Vercel.

Situação no corte:
- **CI da `main`:** estável. 5 de 5 execuções verdes desde 01/12 (Q-12 = 100%).
- **Homologação:** parada no `34124eb`, que só tem a GK-19. As três tentativas de publicar a versão com a biblioteca e o histórico foram bloqueadas porque a migração `0008_historico_pedidos.sql` ainda não foi aplicada no banco de homologação.

# 2\. Etapas

| Job | Etapa | Ferramenta |
|---|---|---|
| frontend | Instalação das dependências travadas pelo lockfile | Node 24, pnpm (`--frozen-lockfile`) |
| frontend | TypeScript do app e dos testes e build de produção | `tsc` e Vite |
| frontend | Identificador público do build (GK-136) | `node --test` |
| frontend | Testes de interface sobre o build, com API simulada (164 cenários) | Cypress 16 e Cucumber, `pnpm preview` |
| backend | Banco de testes isolado no job | PostgreSQL 18 (serviço), banco `gamekeys_teste` |
| backend | Validação dos workflows | actionlint 1.7.7 |
| backend | Lint e formatação | Ruff (`check` e `format --check`) |
| backend | Migrações, carga de demonstração, smoke e suíte completa (385 testes) | `python -m app.migrar --carga` e pytest com JUnit |
| backend | Protocolo de isolamento entre clientes (GK-162/GK-70) | `qa.gk70_isolamento`, escopo completo a partir deste PR |
| backend | Concorrência: 20 compras simultâneas em 100 rodadas (GK-129) | `qa.gk129_reserva_concorrente` |
| backend | Integração real de tela, API e PostgreSQL (21 cenários) | Cypress com `cypress.integracao.config.mjs` |
| backend | CLI do Vercel sem serviços externos e persistência após reiniciar o banco | Vercel CLI 65.2.0, `docker restart` e `psql` |
| imagens Docker | Isolamento do PostgreSQL de testes e build das imagens | Docker Compose |
| Homologação | Conferir CI e migrações, preparar e promover | `qa.gk136_homologacao` e Vercel CLI 65.2.0 |

# 3\. Resultados das execuções

Janela de 01/12/2026 até o corte. Fonte: API do GitHub Actions.

| Indicador | Valor |
|---|---|
| Execuções na main | 5 do CI, 5 verdes (100%): `94ab68e`, `34124eb`, `1d60c8f`, `b1336c5` e `225d61d` |
| Execuções em pull requests | 27, 26 verdes. A falha foi no PR #82 (`216aaeb`): o menu passava 1 px numa tela de 320 px. O commit seguinte (`8312ccb`) corrigiu |
| Execuções em push de branches | 29, 28 verdes; a única falha foi o mesmo `216aaeb` |
| Duração média na main | 3,1 min (máximo de 3,3 min) |
| Execução mais longa | 4,1 min (push da `docs/GK-152-acompanhamento-sprint4`, run [47118642604](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47118642604)) |
| Última execução na main | [47577590088](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47577590088) em `225d61d`: verde. Backend com 385 testes, interface com 164 e integração real com 21 |
| Homologação | 5 execuções: 1 publicada (`34124eb`, 03/12) e 4 bloqueadas (detalhes na seção 5) |
| Evidências guardadas | Artefatos `relatorios-de-interface`, `relatorios-de-teste` (JUnit, concorrência e isolamento) e `relatorios-de-integracao-real` em cada CI; `homologacao-<run>` em cada publicação ou bloqueio |

# 4\. Proteção da main

| Regra | Configuração |
|---|---|
| Ruleset | Ativo na `main`. Bloqueia a exclusão do branch e o push forçado |
| Pull request | Obrigatório, com merge, squash ou rebase. As aprovações são descartadas a cada push novo e o último push precisa ser aprovado por outra pessoa |
| Checks obrigatórios | `frontend`, `backend`, `imagens Docker`, `Vercel – gamekeys-api` e `Vercel – gamekeys-web`. Não exige o branch atualizado com a `main` (modo não estrito) |
| Histórico | Sem reescrita: push forçado bloqueado na `main` |
| Revisão | 1 aprovação de outro integrante; sem dono de código obrigatório. Q-11 da sprint: 5 de 5 PRs mesclados com aprovação (#79, #83, #82, #81 e #86) |

# 5\. Ambiente de homologação

| Item | Situação no corte |
|---|---|
| Endereços | Web: <https://gamekeys-web.vercel.app>. API: <https://gamekeys-api.vercel.app> |
| Versão publicada | `34124eb` (GK-19), publicada em 03/12 pelo run [47171992367](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47171992367) |
| 03/12, `94ab68e` | Bloqueado: "Publicação recusada; versões anteriores restauradas." ([47150412745](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47150412745)) |
| 05/12, `b1336c5` | Bloqueado duas vezes: "Migrações divergentes: aplique e confira as migrações antes de republicar." ([47574106311](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47574106311) e [47574138023](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47574138023)) |
| 05/12, `225d61d` | Bloqueado pelo mesmo motivo ([47577870905](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47577870905)) |
| Causa | A `0008_historico_pedidos.sql` (GK-23, entrou com o #87) não está na tabela `migracoes_aplicadas` da homologação. O workflow consulta com uma conta só de leitura e recusa publicar código mais novo que o banco |
| Impacto | Biblioteca (GK-17) e histórico (GK-23) fora da homologação. Bloqueia o smoke QA-R3-033, as sessões da GK-75 (prazo de 07/12) e o item de homologação da DoD |

# 6\. Pendências até o fim da Release 3

| Pendência | Responsável | Item |
|---|---|---|
| Aplicar `python -m app.migrar` no banco de homologação, com a conta administrativa, e reexecutar o workflow Homologação | Rodrigo (DevOps, credencial do banco) | GK-154 / GK-186 |
| Smoke da homologação depois da publicação: `/saude/versao` no commit novo, login, biblioteca e histórico | Pedro (QA) | QA-R3-033 |
| Sessões de usabilidade com a biblioteca publicada | Pedro executa, Rodrigo consolida | GK-175 / GK-176 |
| Protocolo da GK-70 no escopo completo em todo push (alterado neste PR) | Pedro (QA) | GK-163 |
| Fechar Q-12 e Q-14 com as execuções da `main` até 10/12 | Pedro (QA) | GK-155 |
| Avaliar o modo estrito dos checks, que exige o branch atualizado com a `main` antes do merge. Em 05/12, a ordem dos PRs foi testada à mão para evitar conflito | Equipe, na Retrospectiva | GK-152 |
