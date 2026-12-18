"""GK-51: cadastro de chaves em lote em uma única transação, sem gravar nada no erro.

Regra decidida pelo PO em 13/12/2026 (GK-74): se qualquer código do lote já existir no
banco ou aparecer repetido no próprio lote, o lote inteiro é recusado, nenhuma chave é
gravada, o estoque não muda e a resposta aponta a linha de cada problema.

O estoque do jogo não é digitado: o gatilho ``catalogo.sincronizar_estoque_chaves``
soma cada chave ``disponivel`` inserida, dentro da mesma transação.
"""

from dataclasses import dataclass

import psycopg

from app.db import obter_pool
from app.esquemas.chaves import (
    MAXIMO_DE_LINHAS,
    TAMANHO_MAXIMO_DA_CHAVE,
    LoteCadastrado,
    ProblemaNoLote,
)
from app.esquemas.clientes import ClienteCadastrado


class JogoNaoEncontrado(LookupError):
    """O jogo do lote não existe."""


@dataclass
class LoteInvalido(ValueError):
    """O lote foi recusado inteiro; ``problemas`` aponta as linhas."""

    mensagem: str
    problemas: list[ProblemaNoLote]
    conflito: bool = False


def ler_linhas(texto: str) -> list[tuple[int, str]]:
    """Devolve (número da linha, código) ignorando linhas em branco.

    Os números seguem o texto colado, contando as linhas em branco, para a mensagem
    apontar exatamente a linha que o administrador vê.
    """
    linhas = []
    for numero, bruta in enumerate(texto.splitlines(), start=1):
        codigo = bruta.strip()
        if codigo:
            linhas.append((numero, codigo))
    return linhas


def validar_formato(linhas: list[tuple[int, str]]) -> list[ProblemaNoLote]:
    """Confere o que não depende do banco e devolve as repetições internas.

    Lote vazio, grande demais ou com chave longa é recusado aqui (422). As repetições
    internas voltam para serem somadas às chaves já cadastradas, e a resposta apontar
    todas as linhas de uma vez.
    """
    if not linhas:
        raise LoteInvalido("Cole ao menos uma chave, uma por linha.", [])
    if len(linhas) > MAXIMO_DE_LINHAS:
        raise LoteInvalido(
            f"O lote tem {len(linhas)} chaves. Envie no máximo {MAXIMO_DE_LINHAS} por vez.",
            [],
        )
    problemas = [
        ProblemaNoLote(
            linha=numero,
            motivo=f"A chave tem mais de {TAMANHO_MAXIMO_DA_CHAVE} caracteres.",
        )
        for numero, codigo in linhas
        if len(codigo) > TAMANHO_MAXIMO_DA_CHAVE
    ]
    if problemas:
        raise LoteInvalido(_resumo(problemas), problemas)

    primeira_linha: dict[str, int] = {}
    repetidas = []
    for numero, codigo in linhas:
        if codigo in primeira_linha:
            repetidas.append(
                ProblemaNoLote(
                    linha=numero,
                    motivo=(
                        f"Chave repetida no próprio lote (igual à linha {primeira_linha[codigo]})."
                    ),
                )
            )
        else:
            primeira_linha[codigo] = numero
    return repetidas


def cadastrar_lote(administrador: ClienteCadastrado, jogo_id: int, texto: str) -> LoteCadastrado:
    linhas = ler_linhas(texto)
    repetidas = validar_formato(linhas)
    codigos = list(dict.fromkeys(codigo for _, codigo in linhas))

    with obter_pool().connection() as conexao:
        try:
            with conexao.transaction():
                conexao.execute(
                    "set local lock_timeout = '2s'; set local statement_timeout = '10s'"
                )
                # Bloqueia o jogo: dois lotes do mesmo jogo não intercalam a conferência.
                jogo = conexao.execute(
                    "select id from catalogo.jogos where id = %s for update", (jogo_id,)
                ).fetchone()
                if not jogo:
                    raise JogoNaoEncontrado(jogo_id)

                existentes = {
                    codigo
                    for (codigo,) in conexao.execute(
                        "select codigo from catalogo.chaves where codigo = any(%s)", (codigos,)
                    ).fetchall()
                }
                problemas = sorted(
                    [
                        *repetidas,
                        *(
                            ProblemaNoLote(linha=numero, motivo="Chave já cadastrada no sistema.")
                            for numero, codigo in linhas
                            if codigo in existentes
                        ),
                    ],
                    key=lambda problema: problema.linha,
                )
                if problemas:
                    raise LoteInvalido(_resumo(problemas), problemas, conflito=True)

                cadastradas = conexao.execute(
                    "insert into catalogo.chaves (jogo_id, codigo, cadastrada_por)"
                    " select %s, codigo, %s from unnest(%s::text[]) as lote(codigo)",
                    (jogo_id, administrador.id, codigos),
                ).rowcount
                if cadastradas != len(codigos):
                    raise RuntimeError("O lote não foi gravado por inteiro")
                (estoque,) = conexao.execute(
                    "select chaves_disponiveis from catalogo.jogos where id = %s", (jogo_id,)
                ).fetchone()
        except psycopg.errors.UniqueViolation as erro:
            # Outro lote gravou o mesmo código entre a conferência e a inserção.
            raise LoteInvalido(
                "Uma das chaves acabou de ser cadastrada por outra operação. "
                "Nenhuma chave deste lote foi gravada; envie o lote de novo para ver a linha.",
                [],
                conflito=True,
            ) from erro
    return LoteCadastrado(jogo_id=jogo_id, cadastradas=cadastradas, chaves_disponiveis=estoque)


def _resumo(problemas: list[ProblemaNoLote]) -> str:
    linhas = ", ".join(str(p.linha) for p in problemas[:10])
    extra = f" e mais {len(problemas) - 10}" if len(problemas) > 10 else ""
    plural = "nas linhas" if len(problemas) > 1 else "na linha"
    return f"Lote recusado: problema {plural} {linhas}{extra}. Nenhuma chave foi gravada."
