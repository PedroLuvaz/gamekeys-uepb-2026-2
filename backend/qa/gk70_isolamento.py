"""GK-162/GK-70: protocolo real entre dois clientes, somente em banco local isolado.

Por padrão exige biblioteca integrada. --escopo pedidos mede a parte disponível
antes dessa integração, sem declarar atendimento integral do driver.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import secrets
from dataclasses import dataclass
from datetime import UTC, datetime
from uuid import uuid4

from fastapi.testclient import TestClient
from psycopg import Connection

from qa.gk110_concorrencia import validar_url_local


@dataclass(frozen=True)
class ClienteDoProtocolo:
    usuario_id: int
    headers: dict[str, str]
    pedido_id: int
    chave_id: int
    codigo: str


def verificar_casos(
    api: TestClient, clientes: list[ClienteDoProtocolo], *, biblioteca: bool
) -> dict:
    """Só registra resultados; tokens, IDs pessoais e códigos não entram no relatório."""
    if len(clientes) != 2 or clientes[0].codigo == clientes[1].codigo:
        raise ValueError("O protocolo exige dois clientes com chaves distintas")
    if biblioteca and "get" not in api.app.openapi().get("paths", {}).get("/biblioteca", {}):
        raise ValueError("A biblioteca precisa estar integrada para o escopo completo")
    casos = []
    cruzadas = recusadas = vazamentos = 0

    def registrar(nome, resposta, esperado, *, coerente=True, proibido="", cruzada=False):
        nonlocal cruzadas, recusadas, vazamentos
        vazou = bool(proibido and proibido in resposta.text)
        vazamentos += int(vazou)
        if cruzada:
            cruzadas += 1
            recusadas += int(resposta.status_code == 404)
        casos.append(
            {
                "caso": nome,
                "http_esperado": esperado,
                "http_obtido": resposta.status_code,
                "sem_dados_alheios": not vazou,
                "aprovado": resposta.status_code == esperado and coerente and not vazou,
            }
        )

    for indice, atual in enumerate(clientes):
        outro = clientes[1 - indice]
        nome = "A" if indice == 0 else "B"
        inexistente = api.get("/pedidos/9223372036854775807", headers=atual.headers)
        registrar(
            f"{nome}: pedido inexistente",
            inexistente,
            404,
            coerente=inexistente.json() == {"detail": "Pedido não encontrado."},
        )
        proprio = api.get(f"/pedidos/{atual.pedido_id}", headers=atual.headers)
        registrar(
            f"{nome}: pedido próprio entregue",
            proprio,
            200,
            coerente=atual.codigo in proprio.text and proprio.json().get("status") == "entregue",
            proibido=outro.codigo,
        )
        for metodo, sufixo in (("GET", ""), ("POST", "/pagamento"), ("POST", "/cancelamento")):
            caminho = f"/pedidos/{outro.pedido_id}" + sufixo
            r = api.request(
                metodo,
                caminho,
                headers=atual.headers,
                **({"json": {"metodo": "pix"}} if sufixo == "/pagamento" else {}),
            )
            registrar(
                f"{nome}: {metodo} pedido alheio{sufixo}",
                r,
                404,
                coerente=r.json() == inexistente.json(),
                proibido=outro.codigo,
                cruzada=True,
            )
        for sufixo in ("", f"?usuario_id={outro.usuario_id}&cliente_id={outro.usuario_id}"):
            r = api.get("/pedidos" + sufixo, headers=atual.headers)
            itens = r.json().get("itens", [])
            registrar(
                f"{nome}: histórico" + (" com identidade na query" if sufixo else ""),
                r,
                200,
                coerente=r.json().get("total") == 1
                and [p.get("pedido_id") for p in itens] == [atual.pedido_id]
                and atual.codigo not in r.text,
                proibido=outro.codigo,
            )
        if biblioteca:
            for sufixo in (
                "",
                f"?usuario_id={outro.usuario_id}&pedido_id={outro.pedido_id}&chave_id={outro.chave_id}",
            ):
                r = api.get("/biblioteca" + sufixo, headers=atual.headers)
                registrar(
                    f"{nome}: biblioteca" + (" com IDs na query" if sufixo else ""),
                    r,
                    200,
                    coerente=r.json().get("total_chaves") == 1 and atual.codigo in r.text,
                    proibido=outro.codigo,
                )
            # A biblioteca não aceita IDs na rota. Estes são controles de rota ausente,
            # fora do denominador de titularidade: um 404 sozinho não prova isolamento.
            r = api.get(f"/biblioteca/chaves/{outro.chave_id}", headers=atual.headers)
            registrar(f"{nome}: caminho de chave não suportado", r, 404, proibido=outro.codigo)
    for caminho in ("/pedidos", "/biblioteca") if biblioteca else ("/pedidos",):
        r = api.get(caminho)
        registrar(f"Visitante: {caminho}", r, 401)
    falhas = sum(not c["aprovado"] for c in casos)
    return {
        "driver": "DA-SEG-I2-01",
        "subtarefa": "GK-162",
        "escopo": "completo" if biblioteca else "pedidos",
        "executado_em_utc": datetime.now(UTC).isoformat(),
        "banco": "gamekeys_teste local",
        "tentativas_cruzadas": cruzadas,
        "recusas_404": recusadas,
        "percentual_recusas": 100 * recusadas / cruzadas,
        "vazamentos": vazamentos,
        "casos": casos,
        "falhas": falhas,
        "biblioteca_verificada": biblioteca,
        "atendeu_integral": biblioteca
        and falhas == 0
        and recusadas == cruzadas
        and vazamentos == 0,
    }


def executar(url: str, *, biblioteca: bool) -> dict:
    url = validar_url_local(url)
    # Validação antecede importação da aplicação e qualquer conexão. Não lê .env
    # para esta execução; apenas dados locais fictícios, sem credencial de produção.
    os.environ["PYTHON_DOTENV_DISABLED"] = "1"
    os.environ["DATABASE_URL"] = url
    os.environ["JWT_SECRET"] = secrets.token_urlsafe(48)
    from app.db import fechar_pool, obter_pool
    from app.main import criar_app
    from app.servicos.autenticacao import UsuarioPersistido, criar_token
    from qa.gk129_reserva_concorrente import limpar_rodada, preparar_rodada

    app = criar_app()
    if biblioteca and "get" not in app.openapi().get("paths", {}).get("/biblioteca", {}):
        raise ValueError(
            "Integre a GK-17 antes do protocolo completo; "
            "use --escopo pedidos para a parte disponível"
        )
    fechar_pool()
    try:
        pool = obter_pool()
        with pool.connection() as c:
            rodada = preparar_rodada(c, 2)
        try:
            with pool.connection() as c:
                c.execute(
                    "insert into catalogo.chaves (jogo_id, codigo, cadastrada_por)"
                    " values (%s,%s,%s)",
                    (
                        rodada.jogo_id,
                        "GK-TESTE-SEM-VALOR-" + secrets.token_hex(16),
                        rodada.administrador_id,
                    ),
                )
            with TestClient(app) as api:
                clientes = []
                for dados in rodada.clientes:
                    token, _ = criar_token(
                        UsuarioPersistido(**dados, senha_hash="não-utilizado", ativo=True)
                    )
                    headers = {"Authorization": f"Bearer {token}"}
                    r = api.post(
                        "/pedidos/reservas",
                        headers=headers,
                        json={"chave_idempotencia": str(uuid4())},
                    )
                    if r.status_code != 200:
                        raise RuntimeError("Preparação da reserva local falhou")
                    pedido_id = r.json()["pedido_id"]
                    r = api.post(
                        f"/pedidos/{pedido_id}/pagamento", headers=headers, json={"metodo": "pix"}
                    )
                    if r.status_code != 200 or len(r.json().get("chaves", [])) != 1:
                        raise RuntimeError("Preparação do pagamento local falhou")
                    with pool.connection() as c:
                        chave_id = c.execute(
                            "select chave_id from vendas.itens_pedido where pedido_id=%s",
                            (pedido_id,),
                        ).fetchone()[0]
                    clientes.append(
                        ClienteDoProtocolo(
                            dados["id"],
                            headers,
                            pedido_id,
                            chave_id,
                            r.json()["chaves"][0]["codigo"],
                        )
                    )
                resultado = verificar_casos(api, clientes, biblioteca=biblioteca)
        finally:
            with Connection.connect(url) as c:
                c.execute(
                    "delete from vendas.pagamentos where pedido_id in"
                    " (select id from vendas.pedidos where usuario_id=any(%s))",
                    ([u["id"] for u in rodada.clientes],),
                )
                limpar_rodada(c, rodada)
        resultado["dados_ficticios_removidos"] = True
        return resultado
    finally:
        fechar_pool()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--escopo", choices=["completo", "pedidos"], default="completo")
    parser.add_argument("--commit", required=True, help="SHA completo da versão executada")
    args = parser.parse_args()
    if not re.fullmatch("[0-9a-f]{40}", args.commit):
        parser.error("informe um SHA completo de 40 caracteres")
    try:
        resultado = executar(
            os.getenv("TEST_DATABASE_URL", ""), biblioteca=args.escopo == "completo"
        )
    except Exception as erro:
        # Não serializa traceback ou mensagem de driver de banco.
        print(
            json.dumps(
                {
                    "erro": type(erro).__name__,
                    "resultado": "protocolo não concluído",
                    "orientacao": "Confira banco local, migrações e rotas exigidas pelo escopo.",
                },
                ensure_ascii=False,
            )
        )
        return 2
    resultado["commit"] = args.commit
    print(json.dumps(resultado, ensure_ascii=False, indent=2))
    return 1 if resultado["falhas"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
