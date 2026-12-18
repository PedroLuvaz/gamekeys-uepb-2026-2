"""Contrato da GK-22 e da GK-51: cadastro de chaves em lote, tudo ou nada."""

from pydantic import BaseModel, ConfigDict, Field

# Limites do lote. O driver GK-74 mede 500 chaves; o teto deixa folga sem permitir
# corpos que prendam a transação por muito tempo.
MAXIMO_DE_LINHAS = 1000
TAMANHO_MAXIMO_DA_CHAVE = 200


class LoteDeChaves(BaseModel):
    """Texto colado pelo administrador, com uma chave por linha."""

    model_config = ConfigDict(extra="forbid")

    codigos: str = Field(
        min_length=1,
        max_length=MAXIMO_DE_LINHAS * (TAMANHO_MAXIMO_DA_CHAVE + 2),
    )


class ProblemaNoLote(BaseModel):
    """Linha do texto enviado (começando em 1) e o motivo da recusa."""

    linha: int
    motivo: str


class LoteRecusado(BaseModel):
    mensagem: str
    problemas: list[ProblemaNoLote]


class LoteCadastrado(BaseModel):
    jogo_id: int
    cadastradas: int
    chaves_disponiveis: int
