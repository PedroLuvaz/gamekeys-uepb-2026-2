# Registro de QA — 03/12/2026

## GameKeys \| Release 3 \| Sprint 4 \| QA: Pedro Lucas Vaz de Andrade \| Cards GK-155, GK-158 e GK-161

Validação independente de duas entregas do Wagner, feita pelo QA, que não é autor delas. A execução foi nos PRs ainda não integrados à `main`. Por isso o resultado vale para os commits abaixo e precisa ser repetido como regressão depois do merge. O aceite de negócio é do PO (Rodrigo) e não está registrado aqui.

## Ambiente

| Campo | Registro |
|---|---|
| Data | 03/12/2026 |
| Executor | Pedro (QA) |
| Banco | PostgreSQL 16 local, `gamekeys_teste` em 127.0.0.1, recriado a cada execução pelo `conftest.py` |
| Python | 3.13, dependências de `backend/pyproject.toml` (`.[dev]`) |
| Homologação | Não usada. Os testes alteram dados e a homologação é compartilhada |

## Versões testadas

| Card | PR | Commit | Base do PR | CI do PR |
|---|---|---|---|---|
| GK-19 Acesso por perfil | [#83](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/83) | `7f55989` | `main` | [run 46997749231](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/46997749231): backend, frontend e imagens Docker verdes |
| GK-23 Histórico de pedidos | [#84](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/84) | `ab0cdd7` | `feature/GK-19-acesso-por-perfil` | [run 47000353505](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/47000353505): backend, frontend e imagens Docker verdes |

O PR #84 está empilhado sobre o #83, e o #85 (GK-162) sobre o #84. A ordem de integração precisa ser #83, depois #84, depois #85.

## Resultado

| Caso | Cenário | Esperado | Obtido | Status |
|---|---|---|---|---|
| QA-R3-017 | Administrador ativo abre a área | 200 com os dados da própria conta, sem senha | Igual ao esperado | EXECUTADO/APROVADO |
| QA-R3-018 | Cliente chama a área admin | 403, "Esta área é exclusiva de administradores." | Igual ao esperado | EXECUTADO/APROVADO |
| QA-R3-019 | Visitante sem token ou com esquema diferente de Bearer | 401 | Igual ao esperado | EXECUTADO/APROVADO |
| QA-R3-020 | Token com assinatura alterada, assinado com outra chave, com `alg: none` ou expirado | 401 nos quatro | Igual ao esperado | EXECUTADO/APROVADO |
| QA-R3-021 | Perfil vem do banco, não do token | Cliente recebe 403; depois de promovido no banco, 200 com o mesmo token | Igual ao esperado | EXECUTADO/APROVADO (API à tarde; tela à noite, na `main`, ver complemento) |
| QA-R3-006 | Três pedidos com datas diferentes, um deles entregue | Do mais recente ao mais antigo, com status e total corretos, sem códigos de chave | Igual ao esperado | EXECUTADO/APROVADO |
| QA-R3-007 | Cliente sem pedidos | 200 com lista vazia e totais zero | Igual ao esperado | EXECUTADO/APROVADO |
| QA-R3-008 | Cliente A tenta ver o pedido de B, pela lista com `usuario_id` e `cliente_id` de B e pelo detalhe | Lista só com pedidos de A; detalhe responde 404 igual ao de pedido inexistente | Igual ao esperado | EXECUTADO/APROVADO |
| QA-R3-009 | Visitante e administrador no histórico | 401 e 403 em português | Igual ao esperado | EXECUTADO/APROVADO |
| Extra GK-23 | Página 0, -1, texto, acima do limite inteiro; página além do total | 422 para as inválidas; lista vazia com o total preservado | Igual ao esperado | EXECUTADO/APROVADO |

Total: **10 de 10 aprovados**: 9 casos da matriz (QA-R3-006 a 009 e 017 a 021) e 1 caso extra de paginação. Não foram encontrados defeitos.

Suítes completas no mesmo ambiente:
- PR #83: 349 testes passaram e 1 foi ignorado.
- PR #84: 364 testes passaram e 1 foi ignorado.
- `ruff check` e `ruff format --check` sem erros nos dois PRs.

## Limites desta validação

- **QA-R3-021, cobertura separada (resolvida à noite, ver complemento).** A parte de API (perfil relido do banco a cada requisição) foi executada pelo QA e aprovada. A parte de tela (cliente digitando `/administracao`) não teve execução independente: foi conferida pela leitura do código, que pergunta ao servidor e mostra "Acesso restrito" quando recebe 403. A evidência dessa parte é do autor: `frontend/cypress/e2e/administracao.feature` do PR #83, cenários "Cliente tenta abrir a área diretamente" e "Sessão local adulterada não substitui a autorização do servidor", executados no job `frontend` do [run 46997749231](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/46997749231). A execução independente da tela foi feita à noite, na `main`, e está no complemento abaixo.
- Os casos rodaram contra os PRs, não contra a `main`. A regressão depois do merge (QA-R3-031) continua pendente.
- O isolamento da GK-23 também entra no protocolo da GK-70 (PR #85), que será executado na GK-163 com a versão integrada.

## Como repetir

1. Copie os arquivos de `docs/release-3/sprint-4/testes/qa/` para `backend/tests/`, no checkout do PR correspondente.
2. Rode `pytest tests/test_qa_gk19.py` no PR #83 ou `pytest tests/test_qa_gk23.py` no PR #84, com `TEST_DATABASE_URL` apontando para o `gamekeys_teste` local.
3. Apague os arquivos copiados depois da execução.

Os arquivos ficam fora de `backend/tests/` de propósito: eles validam PRs que ainda não estão na `main`.

## Complemento de 03/12/2026 (noite): QA-R3-021 na tela

Execução independente da parte de tela do QA-R3-021, que estava só com a evidência do autor. A GK-19 já estava integrada à `main`, então a execução usou o código da `main`.

| Campo | Registro |
|---|---|
| Versão | `main` em `34124eb` (PR #83), front e API do mesmo commit |
| Ambiente | Local: API em 127.0.0.1:8001, front (Vite) em 127.0.0.1:5174, PostgreSQL 16 `gamekeys_teste` |
| Ferramenta | Playwright com Chromium; o Cypress não pôde ser baixado neste ambiente |
| Dados | Um cliente e um administrador criados pelo cadastro da API; o administrador foi promovido no banco com `update core.usuarios` |
| Roteiro | [qa/qa_r3_021_tela.cjs](qa/qa_r3_021_tela.cjs) |

| Cenário | Esperado | Obtido | Status |
|---|---|---|---|
| Visitante digita `/administracao` | Vai ao login com `retorno=/administracao`, sem chamar a API | Igual ao esperado | EXECUTADO/APROVADO |
| Cliente logado | Não vê o menu "Administração" | Igual ao esperado | EXECUTADO/APROVADO |
| Cliente digita `/administracao` | API responde 403 e a tela mostra "Acesso restrito", sem dado administrativo | Igual ao esperado | EXECUTADO/APROVADO |
| Cliente altera o perfil para administrador na sessão do navegador | Servidor continua recusando | Igual ao esperado | EXECUTADO/APROVADO |
| Administrador ativo | Vê o menu e a área autorizada com o próprio nome | Igual ao esperado | EXECUTADO/APROVADO |
| Administrador rebaixado a cliente no banco, mesma sessão | Ao recarregar, a área passa a ser recusada | Igual ao esperado | EXECUTADO/APROVADO |
| Token adulterado na sessão local | Volta ao login como sessão expirada, com retorno | Igual ao esperado | EXECUTADO/APROVADO |

Resultado: **7 de 7 aprovados**. Com isso, o QA-R3-021 fica executado nas duas partes, API e tela.

**Observação, sem defeito de segurança:** com a sessão local adulterada, o menu mostra o item "Administração", porque o menu lê o perfil guardado no navegador. A área continua recusada pelo servidor. É só aparência e não abre bug. Fica registrado para o PO decidir se o menu deve esperar a confirmação do servidor.

