# Registro de QA — 19/12/2026

## GameKeys \| Release 3 \| Sprint 5 \| QA: Pedro Lucas Vaz de Andrade \| Cards GK-195 (GK-222), GK-196 (GK-223) e GK-200/GK-202

Corte da noite de 19/12, por volta das 21h50 (Fortaleza). Registra os merges de 18/12, a validação independente do lote feita pelo Wagner, a regressão local na `main`, a homologação conferida só com leitura e o ajuste do roteiro do smoke.

## 1\. Merges de 18/12 e versão integrada

| PR | Entrega | Aprovação | Merge (Fortaleza) | Commit na `main` |
|---|---|---|---|---|
| [#103](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/103) (inclui o #102) | Relatório de QA da Sprint 4 e revisão documental | Wagner (#103) e Pedro (#102) | 17h39 | `2cbcf64` |
| [#104](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/104) | GK-22 e GK-51 (lote de chaves) | Wagner, às 17h40min06s. A validação independente (GK-204 e GK-206) foi registrada às 18h12, já na versão integrada | 17h40 | `a0e8a38` |
| [#107](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/107) | Vídeo de motion design no login | Wagner | 17h41 | `b058566` |
| [#101](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/101) | Fechamento documental da Sprint 4 | Pedro | 17h51 | `49162c4` |
| [#105](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/105) | Plano, registros e roteiros de QA da Sprint 5 | Wagner e Rodrigo | 17h59 | `22d798a` |

**Versão integrada: `main` em `22d798a`.**

**Sprint 5 até aqui:**

- **Q-11 em 8 de 8:** os PRs #101 a #108 foram mesclados com aprovação de outro integrante.
- **Q-12 em 7 de 7:** o CI da `main` passou em `fa040e3`, `8a0f516`, `2cbcf64`, `a0e8a38`, `b058566`, `49162c4` e `22d798a` ([último](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50387161651)).
- **Homologação:** publicou `22d798a` ([run 50387717006](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50387717006)). A de `b058566` falhou duas vezes e passou na terceira tentativa.

## 2\. Validação independente do lote (Wagner, GK-204 e GK-206)

Os pareceres do Wagner estão na [GK-204](https://pedrolucas0721.atlassian.net/browse/GK-204) e na [GK-206](https://pedrolucas0721.atlassian.net/browse/GK-206) (18/12, 18h12), na versão integrada `22d798a`, com interface, API e PostgreSQL locais. O registro veio depois do merge do #104 (17h40), mas os casos foram executados no código final, já na `main`.

| Caso | Resultado registrado pelo Wagner |
|---|---|
| QA-R3-042 | 201, três chaves gravadas, estoque de 0 para 3 na API, no banco e na lista sem recarregar a página; campo limpo |
| QA-R3-043 | Nenhum envio sem jogo ou sem chaves; linhas em branco ignoradas |
| QA-R3-044 e 045 | 409 com as linhas 4 e 2 indicadas, texto preservado, estoque e contagens iguais |
| QA-R3-046 | Falha controlada na segunda inserção: 503, nada gravado. O reenvio grava tudo |
| QA-R3-047 | Dois lotes ao mesmo tempo com uma chave comum: um 201, o outro 409; a chave aparece uma vez |

Além disso: a sincronia do seletor com a gestão de jogos foi conferida, o Cypress passou em 5/5 e a regressão focada, em 19/19. **Seis de seis casos do lote aprovados pelo validador independente.** O Pedro não conta esses casos como execução própria.

## 3\. Regressão local na `main` `22d798a` (prévia do QA-R3-054)

- Ruff sem erros e formatação ok.
- **437 de 437** testes do backend: os 430 da `main` mais os 7 casos do QA. Isso inclui os protocolos GK-70, GK-129 (100×20), GK-128 e GK-110, o inventário GK-49 e os testes do lote.
- **Matriz de autorização com o lote integrado:**
  - QA-R3-039: 401 em 36 chamadas;
  - QA-R3-040: 403 em 6;
  - QA-R3-041: 18 verificações de administrador, rebaixado e desativado.

  Evidência: [GK-200-GK-202-main-22d798a-2026-12-19.json](GK-200-GK-202-main-22d798a-2026-12-19.json).
- Build do frontend ok.

## 4\. Homologação em `22d798a` (só leitura)

- `/saude/versao` e o `versao.json` do site estão em `22d798a`, e o banco responde (PostgreSQL 18.7).
- `/administracao`, `/administracao/jogos` e `/administracao/categorias` sem token: 401.
- O catálogo público tem 23 jogos ativos.
- **Tela (Playwright):**
  - o visitante que abre `/administracao` vai para `/login?retorno=%2Fadministracao`;
  - o catálogo carrega;
  - o vídeo do login (#107) toca sem som em 1440×900, fica oculto em 390 px e aparece parado, com controles, com movimento reduzido;
  - nenhum erro de JavaScript e nenhuma rolagem horizontal.

**Achado:** a homologação roda com `AMBIENTE=producao` e não expõe `/openapi.json` (404, conforme `backend/app/main.py`). O roteiro do smoke usava o OpenAPI para conferir as rotas e pararia sempre lá. A correção está no [PR #110](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/110). Ver a seção 5.

## 5\. Roteiro do smoke QA-R3-052: pré-condições ([PR #110](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/110))

A pedido do Rodrigo, com base no [PR #109](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/109), que foi fechado:

- O roteiro exige `COMMIT_ESPERADO`, `ADMIN_EMAIL` e `ADMIN_SENHA`.
- Antes de gravar qualquer coisa, confere a versão publicada, o banco, as rotas e o login do administrador. As rotas são sondadas sem token (401 esperado), porque a homologação não tem OpenAPI.
- Se algo faltar, para com código 2.
- As contas descartáveis usam senha aleatória, e credenciais e tokens não são impressos.

**Testes locais:**

- Sem variáveis, com commit mal formado, com commit errado, com senha errada e com uma API sem a rota do lote: código 2, sem gravar nada.
- Caminho completo: 24/24, inclusive em modo produção.

O CI do PR passou.

## 6\. Situação da matriz (QA-R3-035 a 054)

| Situação | Casos | Qtd. |
|---|---|---|
| Aprovados na `main` pelo QA | 035 a 041 | 7 |
| Aprovados na `main` pelo validador independente (Wagner) | 042 a 047 | 6 |
| Executado: problema reproduzido | 050 | 1 |
| Aguardando a medição oficial da GK-74 (Rodrigo), que precisa da conta de administrador de teste | 048 e 049 | 2 |
| Aguardando o ajuste da GK-189 | 051 | 1 |
| Previstos para 21/12 (smoke e regressão final; regressão local já verde) | 052 e 054 | 2 |
| Bloqueado: integração Jira–GitHub ainda não configurada ([GK-197](https://pedrolucas0721.atlassian.net/browse/GK-197)) | 053 | 1 |

**Q-08 parcial: 14 de 20** casos executados e aprovados (035 a 047 e 050).

## Pendências

- **Conta de administrador de teste na homologação:** libera a medição da GK-74 (048 e 049), os fluxos de administrador da GK-200 e o smoke completo.
- **GK-197:** sincronização Jira–GitHub. Em 18/12, o Rodrigo vinculou os PRs como links externos, mas o painel "Desenvolvimento" continua vazio.
- **GK-189:** ainda em "Pronto para a Sprint", sem ajuste.
