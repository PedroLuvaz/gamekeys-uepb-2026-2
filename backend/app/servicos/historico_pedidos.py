"""GK-23: histórico paginado, sempre restrito ao cliente autenticado."""

from psycopg.rows import dict_row

from app.db import obter_pool
from app.esquemas.clientes import ClienteCadastrado
from app.esquemas.pedidos import HistoricoDePedidos, ResumoDoPedido
from app.servicos.carrinho import ClienteNaoPermitido

POR_PAGINA = 20


def consultar(cliente: ClienteCadastrado, pagina: int) -> HistoricoDePedidos:
    if cliente.perfil != "cliente":
        raise ClienteNaoPermitido
    # Uma instrução mantém contagem e página no mesmo snapshot. As duas consultas
    # filtram pelo usuário da sessão; nenhum identificador do cliente vem da URL.
    with obter_pool().connection() as conexao:
        with conexao.cursor(row_factory=dict_row) as cursor:
            linhas = cursor.execute(
                "with contagem as ("
                " select count(*) as total from vendas.pedidos where usuario_id = %s"
                "), pagina as ("
                " select id as pedido_id, status, valor_total, criado_em"
                " from vendas.pedidos where usuario_id = %s"
                " order by criado_em desc, id desc limit %s offset %s"
                ") select contagem.total, pagina.* from contagem left join pagina on true"
                " order by pagina.criado_em desc, pagina.pedido_id desc",
                (cliente.id, cliente.id, POR_PAGINA, (pagina - 1) * POR_PAGINA),
            ).fetchall()
    total = linhas[0]["total"]
    return HistoricoDePedidos(
        itens=[ResumoDoPedido.model_validate(linha) for linha in linhas if linha["pedido_id"]],
        pagina=pagina,
        por_pagina=POR_PAGINA,
        total=total,
        total_paginas=(total + POR_PAGINA - 1) // POR_PAGINA,
    )
