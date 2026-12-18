"""GK-21/GK-50: catálogo administrativo pela API e PostgreSQL de teste."""

from decimal import Decimal
from uuid import uuid4

from test_biblioteca_banco import acervo  # noqa: F401
from test_carrinho_banco import ambiente  # noqa: F401
from test_pagamentos_banco import loja  # noqa: F401
from test_reservas_banco import reserva  # noqa: F401

from app.servicos import catalogo, jogos_administrativos

ROTA = "/administracao/jogos"


def dados_do_jogo(categoria_id, slug):
    return {
        "categoria_id": categoria_id,
        "slug": slug,
        "nome": "Jogo de teste",
        "descricao": "Uma descrição",
        "preco": "42.50",
        "plataforma": "PC",
        "classificacao": "L",
        "capa_url": None,
    }


def test_cadastro_entra_no_catalogo_e_recusa_dados_invalidos(ambiente, monkeypatch):  # noqa: F811
    monkeypatch.setattr(jogos_administrativos, "obter_pool", lambda: ambiente.pool)
    monkeypatch.setattr(catalogo, "obter_pool", lambda: ambiente.pool)
    _, admin = ambiente.conta(perfil="administrador")
    api = ambiente.api

    categorias = api.get("/administracao/categorias", headers=admin)
    assert categorias.status_code == 200
    slug = "gk21-" + uuid4().hex
    dados = dados_do_jogo(categorias.json()[0]["id"], slug)
    try:
        erro = api.post(ROTA, json={**dados, "preco": "10.123"}, headers=admin)
        assert erro.status_code == 422
        erro = api.post(ROTA, json={**dados, "chaves_disponiveis": 50}, headers=admin)
        assert erro.status_code == 422
        erro = api.post(
            ROTA, json={**dados, "categoria_id": 9_223_372_036_854_775_807}, headers=admin
        )
        assert erro.status_code == 422
        assert erro.json() == {"detail": "Selecione uma categoria existente."}

        criado = api.post(ROTA, json=dados, headers=admin)
        assert criado.status_code == 201, criado.text
        jogo = criado.json()
        assert jogo["ativo"] is True and jogo["chaves_disponiveis"] == 0
        detalhe = api.get(f"/jogos/{jogo['id']}")
        assert detalhe.status_code == 200
        assert detalhe.json()["preco"] == "42.50"
        assert detalhe.json()["disponibilidade"] == "Esgotado"
        assert api.post(ROTA, json=dados, headers=admin).status_code == 409

        fim = api.get(ROTA, params={"pagina": 99999}, headers=admin)
        assert fim.status_code == 200
        assert fim.json()["itens"] == [] and fim.json()["total"] > 0
    finally:
        with ambiente.pool.connection() as conexao:
            conexao.execute("delete from catalogo.jogos where slug = %s", (slug,))


def test_editar_e_desativar_preservam_compra_e_preco(acervo, monkeypatch):  # noqa: F811
    monkeypatch.setattr(jogos_administrativos, "obter_pool", lambda: acervo.pool)
    monkeypatch.setattr(catalogo, "obter_pool", lambda: acervo.pool)
    _, admin = acervo.cliente(perfil="administrador")
    _, cliente = acervo.cliente()
    jogo_id = acervo.jogo_fisico(3, preco=Decimal("49.90"))
    pedido_id, chaves = acervo.comprar(cliente, jogo_id)
    with acervo.pool.connection() as conexao:
        categoria_id, slug = conexao.execute(
            "select categoria_id, slug from catalogo.jogos where id = %s", (jogo_id,)
        ).fetchone()

    rota = f"{ROTA}/{jogo_id}"
    dados = {**dados_do_jogo(categoria_id, slug), "preco": "79.90"}
    alterado = acervo.api.put(rota, json=dados, headers=admin)
    assert alterado.status_code == 200
    assert alterado.json()["chaves_disponiveis"] == 2
    assert acervo.api.get(f"/jogos/{jogo_id}").json()["preco"] == "79.90"
    assert acervo.api.delete(rota, headers=admin).status_code == 204
    assert acervo.api.delete(rota, headers=admin).status_code == 204
    assert acervo.api.get(f"/jogos/{jogo_id}").status_code == 404
    assert acervo.api.delete(f"{ROTA}/9223372036854775807", headers=admin).status_code == 404

    pedido = acervo.api.get(f"/pedidos/{pedido_id}", headers=cliente)
    assert pedido.status_code == 200
    assert pedido.json()["valor_total"] == "49.90"
    assert pedido.json()["itens"][0]["preco_unitario"] == "49.90"
    assert sorted(chave["codigo"] for chave in pedido.json()["chaves"]) == chaves
    with acervo.pool.connection() as conexao:
        assert conexao.execute(
            "select ativo, chaves_disponiveis from catalogo.jogos where id = %s", (jogo_id,)
        ).fetchone() == (False, 2)
