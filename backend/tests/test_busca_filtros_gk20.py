"""GK-20: validação HTTP e consulta real no banco local isolado."""

from contextlib import nullcontext
from types import SimpleNamespace

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.servicos import catalogo

cliente = TestClient(app)


@pytest.fixture
def cliente_catalogo(conexao, monkeypatch):
    pool = SimpleNamespace(connection=lambda: nullcontext(conexao))
    monkeypatch.setattr(catalogo, "obter_pool", lambda: pool)
    return cliente


@pytest.mark.parametrize(
    "parametros",
    [
        {"preco_min": "-1"},
        {"preco_max": "nan"},
        {"preco_min": "20", "preco_max": "10"},
        {"genero": ""},
        {"plataforma": "x" * 81},
        {"busca": "x" * 151},
    ],
)
def test_entrada_invalida_nao_consulta_banco(monkeypatch, parametros):
    monkeypatch.setattr(catalogo, "listar_jogos", lambda *args: pytest.fail("consultou banco"))
    assert cliente.get("/jogos", params=parametros).status_code == 422


def test_busca_sem_acento_e_maiusculas(cliente_catalogo):
    resposta = cliente_catalogo.get("/jogos", params={"busca": "LAMINA"})
    assert resposta.status_code == 200
    assert [item["nome"] for item in resposta.json()["itens"]] == ["Lâmina do Sertão"]
    assert resposta.json()["total"] == 1


@pytest.mark.parametrize("termo", ["%", "_", "' OR true --"])
def test_caracteres_especiais_sao_literais(cliente_catalogo, termo):
    resposta = cliente_catalogo.get("/jogos", params={"busca": termo})
    assert resposta.status_code == 200
    assert resposta.json()["total"] == 0


def test_filtros_combinados_e_limites_inclusivos(cliente_catalogo):
    resposta = cliente_catalogo.get(
        "/jogos",
        params={
            "busca": "LAMINA",
            "genero": "Ação",
            "plataforma": "pc",
            "preco_min": "149.90",
            "preco_max": "149.90",
        },
    )
    assert resposta.status_code == 200
    assert [item["slug"] for item in resposta.json()["itens"]] == ["lamina-do-sertao"]
    assert resposta.json()["total_paginas"] == 1


def test_total_e_paginacao_apos_filtrar(cliente_catalogo, conexao):
    conexao.execute("update catalogo.jogos set nome = 'Busca comum' where ativo")
    primeira = cliente_catalogo.get("/jogos", params={"busca": "busca", "pagina": 1}).json()
    segunda = cliente_catalogo.get("/jogos", params={"busca": "BUSCA", "pagina": 2}).json()
    assert (primeira["total"], primeira["total_paginas"]) == (23, 2)
    assert (len(primeira["itens"]), len(segunda["itens"])) == (20, 3)
    assert not {j["id"] for j in primeira["itens"]} & {j["id"] for j in segunda["itens"]}


def test_opcoes_refletem_apenas_jogos_ativos(cliente_catalogo):
    resposta = cliente_catalogo.get("/jogos/filtros")
    assert resposta.status_code == 200
    assert "Ação" in resposta.json()["generos"]
    assert resposta.json()["plataformas"] == ["PC"]


def test_normalizacao_do_termo():
    assert catalogo.normalizar_termo("LÂMINA") == "lamina"
