"""GK-17: contrato, perfil e erros públicos da biblioteca de chaves."""

from datetime import UTC, date, datetime

import psycopg
import pytest
from fastapi.testclient import TestClient
from psycopg_pool import PoolTimeout

from app.db import BancoNaoConfigurado
from app.esquemas.biblioteca import Biblioteca, ChaveNaBiblioteca, JogoNaBiblioteca
from app.esquemas.clientes import ClienteCadastrado
from app.main import criar_app
from app.rotas.autenticacao import usuario_atual
from app.servicos import biblioteca, carrinho

ENTREGA = datetime(2026, 12, 2, 13, 0, tzinfo=UTC)


def cliente(perfil="cliente"):
    return ClienteCadastrado(
        id=9,
        nome="Cliente Biblioteca",
        email="biblioteca@example.com",
        data_nascimento=date(1990, 1, 1),
        perfil=perfil,
    )


@pytest.fixture
def api():
    app = criar_app()
    app.dependency_overrides[usuario_atual] = cliente
    with TestClient(app) as api:
        yield api


def test_devolve_as_chaves_por_jogo_do_cliente_da_sessao(api, monkeypatch):
    def consultar(usuario):
        assert usuario.id == 9
        return Biblioteca(
            total_chaves=2,
            jogos=[
                JogoNaBiblioteca(
                    jogo_id=3,
                    slug="lenda-esquecida",
                    nome="Lenda Esquecida",
                    capa_url="/capas/lenda-esquecida.webp",
                    chaves=[
                        ChaveNaBiblioteca(codigo="AAAA", pedido_id=7, entregue_em=ENTREGA),
                        ChaveNaBiblioteca(codigo="BBBB", pedido_id=7, entregue_em=ENTREGA),
                    ],
                )
            ],
        )

    monkeypatch.setattr(biblioteca, "consultar_biblioteca", consultar)
    resposta = api.get("/biblioteca")
    assert resposta.status_code == 200
    # Os códigos de ativação não podem ficar guardados em cache do cliente HTTP.
    assert resposta.headers["cache-control"] == "no-store"
    assert resposta.json() == {
        "total_chaves": 2,
        "jogos": [
            {
                "jogo_id": 3,
                "slug": "lenda-esquecida",
                "nome": "Lenda Esquecida",
                "capa_url": "/capas/lenda-esquecida.webp",
                "chaves": [
                    {"codigo": "AAAA", "pedido_id": 7, "entregue_em": "2026-12-02T13:00:00Z"},
                    {"codigo": "BBBB", "pedido_id": 7, "entregue_em": "2026-12-02T13:00:00Z"},
                ],
            }
        ],
    }


def test_biblioteca_vazia_e_uma_resposta_normal(api, monkeypatch):
    monkeypatch.setattr(
        biblioteca, "consultar_biblioteca", lambda _: Biblioteca(total_chaves=0, jogos=[])
    )
    resposta = api.get("/biblioteca")
    assert resposta.status_code == 200
    assert resposta.json() == {"total_chaves": 0, "jogos": []}


def test_sem_token_recebe_401_sem_consultar_o_banco(monkeypatch):
    def nao_deveria_consultar(_):
        raise AssertionError("a biblioteca não pode ser consultada sem sessão")

    monkeypatch.setattr(biblioteca, "consultar_biblioteca", nao_deveria_consultar)
    with TestClient(criar_app()) as api_sem_sessao:
        assert api_sem_sessao.get("/biblioteca").status_code == 401
        resposta = api_sem_sessao.get("/biblioteca", headers={"Authorization": "Bearer invalido"})
        assert resposta.status_code == 401


def test_administrador_recebe_403(monkeypatch):
    app = criar_app()
    app.dependency_overrides[usuario_atual] = lambda: cliente("administrador")
    monkeypatch.setattr(
        biblioteca, "obter_pool", lambda: pytest.fail("perfil é conferido antes do banco")
    )
    with TestClient(app) as api_admin:
        resposta = api_admin.get("/biblioteca")
    assert resposta.status_code == 403
    assert resposta.json() == {"detail": "A biblioteca de chaves é exclusiva de clientes."}


@pytest.mark.parametrize(
    "erro", [BancoNaoConfigurado(), psycopg.OperationalError("senha=segredo"), PoolTimeout()]
)
def test_falha_do_banco_vira_503_sem_detalhe_tecnico(api, monkeypatch, erro):
    def falhar(_):
        raise erro

    monkeypatch.setattr(biblioteca, "consultar_biblioteca", falhar)
    resposta = api.get("/biblioteca")
    assert resposta.status_code == 503
    assert resposta.json() == {
        "detail": "Biblioteca temporariamente indisponível. Tente novamente em instantes."
    }
    assert "segredo" not in resposta.text


def test_erro_de_perfil_do_servico_vira_403(api, monkeypatch):
    def recusar(_):
        raise carrinho.ClienteNaoPermitido

    monkeypatch.setattr(biblioteca, "consultar_biblioteca", recusar)
    assert api.get("/biblioteca").status_code == 403
