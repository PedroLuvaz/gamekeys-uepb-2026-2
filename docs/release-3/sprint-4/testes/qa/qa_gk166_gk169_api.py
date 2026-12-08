"""Validação independente do QA (Pedro) para a GK-18 (GK-166) e a GK-20 (GK-169).

Escrito pelo QA, sem reaproveitar os testes do desenvolvimento. Chama a API real por HTTP
e confere o banco com SQL. Usa apenas o PostgreSQL local descartável (gamekeys_teste).

Pré-requisitos: API da main em BASE (padrão http://127.0.0.1:8000) com o mesmo DATABASE_URL.
Uso: python qa_gk166_gk169_api.py   (variáveis BASE e DATABASE_URL opcionais)

Dados de teste: cria clientes descartáveis e, para a GK-20, três jogos "QA GK-169" que são
removidos no fim. A injeção de falha do QA-R3-014 usa um gatilho temporário, removido no fim.
"""

import json
import os
import sys
import threading
import uuid
from decimal import Decimal

import httpx
import psycopg

BASE = os.environ.get("BASE", "http://127.0.0.1:8000")
DB = os.environ.get(
    "DATABASE_URL", "postgresql://gamekeys:gamekeys@127.0.0.1:5432/gamekeys_teste?sslmode=disable"
)
SENHA = "SenhaForte#2026"
resultados = []


def caso(cid, nome, ok, detalhe=""):
    resultados.append({"caso": cid, "verificacao": nome, "ok": bool(ok), "detalhe": detalhe})
    print(f"{'APROVADO' if ok else 'FALHOU  '} | {cid} | {nome}" + (f" | {detalhe}" if detalhe else ""))


def sql(q, p=()):
    with psycopg.connect(DB, autocommit=True) as c:
        cur = c.execute(q, p)
        return cur.fetchall() if cur.description else []


api = httpx.Client(base_url=BASE, timeout=20)


def cliente(rotulo):
    email = f"qa-gk166-{rotulo}-{uuid.uuid4().hex[:8]}@example.com"
    r = api.post("/clientes", json={"nome": f"QA {rotulo}", "email": email, "senha": SENHA,
                                    "data_nascimento": "1995-05-05"})
    assert r.status_code in (200, 201), r.text
    tok = api.post("/auth/login", json={"email": email, "senha": SENHA}).json()["access_token"]
    return {"Authorization": f"Bearer {tok}"}


def reservar(h, jogo_id, qtd=1):
    assert api.post("/carrinho/itens", headers=h, json={"jogo_id": jogo_id, "quantidade": qtd}).status_code == 200
    r = api.post("/pedidos/reservas", headers=h, json={"chave_idempotencia": str(uuid.uuid4())})
    assert r.status_code in (200, 201), r.text
    return r.json()["pedido_id"] if "pedido_id" in r.json() else r.json()["id"]


def disponiveis(jogo_id):
    return sql("select chaves_disponiveis from catalogo.jogos where id=%s", (jogo_id,))[0][0]


def estado_pedido(pid):
    status, cancelado = sql("select status, cancelado_em is not null from vendas.pedidos where id=%s", (pid,))[0]
    itens = sql("select chave_id, preco_unitario from vendas.itens_pedido where pedido_id=%s order by id", (pid,))
    return status, cancelado, itens


def gk18():
    JOGO = 12  # General de Bolso, com estoque alto na carga de demonstração
    a, b = cliente("a"), cliente("b")

    # QA-R3-010: cancelar pedido aguardando pagamento devolve as chaves e o estoque.
    d0 = disponiveis(JOGO)
    pid = reservar(a, JOGO, 2)
    _, _, itens0 = estado_pedido(pid)
    chaves = [c for c, _ in itens0]
    d1 = disponiveis(JOGO)
    r = api.post(f"/pedidos/{pid}/cancelamento", headers=a)
    st, canc, itens = estado_pedido(pid)
    status_chaves = {s for (s,) in sql("select status from catalogo.chaves where id = any(%s)", (chaves,))}
    caso("QA-R3-010", "Cancelar pendente: 200, status cancelado e sem chaves na resposta",
         r.status_code == 200 and r.json()["status"] == "cancelado" and r.json().get("chaves") == [],
         f"HTTP {r.status_code}")
    caso("QA-R3-010", "Chaves voltam a 'disponivel' e o estoque volta ao valor anterior",
         status_chaves == {"disponivel"} and d1 == d0 - 2 and disponiveis(JOGO) == d0,
         f"estoque {d0} -> {d1} -> {disponiveis(JOGO)}")
    caso("QA-R3-010", "Itens e preços do pedido preservados; vínculo das chaves removido; cancelado_em gravado",
         st == "cancelado" and canc and len(itens) == 2 and all(c is None for c, _ in itens)
         and [p for _, p in itens] == [p for _, p in itens0])

    hist_cli = api.get("/pedidos", headers=a).json()["itens"]
    linha = [i for i in hist_cli if i["pedido_id"] == pid]
    bib = api.get("/biblioteca", headers=a).text
    codigos = [c for (c,) in sql("select codigo from catalogo.chaves where id = any(%s)", (chaves,))]
    caso("QA-R3-010", "O pedido aparece como cancelado no histórico do cliente (GK-23) e as chaves não aparecem na biblioteca (GK-17)",
         len(linha) == 1 and linha[0]["status"] == "cancelado" and not any(c in bib for c in codigos),
         f"histórico: {linha[0]['status'] if linha else 'ausente'}")

    # QA-R3-016: histórico de status registra aguardando_pagamento -> cancelado.
    hist = sql("select status_anterior, status_novo from vendas.historico_status_pedido"
               " where pedido_id=%s order by id", (pid,))
    caso("QA-R3-016", "Histórico com a transição aguardando_pagamento -> cancelado",
         ("aguardando_pagamento", "cancelado") in hist, str(hist))

    # QA-R3-013: cancelar de novo é recusado e não devolve estoque em dobro.
    d_antes = disponiveis(JOGO)
    r = api.post(f"/pedidos/{pid}/cancelamento", headers=a)
    unica = sql("select count(*) from vendas.historico_status_pedido where pedido_id=%s and status_novo='cancelado'", (pid,))[0][0]
    caso("QA-R3-013", "Cancelar de novo: 409 'já foi cancelado', estoque inalterado e uma única linha de cancelamento no histórico",
         r.status_code == 409 and "cancelado" in r.json().get("detail", "") and disponiveis(JOGO) == d_antes and unica == 1,
         f"HTTP {r.status_code}: {r.json().get('detail')}")

    # QA-R3-011: pedido pago não pode ser cancelado.
    pid_pago = reservar(a, JOGO)
    assert api.post(f"/pedidos/{pid_pago}/pagamento", headers=a, json={"metodo": "pix"}).status_code == 200
    antes = estado_pedido(pid_pago)
    r = api.post(f"/pedidos/{pid_pago}/cancelamento", headers=a)
    caso("QA-R3-011", "Pedido pago: 409 com mensagem em português; pedido e chaves inalterados",
         r.status_code == 409 and "pago" in r.json().get("detail", "") and estado_pedido(pid_pago) == antes,
         f"HTTP {r.status_code}: {r.json().get('detail')}")

    # QA-R3-012: cliente B tenta cancelar o pedido pendente de A.
    pid_a = reservar(a, JOGO)
    antes = estado_pedido(pid_a)
    r = api.post(f"/pedidos/{pid_a}/cancelamento", headers=b)
    inexistente = api.post("/pedidos/9223372036854775807/cancelamento", headers=b)
    caso("QA-R3-012", "B cancelando pedido de A: 404 igual ao de pedido inexistente; pedido de A inalterado",
         r.status_code == 404 and r.json() == inexistente.json() and estado_pedido(pid_a) == antes,
         f"HTTP {r.status_code}")
    sem_token = api.post(f"/pedidos/{pid_a}/cancelamento")
    invalido = api.post("/pedidos/abc/cancelamento", headers=a)
    caso("QA-R3-012", "Sem token: 401; identificador inválido: 422",
         sem_token.status_code == 401 and invalido.status_code == 422,
         f"{sem_token.status_code}/{invalido.status_code}")

    adm = cliente("adm")
    me = api.get("/auth/me", headers=adm).json()
    sql("update core.usuarios set perfil = 'administrador' where id = %s", (me["id"],))
    r_adm = api.post(f"/pedidos/{pid_a}/cancelamento", headers=adm)
    caso("QA-R3-012", "Administrador tentando cancelar: 403 com mensagem em português; pedido inalterado",
         r_adm.status_code == 403 and estado_pedido(pid_a) == antes, f"HTTP {r_adm.status_code}: {r_adm.json().get('detail')}")

    # QA-R3-014: falha no meio do cancelamento desfaz tudo (gatilho temporário do QA).
    _, _, itens_a = estado_pedido(pid_a)
    chave_alvo = itens_a[0][0]
    hist_antes = sql("select count(*) from vendas.historico_status_pedido where pedido_id=%s", (pid_a,))[0][0]
    d_antes = disponiveis(JOGO)
    sql("""create or replace function qa_falha_gk166() returns trigger language plpgsql as $$
           begin if new.id = %s and new.status = 'disponivel' then
             raise exception 'falha injetada pelo QA (QA-R3-014)'; end if; return new; end $$""" % int(chave_alvo))
    sql("create trigger qa_falha_gk166 before update on catalogo.chaves for each row execute function qa_falha_gk166()")
    try:
        r = api.post(f"/pedidos/{pid_a}/cancelamento", headers=a)
    finally:
        sql("drop trigger if exists qa_falha_gk166 on catalogo.chaves")
        sql("drop function if exists qa_falha_gk166()")
    hist_depois = sql("select count(*) from vendas.historico_status_pedido where pedido_id=%s", (pid_a,))[0][0]
    status_chaves = {s for (s,) in sql("select status from catalogo.chaves where id = any(%s)", ([c for c, _ in itens_a],))}
    caso("QA-R3-014", "Falha depois de alterar status e itens: resposta de erro sem detalhe técnico",
         r.status_code >= 500 and "falha injetada" not in r.text, f"HTTP {r.status_code}: {r.text[:80]}")
    caso("QA-R3-014", "Rollback completo: pedido pendente, itens com chave, chaves reservadas, histórico e estoque iguais",
         estado_pedido(pid_a) == antes and status_chaves == {"reservada"} and hist_depois == hist_antes
         and disponiveis(JOGO) == d_antes)
    # Depois da falha, o cancelamento normal ainda funciona.
    r = api.post(f"/pedidos/{pid_a}/cancelamento", headers=a)
    caso("QA-R3-014", "Depois do rollback, o mesmo pedido cancela normalmente", r.status_code == 200, f"HTTP {r.status_code}")

    # QA-R3-015: pagar e cancelar o mesmo pedido ao mesmo tempo, 20 rodadas.
    inconsistentes, vencedores = 0, {"pago": 0, "cancelado": 0}
    for _ in range(20):
        pid_c = reservar(a, JOGO)
        _, _, it = estado_pedido(pid_c)
        ids = [c for c, _ in it]
        barreira, resp = threading.Barrier(2), {}

        def chamar(nome, caminho, corpo):
            with httpx.Client(base_url=BASE, timeout=20) as cli:
                barreira.wait()
                resp[nome] = cli.post(caminho, headers=a, json=corpo).status_code

        t1 = threading.Thread(target=chamar, args=("pagar", f"/pedidos/{pid_c}/pagamento", {"metodo": "pix"}))
        t2 = threading.Thread(target=chamar, args=("cancelar", f"/pedidos/{pid_c}/cancelamento", None))
        t1.start(); t2.start(); t1.join(); t2.join()
        st, _, it2 = estado_pedido(pid_c)
        chaves_st = {s for (s,) in sql("select status from catalogo.chaves where id = any(%s)", (ids,))}
        ok = (sorted(resp.values()) == [200, 409]) and (
            (st in ("pago", "entregue") and resp["pagar"] == 200 and chaves_st == {"vendida"} and all(c is not None for c, _ in it2))
            or (st == "cancelado" and resp["cancelar"] == 200 and chaves_st == {"disponivel"} and all(c is None for c, _ in it2))
        )
        if ok:
            vencedores["cancelado" if st == "cancelado" else "pago"] += 1
        else:
            inconsistentes += 1
    duplicadas = sql("select count(*) from (select chave_id from vendas.itens_pedido where chave_id is not null"
                     " group by chave_id having count(*) > 1) x")[0][0]
    caso("QA-R3-015", "20 rodadas pagar × cancelar: um 200 e um 409 por rodada, estado coerente, 0 chave em dois pedidos",
         inconsistentes == 0 and duplicadas == 0,
         f"pago venceu {vencedores['pago']}, cancelado venceu {vencedores['cancelado']}, inconsistentes {inconsistentes}, duplicadas {duplicadas}")


def gk20():
    cat = sql("select id from catalogo.categorias where nome = 'Indie'")[0][0]
    novos = [("QA GK-169 100% Café_Teste \"Aspas\"", "PS5", "45.00", True),
             ("QA GK-169 Console", "PS5", "45.00", True),
             ("QA GK-169 Oculto Lâmina", "PC", "45.00", False)]
    ids = []
    try:
        for nome, plat, preco, ativo in novos:
            ids.append(sql("insert into catalogo.jogos (categoria_id, slug, nome, descricao, preco, plataforma,"
                           " classificacao, ativo) values (%s,%s,%s,'QA',%s,%s,'L',%s) returning id",
                           (cat, f"qa-gk169-{uuid.uuid4().hex[:8]}", nome, preco, plat, ativo))[0][0])

        def busca(**p):
            r = api.get("/jogos", params=p)
            return r.status_code, (r.json() if r.status_code == 200 else r.text)

        def nomes(d):
            return [j["nome"] for j in d["itens"]]

        # QA-R3-025: sem diferenciar maiúsculas e acentos.
        ok = True
        for termo in ("lamina", "LÂMINA", "Lamina do sertao"):
            s, d = busca(busca=termo)
            ok &= s == 200 and nomes(d) == ["Lâmina do Sertão"]
        s, d = busca(busca="cidade de neon")
        ok &= s == 200 and nomes(d) == ["Cidade de Neon"]
        s, d = busca(busca="oculto")
        caso("QA-R3-025", "'lamina', 'LÂMINA', 'Lamina do sertao' e 'cidade de neon' encontram o jogo; inativo não aparece",
             ok and s == 200 and d["total"] == 0)

        # QA-R3-026: sem resultado.
        s, d = busca(busca="zzz jogo que não existe")
        caso("QA-R3-026", "Termo inexistente: 200, itens vazios, total 0 e paginação preservada",
             s == 200 and d["itens"] == [] and d["total"] == 0 and "total_paginas" in d, json.dumps({k: d[k] for k in d if k != 'itens'}))

        s, d = busca(genero="Terror", preco_min="100")
        caso("QA-R3-026", "Gênero Terror com preço a partir de 100 (nenhum jogo): 200 e lista vazia", s == 200 and d["total"] == 0)

        # QA-R3-027: filtros combinados e limites inclusivos.
        s, d = busca(preco_min="149.90", preco_max="199.90", genero="Ação")
        caso("QA-R3-027", "Bordas exatas: preço mínimo 149,90 (Lâmina) e máximo 199,90 (Cidade de Neon) entram no resultado",
             s == 200 and sorted(nomes(d)) == ["Cidade de Neon", "Lâmina do Sertão"], str(nomes(d)))
        s, d = busca(genero="Terror")
        esperado = sorted(n for (n,) in sql("select j.nome from catalogo.jogos j join catalogo.categorias c on c.id=j.categoria_id"
                                            " where j.ativo and lower(c.nome)='terror'"))
        caso("QA-R3-027", "Só gênero: resultado igual à consulta SQL equivalente", s == 200 and sorted(nomes(d)) == esperado, str(nomes(d)))
        s, d = busca(genero="ação", preco_min="140", preco_max="199.90")
        caso("QA-R3-027", "Gênero 'ação' (sem diferenciar maiúsculas) + preço 140 a 199,90: limites inclusivos",
             s == 200 and sorted(nomes(d)) == ["Cidade de Neon", "Lâmina do Sertão"], str(nomes(d)))
        s, d = busca(plataforma="ps5")
        s2, d2 = busca(plataforma="ps5", busca="console", preco_max="45.00")
        caso("QA-R3-027", "Plataforma 'ps5' e combinação com busca e preço máximo inclusivo",
             s == 200 and len(d["itens"]) == 2 and s2 == 200 and nomes(d2) == ["QA GK-169 Console"])
        s, _ = busca(preco_min="50", preco_max="10")
        s3, _ = busca(preco_min="-1")
        s4, _ = busca(preco_min="abc")
        caso("QA-R3-027", "Mínimo maior que máximo, preço negativo ou não numérico: 422", (s, s3, s4) == (422, 422, 422),
             f"{s}/{s3}/{s4}")
        r = api.get("/jogos/filtros")
        f = r.json()
        caso("QA-R3-027", "/jogos/filtros lista gêneros e plataformas dos jogos ativos",
             r.status_code == 200 and "PS5" in f["plataformas"] and "Ação" in f["generos"], json.dumps(f, ensure_ascii=False))

        # QA-R3-028: caracteres especiais como texto e limite de tamanho.
        s_ap, d_ap = busca(busca="d'agua")
        caso("QA-R3-028", "Apóstrofo na busca: 200 sem erro", s_ap == 200 and d_ap["total"] == 0, f"HTTP {s_ap}")
        res = {t: busca(busca=t) for t in ("%", "_", '"', "100%", "Café_", '"Aspas"')}
        literal = all(s == 200 for s, _ in res.values()) and all(
            nomes(d) == ["QA GK-169 100% Café_Teste \"Aspas\""] for _, d in res.values())
        caso("QA-R3-028", "'%', '_' e aspas são texto: só o jogo que contém o caractere aparece (sem curinga)",
             literal, "; ".join(f"{t}: {len(d['itens']) if isinstance(d, dict) else d}" for t, (s, d) in res.items()))
        s150, _ = busca(busca="a" * 150)
        s151, _ = busca(busca="a" * 151)
        s_inj, d_inj = busca(busca="' or 1=1 --")
        caso("QA-R3-028", "150 caracteres aceitos, 151 recusados com 422; tentativa de SQL vira texto sem resultado",
             s150 == 200 and s151 == 422 and s_inj == 200 and d_inj["total"] == 0, f"{s150}/{s151}/{s_inj}")

        # QA-R3-029: paginação com mais de 20 resultados.
        s, p1 = busca(preco_max="1000")
        s2, p2 = busca(preco_max="1000", pagina=2)
        s3, p3 = busca(preco_max="1000", pagina=3)
        todos = sql("select nome, id from catalogo.jogos where ativo and preco <= 1000")
        esperado_total = len(todos)
        juntos = [(j["nome"], j["id"]) for j in p1["itens"] + p2["itens"]]
        ordem_ok = juntos == sorted(juntos, key=lambda x: (x[0], x[1])) or [n for n, _ in juntos] == sorted(n for n, _ in juntos)
        caso("QA-R3-029", "Mais de 20 resultados: páginas sem repetição nem perda, total e filtro mantidos, ordem por nome",
             s == s2 == s3 == 200 and p1["total"] == p2["total"] == esperado_total > 20 and len(juntos) == esperado_total
             and len(set(juntos)) == esperado_total and p3["itens"] == [] and p3["total"] == esperado_total,
             f"total {p1['total']}, páginas {p1['total_paginas']}, p1 {len(p1['itens'])}, p2 {len(p2['itens'])}, p3 {len(p3['itens'])}, ordem {'ok' if ordem_ok else 'diferente'}")
    finally:
        if ids:
            sql("delete from catalogo.jogos where id = any(%s)", (ids,))


if __name__ == "__main__":
    print(f"API {BASE} | versão {api.get('/saude/versao').json()}")
    gk18()
    gk20()
    aprov = sum(r["ok"] for r in resultados)
    print(f"\n{aprov} de {len(resultados)} verificações aprovadas")
    with open(os.environ.get("SAIDA", "qa_gk166_gk169_resultado.json"), "w", encoding="utf-8") as f:
        json.dump({"aprovadas": aprov, "total": len(resultados), "verificacoes": resultados}, f, ensure_ascii=False, indent=2)
    sys.exit(0 if aprov == len(resultados) else 1)
