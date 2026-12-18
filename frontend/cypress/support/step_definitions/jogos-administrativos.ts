import {
  Before,
  Given,
  Then,
  When,
} from "@badeball/cypress-cucumber-preprocessor";

const administrador = {
  id: 199,
  nome: "Administração GK-199",
  email: "gk199@example.test",
  perfil: "administrador",
  data_nascimento: "1990-01-01",
};
const dadosBase = {
  categoria_id: 5,
  nome: "Trilhas da Serra",
  slug: "trilhas-da-serra",
  descricao: "Uma aventura.",
  plataforma: "PC",
  classificacao: "L",
  preco: "40.00",
  capa_url: null,
};
let jogos: (typeof dadosBase & {
  id: number;
  ativo: boolean;
  chaves_disponiveis: number;
})[];
let listagemNegada: boolean;
let precoAlterado: string;
let desativacoes: number;

const formulario = () => cy.get('[data-cy="formulario-jogo-admin"]');
const jogoDaLista = (nome: string) =>
  cy.contains('[data-cy="jogo-admin"]', nome);

function abrir() {
  cy.visit("/administracao", {
    onBeforeLoad(win) {
      win.sessionStorage.setItem(
        "gamekeys.sessao",
        JSON.stringify({
          token: "token-gk199",
          usuario: administrador,
          expiraEm: Date.now() + 3600000,
        }),
      );
    },
  });
}

Before({ tags: "@GK-199" }, () => {
  jogos = [
    { ...dadosBase, id: 17, ativo: true, chaves_disponiveis: 3 },
    {
      ...dadosBase,
      id: 18,
      nome: "Cidade de Neon",
      slug: "cidade-de-neon",
      ativo: false,
      chaves_disponiveis: 2,
    },
  ];
  listagemNegada = false;
  precoAlterado = "61.25";
  desativacoes = 0;

  cy.intercept("GET", "**/api/administracao", { body: administrador });
  cy.intercept("GET", "**/api/administracao/categorias", (req) => {
    expect(req.headers.authorization).to.eq("Bearer token-gk199");
    req.reply({ body: [{ id: 5, nome: "Aventura" }] });
  });
  cy.intercept(
    {
      method: "GET",
      pathname: "/api/administracao/jogos",
      query: { pagina: "1" },
    },
    (req) => {
      expect(req.headers.authorization).to.eq("Bearer token-gk199");
      if (listagemNegada) {
        req.reply({
          statusCode: 403,
          body: { detail: "Esta área é exclusiva de administradores." },
        });
        return;
      }
      req.reply({
        body: {
          itens: jogos,
          pagina: 1,
          por_pagina: 20,
          total: jogos.length,
          total_paginas: 1,
        },
      });
    },
  ).as("carregarJogosGk199");
  cy.intercept("POST", "**/api/administracao/jogos", (req) => {
    expect(req.headers.authorization).to.eq("Bearer token-gk199");
    expect(req.body).to.deep.equal({
      ...dadosBase,
      nome: "Novo jogo de aventura",
      slug: "novo-jogo-de-aventura",
      preco: "28.50",
    });
    const novo = { ...req.body, id: 19, ativo: true, chaves_disponiveis: 0 };
    jogos.push(novo);
    req.reply({ statusCode: 201, body: novo });
  });
  cy.intercept("PUT", "**/api/administracao/jogos/17", (req) => {
    expect(req.headers.authorization).to.eq("Bearer token-gk199");
    expect(req.body).to.deep.equal({ ...dadosBase, preco: precoAlterado });
    jogos[0] = { ...jogos[0], preco: precoAlterado };
    req.reply({ statusCode: 200, body: jogos[0] });
  });
  cy.intercept("DELETE", "**/api/administracao/jogos/17", (req) => {
    expect(req.headers.authorization).to.eq("Bearer token-gk199");
    desativacoes += 1;
    jogos[0] = { ...jogos[0], ativo: false };
    req.reply({ statusCode: 204 });
  });
});

Given("que acesso a gestão de jogos no celular", () => {
  cy.viewport(390, 844);
  abrir();
});
Given("que abro a gestão de jogos como administrador", abrir);
When("abro a gestão de jogos da GK-199", abrir);
Given("que o servidor retira a permissão de listar jogos", () => {
  listagemNegada = true;
});

Then("vejo os jogos ativos e inativos", () => {
  jogoDaLista("Trilhas da Serra")
    .should("contain.text", "Ativo")
    .and("contain.text", "3 chaves");
  jogoDaLista("Cidade de Neon").should("contain.text", "Inativo");
});
Then("a tela da gestão cabe na largura do celular", () => {
  cy.document().its("documentElement.scrollWidth").should("be.lte", 390);
  cy.screenshot("GK-199-lista-mobile", { capture: "viewport" });
});

When("cadastro um jogo com preço em reais", () => {
  cy.contains("button", "Novo jogo").click();
  formulario().within(() => {
    cy.get('[name="nome"]').type("Novo jogo de aventura");
    cy.get('[name="slug"]').type("novo-jogo-de-aventura");
    cy.get('[name="descricao"]').type(dadosBase.descricao);
    cy.get('[name="categoria_id"]').select("Aventura");
    cy.get('[name="plataforma"]').type("PC");
    cy.get('[name="preco"]').type("28,50");
    cy.get('[name="classificacao"]').select("Livre");
    cy.contains("button", "Cadastrar jogo").click();
  });
});
Then("vejo o novo jogo na lista com estoque inicial zero", () => {
  cy.contains('[role="status"]', "Jogo cadastrado.").should("be.visible");
  jogoDaLista("Novo jogo de aventura").should("contain.text", "0 chaves");
});
When("edito o preço de um jogo que tem chaves", () => {
  cy.get('[aria-label="Editar Trilhas da Serra"]').click();
  formulario().within(() => {
    cy.get('[name="preco"]').clear().type("61,25");
    cy.contains("button", "Salvar alterações").click();
  });
});
Then("vejo o preço atualizado e o estoque preservado", () => {
  jogoDaLista("Trilhas da Serra")
    .should("contain.text", "61,25")
    .and("contain.text", "3 chaves");
  cy.contains('[role="status"]', "Alterações salvas.").should("be.visible");
});

When("cancelo a desativação de um jogo", () => {
  cy.get('[aria-label="Desativar Trilhas da Serra"]').click();
  cy.get('[aria-labelledby="gestao-jogos-acao"]')
    .contains("button", "Cancelar")
    .click();
});
Then("o jogo permanece ativo", () => {
  jogoDaLista("Trilhas da Serra").should("contain.text", "Ativo");
  cy.then(() => expect(desativacoes).to.equal(0));
});
When("confirmo a desativação do jogo", () => {
  cy.get('[aria-label="Desativar Trilhas da Serra"]').click();
  cy.contains("button", "Confirmar desativação").click();
});
Then("o jogo segue na gestão como inativo com as mesmas chaves", () => {
  cy.contains('[role="status"]', "Jogo desativado.").should("be.visible");
  jogoDaLista("Trilhas da Serra")
    .should("contain.text", "Inativo")
    .and("contain.text", "3 chaves");
  cy.get('[aria-label="Desativar Trilhas da Serra"]').should("not.exist");
  cy.then(() => expect(desativacoes).to.equal(1));
});

Given("o servidor informa que o endereço do jogo já está em uso", () => {
  cy.intercept("POST", "**/api/administracao/jogos", {
    statusCode: 409,
    body: { detail: "Já existe um jogo com esse slug." },
  });
});
Then("vejo o erro em português e meus dados continuam no formulário", () => {
  formulario()
    .find('[role="alert"]')
    .should("contain.text", "Já existe um jogo com esse slug.");
  formulario()
    .find('[name="nome"]')
    .should("have.value", "Novo jogo de aventura");
  formulario().find('[name="preco"]').should("have.value", "28,50");
});
Given("minha sessão expira ao salvar um jogo", () => {
  cy.intercept("PUT", "**/api/administracao/jogos/17", {
    statusCode: 401,
    body: { detail: "Sessão expirada." },
  });
});
Then("volto ao login com retorno para a gestão de jogos", () => {
  cy.location("pathname").should("eq", "/login");
  cy.location("search").should("contain", "retorno=%2Fadministracao");
});
Then("a gestão esconde os jogos e exibe a recusa de acesso", () => {
  cy.get('[data-cy="administracao-negada"]').should("be.visible");
  cy.get('[data-cy="jogo-admin"]').should("not.exist");
});
