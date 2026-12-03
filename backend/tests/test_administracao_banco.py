"""GK-19: autorização com JWT e perfil lido do PostgreSQL local real."""

from test_carrinho_banco import ambiente  # noqa: F401


def test_rebaixamento_e_inativacao_revogam_o_acesso_imediatamente(ambiente):  # noqa: F811
    usuario, headers = ambiente.conta(perfil="administrador")
    assert ambiente.api.get("/administracao", headers=headers).status_code == 200
    with ambiente.pool.connection() as c:
        c.execute("update core.usuarios set perfil='cliente' where id=%s", (usuario.id,))
    assert ambiente.api.get("/administracao", headers=headers).status_code == 403
    with ambiente.pool.connection() as c:
        c.execute(
            "update core.usuarios set perfil='administrador', ativo=false where id=%s",
            (usuario.id,),
        )
    assert ambiente.api.get("/administracao", headers=headers).status_code == 401


def test_perfil_cliente_e_recusado_e_administrador_ativo_e_aceito(ambiente):  # noqa: F811
    _, cliente = ambiente.conta()
    _, admin = ambiente.conta(perfil="administrador")
    assert ambiente.api.get("/administracao", headers=cliente).status_code == 403
    assert ambiente.api.get("/administracao", headers=admin).status_code == 200
