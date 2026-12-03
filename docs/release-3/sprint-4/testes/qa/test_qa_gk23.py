"""QA independente da GK-23 (GK-158): casos QA-R3-006 a 009, PostgreSQL local real."""

from datetime import UTC, datetime, timedelta

from test_carrinho_banco import ambiente  # noqa: F401
from test_pagamentos_banco import loja, pagar  # noqa: F401
from test_reservas_banco import reserva  # noqa: F401

import pytest

from app.servicos import historico_pedidos


@pytest.fixture(autouse=True)
def _pool_do_historico(loja, monkeypatch):  # noqa: F811
    monkeypatch.setattr(historico_pedidos, "obter_pool", lambda: loja.pool)


def historico(loja, headers, **params):  # noqa: F811
    return loja.api.get("/pedidos", headers=headers, params=params)


def test_qa_r3_006_mais_recente_primeiro_com_status_e_total(loja):  # noqa: F811
    _, headers = loja.cliente()
    jogo = loja.jogo_fisico(6)
    antigo = loja.pedido_reservado(headers, jogo, 1)
    meio = loja.pedido_reservado(headers, jogo, 2)
    recente = loja.pedido_reservado(headers, jogo, 1)
    assert pagar(loja, headers, meio).status_code == 200
    agora = datetime.now(UTC)
    with loja.pool.connection() as c:
        for pedido_id, horas in ((antigo, 3), (meio, 2), (recente, 1)):
            c.execute(
                "update vendas.pedidos set criado_em=%s where id=%s",
                (agora - timedelta(hours=horas), pedido_id),
            )
    resposta = historico(loja, headers)
    assert resposta.status_code == 200
    dados = resposta.json()
    assert [i["pedido_id"] for i in dados["itens"]] == [recente, meio, antigo]
    assert [i["status"] for i in dados["itens"]] == [
        "aguardando_pagamento",
        "entregue",
        "aguardando_pagamento",
    ]
    assert [i["valor_total"] for i in dados["itens"]] == ["19.90", "39.80", "19.90"]
    assert dados["total"] == 3 and dados["total_paginas"] == 1
    # O histórico nunca traz códigos de chave, nem do pedido entregue.
    assert "QA-SEM-VALOR" not in resposta.text


def test_qa_r3_007_sem_pedidos_lista_vazia(loja):  # noqa: F811
    _, headers = loja.cliente()
    resposta = historico(loja, headers)
    assert resposta.status_code == 200
    assert resposta.json() == {
        "itens": [],
        "pagina": 1,
        "por_pagina": 20,
        "total": 0,
        "total_paginas": 0,
    }


def test_qa_r3_008_pedido_de_outro_cliente_404_e_fora_da_lista(loja):  # noqa: F811
    _, headers_a = loja.cliente()
    cliente_b, headers_b = loja.cliente()
    jogo = loja.jogo_fisico(4)
    pedido_a = loja.pedido_reservado(headers_a, jogo)
    pedido_b = loja.pedido_reservado(headers_b, jogo)
    assert pagar(loja, headers_b, pedido_b).status_code == 200

    lista_a = historico(loja, headers_a, usuario_id=cliente_b.id, cliente_id=cliente_b.id)
    assert [i["pedido_id"] for i in lista_a.json()["itens"]] == [pedido_a]

    alheio = loja.api.get(f"/pedidos/{pedido_b}", headers=headers_a)
    inexistente = loja.api.get("/pedidos/999999999", headers=headers_a)
    assert alheio.status_code == inexistente.status_code == 404
    assert alheio.json() == inexistente.json()
    assert "QA-SEM-VALOR" not in alheio.text


def test_qa_r3_009_visitante_401_e_administrador_403(loja):  # noqa: F811
    assert historico(loja, {}).status_code == 401
    _, admin = loja.cliente(perfil="administrador")
    resposta = historico(loja, admin)
    assert resposta.status_code == 403
    assert resposta.json() == {"detail": "O histórico é exclusivo de clientes."}


def test_qa_r3_extra_pagina_invalida_e_alem_do_total(loja):  # noqa: F811
    _, headers = loja.cliente()
    loja.pedido_reservado(headers, loja.jogo_fisico(1))
    for invalida in ("0", "-1", "abc", "2147483648"):
        resposta = historico(loja, headers, pagina=invalida)
        assert resposta.status_code == 422, invalida
    alem = historico(loja, headers, pagina=5).json()
    assert alem["itens"] == [] and alem["total"] == 1
