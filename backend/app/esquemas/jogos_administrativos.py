"""Contratos do catálogo administrativo (GK-21)."""

from decimal import Decimal
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, HttpUrl

ID_POSTGRES_MAX = 9_223_372_036_854_775_807
Classificacao = Literal["L", "10", "12", "14", "16", "18"]


class DadosDoJogo(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    categoria_id: Annotated[int, Field(gt=0, le=ID_POSTGRES_MAX)]
    slug: Annotated[str, Field(min_length=1, max_length=150, pattern=r"^[a-z0-9]+(-[a-z0-9]+)*$")]
    nome: Annotated[str, Field(min_length=1, max_length=150)]
    descricao: Annotated[str, Field(min_length=1)]
    preco: Annotated[Decimal, Field(ge=0, max_digits=10, decimal_places=2)]
    plataforma: Annotated[str, Field(min_length=1, max_length=80)]
    classificacao: Classificacao
    capa_url: HttpUrl | None = None


class JogoAdministrativo(BaseModel):
    id: int
    categoria_id: int
    slug: str
    nome: str
    descricao: str
    preco: Decimal
    plataforma: str
    classificacao: Classificacao
    capa_url: str | None
    ativo: bool
    chaves_disponiveis: int


class PaginaAdministrativaDeJogos(BaseModel):
    itens: list[JogoAdministrativo]
    pagina: int
    por_pagina: int
    total: int
    total_paginas: int


class CategoriaAdministrativa(BaseModel):
    id: int
    nome: str
