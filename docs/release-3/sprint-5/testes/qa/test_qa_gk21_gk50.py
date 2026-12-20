"""QA independente da GK-21 e da GK-50 (GK-200 e GK-202): casos QA-R3-035 a 041.

Roda sobre PostgreSQL local real, com as fixtures da suíte do backend. Copie este arquivo
para `backend/tests/` no commit a validar e rode
`pytest tests/test_qa_gk21_gk50.py -v` com `TEST_DATABASE_URL` apontando para um banco de
teste. Com `QA_EVIDENCIA=<arquivo.json>`, as respostas observadas são gravadas para o registro.
"""

import importlib
import json
import os
import pkgutil
from datetime import UTC, datetime, timedelta
from decimal import Decimal
from uuid import uuid4

import jwt
import pytest
from test_biblioteca_banco import acervo  # noqa: F401
from test_carrinho_banco import ambiente  # noqa: F401
from test_pagamentos_banco import loja  # noqa: F401
from test_reservas_banco import reserva  # noqa: F401

import app.servicos

ROTA = "/administracao/jogos"
NEGADO = {"detail": "Esta área é exclusiva de administradores."}
EVIDENCIA: dict = {}
TERMOS_TECNICOS = ("String should", "Input should", "Field required", "value is not", "Traceback")


def registrar(caso, chave, valor):
    EVIDENCIA.setdefault(caso, {})[chave] = valor


@pytest.fixture(scope="module", autouse=True)
def gravar_evidencia():
    yield
    destino = os.environ.get("QA_EVIDENCIA")
    if destino:
        with open(destino, "w", encoding="utf-8") as arquivo:
            json.dump(EVIDENCIA, arquivo, ensure_ascii=False, indent=2, default=str)


@pytest.fixture
def qa(acervo, monkeypatch):  # noqa: F811
    """Todos os serviços usam o mesmo pool do banco de teste."""
    for modulo in pkgutil.iter_modules(app.servicos.__path__):
        servico = importlib.import_module(f"app.servicos.{modulo.name}")
        if hasattr(servico, "obter_pool"):
            monkeypatch.setattr(servico, "obter_pool", lambda: acervo.pool)
    criados = []
    acervo.criados = criados
    try:
        yield acervo
    finally:
        with acervo.pool.connection() as conexao:
            conexao.execute("delete from catalogo.jogos where slug = any(%s)", (criados,))


def sql(qa, consulta, *parametros):
    with qa.pool.connection() as conexao:
        return conexao.execute(consulta, parametros).fetchall()


def total_de_jogos(qa):
    return sql(qa, "select count(*) from catalogo.jogos")[0][0]


def linha_do_jogo(qa, jogo_id):
    return sql(
        qa,
        "select slug, nome, preco, classificacao, ativo, chaves_disponiveis"
        " from catalogo.jogos where id = %s",
        jogo_id,
    )


def dados_validos(qa, admin, **mudancas):
    categoria = qa.api.get("/administracao/categorias", headers=admin).json()[0]
    slug = "qa-r3-" + uuid4().hex[:16]
    qa.criados.append(slug)
    dados = {
        "categoria_id": categoria["id"],
        "slug": slug,
        "nome": "Jogo QA " + uuid4().hex[:8],
        "descricao": "Jogo cadastrado pelo QA para validar a GK-21.",
        "preco": "59.90",
        "plataforma": "PC",
        "classificacao": "14",
        "capa_url": "https://exemplo.com/capa-qa.png",
    }
    return categoria, {**dados, **mudancas}


def mensagens(resposta):
    detalhe = resposta.json()["detail"]
    return [erro["msg"] for erro in detalhe] if isinstance(detalhe, list) else [detalhe]


ROTA_DO_LOTE = "/administracao/jogos/{jogo_id}/chaves/lote"


def tem_rota_do_lote():
    """A rota do lote (GK-22/GK-51, PR #104) entra na matriz quando está no código testado."""
    from app.main import criar_app

    return ROTA_DO_LOTE in criar_app().openapi()["paths"]


def chamadas(jogo_id, dados):
    lista = [
        ("GET", "/administracao/jogos", None),
        ("GET", "/administracao/categorias", None),
        ("POST", "/administracao/jogos", dados),
        ("PUT", f"/administracao/jogos/{jogo_id}", dados),
    ]
    if tem_rota_do_lote():
        codigos = "\n".join("QA-LOTE-" + uuid4().hex for _ in range(3))
        lista.append(("POST", ROTA_DO_LOTE.format(jogo_id=jogo_id), {"codigos": codigos}))
    return [*lista, ("DELETE", f"/administracao/jogos/{jogo_id}", None)]


def chamar(qa, metodo, rota, corpo, headers):
    return qa.api.request(metodo, rota, json=corpo, headers=headers)


def test_qa_r3_035_cadastro_valido_aparece_no_catalogo_publico(qa):
    _, admin = qa.cliente(perfil="administrador")
    categoria, dados = dados_validos(qa, admin)
    antes = total_de_jogos(qa)

    criado = qa.api.post(ROTA, json=dados, headers=admin)
    assert criado.status_code == 201, criado.text
    jogo = criado.json()
    assert jogo["ativo"] is True and jogo["chaves_disponiveis"] == 0
    assert (jogo["preco"], jogo["plataforma"], jogo["classificacao"]) == ("59.90", "PC", "14")
    assert jogo["categoria_id"] == categoria["id"] and jogo["capa_url"] == dados["capa_url"]
    assert total_de_jogos(qa) == antes + 1

    busca = qa.api.get("/jogos", params={"busca": dados["nome"]}).json()["itens"]
    assert [item["id"] for item in busca] == [jogo["id"]]
    detalhe = qa.api.get(f"/jogos/{jogo['id']}").json()
    assert detalhe["genero"] == categoria["nome"] and detalhe["plataforma"] == "PC"
    assert detalhe["preco"] == "59.90" and detalhe["disponibilidade"] == "Esgotado"
    registrar("035", "cadastro", {"status": criado.status_code, "jogo": jogo})
    registrar("035", "catalogo_publico", detalhe)


def test_qa_r3_036_dados_invalidos_recusados_sem_gravar(qa):
    _, admin = qa.cliente(perfil="administrador")
    _, dados = dados_validos(qa, admin)
    sem_descricao = {k: v for k, v in dados.items() if k != "descricao"}
    casos = {
        "nome vazio": {**dados, "nome": ""},
        "nome só com espaços": {**dados, "nome": "   "},
        "nome com 151 caracteres": {**dados, "nome": "x" * 151},
        "preço negativo": {**dados, "preco": "-1.00"},
        "preço com 3 casas": {**dados, "preco": "10.123"},
        "classificação fora da lista": {**dados, "classificacao": "13"},
        "slug com maiúscula e espaço": {**dados, "slug": "Jogo QA"},
        "capa que não é URL": {**dados, "capa_url": "nao-e-url"},
        "descrição ausente": sem_descricao,
        "campo extra (ativo)": {**dados, "ativo": False},
        "campo extra (chaves_disponiveis)": {**dados, "chaves_disponiveis": 50},
        "categoria inexistente": {**dados, "categoria_id": 9_223_372_036_854_775_807},
    }
    antes = total_de_jogos(qa)
    observado = {}
    for nome, corpo in casos.items():
        resposta = qa.api.post(ROTA, json=corpo, headers=admin)
        textos = mensagens(resposta)
        observado[nome] = {"status": resposta.status_code, "mensagens": textos}
        assert resposta.status_code == 422, (nome, resposta.text)
        assert all(textos) and not any(t in m for m in textos for t in TERMOS_TECNICOS), nome
    assert total_de_jogos(qa) == antes
    assert not sql(qa, "select 1 from catalogo.jogos where slug = %s", dados["slug"])

    # O mesmo cadastro válido passa, e repetir o slug devolve 409 sem duplicar.
    assert qa.api.post(ROTA, json=dados, headers=admin).status_code == 201
    repetido = qa.api.post(ROTA, json=dados, headers=admin)
    observado["slug repetido"] = {"status": repetido.status_code, "mensagens": mensagens(repetido)}
    assert repetido.status_code == 409
    assert total_de_jogos(qa) == antes + 1
    registrar("036", "respostas", observado)


def test_qa_r3_037_edicao_muda_catalogo_e_preserva_preco_do_pedido(qa):
    _, admin = qa.cliente(perfil="administrador")
    _, cliente = qa.cliente()
    jogo_id = qa.jogo_fisico(3, preco=Decimal("49.90"))
    pedido_id, chaves = qa.comprar(cliente, jogo_id)
    ((slug, nome_antigo, _, classificacao, _, estoque),) = linha_do_jogo(qa, jogo_id)
    categoria_id = sql(qa, "select categoria_id from catalogo.jogos where id = %s", jogo_id)[0][0]
    novo_nome = "Nome editado QA " + uuid4().hex[:6]
    corpo = {
        "categoria_id": categoria_id,
        "slug": slug,
        "nome": novo_nome,
        "descricao": "Descrição editada pelo QA.",
        "preco": "79.90",
        "plataforma": "PC",
        "classificacao": classificacao,
        "capa_url": None,
    }

    editado = qa.api.put(f"{ROTA}/{jogo_id}", json=corpo, headers=admin)
    assert editado.status_code == 200, editado.text
    assert editado.json()["preco"] == "79.90" and editado.json()["nome"] == novo_nome
    assert editado.json()["chaves_disponiveis"] == estoque
    publico = qa.api.get(f"/jogos/{jogo_id}").json()
    assert publico["preco"] == "79.90" and publico["nome"] == novo_nome

    pedido = qa.api.get(f"/pedidos/{pedido_id}", headers=cliente).json()
    assert pedido["valor_total"] == "49.90"
    assert pedido["itens"][0]["preco_unitario"] == "49.90"
    assert sorted(c["codigo"] for c in pedido["chaves"]) == chaves
    historico = qa.api.get("/pedidos", headers=cliente).json()["itens"]
    assert [p["valor_total"] for p in historico if p["pedido_id"] == pedido_id] == ["49.90"]

    # Edição inválida, slug de outro jogo e jogo inexistente não alteram nada.
    outro = qa.jogo_fisico(1)
    slug_outro = sql(qa, "select slug from catalogo.jogos where id = %s", outro)[0][0]
    antes = linha_do_jogo(qa, jogo_id)
    respostas = {
        "preço negativo": qa.api.put(
            f"{ROTA}/{jogo_id}", json={**corpo, "preco": "-5"}, headers=admin
        ),
        "slug de outro jogo": qa.api.put(
            f"{ROTA}/{jogo_id}", json={**corpo, "slug": slug_outro}, headers=admin
        ),
        "jogo inexistente": qa.api.put(f"{ROTA}/9223372036854775807", json=corpo, headers=admin),
    }
    assert [r.status_code for r in respostas.values()] == [422, 409, 404]
    assert linha_do_jogo(qa, jogo_id) == antes
    registrar("037", "edicao", editado.json())
    registrar(
        "037", "nome_no_pedido_antigo", {"antes": nome_antigo, "depois": pedido["itens"][0]["nome"]}
    )
    registrar(
        "037", "pedido_antigo", {"valor_total": pedido["valor_total"], "preco_unitario": "49.90"}
    )
    registrar("037", "recusas", {k: [r.status_code, mensagens(r)] for k, r in respostas.items()})


def test_qa_r3_038_desativar_jogo_com_pedidos_preserva_historico(qa):
    _, admin = qa.cliente(perfil="administrador")
    _, comprador = qa.cliente()
    _, outro_cliente = qa.cliente()
    jogo_id = qa.jogo_fisico(4, preco=Decimal("39.90"))
    pedido_id, chaves = qa.comprar(comprador, jogo_id)
    assert (
        qa.api.post(
            "/carrinho/itens", json={"jogo_id": jogo_id, "quantidade": 1}, headers=outro_cliente
        ).status_code
        == 200
    )
    nome = linha_do_jogo(qa, jogo_id)[0][1]
    estoque_antes = linha_do_jogo(qa, jogo_id)[0][5]

    desativado = qa.api.delete(f"{ROTA}/{jogo_id}", headers=admin)
    assert desativado.status_code == 204
    assert qa.api.delete(f"{ROTA}/{jogo_id}", headers=admin).status_code == 204  # idempotente

    # Sai do catálogo público, mas não é apagado.
    assert qa.api.get(f"/jogos/{jogo_id}").status_code == 404
    ids_publicos = [j["id"] for j in qa.api.get("/jogos", params={"busca": nome}).json()["itens"]]
    assert jogo_id not in ids_publicos
    ((_, _, _, _, ativo, estoque),) = linha_do_jogo(qa, jogo_id)
    assert ativo is False and estoque == estoque_antes
    vendidas = sql(qa, "select count(*) from catalogo.chaves where jogo_id = %s", jogo_id)[0][0]
    assert vendidas == 4

    # Quem comprou continua vendo pedido, histórico e chaves.
    pedido = qa.api.get(f"/pedidos/{pedido_id}", headers=comprador)
    assert pedido.status_code == 200
    assert sorted(c["codigo"] for c in pedido.json()["chaves"]) == chaves
    assert pedido_id in [
        p["pedido_id"] for p in qa.api.get("/pedidos", headers=comprador).json()["itens"]
    ]
    biblioteca = qa.api.get("/biblioteca", headers=comprador).json()
    codigos = sorted(c["codigo"] for j in biblioteca["jogos"] for c in j["chaves"])
    assert codigos == chaves

    # A administração ainda lista o jogo, marcado como inativo.
    pagina, achado = 1, None
    while achado is None:
        dados = qa.api.get(ROTA, params={"pagina": pagina}, headers=admin).json()
        achado = next((j for j in dados["itens"] if j["id"] == jogo_id), None)
        if pagina >= dados["total_paginas"]:
            break
        pagina += 1
    assert achado is not None and achado["ativo"] is False

    # Ninguém consegue comprar o jogo desativado, nem quem já o tinha no carrinho.
    novo_item = qa.api.post(
        "/carrinho/itens", json={"jogo_id": jogo_id, "quantidade": 1}, headers=comprador
    )
    carrinho = qa.api.get("/carrinho", headers=outro_cliente)
    reserva_tentada = qa.api.post(
        "/pedidos/reservas", json={"chave_idempotencia": str(uuid4())}, headers=outro_cliente
    )
    assert novo_item.status_code == 404
    assert reserva_tentada.status_code >= 400
    assert linha_do_jogo(qa, jogo_id)[0][5] == estoque_antes
    registrar(
        "038",
        "resultado",
        {
            "delete": desativado.status_code,
            "publico_detalhe": 404,
            "banco": {"ativo": ativo, "chaves_disponiveis": estoque, "chaves_do_jogo": vendidas},
            "pedido_e_biblioteca_do_comprador": "preservados",
            "carrinho_novo_item": [novo_item.status_code, mensagens(novo_item)],
            "carrinho_com_jogo_ja_adicionado": [carrinho.status_code, carrinho.json()],
            "reserva_do_carrinho": [reserva_tentada.status_code, mensagens(reserva_tentada)],
        },
    )


def test_qa_r3_039_rotas_novas_recusam_token_ausente_invalido_ou_vencido(qa):
    usuario, admin = qa.cliente(perfil="administrador")
    jogo_id = qa.jogo_fisico(2)
    _, dados = dados_validos(qa, admin)
    token = admin["Authorization"].split()[1]
    cabecalho, carga, assinatura = token.split(".")
    agora = datetime.now(UTC)
    falsos = {
        "sem token": {},
        "esquema Basic": {"Authorization": "Basic abc"},
        "assinatura adulterada": {
            "Authorization": "Bearer "
            + ".".join(
                [cabecalho, carga, assinatura[:-2] + ("AA" if assinatura[-2:] != "AA" else "BB")]
            )
        },
        "outra chave": {
            "Authorization": "Bearer "
            + jwt.encode(
                {"sub": str(usuario.id), "exp": agora + timedelta(minutes=5)},
                "outra-chave-com-mais-de-trinta-e-dois-bytes-ok",
                algorithm="HS256",
            )
        },
        "alg none": {
            "Authorization": "Bearer "
            + jwt.encode(
                {"sub": str(usuario.id), "exp": agora + timedelta(minutes=5)},
                None,
                algorithm="none",
            )
        },
        "vencido": {
            "Authorization": "Bearer "
            + jwt.encode(
                {"sub": str(usuario.id), "exp": agora - timedelta(seconds=1)},
                os.environ["JWT_SECRET"],
                algorithm="HS256",
            )
        },
    }
    antes, linha = total_de_jogos(qa), linha_do_jogo(qa, jogo_id)
    matriz = {}
    for rotulo, headers in falsos.items():
        for metodo, rota, corpo in chamadas(jogo_id, dados):
            resposta = chamar(qa, metodo, rota, corpo, headers)
            matriz[f"{rotulo} | {metodo} {rota}"] = resposta.status_code
            assert resposta.status_code == 401, (rotulo, metodo, rota, resposta.text)
    assert total_de_jogos(qa) == antes and linha_do_jogo(qa, jogo_id) == linha
    registrar("039", "matriz", matriz)


def test_qa_r3_040_cliente_recebe_403_em_todas_as_rotas_novas(qa):
    _, admin = qa.cliente(perfil="administrador")
    _, cliente = qa.cliente()
    jogo_id = qa.jogo_fisico(2)
    _, dados = dados_validos(qa, admin)
    antes, linha = total_de_jogos(qa), linha_do_jogo(qa, jogo_id)
    matriz = {}
    for metodo, rota, corpo in chamadas(jogo_id, dados):
        resposta = chamar(qa, metodo, rota, corpo, cliente)
        matriz[f"{metodo} {rota}"] = [resposta.status_code, resposta.json()]
        assert resposta.status_code == 403 and resposta.json() == NEGADO, (metodo, rota)
    assert total_de_jogos(qa) == antes and linha_do_jogo(qa, jogo_id) == linha
    registrar("040", "matriz", matriz)


def test_qa_r3_041_administrador_acessa_e_perde_acesso_ao_ser_rebaixado(qa):
    usuario, admin = qa.cliente(perfil="administrador")
    jogo_id = qa.jogo_fisico(2)
    _, dados = dados_validos(qa, admin)
    _, edicao = dados_validos(qa, admin)
    edicao["slug"] = linha_do_jogo(qa, jogo_id)[0][0]  # mantém o slug do jogo editado
    _, mais_dados = dados_validos(qa, admin)
    esperado = {"GET": 200, "POST": 201, "PUT": 200, "DELETE": 204}
    matriz = {}
    for metodo, rota, corpo in chamadas(jogo_id, dados):
        corpo = edicao if metodo == "PUT" else corpo
        resposta = chamar(qa, metodo, rota, corpo, admin)
        matriz[f"administrador | {metodo} {rota}"] = resposta.status_code
        assert resposta.status_code == esperado[metodo], (metodo, rota, resposta.text)

    # Rebaixado no banco, o mesmo token perde o acesso na hora.
    sql_exec(qa, "update core.usuarios set perfil = 'cliente' where id = %s", usuario.id)
    outro = qa.jogo_fisico(2)
    antes, linha = total_de_jogos(qa), linha_do_jogo(qa, outro)
    for metodo, rota, corpo in chamadas(outro, mais_dados):
        resposta = chamar(qa, metodo, rota, corpo, admin)
        matriz[f"rebaixado | {metodo} {rota}"] = resposta.status_code
        assert resposta.status_code == 403 and resposta.json() == NEGADO, (metodo, rota)

    # Administrador desativado também perde o acesso.
    desativado, token_desativado = qa.cliente(perfil="administrador")
    sql_exec(qa, "update core.usuarios set ativo = false where id = %s", desativado.id)
    for metodo, rota, corpo in chamadas(outro, mais_dados):
        resposta = chamar(qa, metodo, rota, corpo, token_desativado)
        matriz[f"desativado | {metodo} {rota}"] = resposta.status_code
        assert resposta.status_code in (401, 403), (metodo, rota)
    assert total_de_jogos(qa) == antes and linha_do_jogo(qa, outro) == linha
    registrar("041", "matriz", matriz)


def sql_exec(qa, comando, *parametros):
    with qa.pool.connection() as conexao:
        conexao.execute(comando, parametros)
