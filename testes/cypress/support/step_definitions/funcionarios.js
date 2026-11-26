import { Given, When, Then, And } from "cypress-cucumber-preprocessor/steps";

// ========================================
// ACESSO API
// ========================================

Given("que possuo acesso à API de funcionários", () => {
  expect(Cypress.env("API_URL")).to.exist;
  expect(Cypress.env("API_KEY_HEADER")).to.exist;
  cy.log(
    "Acesso à API de funcionários garantido via API_KEY configurada no ambiente",
  );
});

const listaCheck = () => {
  cy.get("@response").then((response) => {
    if (response.status === 200) {
      expect(response.body).to.be.an("array");
      if (response.body.length > 0) {
        expect(response.body).not.be.empty;
      }
    }
  });
};

const dadosCheck = () => {
  cy.get("@response").then((response) => {
    if (response.status === 200) {
      expect(response.body).to.exist;
      expect(response.body).to.not.be.empty;
    }
  });
};

When("realizo consulta de nome do servidor", () => {
  cy.getNomeServidor(true).as("response");
});

When("realizo consulta de nome do servidor não encontrado", () => {
  cy.getNomeServidor(false).as("response");
});

When("realizo consulta de nome do funcionário no EOL", () => {
  cy.getFuncionarioNomeEol(true).as("response");
});

When("realizo consulta de nome do funcionário no EOL não encontrado", () => {
  cy.getFuncionarioNomeEol(false).as("response");
});

When("realizo consulta de funcionários por RFs", () => {
  cy.postBuscarPorListaRf(true).as("response");
});

When("realizo consulta de funcionários por RFs com RFs inválidos", () => {
  cy.postBuscarPorListaRf(false).as("response");
});

Then("retorna o status 200", function () {
  cy.get("@response").then((response) => {
    expect(response.status).to.eq(200);
  });
});

Then("retorna o status 204", function () {
  cy.get("@response").then((response) => {
    expect(response.status).to.eq(204);
  });
});

Then("retorna o status 400", function () {
  cy.get("@response").then((response) => {
    expect(response.status).to.eq(400);
  });
});

Then("retorna o status 404", function () {
  cy.get("@response").then((response) => {
    expect(response.status).to.eq(404);
  });
});

And("o retorno deve ser verdadeiro", () => {
  cy.get("@response").then((response) => {
    if (response.status === 200) {
      expect(response.body).to.be.true;
    }
  });
});

And("o retorno deve ser falso", () => {
  cy.get("@response").then((response) => {
    if (response.status === 200) {
      expect(response.body).to.be.false;
    }
  });
});

And("o retorno deve conter o nome do funcionário", () => {
  cy.get("@response").then((response) => {
    if (response.status === 200) {
      expect(response.body).to.exist;
      expect(response.body).to.be.a("string");
    }
  });
});

And("o retorno deve conter os RFs dos funcionários", () => {
  cy.get("@response").then((response) => {
    if (response.status === 200) {
      expect(response.body).to.exist;
      expect(response.body).to.be.an("array");
      expect(response.body.length).to.be.greaterThan(0);
    }
  });
});

// GET /api/funcionarios/DadosSigpae/{codigo_rf}
When("realizo consulta de dados Sigpae do funcionário com RF válido", () => {
  cy.getFuncionarioDadosSigpae(Cypress.env("REGISTRO_FUNCIONAL")).as(
    "response",
  );
});

When(
  "realizo consulta de dados Sigpae do funcionário com RF inexistente",
  () => {
    cy.getFuncionarioDadosSigpae(
      Cypress.env("REGISTRO_FUNCIONAL_INEXISTENTE"),
    ).as("response");
  },
);

And("o retorno deve conter dados Sigpae do funcionário", dadosCheck);

// GET /api/funcionarios/atribuicao/{registro_funcional}/cargo/{codigo_cargo}
When(
  "realizo consulta de atribuição do funcionário por cargo com RF e código do cargo válidos",
  () => {
    cy.getFuncionarioAtribuicaoCargo(
      Cypress.env("REGISTRO_FUNCIONAL"),
      Cypress.env("CARGO_CODIGO"),
    ).as("response");
  },
);

When(
  "realizo consulta de atribuição do funcionário por cargo com RF e código do cargo inexistentes",
  () => {
    cy.getFuncionarioAtribuicaoCargo(
      Cypress.env("REGISTRO_FUNCIONAL_INEXISTENTE"),
      Cypress.env("CARGO_CODIGO_INEXISTENTE"),
    ).as("response");
  },
);

When(
  "realizo consulta de atribuição do funcionário por cargo com formato de código do cargo inválido",
  () => {
    cy.getFuncionarioAtribuicaoCargo(
      Cypress.env("REGISTRO_FUNCIONAL"),
      Cypress.env("CARGO_CODIGO_FORMATO_INVALIDO"),
    ).as("response");
  },
);

And(
  "o retorno deve conter lista de atribuições do funcionário por cargo",
  listaCheck,
);

// GET /api/funcionarios/cargo/{registro_funcional}
When("realizo consulta de cargos do funcionário com RF válido", () => {
  cy.getFuncionarioCargos(Cypress.env("REGISTRO_FUNCIONAL")).as("response");
});

When("realizo consulta de cargos do funcionário com RF inexistente", () => {
  cy.getFuncionarioCargos(Cypress.env("REGISTRO_FUNCIONAL_INEXISTENTE")).as(
    "response",
  );
});

And("o retorno deve conter lista de cargos do funcionário", listaCheck);

// GET /api/funcionarios/cargos/{codigo_cargo}
When("realizo consulta de funcionários por código do cargo válido", () => {
  cy.getFuncionariosPorCodigoCargo(Cypress.env("CARGO_CODIGO")).as("response");
});

When("realizo consulta de funcionários por código do cargo inexistente", () => {
  cy.getFuncionariosPorCodigoCargo(Cypress.env("CARGO_CODIGO_INEXISTENTE")).as(
    "response",
  );
});

When(
  "realizo consulta de funcionários por código do cargo com formato inválido",
  () => {
    cy.getFuncionariosPorCodigoCargo("sasas").as("response");
  },
);

And("o retorno deve conter lista de funcionários por cargo", listaCheck);

// GET /api/funcionarios/funcionario-externo/{cpf}
When("realizo consulta de funcionário externo com CPF válido", () => {
  cy.getFuncionarioExterno(Cypress.env("CPF_FUNCIONARIO_EXTERNO")).as(
    "response",
  );
});

When("realizo consulta de funcionário externo com CPF inexistente", () => {
  cy.getFuncionarioExterno(Cypress.env("CPF_FUNCIONARIO_INEXISTENTE")).as(
    "response",
  );
});

And("o retorno deve conter dados do funcionário externo", dadosCheck);

// GET /api/funcionarios/perfis/{id_perfil}?CodigoRf={rf}
When(
  "realizo consulta de perfil do funcionário com id do perfil e RF válidos",
  () => {
    cy.getFuncionarioPerfil(
      Cypress.env("PERFIL_ID"),
      Cypress.env("REGISTRO_FUNCIONAL"),
    ).as("response");
  },
);

When(
  "realizo consulta de perfil do funcionário com id do perfil e RF inexistentes",
  () => {
    cy.getFuncionarioPerfil(
      Cypress.env("PERFIL_ID_INEXISTENTE"),
      Cypress.env("REGISTRO_FUNCIONAL_INEXISTENTE"),
    ).as("response");
  },
);

When("realizo consulta de perfil do funcionário sem informar o RF", () => {
  cy.getFuncionarioPerfil(Cypress.env("PERFIL_ID")).as("response");
});

And("o retorno deve conter dados do perfil do funcionário", dadosCheck);

// GET /api/funcionarios/perfis/{id_perfil}/dres/{codigo_dre}
When(
  "realizo consulta de perfil do funcionário por DRE com id do perfil e código DRE válidos",
  () => {
    cy.getFuncionarioPerfilDre(
      Cypress.env("ID_PERFIL"),
      Cypress.env("DRE_CODIGO"),
    ).as("response");
  },
);

When(
  "realizo consulta de perfil do funcionário por DRE com id do perfil e código DRE inexistentes",
  () => {
    cy.getFuncionarioPerfilDre("1", "1").as("response");
  },
);

And("o retorno deve conter dados do perfil do funcionário por DRE", dadosCheck);

// GET /api/funcionarios/registros-funcionais/conecta-formacao?codigos_cargos={cargo}
When(
  "realizo consulta de registros funcionais do Conecta Formação com código do cargo válido",
  () => {
    cy.getRegistrosFuncionaisConectaFormacao(Cypress.env("CARGO_CODIGO")).as(
      "response",
    );
  },
);

When(
  "realizo consulta de registros funcionais do Conecta Formação com código do cargo inexistente",
  () => {
    cy.getRegistrosFuncionaisConectaFormacao(
      Cypress.env("CARGO_CODIGO_INEXISTENTE"),
    ).as("response");
  },
);

When(
  "realizo consulta de registros funcionais do Conecta Formação sem informar o código do cargo",
  () => {
    cy.getRegistrosFuncionaisConectaFormacao().as("response");
  },
);

And(
  "o retorno deve conter lista de registros funcionais do Conecta Formação",
  listaCheck,
);

// GET /api/funcionarios/turmas/{codigo_turma}/disciplinas
When(
  "realizo consulta de disciplinas da turma com código da turma válido",
  () => {
    cy.getFuncionarioTurmaDisciplinas(Cypress.env("TURMA_CODIGO")).as(
      "response",
    );
  },
);

When(
  "realizo consulta de disciplinas da turma com código da turma inexistente",
  () => {
    cy.getFuncionarioTurmaDisciplinas(
      Cypress.env("TURMA_CODIGO_INEXISTENTE"),
    ).as("response");
  },
);

And("o retorno deve conter lista de disciplinas da turma", listaCheck);

// GET /api/funcionarios/{login}/perfis/{id_perfil}/turmas
When(
  "realizo consulta de turmas do funcionário por perfil com login e id do perfil válidos",
  () => {
    cy.getFuncionarioPerfilTurmas(
      Cypress.env("REGISTRO_FUNCIONAL"),
      Cypress.env("ID_PERFIL"),
    ).as("response");
  },
);

When(
  "realizo consulta de turmas do funcionário por perfil com login e id do perfil inválidos",
  () => {
    cy.getFuncionarioPerfilTurmas(
      Cypress.env("LOGIN_FUNCIONARIO_INEXISTENTE"),
      Cypress.env("PERFIL_ID_INEXISTENTE"),
    ).as("response");
  },
);

And("o retorno deve conter dados de abrangência do funcionário", dadosCheck);

And("o retorno deve conter abrangência nula e lista de dres vazia", () => {
  cy.get("@response").then((response) => {
    expect(response.body).to.deep.equal({ abrangencia: null, dres: [] });
  });
});

// GET /api/funcionarios/{login}/perfis/{id_perfil}/turmas/{codigo_turma}/disciplinas
When(
  "realizo consulta de disciplinas da turma do funcionário por perfil com login, id do perfil e turma válidos",
  () => {
    cy.getFuncionarioPerfilTurmaDisciplinas(
      Cypress.env("REGISTRO_FUNCIONAL"),
      Cypress.env("ID_PERFIL"),
      Cypress.env("TURMA_CODIGO_DISCIPLINA"),
    ).as("response");
  },
);

When(
  "realizo consulta de disciplinas da turma do funcionário por perfil com login, id do perfil e turma inexistentes",
  () => {
    cy.getFuncionarioPerfilTurmaDisciplinas(
      Cypress.env("LOGIN_FUNCIONARIO_INEXISTENTE"),
      Cypress.env("PERFIL_ID_INEXISTENTE"),
      Cypress.env("TURMA_CODIGO_INEXISTENTE"),
    ).as("response");
  },
);

And(
  "o retorno deve conter lista de disciplinas da turma do funcionário",
  listaCheck,
);

// GET /api/funcionarios/{login}/perfis/{id_perfil}/turmas/{codigo_turma}/disciplinas/planejamento
When(
  "realizo consulta de planejamento de disciplinas da turma do funcionário com login, id do perfil e turma válidos",
  () => {
    cy.getFuncionarioPerfilTurmaDisciplinasPlanejamento(
      Cypress.env("REGISTRO_FUNCIONAL"),
      Cypress.env("ID_PERFIL"),
      Cypress.env("TURMA_CODIGO_DISCIPLINA"),
    ).as("response");
  },
);

When(
  "realizo consulta de planejamento de disciplinas da turma do funcionário com login, id do perfil e turma inexistentes",
  () => {
    cy.getFuncionarioPerfilTurmaDisciplinasPlanejamento(
      Cypress.env("LOGIN_FUNCIONARIO_INEXISTENTE"),
      Cypress.env("PERFIL_ID_INEXISTENTE"),
      Cypress.env("TURMA_CODIGO_INEXISTENTE"),
    ).as("response");
  },
);

And(
  "o retorno deve conter lista de planejamento de disciplinas da turma",
  listaCheck,
);

And("o retorno deve informar que o campo não pode estar em branco", () => {
  cy.get("@response").then((response) => {
    expect(response.body).to.deep.equal({
      0: ["Este campo pode não estar em branco."],
    });
  });
});

// POST /api/funcionarios/BuscarPorListaLogin
When(
  "realizo envio de busca de funcionários por lista de login com RF válido",
  () => {
    cy.postFuncionariosBuscarPorListaLogin([
      `${Cypress.env("REGISTRO_FUNCIONAL")}`,
    ]).as("response");
  },
);

When(
  "realizo envio de busca de funcionários por lista de login com RF inexistente",
  () => {
    cy.postFuncionariosBuscarPorListaLogin([
      `${Cypress.env("REGISTRO_FUNCIONAL_INEXISTENTE")}`,
    ]).as("response");
  },
);

When(
  "realizo envio de busca de funcionários por lista de login sem informar o RF",
  () => {
    cy.postFuncionariosBuscarPorListaLogin([]).as("response");
  },
);

When(
  "realizo envio de busca de funcionários por lista de login com RF vazio",
  () => {
    cy.postFuncionariosBuscarPorListaLogin([""]).as("response");
  },
);

And("o retorno deve conter lista de funcionários por login", listaCheck);

// POST /api/funcionarios/BuscarTurmasElegiveis
When(
  "realizo envio de busca de turmas elegíveis com RF, código da turma e componente curricular válidos",
  () => {
    cy.postFuncionariosBuscarTurmasElegiveis({
      CodigoRf: `${Cypress.env("REGISTRO_FUNCIONAL")}`,
      CodigoTurma: Number(Cypress.env("TURMA_CODIGO_DISCIPLINA")),
      ComponenteCurricular: Number(Cypress.env("COMPONENTE_CURRICULAR_ID")),
    }).as("response");
  },
);

When(
  "realizo envio de busca de turmas elegíveis com RF, código da turma e componente curricular inexistentes",
  () => {
    cy.postFuncionariosBuscarTurmasElegiveis({
      CodigoRf: `${Cypress.env("REGISTRO_FUNCIONAL_INEXISTENTE")}`,
      CodigoTurma: Number(Cypress.env("TURMA_CODIGO_INEXISTENTE")),
      ComponenteCurricular: Number(
        Cypress.env("COMPONENTE_CURRICULAR_INEXISTENTE"),
      ),
    }).as("response");
  },
);

And("o retorno deve conter dados de turmas elegíveis", dadosCheck);

// POST /api/funcionarios/admins/sme
When(
  "realizo envio de busca de administradores SME com id do perfil válido",
  () => {
    cy.postFuncionariosAdminsSme([`${Cypress.env("ID_PERFIL")}`]).as(
      "response",
    );
  },
);

When(
  "realizo envio de busca de administradores SME com id do perfil inexistente",
  () => {
    cy.postFuncionariosAdminsSme([
      `${Cypress.env("PERFIL_ID_INEXISTENTE")}`,
    ]).as("response");
  },
);

When(
  "realizo envio de busca de administradores SME com id do perfil vazio",
  () => {
    cy.postFuncionariosAdminsSme([""]).as("response");
  },
);

And("o retorno deve conter lista de administradores SME", listaCheck);

// POST /api/funcionarios/supervisores/{codigo_dre}
When(
  "realizo envio de busca de supervisores com código DRE e código do supervisor válidos",
  () => {
    cy.postFuncionariosSupervisores(Cypress.env("DRE_CODIGO"), [
      `${Cypress.env("SUPERVISOR_CODIGO")}`,
    ]).as("response");
  },
);

When(
  "realizo envio de busca de supervisores com código DRE e código do supervisor inexistentes",
  () => {
    cy.postFuncionariosSupervisores(Cypress.env("DRE_CODIGO_INEXISTENTE"), [
      `${Cypress.env("SUPERVISOR_CODIGO_INEXISTENTE")}`,
    ]).as("response");
  },
);

And("o retorno deve conter lista de supervisores", listaCheck);

// POST /api/funcionarios/turmas
When("realizo envio de busca de turmas dos funcionários com UE válida", () => {
  cy.postFuncionariosTurmas([`${Cypress.env("UE_CODIGO_FUNCIONARIOS")}`]).as(
    "response",
  );
});

When(
  "realizo envio de busca de turmas dos funcionários com UE inexistente",
  () => {
    cy.postFuncionariosTurmas([`${Cypress.env("UE_CODIGO_INEXISTENTE")}`]).as(
      "response",
    );
  },
);

When("realizo envio de busca de turmas dos funcionários com UE vazia", () => {
  cy.postFuncionariosTurmas([""]).as("response");
});

And("o retorno deve conter dados de turmas dos funcionários", dadosCheck);
