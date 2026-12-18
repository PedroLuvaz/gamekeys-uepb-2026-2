// QA-R3-050 (GK-189): reprodução do checkout no celular até "Confirmar pagamento", na homologação.
// Não paga: depois de medir, cancela o pedido e devolve a chave ao estoque.
// Uso: node qa_gk189_mobile.cjs <pasta>   (variável WEB opcional)
const { chromium, devices } = require("playwright");
const W = process.env.WEB || "https://gamekeys-web.vercel.app", OUT = process.argv[2];
const px = process.env.HTTPS_PROXY || process.env.https_proxy;
const senha = "SenhaForte#2026";
const res = [];
(async () => {
  const b = await chromium.launch(px ? { proxy: { server: px } } : {});
  for (const [nome, cfg] of [["Android 360x800", { viewport: { width: 360, height: 800 }, isMobile: true, hasTouch: true, deviceScaleFactor: 3 }], ["Pixel 7", devices["Pixel 7"]], ["iPhone 13", devices["iPhone 13"]]]) {
    const ctx = await b.newContext(cfg); const p = await ctx.newPage();
    const email = `qa-gk189-${Date.now()}@example.com`;
    await p.goto(`${W}/cadastro`);
    await p.fill('input[name="nome"]', "QA GK-189"); await p.fill('input[name="email"]', email);
    await p.fill('input[name="data_nascimento"]', "1995-05-05"); await p.fill('input[name="senha"]', senha);
    await p.click('[data-cy="enviar-cadastro"]'); await p.waitForSelector('[data-cy="cadastro-sucesso"]');
    await p.goto(`${W}/login`); await p.fill('input[name="email"]', email); await p.fill('input[name="senha"]', senha);
    await p.click('[data-cy="enviar-login"]'); await p.waitForURL((u) => !u.pathname.startsWith("/login"));
    await p.goto(W); await p.waitForSelector('[data-cy="jogo"]');
    await p.click('[data-cy="jogo"][data-jogo-id="23"] a');
    await p.click('[data-cy="adicionar-carrinho"]'); await p.waitForSelector('[data-cy="resultado-carrinho"]');
    await p.goto(`${W}/carrinho`); await p.click('[data-cy="finalizar-compra"]'); await p.waitForURL(/\/pedidos\/\d+$/);
    await p.waitForSelector('[data-cy="confirmar-pagamento"]');
    await p.screenshot({ path: `${OUT}/gk189-${nome.replace(/\W+/g, "-")}-inicio.png` });
    const vp = p.viewportSize();
    const caixa = await p.locator('[data-cy="confirmar-pagamento"]').boundingBox();
    const texto = (await p.textContent('[data-cy="confirmar-pagamento"]')).trim();
    const metodos = await p.locator('[data-cy^="metodo-"]').count();
    const rolagem = Math.max(0, Math.round(caixa.y + caixa.height - vp.height));
    const larg = await p.evaluate(() => document.documentElement.scrollWidth);
    const cor = await p.locator('[data-cy="confirmar-pagamento"]').evaluate((el) => { const s = getComputedStyle(el); return { fundo: s.backgroundColor, texto: s.color }; });
    const r = { aparelho: nome, viewport: `${vp.width}x${vp.height}`, botao_texto: texto, botao_altura_px: Math.round(caixa.height), botao_largura_px: Math.round(caixa.width), botao_topo_px: Math.round(caixa.y), visivel_sem_rolar: caixa.y + caixa.height <= vp.height, rolagem_necessaria_px: rolagem, opcoes_de_pagamento: metodos, rolagem_horizontal: larg > vp.width, cores: cor };
    await p.locator('[data-cy="confirmar-pagamento"]').scrollIntoViewIfNeeded();
    await p.screenshot({ path: `${OUT}/gk189-${nome.replace(/\W+/g, "-")}-botao.png` });
    // Devolve a chave: cancela o pedido pendente.
    p.once("dialog", (d) => d.accept());
    const cancelar = p.locator('[data-cy="cancelar-pedido"]');
    if (await cancelar.count()) { await cancelar.click(); const conf = p.locator('[data-cy="confirmar-cancelamento"]'); if (await conf.count()) await conf.click(); await p.waitForTimeout(2500); }
    r.pedido_cancelado = /cancelado/i.test(await p.textContent("body"));
    res.push(r); console.log(JSON.stringify(r));
    await ctx.close();
  }
  await b.close();
  require("fs").writeFileSync(`${OUT}/GK-189-reproducao.json`, JSON.stringify({ ambiente: W, executado_em_utc: new Date().toISOString(), resultados: res }, null, 2));
})().catch((e) => { console.error(e); process.exit(1); });
