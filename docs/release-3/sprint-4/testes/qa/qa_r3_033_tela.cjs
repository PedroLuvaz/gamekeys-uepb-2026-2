// QA-R3-033 (parte de tela): a web publicada na homologação carrega o catálogo, busca,
// entra com uma conta de QA e mostra biblioteca e histórico. Uso: node qa_r3_033_tela.cjs <pasta>
const { chromium } = require("playwright");
const W = process.env.WEB || "https://gamekeys-web.vercel.app", OUT = process.argv[2], r = [];
const ok = (n, c, d = "") => r.push(`${c ? "APROVADO" : "FALHOU  "} | ${n}${d ? ` | ${d}` : ""}`);
const px = process.env.HTTPS_PROXY || process.env.https_proxy;
(async () => {
  const browser = await chromium.launch(px ? { proxy: { server: px } } : {});
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 }, ignoreHTTPSErrors: false });
  const p = await ctx.newPage();
  await p.goto(W); await p.waitForSelector('[data-cy="jogo"]', { timeout: 30000 });
  ok("Catálogo publicado carrega", (await p.locator('[data-cy="jogo"]').count()) > 0);
  const f = p.locator('[data-cy="filtros-catalogo"]');
  await f.locator('input[type="search"]').fill("LAMINA"); await f.locator('button[type="submit"]').click();
  await p.waitForTimeout(2500);
  const j = await p.locator('[data-cy="jogo"]').allInnerTexts();
  ok("Busca 'LAMINA' na tela publicada", j.length === 1 && j[0].includes("Lâmina do Sertão"));
  await p.screenshot({ path: `${OUT}/qa033-busca.png` });
  const email = `qa-smoke-tela-${Date.now()}@example.com`, senha = "SenhaForte#2026";
  const cad = await ctx.request.post(`${W}/api/clientes`, { data: { nome: "QA Smoke Tela", email, senha, data_nascimento: "1995-05-05" } });
  await p.goto(`${W}/login`); await p.fill('input[name="email"]', email); await p.fill('input[name="senha"]', senha);
  await p.click('[data-cy="enviar-login"]'); await p.waitForURL((u) => !u.pathname.startsWith("/login"), { timeout: 30000 });
  ok("Cadastro e login pela web publicada", [200, 201].includes(cad.status()));
  await p.goto(`${W}/biblioteca`); await p.waitForSelector('[data-cy="biblioteca-vazia"]', { timeout: 30000 });
  ok("Biblioteca vazia com convite ao catálogo", await p.locator('[data-cy="biblioteca-convite"]').isVisible());
  await p.goto(`${W}/pedidos`); await p.waitForSelector('[data-cy="historico-vazio"]', { timeout: 30000 });
  ok("Histórico vazio em português", /ainda não fez pedidos/i.test(await p.locator('[data-cy="historico-vazio"]').innerText()));
  await p.goto(`${W}/administracao`); await p.waitForSelector('[data-cy="administracao-negada"]', { timeout: 30000 });
  ok("Cliente vê 'Acesso restrito' na administração", true);
  await p.screenshot({ path: `${OUT}/qa033-acesso-restrito.png` });
  await browser.close(); console.log(r.join("\n"));
  if (r.some((l) => l.startsWith("FALHOU"))) process.exitCode = 1;
})().catch((e) => { console.error(e.message); console.log(r.join("\n")); process.exit(1); });
