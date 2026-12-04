import {
  Before,
  Given,
  When,
  Then,
} from "@badeball/cypress-cucumber-preprocessor";

const cliente = {
  id: 17,
  nome: "Cliente GK-17",
  email: "gk17@example.com",
  data_nascimento: "1990-01-01",
  perfil: "cliente",
};
const biblioteca = {
  total_chaves: 3,
  jogos: [
    {
      jogo_id: 1,
      slug: "aurora-das-estrelas",
      nome: "Aurora das Estrelas",
      capa_url: null,
      chaves: [
        {
          codigo: "GK-DEMO-SEM-VALOR-AAA1",
          pedido_id: 71,
          entregue_em: "2026-12-03T14:00:00Z",
        },
        {
          codigo: "GK-DEMO-SEM-VALOR-AAA2",
          pedido_id: 70,
          entregue_em: "2026-12-02T14:00:00Z",
        },
      ],
    },
    {
      jogo_id: 2,
      slug: "cidade-submersa",
      nome: "Cidade Submersa",
      capa_url: null,
      chaves: [
        {
          codigo: "GK-DEMO-SEM-VALOR-BBB1",
          pedido_id: 70,
          entregue_em: "2026-12-02T14:00:00Z",
        },
      ],
    },
  ],
};
let modo = "sucesso";
let perfil = "cliente";
let semSessao = false;
let bloquearCopia = false;

Before({ tags: "@US-17" }, () => {
  modo = "sucesso";
  perfil = "cliente";
  semSessao = false;
  bloquearCopia = false;
  cy.viewport(1280, 900);
  cy.intercept("GET", "**/api/biblioteca*", (req) => {
    expect(req.headers.authorization).to.eq("Bearer token-gk17");
    expect(req.query).not.to.have.property("usuario_id");
    if (modo === "sessao")
      return req.reply({
        statusCode: 401,
        body: { detail: "Entre novamente." },
      });
    if (perfil === "administrador")
      return req.reply({
        statusCode: 403,
        body: { detail: "A biblioteca de chaves é exclusiva de clientes." },
      });
    if (modo === "erro")
      return req.reply({
        statusCode: 503,
        body: {
          detail:
            "Biblioteca temporariamente indisponível. Tente novamente em instantes.",
        },
      });
    if (modo === "invalido")
      return req.reply({ body: { ...biblioteca, total_chaves: 9 } });
    req.reply({
      body: modo === "vazio" ? { total_chaves: 0, jogos: [] } : biblioteca,
      delay: modo === "demora" ? 1600 : 0,
    });
  }).as("bibliotecaGk17");
});

Given("que tenho chaves entregues na GK-17", () => {
  modo = "sucesso";
});
Given("que ainda não comprei nada na GK-17", () => {
  modo = "vazio";
});
Given("que não tenho sessão na GK-17", () => {
  semSessao = true;
});
Given("que a biblioteca responde sessão expirada na GK-17", () => {
  modo = "sessao";
});
Given("que a biblioteca está indisponível na GK-17", () => {
  modo = "erro";
});
Given("que a biblioteca retorna dados inválidos na GK-17", () => {
  modo = "invalido";
});
Given("que tenho uma sessão de administrador na GK-17", () => {
  perfil = "administrador";
});
Given("que a biblioteca demora a responder na GK-17", () => {
  modo = "demora";
});
Given("o navegador bloqueia a área de transferência na GK-17", () => {
  bloquearCopia = true;
});

When("abro minha biblioteca na GK-17", () => {
  cy.visit("/biblioteca", {
    onBeforeLoad(win) {
      win.sessionStorage.clear();
      if (!semSessao)
        win.sessionStorage.setItem(
          "gamekeys.sessao",
          JSON.stringify({
            token: "token-gk17",
            expiraEm: Date.now() + 3600000,
            usuario: { ...cliente, perfil },
          }),
        );
      const copia = cy.stub().as("copia");
      if (bloquearCopia) {
        copia.rejects(new Error("bloqueado"));
        cy.stub(win.document, "execCommand").returns(false);
      } else copia.resolves();
      Object.defineProperty(win.navigator, "clipboard", {
        configurable: true,
        value: { writeText: copia },
      });
    },
  });
});

Then("vejo as chaves agrupadas por jogo na GK-17", () => {
  cy.get('[data-cy="biblioteca-jogo"]').should("have.length", 2);
  cy.get('[data-cy="biblioteca-jogo"]')
    .first()
    .within(() => {
      cy.contains("h2", "Aurora das Estrelas");
      cy.get('[data-cy="biblioteca-chave"]').should("have.length", 2);
      cy.contains("Pedido nº 71").should("have.attr", "href", "/pedidos/71");
    });
  cy.get('[data-cy="biblioteca-codigo"]')
    .first()
    .should("have.text", "GK-DEMO-SEM-VALOR-AAA1");
  cy.contains("3 chaves em 2 jogos");
  cy.get('[data-cy="menu-biblioteca"]').should(
    "have.attr",
    "aria-current",
    "page",
  );
  cy.screenshot("GK-17-biblioteca-chaves", { capture: "viewport" });
});
When("copio a primeira chave na GK-17", () => {
  cy.get('[data-cy="biblioteca-copiar"]').first().click();
});
Then("o código vai para a área de transferência na GK-17", () => {
  cy.get("@copia").should("have.been.calledOnceWith", "GK-DEMO-SEM-VALOR-AAA1");
  cy.get('[data-cy="biblioteca-copiar"]').first().should("contain", "Copiada");
  cy.get('[data-cy="biblioteca-copiar"]').eq(1).should("contain", "Copiar");
  cy.contains("Código copiado para a área de transferência.").should("exist");
});
Then("vejo a orientação para copiar manualmente na GK-17", () => {
  cy.get('[data-cy="biblioteca-copia-falhou"]')
    .should("be.visible")
    .and("contain", "copie manualmente");
  cy.get('[data-cy="biblioteca-codigo"]').first().should("be.visible");
});
Then("vejo o convite para o catálogo na GK-17", () => {
  cy.get('[data-cy="biblioteca-vazia"]').should("be.visible");
  cy.get('[data-cy="biblioteca-convite"]').should("have.attr", "href", "/");
  cy.get('[data-cy="biblioteca-chave"]').should("not.exist");
  cy.screenshot("GK-17-biblioteca-vazia", { capture: "viewport" });
});
Then("volto ao login com retorno à biblioteca na GK-17", () => {
  cy.location("pathname").should("eq", "/login");
  cy.location("search").should("contain", "retorno=%2Fbiblioteca");
});
Then("vejo um erro recuperável na biblioteca na GK-17", () => {
  cy.get('[data-cy="biblioteca-erro"]').should("be.visible");
  cy.get('[data-cy="biblioteca-chave"]').should("not.exist");
});
When("tento carregar a biblioteca novamente na GK-17", () => {
  modo = "sucesso";
  cy.contains("button", "Tentar novamente").click();
});
Then("vejo a recusa da biblioteca na GK-17", () => {
  cy.get('[data-cy="biblioteca-negada"]')
    .should("be.visible")
    .and("contain", "exclusiva de clientes");
  cy.get('[data-cy="biblioteca-chave"]').should("not.exist");
});
Then("não vejo o menu da biblioteca na GK-17", () => {
  cy.get('[data-cy="menu-biblioteca"]').should("not.exist");
});
Then("vejo o carregamento da biblioteca na GK-17", () => {
  cy.get('[data-cy="biblioteca-carregando"]').should("be.visible");
});
