# Registro de QA — 21/12/2026

## GameKeys \| Release 3 \| Sprint 5 \| QA: Pedro Lucas Vaz de Andrade \| Cards GK-189 (GK-210) e GK-195 (GK-222)

Reteste QA-R3-051 da [GK-189](https://pedrolucas0721.atlassian.net/browse/GK-189): visibilidade do botão "Confirmar pagamento" no celular. Horários de Fortaleza.

## 1\. Primeira execução: sem ajuste no código (manhã, `e7e8f50`)

- **Pedido:** às 00h44, o PO comentou na GK-189 que o ajuste mobile estava feito e pediu o reteste.
- **O que o QA encontrou no código:** nenhum PR, branch ou commit da GK-189 no GitHub. `frontend/src/Pedido.tsx` estava igual ao de `245b133`, a versão da reprodução de 15/12 (QA-R3-050).
- **Execução, às 11h06:** roteiro [`qa_gk189_mobile.cjs`](qa/qa_gk189_mobile.cjs) em `e7e8f50`, com o site em build de produção, a API local e um banco de teste local. Nada foi gravado na homologação. Os 3 pedidos de teste foram cancelados.

| Aparelho | Botão visível sem rolar | Rolagem necessária | Altura do botão |
|---|---|---|---|
| Android 360×800 | Sim (no limite: termina em 766 de 800 px) | 0 | 39 px |
| Pixel 7 (412×839) | Sim | 0 | 39 px |
| iPhone 13 (390×664) | **Não** | **102 px** | 39 px |

- **Resultado: reprovado.** O problema de 15/12 continuava. Captura: [antes, iPhone 13](evidencias/GK-189-051-iPhone-13-e7e8f50-antes.png).

## 2\. Ajuste (PR #114 → PR #115)

- **PR #114:** o Rodrigo abriu o [PR #114](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/114), a partir de um fork. O CI passou, mas o Vercel recusou o preview: "Authorization required to deploy". O autor do commit não era a conta autorizada.
- **PR #115:** a pedido do Rodrigo, o Pedro reaplicou o mesmo código no [PR #115](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/pull/115).
  - **Arquivos:** só `frontend/src/Pedido.tsx` e `frontend/src/styles.css`.
  - **Classe nova:** `pedido-pagina`, na página do pedido.
  - **Até 900 px:** o resumo vem antes dos itens.
  - **Até 640 px:** o botão ocupa a largura do resumo e tem altura mínima de 48 px.
  - **Sem mudança:** lógica, eventos e atributos `data-cy`.
- **Verificação do #115:** build, Prettier e `git diff --check` passaram, o CI ficou verde e o preview foi publicado. O #114 foi fechado.
- **Independência:** o desenho da mudança é do Rodrigo. O commit do #115 é do Pedro, só para destravar o Vercel. O PR foi revisado e aprovado pelo Rodrigo, que o mesclou às 13h50.
- **Publicação:** `main` e homologação em `2b18bc8`, com [CI #558](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50850647433) e [homologação #45](https://github.com/PedroLuvaz/gamekeys-uepb-2026-2/actions/runs/50851250390) verdes.

## 3\. Reteste oficial na homologação (tarde, `2b18bc8`)

- **Por que na homologação:** o preview do Vercel exige login ("Vercel Authentication"), então o reteste foi feito depois do merge.
- **Execução, às 15h18:** o mesmo roteiro, em `https://gamekeys-web.vercel.app`, com `/saude/versao` e `versao.json` em `2b18bc8`.
  - Em cada aparelho, o roteiro cria uma conta descartável, coloca um jogo de R$ 19,90 no carrinho e abre o pedido.
  - Ele mede o botão sem pagar, para não consumir estoque, e cancela o pedido no fim.

| Aparelho | Botão visível sem rolar | Rolagem necessária | Altura do botão | Rolagem horizontal | Pedido cancelado |
|---|---|---|---|---|---|
| Android 360×800 | Sim | 0 | 48 px | Não | Sim |
| Pixel 7 (412×839) | Sim | 0 | 48 px | Não | Sim |
| iPhone 13 (390×664) | Sim (antes: 102 px de rolagem) | 0 | 48 px (antes: 39 px) | Não | Sim |

- **Ordem da tela no celular:** cabeçalho, "Continuar comprando", resumo com o total, formas de pagamento e "Confirmar pagamento". A tabela de itens vem depois. Capturas: [iPhone 13](evidencias/GK-189-051-iPhone-13-2b18bc8.png) e [Android 360×800](evidencias/GK-189-051-Android-360x800-2b18bc8.png).
- **Pagamento e regressão do checkout:** o CI #558 de `2b18bc8` está verde, inclusive o `checkout-real.cy.ts`, que confirma o pagamento pela API real.
- **Depois do teste:** o catálogo público continua com 23 jogos.
- **Evidência:** [GK-189-QA-R3-051-2b18bc8-2026-12-21.json](GK-189-QA-R3-051-2b18bc8-2026-12-21.json), sem e-mails, senhas nem tokens.
- **Resultado do QA-R3-051: aprovado.** O botão é encontrado sem rolagem nos três tamanhos e passa dos 44 px recomendados para toque.

## 4\. Matriz da Sprint 5 (QA-R3-035 a 054), situação final do QA

| Situação | Casos | Qtd. |
|---|---|---|
| Aprovados pelo QA na `main` | 035 a 041 | 7 |
| Aprovados pelo validador independente (Wagner) | 042 a 047 | 6 |
| Aprovados: medição do Rodrigo revisada pelo QA (GK-208) | 048 e 049 | 2 |
| Aprovado: reteste da GK-189 na homologação | 051 | 1 |
| Aprovado: smoke executado pelo Rodrigo com o roteiro do QA | 052 | 1 |
| Aprovado: regressão final | 054 | 1 |
| Aprovado com ressalva: histórico da GK-22, GK-51 e GK-196 ausente no painel do Jira | 053 | 1 |
| Executado: problema reproduzido (deu origem à GK-189, agora corrigida) | 050 | 1 |

**Q-08: 20 de 20 casos executados (100%).** São 18 aprovados, 1 aprovado com ressalva (053) e 1 de reprodução (050), resolvido pelo 051.

**Efeito no parecer:** a ressalva da GK-189 sai. O parecer continua **aprovado com ressalvas**, agora por dois motivos: o histórico da integração Jira–GitHub (053) e a saída do smoke ainda não anexada. O aceite da GK-189 é do PO.
