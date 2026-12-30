# language: pt

Funcionalidade: API - Matrículas

  Cenário: Validar quantidade de matrículas por código UE válido
    Dado que possuo acesso à API de matrículas
    Quando realizo consulta de quantidade de matrículas pelo código UE válido
    Então retorna o status 200
    E o retorno deve conter dados de quantidade de matrículas

  Cenário: Validar erro ao consultar quantidade de matrículas com código UE inválido
    Dado que possuo acesso à API de matrículas
    Quando realizo consulta de quantidade de matrículas pelo código UE inválido
    Então retorna o status 404
    E a mensagem de retorno deve ser "Não foram encontradas turmas para o aluno."

  Cenário: Validar quantidade de matrículas por código DRE válido
    Dado que possuo acesso à API de matrículas
    Quando realizo consulta de quantidade de matrículas pelo código DRE válido
    Então retorna o status 200
    E o retorno deve conter dados de quantidade de matrículas por DRE

  Cenário: Validar retorno vazio de quantidade de matrículas com código DRE inválido
    Dado que possuo acesso à API de matrículas
    Quando realizo consulta de quantidade de matrículas pelo código DRE inválido
    Então retorna o status 204

  @ignore
  Cenário: Validar matrículas por ano letivo e código UE válidos
    Dado que possuo acesso à API de matrículas
    Quando realizo consulta de matrículas pelo ano letivo e código UE válidos
    Então retorna o status 200
    E o retorno deve conter lista de matrículas

  Cenário: Validar retorno vazio de matrículas com ano letivo e código UE inexistentes
    Dado que possuo acesso à API de matrículas
    Quando realizo consulta de matrículas com ano letivo e código UE inexistentes
    Então retorna o status 200
    E o retorno deve ser uma lista vazia de matrículas

  Cenário: Validar matrículas de anos anteriores por ano letivo e código UE válidos
    Dado que possuo acesso à API de matrículas
    Quando realizo consulta de matrículas de anos anteriores pelo ano letivo e código UE válidos
    Então retorna o status 200
    E o retorno deve conter lista de matrículas

  Cenário: Validar retorno vazio de matrículas de anos anteriores com ano letivo e código UE inexistentes
    Dado que possuo acesso à API de matrículas
    Quando realizo consulta de matrículas de anos anteriores com ano letivo e código UE inexistentes
    Então retorna o status 200
    E o retorno deve ser uma lista vazia de matrículas
