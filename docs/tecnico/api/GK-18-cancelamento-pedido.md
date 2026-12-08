# GK-18 — Cancelamento de pedido não pago

`POST /pedidos/{pedido_id}/cancelamento` exige JWT de cliente, não recebe corpo e
retorna o mesmo `PedidoDetalhado` de `GET /pedidos/{pedido_id}`. Ao cancelar, o
`status` fica `cancelado`, `chaves` vem vazia e os itens, quantidades e preços
originais permanecem visíveis no pedido e no histórico.

| HTTP | Resultado |
| --- | --- |
| 200 | Pedido pendente cancelado; chaves devolvidas ao estoque |
| 401 | Sessão ausente ou inválida |
| 403 | Perfil diferente de cliente |
| 404 | Pedido inexistente ou de outro cliente, com corpo idêntico |
| 409 | Pedido pago ou já cancelado, com mensagem específica em português |
| 422 | Identificador inválido |
| 503 | Banco ou bloqueio temporariamente indisponível |

O serviço bloqueia a linha do pedido com `FOR UPDATE`, igual ao pagamento. Assim,
na disputa pagar × cancelar, somente quem obtiver o bloqueio primeiro efetiva a
transição; o outro recebe 409. A transição `aguardando_pagamento → cancelado`,
`cancelado_em`, os vínculos das chaves, seus estados e o histórico são alterados
na mesma transação. Qualquer falha desfaz tudo. O gatilho existente de
`catalogo.chaves` sincroniza `chaves_disponiveis`; o serviço não ajusta o
contador manualmente.

A migração `0009_cancelamento_pedido.sql` permite `chave_id` nulo em
`vendas.itens_pedido`. Esse campo era obrigatório e único, impedindo devolver
uma chave para outra reserva sem apagar o item histórico. Ao cancelar, o vínculo
vira nulo, preservando o item e seu preço. A restrição única continua válida
para toda chave vinculada; não foi criada tabela nova. A homologação precisa
receber as migrações pendentes antes de executar esta rota.

Na interface, apenas pedidos `aguardando_pagamento` mostram "Cancelar pedido".
A ação pede confirmação, desabilita pagamento e cancelamento durante o envio,
exibe o resultado da API e atualiza a situação. Um 409 força nova consulta para
mostrar o estado que venceu a disputa. O histórico consulta a API ao ser aberto.

## Rastreabilidade

Os testes de banco em `backend/tests/test_cancelamentos_banco.py` exercitam
QA-R3-010 a 016, incluindo 20 rodadas de pagamento × cancelamento e rollback
injetado após a devolução. O inventário GK-49 e o protocolo GK-70 incluem a
rota. A interface tem cenários Cypress/Cucumber em
`frontend/cypress/e2e/cancelamento-pedido.feature`.

QA independente e aceite do PO permanecem pendentes no Jira; este contrato não
declara a DoD concluída.
