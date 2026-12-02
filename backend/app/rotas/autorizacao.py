"""GK-19: permissões reutilizáveis para as rotas administrativas."""

from typing import Annotated

from fastapi import Depends, HTTPException

from app.esquemas.clientes import ClienteCadastrado
from app.rotas.autenticacao import usuario_atual


def administrador_atual(
    usuario: Annotated[ClienteCadastrado, Depends(usuario_atual)],
) -> ClienteCadastrado:
    """Usa o perfil atual do banco, já consultado por ``usuario_atual``."""
    if usuario.perfil != "administrador":
        raise HTTPException(403, "Esta área é exclusiva de administradores.")
    return usuario
