"""GK-19: entrada autenticada e autorizada da área administrativa.

GK-22 / GK-51: cadastro de chaves em lote, tudo ou nada.
"""

from typing import Annotated

import psycopg
from fastapi import APIRouter, Depends, HTTPException, Path
from fastapi.responses import JSONResponse
from psycopg_pool import PoolTimeout

from app.db import BancoNaoConfigurado
from app.esquemas.chaves import LoteCadastrado, LoteDeChaves, LoteRecusado
from app.esquemas.clientes import ClienteCadastrado
from app.rotas.autorizacao import administrador_atual
from app.servicos import chaves_em_lote

router = APIRouter(prefix="/administracao", tags=["administração"])

RESPOSTAS_ADMIN = {
    401: {"description": "Autenticação ausente, inválida ou expirada."},
    403: {"description": "Conta sem perfil de administrador."},
    503: {"description": "Autenticação temporariamente indisponível."},
}


@router.get("", response_model=ClienteCadastrado, responses=RESPOSTAS_ADMIN)
def consultar_acesso(
    administrador: Annotated[ClienteCadastrado, Depends(administrador_atual)],
) -> ClienteCadastrado:
    """Confirma o acesso usando o usuário ativo e seu perfil vigente no banco."""
    return administrador


@router.post(
    "/jogos/{jogo_id}/chaves/lote",
    status_code=201,
    response_model=LoteCadastrado,
    responses={
        **RESPOSTAS_ADMIN,
        404: {"description": "Jogo não encontrado."},
        409: {
            "model": LoteRecusado,
            "description": "Chave repetida no lote ou já cadastrada. Nada foi gravado.",
        },
        422: {"description": "Lote vazio, grande demais ou com chave longa. Nada foi gravado."},
        503: {"description": "Banco indisponível. Nada foi gravado."},
    },
)
def cadastrar_chaves_em_lote(
    jogo_id: Annotated[int, Path(ge=1, le=9223372036854775807)],
    lote: LoteDeChaves,
    administrador: Annotated[ClienteCadastrado, Depends(administrador_atual)],
):
    """Grava o lote inteiro ou nada. A resposta de recusa aponta a linha de cada problema."""
    try:
        return chaves_em_lote.cadastrar_lote(administrador, jogo_id, lote.codigos)
    except chaves_em_lote.LoteInvalido as erro:
        return JSONResponse(
            status_code=409 if erro.conflito else 422,
            content={
                "detail": erro.mensagem,
                "problemas": [p.model_dump() for p in erro.problemas],
            },
        )
    except chaves_em_lote.JogoNaoEncontrado as erro:
        raise HTTPException(404, "Jogo não encontrado.") from erro
    except (BancoNaoConfigurado, psycopg.Error, PoolTimeout) as erro:
        raise HTTPException(
            503, "Cadastro de chaves temporariamente indisponível. Nenhuma chave foi gravada."
        ) from erro
