import {
  Before,
  Given,
  When,
  Then,
} from "@badeball/cypress-cucumber-preprocessor";

const administrador = {
  id: 19,
  nome: "Administrador GK-19",
  email: "gk19@example.com",
  data_nascimento: "1990-01-01",
  perfil: "administrador",
};
let perfil = "administrador";
let modo = "sucesso";
let semSessao = false;

Before({ tags: "@US-19" }, () => {
  perfil = "administrador";
  modo = "sucesso";
  semSessao = false;
  cy.intercept("GET", "**/api/administracao", (req) => {
    expect(req.headers.authorization).to.eq("Bearer token-gk19");
    if (modo === "sessao") {
      req.reply({ statusCode: 401, body: { detail: "Entre novamente." } });
      return;
    }
    if (perfil === "cliente" || modo === "negado") {
      req.reply({
        statusCode: 403,
        body: { detail: "Esta área é exclusiva de administradores." },
      });
      return;
    }
    if (modo === "erro") {
      req.reply({
        statusCode: 503,
        body: { detail: "Autenticação temporariamente indisponível." },
      });
      return;
    }
    req.reply({
      body: modo === "invalido" ? { perfil: "administrador" } : administrador,
      delay: modo === "demora" ? 1600 : 0,
    });
  }).as("acessoGk19");
});

Given("que tenho uma sessão de administrador na GK-19", () => {
  perfil = "administrador";
});
Given("que tenho uma sessão de cliente na GK-19", () => {
  perfil = "cliente";
});
Given("que não tenho sessão na GK-19", () => {
  semSessao = true;
});
Given("a verificação administrativa responde sessão expirada na GK-19", () => {
  modo = "sessao";
});
Given("a verificação administrativa está indisponível na GK-19", () => {
  modo = "erro";
});
Given("a verificação administrativa retorna dados inválidos na GK-19", () => {
  modo = "invalido";
});
Given("o servidor recusa meu perfil na GK-19", () => {
  modo = "negado";
});
Given("a verificação administrativa demora na GK-19", () => {
  modo = "demora";
});
When("abro a administração na GK-19", () => {
  cy.visit("/administracao", {
    onBeforeLoad(win) {
      win.sessionStorage.clear();
      if (!semSessao)
        win.sessionStorage.setItem(
          "gamekeys.sessao",
          JSON.stringify({
            token: "token-gk19",
            expiraEm: Date.now() + 3600000,
            usuario: { ...administrador, perfil },
          }),
        );
    },
  });
});
Then("vejo a administração autorizada na GK-19", () => {
  cy.get('[data-cy="administracao-autorizada"]')
    .should("be.visible")
    .and("contain", administrador.nome);
  cy.get('[data-cy="menu-administracao"]').should("be.visible");
  cy.screenshot("GK-19-administracao-autorizada", { capture: "viewport" });
});
Then("vejo a recusa de acesso na GK-19", () => {
  cy.get('[data-cy="administracao-negada"]').should("be.visible");
  cy.get('[data-cy="administracao-autorizada"]').should("not.exist");
  cy.screenshot("GK-19-acesso-restrito", { capture: "viewport" });
});
Then("não vejo o menu administrativo na GK-19", () => {
  cy.get('[data-cy="menu-administracao"]').should("not.exist");
});
Then("volto ao login com retorno à administração na GK-19", () => {
  cy.location("pathname").should("eq", "/login");
  cy.location("search").should("contain", "retorno=%2Fadministracao");
});
Then("vejo um erro recuperável na GK-19", () => {
  cy.get('[data-cy="administracao-erro"]').should("be.visible");
  cy.get('[data-cy="administracao-autorizada"]').should("not.exist");
});
When("tento verificar o acesso novamente na GK-19", () => {
  modo = "sucesso";
  cy.contains("button", "Tentar novamente").click();
});
Then("vejo o carregamento administrativo na GK-19", () => {
  cy.get('[data-cy="administracao-carregando"]').should("be.visible");
});
