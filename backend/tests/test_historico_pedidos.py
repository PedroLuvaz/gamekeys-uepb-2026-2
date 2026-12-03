"""GK-23: contrato HTTP, autenticação e indisponibilidade sem expor dados internos."""

from datetime import UTC, date, datetime

import psycopg
import pytest
from fastapi.testclient import TestClient

from app.main import criar_app
from app.servicos import autenticacao, historico_pedidos


@pytest.fixture
def acesso(monkeypatch):
    monkeypatch.setenv("JWT_SECRET", "segredo-local-gk23-com-mais-de-trinta-e-dois-bytes")
    usuario = autenticacao.UsuarioPersistido(
        id=23,
        nome="Cliente de teste",
        email="gk23@example.com",
        senha_hash="hash-nao-utilizado",
        data_nascimento=date(1990, 1, 1),
        perfil="cliente",
        ativo=True,
    )
    monkeypatch.setattr(autenticacao, "buscar_ativo_por_id", lambda _: usuario)
    token, _ = autenticacao.criar_token(usuario)
    with TestClient(criar_app()) as api:
        yield api, usuario, {"Authorization": f"Bearer {token}"}


@pytest.mark.parametrize("headers", [{}, {"Authorization": "Bearer invalido"}])
def test_historico_exige_sessao(acesso, headers):
    api, _, _ = acesso
    assert api.get("/pedidos", headers=headers).status_code == 401


def test_historico_recusa_sessao_expirada(acesso):
    api, usuario, _ = acesso
    token, _ = autenticacao.criar_token(usuario, agora=datetime(2020, 1, 1, tzinfo=UTC))
    assert api.get("/pedidos", headers={"Authorization": f"Bearer {token}"}).status_code == 401


@pytest.mark.parametrize("pagina", ["0", "-1", "abc", "1.5", "2147483648"])
def test_paginacao_invalida_nao_consulta_banco(acesso, pagina, monkeypatch):
    api, _, headers = acesso
    monkeypatch.setattr(historico_pedidos, "obter_pool", lambda: pytest.fail("Não consultar"))
    assert api.get(f"/pedidos?pagina={pagina}", headers=headers).status_code == 422


def test_perfil_administrador_nao_consulta_historico_de_cliente(acesso, monkeypatch):
    api, usuario, headers = acesso
    usuario.perfil = "administrador"
    monkeypatch.setattr(historico_pedidos, "obter_pool", lambda: pytest.fail("Não consultar"))
    assert api.get("/pedidos", headers=headers).status_code == 403


def test_falha_no_banco_nao_expoe_conexao(acesso, monkeypatch):
    api, _, headers = acesso

    def falhar():
        raise psycopg.OperationalError("detalhe-interno-gk23")

    monkeypatch.setattr(historico_pedidos, "obter_pool", falhar)
    resposta = api.get("/pedidos", headers=headers)
    assert resposta.status_code == 503
    assert resposta.json() == {"detail": "Histórico temporariamente indisponível."}
    assert "detalhe-interno" not in resposta.text
