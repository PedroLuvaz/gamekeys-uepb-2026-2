# GK-17 — Biblioteca de chaves

## Entrega e fronteiras

O cliente vê, agrupadas por jogo, todas as chaves que recebeu nos pedidos entregues
(GK-16). A tela usa a lista vazia para convidar ao catálogo (cenário 2).

A proteção da GK-49 está na própria consulta: o dono vem só do token. A rota não recebe
identificador de cliente, pedido ou chave, e parâmetros extras na URL são ignorados.
A comprovação independente do acesso cruzado é da GK-70.

A tela `/biblioteca` e o botão de copiar fazem parte da GK-171 (seção [Tela](#tela-gk-171)).

## Endpoint

### `GET /biblioteca`

Exige `Authorization: Bearer <token>` de uma conta de cliente.

Resposta HTTP 200:

```json
{
  "total_chaves": 2,
  "jogos": [
    {
      "jogo_id": 3,
      "slug": "lenda-esquecida",
      "nome": "Lenda Esquecida",
      "capa_url": "/capas/lenda-esquecida.webp",
      "chaves": [
        {"codigo": "XXXX-XXXX-XXXX", "pedido_id": 7, "entregue_em": "2026-12-02T13:00:00Z"},
        {"codigo": "YYYY-YYYY-YYYY", "pedido_id": 7, "entregue_em": "2026-12-02T13:00:00Z"}
      ]
    }
  ]
}
```

Sem compras entregues: `{"total_chaves": 0, "jogos": []}`.

A resposta sai com `Cache-Control: no-store`: ela traz códigos de ativação, então nenhum cliente HTTP, proxy ou navegador compartilhado pode guardá-la.

Regras:

- Entram só pedidos com status `entregue` e chaves com status `vendida`. Pedido aguardando
  pagamento ou cancelado não mostra código, e uma chave invalidada depois da entrega deixa
  de aparecer.
- Jogo desativado depois da compra continua na biblioteca: quem comprou segue dono da chave.
- Ordem: jogos por nome; dentro do jogo, entrega mais recente primeiro.

## Erros

| HTTP | Quando | Mensagem |
|---|---|---|
| 401 | Sem token, token inválido ou expirado | padrão da autenticação |
| 403 | Perfil diferente de cliente | "A biblioteca de chaves é exclusiva de clientes." |
| 503 | Banco indisponível ou tempo limite | "Biblioteca temporariamente indisponível. Tente novamente em instantes." |

O 503 nunca repete o erro do driver, que pode conter dados da conexão.

## Testes

- `backend/tests/test_biblioteca.py`: contrato, 401, 403 e 503 sem banco.
- `backend/tests/test_biblioteca_banco.py`: JWT e PostgreSQL reais no `gamekeys_teste` local:
  - agrupamento por jogo com os mesmos códigos entregues no pagamento (QA-R3-001);
  - biblioteca vazia (QA-R3-003);
  - pedido não pago sem código (QA-R3-004);
  - dois clientes, cada um vendo só as próprias chaves, inclusive com o id do outro na URL (QA-R3-022 e QA-R3-024);
  - administrador e visitante recusados (QA-R3-005);
  - jogo desativado;
  - chave invalidada.

## Tela (GK-171)

`/biblioteca`, no menu "Minha biblioteca" do cliente. O pedido entregue também tem o link
"Ver todas as minhas chaves na biblioteca".

- Mostra um cartão por jogo, com a capa e as chaves. Cada chave traz o pedido de origem,
  a data de entrega e o botão "Copiar".
- A cópia usa a área de transferência do navegador. Se ela for bloqueada, a tela pede para
  copiar manualmente, e o código continua selecionável.
- Estados: carregando, vazia (convite ao catálogo), erro com "Tentar novamente", 401
  (volta ao login com retorno a `/biblioteca`) e 403 para administrador.
- A resposta é conferida antes de aparecer: se o total não bate com as chaves recebidas ou
  se algum código se repete, a tela mostra erro em vez de dados incorretos.

Testes da tela:

- `frontend/cypress/e2e/biblioteca.feature`: nove cenários com a API simulada.
- `frontend/cypress/integracao/checkout-real.cy.ts`: com API e PostgreSQL reais, a
  biblioteca vazia e a compra paga cuja chave aparece só para o dono.

