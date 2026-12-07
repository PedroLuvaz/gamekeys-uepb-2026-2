from decimal import Decimal
from typing import Annotated

import psycopg
from fastapi import APIRouter, HTTPException, Path, Query

from app.db import BancoNaoConfigurado
from app.esquemas.catalogo import DetalheDoJogo, PaginaDeJogos
from app.servicos import catalogo

router = APIRouter(prefix="/jogos", tags=["catálogo"])


@router.get("", response_model=PaginaDeJogos)
def listar_jogos(
    pagina: Annotated[int, Query(ge=1, le=2_147_483_647, description="Página, a partir de 1")] = 1,
    busca: Annotated[str | None, Query(max_length=150)] = None,
    genero: Annotated[str | None, Query(min_length=1, max_length=60)] = None,
    plataforma: Annotated[str | None, Query(min_length=1, max_length=80)] = None,
    preco_min: Annotated[Decimal | None, Query(ge=0, le=99_999_999.99)] = None,
    preco_max: Annotated[Decimal | None, Query(ge=0, le=99_999_999.99)] = None,
) -> PaginaDeJogos:
    """Filtra jogos ativos antes da paginação, mantendo o contrato da GK-9."""
    if preco_min is not None and preco_max is not None and preco_min > preco_max:
        raise HTTPException(status_code=422, detail="O preço mínimo não pode exceder o máximo.")
    try:
        if all(valor is None for valor in (busca, genero, plataforma, preco_min, preco_max)):
            return catalogo.listar_jogos(pagina)
        return catalogo.listar_jogos(pagina, busca, genero, plataforma, preco_min, preco_max)
    except (BancoNaoConfigurado, psycopg.Error) as erro:
        # Não devolver erros do driver: podem conter dados da conexão ou SQL.
        raise HTTPException(
            status_code=503, detail="Catálogo indisponível. Tente novamente mais tarde."
        ) from erro


@router.get("/filtros")
def listar_filtros() -> dict[str, list[str]]:
    """Opções derivadas dos jogos ativos, sem lista fixa no frontend."""
    try:
        return catalogo.opcoes_de_filtro()
    except (BancoNaoConfigurado, psycopg.Error) as erro:
        raise HTTPException(
            status_code=503, detail="Catálogo indisponível. Tente novamente mais tarde."
        ) from erro


@router.get("/{jogo_id}", response_model=DetalheDoJogo)
def detalhe_do_jogo(
    jogo_id: Annotated[int, Path(ge=1, le=9_223_372_036_854_775_807)],
) -> DetalheDoJogo:
    """Consulta um jogo ativo pelo identificador, com a mesma disponibilidade da listagem."""
    try:
        jogo = catalogo.consultar_jogo(jogo_id)
    except (BancoNaoConfigurado, psycopg.Error) as erro:
        raise HTTPException(
            status_code=503, detail="Catálogo indisponível. Tente novamente mais tarde."
        ) from erro
    if jogo is None:
        raise HTTPException(status_code=404, detail="Jogo não encontrado.")
    return jogo
