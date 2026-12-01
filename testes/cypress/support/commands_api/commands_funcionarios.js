const headersPadrao = () => ({
  accept: "application/json",
  "Content-Type": "application/json",
  [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
});

const headersPost = () => ({
  accept: "application/json",
  [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
  "Content-Type": "application/json",
  "X-CSRFTOKEN": Cypress.env("CSRF_TOKEN"),
});

Cypress.Commands.add("getNomeServidor", (valor) => {
  let rf = valor === true ? `${Cypress.env("REGISTRO_FUNCIONAL")}` : "0000000";
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/funcionarios/nome-servidor/${rf}`,
    headers: headersPadrao(),
    failOnStatusCode: false,
  });
});

Cypress.Commands.add("getFuncionarioNomeEol", (valor) => {
  let rf = valor === true ? `${Cypress.env("REGISTRO_FUNCIONAL")}` : "0000000";
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/funcionarios/nome-usuario-eol/${rf}`,
    headers: headersPadrao(),
    failOnStatusCode: false,
  });
});

Cypress.Commands.add("postBuscarPorListaRf", (valor) => {
  let rf =
    valor === true
      ? `${Cypress.env("UE_TURMAS_CODIGO")}`
      : ["242257", "212121"];
  return cy.request({
    method: "POST",
    url: `${Cypress.env("API_URL")}/api/funcionarios/BuscarPorListaRF`,
    headers: headersPadrao(),
    body: rf,
    failOnStatusCode: false,
  });
});

Cypress.Commands.add("getFuncionarioDadosSigpae", (codigoRf) => {
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/funcionarios/DadosSigpae/${codigoRf}`,
    headers: headersPadrao(),
    failOnStatusCode: false,
  });
});

Cypress.Commands.add(
  "getFuncionarioAtribuicaoCargo",
  (registroFuncional, codigoCargo) => {
    return cy.request({
      method: "GET",
      url: `${Cypress.env(
        "API_URL",
      )}/api/funcionarios/atribuicao/${registroFuncional}/cargo/${codigoCargo}`,
      headers: headersPadrao(),
      failOnStatusCode: false,
    });
  },
);

Cypress.Commands.add("getFuncionarioCargos", (registroFuncional) => {
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/funcionarios/cargo/${registroFuncional}`,
    headers: headersPadrao(),
    failOnStatusCode: false,
  });
});

Cypress.Commands.add("getFuncionariosPorCodigoCargo", (codigoCargo) => {
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/funcionarios/cargos/${codigoCargo}`,
    headers: headersPadrao(),
    failOnStatusCode: false,
  });
});

Cypress.Commands.add("getFuncionarioExterno", (cpf) => {
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/funcionarios/funcionario-externo/${cpf}`,
    headers: headersPadrao(),
    failOnStatusCode: false,
  });
});

Cypress.Commands.add("getFuncionarioPerfil", (idPerfil, codigoRf) => {
  const opcoes = {
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/funcionarios/perfis/${idPerfil}`,
    headers: headersPadrao(),
    failOnStatusCode: false,
  };
  if (codigoRf) {
    opcoes.qs = { CodigoRf: codigoRf };
  }
  return cy.request(opcoes);
});

Cypress.Commands.add("getFuncionarioPerfilDre", (idPerfil, codigoDre) => {
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/funcionarios/perfis/${idPerfil}/dres/${codigoDre}`,
    headers: headersPadrao(),
    failOnStatusCode: false,
  });
});

Cypress.Commands.add("getRegistrosFuncionaisConectaFormacao", (codigoCargo) => {
  const opcoes = {
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/funcionarios/registros-funcionais/conecta-formacao`,
    headers: headersPadrao(),
    failOnStatusCode: false,
  };
  if (codigoCargo) {
    opcoes.qs = { codigos_cargos: codigoCargo };
  }
  return cy.request(opcoes);
});

Cypress.Commands.add("getFuncionarioTurmaDisciplinas", (codigoTurma) => {
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/funcionarios/turmas/${codigoTurma}/disciplinas`,
    headers: headersPadrao(),
    failOnStatusCode: false,
  });
});

Cypress.Commands.add("getFuncionarioPerfilTurmas", (login, idPerfil) => {
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/funcionarios/${login}/perfis/${idPerfil}/turmas`,
    headers: headersPadrao(),
    failOnStatusCode: false,
  });
});

Cypress.Commands.add(
  "getFuncionarioPerfilTurmaDisciplinas",
  (login, idPerfil, codigoTurma) => {
    return cy.request({
      method: "GET",
      url: `${Cypress.env(
        "API_URL",
      )}/api/funcionarios/${login}/perfis/${idPerfil}/turmas/${codigoTurma}/disciplinas`,
      headers: headersPadrao(),
      failOnStatusCode: false,
    });
  },
);

Cypress.Commands.add(
  "getFuncionarioPerfilTurmaDisciplinasPlanejamento",
  (login, idPerfil, codigoTurma) => {
    return cy.request({
      method: "GET",
      url: `${Cypress.env(
        "API_URL",
      )}/api/funcionarios/${login}/perfis/${idPerfil}/turmas/${codigoTurma}/disciplinas/planejamento`,
      headers: headersPadrao(),
      failOnStatusCode: false,
    });
  },
);

Cypress.Commands.add("postFuncionariosBuscarPorListaLogin", (body) => {
  return cy.request({
    method: "POST",
    url: `${Cypress.env("API_URL")}/api/funcionarios/BuscarPorListaLogin`,
    headers: headersPost(),
    body: body,
    failOnStatusCode: false,
  });
});

Cypress.Commands.add("postFuncionariosBuscarTurmasElegiveis", (body) => {
  return cy.request({
    method: "POST",
    url: `${Cypress.env("API_URL")}/api/funcionarios/BuscarTurmasElegiveis`,
    headers: headersPost(),
    body: body,
    failOnStatusCode: false,
  });
});

Cypress.Commands.add("postFuncionariosAdminsSme", (body) => {
  return cy.request({
    method: "POST",
    url: `${Cypress.env("API_URL")}/api/funcionarios/admins/sme`,
    headers: headersPost(),
    body: body,
    failOnStatusCode: false,
  });
});

Cypress.Commands.add("postFuncionariosSupervisores", (codigoDre, body) => {
  return cy.request({
    method: "POST",
    url: `${Cypress.env("API_URL")}/api/funcionarios/supervisores/${codigoDre}`,
    headers: headersPost(),
    body: body,
    failOnStatusCode: false,
  });
});

Cypress.Commands.add("postFuncionariosTurmas", (body) => {
  return cy.request({
    method: "POST",
    url: `${Cypress.env("API_URL")}/api/funcionarios/turmas`,
    headers: headersPost(),
    body: body,
    failOnStatusCode: false,
  });
});
