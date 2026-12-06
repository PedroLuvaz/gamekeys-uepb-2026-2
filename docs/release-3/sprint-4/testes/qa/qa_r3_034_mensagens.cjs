// QA-R3-034 (Q-06): mensagens das telas novas da Sprint 4 em português, dizendo o problema e o que fazer.
// Usa o Playwright do ambiente (não é dependência do projeto). Pré-requisitos: front (Vite) em 127.0.0.1:5173
// com o proxy /api para a API da main em 127.0.0.1:8000 (DATABASE_URL no gamekeys_teste local).
// Uso: node qa_r3_034_mensagens.cjs <pasta-das-capturas>
// Começa com a API no ar. No meio, para a API de verdade (comando em PARAR_API; padrão: pkill do uvicorn)
// e confere, na mesma aba e com a mesma sessão (guardada em sessionStorage), as telas com a API fora do ar.

const { chromium } = require("playwright");
const { execSync } = require("child_process");
const fs = require("fs");
const B = "http://127.0.0.1:5173";
const OUT = process.argv[2];
const PARAR_API = process.env.PARAR_API || 'pkill -f "uvicorn app[.]main:app"';
const r = [];
const ok = (n, c, det = "") => r.push(`${c ? "APROVADO" : "FALHOU"} | ${n}${det ? ` | ${det}` : ""}`);
// Texto técnico ou em inglês que não pode chegar ao cliente.
const TECNICO = /failed|fetch|error|undefined|null|bad gateway|internal server|exception|traceback|ECONN|status \d{3}/i;
const PT = /[ãõçáéíóúâê]|não|você|seu|sua/i;
const clara = (t) => PT.test(t) && !TECNICO.test(t);

async function estado(page, cy) {
  const el = page.locator(`[data-cy="${cy}"]`);
  await el.waitFor({ timeout: 10000 });
  return (await el.innerText()).replace(/\s+/g, " ").trim();
}

(async () => {
  const browser = await chromium.launch();
  {
    // Visitante sem sessão nas rotas novas: vai para o login, sem erro técnico.
    const v = await (await browser.newContext()).newPage();
    for (const rota of ["/biblioteca", "/pedidos", "/administracao"]) {
      await v.goto(`${B}${rota}`);
      await v.waitForURL(/\/login/, { timeout: 10000 }).catch(() => {});
      const txt = (await v.locator("main").innerText()).replace(/\s+/g, " ");
      ok(`Visitante abre ${rota}: levado ao login, texto em português`, v.url().includes("/login") && clara(txt), txt.slice(0, 90));
    }
    await v.screenshot({ path: `${OUT}/qa034-visitante-login.png` });

    // Cliente C, recém-criado e sem compras.
    const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } });
    const page = await ctx.newPage();
    const email = `qa034-c-${Date.now()}@example.com`, senha = "SenhaForte#2026";
    await ctx.request.post(`${B}/api/clientes`, { data: { nome: "QA C", email, senha, data_nascimento: "1995-05-05" } });
    await page.goto(`${B}/login`);
    await page.fill('input[name="email"]', email);
    await page.fill('input[name="senha"]', senha);
    await page.click('[data-cy="enviar-login"]');
    await page.waitForURL((u) => !u.pathname.startsWith("/login"));

    await page.goto(`${B}/biblioteca`);
    let t = await estado(page, "biblioteca-vazia");
    const convite = await page.locator('[data-cy="biblioteca-convite"]').getAttribute("href");
    ok("Biblioteca vazia: explica e convida ao catálogo", clara(t) && /vazia/i.test(t) && convite === "/", t);
    await page.screenshot({ path: `${OUT}/qa034-biblioteca-vazia.png` });

    await page.goto(`${B}/pedidos`);
    t = await estado(page, "historico-vazio");
    ok("Histórico vazio: explica e sugere o catálogo", clara(t) && /catálogo/i.test(t), t);
    await page.screenshot({ path: `${OUT}/qa034-historico-vazio.png` });

    await page.goto(`${B}/administracao`);
    t = await estado(page, "administracao-negada");
    ok("Acesso negado à administração (cliente): diz que é restrita a administradores", clara(t) && /administrador/i.test(t), t);
    await page.screenshot({ path: `${OUT}/qa034-acesso-negado.png` });

    await page.goto(`${B}/pedidos/999999999`);
    await page.waitForTimeout(1500);
    t = (await page.locator("main").innerText()).replace(/\s+/g, " ");
    ok("Pedido inexistente ou de outro cliente: não encontrado, em português", clara(t) && /não encontrado|não foi encontrado/i.test(t), t.slice(0, 120));
    await page.screenshot({ path: `${OUT}/qa034-pedido-nao-encontrado.png` });

    // Mesma aba e sessão, com a API fora do ar: cada tela nova mostra erro claro e opção de tentar de novo.
    execSync(PARAR_API);
    for (let i = 0; i < 20; i++) {
      const s = (await ctx.request.get(`${B}/api/saude/banco`).catch(() => null))?.status();
      if (s && s >= 500) break;
      await page.waitForTimeout(500);
    }
    for (const [rota, cy, nome] of [
      ["/biblioteca", "biblioteca-erro", "Biblioteca"],
      ["/pedidos", "historico-erro", "Histórico"],
      ["/administracao", "administracao-erro", "Administração"],
    ]) {
      await page.goto(`${B}${rota}`);
      const t = await estado(page, cy).catch(() => "");
      const repetir = await page.locator(`[data-cy="${cy}"] button`).count();
      ok(`${nome} com a API fora do ar: erro em português e botão para tentar de novo`, clara(t) && repetir > 0, t || "estado de erro não apareceu");
      await page.screenshot({ path: `${OUT}/qa034-api-fora-${cy}.png` });
    }
  }
  await browser.close();
  console.log(r.join("\n"));
  if (r.some((l) => l.startsWith("FALHOU"))) process.exitCode = 1;
})().catch((e) => {
  console.error(e.message);
  console.log(r.join("\n"));
  process.exit(1);
});
