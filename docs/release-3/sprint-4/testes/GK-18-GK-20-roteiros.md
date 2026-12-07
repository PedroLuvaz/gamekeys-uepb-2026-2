# Roteiros de QA — GK-18 e GK-20

## GameKeys \| Release 3 \| Sprint 4 \| QA: Pedro Lucas Vaz de Andrade \| Cards GK-166 e GK-169 \| Preparado em 07/12/2026

Os dois roteiros foram escritos a partir das decisões de refinamento que o PO (Rodrigo) registrou no Jira em 07/12/2026, às 16h18 ([GK-18](https://pedrolucas0721.atlassian.net/browse/GK-18) e [GK-20](https://pedrolucas0721.atlassian.net/browse/GK-20)). Com elas, o QA-R3-013 e o QA-R3-027 deixam de estar bloqueados por falta de critério e passam a **PLANEJADO**. Nenhum caso foi executado: em 07/12 nenhuma das duas histórias tem PR. Quando o PR chegar, o QA confere o contrato real e ajusta só o que for nome de rota ou de parâmetro, sem mudar o resultado esperado.

**Atenção para quem implementa:** os critérios abaixo são os do PO. Os nomes de rota e de parâmetro marcados como *a confirmar no PR* são sugestão do QA para facilitar o teste, não decisão.

## GK-18 — Cancelar pedido não pago (QA-R3-010 a 016)

**Regras do PO (07/12):**

- Só cancela pedido `aguardando_pagamento` do cliente autenticado.
- Pedido pago: **409**, sem nenhuma alteração.
- Pedido já cancelado: **409**, com mensagem em português dizendo que o pedido já foi cancelado; estoque, chaves e histórico não mudam de novo.
- Pedido inexistente ou de outro cliente: **404**, sem revelar dados de terceiros.
- Pedido, reservas e chaves, estoque e histórico mudam na mesma transação; erro no meio desfaz tudo.
- Na disputa entre pagamento e cancelamento, só uma operação muda o status.

**Rota a confirmar no PR:** `POST /pedidos/{id}/cancelamento` (mesmo padrão de `POST /pedidos/{id}/pagamento`).

**Massa:** clientes A e B, cada um com um pedido `aguardando_pagamento` (2 chaves reservadas) e um pedido pago; administrador ativo. Banco local descartável (`gamekeys_teste`), nunca a homologação.

| Caso | Passos | Resultado esperado | Como conferir |
|---|---|---|---|
| QA-R3-010 | A cancela o próprio pedido aguardando pagamento | 200 com status `cancelado`; as 2 chaves voltam a `disponivel`; `chaves_disponiveis` do jogo sobe 2; o pedido aparece como Cancelado no histórico (GK-23) e não aparece na biblioteca (GK-17) | API + SQL antes e depois (contagem de chaves por status e `chaves_disponiveis`) |
| QA-R3-011 | A tenta cancelar o próprio pedido pago | 409 com mensagem em português; pedido, chaves `vendida` e estoque inalterados | API + SQL antes e depois |
| QA-R3-012 | A tenta cancelar o pedido aguardando pagamento de B; A tenta cancelar um id que não existe | 404 nos dois, com a **mesma** resposta (corpo igual); pedido de B inalterado | API, comparar os dois corpos + SQL do pedido de B |
| QA-R3-013 | A cancela o mesmo pedido duas vezes | 1ª: 200. 2ª: **409** "já foi cancelado"; nenhuma chave muda de novo; estoque igual ao da 1ª; uma única linha `aguardando_pagamento → cancelado` no histórico de status | API + SQL depois de cada chamada |
| QA-R3-014 | Forçar erro depois de mudar o status e antes do commit (pytest com falha injetada) | Rollback completo: status, chaves, estoque e histórico iguais ao estado anterior | pytest em banco isolado |
| QA-R3-015 | Pagar e cancelar o mesmo pedido ao mesmo tempo, 20 rodadas | Em cada rodada só uma operação vence; a outra recebe 409; nenhum pedido pago e cancelado; nenhuma chave `vendida` e `disponivel` ao mesmo tempo; SQL de duplicidade com 0 linhas | pytest concorrente + `backend/qa/sql/chave_em_mais_de_um_pedido.sql` |
| QA-R3-016 | Depois do 010, consultar `vendas.historico_status_pedido` | Uma linha `aguardando_pagamento → cancelado` para o pedido, com data; nada para o pedido de B | SQL |

**Também conferir na mesma execução:** sem token = 401; administrador tentando cancelar = recusado (o cancelamento é do cliente); mensagens das recusas entram no QA-R3-034 (Q-06); a rota nova entra no inventário de titularidade da GK-49 (`backend/tests/test_titularidade_gk49.py`), senão o teste do inventário falha; o protocolo da GK-70 passa a cobrir a linha "Cancelamento do pedido".

## GK-20 — Busca e filtros (QA-R3-025 a 029)

**Regras do PO (07/12):** busca no título sem diferenciar maiúsculas e acentos; filtros por gênero, plataforma e intervalo de preço; busca e filtros sozinhos ou juntos, sempre com interseção; limites de preço inclusivos; ação para limpar os filtros; mensagem em português quando nada for encontrado; com paginação, filtrar antes de paginar e voltar à página 1 ao mudar os critérios; usar só os valores que o catálogo já tem.

**Parâmetros a confirmar no PR:** `GET /jogos?busca=&genero=&plataforma=&preco_min=&preco_max=&pagina=`.

**O que o catálogo tem hoje (conferido na `main` `46a8b83`):** o gênero é a categoria (`catalogo.categorias`, 8 valores na carga: Ação, Aventura, RPG, Estratégia, Esportes, Corrida, Terror e Indie), a plataforma é o texto `catalogo.jogos.plataforma` e o preço é `catalogo.jogos.preco`. Dois cuidados:

1. **Todos os 24 jogos da carga de demonstração são `PC`.** Com essa carga, o filtro de plataforma não separa nada. A massa de teste precisa de ao menos um jogo de outra plataforma, criado só no banco de teste. Na demonstração da Review, o filtro de plataforma vai mostrar sempre os mesmos jogos.
2. **O banco não tem a extensão `unaccent`.** Se a implementação usar uma migração nova para isso, ela também vai esbarrar no bloqueio da homologação ("migrações divergentes") até o DevOps aplicar a `0008` e a nova.

**Massa:** carga de demonstração + 1 jogo de teste com plataforma diferente de `PC` + jogos suficientes para passar de 20 resultados em uma busca.

| Caso | Passos | Resultado esperado | Como conferir |
|---|---|---|---|
| QA-R3-025 | Buscar `lamina`, `LÂMINA`, `Lâmina` e `cidade de neon` | Os três primeiros acham "Lâmina do Sertão"; o último acha "Cidade de Neon" | API + tela |
| QA-R3-026 | Buscar um termo que não existe; combinar um gênero com uma faixa de preço sem jogos | Lista vazia sem erro e mensagem em português de nenhum resultado, com o caminho para limpar a busca | API + tela (mensagem também no QA-R3-034) |
| QA-R3-027 | (a) só gênero; (b) só plataforma; (c) preço com bordas: um jogo de preço exatamente igual ao mínimo e outro igual ao máximo; (d) título + gênero + preço; (e) limpar os filtros | (a) e (b) só jogos com o valor escolhido; (c) os dois jogos das bordas aparecem (limites inclusivos); (d) só a interseção das condições; (e) volta à listagem completa | API + tela, conferindo cada resultado contra uma consulta SQL equivalente |
| QA-R3-028 | Buscar `%`, `_`, `'`, `"` e um termo com mais de 200 caracteres; preço mínimo maior que o máximo; preço negativo | Curingas tratados como texto (nenhum "acha tudo"); nenhuma resposta 500; entradas inválidas recusadas com 422 e mensagem em português | API |
| QA-R3-029 | Busca com mais de 20 resultados; ir à página 2; mudar o filtro estando na página 2 | Páginas sem repetir nem perder jogo, na ordem por nome e id; o total conta só os filtrados; ao mudar o critério a tela volta à página 1 | API + tela |

**Também conferir:** a busca é pública (visitante), então não entra no inventário de rotas com token; o contrato da rota vai para `docs/tecnico/api/`; o Cypress do catálogo segue verde.

## Quando executar

| Momento | O que o QA faz |
|---|---|
| PR aberto | Conferir o contrato contra este roteiro; parecer no PR com os casos executados e o run do CI |
| PR mesclado na `main` | Repetir os casos na versão integrada e atualizar o pré-relatório, a planilha e a Q-08 |
| Homologação liberada | Smoke da busca e do cancelamento junto com o QA-R3-033 |

Se o PR não chegar até 09/12, os casos ficam como **NÃO EXECUTADO — história fora da entrega da Sprint 4** no relatório da Review, sem contar como falha do produto.
