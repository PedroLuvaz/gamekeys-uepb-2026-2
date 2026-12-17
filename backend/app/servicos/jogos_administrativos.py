"""Persistência dos dados de catálogo administrados pela equipe (GK-21)."""

from psycopg.rows import dict_row

from app.db import obter_pool
from app.esquemas.jogos_administrativos import (
    CategoriaAdministrativa,
    DadosDoJogo,
    JogoAdministrativo,
    PaginaAdministrativaDeJogos,
)
from app.servicos.catalogo import JOGOS_POR_PAGINA

CAMPOS_DO_JOGO = """
    id, categoria_id, slug, nome, descricao, preco, plataforma, classificacao, capa_url,
    ativo, chaves_disponiveis
"""


def listar_jogos(pagina: int) -> PaginaAdministrativaDeJogos:
    # Total e página saem do mesmo snapshot, inclusive quando o offset excede a lista.
    with obter_pool().connection() as conexao, conexao.cursor(row_factory=dict_row) as cursor:
        linhas = cursor.execute(
            f"""
            with jogos_paginados as (
                select {CAMPOS_DO_JOGO} from catalogo.jogos
                order by nome, id limit %s offset %s
            )
            select jogos_paginados.*, totais.total
            from (select count(*) as total from catalogo.jogos) as totais
            left join jogos_paginados on true
            order by jogos_paginados.nome, jogos_paginados.id
            """,
            (JOGOS_POR_PAGINA, (pagina - 1) * JOGOS_POR_PAGINA),
        ).fetchall()

    total = linhas[0]["total"]
    return PaginaAdministrativaDeJogos(
        itens=[JogoAdministrativo.model_validate(linha) for linha in linhas if linha["id"]],
        pagina=pagina,
        por_pagina=JOGOS_POR_PAGINA,
        total=total,
        total_paginas=(total + JOGOS_POR_PAGINA - 1) // JOGOS_POR_PAGINA,
    )


def listar_categorias() -> list[CategoriaAdministrativa]:
    with obter_pool().connection() as conexao, conexao.cursor(row_factory=dict_row) as cursor:
        linhas = cursor.execute("select id, nome from catalogo.categorias order by nome").fetchall()
    return [CategoriaAdministrativa.model_validate(linha) for linha in linhas]


def _parametros(dados: DadosDoJogo) -> tuple:
    return (
        dados.categoria_id,
        dados.slug,
        dados.nome,
        dados.descricao,
        dados.preco,
        dados.plataforma,
        dados.classificacao,
        str(dados.capa_url) if dados.capa_url else None,
    )


def cadastrar(dados: DadosDoJogo) -> JogoAdministrativo:
    with obter_pool().connection() as conexao, conexao.cursor(row_factory=dict_row) as cursor:
        linha = cursor.execute(
            f"""
            insert into catalogo.jogos (
                categoria_id, slug, nome, descricao, preco, plataforma, classificacao, capa_url
            ) values (%s, %s, %s, %s, %s, %s, %s, %s)
            returning {CAMPOS_DO_JOGO}
            """,
            _parametros(dados),
        ).fetchone()
        return JogoAdministrativo.model_validate(linha)


def editar(jogo_id: int, dados: DadosDoJogo) -> JogoAdministrativo | None:
    with obter_pool().connection() as conexao, conexao.cursor(row_factory=dict_row) as cursor:
        linha = cursor.execute(
            f"""
            update catalogo.jogos
            set categoria_id = %s, slug = %s, nome = %s, descricao = %s, preco = %s,
                plataforma = %s, classificacao = %s, capa_url = %s
            where id = %s
            returning {CAMPOS_DO_JOGO}
            """,
            (*_parametros(dados), jogo_id),
        ).fetchone()
        return JogoAdministrativo.model_validate(linha) if linha is not None else None


def desativar(jogo_id: int) -> bool:
    with obter_pool().connection() as conexao:
        return bool(
            conexao.execute(
                "update catalogo.jogos set ativo = false where id = %s",
                (jogo_id,),
            ).rowcount
        )
