// Validação independente do QA nas telas da GK-18 (cancelamento) e da GK-20 (busca e filtros),
// mais as duas mensagens que faltavam no QA-R3-034 (cancelamento recusado e busca sem resultado).
// Usa o Playwright do ambiente (não é dependência do projeto). Pré-requisitos: API da main em
// 127.0.0.1:8000 (gamekeys_teste local) e front (Vite) em 127.0.0.1:5173 com o proxy /api.
// Uso: node qa_gk166_gk169_tela.cjs <pasta-das-capturas>

const { chromium } = require("playwright");
const B = "http://127.0.0.1:5173", OUT = process.argv[2], senha = "SenhaForte#2026";
const r = [];
const ok = (c, n, v, d = "") => r.push(`${v ? "APROVADO" : "FALHOU  "} | ${c} | ${n}${d ? ` | ${d}` : ""}`);
const texto = async (p, sel) => (await p.locator(sel).innerText()).replace(/\s+/g, " ").trim();
const semEstouro = (p) => p.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth);

async function conta(browser, nome, largura = 1280) {
  const ctx = await browser.newContext({ viewport: { width: largura, height: 900 } });
  const page = await ctx.newPage();
  const email = `qa-tela-${nome}-${Date.now()}@example.com`;
  await ctx.request.post(`${B}/api/clientes`, { data: { nome: `QA ${nome}`, email, senha, data_nascimento: "1995-05-05" } });
  await page.goto(`${B}/login`);
  await page.fill('input[name="email"]', email);
  await page.fill('input[name="senha"]', senha);
  await page.click('[data-cy="enviar-login"]');
  await page.waitForURL((u) => !u.pathname.startsWith("/login"));
  const token = await page.evaluate(() => {
    for (const s of [sessionStorage, localStorage])
      for (let i = 0; i < s.length; i++) {
        const v = s.getItem(s.key(i));
        const m = v && v.match(/"token"\s*:\s*"([^"]+)"/);
        if (m) return m[1];
      }
    return null;
  });
  return { ctx, page, token };
}
async function pedidoPendente(page) {
  await page.goto(`${B}/jogos/12`);
  await page.click('[data-cy="adicionar-carrinho"]');
  await page.waitForSelector('[data-cy="resultado-carrinho"]');
  await page.goto(`${B}/carrinho`);
  await page.click('[data-cy="finalizar-compra"]');
  await page.waitForURL(/\/pedidos\/\d+$/);
  await page.waitForSelector('[data-cy="status-pedido"]');
  return page.url().split("/").pop();
}

(async () => {
  const browser = await chromium.launch();
  const a = await conta(browser, "a");
  const p = a.page;

  // GK-18: desistir na confirmação não cancela.
  let id = await pedidoPendente(p);
  let chamadas = 0;
  p.on("request", (q) => { if (q.url().includes("/cancelamento")) chamadas++; });
  p.once("dialog", (d) => d.dismiss());
  await p.click('[data-cy="cancelar-pedido"]');
  await p.waitForTimeout(800);
  ok("QA-R3-010", "Desistir na confirmação: pedido continua pendente e a API não é chamada",
    chamadas === 0 && /aguardando/i.test(await texto(p, '[data-cy="status-pedido"]')), await texto(p, '[data-cy="status-pedido"]'));

  // GK-18: confirmar cancela e informa o cliente.
  p.once("dialog", (d) => d.accept());
  await p.click('[data-cy="cancelar-pedido"]');
  await p.waitForSelector('[data-cy="mensagem-pedido-sucesso"]');
  const msg = await texto(p, '[data-cy="mensagem-pedido-sucesso"]');
  ok("QA-R3-010", "Confirmar: status 'cancelado', mensagem de sucesso e sem botões de pagar ou cancelar",
    /cancelad/i.test(await texto(p, '[data-cy="status-pedido"]')) && /cancelado/i.test(msg)
      && (await p.locator('[data-cy="cancelar-pedido"]').count()) === 0
      && (await p.locator('[data-cy="confirmar-pagamento"]').count()) === 0, msg);
  await p.screenshot({ path: `${OUT}/gk166-cancelado.png` });

  // QA-R3-034: cancelamento recusado (pedido cancelado por outra aba antes do clique).
  id = await pedidoPendente(p);
  const outra = await a.ctx.request.post(`${B}/api/pedidos/${id}/cancelamento`, { headers: { Authorization: `Bearer ${a.token}` } });
  p.once("dialog", (d) => d.accept());
  await p.click('[data-cy="cancelar-pedido"]');
  await p.waitForSelector('[data-cy="mensagem-pedido-erro"]');
  const recusa = await texto(p, '[data-cy="mensagem-pedido-erro"]');
  ok("QA-R3-034", "Cancelamento recusado (409): mensagem em português e a tela mostra o estado atual",
    outra.status() === 200 && /já foi cancelado/i.test(recusa) && /cancelad/i.test(await texto(p, '[data-cy="status-pedido"]')), recusa);
  await p.screenshot({ path: `${OUT}/gk166-recusado.png` });

  // GK-18: pedido pago não oferece cancelamento.
  id = await pedidoPendente(p);
  await p.click('[data-cy="confirmar-pagamento"]');
  await p.waitForSelector('[data-cy="chave-entregue"]');
  ok("QA-R3-011", "Pedido pago: sem a opção de cancelar", (await p.locator('[data-cy="cancelar-pedido"]').count()) === 0);

  // GK-18: celular, 320 px.
  const m = await conta(browser, "m", 320);
  await pedidoPendente(m.page);
  ok("QA-R3-010", "Em 320 px a ação de cancelar aparece sem rolagem horizontal",
    (await m.page.locator('[data-cy="cancelar-pedido"]').isVisible()) && (await semEstouro(m.page)));

  // GK-20: busca, filtros e mensagens na tela do catálogo.
  const v = await (await browser.newContext({ viewport: { width: 1280, height: 900 } })).newPage();
  const aplicar = async (campos) => {
    await v.goto(`${B}/`);
    await v.waitForSelector('[data-cy="filtros-catalogo"]');
    const f = v.locator('[data-cy="filtros-catalogo"]');
    if (campos.busca !== undefined) await f.locator('input[type="search"]').fill(campos.busca);
    if (campos.genero) await f.locator("select").nth(0).selectOption(campos.genero);
    if (campos.min) await f.locator('input[type="number"]').nth(0).fill(campos.min);
    if (campos.max) await f.locator('input[type="number"]').nth(1).fill(campos.max);
    await f.locator('button[type="submit"]').click();
    await v.waitForTimeout(1200);
    return v.locator('[data-cy="jogo"]').allInnerTexts();
  };
  let jogos = await aplicar({ busca: "LAMINA" });
  ok("QA-R3-025", "Tela: 'LAMINA' encontra só 'Lâmina do Sertão'", jogos.length === 1 && jogos[0].includes("Lâmina do Sertão"), `${jogos.length} jogo(s)`);
  jogos = await aplicar({ busca: "zzz não existe" });
  const vazio = (await v.locator("main").innerText()).replace(/\s+/g, " ");
  ok("QA-R3-026/034", "Tela: busca sem resultado mostra 'Nenhum jogo encontrado' em português",
    jogos.length === 0 && /Nenhum jogo encontrado/.test(vazio), vazio.slice(vazio.indexOf("Nenhum"), vazio.indexOf("Nenhum") + 90));
  await v.screenshot({ path: `${OUT}/gk169-sem-resultado.png` });
  jogos = await aplicar({ genero: "Ação", min: "140", max: "199.90" });
  const nomes = jogos.map((t) => t.split("\n")[0]);
  ok("QA-R3-027", "Tela: gênero Ação + preço 140 a 199,90 mostra só a interseção (limites inclusivos)",
    jogos.length === 2 && jogos.some((t) => t.includes("Lâmina do Sertão")) && jogos.some((t) => t.includes("Cidade de Neon")), nomes.join(", "));
  await v.reload(); await v.waitForTimeout(1200);
  ok("QA-R3-027", "Tela: recarregar a página mantém os filtros aplicados", (await v.locator('[data-cy="jogo"]').count()) === 2);
  await v.locator('[data-cy="filtros-catalogo"] a', { hasText: "Limpar filtros" }).click();
  await v.waitForTimeout(1200);
  ok("QA-R3-027", "Tela: 'Limpar filtros' volta ao catálogo completo (20 na primeira página)", (await v.locator('[data-cy="jogo"]').count()) === 20);
  // QA-R3-029: na página 2, mudar o critério volta à página 1 com o total filtrado.
  await v.goto(`${B}/`); await v.waitForSelector('[data-cy="paginacao"]');
  await v.click('[data-cy="proxima-pagina"]'); await v.waitForTimeout(1000);
  const naPagina2 = new URL(v.url()).searchParams.get("pagina") === "2" && (await v.locator('[data-cy="jogo"]').count()) > 0;
  const f2 = v.locator('[data-cy="filtros-catalogo"]');
  await f2.locator("select").nth(0).selectOption("Esportes");
  await f2.locator('button[type="submit"]').click(); await v.waitForTimeout(1200);
  const pg = new URL(v.url()).searchParams.get("pagina");
  ok("QA-R3-029", "Tela: estando na página 2, aplicar um filtro volta à página 1 com só os jogos filtrados",
    naPagina2 && (pg === null || pg === "1") && (await v.locator('[data-cy="jogo"]').count()) === 3, `url ${new URL(v.url()).search}`);
  const cel = await (await browser.newContext({ viewport: { width: 320, height: 800 } })).newPage();
  await cel.goto(`${B}/`); await cel.waitForSelector('[data-cy="filtros-catalogo"]');
  ok("QA-R3-027", "Em 320 px os filtros cabem sem rolagem horizontal", await semEstouro(cel));

  await browser.close();
  console.log(r.join("\n"));
  if (r.some((l) => l.startsWith("FALHOU"))) process.exitCode = 1;
})().catch((e) => { console.error(e.message); console.log(r.join("\n")); process.exit(1); });
