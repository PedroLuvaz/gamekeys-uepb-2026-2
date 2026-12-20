"""Prepara os dados locais do roteiro qa_gk199_tela.cjs: administrador, cliente e jogo com pedido pago.

Só para banco e API locais isolados. Uso: python qa_gk199_preparar.py dados.json
"""

import json
import sys
import urllib.error
import urllib.request
from uuid import uuid4

import psycopg

API = "http://127.0.0.1:8108"
DB = "postgresql://gamekeys:gamekeys@127.0.0.1:5432/gamekeys_qa108"


def http(m, p, corpo=None, token=None):
    r = urllib.request.Request(
        API + p,
        data=json.dumps(corpo).encode() if corpo is not None else None,
        method=m,
    )
    r.add_header("Content-Type", "application/json")
    if token:
        r.add_header("Authorization", "Bearer " + token)
    try:
        with urllib.request.urlopen(r) as x:
            return x.status, json.loads(x.read() or b"null")
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"null")


m = uuid4().hex[:6]
contas = {}
for papel in ("admin", "cliente"):
    email, senha = f"qa108-{papel}-{m}@example.com", "SenhaQa108!"
    assert (
        http(
            "POST",
            "/clientes",
            {
                "nome": f"QA {papel}",
                "email": email,
                "data_nascimento": "1990-01-01",
                "senha": senha,
            },
        )[0]
        == 201
    )
    contas[papel] = {"email": email, "senha": senha}
with psycopg.connect(DB, autocommit=True) as b:
    admin_id = b.execute(
        "update core.usuarios set perfil='administrador' where email=%s returning id",
        (contas["admin"]["email"],),
    ).fetchone()[0]
    cat = b.execute(
        "select id from catalogo.categorias order by id limit 1"
    ).fetchone()[0]
    jogo = b.execute(
        "insert into catalogo.jogos (categoria_id, slug, nome, descricao, preco, plataforma, classificacao) values (%s,%s,%s,'Jogo com pedido para o QA',39.90,'PC','L') returning id",
        (cat, f"aaa-qa-pedido-{m}", f"AAA QA Pedido {m}"),
    ).fetchone()[0]
    for i in range(3):
        b.execute(
            "insert into catalogo.chaves (jogo_id, codigo, cadastrada_por) values (%s,%s,%s)",
            (jogo, f"QA108-{m}-{i}", admin_id),
        )
tok = http("POST", "/auth/login", contas["cliente"])[1]["access_token"]
assert (
    http("POST", "/carrinho/itens", {"jogo_id": jogo, "quantidade": 1}, tok)[0] == 200
)
s, r = http("POST", "/pedidos/reservas", {"chave_idempotencia": str(uuid4())}, tok)
assert s == 200, r
s, p = http("POST", f"/pedidos/{r['pedido_id']}/pagamento", {"metodo": "pix"}, tok)
assert s == 200, p
out = {
    "marca": m,
    "contas": contas,
    "jogo_com_pedido": {"id": jogo, "nome": f"AAA QA Pedido {m}"},
    "pedido_id": r["pedido_id"],
    "chave_comprada": p["chaves"][0]["codigo"],
}
with open(sys.argv[1], "w") as arquivo:
    json.dump(out, arquivo, indent=1)
print(json.dumps(out))
