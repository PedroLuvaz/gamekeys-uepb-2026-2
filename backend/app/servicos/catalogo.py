"""Consulta pública de jogos ativos (GK-84 e GK-20)."""

from decimal import Decimal
from unicodedata import combining, normalize

from psycopg.rows import dict_row

from app.db import obter_pool
from app.esquemas.catalogo import DetalheDoJogo, Disponibilidade, JogoNoCatalogo, PaginaDeJogos

JOGOS_POR_PAGINA = 20

# Uma única consulta mantém o total e a página no mesmo retrato dos dados.
# O LEFT JOIN preserva o total mesmo com catálogo vazio ou página além da última.
CONSULTA_PAGINADA = """
    with filtrados as (
        select j.id, j.slug, j.nome, j.capa_url, j.preco, j.chaves_disponiveis
        from catalogo.jogos j
        join catalogo.categorias c on c.id = j.categoria_id
        where j.ativo
          and (%s::text is null or position(%s in
            translate(lower(j.nome), 'áàâãäéèêëíìîïóòôõöúùûüç',
                                      'aaaaaeeeeiiiiooooouuuuc')) > 0)
          and (%s::text is null or lower(c.nome) = lower(%s))
          and (%s::text is null or lower(j.plataforma) = lower(%s))
          and (%s::numeric is null or j.preco >= %s)
          and (%s::numeric is null or j.preco <= %s)
    ), pagina as (
        select * from filtrados
        order by nome, id
        limit %s offset %s
    )
    select pagina.*, totais.total
    from (select count(*) as total from filtrados) as totais
    left join pagina on true
    order by pagina.nome, pagina.id
"""


def disponibilidade_do_jogo(chaves_disponiveis: int) -> Disponibilidade:
    """Regra da Sprint 1; reutilizar na consulta de detalhe da GK-10."""
    return Disponibilidade.DISPONIVEL if chaves_disponiveis > 0 else Disponibilidade.ESGOTADO


def normalizar_termo(termo: str) -> str:
    return "".join(letra for letra in normalize("NFD", termo.casefold()) if not combining(letra))


def opcoes_de_filtro() -> dict[str, list[str]]:
    with obter_pool().connection() as conexao, conexao.cursor(row_factory=dict_row) as cursor:
        generos = cursor.execute(
            "select distinct c.nome from catalogo.jogos j "
            "join catalogo.categorias c on c.id = j.categoria_id "
            "where j.ativo order by c.nome"
        ).fetchall()
        plataformas = cursor.execute(
            "select distinct plataforma from catalogo.jogos where ativo order by plataforma"
        ).fetchall()
    return {
        "generos": [linha["nome"] for linha in generos],
        "plataformas": [linha["plataforma"] for linha in plataformas],
    }


def listar_jogos(
    pagina: int = 1,
    busca: str | None = None,
    genero: str | None = None,
    plataforma: str | None = None,
    preco_min: Decimal | None = None,
    preco_max: Decimal | None = None,
) -> PaginaDeJogos:
    deslocamento = (pagina - 1) * JOGOS_POR_PAGINA
    termo = normalizar_termo(busca.strip()) if busca else None
    if not termo:
        termo = None
    parametros = (
        termo,
        termo,
        genero,
        genero,
        plataforma,
        plataforma,
        preco_min,
        preco_min,
        preco_max,
        preco_max,
        JOGOS_POR_PAGINA,
        deslocamento,
    )
    with obter_pool().connection() as conexao, conexao.cursor(row_factory=dict_row) as cursor:
        cursor.execute(CONSULTA_PAGINADA, parametros)
        linhas = cursor.fetchall()

    total = linhas[0]["total"]
    itens = [
        JogoNoCatalogo(
            id=linha["id"],
            slug=linha["slug"],
            nome=linha["nome"],
            capa_url=linha["capa_url"],
            preco=linha["preco"],
            disponibilidade=disponibilidade_do_jogo(linha["chaves_disponiveis"]),
        )
        for linha in linhas
        if linha["id"] is not None
    ]
    return PaginaDeJogos(
        itens=itens,
        pagina=pagina,
        por_pagina=JOGOS_POR_PAGINA,
        total=total,
        total_paginas=(total + JOGOS_POR_PAGINA - 1) // JOGOS_POR_PAGINA,
    )


def consultar_jogo(jogo_id: int) -> DetalheDoJogo | None:
    """Reutiliza os dados e a disponibilidade do catálogo, sem expor jogos inativos."""
    with obter_pool().connection() as conexao, conexao.cursor(row_factory=dict_row) as cursor:
        linha = cursor.execute(
            "select j.id, j.slug, j.nome, j.capa_url, j.preco, j.chaves_disponiveis,"
            " j.descricao, c.nome as genero, j.plataforma, j.classificacao"
            " from catalogo.jogos j join catalogo.categorias c on c.id = j.categoria_id"
            " where j.id = %s and j.ativo",
            (jogo_id,),
        ).fetchone()
    if linha is None:
        return None
    return DetalheDoJogo(
        id=linha["id"],
        slug=linha["slug"],
        nome=linha["nome"],
        capa_url=linha["capa_url"],
        preco=linha["preco"],
        disponibilidade=disponibilidade_do_jogo(linha["chaves_disponiveis"]),
        descricao=linha["descricao"],
        genero=linha["genero"],
        plataforma=linha["plataforma"],
        classificacao=linha["classificacao"],
    )
