// Q-06 (QA-R3-034 da Sprint 5): mensagens da tela de administração de jogos (GK-199, PR #108)
// quando a API falha. As falhas são simuladas no navegador (page.route), sem mexer no banco.
// Uso: node qa_q06_jogos_admin.cjs <url-do-site> <dados.json> <pasta-de-saida>
const { chromium } = require("playwright");
const fs = require("fs");

const [, , SITE, DADOS, SAIDA] = process.argv;
const dados = JSON.parse(fs.readFileSync(DADOS, "utf8"));
const TECNICO = /error|fetch|undefined|null|exception|traceback|status \d|\b5\d\d\b|json/i;
const resultado = { site: SITE, data: new Date().toISOString(), casos: [] };

function registrar(cenario, mensagem, extra = {}) {
  const ok = !!mensagem && !TECNICO.test(mensagem) && (extra.ok ?? true);
  resultado.casos.push({ cenario, mensagem, aprovado: ok, ...extra });
  console.log(`${ok ? "OK  " : "FALHA"} ${cenario} | ${mensagem} ${Object.keys(extra).length ? JSON.stringify(extra) : ""}`);
}

const falhaDeRede = (rota) => rota.abort("internetdisconnected");
const resposta = (status, detail) => (rota) =>
  rota.fulfill({ status, contentType: "application/json", body: JSON.stringify({ detail }) });

async function entrar(p) {
  await p.goto(SITE + "/login");
  await p.fill("[data-cy=formulario-login] input[name=email]", dados.contas.admin.email);
  await p.fill("[data-cy=formulario-login] input[name=senha]", dados.contas.admin.senha);
  await p.click("[data-cy=enviar-login]");
  await p.waitForURL((u) => !u.pathname.startsWith("/login"));
}

async function texto(loc) {
  await loc.first().waitFor({ timeout: 10000 });
  return (await loc.first().innerText()).replace(/\s*\n\s*/g, " | ").trim();
}

async function abrirFormulario(p) {
  await p.getByRole("button", { name: "Novo jogo" }).click();
  await p.waitForSelector("[data-cy=formulario-jogo-admin]");
  const cat = await p
    .locator("[data-cy=formulario-jogo-admin] select[name=categoria_id] option:not([disabled])")
    .first()
    .getAttribute("value");
  const f = p.locator("[data-cy=formulario-jogo-admin]");
  await f.locator("[name=nome]").fill("Jogo QA Q-06");
  await f.locator("[name=slug]").fill("jogo-qa-q06-" + Date.now());
  await f.locator("[name=descricao]").fill("Teste de mensagens.");
  await f.locator("[name=categoria_id]").selectOption(cat);
  await f.locator("[name=plataforma]").fill("PC");
  await f.locator("[name=preco]").fill("10,00");
  await f.locator("[name=classificacao]").selectOption("L");
}

const alertaDoForm = (p) => p.locator("[data-cy=formulario-jogo-admin] [role=alert]");

(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1366, height: 900 } });
  const p = await ctx.newPage();
  await entrar(p);
  const LISTA = "**/api/administracao/jogos?pagina=*";

  // 1. Listagem sem conexão, com tentar de novo.
  await p.route(LISTA, falhaDeRede);
  await p.goto(SITE + "/administracao");
  const m1 = await texto(p.locator(".gestao-jogos-listagem [role=alert]"));
  await p.unroute(LISTA);
  await p.locator(".gestao-jogos-listagem").getByRole("button", { name: "Tentar novamente" }).click();
  await p.waitForSelector("[data-cy=jogo-admin]");
  registrar("listagem sem conexão; 'Tentar novamente' recarrega", m1, { recarregou: true });
  await p.route(LISTA, falhaDeRede);
  await p.reload();
  await p.locator(".gestao-jogos-listagem [role=alert]").waitFor();
  await p.screenshot({ path: `${SAIDA}/q06-listagem-sem-conexao.png` });
  await p.unroute(LISTA);

  // 2. Listagem com o banco fora (503 da API).
  await p.route(LISTA, resposta(503, "Administração de jogos indisponível. Tente novamente."));
  await p.reload();
  registrar("listagem com 503 da API", await texto(p.locator(".gestao-jogos-listagem [role=alert]")));
  await p.unroute(LISTA);
  await p.reload();
  await p.waitForSelector("[data-cy=jogo-admin]");

  // 3. Categorias indisponíveis ao abrir o formulário.
  const CAT = "**/api/administracao/categorias";
  await p.route(CAT, falhaDeRede);
  await p.getByRole("button", { name: "Novo jogo" }).click();
  const m3 = await texto(p.locator(".gestao-jogos-painel [role=alert]"));
  await p.unroute(CAT);
  await p.locator(".gestao-jogos-painel").getByRole("button", { name: "Tentar novamente" }).click();
  await p.waitForSelector("[data-cy=formulario-jogo-admin]");
  registrar("categorias sem conexão; 'Tentar novamente' abre o formulário", m3, { recarregou: true });
  await p.locator(".gestao-jogos-painel").getByRole("button", { name: "Cancelar" }).click();

  // 4 a 6. Cadastro: sem conexão, 503 e 422 da API; campos preservados.
  const SALVAR = "**/api/administracao/jogos";
  for (const [cenario, tratador] of [
    ["cadastro sem conexão", falhaDeRede],
    ["cadastro com 503 da API", resposta(503, "Administração de jogos indisponível. Tente novamente.")],
    ["cadastro com 422 da API (formato do FastAPI)", resposta(422, [{ loc: ["body", "preco"], msg: "Revise os dados informados.", type: "decimal_parsing" }])],
  ]) {
    await abrirFormulario(p);
    await p.route(SALVAR, (rota) => (rota.request().method() === "POST" ? tratador(rota) : rota.continue()));
    await p.locator("[data-cy=formulario-jogo-admin] button[type=submit]").click();
    const m = await texto(alertaDoForm(p));
    const nome = await p.locator("[data-cy=formulario-jogo-admin] [name=nome]").inputValue();
    registrar(cenario, m, { camposPreservados: nome === "Jogo QA Q-06", ok: nome === "Jogo QA Q-06" });
    if (cenario === "cadastro sem conexão") await p.screenshot({ path: `${SAIDA}/q06-cadastro-sem-conexao.png` });
    await p.unroute(SALVAR);
    await p.locator("[data-cy=formulario-jogo-admin]").getByRole("button", { name: "Cancelar" }).click();
  }

  // 7. Desativação com 503.
  const nomeAlvo = (await p.locator("[data-cy=jogo-admin] h3").nth(1).innerText()).trim();
  const DEL = "**/api/administracao/jogos/*";
  await p.route(DEL, (rota) =>
    rota.request().method() === "DELETE"
      ? resposta(503, "Administração de jogos indisponível. Tente novamente.")(rota)
      : rota.continue(),
  );
  await p.getByRole("button", { name: `Desativar ${nomeAlvo}` }).click();
  await p.getByRole("button", { name: "Confirmar desativação" }).click();
  const m7 = await texto(p.locator(".gestao-jogos-painel [role=alert]"));
  registrar("desativação com 503 da API (jogo segue ativo)", m7);
  await p.unroute(DEL);
  await p.locator(".gestao-jogos-painel").getByRole("button", { name: "Cancelar" }).click();

  // 8. Perfil rebaixado durante o uso (403 ao salvar) leva ao acesso negado.
  await abrirFormulario(p);
  await p.route(SALVAR, (rota) =>
    rota.request().method() === "POST" ? resposta(403, "Esta área é exclusiva de administradores.")(rota) : rota.continue(),
  );
  await p.route("**/api/administracao", resposta(403, "Esta área é exclusiva de administradores."));
  await p.locator("[data-cy=formulario-jogo-admin] button[type=submit]").click();
  registrar("perfil rebaixado ao salvar (403)", await texto(p.locator("[data-cy=administracao-negada]")));
  await p.unrouteAll({ behavior: "ignoreErrors" });

  // 9. Sessão vencida ao salvar (401) volta ao login com aviso.
  await p.goto(SITE + "/administracao");
  await p.waitForSelector("[data-cy=jogo-admin]");
  await abrirFormulario(p);
  await p.route(SALVAR, (rota) =>
    rota.request().method() === "POST" ? resposta(401, "Sessão expirada. Entre novamente.")(rota) : rota.continue(),
  );
  await p.locator("[data-cy=formulario-jogo-admin] button[type=submit]").click();
  await p.waitForURL(/\/login/, { timeout: 10000 });
  registrar("sessão vencida ao salvar (401)", await texto(p.locator("[data-cy=sessao-expirada]")), { url: p.url().replace(SITE, "") });
  await p.screenshot({ path: `${SAIDA}/q06-sessao-expirada.png` });

  resultado.aprovados = resultado.casos.filter((c) => c.aprovado).length;
  resultado.total = resultado.casos.length;
  fs.writeFileSync(`${SAIDA}/Q-06-jogos-admin.json`, JSON.stringify(resultado, null, 2));
  console.log(`${resultado.aprovados}/${resultado.total}`);
  await b.close();
})().catch((e) => {
  console.error("ERRO", e.message);
  process.exit(1);
});
