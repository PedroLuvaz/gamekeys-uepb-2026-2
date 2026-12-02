"""GK-19: autorização no servidor com JWT real e perfil vigente."""

from datetime import UTC, date, datetime

import psycopg
import pytest
from fastapi.testclient import TestClient

from app.main import criar_app
from app.servicos import autenticacao


@pytest.fixture
def acesso(monkeypatch):
    monkeypatch.setenv("JWT_SECRET", "segredo-local-gk19-exclusivo-dos-testes-com-32-bytes")
    usuario = autenticacao.UsuarioPersistido(
        id=19,
        nome="Administrador de teste",
        email="gk19@example.com",
        senha_hash="hash-nao-utilizado",
        data_nascimento=date(1990, 1, 1),
        perfil="administrador",
        ativo=True,
    )
    monkeypatch.setattr(autenticacao, "buscar_ativo_por_id", lambda _: usuario)
    with TestClient(criar_app()) as api:
        yield api, usuario


def test_administrador_ativo_tem_acesso_sem_hash_ou_token_no_corpo(acesso):
    api, usuario = acesso
    token, _ = autenticacao.criar_token(usuario)
    r = api.get("/administracao", headers={"Authorization": f"Bearer {token}"})
    assert r.status_code == 200
    assert r.json() == usuario.publico().model_dump(mode="json")
    assert token not in r.text and usuario.senha_hash not in r.text


@pytest.mark.parametrize(
    "headers", [{}, {"Authorization": "Bearer adulterado"}, {"Authorization": "Basic abc"}]
)
def test_visitante_e_token_invalido_nao_entram(acesso, headers):
    api, _ = acesso
    r = api.get("/administracao", headers=headers)
    assert r.status_code == 401
    assert r.headers["www-authenticate"] == "Bearer"


def test_token_expirado_nao_entra(acesso):
    api, usuario = acesso
    token, _ = autenticacao.criar_token(usuario, agora=datetime(2020, 1, 1, tzinfo=UTC))
    assert (
        api.get("/administracao", headers={"Authorization": f"Bearer {token}"}).status_code == 401
    )


def test_cliente_nao_entra_mesmo_com_jwt_emitido_como_administrador(acesso):
    api, usuario = acesso
    token, _ = autenticacao.criar_token(usuario)
    usuario.perfil = "cliente"
    r = api.get("/administracao", headers={"Authorization": f"Bearer {token}"})
    assert r.status_code == 403
    assert r.json() == {"detail": "Esta área é exclusiva de administradores."}


def test_promocao_de_perfil_usa_o_banco_e_nao_a_claim_antiga(acesso):
    api, usuario = acesso
    usuario.perfil = "cliente"
    token, _ = autenticacao.criar_token(usuario)
    usuario.perfil = "administrador"
    assert (
        api.get("/administracao", headers={"Authorization": f"Bearer {token}"}).status_code == 200
    )


def test_conta_desativada_nao_entra(acesso, monkeypatch):
    api, usuario = acesso
    token, _ = autenticacao.criar_token(usuario)
    monkeypatch.setattr(autenticacao, "buscar_ativo_por_id", lambda _: None)
    assert (
        api.get("/administracao", headers={"Authorization": f"Bearer {token}"}).status_code == 401
    )


def test_banco_indisponivel_nao_libera_acesso_nem_expoe_conexao(acesso, monkeypatch):
    api, usuario = acesso
    token, _ = autenticacao.criar_token(usuario)

    def falhar(_):
        raise psycopg.OperationalError("detalhe-interno-conexao-gk19")

    monkeypatch.setattr(autenticacao, "buscar_ativo_por_id", falhar)
    r = api.get("/administracao", headers={"Authorization": f"Bearer {token}"})
    assert r.status_code == 503
    assert "detalhe-interno" not in r.text
