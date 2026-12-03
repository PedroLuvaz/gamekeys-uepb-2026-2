import {
  Before,
  Given,
  When,
  Then,
} from "@badeball/cypress-cucumber-preprocessor";

const usuario = {
  id: 23,
  nome: "Cliente GK-23",
  email: "gk23@example.com",
  data_nascimento: "1990-01-01",
  perfil: "cliente",
};
const pedidos = [
  {
    pedido_id: 423,
    status: "entregue",
    valor_total: "59.90",
    criado_em: "2026-12-02T15:30:00Z",
  },
  {
    pedido_id: 422,
    status: "aguardando_pagamento",
    valor_total: "19.90",
    criado_em: "2026-12-01T13:00:00Z",
  },
  {
    pedido_id: 421,
    status: "cancelado",
    valor_total: "29.99",
    criado_em: "2026-11-30T12:00:00Z",
  },
];
let modo = "sucesso";
let perfil = "cliente";
let semSessao = false;
let pagina = 1;

Before({ tags: "@US-23" }, () => {
  modo = "sucesso";
  perfil = "cliente";
  semSessao = false;
  pagina = 1;
  cy.viewport(1280, 900);
  cy.intercept("GET", "**/api/pedidos?*", (req) => {
    expect(req.headers.authorization).to.eq("Bearer token-gk23");
    expect(req.query).not.to.have.property("usuario_id");
    if (modo === "sessao")
      return req.reply({
        statusCode: 401,
        body: { detail: "Entre novamente." },
      });
    if (perfil === "administrador")
      return req.reply({
        statusCode: 403,
        body: { detail: "O histórico é exclusivo de clientes." },
      });
    if (modo === "erro")
      return req.reply({
        statusCode: 503,
        body: { detail: "Histórico temporariamente indisponível." },
      });
    if (modo === "invalido")
      return req.reply({ body: { itens: [pedidos[0]], pagina: 1 } });
    const numero = Number(req.query.pagina || 1);
    const total =
      modo === "vazio" ? 0 : modo === "paginado" || modo === "fora" ? 21 : 3;
    let itens = total === 0 || numero > Math.ceil(total / 20) ? [] : pedidos;
    if (modo === "paginado" || modo === "fora")
      itens =
        numero === 1
          ? Array.from({ length: 20 }, (_, i) => ({
              ...pedidos[0],
              pedido_id: 500 - i,
            }))
          : numero === 2
            ? [{ ...pedidos[0], pedido_id: 480 }]
            : [];
    req.reply({
      body: {
        itens,
        pagina: numero,
        por_pagina: 20,
        total,
        total_paginas: Math.ceil(total / 20),
      },
      delay: modo === "demora" ? 1600 : 0,
    });
  }).as("historicoGk23");
});

Given("que tenho pedidos na GK-23", () => {
  modo = "sucesso";
});
Given("que não tenho pedidos na GK-23", () => {
  modo = "vazio";
});
Given("que não tenho sessão na GK-23", () => {
  semSessao = true;
});
Given("que o histórico responde sessão expirada na GK-23", () => {
  modo = "sessao";
});
Given("que o histórico está indisponível na GK-23", () => {
  modo = "erro";
});
Given("que o histórico retorna dados inválidos na GK-23", () => {
  modo = "invalido";
});
Given("que tenho mais de uma página na GK-23", () => {
  modo = "paginado";
});
Given("que acesso uma página além do total na GK-23", () => {
  modo = "fora";
  pagina = 99;
});
Given("que o histórico demora na GK-23", () => {
  modo = "demora";
});
Given("que sou administrador na GK-23", () => {
  perfil = "administrador";
});
Given("uso uma tela pequena na GK-23", () => {
  cy.viewport(390, 844);
});

function visitar(caminho: string) {
  cy.visit(caminho, {
    onBeforeLoad(win) {
      win.sessionStorage.clear();
      if (!semSessao)
        win.sessionStorage.setItem(
          "gamekeys.sessao",
          JSON.stringify({
            token: "token-gk23",
            expiraEm: Date.now() + 3600000,
            usuario: { ...usuario, perfil },
          }),
        );
    },
  });
}
When("abro meus pedidos na GK-23", () => {
  visitar(`/pedidos?pagina=${pagina}`);
});
Then("vejo os pedidos em ordem com data, status e total na GK-23", () => {
  cy.get('[data-cy="historico-pedido"]')
    .should("have.length", 3)
    .first()
    .should("contain", "423")
    .and("contain", "Entregue")
    .and("contain", "59,90")
    .and("contain", "02/12/2026");
  cy.get('[data-cy="historico-pedido"]')
    .eq(1)
    .should("contain", "422")
    .and("contain", "Aguardando pagamento");
  cy.get('[data-cy="historico-pedido"]')
    .last()
    .should("contain", "421")
    .and("contain", "Cancelado");
  cy.get('[data-cy="historico-pedido"] a')
    .first()
    .should("have.attr", "href", "/pedidos/423");
  cy.contains("button", "Anterior").should("be.disabled");
  cy.contains("button", "Próxima").should("be.disabled");
  cy.get('[data-cy="menu-pedidos"]').should("be.visible");
  cy.screenshot("GK-23-historico", { capture: "viewport" });
});
Then("vejo o histórico vazio e acesso ao catálogo na GK-23", () => {
  cy.get('[data-cy="historico-vazio"]')
    .should("contain", "Você ainda não fez pedidos")
    .find("a")
    .should("have.attr", "href", "/");
});
Then("volto ao login com retorno aos pedidos na GK-23", () => {
  cy.location("pathname").should("eq", "/login");
  cy.location("search").should("contain", "retorno=%2Fpedidos%3Fpagina%3D1");
});
Then("vejo um erro recuperável de histórico na GK-23", () => {
  cy.get('[data-cy="historico-erro"]').should("be.visible");
  cy.get('[data-cy="historico-pedido"]').should("not.exist");
});
When("tento carregar os pedidos novamente na GK-23", () => {
  modo = "sucesso";
  cy.contains("button", "Tentar novamente").click();
});
When("avanço para a próxima página na GK-23", () => {
  cy.get('[data-cy="historico-pedido"]').should("have.length", 20);
  cy.contains("button", "Próxima").click();
});
Then("vejo somente a segunda página na GK-23", () => {
  cy.location("search").should("eq", "?pagina=2");
  cy.get('[data-cy="historico-pedido"]')
    .should("have.length", 1)
    .and("contain", "480");
  cy.contains("Página 2 de 2").should("be.visible");
  cy.contains("button", "Próxima").should("be.disabled");
  cy.contains("button", "Anterior").click();
  cy.get('[data-cy="historico-pedido"]').should("have.length", 20);
});
Then("posso voltar à primeira página na GK-23", () => {
  cy.get('[data-cy="historico-vazio"]').should(
    "contain",
    "Não há pedidos nesta página",
  );
  cy.contains("button", "Voltar à primeira página").click();
  cy.get('[data-cy="historico-pedido"]').should("have.length", 20);
});
Then("vejo o carregamento dos pedidos na GK-23", () => {
  cy.get('[data-cy="historico-carregando"]').should("be.visible");
});
Given("que tento abrir pedido alheio na GK-23", () => {
  cy.intercept("GET", "**/api/pedidos/999", {
    statusCode: 404,
    body: { detail: "Pedido não encontrado." },
  });
});
When("abro o detalhe desse pedido na GK-23", () => {
  visitar("/pedidos/999");
});
Then("vejo pedido não encontrado sem chaves na GK-23", () => {
  cy.contains("Pedido não encontrado").should("be.visible");
  cy.contains("QA-SEM-VALOR").should("not.exist");
});
Then("vejo os pedidos sem rolagem horizontal na GK-23", () => {
  cy.get('[data-cy="historico-pedido"]').should("have.length", 3);
  cy.document().then((doc) => {
    expect(doc.documentElement.scrollWidth).to.be.at.most(
      doc.documentElement.clientWidth,
    );
  });
  cy.screenshot("GK-23-historico-celular", { capture: "viewport" });
});
