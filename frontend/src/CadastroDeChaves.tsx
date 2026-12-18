import { useEffect, useMemo, useState } from "react";
import {
  cadastrarChavesEmLote,
  ErroDaApi,
  listarJogosParaLote,
  LoteRecusado,
} from "./api";
import type { Jogo, ProblemaNoLote, SessaoLocal } from "./api";

// GK-22 (GK-203): formulário de cadastro de chaves em lote. A regra tudo ou nada é do
// servidor (GK-51); a tela só conta as linhas, envia e mostra a linha de cada problema.

type Jogos =
  | { tipo: "carregando" }
  | { tipo: "pronto"; jogos: Jogo[] }
  | { tipo: "erro"; mensagem: string };

type Envio =
  | { tipo: "parado" }
  | { tipo: "enviando" }
  | { tipo: "sucesso"; cadastradas: number; estoque: number; jogo: string }
  | { tipo: "erro"; mensagem: string; problemas: ProblemaNoLote[] };

const PROBLEMAS_VISIVEIS = 20;

export default function CadastroDeChaves({
  sessao,
  aoExpirar,
  atualizacaoDoCatalogo = 0,
  aoCadastrar,
}: {
  sessao: SessaoLocal;
  aoExpirar: () => void;
  /** Muda quando a gestão de jogos altera o catálogo, para recarregar a lista de jogos. */
  atualizacaoDoCatalogo?: number;
  /** Avisa a tela que o estoque mudou, para a listagem de jogos se atualizar. */
  aoCadastrar?: () => void;
}) {
  const [jogos, setJogos] = useState<Jogos>({ tipo: "carregando" });
  const [tentativa, setTentativa] = useState(0);
  const [jogoId, setJogoId] = useState("");
  const [codigos, setCodigos] = useState("");
  const [envio, setEnvio] = useState<Envio>({ tipo: "parado" });

  useEffect(() => {
    const controle = new AbortController();
    setJogos({ tipo: "carregando" });
    listarJogosParaLote(controle.signal)
      .then((lista) => {
        if (!controle.signal.aborted)
          setJogos({ tipo: "pronto", jogos: lista });
      })
      .catch((erro) => {
        if (controle.signal.aborted) return;
        setJogos({
          tipo: "erro",
          mensagem:
            erro instanceof Error
              ? erro.message
              : "Não foi possível carregar os jogos.",
        });
      });
    return () => controle.abort();
  }, [tentativa, atualizacaoDoCatalogo]);

  const quantidade = useMemo(
    () => codigos.split(/\r?\n/).filter((linha) => linha.trim() !== "").length,
    [codigos],
  );

  async function enviar(evento: React.FormEvent) {
    evento.preventDefault();
    if (!jogoId) {
      setEnvio({
        tipo: "erro",
        mensagem: "Escolha o jogo que vai receber as chaves.",
        problemas: [],
      });
      return;
    }
    if (quantidade === 0) {
      setEnvio({
        tipo: "erro",
        mensagem: "Cole ao menos uma chave, uma por linha.",
        problemas: [],
      });
      return;
    }
    setEnvio({ tipo: "enviando" });
    try {
      const resultado = await cadastrarChavesEmLote(
        sessao.token,
        Number(jogoId),
        codigos,
      );
      const nome =
        jogos.tipo === "pronto"
          ? (jogos.jogos.find((j) => j.id === Number(jogoId))?.nome ?? "")
          : "";
      setEnvio({
        tipo: "sucesso",
        cadastradas: resultado.cadastradas,
        estoque: resultado.chaves_disponiveis,
        jogo: nome,
      });
      setCodigos("");
      aoCadastrar?.();
    } catch (erro) {
      if (erro instanceof ErroDaApi && erro.status === 401) {
        aoExpirar();
        return;
      }
      setEnvio({
        tipo: "erro",
        mensagem:
          erro instanceof Error
            ? erro.message
            : "Não foi possível cadastrar o lote. Nenhuma chave foi gravada.",
        problemas: erro instanceof LoteRecusado ? erro.problemas : [],
      });
    }
  }

  return (
    <section
      className="painel-acesso lote-chaves"
      aria-labelledby="lote-titulo"
      data-cy="lote-chaves"
    >
      <span className="sobretitulo pequeno">ESTOQUE</span>
      <h2 id="lote-titulo">Cadastrar chaves em lote</h2>
      <p className="instrucao-formulario">
        Cole uma chave por linha. Se alguma chave estiver repetida no lote ou já
        existir no sistema, o lote inteiro é recusado e nada é gravado.
      </p>
      {jogos.tipo === "carregando" ? (
        <div
          className="carrinho-carregando"
          role="status"
          data-cy="lote-jogos-carregando"
        >
          <span aria-hidden="true" /> Carregando jogos…
        </div>
      ) : jogos.tipo === "erro" ? (
        <div className="estado-tela" role="alert" data-cy="lote-jogos-erro">
          <p>{jogos.mensagem}</p>
          <button className="botao" onClick={() => setTentativa((t) => t + 1)}>
            Tentar novamente
          </button>
        </div>
      ) : (
        <form onSubmit={enviar} noValidate data-cy="lote-formulario">
          <label>
            Jogo
            <select
              name="jogo"
              value={jogoId}
              onChange={(e) => {
                setJogoId(e.target.value);
                setEnvio({ tipo: "parado" });
              }}
              required
              data-cy="lote-jogo"
            >
              <option value="">Escolha um jogo</option>
              {jogos.jogos.map((jogo) => (
                <option key={jogo.id} value={jogo.id}>
                  {jogo.nome}
                </option>
              ))}
            </select>
          </label>
          <label>
            Chaves (uma por linha)
            <textarea
              name="codigos"
              rows={10}
              spellCheck={false}
              autoComplete="off"
              value={codigos}
              onChange={(e) => {
                setCodigos(e.target.value);
                if (envio.tipo === "sucesso") setEnvio({ tipo: "parado" });
              }}
              aria-describedby="lote-contagem"
              data-cy="lote-codigos"
            />
            <small id="lote-contagem" data-cy="lote-contagem">
              {quantidade === 1
                ? "1 chave no lote"
                : `${quantidade} chaves no lote`}
            </small>
          </label>
          {envio.tipo === "erro" && (
            <div className="erro-formulario" role="alert" data-cy="lote-erro">
              <p>{envio.mensagem}</p>
              {envio.problemas.length > 0 && (
                <ul data-cy="lote-problemas">
                  {envio.problemas.slice(0, PROBLEMAS_VISIVEIS).map((p) => (
                    <li key={`${p.linha}-${p.motivo}`}>
                      Linha {p.linha}: {p.motivo}
                    </li>
                  ))}
                  {envio.problemas.length > PROBLEMAS_VISIVEIS && (
                    <li>
                      E mais {envio.problemas.length - PROBLEMAS_VISIVEIS}{" "}
                      linhas com problema.
                    </li>
                  )}
                </ul>
              )}
            </div>
          )}
          {envio.tipo === "sucesso" && (
            <p className="aviso-sucesso" role="status" data-cy="lote-sucesso">
              {envio.cadastradas === 1
                ? "1 chave cadastrada"
                : `${envio.cadastradas} chaves cadastradas`}
              {envio.jogo ? ` em ${envio.jogo}` : ""}. Estoque disponível agora:{" "}
              {envio.estoque}.
            </p>
          )}
          <button
            className="botao botao-formulario"
            disabled={envio.tipo === "enviando"}
            data-cy="lote-enviar"
          >
            {envio.tipo === "enviando" ? "Cadastrando…" : "Cadastrar lote"}
          </button>
        </form>
      )}
    </section>
  );
}
