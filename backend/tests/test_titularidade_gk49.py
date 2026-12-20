"""GK-49 (GK-173): inventário de titularidade das rotas protegidas por token.

Meta do Plano de Qualidade: 100% das rotas de cliente recusam quem não é o dono do
dado, testado chamando cada rota com outro usuário. Este arquivo:

1. Lista todas as rotas que exigem token e a regra que isola o dono em cada uma.
   Uma rota protegida nova fora da lista derruba o teste: quem cria a rota precisa
   dizer como ela isola o dono e cobrir o caso no teste com dois clientes.
2. Com dois clientes reais no ``gamekeys_teste`` local, chama cada rota da lista
   como cliente A tentando ver ou alterar dados do cliente B, e confere que nada de
   B aparece nem muda.

O protocolo independente da GK-70 (GK-162) continua sendo a comprovação do driver;
este teste é a proteção da implementação contra regressão.
"""

from uuid import uuid4

from test_biblioteca_banco import acervo  # noqa: F401
from test_carrinho_banco import adicionar, ambiente  # noqa: F401
from test_pagamentos_banco import loja, pagar  # noqa: F401
from test_reservas_banco import reserva  # noqa: F401

from app.main import criar_app
from app.servicos import historico_pedidos

INVENTARIO = {
    ("GET", "/auth/me"): "Devolve só a conta do token.",
    ("GET", "/administracao"): "Exige perfil administrador lido do banco (GK-19).",
    (
        "POST",
        "/administracao/jogos/{jogo_id}/chaves/lote",
    ): "Exige perfil administrador (GK-19/GK-50); cliente recebe 403 e nada é gravado.",
    ("GET", "/carrinho"): "Carrinho do dono do token; não aceita identificador de cliente.",
    ("POST", "/carrinho/itens"): "Inclui no carrinho do token; campos extras são recusados.",
    ("PATCH", "/carrinho/itens/{jogo_id}"): "jogo_id é do catálogo; altera só o carrinho do token.",
    (
        "DELETE",
        "/carrinho/itens/{jogo_id}",
    ): "jogo_id é do catálogo; remove só do carrinho do token.",
    ("POST", "/pedidos/reservas"): "Cria o pedido para o dono do token; campos extras recusados.",
    ("GET", "/pedidos"): "Histórico só do token; IDs de cliente na URL são ignorados (GK-23).",
    ("GET", "/pedidos/{pedido_id}"): "Pedido de outro cliente responde 404 igual ao inexistente.",
    ("POST", "/pedidos/{pedido_id}/pagamento"): "Pedido de outro cliente responde 404 sem pagar.",
    ("POST", "/pedidos/{pedido_id}/cancelamento"): "Pedido alheio responde 404 sem cancelar.",
    ("GET", "/biblioteca"): "Chaves só dos pedidos do token; IDs na URL são ignorados.",
    ("GET", "/administracao/jogos"): "Listagem completa restrita a administradores.",
    ("GET", "/administracao/categorias"): "Lista administrativa restrita por perfil.",
    ("POST", "/administracao/jogos"): "Cadastro restrito a administradores.",
    ("PUT", "/administracao/jogos/{jogo_id}"): "Edição restrita a administradores.",
    ("DELETE", "/administracao/jogos/{jogo_id}"): "Desativação restrita por perfil.",
}


def rotas_protegidas():
    rotas = set()
    for caminho, operacoes in criar_app().openapi()["paths"].items():
        for metodo, operacao in operacoes.items():
            if operacao.get("security"):
                rotas.add((metodo.upper(), caminho))
    return rotas


def test_inventario_cobre_todas_as_rotas_protegidas():
    """Rota com token fora do inventário (ou inventário com rota removida) falha aqui."""
    atuais = rotas_protegidas()
    sem_regra = sorted(atuais - set(INVENTARIO))
    removidas = sorted(set(INVENTARIO) - atuais)
    assert not sem_regra, f"Classifique a titularidade destas rotas: {sem_regra}"
    assert not removidas, f"Rotas do inventário que não existem mais: {removidas}"


def test_cliente_a_nao_ve_nem_altera_dados_do_cliente_b(acervo, monkeypatch):  # noqa: F811
    """GK-49, cenários 1 e 2: cada rota do inventário chamada por A contra dados de B."""
    monkeypatch.setattr(historico_pedidos, "obter_pool", lambda: acervo.pool)
    exercitadas = set()

    def chamar(metodo, modelo, headers, **opcoes):
        exercitadas.add((metodo, modelo))
        caminho = modelo.format(**opcoes.pop("parametros", {}))
        return acervo.api.request(metodo, caminho, headers=headers, **opcoes)

    cliente_a, headers_a = acervo.cliente()
    cliente_b, headers_b = acervo.cliente()
    jogo_a, jogo_b = acervo.jogo_fisico(2), acervo.jogo_fisico(4)
    pedido_a, chaves_a = acervo.comprar(headers_a, jogo_a)
    pedido_pago_b, chaves_b = acervo.comprar(headers_b, jogo_b)
    pedido_aberto_b = acervo.pedido_reservado(headers_b, jogo_b)
    assert adicionar(acervo, headers_b, jogo_b, 2).status_code == 200
    carrinho_b = acervo.estado(cliente_b.id)
    with acervo.pool.connection() as c:
        pedidos_b = c.execute(
            "select id, status from vendas.pedidos where usuario_id=%s order by id",
            (cliente_b.id,),
        ).fetchall()
    proibido = [*chaves_b, cliente_b.email]

    def sem_dados_de_b(resposta):
        return not any(valor in resposta.text for valor in proibido)

    identidade_b = {"usuario_id": cliente_b.id, "cliente_id": cliente_b.id}

    # Conta e administração: só a própria identidade, mesmo com o id de B na URL.
    r = chamar("GET", "/auth/me", headers_a, params=identidade_b)
    assert r.status_code == 200 and r.json()["id"] == cliente_a.id and sem_dados_de_b(r)
    r = chamar("GET", "/administracao", headers_a, params=identidade_b)
    assert r.status_code == 403 and sem_dados_de_b(r)
    r = chamar(
        "POST",
        "/administracao/jogos/{jogo_id}/chaves/lote",
        headers_a,
        parametros={"jogo_id": jogo_b},
        json={"codigos": "QA-GK49-" + uuid4().hex},
    )
    assert r.status_code == 403 and sem_dados_de_b(r)

    # Carrinho: A não vê o carrinho de B nem mexe nele pelo jogo que B colocou.
    r = chamar("GET", "/carrinho", headers_a, params=identidade_b)
    assert r.status_code == 200 and sem_dados_de_b(r)
    assert all(item["jogo_id"] != jogo_b for item in r.json()["itens"])
    r = chamar(
        "PATCH",
        "/carrinho/itens/{jogo_id}",
        headers_a,
        parametros={"jogo_id": jogo_b},
        json={"quantidade": 1},
    )
    assert r.status_code == 404 and sem_dados_de_b(r)
    r = chamar("DELETE", "/carrinho/itens/{jogo_id}", headers_a, parametros={"jogo_id": jogo_b})
    assert r.status_code in (200, 404) and sem_dados_de_b(r)
    r = chamar(
        "POST",
        "/carrinho/itens",
        headers_a,
        json={"jogo_id": jogo_b, "quantidade": 1, **identidade_b},
    )
    assert r.status_code == 422 and sem_dados_de_b(r)

    # Reserva: identificador de B no corpo é recusado; nenhum pedido novo para B.
    r = chamar(
        "POST",
        "/pedidos/reservas",
        headers_a,
        json={"chave_idempotencia": str(uuid4()), **identidade_b},
    )
    assert r.status_code == 422 and sem_dados_de_b(r)

    # Pedido e pagamento de B pelo id: 404 igual ao de um pedido inexistente.
    inexistente = acervo.api.get("/pedidos/9223372036854775807", headers=headers_a)
    for pedido in (pedido_pago_b, pedido_aberto_b):
        r = chamar("GET", "/pedidos/{pedido_id}", headers_a, parametros={"pedido_id": pedido})
        assert r.status_code == 404 and r.json() == inexistente.json() and sem_dados_de_b(r)
        r = chamar(
            "POST",
            "/pedidos/{pedido_id}/pagamento",
            headers_a,
            parametros={"pedido_id": pedido},
            json={"metodo": "pix"},
        )
        assert r.status_code == 404 and sem_dados_de_b(r)
        r = chamar(
            "POST",
            "/pedidos/{pedido_id}/cancelamento",
            headers_a,
            parametros={"pedido_id": pedido},
        )
        assert r.status_code == 404 and r.json() == inexistente.json() and sem_dados_de_b(r)

    # Histórico: só o pedido de A, mesmo com a identidade de B na URL.
    r = chamar("GET", "/pedidos", headers_a, params=identidade_b)
    assert r.status_code == 200 and sem_dados_de_b(r)
    assert [p["pedido_id"] for p in r.json()["itens"]] == [pedido_a]
    assert r.json()["total"] == 1

    # Biblioteca: só as chaves de A, mesmo com IDs de B na URL.
    r = chamar(
        "GET",
        "/biblioteca",
        headers_a,
        params={**identidade_b, "pedido_id": pedido_pago_b},
    )
    codigos = sorted(c["codigo"] for jogo in r.json()["jogos"] for c in jogo["chaves"])
    assert r.status_code == 200 and codigos == chaves_a and sem_dados_de_b(r)

    # Nada de B mudou depois das tentativas de A.
    assert acervo.estado(cliente_b.id) == carrinho_b
    with acervo.pool.connection() as c:
        assert (
            c.execute(
                "select id, status from vendas.pedidos where usuario_id=%s order by id",
                (cliente_b.id,),
            ).fetchall()
            == pedidos_b
        )
        assert (
            c.execute(
                "select count(*) from vendas.pagamentos where pedido_id=%s", (pedido_aberto_b,)
            ).fetchone()[0]
            == 0
        )

    # Catálogo administrativo: cliente não lê, cadastra, edita ou desativa jogos.
    for metodo, modelo in (
        ("GET", "/administracao/jogos"),
        ("GET", "/administracao/categorias"),
        ("POST", "/administracao/jogos"),
        ("PUT", "/administracao/jogos/{jogo_id}"),
        ("DELETE", "/administracao/jogos/{jogo_id}"),
    ):
        corpo = {"json": {}} if metodo in ("POST", "PUT") else {}
        parametros = {"jogo_id": jogo_b} if "{jogo_id}" in modelo else {}
        r = chamar(metodo, modelo, headers_a, parametros=parametros, **corpo)
        assert r.status_code == 403 and sem_dados_de_b(r)

    # Toda rota do inventário foi chamada pelo cliente errado.
    assert exercitadas == set(INVENTARIO)


def test_mesmas_rotas_sem_token_respondem_401():
    """Nenhuma rota do inventário responde sem token (base da titularidade)."""
    from fastapi.testclient import TestClient

    with TestClient(criar_app()) as api:
        for metodo, modelo in INVENTARIO:
            caminho = modelo.format(jogo_id=1, pedido_id=1)
            corpo = {"json": {}} if metodo in ("POST", "PATCH") else {}
            assert api.request(metodo, caminho, **corpo).status_code == 401, (metodo, modelo)
