Cypress.Commands.add("getAlunoInformacoes", (valor) => {
  let codigo = valor === true ? `${Cypress.env("CODIGO_ALUNO")}` : "010101001";
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/alunos/${codigo}/informacoes`,
    headers: {
      accept: "application/json",
      [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
    },
    failOnStatusCode: false,
  });
});

Cypress.Commands.add("getAlunoNecessidadesEspeciais", () => {
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/alunos/${Cypress.env("CODIGO_ALUNO")}/necessidades-especiais`,
    headers: {
      accept: "application/json",
      [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
    },
    failOnStatusCode: false,
  });
});

Cypress.Commands.add("getAlunosPorCodigos", () => {
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/alunos/alunos`,
    qs: { codigos_aluno: [Cypress.env("CODIGO_ALUNO")] },
    headers: {
      accept: "application/json",
      [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
    },
    failOnStatusCode: false,
  });
});

Cypress.Commands.add("getAlunosPapAnoCorrente", () => {
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/alunos/pap/ano-corrente`,
    headers: {
      accept: "application/json",
      [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
    },
    failOnStatusCode: false,
  });
});

Cypress.Commands.add("getAlunosPapPorAnoLetivo", () => {
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/alunos/pap/ano-letivo/${Cypress.env("ANO_LETIVO")}`,
    headers: {
      accept: "application/json",
      [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
    },
    failOnStatusCode: false,
  });
});

Cypress.Commands.add("getAlunoSrmPaee", (valor) => {
  let codigo = valor === true ? `${Cypress.env("CODIGO_ALUNO")}` : "0";
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/alunos/srm-paee/aluno/${codigo}`,
    headers: {
      accept: "application/json",
      [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
    },
    failOnStatusCode: false,
  });
});

Cypress.Commands.add("getAlunoTurmas", () => {
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/alunos/${Cypress.env("CODIGO_ALUNO")}/turmas`,
    headers: {
      accept: "application/json",
      [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
    },
    failOnStatusCode: false,
  });
});

Cypress.Commands.add("getTurmasPapPorAnoLetivoEEscola", () => {
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/alunos/turmas-pap/${Cypress.env("ANO_LETIVO")}/ues/${Cypress.env("CODIGO_ESCOLA")}`,
    headers: {
      accept: "application/json",
      [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
    },
    failOnStatusCode: false,
  });
});

Cypress.Commands.add("getComponentesTurmasProgramaAluno", () => {
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/alunos/${Cypress.env("CODIGO_ALUNO")}/turmas-programa/${Cypress.env("ANO_LETIVO")}/componentes-curriculares`,
    headers: {
      accept: "application/json",
      [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
    },
    failOnStatusCode: false,
  });
});

Cypress.Commands.add("getVerificacaoAlunosTurmasPap", () => {
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/alunos/alunos-pap/${Cypress.env("ANO_LETIVO")}`,
    qs: { codigos_alunos: [Cypress.env("CODIGO_ALUNO")] },
    headers: {
      accept: "application/json",
      [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
    },
    failOnStatusCode: false,
  });
});

Cypress.Commands.add("getAlunosMatriculadosQuantidade", (ano) => {
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/alunos/ano-letivo/${ano}/matriculados/quantidade`,
    headers: {
      accept: "application/json",
      [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
    },
    failOnStatusCode: false,
  });
});

Cypress.Commands.add(
  "getAlunosMatriculados",
  (ano, componentesCurriculares) => {
    return cy.request({
      method: "GET",
      url: `${Cypress.env(
        "API_URL",
      )}/api/alunos/ano-letivo/${ano}/matriculados?componentes_curriculares=${componentesCurriculares}`,
      headers: {
        accept: "application/json",
        [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
      },
      failOnStatusCode: false,
    });
  },
);

Cypress.Commands.add("getAlunosPorCodigo", (ano, codigoAluno) => {
  return cy.request({
    method: "GET",
    url: `${Cypress.env(
      "API_URL",
    )}/api/alunos/anoLetivo/${ano}/alunos?codigos_aluno=${codigoAluno}`,
    headers: {
      accept: "application/json",
      [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
    },
    failOnStatusCode: false,
  });
});

Cypress.Commands.add("getDadosAcompanhamentoEscolar", (queryParams = "") => {
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/alunos/dados-acompanhamento-escolar${queryParams}`,
    headers: {
      accept: "application/json",
      [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
    },
    failOnStatusCode: false,
  });
});

Cypress.Commands.add("getResponsaveis", (queryParams = "") => {
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/alunos/responsaveis${queryParams}`,
    headers: {
      accept: "application/json",
      [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
    },
    failOnStatusCode: false,
  });
});

Cypress.Commands.add("getResponsavelResumido", (cpf) => {
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/alunos/responsaveis/${cpf}/resumido`,
    headers: {
      accept: "application/json",
      [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
    },
    failOnStatusCode: false,
  });
});

/////NOVOS

Cypress.Commands.add("getAlunosAtivosTurma", (codigoTurma) => {
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/alunos/turmas/${codigoTurma}/ativos`,
    headers: {
      accept: "application/json",
      [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
    },
    failOnStatusCode: false,
  });
});

Cypress.Commands.add(
  "getAlunosAtivosTurmaPorData",
  (codigoTurma, dataReferenciaFim) => {
    return cy.request({
      method: "GET",
      url: `${Cypress.env(
        "API_URL",
      )}/api/alunos/turmas/${codigoTurma}/ativos/${dataReferenciaFim}`,
      headers: {
        accept: "application/json",
        [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
      },
      failOnStatusCode: false,
    });
  },
);

Cypress.Commands.add(
  "getTurmasAlunoPorUeAnoLetivo",
  (codigoUe, anoLetivo, nomeAluno) => {
    let query = nomeAluno ? `?nome_aluno=${nomeAluno}` : "";
    return cy.request({
      method: "GET",
      url: `${Cypress.env(
        "API_URL",
      )}/api/alunos/ues/${codigoUe}/anosLetivos/${anoLetivo}${query}`,
      headers: {
        accept: "application/json",
        [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
      },
      failOnStatusCode: false,
    });
  },
);

Cypress.Commands.add(
  "getTotalAlunosAtivosPeriodo",
  (anoTurma, anoLetivo, dataInicio, dataFim) => {
    return cy.request({
      method: "GET",
      url: `${Cypress.env("API_URL")}/api/alunos/ativos/anos/${anoTurma}/anos-letivos/${anoLetivo}/inicio/${dataInicio}/fim/${dataFim}`,
      headers: {
        accept: "application/json",
        [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
      },
      failOnStatusCode: false,
    });
  },
);

Cypress.Commands.add("getTurmasSrmERegularAluno", (codigoAluno) => {
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/alunos/paee/turma-srm-e-regular/aluno/${codigoAluno}`,
    headers: {
      accept: "application/json",
      [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
    },
    failOnStatusCode: false,
  });
});

Cypress.Commands.add("getDadosResponsavel", (cpfResponsavel) => {
  return cy.request({
    method: "GET",
    url: `${Cypress.env("API_URL")}/api/alunos/responsaveis/${cpfResponsavel}`,
    headers: {
      accept: "application/json",
      [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
    },
    failOnStatusCode: false,
  });
});

Cypress.Commands.add(
  "getAlunosAutocompleteUeAnoLetivo",
  (codigoUe, anoLetivo, porSituacao = false) => {
    const sufixo = porSituacao ? "/autocomplete-por-situacao" : "/autocomplete";
    return cy.request({
      method: "GET",
      url: `${Cypress.env(
        "API_URL",
      )}/api/alunos/ues/${codigoUe}/anosLetivos/${anoLetivo}${sufixo}`,
      qs: porSituacao ? { somente_ativos: true } : {},
      headers: {
        accept: "application/json",
        [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
      },
      failOnStatusCode: false,
    });
  },
);

Cypress.Commands.add("getAlunosAutocompleteAtivos", (codigoUe, nomeAluno) => {
  return cy.request({
    method: "GET",
    url: `${Cypress.env(
      "API_URL",
    )}/api/alunos/ues/${codigoUe}/autocomplete/ativos`,
    qs: { alunoNome: nomeAluno },
    headers: {
      accept: "application/json",
      [Cypress.env("API_KEY_HEADER")]: Cypress.env("API_KEY"),
    },
    failOnStatusCode: false,
  });
});
