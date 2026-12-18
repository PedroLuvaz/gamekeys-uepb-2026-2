"""QA-R3-052: smoke da homologação na versão final da Sprint 5, executado pelo QA.

Base: o smoke QA-R3-033 da Sprint 4, com o mesmo cuidado no ambiente compartilhado.
- Cria 2 contas de cliente descartáveis (e-mail @example.com).
- Faz 1 pedido e cancela, devolvendo a chave ao estoque.
- Faz 1 compra paga do jogo mais barato.
- Com cliente, as rotas de administração da Sprint 5 só recebem leituras (GET): nada é gravado.

Com ADMIN_EMAIL e ADMIN_SENHA (conta de administrador de teste fornecida pelo PO/DevOps), o
roteiro roda o fluxo da GK-21 num jogo próprio do QA: cadastrar, editar o preço e
conferir no catálogo. Com a rota do lote (GK-22/GK-51) publicada, cadastra 3 chaves
sintéticas nesse jogo e confere a recusa de uma repetida. No fim, o jogo de teste é desativado.
O jogo de teste fica inativo, com nome "QA Smoke S5 ...", e nenhum outro jogo é alterado.

Uso:
    python qa_r3_052_smoke.py
Variáveis obrigatórias: COMMIT_ESPERADO, ADMIN_EMAIL e ADMIN_SENHA.
Variáveis opcionais: API e SAIDA.
"""

import json
import os
import secrets
import sys
import uuid

import httpx

API = os.environ.get("API", "https://gamekeys-api.vercel.app")
COMMIT = os.environ.get("COMMIT_ESPERADO", "")
ADMIN = (os.environ.get("ADMIN_EMAIL"), os.environ.get("ADMIN_SENHA"))
SENHA = secrets.token_urlsafe(24)
NEGADO = "Esta área é exclusiva de administradores."
ROTA_DO_LOTE = "/administracao/jogos/{jogo_id}/chaves/lote"
res = []

if not COMMIT or not all(ADMIN):
    sys.exit("Defina COMMIT_ESPERADO, ADMIN_EMAIL e ADMIN_SENHA antes do smoke.")


def ok(nome, cond, det=""):
    res.append({"verificacao": nome, "ok": bool(cond), "detalhe": det})
    print(
        f"{'APROVADO' if cond else 'FALHOU  '} | {nome}" + (f" | {det}" if det else "")
    )


c = httpx.Client(base_url=API, timeout=30)


def entrar(email, senha):
    tok = c.post("/auth/login", json={"email": email, "senha": senha}).json()[
        "access_token"
    ]
    return {"Authorization": f"Bearer {tok}"}


def conta(rotulo):
    email = f"qa-smoke-s5-{rotulo}-{uuid.uuid4().hex[:8]}@example.com"
    r = c.post(
        "/clientes",
        json={
            "nome": f"QA Smoke {rotulo}",
            "email": email,
            "senha": SENHA,
            "data_nascimento": "1995-05-05",
        },
    )
    assert r.status_code in (200, 201), r.text
    return entrar(email, SENHA)


def reservar(h, jogo):
    item = c.post("/carrinho/itens", headers=h, json={"jogo_id": jogo, "quantidade": 1})
    assert item.status_code == 200, item.text
    r = c.post(
        "/pedidos/reservas", headers=h, json={"chave_idempotencia": str(uuid.uuid4())}
    )
    assert r.status_code in (200, 201), r.text
    return r.json()["pedido_id"]


def disponivel(jogo):
    return c.get(f"/jogos/{jogo}").json()["disponibilidade"]


# 1. Versão e banco.
v = c.get("/saude/versao").json()
ok(
    "Versão publicada (/saude/versao)",
    v.get("commit") == COMMIT,
    v.get("commit", ""),
)
b = c.get("/saude/banco")
ok(
    "Banco da API responde (/saude/banco)",
    b.status_code == 200 and b.json().get("status") == "ok",
    b.json().get("banco", ""),
)
rotas = set(c.get("/openapi.json").json()["paths"])
tem_lote = ROTA_DO_LOTE in rotas
ok(
    "Rotas da Sprint 5 publicadas (jogos e categorias de administração)",
    {"/administracao/jogos", "/administracao/categorias", ROTA_DO_LOTE} <= rotas,
    "lote publicado" if tem_lote else "lote ainda não publicado",
)
if not all(item["ok"] for item in res):
    sys.exit("Pré-condições do smoke não atendidas; nenhum dado de teste foi criado.")

# 2. Catálogo (regressão da Sprint 4).
cat = c.get("/jogos").json()
ok(
    "Catálogo lista jogos com paginação",
    cat["total"] > 0 and len(cat["itens"]) > 0,
    f"total {cat['total']}",
)
bus = c.get("/jogos", params={"busca": "LAMINA"}).json()
ok(
    "Busca sem acento e maiúsculas (GK-20)",
    [j["nome"] for j in bus["itens"]] == ["Lâmina do Sertão"],
    str([j["nome"] for j in bus["itens"]]),
)
ok(
    "Busca sem resultado: lista vazia sem erro",
    c.get("/jogos", params={"busca": "zzz-nao-existe"}).json()["total"] == 0,
)

# 3. Contas de cliente e permissões.
a, bh = conta("a"), conta("b")
ok("Cadastro e login de cliente", c.get("/auth/me", headers=a).status_code == 200)
ok(
    "Biblioteca vazia para conta nova (GK-17)",
    c.get("/biblioteca", headers=a).json()["jogos"] == [],
)
ok(
    "Histórico vazio para conta nova (GK-23)",
    c.get("/pedidos", headers=a).json()["total"] == 0,
)
for rota in ("/administracao", "/administracao/jogos", "/administracao/categorias"):
    sem = c.get(rota)
    cli = c.get(rota, headers=a)
    ok(
        f"{rota}: 401 sem token e 403 para cliente (GK-19/GK-50)",
        sem.status_code == 401
        and cli.status_code == 403
        and cli.json() == {"detail": NEGADO},
        f"{sem.status_code}/{cli.status_code}",
    )

# 4. Compra, cancelamento e isolamento (regressão da Sprint 4).
jogos = sorted(
    c.get("/jogos", params={"preco_max": "30"}).json()["itens"],
    key=lambda j: float(j["preco"]),
)
barato = next(j for j in jogos if j["disponibilidade"] == "Disponível")["id"]
pid = reservar(a, barato)
pend = c.get(f"/pedidos/{pid}", headers=a).json()
r = c.post(f"/pedidos/{pid}/cancelamento", headers=a)
ok(
    "Reserva e cancelamento (GK-18): pendente vira cancelado e o jogo segue disponível",
    pend["status"] == "aguardando_pagamento"
    and r.status_code == 200
    and r.json()["status"] == "cancelado"
    and disponivel(barato) == "Disponível",
    f"jogo {barato}",
)
pid = reservar(a, barato)
p = c.post(f"/pedidos/{pid}/pagamento", headers=a, json={"metodo": "pix"})
ok(
    "Compra paga entrega a chave",
    p.status_code == 200
    and p.json()["status"] == "entregue"
    and len(p.json()["chaves"]) == 1,
)
bib = c.get("/biblioteca", headers=a).json()
ok(
    "Chave comprada aparece na biblioteca (GK-17)",
    sum(len(j["chaves"]) for j in bib["jogos"]) == 1,
)
outro = c.get(f"/pedidos/{pid}", headers=bh)
inexistente = c.get("/pedidos/9223372036854775807", headers=bh)
ok(
    "Outro cliente abre o pedido: 404 igual ao inexistente (GK-49/GK-70)",
    outro.status_code == 404 and outro.json() == inexistente.json(),
)

# 5. Administração (só com a conta de administrador de teste).
if all(ADMIN):
    adm = entrar(*ADMIN)
    ok(
        "Administrador acessa a área (GK-19)",
        c.get("/administracao", headers=adm).status_code == 200,
    )
    lista = c.get("/administracao/jogos", headers=adm)
    ok(
        "Listagem administrativa mostra situação e estoque (GK-21)",
        lista.status_code == 200
        and {"ativo", "chaves_disponiveis"} <= set(lista.json()["itens"][0]),
        f"{lista.json().get('total')} jogos",
    )
    categoria = c.get("/administracao/categorias", headers=adm).json()[0]["id"]
    marca = uuid.uuid4().hex[:8]
    dados = {
        "categoria_id": categoria,
        "slug": f"qa-smoke-s5-{marca}",
        "nome": f"QA Smoke S5 {marca}",
        "descricao": "Jogo de teste do smoke do QA. Fica inativo.",
        "preco": "1.00",
        "plataforma": "PC",
        "classificacao": "L",
        "capa_url": None,
    }
    novo = c.post("/administracao/jogos", headers=adm, json=dados)
    jogo_id = novo.json().get("id") if novo.status_code == 201 else None
    try:
        ok(
            "Cadastro de jogo pelo administrador (GK-21, cenário 1)",
            novo.status_code == 201 and c.get(f"/jogos/{jogo_id}").status_code == 200,
            f"jogo {jogo_id}",
        )
        ed = c.put(
            f"/administracao/jogos/{jogo_id}",
            headers=adm,
            json={**dados, "preco": "2.00"},
        )
        ok(
            "Edição de preço aparece no catálogo (GK-21)",
            ed.status_code == 200
            and c.get(f"/jogos/{jogo_id}").json()["preco"] == "2.00",
        )
        ok(
            "Cliente não edita nem desativa o jogo (403, nada gravado)",
            c.put(f"/administracao/jogos/{jogo_id}", headers=a, json=dados).status_code
            == 403
            and c.delete(f"/administracao/jogos/{jogo_id}", headers=a).status_code
            == 403
            and c.get(f"/jogos/{jogo_id}").json()["preco"] == "2.00",
        )
        if tem_lote:
            rota = ROTA_DO_LOTE.format(jogo_id=jogo_id)
            codigos = [f"QA-SMOKE-S5-{marca}-{i}" for i in range(1, 4)]
            lote = c.post(rota, headers=adm, json={"codigos": "\n".join(codigos)})
            ok(
                "Lote de 3 chaves sintéticas entra inteiro (GK-22/GK-51)",
                lote.status_code == 201 and lote.json()["cadastradas"] == 3,
                str(lote.json()),
            )
            rep = c.post(
                rota,
                headers=adm,
                json={"codigos": f"QA-SMOKE-S5-{marca}-9\n{codigos[0]}"},
            )
            ok(
                "Lote com chave repetida é recusado inteiro (409, linha 2)",
                rep.status_code == 409 and rep.json()["problemas"][0]["linha"] == 2,
                rep.json().get("detail", ""),
            )
    finally:
        if jogo_id:
            fim = c.delete(f"/administracao/jogos/{jogo_id}", headers=adm)
            ok(
                "Jogo de teste desativado e fora do catálogo (GK-21, cenário 2)",
                fim.status_code == 204
                and c.get(f"/jogos/{jogo_id}").status_code == 404,
            )
else:
    print("PULADO   | Fluxo de administrador: defina ADMIN_EMAIL e ADMIN_SENHA")

n = sum(x["ok"] for x in res)
print(f"\n{n} de {len(res)} verificações aprovadas")
with open(
    os.environ.get("SAIDA", "qa_r3_052_resultado.json"), "w", encoding="utf-8"
) as f:
    json.dump(
        {
            "api": API,
            "commit": v.get("commit"),
            "administrador": all(ADMIN),
            "lote_publicado": tem_lote,
            "aprovadas": n,
            "total": len(res),
            "verificacoes": res,
        },
        f,
        ensure_ascii=False,
        indent=2,
    )
sys.exit(0 if n == len(res) else 1)
