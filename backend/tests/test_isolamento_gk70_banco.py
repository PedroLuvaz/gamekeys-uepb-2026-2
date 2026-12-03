"""GK-162: protocolo de pedidos com duas sessões e PostgreSQL local reais."""

import pytest
from test_carrinho_banco import ambiente  # noqa: F401
from test_pagamentos_banco import loja, pagar  # noqa: F401
from test_reservas_banco import reserva  # noqa: F401

from app.servicos import historico_pedidos
from qa.gk70_isolamento import ClienteDoProtocolo, verificar_casos


@pytest.fixture
def participantes(loja, monkeypatch):  # noqa: F811 (fixtures compartilhadas)
    monkeypatch.setattr(historico_pedidos, "obter_pool", lambda: loja.pool)
    jogo = loja.jogo_fisico(2)
    clientes = []
    for _ in range(2):
        usuario, headers = loja.cliente()
        pedido = loja.pedido_reservado(headers, jogo)
        r = pagar(loja, headers, pedido)
        assert r.status_code == 200
        with loja.pool.connection() as c:
            chave = c.execute(
                "select chave_id from vendas.itens_pedido where pedido_id=%s", (pedido,)
            ).fetchone()[0]
        clientes.append(
            ClienteDoProtocolo(usuario.id, headers, pedido, chave, r.json()["chaves"][0]["codigo"])
        )
    return loja.api, clientes


def test_acesso_cruzado_nao_revela_pedidos_ou_chaves(participantes):
    api, clientes = participantes
    r = verificar_casos(api, clientes, biblioteca=False)
    assert r["tentativas_cruzadas"] == r["recusas_404"] == 4
    assert r["percentual_recusas"] == 100
    assert r["falhas"] == r["vazamentos"] == 0
    assert len(r["casos"]) == 13
    assert r["atendeu_integral"] is False
    assert r["biblioteca_verificada"] is False
    # O relatório é publicável: nenhum token, código ou e-mail do cliente.
    assert all(
        c.codigo not in str(r) and c.headers["Authorization"] not in str(r) for c in clientes
    )


def test_rota_ausente_nao_e_usada_como_prova_de_titularidade(participantes):
    api, clientes = participantes
    # Simula uma versão anterior à biblioteca, mesmo quando a GK-17 for integrada.
    api.app.router.routes[:] = [
        r for r in api.app.router.routes if getattr(r, "path", None) != "/biblioteca"
    ]
    with pytest.raises(ValueError, match="biblioteca precisa estar integrada"):
        verificar_casos(api, clientes, biblioteca=True)
