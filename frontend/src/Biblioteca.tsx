import { useEffect, useState } from "react";
import ArteJogo from "./ArteJogo";
import { consultarBiblioteca, ErroDaApi } from "./api";
import type { BibliotecaConsultada, SessaoLocal } from "./api";
import "./biblioteca.css";

type Estado =
  | { tipo: "carregando" }
  | { tipo: "pronto"; dados: BibliotecaConsultada }
  | { tipo: "negado"; mensagem: string }
  | { tipo: "erro"; mensagem: string };

type Copia = { codigo: string; resultado: "copiada" | "falhou" } | null;

const dataDaEntrega = new Intl.DateTimeFormat("pt-BR", {
  day: "2-digit",
  month: "2-digit",
  year: "numeric",
});

// A API de área de transferência exige contexto seguro; o recurso antigo cobre o restante.
async function copiarTexto(texto: string) {
  if (navigator.clipboard?.writeText) {
    try {
      await navigator.clipboard.writeText(texto);
      return true;
    } catch {
      // Segue para o método alternativo.
    }
  }
  const campo = document.createElement("textarea");
  campo.value = texto;
  campo.setAttribute("readonly", "");
  campo.style.position = "fixed";
  campo.style.opacity = "0";
  document.body.appendChild(campo);
  campo.select();
  try {
    return document.execCommand("copy");
  } catch {
    return false;
  } finally {
    campo.remove();
  }
}

export default function Biblioteca({
  sessao,
  aoExpirar,
}: {
  sessao: SessaoLocal;
  aoExpirar: () => void;
}) {
  const [estado, setEstado] = useState<Estado>({ tipo: "carregando" });
  const [tentativa, setTentativa] = useState(0);
  const [copia, setCopia] = useState<Copia>(null);
  useEffect(() => {
    document.title = "Minha biblioteca | GameKeys";
  }, []);
  useEffect(() => {
    const controle = new AbortController();
    setEstado({ tipo: "carregando" });
    consultarBiblioteca(sessao.token, controle.signal)
      .then((dados) => {
        if (!controle.signal.aborted) setEstado({ tipo: "pronto", dados });
      })
      .catch((erro) => {
        if (controle.signal.aborted) return;
        if (erro instanceof ErroDaApi && erro.status === 401) {
          aoExpirar();
          return;
        }
        if (erro instanceof ErroDaApi && erro.status === 403) {
          setEstado({ tipo: "negado", mensagem: erro.message });
          return;
        }
        setEstado({
          tipo: "erro",
          mensagem:
            erro instanceof Error
              ? erro.message
              : "Não foi possível carregar sua biblioteca.",
        });
      });
    return () => controle.abort();
  }, [sessao.token, tentativa, aoExpirar]);
  useEffect(() => {
    if (!copia) return;
    const temporizador = window.setTimeout(() => setCopia(null), 4000);
    return () => clearTimeout(temporizador);
  }, [copia]);

  async function copiar(codigo: string) {
    const copiou = await copiarTexto(codigo);
    setCopia({ codigo, resultado: copiou ? "copiada" : "falhou" });
  }

  return (
    <section
      className="carrinho-pagina"
      aria-labelledby="biblioteca-titulo"
      aria-busy={estado.tipo === "carregando"}
    >
      <header className="carrinho-cabecalho">
        <div>
          <span className="sobretitulo pequeno">SEUS JOGOS NO GAMEKEYS</span>
          <h1 id="biblioteca-titulo">
            Minha biblioteca<span className="ponto">.</span>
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
          data-cy="biblioteca-carregando"
        >
          <span aria-hidden="true" /> Buscando suas chaves…
        </div>
      ) : estado.tipo === "negado" ? (
        <div className="estado-tela" role="alert" data-cy="biblioteca-negada">
          <h2>Biblioteca indisponível para este perfil</h2>
          <p>{estado.mensagem}</p>
          <a className="botao" href="/">
            Ir para o catálogo →
          </a>
        </div>
      ) : estado.tipo === "erro" ? (
        <div className="estado-tela" role="alert" data-cy="biblioteca-erro">
          <h2>Não foi possível carregar sua biblioteca</h2>
          <p>{estado.mensagem}</p>
          <button className="botao" onClick={() => setTentativa((t) => t + 1)}>
            Tentar novamente
          </button>
        </div>
      ) : estado.dados.jogos.length === 0 ? (
        <div className="estado-tela" data-cy="biblioteca-vazia">
          <h2>Sua biblioteca ainda está vazia</h2>
          <p>
            As chaves dos jogos que você comprar aparecem aqui depois do
            pagamento. Que tal escolher o primeiro?
          </p>
          <a className="botao" href="/" data-cy="biblioteca-convite">
            Explorar catálogo →
          </a>
        </div>
      ) : (
        <>
          <p className="biblioteca-resumo">
            {estado.dados.total_chaves}{" "}
            {estado.dados.total_chaves === 1 ? "chave" : "chaves"} em{" "}
            {estado.dados.jogos.length}{" "}
            {estado.dados.jogos.length === 1 ? "jogo" : "jogos"}
          </p>
          <p className="visualmente-oculto" aria-live="polite">
            {copia?.resultado === "copiada"
              ? "Código copiado para a área de transferência."
              : copia?.resultado === "falhou"
                ? "Não foi possível copiar. Selecione o código e copie manualmente."
                : ""}
          </p>
          <ul
            className="biblioteca-jogos"
            aria-label="Jogos da sua biblioteca"
            data-cy="biblioteca-lista"
          >
            {estado.dados.jogos.map((jogo) => (
              <li
                key={jogo.jogo_id}
                className="biblioteca-jogo"
                data-cy="biblioteca-jogo"
              >
                <ArteJogo jogo={jogo} />
                <div className="biblioteca-jogo-conteudo">
                  <h2>{jogo.nome}</h2>
                  <ul
                    className="biblioteca-chaves"
                    aria-label={`Chaves de ${jogo.nome}`}
                  >
                    {jogo.chaves.map((chave) => {
                      const resultado =
                        copia?.codigo === chave.codigo ? copia.resultado : null;
                      return (
                        <li key={chave.codigo} data-cy="biblioteca-chave">
                          <code data-cy="biblioteca-codigo">
                            {chave.codigo}
                          </code>
                          <span className="biblioteca-origem">
                            <a href={`/pedidos/${chave.pedido_id}`}>
                              Pedido nº {chave.pedido_id}
                            </a>{" "}
                            · Entregue em{" "}
                            <time dateTime={chave.entregue_em}>
                              {dataDaEntrega.format(
                                new Date(chave.entregue_em),
                              )}
                            </time>
                          </span>
                          <button
                            type="button"
                            className="botao botao-secundario biblioteca-copiar"
                            onClick={() => copiar(chave.codigo)}
                            aria-label={`Copiar a chave de ${jogo.nome}`}
                            data-cy="biblioteca-copiar"
                          >
                            {resultado === "copiada" ? "Copiada ✓" : "Copiar"}
                          </button>
                          {resultado === "falhou" && (
                            <span
                              className="biblioteca-falha"
                              data-cy="biblioteca-copia-falhou"
                            >
                              Não foi possível copiar. Selecione o código e
                              copie manualmente.
                            </span>
                          )}
                        </li>
                      );
                    })}
                  </ul>
                </div>
              </li>
            ))}
          </ul>
        </>
      )}
    </section>
  );
}
