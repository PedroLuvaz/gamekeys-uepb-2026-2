// QA independente da GK-199 (interface da GK-21, PR #108): casos QA-R3-035 a 038 na tela.
// Uso: python qa_gk199_preparar.py dados.json (banco e API locais), depois
// node qa_gk199_tela.cjs <url-do-site> <dados.json> <pasta-de-saida>
const { chromium } = require("playwright");
const fs = require("fs");

const [, , SITE, DADOS, SAIDA] = process.argv;
const dados = JSON.parse(fs.readFileSync(DADOS, "utf8"));
const resultado = { site: SITE, data: new Date().toISOString(), casos: {} };
const marca = dados.marca;

function registrar(caso, nome, ok, detalhe) {
  resultado.casos[caso] = resultado.casos[caso] || [];
  resultado.casos[caso].push({ verificacao: nome, aprovado: !!ok, detalhe });
  console.log(`${ok ? "OK  " : "FALHA"} ${caso} | ${nome}${detalhe ? " | " + JSON.stringify(detalhe) : ""}`);
}

async function entrar(pagina, conta) {
  await pagina.goto(SITE + "/login");
  await pagina.fill('[data-cy=formulario-login] input[name=email]', conta.email);
  await pagina.fill('[data-cy=formulario-login] input[name=senha]', conta.senha);
  await pagina.click("[data-cy=enviar-login]");
  await pagina.waitForURL((u) => !u.pathname.startsWith("/login"), { timeout: 10000 });
}

async function api(pagina, caminho) {
  return pagina.evaluate(async (c) => {
    const r = await fetch("/api" + c);
    return { status: r.status, corpo: await r.json().catch(() => null) };
  }, caminho);
}

async function preencher(pagina, campos) {
  const f = pagina.locator("[data-cy=formulario-jogo-admin]");
  for (const [nome, valor] of Object.entries(campos)) {
    const campo = f.locator(`[name=${nome}]`);
    if ((await campo.evaluate((e) => e.tagName)) === "SELECT") await campo.selectOption(valor);
    else await campo.fill(valor);
  }
}

async function alerta(pagina) {
  const a = pagina.locator("[data-cy=formulario-jogo-admin] [role=alert]");
  return (await a.count()) ? (await a.innerText()).trim() : null;
}

(async () => {
  const navegador = await chromium.launch();
  const ctx = await navegador.newContext({ viewport: { width: 1366, height: 900 } });
  const p = await ctx.newPage();
  const erros = [];
  p.on("pageerror", (e) => erros.push(String(e)));

  await entrar(p, dados.contas.admin);
  await p.goto(SITE + "/administracao");
  await p.waitForSelector("[data-cy=jogo-admin]", { timeout: 15000 });
  const linhas = await p.locator("[data-cy=jogo-admin]").count();
  registrar("035", "listagem administrativa carrega com estoque e situação", linhas > 0, {
    linhas,
    primeira: (await p.locator("[data-cy=jogo-admin]").first().innerText()).replace(/\n/g, " | "),
  });
  await p.screenshot({ path: `${SAIDA}/gk199-listagem.png` });

  // QA-R3-036: dados inválidos pela tela.
  await p.getByRole("button", { name: "Novo jogo" }).click();
  await p.waitForSelector("[data-cy=formulario-jogo-admin]");
  const categoria = await p
    .locator("[data-cy=formulario-jogo-admin] select[name=categoria_id] option:not([disabled])")
    .first()
    .getAttribute("value");
  const enviar = () => p.locator("[data-cy=formulario-jogo-admin] button[type=submit]").click();
  await enviar();
  registrar("036", "vazio: avisa sem chamar a API", (await alerta(p)) === "Preencha os campos obrigatórios.", await alerta(p));
  const validos = {
    nome: `AAA QA Tela ${marca}`,
    slug: `aaa-qa-tela-${marca}`,
    descricao: "Jogo cadastrado pelo QA na tela da GK-199.",
    categoria_id: categoria,
    plataforma: "PC",
    preco: "59,90",
    classificacao: "14",
  };
  for (const [rotulo, mudanca, esperado] of [
    ["slug inválido", { slug: "Jogo QA" }, "Use letras minúsculas sem acento, números e hífens no endereço do jogo."],
    ["preço negativo", { preco: "-1" }, "Informe um preço válido, com até duas casas decimais."],
    ["preço com 3 casas", { preco: "10,123" }, "Informe um preço válido, com até duas casas decimais."],
    ["capa sem http", { capa_url: "ftp://capa" }, "Informe um endereço de capa que comece com http:// ou https://."],
  ]) {
    await preencher(p, { ...validos, capa_url: "", ...mudanca });
    await enviar();
    registrar("036", rotulo, (await alerta(p)) === esperado, await alerta(p));
  }
  const nomeLongo = await p.locator("[data-cy=formulario-jogo-admin] [name=nome]").getAttribute("maxlength");
  registrar("036", "nome limitado a 150 caracteres no campo (O-1 não aparece na tela)", nomeLongo === "150", { maxlength: nomeLongo });
  // Slug repetido vindo da API (409) mantém os campos preenchidos.
  const slugExistente = (await api(p, "/jogos/1")).corpo.slug;
  await preencher(p, { ...validos, capa_url: "", slug: slugExistente });
  await enviar();
  await p.waitForTimeout(800);
  const nomeMantido = await p.locator("[data-cy=formulario-jogo-admin] [name=nome]").inputValue();
  registrar("036", "slug repetido (409): mensagem e campos mantidos", (await alerta(p)) === "Já existe um jogo com esse slug." && nomeMantido === validos.nome, {
    alerta: await alerta(p),
    nomeMantido,
  });
  const antes = (await api(p, `/jogos?busca=${encodeURIComponent(validos.nome)}`)).corpo.total;
  registrar("036", "nada gravado pelos envios inválidos", antes === 0, { encontrados: antes });
  await p.screenshot({ path: `${SAIDA}/gk199-erro.png` });

  // QA-R3-035: cadastro válido pela tela.
  await preencher(p, { ...validos, capa_url: "" });
  await enviar();
  await p.getByText("Jogo cadastrado.").waitFor({ timeout: 10000 });
  const linhaNova = p.locator("[data-cy=jogo-admin]", { hasText: validos.nome });
  await linhaNova.waitFor();
  registrar("035", "cadastro pela tela: mensagem e linha nova", true, (await linhaNova.innerText()).replace(/\n/g, " | "));
  const busca = (await api(p, `/jogos?busca=${encodeURIComponent(validos.nome)}`)).corpo;
  const idNovo = busca.itens[0] && busca.itens[0].id;
  const detalhe = (await api(p, `/jogos/${idNovo}`)).corpo;
  registrar("035", "aparece no catálogo público com preço, plataforma e classificação", busca.total === 1 && detalhe.preco === "59.90" && detalhe.plataforma === "PC" && detalhe.classificacao === "14", detalhe);
  const pub = await ctx.newPage();
  await pub.goto(`${SITE}/jogos/${idNovo}`);
  await pub.getByText(validos.nome).first().waitFor({ timeout: 10000 });
  registrar("035", "página pública do jogo abre", true, { url: `/jogos/${idNovo}` });
  await pub.screenshot({ path: `${SAIDA}/gk199-catalogo-publico.png` });
  await pub.close();

  // QA-R3-037: edição de preço pela tela.
  await p.getByRole("button", { name: `Editar ${validos.nome}` }).click();
  await p.waitForSelector("[data-cy=formulario-jogo-admin]");
  const precoCarregado = await p.locator("[data-cy=formulario-jogo-admin] [name=preco]").inputValue();
  await preencher(p, { preco: "79,90" });
  await enviar();
  await p.getByText("Alterações salvas.").waitFor({ timeout: 10000 });
  const linhaEditada = (await p.locator("[data-cy=jogo-admin]", { hasText: validos.nome }).innerText()).replace(/\n/g, " | ");
  const precoPublico = (await api(p, `/jogos/${idNovo}`)).corpo.preco;
  registrar("037", "edição de preço refletida na listagem e no catálogo", /79,90/.test(linhaEditada) && precoPublico === "79.90", { precoCarregado, linhaEditada, precoPublico });

  // QA-R3-038: desativar jogo com pedido, com confirmação.
  const nomePedido = dados.jogo_com_pedido.nome;
  await p.getByRole("button", { name: `Desativar ${nomePedido}` }).click();
  const textoPainel = await p.locator(".gestao-jogos-painel").innerText();
  await p.getByRole("button", { name: "Cancelar" }).click();
  const aindaAtivo = (await api(p, `/jogos/${dados.jogo_com_pedido.id}`)).status === 200;
  registrar("038", "cancelar a confirmação não desativa", aindaAtivo, { painel: textoPainel.replace(/\n/g, " | ") });
  await p.getByRole("button", { name: `Desativar ${nomePedido}` }).click();
  await p.screenshot({ path: `${SAIDA}/gk199-confirmacao.png` });
  await p.getByRole("button", { name: "Confirmar desativação" }).click();
  await p.getByText("Jogo desativado.").waitFor({ timeout: 10000 });
  const linhaInativa = p.locator("[data-cy=jogo-admin]", { hasText: nomePedido });
  const textoInativa = (await linhaInativa.innerText()).replace(/\n/g, " | ");
  const semBotao = (await linhaInativa.getByRole("button", { name: `Desativar ${nomePedido}` }).count()) === 0;
  const publico = (await api(p, `/jogos/${dados.jogo_com_pedido.id}`)).status;
  registrar("038", "fica Inativo na administração, sem botão de desativar, e sai do catálogo (404)", /Inativo/.test(textoInativa) && semBotao && publico === 404, { textoInativa, publico });
  await p.screenshot({ path: `${SAIDA}/gk199-desativado.png` });

  // O comprador continua vendo pedido e chave.
  const ctxCliente = await navegador.newContext({ viewport: { width: 1366, height: 900 } });
  const c = await ctxCliente.newPage();
  await entrar(c, dados.contas.cliente);
  await c.goto(SITE + "/biblioteca");
  await c.getByText(dados.chave_comprada).first().waitFor({ timeout: 10000 });
  registrar("038", "biblioteca do comprador mantém a chave do jogo desativado", true, { chave: "visível" });
  await c.goto(`${SITE}/pedidos/${dados.pedido_id}`);
  await c.getByText(nomePedido).first().waitFor({ timeout: 10000 });
  registrar("038", "pedido do comprador continua com o jogo", true);
  await c.screenshot({ path: `${SAIDA}/gk199-pedido-comprador.png` });

  // GK-50 na tela: cliente recebe acesso negado.
  await c.goto(SITE + "/administracao");
  const negado = await c.locator("[data-cy=administracao-negada]").innerText({ timeout: 10000 });
  registrar("040", "cliente vê acesso negado na tela", /exclusiva de administradores/.test(negado), negado.replace(/\n/g, " | "));
  await ctxCliente.close();

  // Sessão inválida volta ao login.
  await p.evaluate(() => {
    const s = JSON.parse(sessionStorage.getItem("gamekeys.sessao"));
    s.token = s.token ? s.token.slice(0, -4) + "AAAA" : s.token;
    if (s.access_token) s.access_token = s.access_token.slice(0, -4) + "AAAA";
    sessionStorage.setItem("gamekeys.sessao", JSON.stringify(s));
  });
  await p.goto(SITE + "/administracao");
  await p.waitForURL(/\/login/, { timeout: 10000 }).catch(() => {});
  registrar("039", "token adulterado leva de volta ao login", /\/login/.test(p.url()), { url: p.url().replace(SITE, "") });

  // Celular.
  const ctxCel = await navegador.newContext({ viewport: { width: 360, height: 800 }, isMobile: true, hasTouch: true });
  const m = await ctxCel.newPage();
  await entrar(m, dados.contas.admin);
  await m.goto(SITE + "/administracao");
  await m.waitForSelector("[data-cy=jogo-admin]");
  await m.getByRole("button", { name: "Novo jogo" }).click();
  await m.waitForSelector("[data-cy=formulario-jogo-admin]");
  const rolagem = await m.evaluate(() => document.documentElement.scrollWidth > window.innerWidth);
  registrar("035", "celular 360 px: listagem e formulário sem rolagem horizontal", !rolagem);
  await m.screenshot({ path: `${SAIDA}/gk199-celular.png`, fullPage: true });
  await ctxCel.close();

  registrar("geral", "sem erros de JavaScript na página", erros.length === 0, erros.slice(0, 3));
  resultado.aprovados = Object.values(resultado.casos).flat().filter((v) => v.aprovado).length;
  resultado.total = Object.values(resultado.casos).flat().length;
  fs.writeFileSync(`${SAIDA}/GK-199-tela.json`, JSON.stringify(resultado, null, 2));
  console.log(`${resultado.aprovados}/${resultado.total}`);
  await navegador.close();
})().catch((e) => {
  console.error("ERRO", e.message);
  process.exit(1);
});
