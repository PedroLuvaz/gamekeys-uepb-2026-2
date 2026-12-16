"""GK-21/GK-50: operação do catálogo restrita ao perfil administrador."""

from collections.abc import Iterator
from contextlib import contextmanager
from typing import Annotated

import psycopg
from fastapi import APIRouter, Depends, HTTPException, Path, Query, Response

from app.db import BancoNaoConfigurado
from app.esquemas.jogos_administrativos import (
    ID_POSTGRES_MAX,
    CategoriaAdministrativa,
    DadosDoJogo,
    JogoAdministrativo,
    PaginaAdministrativaDeJogos,
)
from app.rotas.autorizacao import administrador_atual
from app.servicos import jogos_administrativos

router = APIRouter(
    prefix="/administracao",
    tags=["administração"],
    dependencies=[Depends(administrador_atual)],
    responses={
        401: {"description": "Autenticação ausente, inválida ou expirada."},
        403: {"description": "Conta sem perfil de administrador."},
        503: {"description": "Serviço temporariamente indisponível."},
    },
)
JogoId = Annotated[int, Path(ge=1, le=ID_POSTGRES_MAX)]


@contextmanager
def erros_do_catalogo_administrativo() -> Iterator[None]:
    try:
        yield
    except psycopg.errors.UniqueViolation as erro:
        raise HTTPException(409, "Já existe um jogo com esse slug.") from erro
    except psycopg.errors.ForeignKeyViolation as erro:
        raise HTTPException(422, "Selecione uma categoria existente.") from erro
    except (BancoNaoConfigurado, psycopg.Error) as erro:
        raise HTTPException(503, "Administração de jogos indisponível. Tente novamente.") from erro


@router.get("/jogos")
def listar_jogos(
    pagina: Annotated[int, Query(ge=1, le=2_147_483_647)] = 1,
) -> PaginaAdministrativaDeJogos:
    with erros_do_catalogo_administrativo():
        return jogos_administrativos.listar_jogos(pagina)


@router.get("/categorias")
def listar_categorias() -> list[CategoriaAdministrativa]:
    with erros_do_catalogo_administrativo():
        return jogos_administrativos.listar_categorias()


@router.post("/jogos", status_code=201)
def cadastrar_jogo(dados: DadosDoJogo) -> JogoAdministrativo:
    with erros_do_catalogo_administrativo():
        return jogos_administrativos.cadastrar(dados)


@router.put("/jogos/{jogo_id}")
def editar_jogo(jogo_id: JogoId, dados: DadosDoJogo) -> JogoAdministrativo:
    with erros_do_catalogo_administrativo():
        jogo = jogos_administrativos.editar(jogo_id, dados)
    if jogo is None:
        raise HTTPException(404, "Jogo não encontrado.")
    return jogo


@router.delete("/jogos/{jogo_id}", status_code=204)
def desativar_jogo(jogo_id: JogoId) -> Response:
    with erros_do_catalogo_administrativo():
        desativado = jogos_administrativos.desativar(jogo_id)
    if not desativado:
        raise HTTPException(404, "Jogo não encontrado.")
    return Response(status_code=204)
