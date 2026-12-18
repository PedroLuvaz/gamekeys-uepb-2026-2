import { useEffect, useState } from "react";
import CadastroDeChaves from "./CadastroDeChaves";
import { consultarAdministracao, ErroDaApi } from "./api";
import type { ClienteCadastrado, SessaoLocal } from "./api";
import GestaoDeJogos from "./GestaoDeJogos";

type Estado =
  | { tipo: "carregando" }
  | { tipo: "pronto"; usuario: ClienteCadastrado }
  | { tipo: "negado" }
  | { tipo: "erro"; mensagem: string };

export default function Administracao({
  sessao,
  aoExpirar,
}: {
  sessao: SessaoLocal;
  aoExpirar: () => void;
}) {
  const [estado, setEstado] = useState<Estado>({ tipo: "carregando" });
  const [tentativa, setTentativa] = useState(0);
  // Lote e gestão de jogos dividem a tela: um avisa o outro quando estoque ou catálogo mudam.
  const [versaoDoEstoque, setVersaoDoEstoque] = useState(0);
  const [versaoDoCatalogo, setVersaoDoCatalogo] = useState(0);
  useEffect(() => {
    document.title = "Administração | GameKeys";
  }, []);
  useEffect(() => {
    const controle = new AbortController();
    setEstado({ tipo: "carregando" });
    // Mesmo com sessão local adulterada, a decisão de acesso continua no servidor.
    consultarAdministracao(sessao.token, controle.signal)
      .then((usuario) => {
        if (!controle.signal.aborted) setEstado({ tipo: "pronto", usuario });
      })
      .catch((erro) => {
        if (controle.signal.aborted) return;
        if (erro instanceof ErroDaApi && erro.status === 401) {
          aoExpirar();
          return;
        }
        if (erro instanceof ErroDaApi && erro.status === 403) {
          setEstado({ tipo: "negado" });
          return;
        }
        setEstado({
          tipo: "erro",
          mensagem:
            erro instanceof Error
              ? erro.message
              : "Não foi possível carregar a administração.",
        });
      });
    return () => controle.abort();
  }, [sessao.token, tentativa, aoExpirar]);

  return (
    <section
      className="carrinho-pagina administracao-pagina"
      aria-labelledby="administracao-titulo"
      aria-busy={estado.tipo === "carregando"}
    >
      <header className="carrinho-cabecalho">
        <div>
          <span className="sobretitulo pequeno">ÁREA ADMINISTRATIVA</span>
          <h1 id="administracao-titulo">
            Administração<span className="ponto">.</span>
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
          data-cy="administracao-carregando"
        >
          <span aria-hidden="true" /> Verificando seu acesso…
        </div>
      ) : estado.tipo === "negado" ? (
        <div
          className="estado-tela"
          role="alert"
          data-cy="administracao-negada"
        >
          <h2>Acesso restrito</h2>
          <p>Esta área é exclusiva de administradores.</p>
          <a className="botao" href="/conta">
            Voltar à minha conta
          </a>
        </div>
      ) : estado.tipo === "erro" ? (
        <div className="estado-tela" role="alert" data-cy="administracao-erro">
          <h2>Não foi possível verificar seu acesso</h2>
          <p>{estado.mensagem}</p>
          <button className="botao" onClick={() => setTentativa((t) => t + 1)}>
            Tentar novamente
          </button>
        </div>
      ) : (
        <>
          <div className="estado-tela" data-cy="administracao-autorizada">
            <span className="sobretitulo pequeno">ACESSO AUTORIZADO</span>
            <h2>Olá, {estado.usuario.nome}</h2>
            <p>Você está na área administrativa do GameKeys.</p>
          </div>
          <CadastroDeChaves
            sessao={sessao}
            aoExpirar={aoExpirar}
            atualizacaoDoCatalogo={versaoDoCatalogo}
            aoCadastrar={() => setVersaoDoEstoque((n) => n + 1)}
          />
        </>
      )}
      {estado.tipo === "pronto" && (
        <GestaoDeJogos
          token={sessao.token}
          aoExpirar={aoExpirar}
          aoNegar={() => setEstado({ tipo: "negado" })}
          atualizacaoDoEstoque={versaoDoEstoque}
          aoAlterarCatalogo={() => setVersaoDoCatalogo((n) => n + 1)}
        />
      )}
    </section>
  );
}
