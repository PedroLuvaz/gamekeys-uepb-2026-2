import { useEffect, useRef, useState } from "react";
import type { FormEvent } from "react";
import type {
  CategoriaAdministrativa,
  ClassificacaoAdministrativa,
  DadosDeJogoAdministrativo,
  JogoAdministrativo,
} from "./api";

const classificacoes: ClassificacaoAdministrativa[] = [
  "L",
  "10",
  "12",
  "14",
  "16",
  "18",
];

export default function FormularioJogoAdministrativo({
  jogo,
  categorias,
  salvando,
  erro,
  aoSalvar,
  aoCancelar,
}: {
  jogo: JogoAdministrativo | null;
  categorias: CategoriaAdministrativa[];
  salvando: boolean;
  erro: string | null;
  aoSalvar: (dados: DadosDeJogoAdministrativo) => void;
  aoCancelar: () => void;
}) {
  const [erroLocal, setErroLocal] = useState<string | null>(null);
  const nomeRef = useRef<HTMLInputElement>(null);
  useEffect(() => nomeRef.current?.focus(), []);

  function enviar(evento: FormEvent<HTMLFormElement>) {
    evento.preventDefault();
    const campos = new FormData(evento.currentTarget);
    const texto = (campo: string) => String(campos.get(campo) ?? "").trim();
    const nome = texto("nome");
    const descricao = texto("descricao");
    const plataforma = texto("plataforma");
    const slug = texto("slug");
    const preco = texto("preco").replace(",", ".");
    const capa = texto("capa_url");
    const categoriaId = Number(texto("categoria_id"));
    const classificacao = classificacoes.find(
      (opcao) => opcao === texto("classificacao"),
    );

    if (!nome || !descricao || !plataforma || !categoriaId || !classificacao) {
      setErroLocal("Preencha os campos obrigatórios.");
      return;
    }
    if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(slug)) {
      setErroLocal(
        "Use letras minúsculas sem acento, números e hífens no endereço do jogo.",
      );
      return;
    }
    if (!/^\d{1,8}(\.\d{1,2})?$/.test(preco)) {
      setErroLocal("Informe um preço válido, com até duas casas decimais.");
      return;
    }
    if (capa && !/^https?:\/\//i.test(capa)) {
      setErroLocal(
        "Informe um endereço de capa que comece com http:// ou https://.",
      );
      return;
    }

    setErroLocal(null);
    aoSalvar({
      categoria_id: categoriaId,
      slug,
      nome,
      descricao,
      preco,
      plataforma,
      classificacao,
      capa_url: capa || null,
    });
  }

  return (
    <form
      onSubmit={enviar}
      data-cy="formulario-jogo-admin"
      aria-busy={salvando}
    >
      <fieldset disabled={salvando}>
        <label>
          Nome do jogo
          <input
            name="nome"
            ref={nomeRef}
            required
            maxLength={150}
            defaultValue={jogo?.nome}
          />
        </label>
        <label>
          Endereço no catálogo
          <input
            name="slug"
            required
            maxLength={150}
            autoComplete="off"
            placeholder="nome-do-jogo"
            defaultValue={jogo?.slug}
          />
        </label>
        <label>
          Descrição
          <textarea
            name="descricao"
            required
            rows={4}
            defaultValue={jogo?.descricao}
          />
        </label>
        <div className="gestao-jogos-campos">
          <label>
            Categoria
            <select
              name="categoria_id"
              required
              defaultValue={jogo?.categoria_id ?? ""}
            >
              <option value="" disabled>
                Selecione
              </option>
              {categorias.map((categoria) => (
                <option key={categoria.id} value={categoria.id}>
                  {categoria.nome}
                </option>
              ))}
            </select>
          </label>
          <label>
            Plataforma
            <input
              name="plataforma"
              required
              maxLength={80}
              defaultValue={jogo?.plataforma}
            />
          </label>
          <label>
            Preço em R$
            <input
              name="preco"
              inputMode="decimal"
              required
              defaultValue={jogo?.preco.replace(".", ",")}
              placeholder="0,00"
            />
          </label>
          <label>
            Classificação
            <select
              name="classificacao"
              required
              defaultValue={jogo?.classificacao ?? ""}
            >
              <option value="" disabled>
                Selecione
              </option>
              {classificacoes.map((opcao) => (
                <option key={opcao} value={opcao}>
                  {opcao === "L" ? "Livre" : opcao + " anos"}
                </option>
              ))}
            </select>
          </label>
        </div>
        <label>
          Link da capa (opcional)
          <input
            name="capa_url"
            type="url"
            defaultValue={jogo?.capa_url ?? ""}
          />
        </label>
      </fieldset>
      {(erroLocal || erro) && (
        <p role="alert" className="erro-formulario">
          {erroLocal || erro}
        </p>
      )}
      <div className="gestao-jogos-acoes">
        <button type="submit" className="botao" disabled={salvando}>
          {salvando
            ? "Salvando…"
            : jogo
              ? "Salvar alterações"
              : "Cadastrar jogo"}
        </button>
        <button
          type="button"
          className="botao gestao-jogos-secundario"
          onClick={aoCancelar}
          disabled={salvando}
        >
          Cancelar
        </button>
      </div>
    </form>
  );
}
