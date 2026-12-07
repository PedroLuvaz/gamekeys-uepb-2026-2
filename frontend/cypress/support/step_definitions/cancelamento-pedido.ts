import {
  Before,
  Given,
  Then,
  When,
} from "@badeball/cypress-cucumber-preprocessor";

const cliente = {
  id: 18,
  nome: "Cliente Cancelamento",
  email: "gk18@example.com",
  data_nascimento: "1990-01-01",
  perfil: "cliente",
};
const itens = [
  {
    jogo_id: 101,
    nome: "Caminhos de Aurora",
    quantidade: 2,
    preco_unitario: "19.90",
    subtotal: "39.80",
  },
];
let status: "aguardando_pagamento" | "cancelado" | "entregue";
let recusa: boolean;
let demora: boolean;
let chamadas: number;

function pedido() {
  return {
    pedido_id: 7,
    status,
    valor_total: "39.80",
    itens,
    chaves:
      status === "entregue"
        ? [
            {
              jogo_id: 101,
              nome: "Caminhos de Aurora",
              codigo: "TESTE-AAAA-0001",
            },
          ]
        : [],
  };
}

Before({ tags: "@US-18" }, () => {
  status = "aguardando_pagamento";
  recusa = false;
  demora = false;
  chamadas = 0;
  cy.intercept("GET", "**/api/pedidos/7", (requisicao) => {
    requisicao.reply({ body: pedido() });
  }).as("consultarPedido18");
  cy.intercept("POST", "**/api/pedidos/7/cancelamento", (requisicao) => {
    expect(requisicao.headers.authorization).to.eq("Bearer token-gk18");
    chamadas += 1;
    if (recusa) {
      requisicao.reply({
        statusCode: 409,
        body: { detail: "Este pedido já foi pago e não pode ser cancelado." },
      });
      return;
    }
    status = "cancelado";
    requisicao.reply({ body: pedido(), delay: demora ? 1500 : 0 });
  }).as("cancelarPedido18");
});

function abrir() {
  cy.visit("/pedidos/7", {
    onBeforeLoad(janela) {
      janela.sessionStorage.setItem(
        "gamekeys.sessao",
        JSON.stringify({
          token: "token-gk18",
          expiraEm: Date.now() + 3600000,
          usuario: cliente,
        }),
      );
    },
  });
  cy.get('[data-cy="status-pedido"]').should("be.visible");
}

Given("que abri meu pedido pendente para cancelar", () => abrir());
Given("que abri meu pedido pendente para cancelar em 320 pixels", () => {
  cy.viewport(320, 640);
  abrir();
});
Given("que abri meu pedido pago", () => {
  status = "entregue";
  abrir();
});
Given("a API recusa o cancelamento", () => {
  recusa = true;
});
Given("a API demora a cancelar", () => {
  demora = true;
});

When("confirmo o cancelamento do pedido", () => {
  cy.window().then((janela) => cy.stub(janela, "confirm").returns(true));
  cy.get('[data-cy="cancelar-pedido"]').click();
});
When("desisto da confirmação do cancelamento", () => {
  cy.window().then((janela) => cy.stub(janela, "confirm").returns(false));
  cy.get('[data-cy="cancelar-pedido"]').click();
});
When("tento cancelar duas vezes", () => {
  cy.window().then((janela) => cy.stub(janela, "confirm").returns(true));
  cy.get('[data-cy="cancelar-pedido"]').then(($botao) => {
    ($botao[0] as HTMLButtonElement).click();
    ($botao[0] as HTMLButtonElement).click();
  });
});

Then("vejo o pedido cancelado e uma mensagem de sucesso", () => {
  cy.get('[data-cy="status-pedido"]').should("have.text", "Cancelado");
  cy.get('[data-cy="mensagem-pedido-sucesso"]').should(
    "contain.text",
    "Pedido cancelado",
  );
  cy.get('[data-cy="cancelar-pedido"]').should("not.exist");
  cy.get('[data-cy="formulario-pagamento"]').should("not.exist");
  cy.wrap(null).should(() => expect(chamadas).to.eq(1));
});
Then("o pedido permanece pendente sem chamar a API de cancelamento", () => {
  cy.get('[data-cy="status-pedido"]').should(
    "have.text",
    "Aguardando pagamento",
  );
  cy.wrap(null).should(() => expect(chamadas).to.eq(0));
});
Then("vejo a recusa sem mensagem de sucesso", () => {
  cy.get('[data-cy="mensagem-pedido-erro"]').should(
    "contain.text",
    "não pode ser cancelado",
  );
  cy.get('[data-cy="mensagem-pedido-sucesso"]').should("not.exist");
  cy.wrap(null).should(() => expect(chamadas).to.eq(1));
});
Then("a API recebe apenas um cancelamento", () => {
  cy.get('[data-cy="cancelar-pedido"]').should("not.exist");
  cy.wrap(null).should(() => expect(chamadas).to.eq(1));
});
Then("não vejo a opção de cancelar", () => {
  cy.get('[data-cy="cancelar-pedido"]').should("not.exist");
});
Then("a opção de cancelar cabe na largura do celular", () => {
  cy.get('[data-cy="cancelar-pedido"]').should("be.visible");
  cy.document().then((documento) =>
    expect(documento.documentElement.scrollWidth).to.be.at.most(320),
  );
});
