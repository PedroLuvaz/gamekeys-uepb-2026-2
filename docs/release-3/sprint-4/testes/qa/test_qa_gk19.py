"""QA independente da GK-19 (GK-161): casos QA-R3-017 a 021, PostgreSQL local real."""

from datetime import UTC, datetime, timedelta

import jwt
from test_carrinho_banco import ambiente  # noqa: F401


def test_qa_r3_017_administrador_ativo_acessa_sem_expor_senha(ambiente):  # noqa: F811
    usuario, headers = ambiente.conta(perfil="administrador")
    resposta = ambiente.api.get("/administracao", headers=headers)
    assert resposta.status_code == 200
    assert resposta.json()["id"] == usuario.id
    assert resposta.json()["perfil"] == "administrador"
    assert "senha" not in resposta.text


def test_qa_r3_018_cliente_recebe_403_em_portugues(ambiente):  # noqa: F811
    _, headers = ambiente.conta()
    resposta = ambiente.api.get("/administracao", headers=headers)
    assert resposta.status_code == 403
    assert resposta.json() == {"detail": "Esta área é exclusiva de administradores."}


def test_qa_r3_019_visitante_recebe_401(ambiente):  # noqa: F811
    assert ambiente.api.get("/administracao").status_code == 401
    resposta = ambiente.api.get("/administracao", headers={"Authorization": "Basic abc"})
    assert resposta.status_code == 401


def test_qa_r3_020_token_adulterado_expirado_ou_sem_assinatura_recebe_401(
    ambiente,  # noqa: F811
    monkeypatch,
):
    usuario, headers = ambiente.conta(perfil="administrador")
    token = headers["Authorization"].split()[1]
    cabecalho, carga, assinatura = token.split(".")
    adulterado = ".".join([cabecalho, carga, assinatura[:-2] + ("AA" if assinatura[-2:] != "AA" else "BB")])
    outra_chave = jwt.encode(
        {"sub": str(usuario.id), "exp": datetime.now(UTC) + timedelta(minutes=5)},
        "outra-chave-com-mais-de-trinta-e-dois-bytes-ok",
        algorithm="HS256",
    )
    sem_assinatura = jwt.encode(
        {"sub": str(usuario.id), "exp": datetime.now(UTC) + timedelta(minutes=5)},
        None,
        algorithm="none",
    )
    for falso in (adulterado, outra_chave, sem_assinatura):
        resposta = ambiente.api.get("/administracao", headers={"Authorization": "Bearer " + falso})
        assert resposta.status_code == 401, falso

    import os

    expirado = jwt.encode(
        {"sub": str(usuario.id), "exp": datetime.now(UTC) - timedelta(seconds=1)},
        os.environ["JWT_SECRET"],
        algorithm="HS256",
    )
    resposta = ambiente.api.get("/administracao", headers={"Authorization": "Bearer " + expirado})
    assert resposta.status_code == 401


def test_qa_r3_021_perfil_vem_do_banco_e_nao_do_token(ambiente):  # noqa: F811
    """Cliente promovido no token não ganha acesso; o servidor relê o perfil a cada pedido."""
    usuario, headers = ambiente.conta()
    assert ambiente.api.get("/administracao", headers=headers).status_code == 403
    with ambiente.pool.connection() as c:
        c.execute("update core.usuarios set perfil='administrador' where id=%s", (usuario.id,))
    assert ambiente.api.get("/administracao", headers=headers).status_code == 200
