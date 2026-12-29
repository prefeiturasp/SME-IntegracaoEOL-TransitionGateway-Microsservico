# language: pt

Funcionalidade: API - Funcionários

  Cenário: Validar nome do servidor
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de nome do servidor
    Então retorna o status 200
    E o retorno deve conter nome e cpf

  Cenário: Validar nome do servidor não encontrado
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de nome do servidor não encontrado
    Então retorna o status 204

  Cenário: Validar nome do funcionário no EOL
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de nome do funcionário no EOL
    Então retorna o status 200
    E o retorno deve conter o nome do funcionário

  Cenário: Validar nome do funcionário no EOL não encontrado
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de nome do funcionário no EOL não encontrado
    Então retorna o status 204

  Cenário: Validar funcionários pelos RFs informados
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de funcionários por RFs
    Então retorna o status 200
    E o retorno deve conter os RFs dos funcionários

  Cenário: Validar funcionários por RFs informados não encontrados
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de funcionários por RFs com RFs inválidos
    Então retorna o status 200
    E o retorno deve ser vazio

  Cenário: Validar dados Sigpae do funcionário com RF válido
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de dados Sigpae do funcionário com RF válido
    Então retorna o status 200
    E o retorno deve conter dados Sigpae do funcionário

  Cenário: Validar erro ao consultar dados Sigpae do funcionário com RF inexistente
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de dados Sigpae do funcionário com RF inexistente
    Então retorna o status 601
    E a mensagem de retorno deve ser "Sem informações na base de dados para o Código Rf informado"

  Cenário: Validar atribuição do funcionário por cargo com RF e código do cargo válidos
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de atribuição do funcionário por cargo com RF e código do cargo válidos
    Então retorna o status 200
    E o retorno deve conter lista de atribuições do funcionário por cargo

  Cenário: Validar retorno vazio de atribuição do funcionário por cargo com RF e código do cargo inexistentes
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de atribuição do funcionário por cargo com RF e código do cargo inexistentes
    Então retorna o status 200
    E o retorno deve ser uma lista vazia

  @ignore
  Cenário: Validar erro ao consultar atribuição do funcionário por cargo com formato de código do cargo inválido
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de atribuição do funcionário por cargo com formato de código do cargo inválido
    Então retorna o status 400

  Cenário: Validar cargos do funcionário com RF válido
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de cargos do funcionário com RF válido
    Então retorna o status 200
    E o retorno deve conter lista de cargos do funcionário

  Cenário: Validar retorno vazio de cargos do funcionário com RF inexistente
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de cargos do funcionário com RF inexistente
    Então retorna o status 200
    E o retorno deve ser uma lista vazia

  Cenário: Validar funcionários por código do cargo válido
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de funcionários por código do cargo válido
    Então retorna o status 200
    E o retorno deve conter lista de funcionários por cargo

  Cenário: Validar retorno vazio de funcionários por código do cargo inexistente
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de funcionários por código do cargo inexistente
    Então retorna o status 200
    E o retorno deve ser uma lista vazia

  @ignore
  Cenário: Validar erro ao consultar funcionários por código do cargo com formato inválido
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de funcionários por código do cargo com formato inválido
    Então retorna o status 400

  Cenário: Validar funcionário externo com CPF válido
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de funcionário externo com CPF válido
    Então retorna o status 200
    E o retorno deve conter dados do funcionário externo

  Cenário: Validar retorno vazio de funcionário externo com CPF inexistente
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de funcionário externo com CPF inexistente
    Então retorna o status 204

  Cenário: Validar perfil do funcionário com id do perfil e RF válidos
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de perfil do funcionário com id do perfil e RF válidos
    Então retorna o status 200
    E o retorno deve conter dados do perfil do funcionário

  Cenário: Validar retorno vazio de perfil do funcionário com id do perfil e RF inexistentes
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de perfil do funcionário com id do perfil e RF inexistentes
    Então retorna o status 200
    E o retorno deve ser uma lista vazia

  Cenário: Validar erro ao consultar perfil do funcionário sem informar o RF
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de perfil do funcionário sem informar o RF
    Então retorna o status 400

  Cenário: Validar perfil do funcionário por DRE com id do perfil e código DRE válidos
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de perfil do funcionário por DRE com id do perfil e código DRE válidos
    Então retorna o status 200
    E o retorno deve conter dados do perfil do funcionário por DRE

  @ignore
  Cenário: Validar retorno vazio de perfil do funcionário por DRE com id do perfil e código DRE inexistentes
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de perfil do funcionário por DRE com id do perfil e código DRE inexistentes
    Então retorna o status 200
    E o retorno deve ser uma lista vazia

  Cenário: Validar registros funcionais do Conecta Formação com código do cargo válido
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de registros funcionais do Conecta Formação com código do cargo válido
    Então retorna o status 200
    E o retorno deve conter lista de registros funcionais do Conecta Formação

  Cenário: Validar retorno vazio de registros funcionais do Conecta Formação com código do cargo inexistente
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de registros funcionais do Conecta Formação com código do cargo inexistente
    Então retorna o status 200
    E o retorno deve ser uma lista vazia

  @ignore
  Cenário: Validar erro ao consultar registros funcionais do Conecta Formação sem informar o código do cargo
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de registros funcionais do Conecta Formação sem informar o código do cargo
    Então retorna o status 400

  Cenário: Validar disciplinas da turma com código da turma válido
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de disciplinas da turma com código da turma válido
    Então retorna o status 200
    E o retorno deve conter lista de disciplinas da turma

  Cenário: Validar retorno vazio de disciplinas da turma com código da turma inexistente
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de disciplinas da turma com código da turma inexistente
    Então retorna o status 204

  Cenário: Validar turmas do funcionário por perfil com login e id do perfil válidos
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de turmas do funcionário por perfil com login e id do perfil válidos
    Então retorna o status 200
    E o retorno deve conter dados de abrangência do funcionário

  Cenário: Validar abrangência vazia de turmas do funcionário por perfil com login e id do perfil inválidos
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de turmas do funcionário por perfil com login e id do perfil inválidos
    Então retorna o status 200
    E o retorno deve conter abrangência nula e lista de dres vazia

  Cenário: Validar disciplinas da turma do funcionário por perfil com login, id do perfil e turma válidos
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de disciplinas da turma do funcionário por perfil com login, id do perfil e turma válidos
    Então retorna o status 200
    E o retorno deve conter lista de disciplinas da turma do funcionário

  Cenário: Validar retorno vazio de disciplinas da turma do funcionário por perfil com login, id do perfil e turma inexistentes
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de disciplinas da turma do funcionário por perfil com login, id do perfil e turma inexistentes
    Então retorna o status 204

  Cenário: Validar planejamento de disciplinas da turma do funcionário com login, id do perfil e turma válidos
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de planejamento de disciplinas da turma do funcionário com login, id do perfil e turma válidos
    Então retorna o status 200
    E o retorno deve conter lista de planejamento de disciplinas da turma

  Cenário: Validar retorno vazio de planejamento de disciplinas da turma do funcionário com login, id do perfil e turma inexistentes
    Dado que possuo acesso à API de funcionários
    Quando realizo consulta de planejamento de disciplinas da turma do funcionário com login, id do perfil e turma inexistentes
    Então retorna o status 204

  Cenário: Validar busca de funcionários por lista de login com RF válido
    Dado que possuo acesso à API de funcionários
    Quando realizo envio de busca de funcionários por lista de login com RF válido
    Então retorna o status 200
    E o retorno deve conter lista de funcionários por login

  Cenário: Validar retorno vazio de busca de funcionários por lista de login com RF inexistente
    Dado que possuo acesso à API de funcionários
    Quando realizo envio de busca de funcionários por lista de login com RF inexistente
    Então retorna o status 200
    E o retorno deve ser uma lista vazia

  Cenário: Validar erro ao buscar funcionários por lista de login sem informar o RF
    Dado que possuo acesso à API de funcionários
    Quando realizo envio de busca de funcionários por lista de login sem informar o RF
    Então retorna o status 400
    E a mensagem de retorno deve ser "É necessario informar uma lista de Logins"

  Cenário: Validar erro ao buscar funcionários por lista de login com RF vazio
    Dado que possuo acesso à API de funcionários
    Quando realizo envio de busca de funcionários por lista de login com RF vazio
    Então retorna o status 400
    E o retorno deve informar que o campo não pode estar em branco

  Cenário: Validar turmas elegíveis com RF, código da turma e componente curricular válidos
    Dado que possuo acesso à API de funcionários
    Quando realizo envio de busca de turmas elegíveis com RF, código da turma e componente curricular válidos
    Então retorna o status 200
    E o retorno deve conter dados de turmas elegíveis

  Cenário: Validar retorno vazio de turmas elegíveis com RF, código da turma e componente curricular inexistentes
    Dado que possuo acesso à API de funcionários
    Quando realizo envio de busca de turmas elegíveis com RF, código da turma e componente curricular inexistentes
    Então retorna o status 204

  Cenário: Validar administradores SME com id do perfil válido
    Dado que possuo acesso à API de funcionários
    Quando realizo envio de busca de administradores SME com id do perfil válido
    Então retorna o status 200
    E o retorno deve conter lista de administradores SME

  @ignore
  Cenário: Validar retorno vazio de administradores SME com id do perfil inexistente
    Dado que possuo acesso à API de funcionários
    Quando realizo envio de busca de administradores SME com id do perfil inexistente
    Então retorna o status 200
    E o retorno deve ser uma lista vazia

  Cenário: Validar erro ao buscar administradores SME com id do perfil vazio
    Dado que possuo acesso à API de funcionários
    Quando realizo envio de busca de administradores SME com id do perfil vazio
    Então retorna o status 400
    E o retorno deve informar que o campo não pode estar em branco

  @ignore
  Cenário: Validar supervisores com código DRE e código do supervisor válidos
    Dado que possuo acesso à API de funcionários
    Quando realizo envio de busca de supervisores com código DRE e código do supervisor válidos
    Então retorna o status 200
    E o retorno deve conter lista de supervisores

  Cenário: Validar erro ao buscar supervisores com código DRE e código do supervisor inexistentes
    Dado que possuo acesso à API de funcionários
    Quando realizo envio de busca de supervisores com código DRE e código do supervisor inexistentes
    Então retorna o status 404
    E a mensagem de retorno deve ser "Não foram encontrados supervisores."

  Cenário: Validar turmas dos funcionários com UE válida
    Dado que possuo acesso à API de funcionários
    Quando realizo envio de busca de turmas dos funcionários com UE válida
    Então retorna o status 200
    E o retorno deve conter dados de turmas dos funcionários

  Cenário: Validar abrangência vazia de turmas dos funcionários com UE inexistente
    Dado que possuo acesso à API de funcionários
    Quando realizo envio de busca de turmas dos funcionários com UE inexistente
    Então retorna o status 200
    E o retorno deve conter abrangência nula e lista de dres vazia

  Cenário: Validar erro ao buscar turmas dos funcionários com UE vazia
    Dado que possuo acesso à API de funcionários
    Quando realizo envio de busca de turmas dos funcionários com UE vazia
    Então retorna o status 400
    E o retorno deve informar que o campo não pode estar em branco