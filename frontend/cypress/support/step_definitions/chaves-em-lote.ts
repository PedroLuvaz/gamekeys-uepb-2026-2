import {
  Before,
  Given,
  When,
  Then,
} from "@badeball/cypress-cucumber-preprocessor";

const administrador = {
  id: 22,
  nome: "Administrador GK-22",
  email: "gk22@example.com",
  data_nascimento: "1990-01-01",
  perfil: "administrador",
};
const jogos = [
  {
    id: 7,
    slug: "cidade-de-neon",
    nome: "Cidade de Neon",
    capa_url: null,
    preco: "149.90",
    disponibilidade: "Disponível",
  },
  {
    id: 9,
    slug: "lamina-do-sertao",
    nome: "Lâmina do Sertão",
    capa_url: null,
    preco: "199.90",
    disponibilidade: "Disponível",
  },
];
let modo = "sucesso";
let envios = 0;
const chaves = ["GK22-AAAA-0001", "GK22-AAAA-0002", "GK22-AAAA-0003"];

Before({ tags: "@US-22" }, () => {
  modo = "sucesso";
  envios = 0;
  cy.intercept("GET", "**/api/administracao", { body: administrador });
  cy.intercept("GET", "**/api/jogos?pagina=1", {
    body: {
      itens: jogos,
      pagina: 1,
      por_pagina: 20,
      total: 2,
      total_paginas: 1,
    },
  });
  cy.intercept("POST", "**/api/administracao/jogos/*/chaves/lote", (req) => {
    envios += 1;
    expect(req.headers.authorization).to.eq("Bearer token-gk22");
    expect(req.url).to.match(/\/jogos\/9\/chaves\/lote$/);
    expect(req.body).to.deep.equal({ codigos: chaves.join("\n") });
    if (modo === "repetida") {
      req.reply({
        statusCode: 409,
        body: {
          detail:
            "Lote recusado: problema na linha 2. Nenhuma chave foi gravada.",
          problemas: [{ linha: 2, motivo: "Chave já cadastrada no sistema." }],
        },
      });
      return;
    }
    if (modo === "sessao") {
      req.reply({ statusCode: 401, body: { detail: "Entre novamente." } });
      return;
    }
    if (modo === "erro") {
      req.reply({
        statusCode: 503,
        body: {
          detail:
            "Cadastro de chaves temporariamente indisponível. Nenhuma chave foi gravada.",
        },
      });
      return;
    }
    req.reply({
      statusCode: 201,
      body: { jogo_id: 9, cadastradas: 3, chaves_disponiveis: 13 },
    });
  }).as("loteGk22");
});

Given("que sou administrador na tela de lote da GK-22", () => {
  cy.visit("/administracao", {
    onBeforeLoad(win) {
      win.sessionStorage.clear();
      win.sessionStorage.setItem(
        "gamekeys.sessao",
        JSON.stringify({
          token: "token-gk22",
          expiraEm: Date.now() + 3600000,
          usuario: administrador,
        }),
      );
    },
  });
  cy.get('[data-cy="lote-formulario"]').should("be.visible");
});
Given("o servidor recusa o lote por chave repetida na linha 2 na GK-22", () => {
  modo = "repetida";
});
Given("o servidor responde sessão expirada ao lote na GK-22", () => {
  modo = "sessao";
});
Given("o servidor do lote está indisponível na GK-22", () => {
  modo = "erro";
});
When("escolho o jogo {string} na GK-22", (nome: string) => {
  cy.get('[data-cy="lote-jogo"]').select(nome);
});
When("colo 3 chaves novas na GK-22", () => {
  cy.get('[data-cy="lote-codigos"]').type(chaves.join("{enter}"), { delay: 0 });
});
When("envio o lote na GK-22", () => {
  cy.get('[data-cy="lote-enviar"]').click();
});
Then("vejo {string} na GK-22", (texto: string) => {
  cy.get('[data-cy="lote-contagem"]').should("have.text", texto);
});
Then("vejo o lote cadastrado com 3 chaves e estoque 13 na GK-22", () => {
  cy.get('[data-cy="lote-sucesso"]')
    .should("be.visible")
    .and("contain", "3 chaves cadastradas em Lâmina do Sertão")
    .and("contain", "Estoque disponível agora: 13");
  cy.screenshot("GK-22-lote-cadastrado", { capture: "viewport" });
});
Then("o campo de chaves fica vazio na GK-22", () => {
  cy.get('[data-cy="lote-codigos"]').should("have.value", "");
});
Then("vejo a recusa apontando a linha 2 na GK-22", () => {
  cy.get('[data-cy="lote-erro"]')
    .should("be.visible")
    .and("contain", "Nenhuma chave foi gravada");
  cy.get('[data-cy="lote-problemas"]').should(
    "contain",
    "Linha 2: Chave já cadastrada no sistema.",
  );
  cy.screenshot("GK-22-lote-recusado", { capture: "viewport" });
});
Then("as chaves continuam no campo para correção na GK-22", () => {
  cy.get('[data-cy="lote-codigos"]').should("have.value", chaves.join("\n"));
});
Then("vejo a mensagem {string} na GK-22", (texto: string) => {
  cy.get('[data-cy="lote-erro"]').should("be.visible").and("contain", texto);
});
Then("nenhum lote foi enviado na GK-22", () => {
  cy.wrap(null).then(() => expect(envios).to.eq(0));
});
Then("volto ao login com retorno à administração na GK-22", () => {
  cy.location("pathname").should("eq", "/login");
  cy.location("search").should("contain", "retorno=%2Fadministracao");
});
