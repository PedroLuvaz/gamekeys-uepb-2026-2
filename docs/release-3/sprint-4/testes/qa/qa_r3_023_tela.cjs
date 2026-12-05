// QA-R3-023 (GK-49/GK-70): troca manual de id na URL do front, executada pelo QA em 05/12/2026 na main 225d61d.
// Usa o Playwright do ambiente (não é dependência do projeto). Pré-requisitos: API da main em 127.0.0.1:8000
// com DATABASE_URL do gamekeys_teste local e front (Vite) em 127.0.0.1:5173.
// Uso: node qa_r3_023_tela.cjs <pasta-das-capturas>

const { chromium } = require("playwright");
const B = "http://127.0.0.1:5173", OUT = process.argv[2]; const r = []; const ok = (n, c) => r.push(`${c ? "APROVADO" : "FALHOU"} | ${n}`);
const senha = "SenhaForte#2026";
async function conta(browser, nome) {
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } }); const page = await ctx.newPage();
  const email = `qa023-${nome}-${Date.now()}@example.com`;
  await ctx.request.post(`${B}/api/clientes`, { data: { nome: `QA ${nome}`, email, senha, data_nascimento: "1995-05-05" } });
  await page.goto(`${B}/login`); await page.fill('input[name="email"]', email); await page.fill('input[name="senha"]', senha);
  await page.click('[data-cy="enviar-login"]'); await page.waitForURL((u) => !u.pathname.startsWith("/login"));
  return { ctx, page };
}
async function comprar(page) {
  await page.goto(`${B}/jogos/19`); await page.click('[data-cy="adicionar-carrinho"]'); await page.waitForSelector('[data-cy="resultado-carrinho"]');
  await page.goto(`${B}/carrinho`); await page.click('[data-cy="finalizar-compra"]'); await page.waitForURL(/\/pedidos\/\d+$/);
  await page.click('[data-cy="confirmar-pagamento"]'); const codigo = (await page.locator('[data-cy="chave-entregue"] code').first().innerText()).trim();
  return { pedido: page.url().split("/").pop(), codigo };
}
(async () => {
  const browser = await chromium.launch();
  const a = await conta(browser, "A"), b = await conta(browser, "B");
  const compraB = await comprar(b.page);
  const compraA = await comprar(a.page);
  // A troca o id do pedido na URL para o pedido de B
  await a.page.goto(`${B}/pedidos/${compraB.pedido}`); await a.page.waitForTimeout(1200);
  const txt = await a.page.locator("main").innerText();
  ok(`A abre /pedidos/${compraB.pedido} (de B): mensagem de não encontrado e nada de B`, /não encontrado|não foi encontrado/i.test(txt) && !txt.includes(compraB.codigo));
  await a.page.screenshot({ path: `${OUT}/qa023-pedido-alheio.png` });
  // Biblioteca de A com ids de B na URL
  await a.page.goto(`${B}/biblioteca?usuario_id=1&pedido_id=${compraB.pedido}`); await a.page.waitForSelector('[data-cy="biblioteca-chave"]');
  const bib = await a.page.locator("main").innerText();
  ok("A abre /biblioteca com ids de B na URL: só a chave de A", bib.includes(compraA.codigo) && !bib.includes(compraB.codigo) && (await a.page.locator('[data-cy="biblioteca-chave"]').count()) === 1);
  // Histórico de A com usuario_id na URL
  await a.page.goto(`${B}/pedidos?usuario_id=1&cliente_id=1`); await a.page.waitForSelector('[data-cy="historico-pedido"]');
  ok("A abre /pedidos com ids na URL: só o próprio pedido", (await a.page.locator('[data-cy="historico-pedido"]').count()) === 1 && (await a.page.locator('[data-cy="historico-pedido"]').first().innerText()).includes(compraA.pedido));
  // B continua vendo o próprio pedido
  await b.page.goto(`${B}/pedidos/${compraB.pedido}`); await b.page.waitForSelector('[data-cy="chave-entregue"]');
  ok("B continua vendo o próprio pedido e a chave", (await b.page.locator('[data-cy="chave-entregue"] code').first().innerText()).trim() === compraB.codigo);
  await browser.close(); console.log(r.join("\n"));
})().catch((e) => { console.error(e.message); console.log(r.join("\n")); process.exit(1); });
