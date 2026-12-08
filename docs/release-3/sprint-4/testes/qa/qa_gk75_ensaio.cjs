// GK-75 — ensaio automatizado A01 a A05 na homologação. NÃO é sessão de usabilidade e NÃO conta
// para a meta do driver (≥ 4/5 pessoas novas em até 300 s, sem ajuda). Prova só que a tarefa publicada
// funciona de ponta a ponta pela interface: criar conta, comprar um jogo e achar a chave na biblioteca.
// Cronômetro: da página inicial até a chave aparecer na biblioteca, como no protocolo.
// Uso: node qa_gk75_ensaio.cjs <pasta>   (variável WEB opcional)
const { chromium } = require("playwright");
const fs = require("fs");
const W = process.env.WEB || "https://gamekeys-web.vercel.app", OUT = process.argv[2];
const px = process.env.HTTPS_PROXY || process.env.https_proxy;
const senha = "SenhaForte#2026";
const res = [];

async function rodada(browser, n) {
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } });
  const p = await ctx.newPage();
  const etapas = {};
  const t0 = Date.now();
  const marca = (e) => (etapas[e] = +((Date.now() - t0) / 1000).toFixed(1));
  try {
    await p.goto(W); await p.waitForSelector('[data-cy="jogo"]');
    await p.click('a[href="/cadastro"]');
    const email = `qa-ensaio-a0${n}-${Date.now()}@example.com`;
    await p.fill('input[name="nome"]', `QA Ensaio A0${n}`);
    await p.fill('input[name="email"]', email);
    await p.fill('input[name="data_nascimento"]', "1995-05-05");
    await p.fill('input[name="senha"]', senha);
    await p.click('[data-cy="enviar-cadastro"]');
    await p.waitForSelector('[data-cy="cadastro-sucesso"]'); marca("cadastro");
    await p.click('[data-cy="cadastro-sucesso"] a[href="/login"]');
    await p.fill('input[name="email"]', email); await p.fill('input[name="senha"]', senha);
    await p.click('[data-cy="enviar-login"]'); await p.waitForURL((u) => !u.pathname.startsWith("/login")); marca("login");
    await p.goto(W); await p.waitForSelector('[data-cy="jogo"]');
    await p.click('[data-cy="jogo"][data-jogo-id="23"] a'); marca("escolha do jogo");
    await p.click('[data-cy="adicionar-carrinho"]'); await p.waitForSelector('[data-cy="resultado-carrinho"]'); marca("carrinho");
    await p.goto(`${W}/carrinho`); await p.click('[data-cy="finalizar-compra"]'); await p.waitForURL(/\/pedidos\/\d+$/); marca("finalização");
    await p.click('[data-cy="confirmar-pagamento"]'); await p.waitForSelector('[data-cy="chave-entregue"]'); marca("pagamento");
    await p.click('[data-cy="menu-biblioteca"]'); await p.waitForSelector('[data-cy="biblioteca-codigo"]'); marca("chave na biblioteca");
    const t = +((Date.now() - t0) / 1000).toFixed(1);
    await p.screenshot({ path: `${OUT}/ensaio-a0${n}-biblioteca.png` });
    res.push({ rodada: `A0${n}`, concluiu: true, tempo_s: t, dentro_de_300_s: t <= 300, etapas });
  } catch (e) {
    res.push({ rodada: `A0${n}`, concluiu: false, tempo_s: null, etapas, erro: e.message.split("\n")[0] });
  }
  await ctx.close();
}

(async () => {
  const browser = await chromium.launch(px ? { proxy: { server: px } } : {});
  for (let n = 1; n <= 5; n++) await rodada(browser, n);
  await browser.close();
  const ok = res.filter((r) => r.concluiu && r.dentro_de_300_s).length;
  const tempos = res.filter((r) => r.concluiu).map((r) => r.tempo_s);
  const saida = {
    tipo: "ensaio automatizado (robô) — não é sessão de usabilidade e não conta para a meta da GK-75",
    ambiente: W, executado_em_utc: new Date().toISOString(), rodadas: res,
    concluidas: `${ok} de 5`, media_s: tempos.length ? +(tempos.reduce((a, b) => a + b, 0) / tempos.length).toFixed(1) : null,
  };
  fs.writeFileSync(`${OUT}/GK-75-ensaio-automatizado.json`, JSON.stringify(saida, null, 2));
  for (const r of res) console.log(`${r.rodada} | ${r.concluiu ? "concluiu" : "FALHOU"} | ${r.tempo_s ?? "-"} s | ${JSON.stringify(r.etapas)}${r.erro ? " | " + r.erro : ""}`);
  console.log(`\n${saida.concluidas} concluídas; média ${saida.media_s} s (robô, não conta para a meta)`);
})();
