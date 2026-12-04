"""GK-17 e GK-49: biblioteca pela API/JWT/PostgreSQL reais, só em gamekeys_teste local."""

import pytest
from test_carrinho_banco import ambiente  # noqa: F401
from test_pagamentos_banco import loja, pagar  # noqa: F401
from test_reservas_banco import reserva  # noqa: F401

from app.servicos import biblioteca


@pytest.fixture
def acervo(loja, monkeypatch):  # noqa: F811 (fixture reutilizada do pagamento)
    monkeypatch.setattr(biblioteca, "obter_pool", lambda: loja.pool)

    def comprar(headers, jogo, quantidade=1):
        pedido_id = loja.pedido_reservado(headers, jogo, quantidade)
        resposta = pagar(loja, headers, pedido_id)
        assert resposta.status_code == 200
        return pedido_id, sorted(chave["codigo"] for chave in resposta.json()["chaves"])

    loja.comprar = comprar
    return loja


def consultar(acervo, headers, **params):
    return acervo.api.get("/biblioteca", headers=headers, params=params)


def codigos(dados):
    return sorted(chave["codigo"] for jogo in dados["jogos"] for chave in jogo["chaves"])


def test_cliente_ve_as_chaves_entregues_agrupadas_por_jogo(acervo):
    """Cenário 1 da GK-17 (QA-R3-001): chaves por jogo, com o código para copiar."""
    _, headers = acervo.cliente()
    primeiro, segundo = acervo.jogo_fisico(3), acervo.jogo_fisico(2)
    pedido_1, chaves_1 = acervo.comprar(headers, primeiro, 2)
    pedido_2, chaves_2 = acervo.comprar(headers, segundo, 1)

    resposta = consultar(acervo, headers)
    assert resposta.status_code == 200
    assert resposta.headers["cache-control"] == "no-store"
    dados = resposta.json()
    assert dados["total_chaves"] == 3
    por_jogo = {jogo["jogo_id"]: jogo for jogo in dados["jogos"]}
    assert set(por_jogo) == {primeiro, segundo}
    assert sorted(c["codigo"] for c in por_jogo[primeiro]["chaves"]) == chaves_1
    assert sorted(c["codigo"] for c in por_jogo[segundo]["chaves"]) == chaves_2
    assert {c["pedido_id"] for c in por_jogo[primeiro]["chaves"]} == {pedido_1}
    assert {c["pedido_id"] for c in por_jogo[segundo]["chaves"]} == {pedido_2}
    assert all(c["entregue_em"] for jogo in dados["jogos"] for c in jogo["chaves"])
    # Os códigos da biblioteca são exatamente os entregues no pagamento.
    assert codigos(dados) == sorted(chaves_1 + chaves_2)


def test_cliente_sem_compras_recebe_biblioteca_vazia(acervo):
    """Cenário 2 da GK-17 (QA-R3-003): a tela usa a lista vazia para convidar ao catálogo."""
    _, headers = acervo.cliente()
    resposta = consultar(acervo, headers)
    assert resposta.status_code == 200
    assert resposta.json() == {"total_chaves": 0, "jogos": []}


def test_pedido_aguardando_pagamento_nao_expoe_codigo(acervo):
    """QA-R3-004: antes da entrega nenhum código aparece na biblioteca."""
    _, headers = acervo.cliente()
    acervo.pedido_reservado(headers, acervo.jogo_fisico(2))
    resposta = consultar(acervo, headers)
    assert resposta.json() == {"total_chaves": 0, "jogos": []}
    assert "QA-SEM-VALOR" not in resposta.text


def test_cada_cliente_ve_somente_as_proprias_chaves(acervo):
    """GK-49, cenários 1 e 2 (QA-R3-022 e QA-R3-024): nada de outro cliente aparece."""
    _, headers_a = acervo.cliente()
    cliente_b, headers_b = acervo.cliente()
    jogo = acervo.jogo_fisico(4)
    _, chaves_a = acervo.comprar(headers_a, jogo, 2)
    pedido_b, chaves_b = acervo.comprar(headers_b, jogo, 2)

    dados_a = consultar(acervo, headers_a).json()
    dados_b = consultar(acervo, headers_b).json()
    assert codigos(dados_a) == chaves_a
    assert codigos(dados_b) == chaves_b

    # Parâmetros que apontam para o outro cliente são ignorados: o dono vem só do token.
    tentativa = consultar(
        acervo, headers_a, usuario_id=cliente_b.id, cliente_id=cliente_b.id, pedido_id=pedido_b
    )
    assert tentativa.status_code == 200
    assert codigos(tentativa.json()) == chaves_a
    assert not any(codigo in tentativa.text for codigo in chaves_b)


def test_administrador_e_visitante_sao_recusados(acervo):
    """QA-R3-005: só cliente autenticado abre a biblioteca."""
    _, headers_admin = acervo.cliente(perfil="administrador")
    assert consultar(acervo, headers_admin).status_code == 403
    assert consultar(acervo, {}).status_code == 401


def test_jogo_desativado_depois_da_compra_continua_na_biblioteca(acervo):
    """Quem comprou continua dono da chave mesmo se o jogo sair do catálogo."""
    _, headers = acervo.cliente()
    jogo = acervo.jogo_fisico(1)
    _, chaves = acervo.comprar(headers, jogo)
    with acervo.pool.connection() as c:
        c.execute("update catalogo.jogos set ativo = false where id = %s", (jogo,))
    assert codigos(consultar(acervo, headers).json()) == chaves


def test_chave_invalidada_depois_da_entrega_nao_aparece_como_utilizavel(acervo):
    _, headers = acervo.cliente()
    _, chaves = acervo.comprar(headers, acervo.jogo_fisico(2), 2)
    with acervo.pool.connection() as c:
        c.execute(
            "update catalogo.chaves set status = 'invalidada' where codigo = %s", (chaves[0],)
        )
    dados = consultar(acervo, headers).json()
    assert codigos(dados) == chaves[1:]
    assert dados["total_chaves"] == 1
