"""GK-18 / QA-R3-010 a 016: API, JWT e transações no PostgreSQL isolado."""

from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime
from threading import Barrier

import pytest
from test_carrinho_banco import ambiente  # noqa: F401
from test_pagamentos_banco import (  # noqa: F401
    historico,
    loja,  # noqa: F401
    pagar,
    situacao,
)
from test_reservas_banco import reserva  # noqa: F401

from app.servicos import biblioteca, cancelamentos, historico_pedidos


@pytest.fixture
def loja_cancelavel(loja, monkeypatch):  # noqa: F811 (fixture importada)
    monkeypatch.setattr(cancelamentos, "obter_pool", lambda: loja.pool)
    monkeypatch.setattr(historico_pedidos, "obter_pool", lambda: loja.pool)
    monkeypatch.setattr(biblioteca, "obter_pool", lambda: loja.pool)
    return loja


def cancelar(store, headers, pedido_id):
    return store.api.post(f"/pedidos/{pedido_id}/cancelamento", headers=headers)


def test_cancelar_devolve_chaves_e_preserva_itens_e_historico(loja_cancelavel):
    store = loja_cancelavel
    cliente, headers = store.cliente()
    jogo = store.jogo_fisico(3)
    pedido = store.pedido_reservado(headers, jogo, 2)
    assert store.conferir()["estoques"] == [(1, 1)]
    resposta = cancelar(store, headers, pedido)
    assert resposta.status_code == 200
    assert resposta.json()["status"] == "cancelado"
    assert resposta.json()["chaves"] == []
    assert resposta.json()["itens"][0]["quantidade"] == 2
    assert situacao(store, pedido) == {"status": "cancelado", "pagamentos": [], "chaves": []}
    assert store.conferir()["estoques"] == [(3, 3)]
    with store.pool.connection() as c:
        assert (
            c.execute(
                "select count(*) from vendas.itens_pedido where pedido_id=%s and chave_id is null",
                (pedido,),
            ).fetchone()[0]
            == 2
        )
        assert c.execute(
            "select cancelado_em from vendas.pedidos where id=%s", (pedido,)
        ).fetchone()[0] <= datetime.now(UTC)
    assert [(a, n, r) for a, n, r, _ in historico(store, pedido)] == [
        (None, "aguardando_pagamento", cliente.id),
        ("aguardando_pagamento", "cancelado", cliente.id),
    ]
    assert store.api.get("/pedidos", headers=headers).json()["itens"][0]["status"] == "cancelado"
    assert store.api.get("/biblioteca", headers=headers).json()["jogos"] == []
    assert pagar(store, headers, pedido).status_code == 409

    # A chave liberada pode participar de outro pedido, sem apagar os itens antigos.
    novo = store.pedido_reservado(headers, jogo, 2)
    assert novo != pedido
    assert (
        store.api.get(f"/pedidos/{pedido}", headers=headers).json()["itens"][0]["quantidade"] == 2
    )
    assert store.conferir()["estoques"] == [(1, 1)]


def test_pago_e_repetido_retornam_409_sem_mutacao(loja_cancelavel):
    store = loja_cancelavel
    _, headers = store.cliente()
    jogo = store.jogo_fisico(3)
    pago = store.pedido_reservado(headers, jogo)
    assert pagar(store, headers, pago).status_code == 200
    antes = (situacao(store, pago), historico(store, pago), store.conferir())
    resposta = cancelar(store, headers, pago)
    assert resposta.status_code == 409 and "pago" in resposta.json()["detail"]
    assert (situacao(store, pago), historico(store, pago), store.conferir()) == antes

    pendente = store.pedido_reservado(headers, jogo)
    assert cancelar(store, headers, pendente).status_code == 200
    antes = (situacao(store, pendente), historico(store, pendente), store.conferir())
    resposta = cancelar(store, headers, pendente)
    assert resposta.status_code == 409 and "já foi cancelado" in resposta.json()["detail"]
    assert (situacao(store, pendente), historico(store, pendente), store.conferir()) == antes


def test_titularidade_inexistente_e_perfil(loja_cancelavel):
    store = loja_cancelavel
    _, dono = store.cliente()
    _, outro = store.cliente()
    _, administrador = store.cliente(perfil="administrador")
    pedido = store.pedido_reservado(dono, store.jogo_fisico(1))
    respostas = [cancelar(store, outro, pedido), cancelar(store, outro, 9223372036854775807)]
    assert [r.status_code for r in respostas] == [404, 404]
    assert respostas[0].json() == respostas[1].json() == {"detail": "Pedido não encontrado."}
    assert cancelar(store, administrador, pedido).status_code == 403
    assert store.api.post(f"/pedidos/{pedido}/cancelamento").status_code == 401
    assert situacao(store, pedido)["status"] == "aguardando_pagamento"


def test_falha_apos_devolucao_desfaz_toda_transacao(loja_cancelavel, monkeypatch):
    store = loja_cancelavel
    _, headers = store.cliente()
    pedido = store.pedido_reservado(headers, store.jogo_fisico(2), 2)
    antes = (situacao(store, pedido), historico(store, pedido), store.conferir())

    def falhar(*_):
        raise RuntimeError("falha injetada após devolução")

    monkeypatch.setattr(cancelamentos, "_detalhar", falhar)
    with pytest.raises(RuntimeError, match="falha injetada"):
        cancelar(store, headers, pedido)
    assert (situacao(store, pedido), historico(store, pedido), store.conferir()) == antes


def test_pagamento_e_cancelamento_concorrentes_em_20_rodadas(loja_cancelavel):
    store = loja_cancelavel
    _, headers = store.cliente()
    jogo = store.jogo_fisico(22)
    for _ in range(20):
        pedido = store.pedido_reservado(headers, jogo)
        largada = Barrier(2)

        def tentar(operacao, barreira=largada, pedido_id=pedido):
            barreira.wait(timeout=10)
            if operacao == "pagar":
                return pagar(store, headers, pedido_id)
            return cancelar(store, headers, pedido_id)

        with ThreadPoolExecutor(max_workers=2) as executor:
            respostas = list(executor.map(tentar, ("pagar", "cancelar")))
        assert sorted(r.status_code for r in respostas) == [200, 409]
        final = situacao(store, pedido)
        assert final["status"] in ("entregue", "cancelado")
        assert len(final["pagamentos"]) == (1 if final["status"] == "entregue" else 0)
        assert [n for _, n, *_ in historico(store, pedido)][-1] == final["status"]
        assert len(historico(store, pedido)) == 2
        with store.pool.connection() as c:
            assert (
                c.execute(
                    "select count(*) from (select chave_id from vendas.itens_pedido"
                    " where chave_id is not null group by chave_id having count(*) > 1) d"
                ).fetchone()[0]
                == 0
            )
    assert all(contador == fisicas for contador, fisicas in store.conferir()["estoques"])
