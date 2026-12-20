"""QA-R3-052: smoke da homologação na versão final da Sprint 5, executado pelo QA.

Base: o smoke QA-R3-033 da Sprint 4, com o mesmo cuidado no ambiente compartilhado.
- Cria 2 contas de cliente descartáveis (e-mail @example.com e senha aleatória por execução).
- Faz 1 pedido e cancela, devolvendo a chave ao estoque.
- Faz 1 compra paga do jogo mais barato.
- Com cliente, as rotas de administração da Sprint 5 só recebem leituras (GET).
- Com a conta de administrador de teste, roda o fluxo da GK-21 num jogo próprio do QA.
  Cadastra o jogo, edita o preço, confere no catálogo, cadastra 3 chaves sintéticas pelo
  lote (GK-22/GK-51) e confere a recusa de uma repetida. No fim, desativa o jogo de teste.
  O jogo fica inativo, com nome "QA Smoke S5 ...". Nenhum outro jogo é alterado.

Pré-condições, conferidas só com leituras antes de criar qualquer dado de teste:
- COMMIT_ESPERADO, ADMIN_EMAIL e ADMIN_SENHA definidas;
- a API publicada no commit esperado (SHA completo ou prefixo de 7 ou mais caracteres);
- o banco respondendo;
- as rotas de administração e de lote publicadas e protegidas (401 sem token; a homologação não
  expõe /openapi.json, então cada rota é sondada sem token, o que não grava nada);
- o login do administrador funcionando, com acesso à área administrativa.
Se alguma falhar, o roteiro para com código 2 e diz o motivo, sem criar nada.

Credenciais e tokens nunca são impressos nem gravados no resultado.

Uso:
    COMMIT_ESPERADO=<sha> ADMIN_EMAIL=<e-mail> ADMIN_SENHA=<senha> python qa_r3_052_smoke.py
Variáveis opcionais: API (padrão: homologação) e SAIDA (arquivo JSON do resultado).
Códigos de saída: 0 tudo aprovado; 1 alguma verificação falhou; 2 pré-condição não atendida.
"""

import json
import os
import re
import secrets
import sys
import uuid

import httpx

API = os.environ.get("API", "https://gamekeys-api.vercel.app").rstrip("/")
SAIDA = os.environ.get("SAIDA", "qa_r3_052_resultado.json")
OBRIGATORIAS = ("COMMIT_ESPERADO", "ADMIN_EMAIL", "ADMIN_SENHA")
NEGADO = "Esta área é exclusiva de administradores."
ROTA_DO_LOTE = "/administracao/jogos/{jogo_id}/chaves/lote"
# A homologação roda em modo produção, sem /openapi.json. Por isso cada rota é sondada sem
# token: 401 mostra que ela existe e está protegida; 404 ou 405 mostram que não foi publicada.
# Sem token, a API recusa antes de ler o corpo, então nada é gravado.
ROTAS_EXIGIDAS = (
    ("GET", "/administracao"),
    ("GET", "/administracao/jogos"),
    ("GET", "/administracao/categorias"),
    ("POST", "/administracao/jogos"),
    ("PUT", "/administracao/jogos/1"),
    ("DELETE", "/administracao/jogos/1"),
    ("POST", ROTA_DO_LOTE.format(jogo_id=1)),
)
res = []
resumo = {"api": API, "commit_publicado": None, "precondicoes": [], "verificacoes": res}


def ok(nome, cond, det=""):
    res.append({"verificacao": nome, "ok": bool(cond), "detalhe": det})
    print(
        f"{'APROVADO' if cond else 'FALHOU  '} | {nome}" + (f" | {det}" if det else "")
    )
    return bool(cond)


def gravar_resultado():
    n = sum(x["ok"] for x in res)
    resumo.update({"aprovadas": n, "total": len(res)})
    with open(SAIDA, "w", encoding="utf-8") as f:
        json.dump(resumo, f, ensure_ascii=False, indent=2)
    return n


def parar_por_precondicao(motivos):
    resumo["precondicoes"] = motivos
    for motivo in motivos:
        print(f"PRÉ-CONDIÇÃO NÃO ATENDIDA | {motivo}")
    print("Smoke interrompido antes de criar dados de teste. Nada foi gravado.")
    gravar_resultado()
    sys.exit(2)


def ler_ambiente():
    faltando = [nome for nome in OBRIGATORIAS if not os.environ.get(nome, "").strip()]
    if faltando:
        parar_por_precondicao([f"Defina as variáveis: {', '.join(faltando)}."])
    commit = os.environ["COMMIT_ESPERADO"].strip().lower()
    if not re.fullmatch(r"[0-9a-f]{7,40}", commit):
        parar_por_precondicao(
            ["COMMIT_ESPERADO deve ser um SHA hexadecimal de 7 a 40 caracteres."]
        )
    return commit, os.environ["ADMIN_EMAIL"].strip(), os.environ["ADMIN_SENHA"]


c = httpx.Client(base_url=API, timeout=30)


def entrar(email, senha):
    """Devolve o cabeçalho de autorização, ou None se o login falhar. Nunca imprime o token."""
    r = c.post("/auth/login", json={"email": email, "senha": senha})
    if r.status_code != 200:
        return None
    return {"Authorization": f"Bearer {r.json()['access_token']}"}


def conta(rotulo):
    email = f"qa-smoke-s5-{rotulo}-{uuid.uuid4().hex[:8]}@example.com"
    senha = secrets.token_urlsafe(18)
    r = c.post(
        "/clientes",
        json={
            "nome": f"QA Smoke {rotulo}",
            "email": email,
            "senha": senha,
            "data_nascimento": "1995-05-05",
        },
    )
    if r.status_code not in (200, 201):
        raise RuntimeError(
            f"cadastro de cliente descartável recusado ({r.status_code})"
        )
    cabecalho = entrar(email, senha)
    if cabecalho is None:
        raise RuntimeError("login do cliente descartável recusado")
    return cabecalho


def reservar(h, jogo):
    item = c.post("/carrinho/itens", headers=h, json={"jogo_id": jogo, "quantidade": 1})
    if item.status_code != 200:
        raise RuntimeError(f"carrinho recusou o jogo {jogo} ({item.status_code})")
    r = c.post(
        "/pedidos/reservas", headers=h, json={"chave_idempotencia": str(uuid.uuid4())}
    )
    if r.status_code not in (200, 201):
        raise RuntimeError(f"reserva recusada ({r.status_code})")
    return r.json()["pedido_id"]


def disponivel(jogo):
    return c.get(f"/jogos/{jogo}").json()["disponibilidade"]


def precondicoes(commit, admin_email, admin_senha):
    """Só leituras e login: nada é gravado aqui."""
    motivos = []
    publicado = c.get("/saude/versao").json().get("commit", "")
    resumo["commit_publicado"] = publicado
    if not ok(
        "Versão publicada é a esperada (/saude/versao)",
        re.fullmatch(r"[0-9a-f]{40}", publicado or "") and publicado.startswith(commit),
        f"publicado {publicado}",
    ):
        motivos.append(f"A API está em '{publicado}', não no commit esperado {commit}.")
    banco = c.get("/saude/banco")
    if not ok(
        "Banco responde (/saude/banco)",
        banco.status_code == 200 and banco.json().get("status") == "ok",
        banco.json().get("banco", "")
        if banco.status_code == 200
        else str(banco.status_code),
    ):
        motivos.append("O banco não respondeu em /saude/banco.")
    faltam = []
    for metodo, rota in ROTAS_EXIGIDAS:
        status = c.request(metodo, rota).status_code
        if status != 401:
            faltam.append(f"{metodo} {rota} ({status})")
    if not ok(
        "Rotas de administração e de lote publicadas",
        not faltam,
        f"sem 401: {faltam}" if faltam else "todas respondem 401 sem token",
    ):
        motivos.append(f"Rotas não publicadas ou sem proteção: {', '.join(faltam)}.")
    adm = entrar(admin_email, admin_senha)
    perfil = c.get("/administracao", headers=adm) if adm else None
    if not ok(
        "Login do administrador de teste com acesso à área administrativa",
        perfil is not None and perfil.status_code == 200,
        "ok" if perfil is not None and perfil.status_code == 200 else "recusado",
    ):
        motivos.append("ADMIN_EMAIL e ADMIN_SENHA não abriram a área administrativa.")
    if motivos:
        parar_por_precondicao(motivos)
    return adm


def smoke(adm):
    # Catálogo (regressão da Sprint 4).
    cat = c.get("/jogos").json()
    ok(
        "Catálogo lista jogos com paginação",
        cat["total"] > 0 and cat["itens"],
        f"total {cat['total']}",
    )
    bus = c.get("/jogos", params={"busca": "LAMINA"}).json()
    nomes = [j["nome"] for j in bus["itens"]]
    ok(
        "Busca sem acento e maiúsculas (GK-20)",
        nomes == ["Lâmina do Sertão"],
        str(nomes),
    )
    ok(
        "Busca sem resultado: lista vazia sem erro",
        c.get("/jogos", params={"busca": "zzz-nao-existe"}).json()["total"] == 0,
    )

    # Contas de cliente e permissões.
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

    # Compra, cancelamento e isolamento (regressão da Sprint 4).
    baratos = c.get("/jogos", params={"preco_max": "30"}).json()["itens"]
    jogos = sorted(baratos, key=lambda j: float(j["preco"]))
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

    # Administração da Sprint 5 (GK-21, GK-22 e GK-51).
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
            jogo_id is not None and c.get(f"/jogos/{jogo_id}").status_code == 200,
            f"jogo {jogo_id}",
        )
        if jogo_id is None:
            return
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
        rota = ROTA_DO_LOTE.format(jogo_id=jogo_id)
        codigos = [f"QA-SMOKE-S5-{marca}-{i}" for i in range(1, 4)]
        lote = c.post(rota, headers=adm, json={"codigos": "\n".join(codigos)})
        ok(
            "Lote de 3 chaves sintéticas entra inteiro (GK-22/GK-51)",
            lote.status_code == 201 and lote.json()["cadastradas"] == 3,
            str(lote.json()),
        )
        rep = c.post(
            rota, headers=adm, json={"codigos": f"QA-SMOKE-S5-{marca}-9\n{codigos[0]}"}
        )
        ok(
            "Lote com chave repetida é recusado inteiro (409, linha 2)",
            rep.status_code == 409 and rep.json()["problemas"][0]["linha"] == 2,
            rep.json().get("detail", ""),
        )
    finally:
        if jogo_id is not None:
            fim = c.delete(f"/administracao/jogos/{jogo_id}", headers=adm)
            ok(
                "Jogo de teste desativado e fora do catálogo (GK-21, cenário 2)",
                fim.status_code == 204
                and c.get(f"/jogos/{jogo_id}").status_code == 404,
            )


def main():
    commit, admin_email, admin_senha = ler_ambiente()
    adm = precondicoes(commit, admin_email, admin_senha)
    try:
        smoke(adm)
    except (httpx.HTTPError, RuntimeError, KeyError, StopIteration) as erro:
        ok("Smoke executado até o fim", False, f"{type(erro).__name__}: {erro}")
    n = gravar_resultado()
    print(f"\n{n} de {len(res)} verificações aprovadas")
    sys.exit(0 if n == len(res) else 1)


if __name__ == "__main__":
    main()
