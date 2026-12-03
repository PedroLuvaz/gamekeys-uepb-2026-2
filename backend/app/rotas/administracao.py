"""GK-19: entrada autenticada e autorizada da área administrativa."""

from typing import Annotated

from fastapi import APIRouter, Depends

from app.esquemas.clientes import ClienteCadastrado
from app.rotas.autorizacao import administrador_atual

router = APIRouter(prefix="/administracao", tags=["administração"])


@router.get(
    "",
    response_model=ClienteCadastrado,
    responses={
        401: {"description": "Autenticação ausente, inválida ou expirada."},
        403: {"description": "Conta sem perfil de administrador."},
        503: {"description": "Autenticação temporariamente indisponível."},
    },
)
def consultar_acesso(
    administrador: Annotated[ClienteCadastrado, Depends(administrador_atual)],
) -> ClienteCadastrado:
    """Confirma o acesso usando o usuário ativo e seu perfil vigente no banco."""
    return administrador
