import { Given, When, Then, And } from "cypress-cucumber-preprocessor/steps";

Given("que possuo acesso à API de matrículas", () => {
  expect(Cypress.env("API_URL")).to.exist;
  expect(Cypress.env("API_KEY_HEADER")).to.exist;
});

Then("retorna o status {int}", (statusCode) => {
  cy.get("@response").then((response) => {
    expect(response.status).to.eq(statusCode);
  });
});

And("a mensagem de retorno deve ser {string}", (mensagem) => {
  cy.get("@response").then((response) => {
    expect(JSON.stringify(response.body)).contain(mensagem);
  });
});

When(
  "realizo consulta de quantidade de matrículas pelo código UE válido",
  () => {
    cy.getMatriculasEscolaQuantidades(Cypress.env("UE_CODIGO")).as("response");
  },
);

When(
  "realizo consulta de quantidade de matrículas pelo código UE inválido",
  () => {
    cy.getMatriculasEscolaQuantidades(Cypress.env("UE_CODIGO_INEXISTENTE")).as(
      "response",
    );
  },
);

And("o retorno deve conter dados de quantidade de matrículas", () => {
  cy.get("@response").then((response) => {
    if (response.status === 200) {
      expect(response.body).to.exist;
      expect(response.body).to.not.be.empty;
    }
  });
});

When(
  "realizo consulta de quantidade de matrículas pelo código DRE válido",
  () => {
    cy.getMatriculasEscolaDreQuantidades(Cypress.env("DRE_CODIGO")).as(
      "response",
    );
  },
);

When(
  "realizo consulta de quantidade de matrículas pelo código DRE inválido",
  () => {
    cy.getMatriculasEscolaDreQuantidades(
      Cypress.env("DRE_CODIGO_INEXISTENTE"),
    ).as("response");
  },
);

And("o retorno deve conter dados de quantidade de matrículas por DRE", () => {
  cy.get("@response").then((response) => {
    if (response.status === 200) {
      expect(response.body).to.exist;
      expect(response.body).to.not.be.empty;
    }
  });
});

When(
  "realizo consulta de matrículas pelo ano letivo e código UE válidos",
  () => {
    cy.getMatriculas(
      Cypress.env("ANO_LETIVO"),
      Cypress.env("UE_CODIGO_MATRICULA"),
    ).as("response");
  },
);

When(
  "realizo consulta de matrículas com ano letivo e código UE inexistentes",
  () => {
    cy.getMatriculas(
      Cypress.env("ANO_LETIVO_INEXISTENTE"),
      Cypress.env("UE_CODIGO_INEXISTENTE"),
    ).as("response");
  },
);

When(
  "realizo consulta de matrículas de anos anteriores pelo ano letivo e código UE válidos",
  () => {
    cy.getMatriculasAnosAnteriores(
      Cypress.env("ANO_LETIVO"),
      Cypress.env("UE_CODIGO_MATRICULA"),
    ).as("response");
  },
);

When(
  "realizo consulta de matrículas de anos anteriores com ano letivo e código UE inexistentes",
  () => {
    cy.getMatriculasAnosAnteriores(
      Cypress.env("ANO_LETIVO_INEXISTENTE"),
      Cypress.env("UE_CODIGO_INEXISTENTE"),
    ).as("response");
  },
);

And("o retorno deve conter lista de matrículas", () => {
  cy.get("@response").then((response) => {
    if (response.status === 200) {
      expect(response.body).to.be.an("array").and.not.be.empty;
    }
  });
});

And("o retorno deve ser uma lista vazia de matrículas", () => {
  cy.get("@response").then((response) => {
    if (response.status === 200) {
      expect(response.body).to.be.an("array").and.be.empty;
    }
  });
});
