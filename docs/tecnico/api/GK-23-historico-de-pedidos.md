# GK-23 — Histórico de pedidos

Responsável: Wagner Tiburcio da Silva Junior. Sprint 4 / Release 3.
Implementação: GK-156 e GK-157. QA independente: Pedro (GK-158). Aceite: Rodrigo (PO).

## Contrato

`GET /pedidos?pagina=1`, com `Authorization: Bearer <sessão>` de cliente ativo.
O usuário e seu perfil vigente vêm da autenticação existente, consultada no banco.
Não existe parâmetro para selecionar o dono do histórico; parâmetros adicionais
não substituem o cliente da sessão.

```json
{
  "itens": [{
    "pedido_id": 123,
    "status": "entregue",
    "valor_total": "39.80",
    "criado_em": "2026-12-02T15:30:00Z"
  }],
  "pagina": 1,
  "por_pagina": 20,
  "total": 1,
  "total_paginas": 1
}
```

Os status são `aguardando_pagamento`, `pago`, `entregue` e `cancelado`.
Valores são decimais serializados como texto. O total é o valor persistido em
`vendas.pedidos`, sem recalcular preços do catálogo. A data é um instante com fuso;
a interface a apresenta no horário local do navegador, em português.

| Situação | Resposta |
| --- | --- |
| Cliente com pedidos | 200, página ordenada por `criado_em DESC, id DESC` |
| Sem pedidos | 200, lista vazia e totais zero |
| Página além do total | 200, lista vazia, contagem preservada |
| Sessão ausente, inválida, expirada ou conta inativa | 401 |
| Perfil diferente de cliente | 403 |
| Página fora do intervalo inteiro 1–2.147.483.647 | 422 |
| Banco indisponível | 503, mensagem genérica em português |

`GET /pedidos/{id}` mantém o contrato existente: 404 idêntico para pedido
inexistente e alheio. Códigos só aparecem no detalhe do próprio pedido entregue;
não são consultados ou retornados pelo histórico.

## Consulta, escala e migração

Uma única instrução SQL produz a contagem e a página no mesmo snapshot, evitando
divergência entre as duas leituras e consultas por item. Ambas filtram pelo
`usuario_id` da sessão com parâmetros SQL. O desempate por ID torna a ordenação
determinística. A página é limitada a 20 registros no servidor.

`0008_historico_pedidos.sql` cria o índice composto
`(usuario_id, criado_em DESC, id DESC)`. Só o responsável pelas migrações aplica
essa mudança; a aplicação continua com seu usuário normal e pool existente.
Nenhuma migração em banco remoto foi executada nesta implementação.

A contagem e páginas muito profundas ainda têm custo proporcional ao histórico
do cliente. Se o volume justificar, medir a consulta e migrar o contrato para
cursor; a API atual preserva o padrão de páginas do catálogo.

## Interface e verificação

`/pedidos?pagina=N` oferece **Meus pedidos** para clientes, cartões com status,
data e total, detalhe do pedido e paginação. Há carregamento, vazio, página fora
do total, erro com nova tentativa e retorno ao login após 401. A resposta é
validada antes da exibição. As consultas usam `no-store`, cancelamento e descarte
da resposta quando a tela é desmontada.

| Camada | Evidência automatizada |
| --- | --- |
| API/JWT | `backend/tests/test_historico_pedidos.py` |
| PostgreSQL local | `backend/tests/test_historico_pedidos_banco.py` |
| Interface | `frontend/cypress/e2e/historico.feature` (12 cenários) |
| Tela + API + PostgreSQL | Dois cenários GK-23 em `checkout-real.cy.ts` |

Os testes de banco recusam hosts remotos e exigem `gamekeys_teste` local. Os
cenários integrados reutilizam dados isolados e limpeza do checkout. O protocolo
de acesso cruzado da GK-70 complementa a regressão; biblioteca e sua proteção
seguem as entregas GK-17/GK-49. Revisão de Pedro e aceite de Rodrigo são etapas
distintas da validação de autoria própria.
