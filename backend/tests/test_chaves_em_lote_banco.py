"""GK-22 / GK-51: cadastro de chaves em lote, tudo ou nada, no PostgreSQL local real.

Regra do PO (13/12/2026, GK-74): qualquer chave repetida, no lote ou no banco, recusa o
lote inteiro; nenhuma chave é gravada, o estoque não muda e a resposta aponta a linha.
"""

import time
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from uuid import uuid4

import pytest
from test_carrinho_banco import ambiente  # noqa: F401

from app.servicos import chaves_em_lote

ROTA = "/administracao/jogos/{}/chaves/lote"


@pytest.fixture
def lote(ambiente, monkeypatch):  # noqa: F811
    monkeypatch.setattr(chaves_em_lote, "obter_pool", lambda: ambiente.pool)
    jogos = []

    def jogo():
        jogo_id = ambiente.jogo(estoque=0)
        jogos.append(jogo_id)
        return jogo_id

    def contar(jogo_id):
        with ambiente.pool.connection() as c:
            return c.execute(
                "select (select count(*) from catalogo.chaves where jogo_id = %s),"
                " (select chaves_disponiveis from catalogo.jogos where id = %s)",
                (jogo_id, jogo_id),
            ).fetchone()

    def enviar(jogo_id, codigos, headers):
        return ambiente.api.post(ROTA.format(jogo_id), json={"codigos": codigos}, headers=headers)

    ambiente.novo_jogo, ambiente.contar, ambiente.enviar = jogo, contar, enviar
    try:
        yield ambiente
    finally:
        with ambiente.pool.connection() as c:
            c.execute("delete from catalogo.chaves where jogo_id = any(%s)", (jogos,))


def codigos(quantidade, prefixo=None):
    prefixo = prefixo or "QA-LOTE-" + uuid4().hex[:8]
    return [f"{prefixo}-{n:04d}" for n in range(1, quantidade + 1)]


def test_lote_valido_grava_tudo_e_estoque_vem_das_chaves(lote):
    """GK-51, cenário 1: 50 chaves entram e o estoque aumenta em 50."""
    admin, headers = lote.conta(perfil="administrador")
    jogo = lote.novo_jogo()
    lista = codigos(50)

    r = lote.enviar(jogo, "\n".join(lista), headers)

    assert r.status_code == 201
    assert r.json() == {"jogo_id": jogo, "cadastradas": 50, "chaves_disponiveis": 50}
    assert lote.contar(jogo) == (50, 50)
    with lote.pool.connection() as c:
        linhas = c.execute(
            "select codigo, status, cadastrada_por from catalogo.chaves"
            " where jogo_id = %s order by codigo",
            (jogo,),
        ).fetchall()
    assert [codigo for codigo, _, _ in linhas] == sorted(lista)
    assert {(status, autor) for _, status, autor in linhas} == {("disponivel", admin.id)}


def test_linhas_em_branco_e_espacos_sao_ignorados_sem_mudar_a_numeracao(lote):
    _, headers = lote.conta(perfil="administrador")
    jogo = lote.novo_jogo()
    a, b = codigos(2)

    r = lote.enviar(jogo, f"\n  {a}  \r\n\n{b}\n\n", headers)

    assert r.status_code == 201 and r.json()["cadastradas"] == 2
    with lote.pool.connection() as c:
        gravados = c.execute(
            "select codigo from catalogo.chaves where jogo_id = %s order by codigo", (jogo,)
        ).fetchall()
    assert [g for (g,) in gravados] == sorted([a, b])


def test_chave_repetida_no_proprio_lote_recusa_tudo_e_aponta_a_linha(lote):
    """GK-22 / GK-51, cenário 2: duplicidade interna."""
    _, headers = lote.conta(perfil="administrador")
    jogo = lote.novo_jogo()
    lista = codigos(10)
    lista.insert(7, lista[2])  # linha 8 repete a linha 3

    r = lote.enviar(jogo, "\n".join(lista), headers)

    assert r.status_code == 409
    corpo = r.json()
    assert "linha 8" in corpo["detail"] and "Nenhuma chave foi gravada" in corpo["detail"]
    assert corpo["problemas"] == [
        {"linha": 8, "motivo": "Chave repetida no próprio lote (igual à linha 3)."}
    ]
    assert lote.contar(jogo) == (0, 0)


def test_repetida_interna_e_ja_cadastrada_aparecem_juntas_em_ordem_de_linha(lote):
    _, headers = lote.conta(perfil="administrador")
    jogo, outro = lote.novo_jogo(), lote.novo_jogo()
    a, b, c = codigos(3)
    assert lote.enviar(outro, b, headers).status_code == 201

    r = lote.enviar(jogo, "\n".join([a, b, c, a]), headers)

    assert r.status_code == 409
    assert r.json()["problemas"] == [
        {"linha": 2, "motivo": "Chave já cadastrada no sistema."},
        {"linha": 4, "motivo": "Chave repetida no próprio lote (igual à linha 1)."},
    ]
    assert "nas linhas 2, 4" in r.json()["detail"]
    assert lote.contar(jogo) == (0, 0)


def test_driver_gk74_500_chaves_com_repetida_na_linha_250(lote):
    """DA-CON-I3-02: 500 chaves, a linha 250 já existe; 0 gravadas, linha 250, até 5 s."""
    _, headers = lote.conta(perfil="administrador")
    jogo, outro = lote.novo_jogo(), lote.novo_jogo()
    lista = codigos(500)
    assert lote.enviar(outro, lista[249], headers).status_code == 201
    estoque_antes = lote.contar(jogo)

    inicio = time.perf_counter()
    r = lote.enviar(jogo, "\n".join(lista), headers)
    duracao = time.perf_counter() - inicio

    assert r.status_code == 409
    assert r.json()["problemas"] == [{"linha": 250, "motivo": "Chave já cadastrada no sistema."}]
    assert "linha 250" in r.json()["detail"]
    assert lote.contar(jogo) == estoque_antes == (0, 0)
    assert duracao < 5


def test_lote_valido_de_500_chaves_em_ate_5_segundos(lote):
    _, headers = lote.conta(perfil="administrador")
    jogo = lote.novo_jogo()

    inicio = time.perf_counter()
    r = lote.enviar(jogo, "\n".join(codigos(500)), headers)
    duracao = time.perf_counter() - inicio

    assert r.status_code == 201 and r.json()["cadastradas"] == 500
    assert lote.contar(jogo) == (500, 500)
    assert duracao < 5


def test_falha_no_meio_da_gravacao_desfaz_o_lote_inteiro(lote):
    """Falha injetada depois de parte das linhas já inseridas na transação."""
    _, headers = lote.conta(perfil="administrador")
    jogo = lote.novo_jogo()
    lista = codigos(100)
    gatilho = "qa_falha_lote_" + uuid4().hex[:8]
    with lote.pool.connection() as c:
        c.execute(
            f"create function catalogo.{gatilho}() returns trigger language plpgsql as $$"
            f" begin if new.codigo = '{lista[60]}' then raise exception 'falha injetada';"
            " end if; return new; end; $$"
        )
        c.execute(
            f"create trigger {gatilho} before insert on catalogo.chaves"
            f" for each row execute function catalogo.{gatilho}()"
        )
    try:
        r = lote.enviar(jogo, "\n".join(lista), headers)
    finally:
        with lote.pool.connection() as c:
            c.execute(f"drop trigger {gatilho} on catalogo.chaves")
            c.execute(f"drop function catalogo.{gatilho}()")

    assert r.status_code == 503
    assert r.json()["detail"] == (
        "Cadastro de chaves temporariamente indisponível. Nenhuma chave foi gravada."
    )
    assert "falha injetada" not in r.text
    assert lote.contar(jogo) == (0, 0)
    # Sem o gatilho, o mesmo lote entra inteiro.
    assert lote.enviar(jogo, "\n".join(lista), headers).status_code == 201
    assert lote.contar(jogo) == (100, 100)


def test_dois_lotes_simultaneos_com_a_mesma_chave_so_um_grava(lote):
    _, headers = lote.conta(perfil="administrador")
    jogo_a, jogo_b = lote.novo_jogo(), lote.novo_jogo()
    comum = "QA-LOTE-COMUM-" + uuid4().hex[:8]
    textos = {
        jogo_a: "\n".join([*codigos(20), comum]),
        jogo_b: "\n".join([comum, *codigos(20)]),
    }
    largada = Barrier(2)

    def enviar(jogo):
        largada.wait()
        return lote.enviar(jogo, textos[jogo], headers).status_code

    with ThreadPoolExecutor(2) as executor:
        status = list(executor.map(enviar, textos))

    assert sorted(status) == [201, 409]
    vencedor = jogo_a if status[0] == 201 else jogo_b
    perdedor = jogo_b if vencedor == jogo_a else jogo_a
    assert lote.contar(vencedor) == (21, 21)
    assert lote.contar(perdedor) == (0, 0)
    with lote.pool.connection() as c:
        assert (
            c.execute(
                "select count(*) from catalogo.chaves where codigo = %s", (comum,)
            ).fetchone()[0]
            == 1
        )


@pytest.mark.parametrize(
    ("texto", "trecho"),
    [
        ("", "Cole as chaves do lote, uma por linha."),
        ("\n  \n", "Cole ao menos uma chave, uma por linha."),
        ("\n".join(f"K-{n}" for n in range(1001)), "no máximo 1000"),
        ("OK-1\n" + "X" * 201, "linha 2"),
    ],
)
def test_lote_invalido_e_recusado_sem_gravar(lote, texto, trecho):
    _, headers = lote.conta(perfil="administrador")
    jogo = lote.novo_jogo()

    r = lote.enviar(jogo, texto, headers)

    assert r.status_code == 422
    detalhe = r.json()["detail"]
    mensagem = detalhe if isinstance(detalhe, str) else detalhe[0]["msg"]
    assert trecho in mensagem
    assert lote.contar(jogo) == (0, 0)


def test_campo_extra_e_jogo_inexistente(lote):
    _, headers = lote.conta(perfil="administrador")
    jogo = lote.novo_jogo()
    r = lote.api.post(ROTA.format(jogo), json={"codigos": "A-1", "jogo_id": 1}, headers=headers)
    assert r.status_code == 422 and r.json()["detail"][0]["msg"] == "Este campo não é aceito."
    r = lote.enviar(9223372036854775807, "A-1", headers)
    assert r.status_code == 404 and r.json()["detail"] == "Jogo não encontrado."
    assert lote.contar(jogo) == (0, 0)


def test_cliente_e_visitante_nao_cadastram_chaves(lote):
    """GK-50 na rota nova: sem token 401, cliente 403, nada gravado."""
    _, cliente = lote.conta()
    jogo = lote.novo_jogo()
    texto = "\n".join(codigos(3))

    sem_token = lote.api.post(ROTA.format(jogo), json={"codigos": texto})
    como_cliente = lote.enviar(jogo, texto, cliente)

    assert sem_token.status_code == 401
    assert como_cliente.status_code == 403
    assert como_cliente.json()["detail"] == "Esta área é exclusiva de administradores."
    assert lote.contar(jogo) == (0, 0)
