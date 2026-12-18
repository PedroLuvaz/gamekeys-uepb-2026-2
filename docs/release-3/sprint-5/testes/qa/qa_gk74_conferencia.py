"""Conferência independente do driver GK-74 (GK-208): casos A a E do protocolo do lote atômico.

Uso, sempre em ambiente isolado (nunca na homologação nem em produção):

    python qa_gk74_conferencia.py --api http://127.0.0.1:8000 \
        --db postgresql://usuario:senha@127.0.0.1:5432/banco_de_teste --saida resultado.json

O roteiro mede por HTTP, do pedido à resposta, e confere no banco as contagens antes e depois.
Para isso, ele:
- cria uma conta de teste e a promove a administrador no banco;
- cria um jogo de teste isolado e usa só códigos sintéticos com prefixo único;
- apaga tudo o que criou no fim.
O caso D cria um gatilho temporário que falha no meio da gravação e o remove em seguida.
Nenhum código de chave é gravado no resultado.
"""

import argparse
import json
import subprocess
import sys
import time
import urllib.error
import urllib.request
from datetime import UTC, datetime
from uuid import uuid4

import psycopg

META_SEGUNDOS = 5.0
TAMANHO = 500


def http(api, metodo, caminho, corpo=None, token=None):
    dados = json.dumps(corpo).encode() if corpo is not None else None
    pedido = urllib.request.Request(api + caminho, data=dados, method=metodo)
    pedido.add_header("Content-Type", "application/json")
    if token:
        pedido.add_header("Authorization", "Bearer " + token)
    inicio = time.perf_counter()
    try:
        with urllib.request.urlopen(pedido, timeout=60) as resposta:
            status, texto = resposta.status, resposta.read().decode()
    except urllib.error.HTTPError as erro:
        status, texto = erro.code, erro.read().decode()
    duracao = time.perf_counter() - inicio
    try:
        return status, json.loads(texto), duracao
    except json.JSONDecodeError:
        return status, {"texto": texto[:300]}, duracao


def main():
    args = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    args.add_argument("--api", required=True)
    args.add_argument("--db", required=True)
    args.add_argument("--saida", required=True)
    opcoes = args.parse_args()
    api = opcoes.api.rstrip("/")
    marca = "GK74-QA-" + uuid4().hex[:10].upper()
    resultado = {
        "roteiro": "qa_gk74_conferencia.py (GK-208)",
        "data_utc": datetime.now(UTC).isoformat(timespec="seconds"),
        "api": api,
        "versao_api": http(api, "GET", "/saude/versao")[1],
        "commit_local": subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"],
            check=False,
            capture_output=True,
            text=True,
        ).stdout.strip(),
        "metodo_de_tempo": "time.perf_counter em volta da chamada HTTP (ponta a ponta no cliente)",
        "casos": {},
    }

    with psycopg.connect(opcoes.db, autocommit=True) as banco:

        def um(consulta, *parametros):
            return banco.execute(consulta, parametros).fetchone()[0]

        resultado["migracoes"] = [
            linha[0]
            for linha in banco.execute(
                "select nome from public.migracoes_aplicadas order by nome"
            )
        ]

        # Conta administradora de teste.
        email = marca.lower() + "@example.com"
        senha = "Senha-QA-" + uuid4().hex[:8]
        status, _, _ = http(
            api,
            "POST",
            "/clientes",
            {
                "nome": "QA GK-74",
                "email": email,
                "data_nascimento": "1990-01-01",
                "senha": senha,
            },
        )
        assert status == 201, ("cadastro", status)
        usuario_id = um("select id from core.usuarios where email = %s", email)
        banco.execute(
            "update core.usuarios set perfil = 'administrador' where id = %s",
            (usuario_id,),
        )
        status, sessao, _ = http(
            api, "POST", "/auth/login", {"email": email, "senha": senha}
        )
        assert status == 200, ("login", status)
        token = sessao["access_token"]

        # Jogo de teste isolado.
        categoria = um("select id from catalogo.categorias order by id limit 1")
        jogo_id = um(
            "insert into catalogo.jogos (categoria_id, slug, nome, descricao, preco, plataforma,"
            " classificacao) values (%s, %s, %s, 'Jogo de teste do QA', 1, 'PC', 'L') returning id",
            categoria,
            marca.lower(),
            "QA " + marca,
        )

        def chaves_do_jogo():
            return um(
                "select count(*) from catalogo.chaves where jogo_id = %s", jogo_id
            )

        def estoque():
            return um(
                "select chaves_disponiveis from catalogo.jogos where id = %s", jogo_id
            )

        def outros_jogos():
            return um(
                "select coalesce(sum(chaves_disponiveis), 0) from catalogo.jogos where id <> %s",
                jogo_id,
            )

        def codigos(rotulo, quantidade=TAMANHO):
            return [f"{marca}-{rotulo}-{i:04d}" for i in range(1, quantidade + 1)]

        def enviar(caso, linhas, esperado):
            antes = (chaves_do_jogo(), estoque(), outros_jogos())
            status, corpo, duracao = http(
                api,
                "POST",
                f"/administracao/jogos/{jogo_id}/chaves/lote",
                {"codigos": "\n".join(linhas)},
                token,
            )
            depois = (chaves_do_jogo(), estoque(), outros_jogos())
            registro = {
                "linhas_enviadas": len(linhas),
                "status_http": status,
                "status_esperado": esperado,
                "duracao_s": round(duracao, 3),
                "chaves_do_jogo_antes_depois": [antes[0], depois[0]],
                "estoque_antes_depois": [antes[1], depois[1]],
                "inseridas": depois[0] - antes[0],
                "outros_jogos_inalterados": antes[2] == depois[2],
                "problemas": corpo.get("problemas")
                if isinstance(corpo, dict)
                else None,
                "mensagem": corpo.get("detail") if isinstance(corpo, dict) else None,
            }
            resultado["casos"][caso] = registro
            return registro

        try:
            # A: controle válido, 500 chaves inéditas.
            a = enviar("A_controle_valido", codigos("A"), 201)
            a["aprovado"] = (
                a["status_http"] == 201
                and a["inseridas"] == TAMANHO
                and a["estoque_antes_depois"][1] - a["estoque_antes_depois"][0]
                == TAMANHO
                and a["duracao_s"] <= META_SEGUNDOS
            )

            # B: 500 linhas com uma chave já cadastrada na linha 250.
            existente = codigos("A", 1)[0]
            linhas = codigos("B")
            linhas[249] = existente
            b = enviar("B_chave_existente_linha_250", linhas, 409)
            b["aprovado"] = (
                b["status_http"] == 409
                and b["inseridas"] == 0
                and b["estoque_antes_depois"][0] == b["estoque_antes_depois"][1]
                and any(p.get("linha") == 250 for p in (b["problemas"] or []))
                and b["duracao_s"] <= META_SEGUNDOS
            )

            # C: duplicidade interna (linha 400 repete a 100).
            linhas = codigos("C")
            linhas[399] = linhas[99]
            c = enviar("C_duplicidade_interna_linha_400", linhas, 409)
            c["aprovado"] = (
                c["status_http"] == 409
                and c["inseridas"] == 0
                and c["estoque_antes_depois"][0] == c["estoque_antes_depois"][1]
                and any(p.get("linha") == 400 for p in (c["problemas"] or []))
            )

            # D: falha no meio da gravação (gatilho temporário na linha 300).
            linhas = codigos("D")
            alvo = linhas[299]
            funcao = "qa_gk74_falha_" + uuid4().hex[:8]
            banco.execute(
                f"create function public.{funcao}() returns trigger language plpgsql as $$"
                f" begin if new.codigo = '{alvo}' then raise exception 'falha injetada QA GK-74';"
                f" end if; return new; end $$"
            )
            banco.execute(
                f"create trigger {funcao} before insert on catalogo.chaves"
                f" for each row execute function public.{funcao}()"
            )
            try:
                d = enviar("D_falha_antes_do_commit_linha_300", linhas, 503)
            finally:
                banco.execute(f"drop trigger if exists {funcao} on catalogo.chaves")
                banco.execute(f"drop function if exists public.{funcao}()")
            d["aprovado"] = (
                d["status_http"] == 503
                and d["inseridas"] == 0
                and d["estoque_antes_depois"][0] == d["estoque_antes_depois"][1]
            )
            # Depois da falha, o mesmo lote entra inteiro.
            d2 = enviar("D2_reenvio_sem_falha", linhas, 201)
            d2["aprovado"] = d2["status_http"] == 201 and d2["inseridas"] == TAMANHO

            # E: repetir os inválidos e conferir isolamento.
            e1 = enviar("E1_repete_B", resultado_linhas_b(codigos, existente), 409)
            e2 = enviar("E2_repete_C", resultado_linhas_c(codigos), 409)
            for e in (e1, e2):
                e["aprovado"] = (
                    e["status_http"] == 409
                    and e["inseridas"] == 0
                    and e["outros_jogos_inalterados"]
                )
        finally:
            banco.execute("delete from catalogo.chaves where jogo_id = %s", (jogo_id,))
            banco.execute("delete from catalogo.jogos where id = %s", (jogo_id,))
            banco.execute("delete from core.usuarios where id = %s", (usuario_id,))

    resultado["todos_aprovados"] = all(
        c.get("aprovado") for c in resultado["casos"].values()
    )
    with open(opcoes.saida, "w", encoding="utf-8") as arquivo:
        json.dump(resultado, arquivo, ensure_ascii=False, indent=2)
    for nome, caso in resultado["casos"].items():
        print(
            f"{nome}: HTTP {caso['status_http']} em {caso['duracao_s']} s,"
            f" inseridas {caso['inseridas']}, aprovado={caso.get('aprovado')}"
        )
    print("todos_aprovados =", resultado["todos_aprovados"])
    return 0 if resultado["todos_aprovados"] else 1


def resultado_linhas_b(codigos, existente):
    linhas = codigos("E1")
    linhas[249] = existente
    return linhas


def resultado_linhas_c(codigos):
    linhas = codigos("E2")
    linhas[399] = linhas[99]
    return linhas


if __name__ == "__main__":
    sys.exit(main())
