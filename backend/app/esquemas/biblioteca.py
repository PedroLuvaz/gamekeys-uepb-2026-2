"""Contrato da GK-17: biblioteca de chaves do cliente."""

from datetime import datetime

from pydantic import BaseModel


class ChaveNaBiblioteca(BaseModel):
    codigo: str
    pedido_id: int
    entregue_em: datetime


class JogoNaBiblioteca(BaseModel):
    jogo_id: int
    slug: str
    nome: str
    capa_url: str | None
    chaves: list[ChaveNaBiblioteca]


class Biblioteca(BaseModel):
    """Só chaves de pedidos entregues ao cliente da sessão. Sem compras, ``jogos`` vem vazia."""

    total_chaves: int
    jogos: list[JogoNaBiblioteca]
