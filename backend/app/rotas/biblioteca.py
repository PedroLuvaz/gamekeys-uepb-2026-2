"""GK-17: biblioteca de chaves do cliente da sessão."""

from typing import Annotated

import psycopg
from fastapi import APIRouter, Depends, HTTPException, Response
from psycopg_pool import PoolTimeout

from app.db import BancoNaoConfigurado
from app.esquemas.biblioteca import Biblioteca
from app.esquemas.clientes import ClienteCadastrado
from app.rotas.autenticacao import usuario_atual
from app.servicos import biblioteca, carrinho

router = APIRouter(prefix="/biblioteca", tags=["biblioteca"])


@router.get(
    "",
    response_model=Biblioteca,
    responses={
        401: {"description": "Autenticação ausente, inválida ou expirada."},
        403: {"description": "Perfil diferente de cliente."},
        503: {"description": "Banco indisponível ou tempo limite excedido."},
    },
)
def consultar_minha_biblioteca(
    cliente: Annotated[ClienteCadastrado, Depends(usuario_atual)],
    resposta: Response,
) -> Biblioteca:
    """Lista, por jogo, as chaves entregues ao cliente da sessão."""
    # A resposta traz códigos de ativação: nenhum cliente HTTP, proxy ou navegador
    # compartilhado pode guardá-la.
    resposta.headers["Cache-Control"] = "no-store"
    try:
        return biblioteca.consultar_biblioteca(cliente)
    except carrinho.ClienteNaoPermitido as erro:
        raise HTTPException(403, "A biblioteca de chaves é exclusiva de clientes.") from erro
    except (BancoNaoConfigurado, psycopg.Error, PoolTimeout) as erro:
        raise HTTPException(
            503, "Biblioteca temporariamente indisponível. Tente novamente em instantes."
        ) from erro
