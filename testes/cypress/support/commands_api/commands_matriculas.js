Cypress.Commands.add("getMatriculasEscolaQuantidades", (codigoUe) => {
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/matriculas/escolas/${codigoUe}/quantidades`,
    headers: {
      accept: "application/json",
      [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
    },
    failOnStatusCode: false,
    timeout: 120000,
  });
});

Cypress.Commands.add("getMatriculasEscolaDreQuantidades", (dreCodigo) => {
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/matriculas/escolas/dre/${dreCodigo}/quantidades`,
    headers: {
      accept: "application/json",
      [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
    },
    failOnStatusCode: false,
  });
});

Cypress.Commands.add("getMatriculas", (anoLetivo, ueCodigo) => {
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/matriculas`,
    qs: { anoLetivo, ueCodigo },
    headers: {
      accept: "application/json",
      [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
    },
    failOnStatusCode: false,
  });
});

Cypress.Commands.add("getMatriculasAnosAnteriores", (anoLetivo, ueCodigo) => {
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/matriculas/anos-anteriores`,
    qs: { anoLetivo, ueCodigo },
    headers: {
      accept: "application/json",
      [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
    },
    failOnStatusCode: false,
  });
});
