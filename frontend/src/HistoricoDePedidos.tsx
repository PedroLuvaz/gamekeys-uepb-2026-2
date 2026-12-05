import { useEffect, useState } from "react";
import { consultarHistorico, ErroDaApi, precoEmReais } from "./api";
import type { HistoricoConsultado, SessaoLocal } from "./api";
import { NOME_DO_STATUS } from "./statusPedidos";
import "./historico.css";

type Estado =
  | { tipo: "carregando" }
  | { tipo: "pronto"; dados: HistoricoConsultado }
  | { tipo: "erro"; mensagem: string };

const dataDoPedido = new Intl.DateTimeFormat("pt-BR", {
  day: "2-digit",
  month: "2-digit",
  year: "numeric",
  hour: "2-digit",
  minute: "2-digit",
});

export default function HistoricoDePedidos({
  sessao,
  pagina,
  aoExpirar,
  aoPaginar,
}: {
  sessao: SessaoLocal;
  pagina: number;
  aoExpirar: () => void;
  aoPaginar: (pagina: number) => void;
}) {
  const [estado, setEstado] = useState<Estado>({ tipo: "carregando" });
  const [tentativa, setTentativa] = useState(0);
  useEffect(() => {
    document.title = "Meus pedidos | GameKeys";
  }, []);
  useEffect(() => {
    const controle = new AbortController();
    setEstado({ tipo: "carregando" });
    consultarHistorico(sessao.token, pagina, controle.signal)
      .then((dados) => {
        if (!controle.signal.aborted) setEstado({ tipo: "pronto", dados });
      })
      .catch((erro) => {
        if (controle.signal.aborted) return;
        if (erro instanceof ErroDaApi && erro.status === 401) {
          aoExpirar();
          return;
        }
        setEstado({
          tipo: "erro",
          mensagem:
            erro instanceof Error
              ? erro.message
              : "Não foi possível carregar seus pedidos.",
        });
      });
    return () => controle.abort();
  }, [sessao.token, pagina, tentativa, aoExpirar]);

  return (
    <section
      className="carrinho-pagina"
      aria-labelledby="historico-titulo"
      aria-busy={estado.tipo === "carregando"}
    >
      <header className="carrinho-cabecalho">
        <div>
          <span className="sobretitulo pequeno">SUA JORNADA NO GAMEKEYS</span>
          <h1 id="historico-titulo">
            Meus pedidos<span className="ponto">.</span>
          </h1>
        </div>
        <a href="/" className="continuar-comprando">
          ← Voltar ao catálogo
        </a>
      </header>
      {estado.tipo === "carregando" ? (
        <div
          className="carrinho-carregando"
          role="status"
          data-cy="historico-carregando"
        >
          <span aria-hidden="true" /> Buscando seus pedidos…
        </div>
      ) : estado.tipo === "erro" ? (
        <div className="estado-tela" role="alert" data-cy="historico-erro">
          <h2>Não foi possível carregar seus pedidos</h2>
          <p>{estado.mensagem}</p>
          <button className="botao" onClick={() => setTentativa((t) => t + 1)}>
            Tentar novamente
          </button>
        </div>
      ) : estado.dados.itens.length === 0 ? (
        <div className="estado-tela" data-cy="historico-vazio">
          <h2>
            {estado.dados.total === 0
              ? "Sua primeira aventura começa aqui"
              : "Não há pedidos nesta página"}
          </h2>
          <p>
            {estado.dados.total === 0
              ? "Você ainda não fez pedidos. Explore o catálogo e encontre seu próximo jogo."
              : "Volte à primeira página para consultar seus pedidos."}
          </p>
          {estado.dados.total === 0 ? (
            <a className="botao" href="/">
              Explorar catálogo →
            </a>
          ) : (
            <button className="botao" onClick={() => aoPaginar(1)}>
              Voltar à primeira página
            </button>
          )}
        </div>
      ) : (
        <>
          <p className="historico-resumo">
            {estado.dados.total}{" "}
            {estado.dados.total === 1
              ? "pedido encontrado"
              : "pedidos encontrados"}{" "}
            · Do mais recente ao mais antigo
          </p>
          <ol
            className="historico-lista"
            aria-label="Seus pedidos"
            data-cy="historico-lista"
          >
            {estado.dados.itens.map((item) => (
              <li
                className="historico-pedido"
                key={item.pedido_id}
                data-cy="historico-pedido"
              >
                <div>
                  <h2>Pedido nº {item.pedido_id}</h2>
                  <time dateTime={item.criado_em}>
                    {dataDoPedido.format(new Date(item.criado_em))}
                  </time>
                </div>
                <span
                  className={`historico-status historico-status-${item.status}`}
                >
                  {NOME_DO_STATUS[item.status]}
                </span>
                <strong className="historico-valor">
                  {precoEmReais(item.valor_total)}
                </strong>
                <a
                  className="historico-detalhes"
                  href={`/pedidos/${item.pedido_id}`}
                  aria-label={`Ver detalhes do pedido ${item.pedido_id}`}
                >
                  Ver detalhes →
                </a>
              </li>
            ))}
          </ol>
          <nav
            className="historico-paginacao"
            aria-label="Paginação dos pedidos"
          >
            <button
              className="botao"
              disabled={pagina <= 1}
              onClick={() => aoPaginar(pagina - 1)}
            >
              ← Anterior
            </button>
            <span aria-live="polite">
              Página {pagina} de {estado.dados.total_paginas}
            </span>
            <button
              className="botao"
              disabled={pagina >= estado.dados.total_paginas}
              onClick={() => aoPaginar(pagina + 1)}
            >
              Próxima →
            </button>
          </nav>
        </>
      )}
    </section>
  );
}
