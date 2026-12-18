import { useEffect, useState } from "react";

export interface Jogo {
  id: number;
  slug: string;
  nome: string;
  capa_url: string | null;
  preco: string;
  disponibilidade: "Disponível" | "Esgotado";
}

export interface PaginaDeJogos {
  itens: Jogo[];
  pagina: number;
  por_pagina: number;
  total: number;
  total_paginas: number;
}

export interface DetalheDoJogo extends Jogo {
  descricao: string;
  genero: string;
  plataforma: string;
  classificacao: string;
}

export interface DadosDeCadastro {
  nome: string;
  email: string;
  data_nascimento: string;
  senha: string;
}

export interface ClienteCadastrado {
  id: number;
  nome: string;
  email: string;
  data_nascimento: string;
  perfil: "cliente" | "administrador";
}

export interface SessaoCriada {
  access_token: string;
  token_type: "bearer";
  expires_in: number;
  usuario: ClienteCadastrado;
}

export interface SessaoLocal {
  token: string;
  expiraEm: number;
  usuario: ClienteCadastrado;
}

export interface ItemDoCarrinho {
  carrinho_id: number;
  jogo_id: number;
  nome: string;
  quantidade: number;
  preco_unitario: string;
  subtotal: string;
}

export interface ItemListadoNoCarrinho {
  jogo_id: number;
  slug: string;
  nome: string;
  capa_url: string | null;
  quantidade: number;
  estoque_disponivel: number;
  preco_unitario: string;
  subtotal: string;
}

export interface CarrinhoConsultado {
  itens: ItemListadoNoCarrinho[];
  total: string;
}

export type StatusDoPedido =
  "aguardando_pagamento" | "pago" | "entregue" | "cancelado";

export type MetodoDePagamento = "cartao" | "pix" | "boleto";

export interface ItemDoPedido {
  jogo_id: number;
  nome: string;
  quantidade: number;
  preco_unitario: string;
  subtotal: string;
}

export interface ChaveEntregue {
  jogo_id: number;
  nome: string;
  codigo: string;
}

export interface PedidoDetalhado {
  pedido_id: number;
  status: StatusDoPedido;
  valor_total: string;
  itens: ItemDoPedido[];
  chaves: ChaveEntregue[];
}

export interface ResumoDoPedido {
  pedido_id: number;
  status: StatusDoPedido;
  valor_total: string;
  criado_em: string;
}

export interface HistoricoConsultado {
  itens: ResumoDoPedido[];
  pagina: number;
  por_pagina: number;
  total: number;
  total_paginas: number;
}

export interface PedidoReservado {
  pedido_id: number;
  status: StatusDoPedido;
  valor_total: string;
  itens: Omit<ItemDoPedido, "nome">[];
}

export function destinoAposLogin(retorno: string | null) {
  // Só permite voltar para rotas internas conhecidas; nunca para endereço externo.
  return retorno &&
    (retorno === "/carrinho" ||
      retorno === "/biblioteca" ||
      retorno === "/administracao" ||
      /^\/pedidos(?:\?pagina=[1-9][0-9]{0,9})?$/.test(retorno) ||
      /^\/pedidos\/\d+$/.test(retorno) ||
      /^\/jogos\/\d+\/?(?:\?origem=\d+)?$/.test(retorno))
    ? retorno
    : "/conta";
}

const CHAVE_DA_SESSAO = "gamekeys.sessao";

export class ErroDaApi extends Error {
  constructor(
    mensagem: string,
    readonly status: number,
  ) {
    super(mensagem);
  }
}

type Estado<T> =
  | { chave: string; status: "carregando" }
  | { chave: string; status: "pronto"; dados: T }
  | { chave: string; status: "erro"; naoEncontrado: boolean };

const baseDaApi = (import.meta.env.VITE_API_URL || "/api").replace(/\/$/, "");

type ErroDeValidacao = {
  type?: unknown;
  loc?: unknown;
  msg?: unknown;
};

const mensagensDeValidacaoPorCampo: Record<string, string> = {
  nome: "Informe um nome entre 2 e 120 caracteres.",
  email: "Informe um e-mail válido.",
  data_nascimento: "Informe uma data de nascimento válida.",
  senha: "Informe sua senha.",
  jogo_id: "Informe um jogo válido.",
  quantidade: "Informe uma quantidade inteira maior que zero.",
  chave_idempotencia: "Informe um identificador de reserva válido.",
  metodo: "Escolha cartão, Pix ou boleto.",
  pedido_id: "Informe um pedido válido.",
  codigos: "Cole as chaves do lote, uma por linha.",
};

function traduzirErroDeValidacao(erro: ErroDeValidacao) {
  const mensagem = typeof erro.msg === "string" ? erro.msg : "";
  if (mensagem.startsWith("Value error, "))
    return mensagem.replace(/^Value error, /, "");

  const tipo = typeof erro.type === "string" ? erro.type : "";
  if (tipo === "extra_forbidden") return "Este campo não é aceito.";

  const localizacao = Array.isArray(erro.loc) ? erro.loc : [];
  const campo = [...localizacao]
    .reverse()
    .find((parte): parte is string => typeof parte === "string");
  if (campo && mensagensDeValidacaoPorCampo[campo])
    return mensagensDeValidacaoPorCampo[campo];
  if (tipo === "missing") return "Preencha os campos obrigatórios.";
  return "Revise os dados informados.";
}

function mensagemDaApi(corpo: unknown) {
  if (!corpo || typeof corpo !== "object" || !("detail" in corpo)) return null;
  const detalhe = corpo.detail;
  if (typeof detalhe === "string") return detalhe;
  if (
    Array.isArray(detalhe) &&
    detalhe.length > 0 &&
    detalhe[0] &&
    typeof detalhe[0] === "object"
  )
    return traduzirErroDeValidacao(detalhe[0]);
  return null;
}

export async function cadastrarCliente(
  dados: DadosDeCadastro,
): Promise<ClienteCadastrado> {
  let resposta: Response;
  try {
    resposta = await fetch(`${baseDaApi}/clientes`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(dados),
    });
  } catch {
    throw new Error("Não foi possível falar com o servidor. Tente novamente.");
  }
  const corpo = (await resposta.json().catch(() => null)) as unknown;
  if (!resposta.ok)
    throw new Error(
      mensagemDaApi(corpo) ||
        "Não foi possível concluir o cadastro. Tente novamente.",
    );
  return corpo as ClienteCadastrado;
}

export async function entrar(
  email: string,
  senha: string,
): Promise<SessaoCriada> {
  let resposta: Response;
  try {
    resposta = await fetch(`${baseDaApi}/auth/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email, senha }),
    });
  } catch {
    throw new ErroDaApi(
      "Não foi possível falar com o servidor. Tente novamente.",
      0,
    );
  }
  const corpo = (await resposta.json().catch(() => null)) as unknown;
  if (!resposta.ok)
    throw new ErroDaApi(
      mensagemDaApi(corpo) || "Não foi possível entrar. Tente novamente.",
      resposta.status,
    );
  return corpo as SessaoCriada;
}

export async function consultarUsuario(
  token: string,
): Promise<ClienteCadastrado> {
  let resposta: Response;
  try {
    resposta = await fetch(`${baseDaApi}/auth/me`, {
      headers: { Authorization: `Bearer ${token}` },
    });
  } catch {
    throw new ErroDaApi(
      "Não foi possível validar sua sessão. Tente novamente.",
      0,
    );
  }
  const corpo = (await resposta.json().catch(() => null)) as unknown;
  if (!resposta.ok)
    throw new ErroDaApi(
      mensagemDaApi(corpo) || "Não foi possível validar sua sessão.",
      resposta.status,
    );
  // Sem esta conferência, um corpo incompleto vira "Olá, undefined" e "Invalid Date" na tela.
  if (!usuarioValido(corpo))
    throw new ErroDaApi(
      "O servidor retornou dados de conta inválidos. Tente novamente.",
      0,
    );
  return corpo;
}

function usuarioValido(corpo: unknown): corpo is ClienteCadastrado {
  return (
    !!corpo &&
    typeof corpo === "object" &&
    "id" in corpo &&
    typeof corpo.id === "number" &&
    "nome" in corpo &&
    typeof corpo.nome === "string" &&
    corpo.nome.trim() !== "" &&
    "email" in corpo &&
    typeof corpo.email === "string" &&
    "data_nascimento" in corpo &&
    typeof corpo.data_nascimento === "string" &&
    /^\d{4}-\d{2}-\d{2}$/.test(corpo.data_nascimento) &&
    "perfil" in corpo &&
    (corpo.perfil === "cliente" || corpo.perfil === "administrador")
  );
}

async function consultarRecursoAutenticado(
  token: string,
  caminho: string,
  falha: string,
  signal?: AbortSignal,
  opcoes?: Pick<RequestInit, "method" | "body">,
  statusEsperado?: number,
): Promise<unknown> {
  let resposta: Response;
  try {
    resposta = await fetch(`${baseDaApi}${caminho}`, {
      ...opcoes,
      signal,
      headers: {
        Authorization: `Bearer ${token}`,
        ...(opcoes?.body ? { "Content-Type": "application/json" } : {}),
      },
      cache: "no-store",
    });
  } catch {
    throw new ErroDaApi(
      "Não foi possível conectar ao servidor. Tente novamente.",
      0,
    );
  }
  const corpo = (await resposta.json().catch(() => null)) as unknown;
  if (!resposta.ok)
    throw new ErroDaApi(mensagemDaApi(corpo) || falha, resposta.status);
  if (statusEsperado !== undefined && resposta.status !== statusEsperado)
    throw new ErroDaApi(
      "O servidor retornou uma resposta inesperada. Atualize a lista antes de tentar novamente.",
      0,
    );
  return corpo;
}

export async function consultarAdministracao(
  token: string,
  signal?: AbortSignal,
): Promise<ClienteCadastrado> {
  const corpo = await consultarRecursoAutenticado(
    token,
    "/administracao",
    "Não foi possível carregar a administração.",
    signal,
  );
  if (!usuarioValido(corpo) || corpo.perfil !== "administrador")
    throw new ErroDaApi(
      "O servidor retornou um acesso administrativo inválido.",
      0,
    );
  return corpo;
}

export type ClassificacaoAdministrativa =
  "L" | "10" | "12" | "14" | "16" | "18";

export interface DadosDeJogoAdministrativo {
  categoria_id: number;
  slug: string;
  nome: string;
  descricao: string;
  preco: string;
  plataforma: string;
  classificacao: ClassificacaoAdministrativa;
  capa_url: string | null;
}

export interface JogoAdministrativo extends DadosDeJogoAdministrativo {
  id: number;
  ativo: boolean;
  chaves_disponiveis: number;
}

export interface CategoriaAdministrativa {
  id: number;
  nome: string;
}

export interface PaginaDeJogosAdministrativos extends Omit<
  PaginaDeJogos,
  "itens"
> {
  itens: JogoAdministrativo[];
}

function jogoAdministrativoValido(valor: unknown): valor is JogoAdministrativo {
  if (!valor || typeof valor !== "object") return false;
  const jogo = valor as Record<string, unknown>;
  return (
    Number.isSafeInteger(jogo.id) &&
    Number.isSafeInteger(jogo.categoria_id) &&
    typeof jogo.slug === "string" &&
    typeof jogo.nome === "string" &&
    typeof jogo.descricao === "string" &&
    typeof jogo.preco === "string" &&
    typeof jogo.plataforma === "string" &&
    typeof jogo.classificacao === "string" &&
    ["L", "10", "12", "14", "16", "18"].includes(jogo.classificacao) &&
    (jogo.capa_url === null || typeof jogo.capa_url === "string") &&
    typeof jogo.ativo === "boolean" &&
    Number.isSafeInteger(jogo.chaves_disponiveis)
  );
}

export async function listarJogosAdministrativos(
  token: string,
  pagina: number,
  signal?: AbortSignal,
): Promise<PaginaDeJogosAdministrativos> {
  const dados = (await consultarRecursoAutenticado(
    token,
    "/administracao/jogos?pagina=" + pagina,
    "Não foi possível carregar os jogos.",
    signal,
  )) as Partial<PaginaDeJogosAdministrativos> | null;
  if (
    !dados ||
    dados.pagina !== pagina ||
    !Number.isSafeInteger(dados.por_pagina) ||
    !Number.isSafeInteger(dados.total) ||
    !Number.isSafeInteger(dados.total_paginas) ||
    !Array.isArray(dados.itens) ||
    !dados.itens.every(jogoAdministrativoValido)
  ) {
    throw new ErroDaApi("O servidor retornou uma lista de jogos inválida.", 0);
  }
  return dados as PaginaDeJogosAdministrativos;
}

export async function listarCategoriasAdministrativas(
  token: string,
  signal?: AbortSignal,
): Promise<CategoriaAdministrativa[]> {
  const dados = await consultarRecursoAutenticado(
    token,
    "/administracao/categorias",
    "Não foi possível carregar as categorias.",
    signal,
  );
  if (
    !Array.isArray(dados) ||
    !dados.every(
      (categoria: CategoriaAdministrativa | null) =>
        categoria &&
        Number.isSafeInteger(categoria.id) &&
        typeof categoria.nome === "string",
    )
  ) {
    throw new ErroDaApi(
      "O servidor retornou uma lista de categorias inválida.",
      0,
    );
  }
  return dados;
}

export async function salvarJogoAdministrativo(
  token: string,
  dados: DadosDeJogoAdministrativo,
  jogoId?: number,
): Promise<void> {
  const caminho =
    jogoId === undefined
      ? "/administracao/jogos"
      : "/administracao/jogos/" + jogoId;
  await consultarRecursoAutenticado(
    token,
    caminho,
    "Não foi possível salvar o jogo.",
    undefined,
    {
      method: jogoId === undefined ? "POST" : "PUT",
      body: JSON.stringify(dados),
    },
    jogoId === undefined ? 201 : 200,
  );
}

export async function desativarJogoAdministrativo(
  token: string,
  jogoId: number,
): Promise<void> {
  await consultarRecursoAutenticado(
    token,
    "/administracao/jogos/" + jogoId,
    "Não foi possível desativar o jogo.",
    undefined,
    { method: "DELETE" },
    204,
  );
}

export async function adicionarAoCarrinho(
  token: string,
  jogoId: number,
  quantidade: number,
  signal?: AbortSignal,
): Promise<ItemDoCarrinho> {
  let resposta: Response;
  try {
    resposta = await fetch(`${baseDaApi}/carrinho/itens`, {
      method: "POST",
      signal,
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify({ jogo_id: jogoId, quantidade }),
    });
  } catch {
    throw new ErroDaApi(
      "Não foi possível confirmar a adição. Evite repetir para não duplicar a quantidade.",
      0,
    );
  }
  const corpo = (await resposta.json().catch(() => null)) as unknown;
  if (!resposta.ok)
    throw new ErroDaApi(
      mensagemDaApi(corpo) || "Não foi possível adicionar o jogo ao carrinho.",
      resposta.status,
    );
  if (
    !corpo ||
    typeof corpo !== "object" ||
    !("jogo_id" in corpo) ||
    corpo.jogo_id !== jogoId ||
    !("carrinho_id" in corpo) ||
    typeof corpo.carrinho_id !== "number" ||
    corpo.carrinho_id < 1 ||
    !("nome" in corpo) ||
    typeof corpo.nome !== "string" ||
    !("quantidade" in corpo) ||
    typeof corpo.quantidade !== "number" ||
    !Number.isInteger(corpo.quantidade) ||
    corpo.quantidade < 1 ||
    !("preco_unitario" in corpo) ||
    typeof corpo.preco_unitario !== "string" ||
    !/^\d+\.\d{2}$/.test(corpo.preco_unitario) ||
    !("subtotal" in corpo) ||
    typeof corpo.subtotal !== "string" ||
    !/^\d+\.\d{2}$/.test(corpo.subtotal)
  ) {
    throw new ErroDaApi(
      "Não foi possível confirmar a adição. Evite repetir para não duplicar a quantidade.",
      0,
    );
  }
  return corpo as ItemDoCarrinho;
}

function carrinhoValido(corpo: unknown): corpo is CarrinhoConsultado {
  if (
    !corpo ||
    typeof corpo !== "object" ||
    !("itens" in corpo) ||
    !Array.isArray(corpo.itens) ||
    !("total" in corpo) ||
    typeof corpo.total !== "string" ||
    !/^\d+\.\d{2}$/.test(corpo.total)
  )
    return false;
  return corpo.itens.every(
    (item) =>
      item &&
      typeof item === "object" &&
      "jogo_id" in item &&
      typeof item.jogo_id === "number" &&
      Number.isInteger(item.jogo_id) &&
      item.jogo_id > 0 &&
      "slug" in item &&
      typeof item.slug === "string" &&
      "nome" in item &&
      typeof item.nome === "string" &&
      "capa_url" in item &&
      (item.capa_url === null || typeof item.capa_url === "string") &&
      "quantidade" in item &&
      typeof item.quantidade === "number" &&
      Number.isInteger(item.quantidade) &&
      item.quantidade > 0 &&
      "estoque_disponivel" in item &&
      typeof item.estoque_disponivel === "number" &&
      Number.isInteger(item.estoque_disponivel) &&
      item.estoque_disponivel >= 0 &&
      "preco_unitario" in item &&
      typeof item.preco_unitario === "string" &&
      /^\d+\.\d{2}$/.test(item.preco_unitario) &&
      "subtotal" in item &&
      typeof item.subtotal === "string" &&
      /^\d+\.\d{2}$/.test(item.subtotal),
  );
}

async function requisicaoDoCarrinho(
  token: string,
  caminho = "",
  opcoes: RequestInit = {},
): Promise<CarrinhoConsultado> {
  let resposta: Response;
  try {
    resposta = await fetch(`${baseDaApi}/carrinho${caminho}`, {
      ...opcoes,
      headers: {
        ...(opcoes.body ? { "Content-Type": "application/json" } : {}),
        Authorization: `Bearer ${token}`,
        ...opcoes.headers,
      },
    });
  } catch {
    throw new ErroDaApi(
      "Não foi possível conectar ao carrinho. Verifique sua conexão e tente novamente.",
      0,
    );
  }
  const corpo = (await resposta.json().catch(() => null)) as unknown;
  if (!resposta.ok)
    throw new ErroDaApi(
      mensagemDaApi(corpo) || "Não foi possível atualizar o carrinho.",
      resposta.status,
    );
  if (!carrinhoValido(corpo))
    throw new ErroDaApi(
      "O servidor retornou um carrinho inválido. Tente novamente.",
      0,
    );
  return corpo;
}

export function consultarCarrinho(token: string, signal?: AbortSignal) {
  return requisicaoDoCarrinho(token, "", { signal });
}

export function alterarQuantidadeDoCarrinho(
  token: string,
  jogoId: number,
  quantidade: number,
) {
  return requisicaoDoCarrinho(token, `/itens/${jogoId}`, {
    method: "PATCH",
    body: JSON.stringify({ quantidade }),
  });
}

export function removerDoCarrinho(token: string, jogoId: number) {
  return requisicaoDoCarrinho(token, `/itens/${jogoId}`, { method: "DELETE" });
}

const ehValor = (valor: unknown): valor is string =>
  typeof valor === "string" && /^\d+\.\d{2}$/.test(valor);
const ehIdentificador = (valor: unknown): valor is number =>
  typeof valor === "number" && Number.isInteger(valor) && valor > 0;

export async function consultarHistorico(
  token: string,
  pagina: number,
  signal?: AbortSignal,
): Promise<HistoricoConsultado> {
  const corpo = await consultarRecursoAutenticado(
    token,
    `/pedidos?pagina=${pagina}`,
    "Não foi possível carregar seus pedidos.",
    signal,
  );
  const dados = corpo as Partial<HistoricoConsultado> | null;
  if (
    !dados ||
    typeof dados !== "object" ||
    dados.pagina !== pagina ||
    dados.por_pagina !== 20 ||
    !Number.isSafeInteger(dados.total) ||
    Number(dados.total) < 0 ||
    dados.total_paginas !== Math.ceil(Number(dados.total) / 20) ||
    !Array.isArray(dados.itens) ||
    dados.itens.length !==
      Math.min(20, Math.max(0, Number(dados.total) - (pagina - 1) * 20)) ||
    !dados.itens.every(
      (item) =>
        item &&
        ehIdentificador(item.pedido_id) &&
        Number.isSafeInteger(item.pedido_id) &&
        ["aguardando_pagamento", "pago", "entregue", "cancelado"].includes(
          item.status,
        ) &&
        ehValor(item.valor_total) &&
        typeof item.criado_em === "string" &&
        /^\d{4}-\d{2}-\d{2}T/.test(item.criado_em) &&
        Number.isFinite(Date.parse(item.criado_em)),
    ) ||
    new Set(dados.itens.map((item) => item.pedido_id)).size !==
      dados.itens.length
  )
    throw new ErroDaApi(
      "O servidor retornou um histórico inválido. Tente novamente.",
      0,
    );
  return dados as HistoricoConsultado;
}

function reservaValida(corpo: unknown): corpo is PedidoReservado {
  if (!corpo || typeof corpo !== "object") return false;
  const pedido = corpo as Partial<PedidoReservado>;
  if (
    !ehIdentificador(pedido.pedido_id) ||
    !Number.isSafeInteger(pedido.pedido_id) ||
    !["aguardando_pagamento", "pago", "entregue", "cancelado"].includes(
      pedido.status || "",
    ) ||
    !ehValor(pedido.valor_total) ||
    !Array.isArray(pedido.itens) ||
    pedido.itens.length === 0 ||
    pedido.itens.length > 100
  )
    return false;
  return pedido.itens.every(
    (item) =>
      item &&
      ehIdentificador(item.jogo_id) &&
      Number.isSafeInteger(item.jogo_id) &&
      ehIdentificador(item.quantidade) &&
      item.quantidade <= 1000 &&
      ehValor(item.preco_unitario) &&
      ehValor(item.subtotal),
  );
}

export async function finalizarCompra(
  token: string,
  chaveIdempotencia: string,
): Promise<PedidoReservado> {
  let resposta: Response;
  try {
    resposta = await fetch(`${baseDaApi}/pedidos/reservas`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify({ chave_idempotencia: chaveIdempotencia }),
      signal: AbortSignal.timeout(15000),
    });
  } catch {
    throw new ErroDaApi(
      "Não foi possível confirmar a finalização. Verifique a finalização pendente para recuperar seu pedido.",
      0,
    );
  }
  const corpo: unknown = await resposta.json().catch(() => null);
  if (!resposta.ok)
    throw new ErroDaApi(
      mensagemDaApi(corpo) || "Não foi possível finalizar a compra.",
      resposta.status,
    );
  if (!reservaValida(corpo))
    throw new ErroDaApi(
      "A confirmação recebida está incompleta. Verifique a finalização pendente para recuperar seu pedido.",
      0,
    );
  return corpo;
}

function pedidoValido(corpo: unknown): corpo is PedidoDetalhado {
  if (
    !corpo ||
    typeof corpo !== "object" ||
    !("pedido_id" in corpo) ||
    !ehIdentificador(corpo.pedido_id) ||
    !("status" in corpo) ||
    typeof corpo.status !== "string" ||
    !["aguardando_pagamento", "pago", "entregue", "cancelado"].includes(
      corpo.status,
    ) ||
    !("valor_total" in corpo) ||
    !ehValor(corpo.valor_total) ||
    !("itens" in corpo) ||
    !Array.isArray(corpo.itens) ||
    !("chaves" in corpo) ||
    !Array.isArray(corpo.chaves)
  )
    return false;
  const itensValidos = corpo.itens.every(
    (item) =>
      item &&
      typeof item === "object" &&
      "jogo_id" in item &&
      ehIdentificador(item.jogo_id) &&
      "nome" in item &&
      typeof item.nome === "string" &&
      "quantidade" in item &&
      ehIdentificador(item.quantidade) &&
      "preco_unitario" in item &&
      ehValor(item.preco_unitario) &&
      "subtotal" in item &&
      ehValor(item.subtotal),
  );
  const chavesValidas = corpo.chaves.every(
    (chave) =>
      chave &&
      typeof chave === "object" &&
      "jogo_id" in chave &&
      ehIdentificador(chave.jogo_id) &&
      "nome" in chave &&
      typeof chave.nome === "string" &&
      "codigo" in chave &&
      typeof chave.codigo === "string" &&
      chave.codigo.trim() !== "",
  );
  // Pedido entregue sem chave, ou chave antes da entrega, não é mostrado como válido.
  const coerente =
    corpo.status === "entregue"
      ? corpo.chaves.length > 0
      : corpo.chaves.length === 0;
  return itensValidos && chavesValidas && coerente;
}

async function requisicaoDoPedido(
  token: string,
  caminho: string,
  falha: string,
  opcoes: RequestInit = {},
): Promise<PedidoDetalhado> {
  let resposta: Response;
  try {
    resposta = await fetch(`${baseDaApi}/pedidos/${caminho}`, {
      ...opcoes,
      headers: {
        ...(opcoes.body ? { "Content-Type": "application/json" } : {}),
        Authorization: `Bearer ${token}`,
      },
    });
  } catch {
    throw new ErroDaApi(
      "Não foi possível conectar ao servidor. Verifique sua conexão e tente novamente.",
      0,
    );
  }
  const corpo = (await resposta.json().catch(() => null)) as unknown;
  if (!resposta.ok)
    throw new ErroDaApi(mensagemDaApi(corpo) || falha, resposta.status);
  if (!pedidoValido(corpo))
    throw new ErroDaApi(
      "O servidor retornou um pedido inválido. Tente novamente.",
      0,
    );
  return corpo;
}

export function consultarPedido(
  token: string,
  pedidoId: number,
  signal?: AbortSignal,
) {
  return requisicaoDoPedido(
    token,
    String(pedidoId),
    "Não foi possível carregar o pedido.",
    { signal },
  );
}

export function pagarPedido(
  token: string,
  pedidoId: number,
  metodo: MetodoDePagamento,
) {
  return requisicaoDoPedido(
    token,
    `${pedidoId}/pagamento`,
    "Não foi possível confirmar o pagamento.",
    { method: "POST", body: JSON.stringify({ metodo }) },
  );
}

export function cancelarPedido(token: string, pedidoId: number) {
  return requisicaoDoPedido(
    token,
    `${pedidoId}/cancelamento`,
    "Não foi possível cancelar o pedido.",
    { method: "POST" },
  );
}

// GK-22 / GK-51: cadastro de chaves em lote, tudo ou nada.
export interface ProblemaNoLote {
  linha: number;
  motivo: string;
}

export interface LoteCadastrado {
  jogo_id: number;
  cadastradas: number;
  chaves_disponiveis: number;
}

export class LoteRecusado extends ErroDaApi {
  constructor(
    mensagem: string,
    status: number,
    readonly problemas: ProblemaNoLote[],
  ) {
    super(mensagem, status);
  }
}

function problemasDoLote(corpo: unknown): ProblemaNoLote[] {
  if (!corpo || typeof corpo !== "object" || !("problemas" in corpo)) return [];
  const lista = corpo.problemas;
  if (!Array.isArray(lista)) return [];
  return lista.filter(
    (p): p is ProblemaNoLote =>
      !!p &&
      typeof p === "object" &&
      typeof p.linha === "number" &&
      typeof p.motivo === "string",
  );
}

export async function cadastrarChavesEmLote(
  token: string,
  jogoId: number,
  codigos: string,
): Promise<LoteCadastrado> {
  let resposta: Response;
  try {
    resposta = await fetch(
      `${baseDaApi}/administracao/jogos/${jogoId}/chaves/lote`,
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${token}`,
        },
        body: JSON.stringify({ codigos }),
      },
    );
  } catch {
    throw new ErroDaApi(
      "Não foi possível conectar ao servidor. Verifique sua conexão e tente novamente. Nenhuma chave foi gravada.",
      0,
    );
  }
  const corpo = (await resposta.json().catch(() => null)) as unknown;
  if (!resposta.ok)
    throw new LoteRecusado(
      mensagemDaApi(corpo) ||
        "Não foi possível cadastrar o lote. Nenhuma chave foi gravada.",
      resposta.status,
      problemasDoLote(corpo),
    );
  if (
    !corpo ||
    typeof corpo !== "object" ||
    !("cadastradas" in corpo) ||
    typeof corpo.cadastradas !== "number" ||
    !("chaves_disponiveis" in corpo) ||
    typeof corpo.chaves_disponiveis !== "number"
  )
    throw new ErroDaApi(
      "O servidor retornou uma resposta inválida. Confira o estoque antes de reenviar.",
      0,
    );
  return corpo as LoteCadastrado;
}

export async function listarJogosParaLote(
  signal?: AbortSignal,
): Promise<Jogo[]> {
  const jogos: Jogo[] = [];
  for (let pagina = 1; pagina <= 20; pagina++) {
    let resposta: Response;
    try {
      resposta = await fetch(`${baseDaApi}/jogos?pagina=${pagina}`, { signal });
    } catch {
      throw new ErroDaApi(
        "Não foi possível carregar os jogos. Tente novamente.",
        0,
      );
    }
    const corpo = (await resposta.json().catch(() => null)) as PaginaDeJogos;
    if (!resposta.ok || !corpo || !Array.isArray(corpo.itens))
      throw new ErroDaApi(
        "Não foi possível carregar os jogos. Tente novamente.",
        resposta.status,
      );
    jogos.push(...corpo.itens);
    if (pagina >= corpo.total_paginas) break;
  }
  return jogos;
}

export function guardarSessao(sessao: SessaoCriada): SessaoLocal {
  const local = {
    token: sessao.access_token,
    expiraEm: Date.now() + sessao.expires_in * 1000,
    usuario: sessao.usuario,
  };
  sessionStorage.setItem(CHAVE_DA_SESSAO, JSON.stringify(local));
  return local;
}

export function lerSessao(): SessaoLocal | null {
  try {
    const valor = sessionStorage.getItem(CHAVE_DA_SESSAO);
    if (!valor) return null;
    const sessao = JSON.parse(valor) as SessaoLocal;
    if (!sessao.token || !sessao.usuario || sessao.expiraEm <= Date.now()) {
      encerrarSessao();
      return null;
    }
    return sessao;
  } catch {
    encerrarSessao();
    return null;
  }
}

export function encerrarSessao() {
  sessionStorage.removeItem(CHAVE_DA_SESSAO);
}

export function useConsulta<T>(caminho: string) {
  const [tentativa, setTentativa] = useState(0);
  const chave = `${caminho}:${tentativa}`;
  const [estado, setEstado] = useState<Estado<T>>({
    chave,
    status: "carregando",
  });

  useEffect(() => {
    const controle = new AbortController();
    setEstado({ chave, status: "carregando" });
    fetch(`${baseDaApi}${caminho}`, { signal: controle.signal })
      .then(async (resposta) => {
        if (!resposta.ok) {
          if (!controle.signal.aborted) {
            setEstado({
              chave,
              status: "erro",
              naoEncontrado: resposta.status === 404,
            });
          }
          return;
        }
        const dados = (await resposta.json()) as T;
        if (!controle.signal.aborted)
          setEstado({ chave, status: "pronto", dados });
      })
      .catch(() => {
        if (!controle.signal.aborted)
          setEstado({ chave, status: "erro", naoEncontrado: false });
      });
    return () => controle.abort();
  }, [caminho, chave]);

  return {
    estado:
      estado.chave === chave
        ? estado
        : ({ chave, status: "carregando" } as Estado<T>),
    tentarNovamente: () => setTentativa((valor) => valor + 1),
  };
}

export function precoEmReais(preco: string) {
  // A API devolve decimal com duas casas. BigInt mantém centavos em subtotais
  // grandes, sem converter o valor monetário inteiro em ponto flutuante.
  const [reais, centavos = "00"] = preco.split(".");
  return new Intl.NumberFormat("pt-BR", { style: "currency", currency: "BRL" })
    .formatToParts(BigInt(reais))
    .map((parte) =>
      parte.type === "fraction" ? centavos.padEnd(2, "0") : parte.value,
    )
    .join("");
}

export interface ChaveNaBiblioteca {
  codigo: string;
  pedido_id: number;
  entregue_em: string;
}

export interface JogoNaBiblioteca {
  jogo_id: number;
  slug: string;
  nome: string;
  capa_url: string | null;
  chaves: ChaveNaBiblioteca[];
}

export interface BibliotecaConsultada {
  total_chaves: number;
  jogos: JogoNaBiblioteca[];
}

const ehData = (valor: unknown): valor is string =>
  typeof valor === "string" &&
  /^\d{4}-\d{2}-\d{2}T/.test(valor) &&
  Number.isFinite(Date.parse(valor));

function bibliotecaValida(corpo: unknown): corpo is BibliotecaConsultada {
  if (!corpo || typeof corpo !== "object") return false;
  const dados = corpo as Partial<BibliotecaConsultada>;
  if (
    !Number.isSafeInteger(dados.total_chaves) ||
    Number(dados.total_chaves) < 0 ||
    !Array.isArray(dados.jogos)
  )
    return false;
  const jogosValidos = dados.jogos.every(
    (jogo) =>
      jogo &&
      ehIdentificador(jogo.jogo_id) &&
      typeof jogo.slug === "string" &&
      typeof jogo.nome === "string" &&
      jogo.nome.trim() !== "" &&
      (jogo.capa_url === null || typeof jogo.capa_url === "string") &&
      Array.isArray(jogo.chaves) &&
      jogo.chaves.length > 0 &&
      jogo.chaves.every(
        (chave) =>
          chave &&
          typeof chave.codigo === "string" &&
          chave.codigo.trim() !== "" &&
          ehIdentificador(chave.pedido_id) &&
          ehData(chave.entregue_em),
      ),
  );
  if (!jogosValidos) return false;
  const codigos = dados.jogos.flatMap((jogo) =>
    jogo.chaves.map((chave) => chave.codigo),
  );
  // O total precisa bater com as chaves recebidas e nenhum código pode se repetir.
  return (
    codigos.length === dados.total_chaves &&
    new Set(codigos).size === codigos.length &&
    new Set(dados.jogos.map((jogo) => jogo.jogo_id)).size === dados.jogos.length
  );
}

export async function consultarBiblioteca(
  token: string,
  signal?: AbortSignal,
): Promise<BibliotecaConsultada> {
  const corpo = await consultarRecursoAutenticado(
    token,
    "/biblioteca",
    "Não foi possível carregar sua biblioteca.",
    signal,
  );
  if (!bibliotecaValida(corpo))
    throw new ErroDaApi(
      "O servidor retornou uma biblioteca inválida. Tente novamente.",
      0,
    );
  return corpo;
}
