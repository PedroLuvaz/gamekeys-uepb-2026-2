"""QA-R3-033: smoke da homologação, executado pelo QA depois da publicação.

Chama a API pública da homologação e confere o fluxo publicado com o mínimo de efeito no
ambiente compartilhado:
- cria 2 contas de QA descartáveis (e-mail @example.com);
- faz 1 pedido e cancela, devolvendo a chave ao estoque;
- faz 1 compra paga do jogo mais barato, para conferir a chave na biblioteca.
Não altera jogos, preços nem dados de outros usuários.

Uso: python qa_r3_033_smoke.py   (variáveis API e COMMIT_ESPERADO opcionais)
"""

import json
import os
import sys
import uuid

import httpx

API = os.environ.get("API", "https://gamekeys-api.vercel.app")
COMMIT = os.environ.get("COMMIT_ESPERADO", "")
SENHA = "SenhaForte#2026"
res = []


def ok(nome, cond, det=""):
    res.append({"verificacao": nome, "ok": bool(cond), "detalhe": det})
    print(f"{'APROVADO' if cond else 'FALHOU  '} | {nome}" + (f" | {det}" if det else ""))


c = httpx.Client(base_url=API, timeout=30)


def conta(rotulo):
    email = f"qa-smoke-{rotulo}-{uuid.uuid4().hex[:8]}@example.com"
    r = c.post("/clientes", json={"nome": f"QA Smoke {rotulo}", "email": email, "senha": SENHA,
                                  "data_nascimento": "1995-05-05"})
    assert r.status_code in (200, 201), r.text
    tok = c.post("/auth/login", json={"email": email, "senha": SENHA}).json()["access_token"]
    return {"Authorization": f"Bearer {tok}"}


def reservar(h, jogo):
    assert c.post("/carrinho/itens", headers=h, json={"jogo_id": jogo, "quantidade": 1}).status_code == 200
    r = c.post("/pedidos/reservas", headers=h, json={"chave_idempotencia": str(uuid.uuid4())})
    assert r.status_code in (200, 201), r.text
    return r.json()["pedido_id"]


def disponivel(jogo):
    # A API pública mostra só a disponibilidade, não a quantidade de chaves.
    return c.get(f"/jogos/{jogo}").json()["disponibilidade"]


v = c.get("/saude/versao").json()
ok("Versão publicada (/saude/versao)", r"commit" in v and (not COMMIT or v["commit"] == COMMIT), v.get("commit", ""))
b = c.get("/saude/banco")
ok("Banco de homologação responde (/saude/banco)", b.status_code == 200 and b.json().get("status") == "ok",
   b.json().get("banco", ""))

cat = c.get("/jogos").json()
ok("Catálogo lista jogos com paginação", cat["total"] > 0 and len(cat["itens"]) > 0, f"total {cat['total']}")
bus = c.get("/jogos", params={"busca": "LAMINA"}).json()
ok("Busca sem acento e maiúsculas (GK-20)", [j["nome"] for j in bus["itens"]] == ["Lâmina do Sertão"],
   str([j["nome"] for j in bus["itens"]]))
fil = c.get("/jogos", params={"genero": "ação", "preco_min": "149.90", "preco_max": "199.90"}).json()
ok("Filtros combinados com bordas inclusivas (GK-20)",
   sorted(j["nome"] for j in fil["itens"]) == ["Cidade de Neon", "Lâmina do Sertão"], str([j["nome"] for j in fil["itens"]]))
ok("Busca sem resultado: lista vazia sem erro", c.get("/jogos", params={"busca": "zzz-nao-existe"}).json()["total"] == 0)

a, bh = conta("a"), conta("b")
ok("Cadastro e login de cliente", c.get("/auth/me", headers=a).status_code == 200)
ok("Biblioteca vazia para conta nova (GK-17)", c.get("/biblioteca", headers=a).json()["jogos"] == [])
ok("Histórico vazio para conta nova (GK-23)", c.get("/pedidos", headers=a).json()["total"] == 0)
ok("Cliente não acessa a administração (GK-19)", c.get("/administracao", headers=a).status_code == 403)
ok("Sem token: 401 na biblioteca", c.get("/biblioteca").status_code == 401)

jogos = sorted(c.get("/jogos", params={"preco_max": "30"}).json()["itens"], key=lambda j: float(j["preco"]))
barato = next(j for j in jogos if j["disponibilidade"] == "Disponível")["id"]

pid = reservar(a, barato)
pend = c.get(f"/pedidos/{pid}", headers=a).json()
r = c.post(f"/pedidos/{pid}/cancelamento", headers=a)
ok("Reserva e cancelamento (GK-18): pedido pendente vira cancelado, sem chaves, e o jogo segue disponível",
   pend["status"] == "aguardando_pagamento" and r.status_code == 200 and r.json()["status"] == "cancelado"
   and r.json()["chaves"] == [] and disponivel(barato) == "Disponível", f"jogo {barato}")
r2 = c.post(f"/pedidos/{pid}/cancelamento", headers=a)
ok("Cancelar de novo: 409", r2.status_code == 409, r2.json().get("detail", ""))

pid = reservar(a, barato)
p = c.post(f"/pedidos/{pid}/pagamento", headers=a, json={"metodo": "pix"})
ok("Compra paga entrega a chave", p.status_code == 200 and p.json()["status"] == "entregue" and len(p.json()["chaves"]) == 1)
bib = c.get("/biblioteca", headers=a).json()
ok("Chave comprada aparece na biblioteca (GK-17)", sum(len(j["chaves"]) for j in bib["jogos"]) == 1)
hist = c.get("/pedidos", headers=a).json()
ok("Histórico mostra o pedido entregue e o cancelado (GK-23)",
   sorted(i["status"] for i in hist["itens"]) == ["cancelado", "entregue"], str([i["status"] for i in hist["itens"]]))
outro = c.get(f"/pedidos/{pid}", headers=bh)
inexistente = c.get("/pedidos/9223372036854775807", headers=bh)
ok("Outro cliente abre o pedido: 404 igual ao inexistente (GK-49/GK-70)",
   outro.status_code == 404 and outro.json() == inexistente.json())
ok("Outro cliente não vê a chave na biblioteca dele", c.get("/biblioteca", headers=bh).json()["jogos"] == [])
ok("Pedido pago não pode ser cancelado", c.post(f"/pedidos/{pid}/cancelamento", headers=a).status_code == 409)

n = sum(x["ok"] for x in res)
print(f"\n{n} de {len(res)} verificações aprovadas")
with open(os.environ.get("SAIDA", "qa_r3_033_resultado.json"), "w", encoding="utf-8") as f:
    json.dump({"api": API, "commit": v.get("commit"), "aprovadas": n, "total": len(res), "verificacoes": res},
              f, ensure_ascii=False, indent=2)
sys.exit(0 if n == len(res) else 1)
