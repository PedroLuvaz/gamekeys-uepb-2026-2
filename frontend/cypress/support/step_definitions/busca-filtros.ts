import { Given, When, Then } from "@badeball/cypress-cucumber-preprocessor";

const jogo = (id: number, nome: string) => ({
  id,
  slug: `jogo-${id}`,
  nome,
  capa_url: null,
  preco: "149.90",
  disponibilidade: "Disponível",
});

Given("que a API oferece jogos para a busca da GK-20", () => {
  cy.intercept("GET", "**/api/jogos/filtros", {
    generos: ["Ação"],
    plataformas: ["PC"],
  });
  cy.intercept("GET", "**/api/jogos?*", (pedido) => {
    const parametros = new URL(pedido.url).searchParams;
    const pagina = Number(parametros.get("pagina") || 1);
    const busca = parametros.get("busca");
    if (busca === "inexistente") {
      pedido.reply({
        itens: [],
        pagina,
        por_pagina: 20,
        total: 0,
        total_paginas: 0,
      });
    } else if (busca === "LAMINA") {
      pedido.reply({
        itens: [jogo(1, "Lâmina do Sertão")],
        pagina,
        por_pagina: 20,
        total: 1,
        total_paginas: 1,
      });
    } else if (parametros.has("genero")) {
      expect(parametros.get("genero")).eq("Ação");
      expect(parametros.get("plataforma")).eq("PC");
      expect(parametros.get("preco_min")).eq("149.90");
      expect(parametros.get("preco_max")).eq("149.90");
      pedido.reply({
        itens: Array.from({ length: pagina === 1 ? 20 : 1 }, (_, i) =>
          jogo((pagina - 1) * 20 + i + 1, `Jogo ${(pagina - 1) * 20 + i + 1}`),
        ),
        pagina,
        por_pagina: 20,
        total: 21,
        total_paginas: 2,
      });
    } else {
      pedido.reply({
        itens: [jogo(1, "Lâmina do Sertão")],
        pagina,
        por_pagina: 20,
        total: 1,
        total_paginas: 1,
      });
    }
  }).as("catalogoGK20");
  cy.visit("/");
  cy.wait("@catalogoGK20");
});

When("busco LAMINA no catálogo", () => {
  cy.get('[data-cy="filtros-catalogo"] input[type="search"]').type("LAMINA");
  cy.contains("button", "Aplicar filtros").click();
});
Then("vejo Lâmina do Sertão e posso limpar a busca", () => {
  cy.contains('[data-cy="jogo"]', "Lâmina do Sertão").should("be.visible");
  cy.location("search").should("contain", "busca=LAMINA");
  cy.contains("a", "Limpar filtros").click();
  cy.location("search").should("eq", "");
});

When("combino gênero, plataforma e preço", () => {
  cy.get('[data-cy="filtros-catalogo"] select').first().select("Ação");
  cy.get('[data-cy="filtros-catalogo"] select').last().select("PC");
  cy.get('[data-cy="filtros-catalogo"] input[type="number"]')
    .first()
    .type("149.90");
  cy.get('[data-cy="filtros-catalogo"] input[type="number"]')
    .last()
    .type("149.90");
  cy.contains("button", "Aplicar filtros").click();
});
Then("a página seguinte mantém os filtros", () => {
  cy.get('[data-cy="jogo"]').should("have.length", 20);
  cy.get('[data-cy="proxima-pagina"]').click();
  cy.location("search")
    .should("contain", "pagina=2")
    .and("contain", "genero=A%");
  cy.get('[data-cy="jogo"]').should("have.length", 1);
});

When("busco um título inexistente", () => {
  cy.get('[data-cy="filtros-catalogo"] input[type="search"]').type(
    "inexistente",
  );
  cy.contains("button", "Aplicar filtros").click();
});
Then("vejo a mensagem de nenhum jogo encontrado", () => {
  cy.contains("Nenhum jogo encontrado").should("be.visible");
});
