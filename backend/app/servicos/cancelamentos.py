"""GK-18: cancelamento atômico de pedido pendente e devolução das chaves."""

from app.db import obter_pool
from app.esquemas.clientes import ClienteCadastrado
from app.esquemas.pedidos import PedidoDetalhado
from app.servicos.carrinho import ClienteNaoPermitido
from app.servicos.pagamentos import PedidoNaoEncontrado, _detalhar
from app.servicos.status_pedidos import alterar_status


class PedidoNaoCancelavel(ValueError):
    """Pedido pago, entregue ou já cancelado."""


def cancelar_pedido(cliente: ClienteCadastrado, pedido_id: int) -> PedidoDetalhado:
    if cliente.perfil != "cliente":
        raise ClienteNaoPermitido
    with obter_pool().connection() as conexao, conexao.transaction():
        conexao.execute("set local lock_timeout = '2s'; set local statement_timeout = '5s'")
        # O pagamento usa o mesmo bloqueio; apenas uma das duas transições vence.
        pedido = conexao.execute(
            "select status, valor_total from vendas.pedidos"
            " where id = %s and usuario_id = %s for update",
            (pedido_id, cliente.id),
        ).fetchone()
        if not pedido:
            raise PedidoNaoEncontrado
        status, valor_total = pedido
        if status != "aguardando_pagamento":
            raise PedidoNaoCancelavel(status)

        chaves = conexao.execute(
            "select chave_id from vendas.itens_pedido where pedido_id = %s order by id",
            (pedido_id,),
        ).fetchall()
        ids = [chave_id for (chave_id,) in chaves]
        if not ids or any(chave_id is None for chave_id in ids):
            raise RuntimeError("Chaves do pedido em estado inconsistente")

        alterar_status(conexao, pedido_id, status, "cancelado", cliente.id)
        conexao.execute(
            "update vendas.pedidos set cancelado_em = now() where id = %s", (pedido_id,)
        )
        liberados = conexao.execute(
            "update vendas.itens_pedido set chave_id = null"
            " where pedido_id = %s and chave_id is not null",
            (pedido_id,),
        ).rowcount
        devolvidas = conexao.execute(
            "update catalogo.chaves set status = 'disponivel'"
            " where id = any(%s) and status = 'reservada'",
            (ids,),
        ).rowcount
        if liberados != len(ids) or devolvidas != len(ids):
            raise RuntimeError("Chaves do pedido em estado inconsistente")
        return _detalhar(conexao, pedido_id, "cancelado", valor_total)
