import { useCallback, useEffect, useRef, useState } from "react";
import {
  desativarJogoAdministrativo,
  ErroDaApi,
  listarCategoriasAdministrativas,
  listarJogosAdministrativos,
  precoEmReais,
  salvarJogoAdministrativo,
} from "./api";
import type {
  CategoriaAdministrativa,
  DadosDeJogoAdministrativo,
  JogoAdministrativo,
  PaginaDeJogosAdministrativos,
} from "./api";
import ArteJogo from "./ArteJogo";
import FormularioJogoAdministrativo from "./FormularioJogoAdministrativo";
import "./gestao-jogos.css";

type Consulta<T> =
  | { tipo: "carregando" }
  | { tipo: "pronto"; dados: T }
  | { tipo: "erro"; mensagem: string };

type Acao =
  | { tipo: "cadastro" }
  | { tipo: "edicao" | "desativacao"; jogo: JogoAdministrativo };

export default function GestaoDeJogos({
  token,
  aoExpirar,
  aoNegar,
  atualizacaoDoEstoque = 0,
  aoAlterarCatalogo,
}: {
  token: string;
  aoExpirar: () => void;
  aoNegar: () => void;
  /** Muda quando um lote de chaves é cadastrado, para a listagem mostrar o estoque novo. */
  atualizacaoDoEstoque?: number;
  /** Avisa a tela que o catálogo mudou (cadastro, edição ou desativação). */
  aoAlterarCatalogo?: () => void;
}) {
  const [pagina, setPagina] = useState(1);
  const [atualizacao, setAtualizacao] = useState(0);
  const [jogos, setJogos] = useState<Consulta<PaginaDeJogosAdministrativos>>({
    tipo: "carregando",
  });
  const [categorias, setCategorias] = useState<
    Consulta<CategoriaAdministrativa[]>
  >({ tipo: "carregando" });
  const [tentativaCategorias, setTentativaCategorias] = useState(0);
  const [acao, setAcao] = useState<Acao | null>(null);
  const [salvando, setSalvando] = useState(false);
  const [erroAcao, setErroAcao] = useState<string | null>(null);
  const [sucesso, setSucesso] = useState("");
  const novoJogo = useRef<HTMLButtonElement>(null);
  const painel = useRef<HTMLElement>(null);
  const abriuFormulario = acao?.tipo === "cadastro" || acao?.tipo === "edicao";

  const tratarErro = useCallback(
    (erro: unknown) => {
      if (erro instanceof ErroDaApi) {
        if (erro.status === 401) {
          aoExpirar();
          return null;
        }
        if (erro.status === 403) {
          aoNegar();
          return null;
        }
        return erro.message;
      }
      return "Não foi possível concluir a operação. Tente novamente.";
    },
    [aoExpirar, aoNegar],
  );

  useEffect(() => {
    const controle = new AbortController();
    setJogos({ tipo: "carregando" });
    listarJogosAdministrativos(token, pagina, controle.signal)
      .then((dados) => {
        if (!controle.signal.aborted) setJogos({ tipo: "pronto", dados });
      })
      .catch((erro: unknown) => {
        if (controle.signal.aborted) return;
        const mensagem = tratarErro(erro);
        if (mensagem) setJogos({ tipo: "erro", mensagem });
      });
    return () => controle.abort();
  }, [token, pagina, atualizacao, atualizacaoDoEstoque, tratarErro]);

  useEffect(() => {
    if (!abriuFormulario) return;
    const controle = new AbortController();
    setCategorias({ tipo: "carregando" });
    listarCategoriasAdministrativas(token, controle.signal)
      .then((dados) => {
        if (!controle.signal.aborted) setCategorias({ tipo: "pronto", dados });
      })
      .catch((erro: unknown) => {
        if (controle.signal.aborted) return;
        const mensagem = tratarErro(erro);
        if (mensagem) setCategorias({ tipo: "erro", mensagem });
      });
    return () => controle.abort();
  }, [token, abriuFormulario, tentativaCategorias, tratarErro]);

  useEffect(() => {
    if (acao?.tipo === "desativacao") painel.current?.focus();
    if (!acao && sucesso) novoJogo.current?.focus();
  }, [acao, sucesso]);

  function abrir(novaAcao: Acao) {
    if (!abriuFormulario && novaAcao.tipo !== "desativacao")
      setCategorias({ tipo: "carregando" });
    setSucesso("");
    setErroAcao(null);
    setAcao(novaAcao);
  }

  function fechar() {
    setAcao(null);
    setErroAcao(null);
    novoJogo.current?.focus();
  }

  async function concluir(
    operacao: () => Promise<void>,
    mensagem: string,
    voltarAoInicio = false,
  ) {
    if (salvando) return;
    setSalvando(true);
    setErroAcao(null);
    try {
      await operacao();
      setSucesso(mensagem);
      fechar();
      if (voltarAoInicio) setPagina(1);
      setAtualizacao((n) => n + 1);
      aoAlterarCatalogo?.();
    } catch (erro) {
      const mensagem = tratarErro(erro);
      if (mensagem) setErroAcao(mensagem);
    } finally {
      setSalvando(false);
    }
  }

  const jogoEditado = acao?.tipo === "edicao" ? acao.jogo : null;
  const total = jogos.tipo === "pronto" ? jogos.dados.total : null;
  return (
    <section className="gestao-jogos" aria-labelledby="gestao-jogos-titulo">
      <header className="gestao-jogos-topo">
        <div>
          <h2 id="gestao-jogos-titulo">Jogos do catálogo</h2>
          {total !== null && (
            <p>
              {total} {total === 1 ? "jogo cadastrado" : "jogos cadastrados"}
            </p>
          )}
        </div>
        <button
          type="button"
          className="botao"
          ref={novoJogo}
          onClick={() => abrir({ tipo: "cadastro" })}
          disabled={salvando}
        >
          Novo jogo
        </button>
      </header>
      {sucesso && (
        <p className="gestao-jogos-sucesso" role="status">
          {sucesso}
        </p>
      )}
      <div className="gestao-jogos-corpo">
        {acao && (
          <section
            className="gestao-jogos-painel"
            aria-labelledby="gestao-jogos-acao"
            ref={painel}
            tabIndex={-1}
          >
            <h3 id="gestao-jogos-acao">
              {acao.tipo === "cadastro"
                ? "Cadastrar jogo"
                : acao.tipo === "edicao"
                  ? "Editar jogo"
                  : "Desativar jogo"}
            </h3>
            {acao.tipo === "desativacao" ? (
              <>
                <p>
                  O jogo <strong>{acao.jogo.nome}</strong> sairá do catálogo
                  público. Os pedidos e as chaves serão preservados.
                </p>
                {erroAcao && (
                  <p className="erro-formulario" role="alert">
                    {erroAcao}
                  </p>
                )}
                <div className="gestao-jogos-acoes">
                  <button
                    className="botao gestao-jogos-perigo"
                    type="button"
                    onClick={() =>
                      void concluir(
                        () => desativarJogoAdministrativo(token, acao.jogo.id),
                        "Jogo desativado.",
                      )
                    }
                    disabled={salvando}
                  >
                    {salvando ? "Desativando…" : "Confirmar desativação"}
                  </button>
                  <button
                    type="button"
                    className="botao gestao-jogos-secundario"
                    onClick={fechar}
                    disabled={salvando}
                  >
                    Cancelar
                  </button>
                </div>
              </>
            ) : categorias.tipo === "pronto" && categorias.dados.length > 0 ? (
              <FormularioJogoAdministrativo
                key={jogoEditado?.id ?? "novo"}
                jogo={jogoEditado}
                categorias={categorias.dados}
                salvando={salvando}
                erro={erroAcao}
                aoCancelar={fechar}
                aoSalvar={(campos: DadosDeJogoAdministrativo) =>
                  void concluir(
                    () =>
                      salvarJogoAdministrativo(token, campos, jogoEditado?.id),
                    jogoEditado ? "Alterações salvas." : "Jogo cadastrado.",
                    !jogoEditado,
                  )
                }
              />
            ) : (
              <>
                {categorias.tipo === "carregando" ? (
                  <p role="status">Carregando categorias…</p>
                ) : (
                  <p role="alert">
                    {categorias.tipo === "erro"
                      ? categorias.mensagem
                      : "Nenhuma categoria cadastrada."}
                  </p>
                )}
                <div className="gestao-jogos-acoes">
                  {categorias.tipo === "erro" && (
                    <button
                      type="button"
                      className="botao"
                      onClick={() => setTentativaCategorias((n) => n + 1)}
                    >
                      Tentar novamente
                    </button>
                  )}
                  <button
                    type="button"
                    className="botao gestao-jogos-secundario"
                    onClick={fechar}
                  >
                    Cancelar
                  </button>
                </div>
              </>
            )}
          </section>
        )}
        <div
          className="gestao-jogos-listagem"
          aria-busy={jogos.tipo === "carregando"}
        >
          {jogos.tipo === "carregando" ? (
            <p className="gestao-jogos-estado" role="status">
              Carregando jogos…
            </p>
          ) : jogos.tipo === "erro" ? (
            <div className="gestao-jogos-estado" role="alert">
              <p>{jogos.mensagem}</p>
              <button
                type="button"
                className="botao gestao-jogos-secundario"
                onClick={() => setAtualizacao((n) => n + 1)}
              >
                Tentar novamente
              </button>
            </div>
          ) : (
            <>
              {jogos.dados.itens.length === 0 ? (
                <p className="gestao-jogos-estado">
                  {jogos.dados.total === 0
                    ? "Nenhum jogo cadastrado."
                    : "Nenhum jogo nesta página."}
                </p>
              ) : (
                <ul
                  className="gestao-jogos-lista"
                  aria-label="Jogos cadastrados"
                >
                  {jogos.dados.itens.map((jogo) => (
                    <li
                      key={jogo.id}
                      className="gestao-jogos-linha"
                      data-cy="jogo-admin"
                    >
                      <div className="gestao-jogos-identidade">
                        <div className="gestao-jogos-capa" aria-hidden="true">
                          <ArteJogo jogo={jogo} />
                        </div>
                        <div>
                          <h3>{jogo.nome}</h3>
                          <p>
                            {jogo.plataforma} · {precoEmReais(jogo.preco)}
                          </p>
                        </div>
                      </div>
                      <div className="gestao-jogos-estoque">
                        <span
                          className={
                            jogo.ativo
                              ? "gestao-jogos-ativo"
                              : "gestao-jogos-inativo"
                          }
                        >
                          {jogo.ativo ? "Ativo" : "Inativo"}
                        </span>
                        <span>
                          {jogo.chaves_disponiveis}{" "}
                          {jogo.chaves_disponiveis === 1 ? "chave" : "chaves"}
                        </span>
                      </div>
                      <div className="gestao-jogos-acoes">
                        <button
                          type="button"
                          className="botao gestao-jogos-secundario"
                          aria-label={"Editar " + jogo.nome}
                          onClick={() => abrir({ tipo: "edicao", jogo })}
                          disabled={salvando}
                        >
                          Editar
                        </button>
                        {jogo.ativo && (
                          <button
                            type="button"
                            className="botao gestao-jogos-texto-perigo"
                            aria-label={"Desativar " + jogo.nome}
                            onClick={() => abrir({ tipo: "desativacao", jogo })}
                            disabled={salvando}
                          >
                            Desativar
                          </button>
                        )}
                      </div>
                    </li>
                  ))}
                </ul>
              )}
              {(pagina > 1 || jogos.dados.total_paginas > 1) && (
                <nav
                  className="gestao-jogos-paginacao"
                  aria-label="Páginas de jogos administrativos"
                >
                  <button
                    type="button"
                    className="botao gestao-jogos-secundario"
                    disabled={pagina <= 1 || salvando}
                    onClick={() => setPagina(pagina - 1)}
                  >
                    Anterior
                  </button>
                  <span>
                    Página {pagina} de{" "}
                    {Math.max(pagina, jogos.dados.total_paginas)}
                  </span>
                  <button
                    type="button"
                    className="botao gestao-jogos-secundario"
                    disabled={pagina >= jogos.dados.total_paginas || salvando}
                    onClick={() => setPagina(pagina + 1)}
                  >
                    Próxima
                  </button>
                </nav>
              )}
            </>
          )}
        </div>
      </div>
    </section>
  );
}
