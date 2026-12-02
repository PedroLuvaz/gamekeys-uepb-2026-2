"""GK-17 e GK-49: biblioteca de chaves do cliente autenticado.

A titularidade é aplicada na própria consulta: o único filtro de dono é o id do cliente
da sessão, e a rota não recebe identificador de cliente, pedido ou chave. Por isso não
existe entrada que permita ler a biblioteca de outra pessoa.
"""

from psycopg.rows import dict_row

from app.db import obter_pool
from app.esquemas.biblioteca import Biblioteca, ChaveNaBiblioteca, JogoNaBiblioteca
from app.esquemas.clientes import ClienteCadastrado
from app.servicos.carrinho import ClienteNaoPermitido

# Só pedidos entregues e chaves vendidas: o código nunca sai do banco antes da entrega
# (mesma regra da GK-16), e uma chave invalidada depois não aparece como utilizável.
# O jogo não é filtrado por "ativo": quem comprou continua dono da chave mesmo se o
# jogo sair do catálogo.
_CONSULTA = (
    "select j.id as jogo_id, j.slug, j.nome, j.capa_url,"
    " c.codigo, p.id as pedido_id, p.entregue_em"
    " from vendas.pedidos p"
    " join vendas.itens_pedido i on i.pedido_id = p.id"
    " join catalogo.chaves c on c.id = i.chave_id"
    " join catalogo.jogos j on j.id = i.jogo_id"
    " where p.usuario_id = %s and p.status = 'entregue' and c.status = 'vendida'"
    " order by j.nome, j.id, p.entregue_em desc, i.id"
)


def consultar_biblioteca(cliente: ClienteCadastrado) -> Biblioteca:
    if cliente.perfil != "cliente":
        raise ClienteNaoPermitido
    with obter_pool().connection() as conexao, conexao.cursor(row_factory=dict_row) as cursor:
        linhas = cursor.execute(_CONSULTA, (cliente.id,)).fetchall()

    jogos: dict[int, JogoNaBiblioteca] = {}
    for linha in linhas:
        jogo = jogos.get(linha["jogo_id"])
        if jogo is None:
            jogo = jogos[linha["jogo_id"]] = JogoNaBiblioteca(
                jogo_id=linha["jogo_id"],
                slug=linha["slug"],
                nome=linha["nome"],
                capa_url=linha["capa_url"],
                chaves=[],
            )
        jogo.chaves.append(
            ChaveNaBiblioteca(
                codigo=linha["codigo"],
                pedido_id=linha["pedido_id"],
                entregue_em=linha["entregue_em"],
            )
        )
    return Biblioteca(total_chaves=len(linhas), jogos=list(jogos.values()))
