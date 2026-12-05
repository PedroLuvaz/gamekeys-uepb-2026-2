// QA-R3-021 (GK-19), parte de tela: execução independente do QA em 03/12/2026 (noite).
// Usa o Playwright do ambiente (não é dependência do projeto). Pré-requisitos: API da main
// em 127.0.0.1:8001 com DATABASE_URL do gamekeys_teste local, front da main em 127.0.0.1:5174
// (GAMEKEYS_PROXY_API=http://127.0.0.1:8001) e psql no PATH.
// Uso: node qa_r3_021_tela.cjs <pasta-das-capturas> <DATABASE_URL>

const { chromium } = require("playwright");
const { execSync } = require("child_process");
const OUT = process.argv[2], B = "http://127.0.0.1:5174", DB = process.argv[3];
const r = []; const ok = (n, c) => r.push(`${c ? "APROVADO" : "FALHOU"} | ${n}`);
const senha = "SenhaForte#2026", ts = Date.now();
const cli = `qa021-cliente-${ts}@example.com`, adm = `qa021-admin-${ts}@example.com`;
async function cadastrar(req, email, nome) {
  const s = await req.post(`${B}/api/clientes`, { data: { nome, email, senha, data_nascimento: "1995-05-05" } });
  if (![200, 201].includes(s.status())) throw new Error(`cadastro ${s.status()} ${await s.text()}`);
}
async function entrar(page, email) {
  await page.goto(`${B}/login`);
  await page.fill('input[name="email"]', email);
  await page.fill('input[name="senha"]', senha);
  await page.click('[data-cy="enviar-login"]');
  await page.waitForURL((u) => !u.pathname.startsWith("/login"));
}
(async () => {
  const browser = await chromium.launch();
  const ctx0 = await browser.newContext(); await cadastrar(ctx0.request, cli, "QA Cliente 021"); await cadastrar(ctx0.request, adm, "QA Admin 021"); await ctx0.close();
  execSync(`psql "${DB}" -qtAc "update core.usuarios set perfil='administrador' where email='${adm}'"`);
  // 1. visitante: URL direta
  let ctx = await browser.newContext({ viewport: { width: 1280, height: 800 } }), page = await ctx.newPage();
  let chamadas = 0; page.on("request", (q) => { if (q.url().includes("/api/administracao")) chamadas++; });
  await page.goto(`${B}/administracao`); await page.waitForURL(/\/login/);
  ok("visitante na URL direta vai ao login com retorno=/administracao, sem chamar a API", page.url().includes("retorno=%2Fadministracao") && chamadas === 0);
  await ctx.close();
  // 2. cliente: menu e URL direta
  ctx = await browser.newContext({ viewport: { width: 1280, height: 800 } }); page = await ctx.newPage();
  await entrar(page, cli);
  ok("cliente não vê o menu Administração", (await page.locator('[data-cy="menu-administracao"]').count()) === 0);
  const resp = page.waitForResponse((x) => x.url().includes("/api/administracao"));
  await page.goto(`${B}/administracao`);
  const st = (await resp).status();
  await page.waitForSelector('[data-cy="administracao-negada"]');
  ok(`cliente na URL direta recebe recusa (API ${st}) e nenhum dado administrativo`, st === 403 && (await page.locator('[data-cy="administracao-autorizada"]').count()) === 0);
  await page.screenshot({ path: `${OUT}/qa021-cliente-negado.png` });
  // 3. cliente com sessão local adulterada para administrador
  await page.evaluate(() => { const s = JSON.parse(sessionStorage.getItem("gamekeys.sessao")); s.usuario.perfil = "administrador"; sessionStorage.setItem("gamekeys.sessao", JSON.stringify(s)); });
  await page.reload();
  await page.waitForSelector('[data-cy="administracao-negada"]');
  ok("sessão local adulterada (perfil=administrador) continua recusada pelo servidor", (await page.locator('[data-cy="administracao-autorizada"]').count()) === 0);
  await page.screenshot({ path: `${OUT}/qa021-sessao-adulterada.png` });
  await ctx.close();
  // 4. administrador real
  ctx = await browser.newContext({ viewport: { width: 1280, height: 800 } }); page = await ctx.newPage();
  await entrar(page, adm);
  await page.waitForSelector('[data-cy="menu-administracao"]');
  await page.click('[data-cy="menu-administracao"]');
  await page.waitForSelector('[data-cy="administracao-autorizada"]');
  ok("administrador ativo vê o menu e a área autorizada", (await page.locator('[data-cy="administracao-autorizada"]').innerText()).includes("QA Admin 021"));
  await page.screenshot({ path: `${OUT}/qa021-admin-autorizado.png` });
  // 5. perfil rebaixado no banco durante a sessão
  execSync(`psql "${DB}" -qtAc "update core.usuarios set perfil='cliente' where email='${adm}'"`);
  await page.reload();
  await page.waitForSelector('[data-cy="administracao-negada"]');
  ok("perfil rebaixado no banco: mesma sessão passa a ser recusada", true);
  await ctx.close();
  // 6. token expirado/adulterado na tela
  ctx = await browser.newContext(); page = await ctx.newPage();
  await page.addInitScript(() => { sessionStorage.setItem("gamekeys.sessao", JSON.stringify({ token: "token.adulterado.x", expiraEm: Date.now() + 3600000, usuario: { id: 1, nome: "X", email: "x@x.com", data_nascimento: "1990-01-01", perfil: "administrador" } })); });
  await page.goto(`${B}/administracao`); await page.waitForURL(/\/login/);
  ok("token adulterado na sessão local volta ao login (expirada) com retorno", page.url().includes("expirada=1") && page.url().includes("retorno=%2Fadministracao"));
  await ctx.close();
  await browser.close();
  console.log(r.join("\n"));
})().catch((e) => { console.error(e.message); console.log(r.join("\n")); process.exit(1); });
