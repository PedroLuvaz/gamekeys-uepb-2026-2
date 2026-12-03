"""GK-23: histórico com JWT, API e PostgreSQL reais em banco local descartável."""

from datetime import UTC, datetime, timedelta
from decimal import Decimal
from uuid import uuid4

import pytest
from test_carrinho_banco import ambiente  # noqa: F401
from test_pagamentos_banco import loja, pagar  # noqa: F401
from test_reservas_banco import reserva  # noqa: F401

from app.servicos import historico_pedidos


@pytest.fixture
def compras(loja, monkeypatch):  # noqa: F811 (fixtures compartilhadas)
    monkeypatch.setattr(historico_pedidos, "obter_pool", lambda: loja.pool)
    return loja


def criar_pedidos(compras, cliente_id, quantidade=1):
    ids = []
    with compras.pool.connection() as c:
        for n in range(quantidade):
            ids.append(
                c.execute(
                    "insert into vendas.pedidos"
                    " (usuario_id, chave_idempotencia, status, valor_total, criado_em)"
                    " values (%s, %s, %s, %s, %s) returning id",
                    (
                        cliente_id,
                        uuid4(),
                        ["aguardando_pagamento", "pago", "entregue", "cancelado"][n % 4],
                        Decimal("123.45") + n,
                        datetime(2026, 12, 1, tzinfo=UTC) + timedelta(days=n // 2),
                    ),
                ).fetchone()[0]
            )
    return ids


def test_ordem_estavel_paginacao_e_isolamento_por_cliente(compras):
    cliente, headers = compras.cliente()
    outro, headers_outro = compras.cliente()
    ids = criar_pedidos(compras, cliente.id, 23)
    alheios = criar_pedidos(compras, outro.id, 2)
    primeira = compras.api.get("/pedidos", headers=headers)
    assert primeira.status_code == 200
    pagina = primeira.json()
    assert {k: v for k, v in pagina.items() if k != "itens"} == {
        "pagina": 1,
        "por_pagina": 20,
        "total": 23,
        "total_paginas": 2,
    }
    assert [p["pedido_id"] for p in pagina["itens"]] == list(reversed(ids))[0:20]
    assert {p["status"] for p in pagina["itens"]} == {
        "aguardando_pagamento",
        "pago",
        "entregue",
        "cancelado",
    }
    assert pagina["itens"][0]["valor_total"] == "145.45"
    assert all(
        set(p) == {"pedido_id", "status", "valor_total", "criado_em"} for p in pagina["itens"]
    )
    segunda = compras.api.get("/pedidos?pagina=2", headers=headers).json()
    assert [p["pedido_id"] for p in segunda["itens"]] == list(reversed(ids))[20:]
    assert segunda["total"] == 23
    vazia = compras.api.get("/pedidos?pagina=2147483647", headers=headers).json()
    assert vazia["itens"] == [] and vazia["total"] == 23
    outro_historico = compras.api.get("/pedidos", headers=headers_outro).json()
    assert [p["pedido_id"] for p in outro_historico["itens"]] == list(reversed(alheios))


def test_cliente_sem_compras_recebe_historico_vazio(compras):
    _, headers = compras.cliente()
    r = compras.api.get("/pedidos", headers=headers)
    assert r.status_code == 200
    assert r.json() == {"itens": [], "pagina": 1, "por_pagina": 20, "total": 0, "total_paginas": 0}


def test_identidade_na_query_nao_substitui_cliente_da_sessao(compras):
    cliente, headers = compras.cliente()
    outro, _ = compras.cliente()
    ids = criar_pedidos(compras, cliente.id)
    criar_pedidos(compras, outro.id, 2)
    r = compras.api.get(f"/pedidos?usuario_id={outro.id}&cliente_id={outro.id}", headers=headers)
    assert r.status_code == 200
    assert [p["pedido_id"] for p in r.json()["itens"]] == ids
    assert r.json()["total"] == 1


def test_preco_historico_e_chaves_nao_sao_recarregados_do_catalogo(compras):
    _, headers = compras.cliente()
    jogo = compras.jogo_fisico(2)
    pedido = compras.pedido_reservado(headers, jogo, 2)
    entregue = pagar(compras, headers, pedido)
    assert entregue.status_code == 200
    with compras.pool.connection() as c:
        c.execute("update catalogo.jogos set preco=99.99 where id=%s", (jogo,))
    r = compras.api.get("/pedidos", headers=headers)
    assert r.status_code == 200
    assert r.json()["itens"][0]["valor_total"] == "39.80"
    assert r.json()["itens"][0]["status"] == "entregue"
    for chave in entregue.json()["chaves"]:
        assert chave["codigo"] not in r.text


def test_indice_suporta_filtro_e_ordenacao_do_historico(compras):
    with compras.pool.connection() as c:
        definicao = c.execute(
            "select indexdef from pg_indexes where schemaname='vendas'"
            " and indexname='idx_pedidos_usuario_criacao'"
        ).fetchone()[0]
    assert "(usuario_id, criado_em DESC, id DESC)" in definicao
