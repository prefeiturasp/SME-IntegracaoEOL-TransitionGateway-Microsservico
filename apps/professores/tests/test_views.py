"""Valida as views do domínio de professores."""

from typing import Any
from unittest.mock import MagicMock, patch

import httpx
from django.contrib.auth.models import User
from django.test import SimpleTestCase
from django.urls import resolve
from rest_framework import status
from rest_framework.test import APIClient

from apps.professores.constants import MSG_CODIGO_CARGO_OBRIGATORIO
from apps.professores.urls import _BooleanConverter

_MSG_TURMAS_NAO_ENCONTRADAS = "Não foram encontradas turmas atribuídas."


def _cliente_autenticado() -> APIClient:
    """Cria um APIClient autenticado para os testes."""
    client = APIClient()
    client.force_authenticate(user=User(username="test-user"))
    return client


def _turma_atribuida_simplificada() -> dict[str, object]:
    """Cria payload simplificado de turma atribuída para os testes."""
    return {
        "codigoTurma": 9100001,
        "nomeTurma": "1A",
        "componenteCurricular": "Matemática",
        "dataInicioAtribuicao": "2026-02-03",
        "dataFimAtribuicao": None,
        "ano": "1",
        "etapaEnsino": 1,
    }


class ProfessoresUrlsTest(SimpleTestCase):
    """Valida os nomes dos parâmetros nas rotas."""

    def test_resolve_cargos(self) -> None:
        match = resolve("/api/cargos")

        self.assertEqual(match.kwargs, {})

    def test_preserva_rf_professor(self) -> None:
        match = resolve("/api/professores/123456")

        self.assertEqual(match.kwargs, {"rf_professor": "123456"})

    def test_preserva_codigo_rf(self) -> None:
        match = resolve("/api/professores/123456/validade")

        self.assertEqual(match.kwargs, {"codigo_rf": "123456"})

    def test_preserva_registro_funcional_funcionario_ativo(self) -> None:
        match = resolve("/api/acessos/funcionario-ativo/RF001")

        self.assertEqual(match.kwargs, {"registro_funcional": "RF001"})

    def test_preserva_registro_funcional_nome_servidor(self) -> None:
        match = resolve("/api/funcionarios/nome-servidor/RF001")

        self.assertEqual(match.kwargs, {"registro_funcional": "RF001"})

    def test_preserva_registro_funcional_nome_usuario_eol(self) -> None:
        match = resolve("/api/funcionarios/nome-usuario-eol/RF001")

        self.assertEqual(match.kwargs, {"registro_funcional": "RF001"})

    def test_preserva_codigo_rf_e_ano_letivo_buscar_por_rf(self) -> None:
        match = resolve("/api/professores/000001/BuscarPorRf/2026")

        self.assertEqual(
            match.kwargs,
            {"codigo_rf": "000001", "ano_letivo": 2026},
        )

    def test_resolve_funcionarios_buscar_por_lista_rf(self) -> None:
        match = resolve("/api/funcionarios/BuscarPorListaRF")

        self.assertEqual(match.kwargs, {})

    def test_preserva_cpf_funcionario_externo(self) -> None:
        match = resolve("/api/funcionarios/funcionario-externo/11122233355")

        self.assertEqual(match.kwargs, {"cpf": "11122233355"})

    def test_preserva_codigo_dre_ue_funcionarios_unidade(self) -> None:
        match = resolve("/api/funcionarios/unidade/100004")

        self.assertEqual(match.kwargs, {"codigo_dre_ue": "100004"})

    def test_resolve_funcionarios_admins_sme(self) -> None:
        match = resolve("/api/funcionarios/admins/sme")

        self.assertEqual(match.kwargs, {})

    def test_preserva_codigo_rf_dados_sigpae(self) -> None:
        match = resolve("/api/funcionarios/DadosSigpae/7900001")

        self.assertEqual(match.kwargs, {"codigo_rf": "7900001"})

    def test_resolve_funcionarios_buscar_por_lista_login(self) -> None:
        match = resolve("/api/funcionarios/BuscarPorListaLogin")

        self.assertEqual(match.kwargs, {})

    def test_preserva_codigo_ue_funcionarios_ue(self) -> None:
        match = resolve("/api/funcionarios/ue/000123")

        self.assertEqual(match.kwargs, {"codigo_ue": "000123"})

    def test_preserva_codigo_cargo_funcionarios_cargos(self) -> None:
        match = resolve("/api/funcionarios/cargos/3360")

        self.assertEqual(match.kwargs, {"codigo_cargo": "3360"})

    def test_preserva_rf_funcionarios_cargo(self) -> None:
        match = resolve("/api/funcionarios/cargo/7900001")

        self.assertEqual(match.kwargs, {"registroFuncional": "7900001"})

    def test_resolve_funcionarios_conecta_formacao(self) -> None:
        match = resolve(
            "/api/funcionarios/registros-funcionais/conecta-formacao"
        )

        self.assertEqual(match.kwargs, {})

    def test_preserva_rf_e_cargo_funcionarios_atribuicao_cargo(self) -> None:
        match = resolve("/api/funcionarios/atribuicao/7900001/cargo/3360")

        self.assertEqual(
            match.kwargs,
            {"registro_funcional": "7900001", "codigo_cargo": "3360"},
        )

    def test_resolve_usuarios_conecta_formacao(self) -> None:
        match = resolve("/api/funcionarios/usuarios/conecta-formacao")

        self.assertEqual(match.kwargs, {})

    def test_preserva_codigo_dre_funcionarios_supervisores(self) -> None:
        match = resolve("/api/funcionarios/supervisores/100001")

        self.assertEqual(match.kwargs, {"codigo_dre": "100001"})

    def test_preserva_id_perfil_funcionarios_perfis(self) -> None:
        match = resolve("/api/funcionarios/perfis/perfil-x")

        self.assertEqual(match.kwargs, {"id_perfil": "perfil-x"})

    def test_preserva_codigo_ue_funcionarios_escola(self) -> None:
        match = resolve("/api/escolas/000123/funcionarios")

        self.assertEqual(match.kwargs, {"codigo_ue": "000123"})

    def test_preserva_codigo_ue_e_cargo_funcionarios_escola(self) -> None:
        match = resolve("/api/escolas/000123/funcionarios/cargos/14")

        self.assertEqual(
            match.kwargs,
            {"codigo_ue": "000123", "codigo_cargo": "14"},
        )

    def test_preserva_codigo_ue_funcionarios_cargos(self) -> None:
        match = resolve("/api/escolas/000103/funcionarios/cargos")

        self.assertEqual(match.kwargs, {"codigo_ue": "000103"})

    def test_preserva_codigo_ue_funcionarios_funcoes_atividades(
        self,
    ) -> None:
        match = resolve("/api/escolas/000103/funcionarios/funcoes-atividades")

        self.assertEqual(match.kwargs, {"codigo_ue": "000103"})

    def test_preserva_codigo_ue_funcionarios_funcoes_externas(self) -> None:
        match = resolve("/api/escolas/400870/funcionarios/funcoes-externas")

        self.assertEqual(match.kwargs, {"codigo_ue": "400870"})

    def test_preserva_codigo_ue_e_funcao_externa(self) -> None:
        match = resolve("/api/escolas/400870/funcionarios/funcoes-externas/7")

        self.assertEqual(
            match.kwargs,
            {"codigo_ue": "400870", "codigo_funcao_externa": "7"},
        )

    def test_preserva_codigo_ue_e_funcao_atividade(self) -> None:
        match = resolve(
            "/api/escolas/000103/funcionarios/funcoes-atividades/30"
        )

        self.assertEqual(
            match.kwargs,
            {"codigo_ue": "000103", "codigo_funcao_atividade": "30"},
        )

    def test_preserva_professor_disciplina_turmas(self) -> None:
        match = resolve("/api/professores/000001/disciplina/5/turmas")

        self.assertEqual(
            match.kwargs,
            {"codigo_rf": "000001", "disciplina_id": "5"},
        )

    def test_preserva_funcionarios_turma_disciplinas(self) -> None:
        match = resolve("/api/funcionarios/turmas/9100001/disciplinas")

        self.assertEqual(match.kwargs, {"codigo_turma": "9100001"})

    def test_preserva_funcionario_perfil_turma_disciplinas(self) -> None:
        match = resolve(
            "/api/funcionarios/000001/perfis/perfil-x"
            "/turmas/9100001/disciplinas"
        )

        self.assertEqual(
            match.kwargs,
            {
                "login": "000001",
                "id_perfil": "perfil-x",
                "codigo_turma": "9100001",
            },
        )

    def test_preserva_funcionario_perfil_turma_planejamento(self) -> None:
        match = resolve(
            "/api/funcionarios/000001/perfis/perfil-x"
            "/turmas/9100001/disciplinas/planejamento"
        )

        self.assertEqual(
            match.kwargs,
            {
                "login": "000001",
                "id_perfil": "perfil-x",
                "codigo_turma": "9100001",
            },
        )

    def test_preserva_codigo_rf_turmas(self) -> None:
        """Valida RF na rota de turmas."""
        match = resolve("/api/professores/000001/turmas")

        self.assertEqual(match.kwargs, {"codigo_rf": "000001"})

    def test_preserva_codigo_rf_e_ano_buscar_por_rf_dre_ue(self) -> None:
        """Valida RF e ano letivo na rota de busca."""
        match = resolve("/api/professores/000001/BuscarPorRfDreUe/2026")

        self.assertEqual(
            match.kwargs,
            {"codigo_rf": "000001", "ano_letivo": 2026},
        )

    def test_preserva_ano_buscar_por_lista_rf(self) -> None:
        """Valida ano letivo na rota de busca por lista de RF."""
        match = resolve("/api/professores/2026/BuscarPorListaRF")

        self.assertEqual(match.kwargs, {"ano_letivo": 2026})

    def test_preserva_codigo_rf_eh_emei(self) -> None:
        """Valida RF na rota de verificação de EMEI."""
        match = resolve("/api/professores/000001/ehEmei")

        self.assertEqual(match.kwargs, {"codigo_rf": "000001"})

    def test_preserva_ano_e_dre_autocomplete(self) -> None:
        """Valida ano letivo e DRE na rota de autocomplete."""
        match = resolve("/api/professores/2026/AutoComplete/1")

        self.assertEqual(
            match.kwargs,
            {"ano_letivo": 2026, "dre_id": "1"},
        )

    def test_preserva_rf_escola_e_ano_turmas_atribuidas(self) -> None:
        match = resolve(
            "/api/professores/000001/escolas/000103/turmas/anos_letivos/2026"
        )

        self.assertEqual(
            match.kwargs,
            {
                "codigo_rf": "000001",
                "codigo_eol_escola": "000103",
                "ano_letivo": 2026,
            },
        )

    def test_preserva_escola_e_ano_turmas_atribuidas(self) -> None:
        match = resolve(
            "/api/professores/escolas/000103/turmas/anos_letivos/2026"
        )

        self.assertEqual(
            match.kwargs,
            {"codigo_eol_escola": "000103", "ano_letivo": 2026},
        )

    def test_preserva_rf_e_ano_turmas_atribuidas(self) -> None:
        match = resolve("/api/professores/000001/turmas/anos_letivos/2026")

        self.assertEqual(
            match.kwargs,
            {"codigo_rf": "000001", "ano_letivo": 2026},
        )


class ProfessorViewTest(SimpleTestCase):
    """Valida a resposta da view de professor."""

    @patch("apps.professores.views.services.get_professor")
    def test_200_retorna_nome(self, mock_service: MagicMock) -> None:
        mock_service.return_value = "Fulano de Tal"
        client = _cliente_autenticado()

        resp = client.get("/api/professores/123456")

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json(), "Fulano de Tal")
        mock_service.assert_called_once_with("123456")

    @patch("apps.professores.views.services.get_professor")
    def test_204_quando_professor_ausente(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = None
        client = _cliente_autenticado()

        resp = client.get("/api/professores/123456")

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)

    def test_400_quando_rf_e_somente_espacos(self) -> None:
        client = _cliente_autenticado()

        resp = client.get("/api/professores/%20")

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(resp.json(), {"detail": "Codigo RF e obrigatorio."})


class ValidadeProfessorViewTest(SimpleTestCase):
    """Valida a resposta da view de validade do professor."""

    @patch("apps.professores.views.services.get_validade_professor")
    def test_200_retorna_booleano(self, mock_service: MagicMock) -> None:
        mock_service.return_value = True
        client = _cliente_autenticado()

        resp = client.get("/api/professores/123456/validade")

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertTrue(resp.json())
        mock_service.assert_called_once_with("123456")

    def test_400_quando_codigo_rf_e_somente_espacos(self) -> None:
        client = _cliente_autenticado()

        resp = client.get("/api/professores/%20/validade")

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            {"detail": "É necessário informar o codigoRF."},
        )


class FuncionarioAtivoViewTest(SimpleTestCase):
    """Valida a resposta da view de funcionário ativo."""

    @patch("apps.professores.views.services.get_funcionario_ativo")
    def test_200_retorna_booleano(self, mock_service: MagicMock) -> None:
        mock_service.return_value = True
        client = _cliente_autenticado()

        resp = client.get("/api/acessos/funcionario-ativo/RF001")

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertTrue(resp.json())
        mock_service.assert_called_once_with("RF001")

    def test_400_quando_registro_funcional_e_somente_espacos(self) -> None:
        client = _cliente_autenticado()

        resp = client.get("/api/acessos/funcionario-ativo/%20")

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            {"detail": "É necessário informar o registro funcional."},
        )


class NomeServidorViewTest(SimpleTestCase):
    """Valida a resposta da view de nome do servidor."""

    @patch("apps.professores.views.services.get_nome_servidor")
    def test_200_retorna_nome_e_cpf(self, mock_service: MagicMock) -> None:
        mock_service.return_value = {
            "nome": "Maria Silva",
            "cpf": "000.000.000-00",
        }
        client = _cliente_autenticado()

        resp = client.get("/api/funcionarios/nome-servidor/RF001")

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        data = resp.json()
        self.assertEqual(data["nome"], "Maria Silva")
        self.assertEqual(data["cpf"], "000.000.000-00")
        mock_service.assert_called_once_with("RF001")

    @patch("apps.professores.views.services.get_nome_servidor")
    def test_204_quando_servidor_ausente(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = None
        client = _cliente_autenticado()

        resp = client.get("/api/funcionarios/nome-servidor/RF001")

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)


class NomeUsuarioEolViewTest(SimpleTestCase):
    """Valida a resposta da view de nome de usuário EOL."""

    @patch("apps.professores.views.services.get_nome_usuario_eol")
    def test_200_retorna_nome_usuario_eol(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = "NOME USUARIO EOL"
        client = _cliente_autenticado()

        resp = client.get("/api/funcionarios/nome-usuario-eol/RF001")

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json(), "NOME USUARIO EOL")
        mock_service.assert_called_once_with("RF001")

    @patch("apps.professores.views.services.get_nome_usuario_eol")
    def test_204_quando_usuario_ausente(self, mock_service: MagicMock) -> None:
        mock_service.return_value = None
        client = _cliente_autenticado()

        resp = client.get("/api/funcionarios/nome-usuario-eol/RF001")

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)

    def test_400_quando_registro_funcional_e_somente_espacos(self) -> None:
        client = _cliente_autenticado()

        resp = client.get("/api/funcionarios/nome-usuario-eol/%20")

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            {"detail": "É necessário informar o registro funcional."},
        )


class ProfessorBuscarPorRfViewTest(SimpleTestCase):
    """Valida a busca de professor por RF e ano letivo."""

    @patch("apps.professores.views.services.get_professor_por_rf")
    def test_200_retorna_professor(self, mock_service: MagicMock) -> None:
        mock_service.return_value = {
            "codigo_rf": "000001",
            "nome": "NOME PROFESSOR",
        }
        client = _cliente_autenticado()

        resp = client.get("/api/professores/000001/BuscarPorRf/2026")

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(
            resp.json(),
            {"codigoRF": "000001", "nome": "NOME PROFESSOR"},
        )
        mock_service.assert_called_once_with("000001", 2026, None)

    @patch("apps.professores.views.services.get_professor_por_rf")
    def test_200_repassa_buscar_outros_cargos(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = {
            "codigo_rf": "000001",
            "nome": "NOME PROFESSOR",
        }
        client = _cliente_autenticado()

        resp = client.get(
            "/api/professores/000001/BuscarPorRf/2026"
            "?buscar_outros_cargos=true"
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        mock_service.assert_called_once_with("000001", 2026, True)

    @patch("apps.professores.views.services.get_professor_por_rf")
    def test_200_repassa_buscar_outros_cargos_false(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = {
            "codigo_rf": "000001",
            "nome": "NOME PROFESSOR",
        }
        client = _cliente_autenticado()

        resp = client.get(
            "/api/professores/000001/BuscarPorRf/2026"
            "?buscar_outros_cargos=false"
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        mock_service.assert_called_once_with("000001", 2026, False)

    @patch("apps.professores.views.services.get_professor_por_rf")
    def test_204_quando_professor_ausente(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = None
        client = _cliente_autenticado()

        resp = client.get("/api/professores/000001/BuscarPorRf/2026")

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)

    def test_400_quando_codigo_rf_e_somente_espacos(self) -> None:
        client = _cliente_autenticado()

        resp = client.get("/api/professores/%20/BuscarPorRf/2026")

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            {"detail": "É necessário informar o codigoRF."},
        )

    def test_400_quando_buscar_outros_cargos_invalido(self) -> None:
        client = _cliente_autenticado()

        resp = client.get(
            "/api/professores/000001/BuscarPorRf/2026"
            "?buscar_outros_cargos=sim"
        )

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            {"detail": "buscar_outros_cargos deve ser booleano."},
        )


class FuncionariosBuscarPorListaRfViewTest(SimpleTestCase):
    """Valida a busca de professores por lista de RF."""

    @patch("apps.professores.views.services.get_professores_por_lista_rf")
    def test_200_retorna_professores(self, mock_service: MagicMock) -> None:
        mock_service.return_value = [
            {"codigo_rf": "000001", "nome": "NOME PROFESSOR"},
        ]
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/BuscarPorListaRF",
            ["000001"],
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(
            resp.json(),
            [{"codigoRF": "000001", "nome": "NOME PROFESSOR"}],
        )
        mock_service.assert_called_once_with(["000001"])

    @patch("apps.professores.views.services.get_professores_por_lista_rf")
    def test_204_quando_sem_conteudo(self, mock_service: MagicMock) -> None:
        mock_service.return_value = None
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/BuscarPorListaRF",
            ["000001"],
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)

    @patch("apps.professores.views.services.get_funcionarios_por_lista_login")
    def test_aceita_content_type_json_patch(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = [
            {
                "login": "7900010",
                "nome_servidor": "NOME SERVIDOR",
                "perfil": "00000000-0000-0000-0000-000000000000",
            },
        ]
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/BuscarPorListaLogin",
            data='["7900010"]',
            content_type="application/json-patch+json",
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json()[0]["login"], "7900010")
        mock_service.assert_called_once_with(["7900010"])

    def test_400_quando_lista_vazia(self) -> None:
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/BuscarPorListaRF",
            [],
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)

    def test_400_quando_item_nao_e_texto(self) -> None:
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/BuscarPorListaRF",
            ["000001", 123],
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)


class FuncionarioExternoCPFViewTest(SimpleTestCase):
    """Valida a busca de funcionario externo por CPF."""

    @patch("apps.professores.views.services.get_funcionario_externo")
    def test_200_retorna_funcionario_externo(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = [
            {
                "nome_pessoa": "NOME PESSOA",
                "nome_pai": "NOME PAI",
                "nome_mae": "NOME MAE",
                "data_nascimento": "1995-01-12T00:00:00",
                "rg": "000000000000001",
                "cpf": "11122233355",
                "titulo_eleitoral": "123456789012",
                "pis_pasep": "22233344455",
                "codigo_contrato_externo": 5001,
                "codigo_ue": "000104",
                "nome_ue": "EMEF FICTICIA UM DE TESTE",
                "funcao": "PROFESSOR",
                "tipo_funcionario": "FUNCIONARIO REDE PARCEIRA",
            },
        ]
        client = _cliente_autenticado()

        resp = client.get("/api/funcionarios/funcionario-externo/11122233355")

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json()[0]["nomePessoa"], "NOME PESSOA")
        self.assertEqual(resp.json()[0]["codigoUE"], "000104")
        mock_service.assert_called_once_with("11122233355")

    @patch("apps.professores.views.services.get_funcionario_externo")
    def test_204_quando_lista_vazia(self, mock_service: MagicMock) -> None:
        mock_service.return_value = []
        client = _cliente_autenticado()

        resp = client.get("/api/funcionarios/funcionario-externo/11122233355")

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)

    @patch("apps.professores.views.services.get_funcionario_externo")
    def test_502_quando_sidecar_retorna_objeto(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = {"cpf": "11122233355"}
        client = _cliente_autenticado()

        resp = client.get("/api/funcionarios/funcionario-externo/11122233355")

        self.assertEqual(resp.status_code, status.HTTP_502_BAD_GATEWAY)


class FuncionariosBuscarPorListaLoginViewTest(SimpleTestCase):
    """Valida a busca de funcionarios por lista de login."""

    @patch("apps.professores.views.services.get_funcionarios_por_lista_login")
    def test_200_retorna_funcionarios(self, mock_service: MagicMock) -> None:
        mock_service.return_value = [
            {
                "login": "7900010",
                "nome_servidor": "NOME SERVIDOR",
                "perfil": "00000000-0000-0000-0000-000000000000",
            },
        ]
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/BuscarPorListaLogin",
            ["7900010"],
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(
            resp.json(),
            [
                {
                    "login": "7900010",
                    "nomeServidor": "NOME SERVIDOR",
                    "perfil": "00000000-0000-0000-0000-000000000000",
                }
            ],
        )
        mock_service.assert_called_once_with(["7900010"])

    @patch("apps.professores.views.services.get_funcionarios_por_lista_login")
    def test_204_quando_sem_conteudo(self, mock_service: MagicMock) -> None:
        mock_service.return_value = None
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/BuscarPorListaLogin",
            ["7900010"],
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)

    def test_400_quando_lista_vazia(self) -> None:
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/BuscarPorListaLogin",
            [],
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(), "É necessario informar uma lista de Logins"
        )

    @patch("apps.professores.views.services.get_funcionarios_por_lista_login")
    def test_502_quando_sidecar_retorna_objeto(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = {"login": "7900010"}
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/BuscarPorListaLogin",
            ["7900010"],
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_502_BAD_GATEWAY)


class EscolaFuncionariosViewTest(SimpleTestCase):
    """Valida a busca de funcionários por escola."""

    @patch("apps.professores.views.services.get_funcionarios_escola")
    def test_200_retorna_funcionarios(self, mock_service: MagicMock) -> None:
        mock_service.return_value = [
            {
                "codigo_rf": "000001",
                "nome": "NOME SERVIDOR",
                "data_inicio": "03/19/2024 00:00:00",
                "data_fim": None,
                "cargo": None,
                "codigo_tipo_funcao_atividade": 14,
                "esta_afastado": False,
                "funcao_externo": 0,
                "tipo_funcao_externo": 0,
            },
        ]
        client = _cliente_autenticado()

        resp = client.get("/api/escolas/000123/funcionarios")

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json()[0]["codigoRF"], "000001")
        self.assertEqual(resp.json()[0]["nomeServidor"], "NOME SERVIDOR")
        self.assertIsNone(resp.json()[0]["cargo"])
        mock_service.assert_called_once_with("000123")

    @patch("apps.professores.views.services.get_funcionarios_escola")
    def test_204_quando_sem_conteudo(self, mock_service: MagicMock) -> None:
        mock_service.return_value = None
        client = _cliente_autenticado()

        resp = client.get("/api/escolas/000123/funcionarios")

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)

    def test_400_quando_codigo_ue_e_somente_espacos(self) -> None:
        client = _cliente_autenticado()

        resp = client.get("/api/escolas/%20/funcionarios")

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            {"detail": "É necessário informar o codigoUE."},
        )


class FuncionariosUeViewTest(SimpleTestCase):
    """Valida a busca de funcionários por unidade educacional."""

    @patch("apps.professores.views.services.get_funcionarios_ue")
    def test_200_retorna_funcionarios(self, mock_service: MagicMock) -> None:
        mock_service.return_value = [
            {
                "codigo_rf": "000001",
                "nome": "NOME SERVIDOR",
                "data_inicio": "03/19/2024 00:00:00",
                "data_fim": None,
                "cargo": "DIRETOR",
                "codigo_tipo_funcao_atividade": 0,
                "esta_afastado": False,
                "funcao_externo": 0,
                "tipo_funcao_externo": 0,
            },
        ]
        client = _cliente_autenticado()
        payload = {"codigosRfs": ["000001"], "filtro": ""}

        resp = client.post(
            "/api/funcionarios/ue/000123",
            data=payload,
            content_type="application/json",
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(
            resp.json()[0],
            {
                "cd_Cargo": 0,
                "codigoFuncaoAtividade": 0,
                "codigoRf": "000001",
                "funcaoExterno": 0,
                "login": "000001",
                "nomeServidor": "NOME SERVIDOR",
                "tipoFuncaoExterno": 0,
            },
        )
        mock_service.assert_called_once_with("000123", payload)

    @patch("apps.professores.views.services.get_funcionarios_ue")
    def test_204_quando_sem_conteudo(self, mock_service: MagicMock) -> None:
        mock_service.return_value = None
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/ue/000123",
            data={"codigosRfs": [], "filtro": ""},
            content_type="application/json",
        )

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)

    @patch("apps.professores.views.services.get_funcionarios_ue")
    def test_404_quando_lista_vazia(self, mock_service: MagicMock) -> None:
        mock_service.return_value = []
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/ue/000123",
            data={"codigosRfs": [], "filtro": ""},
            content_type="application/json",
        )

        self.assertEqual(resp.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(resp.json(), "Não foram encontrados funcionários.")

    @patch("apps.professores.views.services.get_funcionarios_ue")
    def test_502_quando_sidecar_retorna_objeto(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = {"codigo_rf": "000001"}
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/ue/000123",
            data={"codigosRfs": [], "filtro": ""},
            content_type="application/json",
        )

        self.assertEqual(resp.status_code, status.HTTP_502_BAD_GATEWAY)
        self.assertEqual(
            resp.json(),
            {"detail": "Resposta inválida da API de professores."},
        )

    def test_400_quando_codigo_ue_e_somente_espacos(self) -> None:
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/ue/%20",
            data={"codigosRfs": [], "filtro": ""},
            content_type="application/json",
        )

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            {"detail": "É necessário informar o codigoUE."},
        )

    def test_400_quando_body_invalido(self) -> None:
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/ue/000123",
            data={"codigosRfs": "000001"},
            content_type="application/json",
        )

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("codigosRfs", resp.json())


class FuncionariosCargoViewTest(SimpleTestCase):
    """Valida a busca de funcionários por cargo."""

    @patch("apps.professores.views.services.get_funcionarios_por_cargo")
    def test_200_retorna_funcionarios(self, mock_service: MagicMock) -> None:
        mock_service.return_value = [
            {
                "codigo_rf": "000001",
                "nome": "NOME SERVIDOR",
                "data_inicio": "03/19/2024 00:00:00",
                "data_fim": None,
                "cargo": "DIRETOR",
                "codigo_tipo_funcao_atividade": 0,
                "esta_afastado": False,
                "funcao_externo": 0,
                "tipo_funcao_externo": 0,
            },
        ]
        client = _cliente_autenticado()

        resp = client.get("/api/funcionarios/cargos/3360")

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json()[0]["codigoRF"], "000001")
        self.assertEqual(resp.json()[0]["cargo"], "DIRETOR")
        mock_service.assert_called_once_with("3360")

    @patch("apps.professores.views.services.get_funcionarios_por_cargo")
    def test_204_quando_sem_conteudo(self, mock_service: MagicMock) -> None:
        mock_service.return_value = None
        client = _cliente_autenticado()

        resp = client.get("/api/funcionarios/cargos/3360")

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)

    @patch("apps.professores.views.services.get_funcionarios_por_cargo")
    def test_502_quando_sidecar_retorna_objeto(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = {"codigo_rf": "000001"}
        client = _cliente_autenticado()

        resp = client.get("/api/funcionarios/cargos/3360")

        self.assertEqual(resp.status_code, status.HTTP_502_BAD_GATEWAY)

    def test_400_quando_codigo_cargo_e_somente_espacos(self) -> None:
        client = _cliente_autenticado()

        resp = client.get("/api/funcionarios/cargos/%20")

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            {"detail": MSG_CODIGO_CARGO_OBRIGATORIO},
        )


class CargosViewTest(SimpleTestCase):
    """Valida a listagem de cargos."""

    @patch("apps.professores.views.services.get_cargos")
    def test_200_retorna_cargos(self, mock_service: MagicMock) -> None:
        mock_service.return_value = [
            {"codigo_cargo": 3360, "nome_cargo": "DIRETOR"},
        ]
        client = _cliente_autenticado()

        resp = client.get("/api/cargos")

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(
            resp.json(),
            [{"codigoCargo": 3360, "nomeCargo": "DIRETOR"}],
        )
        mock_service.assert_called_once_with()

    @patch("apps.professores.views.services.get_cargos")
    def test_404_quando_sem_cargos(self, mock_service: MagicMock) -> None:
        mock_service.return_value = []
        client = _cliente_autenticado()

        resp = client.get("/api/cargos")

        self.assertEqual(resp.status_code, status.HTTP_404_NOT_FOUND)

    @patch("apps.professores.views.services.get_cargos")
    def test_502_quando_sidecar_retorna_objeto(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = {"codigo_cargo": 3360}
        client = _cliente_autenticado()

        resp = client.get("/api/cargos")

        self.assertEqual(resp.status_code, status.HTTP_502_BAD_GATEWAY)

    def test_403_sem_autenticacao(self) -> None:
        resp = APIClient().get("/api/cargos")

        self.assertEqual(resp.status_code, status.HTTP_403_FORBIDDEN)


class TiposConcursoViewTest(SimpleTestCase):
    """Valida a listagem de tipos de concurso."""

    @patch("apps.professores.views.services.get_tipos_concurso")
    def test_200_retorna_tipos_concurso(self, mock_service: MagicMock) -> None:
        """Retorna os tipos de concurso no contrato legado."""
        mock_service.return_value = [
            {
                "codigo": "01",
                "descricao": "",
                "numero_processo": "123",
                "cargos": [10, 20],
            },
        ]

        resp = _cliente_autenticado().get("/api/concurso/tipos")

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(
            resp.json(),
            [
                {
                    "codigo": "01",
                    "descricao": "",
                    "numeroProcesso": "123",
                    "cargos": [10, 20],
                },
            ],
        )
        mock_service.assert_called_once_with()

    @patch("apps.professores.views.services.get_tipos_concurso")
    def test_200_sem_tipos_de_concurso(self, mock_service: MagicMock) -> None:
        """Retorna uma lista vazia quando o MS-Professores não envia dados."""
        for data in ([], None):
            with self.subTest(data=data):
                mock_service.return_value = data

                resp = _cliente_autenticado().get("/api/concurso/tipos")

                self.assertEqual(resp.status_code, status.HTTP_200_OK)
                self.assertEqual(resp.json(), [])

    @patch("apps.professores.views.services.get_tipos_concurso")
    def test_502_resposta_invalida(self, mock_service: MagicMock) -> None:
        """Retorna 502 quando a resposta do MS-Professores é inválida."""
        for data in ({"tipos": []}, [{"codigo": "01"}]):
            with self.subTest(data=data):
                mock_service.return_value = data

                resp = _cliente_autenticado().get("/api/concurso/tipos")

                self.assertEqual(resp.status_code, status.HTTP_502_BAD_GATEWAY)


class CargosFuncionarioViewTest(SimpleTestCase):
    """Valida cargos por registro funcional."""

    @patch("apps.professores.views.services.get_cargos_funcionario")
    def test_200_retorna_cargos(self, mock_service: MagicMock) -> None:
        mock_service.return_value = [
            {
                "rf": 7900001,
                "cpf": "12345678900",
                "cd_cargo_base": 3360,
                "cargo_base": "DIRETOR",
                "cd_dre_cargo_base": "100001",
                "cd_ue_cargo_base": "000102",
                "ue_cargo_base": "ESCOLA",
                "tipo_vinculo_cargo_base": 1,
                "data_inicio_cargo_base": "2024-01-01T00:00:00",
                "cd_cargo_sobreposto": None,
                "cargo_sobreposto": None,
                "cd_dre_cargo_sobreposto": None,
                "cd_ue_cargo_sobreposto": None,
                "ue_cargo_sobreposto": None,
                "tipo_vinculo_cargo_sobreposto": None,
                "data_inicio_cargo_sobreposto": None,
                "cd_funcao_atividade": None,
                "funcao_atividade": None,
                "cd_dre_funcao_atividade": None,
                "cd_ue_funcao_atividade": None,
                "ue_funcao_atividade": None,
                "tipo_vinculo_funcao_atividade": None,
                "data_inicio_funcao_atividade": None,
            }
        ]
        client = _cliente_autenticado()

        for accept in (
            "application/json",
            "*/*",
            "text/plain",
            "text/json",
            "text/html",
            "application/xml",
            "application/json-patch+json",
        ):
            with self.subTest(accept=accept):
                mock_service.reset_mock()
                resp = client.get(
                    "/api/funcionarios/cargo/7900001", HTTP_ACCEPT=accept
                )

                self.assertEqual(resp.status_code, status.HTTP_200_OK)
                self.assertEqual(resp["Content-Type"], "application/json")
                self.assertEqual(resp.json()[0]["cdCargoBase"], 3360)
                self.assertEqual(resp.json()[0]["cargoBase"], "DIRETOR")
                mock_service.assert_called_once_with("7900001")

    @patch("apps.professores.views.services.get_cargos_funcionario")
    def test_400_registro_em_branco_com_accept_texto(
        self, mock_service: MagicMock
    ) -> None:
        resp = _cliente_autenticado().get(
            "/api/funcionarios/cargo/%20", HTTP_ACCEPT="text/plain"
        )

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(resp["Content-Type"], "application/json")
        mock_service.assert_not_called()

    @patch("apps.professores.views.services.get_cargos_funcionario")
    def test_503_em_json_com_accept_texto(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.side_effect = httpx.ConnectError("conexão indisponível")

        resp = _cliente_autenticado().get(
            "/api/funcionarios/cargo/7900001", HTTP_ACCEPT="text/plain"
        )

        self.assertEqual(resp.status_code, status.HTTP_503_SERVICE_UNAVAILABLE)
        self.assertEqual(resp["Content-Type"], "application/json")
        self.assertEqual(
            resp.json(), {"detail": "Serviço de professores indisponível."}
        )

    def test_403_sem_autenticacao_com_accept_texto(self) -> None:
        resp = APIClient().get(
            "/api/funcionarios/cargo/7900001", HTTP_ACCEPT="text/plain"
        )

        self.assertEqual(resp.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(resp["Content-Type"], "application/json")

    def test_schema_preserva_parametros_legados_e_resposta_json(self) -> None:
        from drf_spectacular.generators import SchemaGenerator

        paths = SchemaGenerator().get_schema(request=None, public=True)[
            "paths"
        ]
        cargos = paths["/api/funcionarios/cargo/{registroFuncional}"]["get"]
        escola = paths["/api/escolas/dados/{codigoEscolaEol}"]["get"]

        self.assertEqual(
            [p["name"] for p in cargos["parameters"] if p["in"] == "path"],
            ["registroFuncional"],
        )
        self.assertEqual(
            [p["name"] for p in escola["parameters"] if p["in"] == "path"],
            ["codigoEscolaEol"],
        )
        self.assertEqual(
            set(cargos["responses"]["200"]["content"]),
            {"application/json"},
        )


class FuncionariosConectaFormacaoViewTest(SimpleTestCase):
    """Valida funcionários do Conecta Formação."""

    @patch("apps.professores.views.services.get_funcionarios_conecta_formacao")
    def test_200_retorna_funcionarios(self, mock_service: MagicMock) -> None:
        mock_service.return_value = [
            {
                "rf": "7900001",
                "nome": "ANA",
                "cpf": "12345678900",
                "cargo_codigo": "3360",
                "cargo": "DIRETOR",
                "cargo_dre_codigo": "100001",
                "cargo_ue_codigo": "000102",
                "funcao_codigo": None,
                "funcao": None,
                "funcao_dre_codigo": None,
                "funcao_ue_codigo": None,
                "tipo_vinculo": 1,
            }
        ]
        client = _cliente_autenticado()

        resp = client.get(
            "/api/funcionarios/registros-funcionais/conecta-formacao"
            "?codigos_cargos=3360&codigos_dres=100001"
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json()[0]["cargoCodigo"], "3360")
        mock_service.assert_called_once_with(
            {
                "codigos_cargos": [3360],
                "codigos_funcoes": [],
                "codigo_modalidade": [],
                "anos_turma": [],
                "codigos_dres": ["100001"],
                "codigos_componentes_curriculares": [],
                "eh_tipo_jornada_jeif": False,
            }
        )


class FuncionariosAtribuicaoCargoViewTest(SimpleTestCase):
    """Valida atribuição por cargo."""

    @patch("apps.professores.views.services.get_dre_ue_atribuicao_cargo")
    def test_200_retorna_vinculos(self, mock_service: MagicMock) -> None:
        mock_service.return_value = [
            {
                "codigo_rf": "7900001",
                "codigo_dre": "100001",
                "codigo_ue": "000102",
                "cargo": None,
            }
        ]
        client = _cliente_autenticado()

        resp = client.get("/api/funcionarios/atribuicao/7900001/cargo/3360")

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json()[0]["dreCodigo"], "100001")
        mock_service.assert_called_once_with("7900001", "3360")


class UsuariosConectaFormacaoViewTest(SimpleTestCase):
    """Valida usuários do Conecta Formação."""

    @patch("apps.professores.views.services.get_usuarios_conecta_formacao")
    def test_200_retorna_usuarios(self, mock_service: MagicMock) -> None:
        mock_service.return_value = [
            {
                "login": "7900001",
                "nome": "ANA",
                "nome_social": None,
                "perfil": "perfil",
            }
        ]
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/usuarios/conecta-formacao",
            data=["perfil"],
            content_type="application/json",
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json()[0]["nomeSocial"], None)
        mock_service.assert_called_once_with(["perfil"])

    @patch("apps.professores.views.services.get_usuarios_conecta_formacao")
    def test_404_quando_sem_usuarios(self, mock_service: MagicMock) -> None:
        mock_service.return_value = None
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/usuarios/conecta-formacao",
            data=["perfil"],
            content_type="application/json",
        )

        self.assertEqual(resp.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(resp.json(), "Não foram encontrados usuários.")


class FuncionariosSupervisoresViewTest(SimpleTestCase):
    """Valida a busca de supervisores por DRE."""

    @patch("apps.professores.views.services.get_supervisores_por_dre")
    def test_200_retorna_supervisores(self, mock_service: MagicMock) -> None:
        mock_service.return_value = [
            {
                "codigo_rf": "000001",
                "nome_servidor": "NOME SERVIDOR",
            },
        ]
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/supervisores/100001",
            data=["000001"],
            content_type="application/json",
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json()[0]["codigoRF"], "000001")
        self.assertEqual(resp.json()[0]["nomeServidor"], "NOME SERVIDOR")
        mock_service.assert_called_once_with("100001", ["000001"])

    @patch("apps.professores.views.services.get_supervisores_por_dre")
    def test_404_quando_sem_supervisores(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = []
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/supervisores/100001",
            data=["000001"],
            content_type="application/json",
        )

        self.assertEqual(resp.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(resp.json(), "Não foram encontrados supervisores.")

    def test_400_quando_lista_vazia(self) -> None:
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/supervisores/100001",
            data=[],
            content_type="application/json",
        )

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            "A lista de códigos de supervisores é obrigatória.",
        )

    @patch("apps.professores.views.services.get_supervisores_por_dre")
    def test_502_quando_sidecar_retorna_objeto(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = {"codigo_rf": "000001"}
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/supervisores/100001",
            data=["000001"],
            content_type="application/json",
        )

        self.assertEqual(resp.status_code, status.HTTP_502_BAD_GATEWAY)


class DRESupervisoresViewTest(SimpleTestCase):
    """Valida a busca de supervisores da DRE."""

    @patch("apps.professores.views.services.get_supervisores_dre")
    def test_200_retorna_supervisores(self, mock_service: MagicMock) -> None:
        mock_service.return_value = [
            {
                "codigo_rf": "7900002",
                "nome_servidor": "NOME SERVIDOR",
            },
        ]
        client = _cliente_autenticado()

        resp = client.get("/api/DREs/100001/supervisores")

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(
            resp.json(),
            [{"codigoRF": "7900002", "nomeServidor": "NOME SERVIDOR"}],
        )
        mock_service.assert_called_once_with("100001")

    @patch("apps.professores.views.services.get_supervisores_dre")
    def test_200_quando_lista_vazia(self, mock_service: MagicMock) -> None:
        mock_service.return_value = []
        client = _cliente_autenticado()

        resp = client.get("/api/DREs/100001/supervisores")

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json(), [])

    @patch("apps.professores.views.services.get_supervisores_dre")
    def test_502_quando_sidecar_retorna_objeto(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = {"codigo_rf": "7900002"}
        client = _cliente_autenticado()

        resp = client.get("/api/DREs/100001/supervisores")

        self.assertEqual(resp.status_code, status.HTTP_502_BAD_GATEWAY)


class FuncionariosPerfisViewTest(SimpleTestCase):
    """Valida usuários SGP por perfil."""

    @patch("apps.professores.views.services.get_usuarios_sgp_por_perfil")
    def test_200_com_codigo_dre_legado(self, mock_service: MagicMock) -> None:
        mock_service.return_value = [
            {
                "cd_cargo": "3360",
                "codigo_funcao_atividade": 0,
                "codigo_rf": "000001",
                "funcao_externo": 0,
                "login": None,
                "nome_servidor": "ANA",
                "tipo_funcao_externo": 0,
            }
        ]
        client = _cliente_autenticado()

        resp = client.get("/api/funcionarios/perfis/perfil-x?CodigoDre=100001")

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(
            resp.json(),
            [
                {
                    "cd_Cargo": 3360,
                    "codigoFuncaoAtividade": 0,
                    "codigoRf": "000001",
                    "funcaoExterno": 0,
                    "login": None,
                    "nomeServidor": "ANA",
                    "tipoFuncaoExterno": 0,
                }
            ],
        )
        mock_service.assert_called_once_with(
            "perfil-x",
            {"codigo_dre": "100001"},
        )

    @patch("apps.professores.views.services.get_usuarios_sgp_por_perfil")
    def test_200_com_codigo_rf_legado(self, mock_service: MagicMock) -> None:
        mock_service.return_value = [
            {
                "cd_cargo": "3379",
                "codigo_funcao_atividade": 0,
                "codigo_rf": "7900003",
                "funcao_externo": 0,
                "login": None,
                "nome_servidor": "ANA",
                "tipo_funcao_externo": 0,
            }
        ]
        client = _cliente_autenticado()

        resp = client.get("/api/funcionarios/perfis/perfil-x?CodigoRf=7900003")

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json()[0]["codigoRf"], "7900003")
        self.assertEqual(resp.json()[0]["login"], None)
        mock_service.assert_called_once_with(
            "perfil-x",
            {"codigo_rf": "7900003"},
        )

    @patch("apps.professores.views.services.get_usuarios_sgp_por_perfil")
    def test_400_quando_sidecar_retorna_texto(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = "erro"
        client = _cliente_autenticado()

        resp = client.get("/api/funcionarios/perfis/perfil-x?CodigoDre=100001")

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(resp.json(), "erro")
        mock_service.assert_called_once_with(
            "perfil-x",
            {"codigo_dre": "100001"},
        )

    @patch("apps.professores.views.services.get_usuarios_sgp_por_perfil")
    def test_400_quando_sem_codigo_dre_ou_rf(
        self, mock_service: MagicMock
    ) -> None:
        client = _cliente_autenticado()

        resp = client.get("/api/funcionarios/perfis/perfil-x")

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            "O código da Dre ou código rf/login deve ser informados.",
        )
        mock_service.assert_not_called()

    @patch(
        "apps.professores.views.services.get_funcionarios_sgp_por_perfil_dre"
    )
    def test_503_quando_api_indisponivel(
        self, mock_service: MagicMock
    ) -> None:
        request = httpx.Request("GET", "https://professores.local/test")
        mock_service.side_effect = httpx.ConnectError(
            "Circuit breaker aberto para professores",
            request=request,
        )
        client = _cliente_autenticado()

        resp = client.get("/api/funcionarios/perfis/perfil-x/dres/100002")

        self.assertEqual(resp.status_code, status.HTTP_503_SERVICE_UNAVAILABLE)
        self.assertEqual(
            resp.json(),
            {"detail": "Serviço de professores indisponível."},
        )


class FuncionariosPerfisDreViewTest(SimpleTestCase):
    """Valida funcionários SGP por perfil e DRE."""

    @patch(
        "apps.professores.views.services.get_funcionarios_sgp_por_perfil_dre"
    )
    def test_200_com_filtros_legado(self, mock_service: MagicMock) -> None:
        mock_service.return_value = [
            {
                "cd_cargo": "3352",
                "codigo_funcao_atividade": 0,
                "codigo_rf": "7900004",
                "funcao_externo": 0,
                "login": None,
                "nome_servidor": "CRISTINA",
                "tipo_funcao_externo": 0,
            }
        ]
        client = _cliente_autenticado()
        path = "/api/funcionarios/perfis/perfil-x/dres/100002"
        query = "?CodigoUe=000102&CodigoRf=7900004&NomeServidor=CRISTINA"

        resp = client.get(f"{path}{query}")

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(
            resp.json(),
            [
                {
                    "cd_Cargo": 3352,
                    "codigoFuncaoAtividade": 0,
                    "codigoRf": "7900004",
                    "funcaoExterno": 0,
                    "login": None,
                    "nomeServidor": "CRISTINA",
                    "tipoFuncaoExterno": 0,
                }
            ],
        )
        mock_service.assert_called_once_with(
            "perfil-x",
            "100002",
            {
                "codigo_ue": "000102",
                "codigo_rf": "7900004",
                "nome_servidor": "CRISTINA",
            },
        )

    @patch(
        "apps.professores.views.services.get_funcionarios_sgp_por_perfil_dre"
    )
    def test_204_quando_sidecar_retorna_none(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = None
        client = _cliente_autenticado()

        resp = client.get("/api/funcionarios/perfis/perfil-x/dres/100002")

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)

    @patch(
        "apps.professores.views.services.get_funcionarios_sgp_por_perfil_dre"
    )
    def test_400_quando_sidecar_retorna_texto(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = "erro"
        client = _cliente_autenticado()

        resp = client.get("/api/funcionarios/perfis/perfil-x/dres/100002")

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(resp.json(), "erro")


class EscolaFuncionariosCargoViewTest(SimpleTestCase):
    """Valida a busca de funcionários por escola e cargo."""

    @patch("apps.professores.views.services.get_funcionarios_escola_por_cargo")
    def test_200_retorna_funcionarios(self, mock_service: MagicMock) -> None:
        mock_service.return_value = [
            {
                "codigo_rf": "000001",
                "nome": "NOME SERVIDOR",
                "data_inicio": "03/19/2024 00:00:00",
                "data_fim": None,
                "cargo": None,
                "codigo_tipo_funcao_atividade": 14,
                "esta_afastado": False,
                "funcao_externo": 0,
                "tipo_funcao_externo": 0,
            },
        ]
        client = _cliente_autenticado()

        resp = client.get("/api/escolas/000123/funcionarios/cargos/14")

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json()[0]["codigoRF"], "000001")
        mock_service.assert_called_once_with("000123", "14")

    def test_400_quando_codigo_cargo_e_somente_espacos(self) -> None:
        client = _cliente_autenticado()

        resp = client.get("/api/escolas/000123/funcionarios/cargos/%20")

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            {"detail": MSG_CODIGO_CARGO_OBRIGATORIO},
        )

    def test_400_quando_codigo_ue_e_somente_espacos(self) -> None:
        client = _cliente_autenticado()

        resp = client.get("/api/escolas/%20/funcionarios/cargos/14")

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            {"detail": "É necessário informar o codigoUE."},
        )

    @patch("apps.professores.views.services.get_funcionarios_escola_por_cargo")
    def test_204_quando_sem_conteudo(self, mock_service: MagicMock) -> None:
        mock_service.return_value = None
        client = _cliente_autenticado()

        resp = client.get("/api/escolas/000123/funcionarios/cargos/14")

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)


class EscolaFuncionariosCargosViewTest(SimpleTestCase):
    """Valida resposta de funcionários da escola por cargos."""

    @patch("apps.professores.views.services.get_funcionarios_escola_cargos")
    def test_200_retorna_funcionarios(self, mock_service: MagicMock) -> None:
        mock_service.return_value = [
            {
                "codigo_rf": "7900005",
                "nome": None,
                "cargo_id": 3239,
            },
        ]
        client = _cliente_autenticado()

        resp = client.get(
            "/api/escolas/000103/funcionarios/cargos"
            "?cargos=3239&cargos=3240&dre_codigo=1"
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(
            resp.json(),
            [
                {
                    "funcionarioRF": "7900005",
                    "funcionarioNome": None,
                    "cargoId": 3239,
                },
            ],
        )
        mock_service.assert_called_once_with(
            "000103",
            {"cargos": ["3239", "3240"], "dre_codigo": "1"},
        )

    @patch("apps.professores.views.services.get_funcionarios_escola_cargos")
    def test_204_quando_sem_conteudo(self, mock_service: MagicMock) -> None:
        mock_service.return_value = None
        client = _cliente_autenticado()

        resp = client.get("/api/escolas/000103/funcionarios/cargos")

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)

    @patch("apps.professores.views.services.get_funcionarios_escola_cargos")
    def test_200_lista_vazia_com_apenas_dre_codigo(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = []
        client = _cliente_autenticado()

        resp = client.get(
            "/api/escolas/000103/funcionarios/cargos?dre_codigo=1"
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json(), [])
        mock_service.assert_called_once_with(
            "000103",
            {"dre_codigo": "1"},
        )

    @patch("apps.professores.views.services.get_funcionarios_escola_cargos")
    def test_502_quando_sidecar_retorna_texto(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = "erro de contrato"
        client = _cliente_autenticado()

        resp = client.get("/api/escolas/000103/funcionarios/cargos")

        self.assertEqual(resp.status_code, status.HTTP_502_BAD_GATEWAY)
        self.assertEqual(
            resp.json(),
            {"detail": "Resposta inválida da API de professores."},
        )

    def test_400_quando_codigo_ue_e_somente_espacos(self) -> None:
        client = _cliente_autenticado()

        resp = client.get("/api/escolas/%20/funcionarios/cargos")

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            {"detail": "É necessário informar o codigoUE."},
        )


class EscolaFuncionariosFuncoesAtividadesViewTest(SimpleTestCase):
    """Valida resposta de funcionários por funções atividades."""

    @patch(
        "apps.professores.views.services."
        "get_funcionarios_escola_funcoes_atividades"
    )
    def test_200_retorna_funcionarios(self, mock_service: MagicMock) -> None:
        mock_service.return_value = [
            {
                "codigo_rf": "7900007",
                "nome": None,
                "codigo_funcao_atividade": 30,
            },
        ]
        client = _cliente_autenticado()

        resp = client.get(
            "/api/escolas/000103/funcionarios/funcoes-atividades"
            "?funcoes_atividades=30&funcoes_atividades=31&codigo_dre=1"
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(
            resp.json(),
            [
                {
                    "funcionarioRF": "7900007",
                    "funcionarioNome": None,
                    "funcaoAtividadeId": 30,
                },
            ],
        )
        mock_service.assert_called_once_with(
            "000103",
            {"funcoes_atividades": ["30", "31"], "codigo_dre": "1"},
        )

    @patch(
        "apps.professores.views.services."
        "get_funcionarios_escola_funcoes_atividades"
    )
    def test_204_quando_sem_conteudo(self, mock_service: MagicMock) -> None:
        mock_service.return_value = None
        client = _cliente_autenticado()

        resp = client.get(
            "/api/escolas/000103/funcionarios/funcoes-atividades"
        )

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)

    @patch(
        "apps.professores.views.services."
        "get_funcionarios_escola_funcoes_atividades"
    )
    def test_200_lista_vazia_com_apenas_codigo_dre(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = []
        client = _cliente_autenticado()

        resp = client.get(
            "/api/escolas/000103/funcionarios/funcoes-atividades"
            "?codigo_dre=1"
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json(), [])
        mock_service.assert_called_once_with(
            "000103",
            {"codigo_dre": "1"},
        )

    @patch(
        "apps.professores.views.services."
        "get_funcionarios_escola_funcoes_atividades"
    )
    def test_502_quando_sidecar_retorna_texto(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = "erro de contrato"
        client = _cliente_autenticado()

        resp = client.get(
            "/api/escolas/000103/funcionarios/funcoes-atividades"
        )

        self.assertEqual(resp.status_code, status.HTTP_502_BAD_GATEWAY)
        self.assertEqual(
            resp.json(),
            {"detail": "Resposta inválida da API de professores."},
        )

    def test_400_quando_codigo_ue_e_somente_espacos(self) -> None:
        client = _cliente_autenticado()

        resp = client.get("/api/escolas/%20/funcionarios/funcoes-atividades")

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            {"detail": "É necessário informar o codigoUE."},
        )


class EscolaFuncionariosFuncoesExternasViewTest(SimpleTestCase):
    """Valida resposta de funcionários por funções externas."""

    @patch(
        "apps.professores.views.services."
        "get_funcionarios_escola_funcoes_externas"
    )
    def test_200_retorna_funcionarios(self, mock_service: MagicMock) -> None:
        mock_service.return_value = [
            {
                "cpf": "11122233366",
                "funcao_externo": 5,
            },
        ]
        client = _cliente_autenticado()

        resp = client.get(
            "/api/escolas/400870/funcionarios/funcoes-externas"
            "?funcoes=5&funcoes=6&codigo_dre=1"
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(
            resp.json(),
            [
                {
                    "funcionarioCpf": "11122233366",
                    "funcaoExternaId": 5,
                },
            ],
        )
        mock_service.assert_called_once_with(
            "400870",
            {"funcoes": ["5", "6"], "codigo_dre": "1"},
        )

    @patch(
        "apps.professores.views.services."
        "get_funcionarios_escola_funcoes_externas"
    )
    def test_204_quando_sem_conteudo_com_codigo_dre(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = None
        client = _cliente_autenticado()

        resp = client.get(
            "/api/escolas/400870/funcionarios/funcoes-externas?codigo_dre=1"
        )

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)

    @patch(
        "apps.professores.views.services."
        "get_funcionarios_escola_funcoes_externas"
    )
    def test_200_lista_vazia_com_apenas_codigo_dre(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = []
        client = _cliente_autenticado()

        resp = client.get(
            "/api/escolas/400870/funcionarios/funcoes-externas?codigo_dre=1"
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json(), [])
        mock_service.assert_called_once_with(
            "400870",
            {"codigo_dre": "1"},
        )

    @patch(
        "apps.professores.views.services."
        "get_funcionarios_escola_funcoes_externas"
    )
    def test_400_quando_sem_codigo_dre(self, mock_service: MagicMock) -> None:
        client = _cliente_autenticado()

        resp = client.get(
            "/api/escolas/400870/funcionarios/funcoes-externas"  # NOSONAR
            "?funcoes=5"
        )

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(resp.content, b"")
        mock_service.assert_not_called()

    @patch(
        "apps.professores.views.services."
        "get_funcionarios_escola_funcoes_externas"
    )
    def test_502_quando_sidecar_retorna_texto(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = "erro de contrato"
        client = _cliente_autenticado()

        resp = client.get(
            "/api/escolas/400870/funcionarios/funcoes-externas?codigo_dre=1"
        )

        self.assertEqual(resp.status_code, status.HTTP_502_BAD_GATEWAY)
        self.assertEqual(
            resp.json(),
            {"detail": "Resposta inválida da API de professores."},
        )

    def test_400_quando_codigo_ue_e_somente_espacos(self) -> None:
        client = _cliente_autenticado()

        resp = client.get("/api/escolas/%20/funcionarios/funcoes-externas")

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            {"detail": "É necessário informar o codigoUE."},
        )


class EscolaFuncionariosFuncaoExternaViewTest(SimpleTestCase):
    """Valida resposta de funcionários por uma função externa."""

    @patch(
        "apps.professores.views.services."
        "get_funcionarios_escola_por_funcao_externa"
    )
    def test_200_retorna_funcionarios(self, mock_service: MagicMock) -> None:
        """Testa retorno de funcionários por função externa."""
        mock_service.return_value = [
            {
                "codigo_rf": "000001",
                "nome": "NOME SERVIDOR",
                "data_inicio": None,
                "data_fim": None,
                "cargo": "",
                "codigo_cargo": "",
                "codigo_tipo_funcao_atividade": 0,
                "esta_afastado": False,
                "funcao_externo": 7,
                "tipo_funcao_externo": 2,
            },
        ]
        client = _cliente_autenticado()

        resp = client.get(
            "/api/escolas/000123/funcionarios/funcoes-externas/7"
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        item = resp.json()[0]
        self.assertEqual(item["codigoRF"], "000001")
        self.assertEqual(item["nomeServidor"], "NOME SERVIDOR")
        self.assertEqual(item["funcaoExterno"], 7)
        self.assertEqual(item["tipoFuncaoExterno"], 2)
        mock_service.assert_called_once_with("000123", "7")

    @patch(
        "apps.professores.views.services."
        "get_funcionarios_escola_por_funcao_externa"
    )
    def test_204_quando_sem_conteudo(self, mock_service: MagicMock) -> None:
        """Testa 204 quando o sidecar retorna None para função externa."""
        mock_service.return_value = None
        client = _cliente_autenticado()

        resp = client.get(
            "/api/escolas/000123/funcionarios/funcoes-externas/7"
        )

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)

    @patch(
        "apps.professores.views.services."
        "get_funcionarios_escola_por_funcao_externa"
    )
    def test_204_quando_lista_vazia(self, mock_service: MagicMock) -> None:
        """Testa 204 quando o sidecar retorna lista vazia."""
        mock_service.return_value = []
        client = _cliente_autenticado()

        resp = client.get(
            "/api/escolas/000123/funcionarios/funcoes-externas/7"
        )

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)

    @patch(
        "apps.professores.views.services."
        "get_funcionarios_escola_por_funcao_externa"
    )
    def test_502_quando_sidecar_retorna_texto(
        self, mock_service: MagicMock
    ) -> None:
        """Testa 502 quando o sidecar retorna texto para função externa."""
        mock_service.return_value = "erro de contrato"
        client = _cliente_autenticado()

        resp = client.get(
            "/api/escolas/000123/funcionarios/funcoes-externas/7"
        )

        self.assertEqual(resp.status_code, status.HTTP_502_BAD_GATEWAY)
        self.assertEqual(
            resp.json(),
            {"detail": "Resposta inválida da API de professores."},
        )

    def test_400_quando_codigo_ue_e_somente_espacos(self) -> None:
        """Testa 400 para codigoUE vazio na função externa."""
        client = _cliente_autenticado()

        resp = client.get("/api/escolas/%20/funcionarios/funcoes-externas/7")

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            {"detail": "É necessário informar o codigoUE."},
        )


class EscolaFuncionariosFuncaoAtividadeViewTest(SimpleTestCase):
    """Valida resposta de funcionários por uma função atividade."""

    @patch(
        "apps.professores.views.services."
        "get_funcionarios_escola_por_funcao_atividade"
    )
    def test_200_retorna_funcionarios(self, mock_service: MagicMock) -> None:
        """Testa retorno de funcionários por função atividade."""
        mock_service.return_value = [
            {
                "codigo_rf": "7900003",
                "nome": "NOME SERVIDOR",
                "codigo_cargo": "3379",
                "codigo_tipo_funcao_atividade": 1,
                "funcao_externo": 0,
                "tipo_funcao_externo": 0,
            },
        ]
        client = _cliente_autenticado()

        resp = client.get(
            "/api/escolas/000123/funcionarios/funcoes-atividades/1"
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(
            resp.json(),
            [
                {
                    "codigoRf": "7900003",
                    "login": None,
                    "nomeServidor": "NOME SERVIDOR",
                    "cdCargo": 3379,
                    "codigoFuncaoAtividade": 1,
                    "funcaoExterno": 0,
                    "tipoFuncaoExterno": 0,
                },
            ],
        )
        mock_service.assert_called_once_with("000123", "1")

    @patch(
        "apps.professores.views.services."
        "get_funcionarios_escola_por_funcao_atividade"
    )
    def test_204_quando_sem_conteudo(self, mock_service: MagicMock) -> None:
        """Testa 204 quando o sidecar retorna None para função atividade."""
        mock_service.return_value = None
        client = _cliente_autenticado()

        resp = client.get(
            "/api/escolas/000123/funcionarios/funcoes-atividades/1"
        )

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)

    @patch(
        "apps.professores.views.services."
        "get_funcionarios_escola_por_funcao_atividade"
    )
    def test_204_quando_lista_vazia(self, mock_service: MagicMock) -> None:
        """Testa 204 quando o sidecar retorna lista vazia."""
        mock_service.return_value = []
        client = _cliente_autenticado()

        resp = client.get(
            "/api/escolas/000123/funcionarios/funcoes-atividades/1"
        )

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)

    @patch(
        "apps.professores.views.services."
        "get_funcionarios_escola_por_funcao_atividade"
    )
    def test_502_quando_sidecar_retorna_texto(
        self, mock_service: MagicMock
    ) -> None:
        """Testa 502 quando o sidecar retorna texto para função atividade."""
        mock_service.return_value = "erro de contrato"
        client = _cliente_autenticado()

        resp = client.get(
            "/api/escolas/000123/funcionarios/funcoes-atividades/1"
        )

        self.assertEqual(resp.status_code, status.HTTP_502_BAD_GATEWAY)
        self.assertEqual(
            resp.json(),
            {"detail": "Resposta inválida da API de professores."},
        )

    def test_400_quando_codigo_ue_e_somente_espacos(self) -> None:
        """Testa 400 para codigoUE vazio na função atividade."""
        client = _cliente_autenticado()

        resp = client.get("/api/escolas/%20/funcionarios/funcoes-atividades/1")

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            {"detail": "É necessário informar o codigoUE."},
        )


class ProfessorDisciplinaTurmasViewTest(SimpleTestCase):
    """Valida a busca de turmas por professor e disciplina."""

    @patch("apps.professores.views.services.get_turmas_professor_disciplina")
    def test_200_retorna_turmas(self, mock_service: MagicMock) -> None:
        mock_service.return_value = [
            {
                "codigo_turma": "9100001",
                "data_disponibilizacao_aulas": "2026-12-22T00:00:00",
                "data_atribuicao_aula": "2026-03-30T00:00:00",
            },
        ]
        client = _cliente_autenticado()

        resp = client.post(
            "/api/professores/000001/disciplina/5/turmas",
            ["9100001"],
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json()[0]["codigoTurma"], "9100001")
        mock_service.assert_called_once_with("000001", "5", ["9100001"])

    @patch("apps.professores.views.services.get_turmas_professor_disciplina")
    def test_502_quando_sidecar_retorna_lista_simples(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = ["9100001"]
        client = _cliente_autenticado()

        resp = client.post(
            "/api/professores/000001/disciplina/5/turmas",
            ["9100001"],
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_502_BAD_GATEWAY)
        self.assertEqual(
            resp.json(),
            {"detail": "Resposta inválida da API de professores."},
        )
        mock_service.assert_called_once_with("000001", "5", ["9100001"])

    @patch("apps.professores.views.services.get_turmas_professor_disciplina")
    def test_204_quando_sem_conteudo(self, mock_service: MagicMock) -> None:
        mock_service.return_value = None
        client = _cliente_autenticado()

        resp = client.post(
            "/api/professores/000001/disciplina/5/turmas",
            ["9100001"],
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)

    def test_400_quando_lista_vazia(self) -> None:
        client = _cliente_autenticado()

        resp = client.post(
            "/api/professores/000001/disciplina/5/turmas",
            [],
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)

    def test_400_quando_codigo_rf_e_somente_espacos(self) -> None:
        client = _cliente_autenticado()

        resp = client.post(
            "/api/professores/%20/disciplina/5/turmas",
            ["9100001"],
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            {"detail": "É necessário informar o codigoRF."},
        )

    def test_400_quando_disciplina_e_somente_espacos(self) -> None:
        client = _cliente_autenticado()

        resp = client.post(
            "/api/professores/000001/disciplina/%20/turmas",
            ["9100001"],
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            {"detail": "É necessário informar a disciplina."},
        )


class ProfessorTurmasViewTest(SimpleTestCase):
    """Valida a busca de turmas atribuídas ao professor."""

    @patch(
        "apps.professores.views.services.montar_turmas_atribuidas_professor"
    )
    def test_200_retorna_turmas(self, mock_service: MagicMock) -> None:
        """Testa retorno de turmas atribuídas ao professor."""
        mock_service.return_value = [
            {
                "cod_escola": "000103",
                "cod_turma": 9100001,
                "tipo_turma": 1,
                "ano": "1",
                "ano_letivo": 2026,
                "cod_modalidade": 5,
                "cod_dre": "100001",
                "dre": "DRE TESTE",
                "dre_abrev": "DRE-T",
                "modalidade": "Fundamental",
                "nome_turma": "1A",
                "semestre": 0,
                "tipo_ue": "EMEF",
                "cod_tipo_ue": 1,
                "cod_ue": "000103",
                "ue": "EMEF TESTE",
                "ue_abrev": "EMEF T.",
                "tipo_escola": "EMEF",
                "cod_tipo_escola": 1,
                "duracao_turno": 5,
                "tipo_turno": 4,
                "ensino_especial": False,
                "serie_ensino": "1 ANO",
                "data_inicio_turma": "2024-02-01T00:00:00",
                "data_fim_turma": None,
                "extinta": False,
            },
        ]
        client = _cliente_autenticado()

        resp = client.get("/api/professores/000001/turmas")

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json()[0]["codTurma"], 9100001)
        self.assertEqual(resp.json()[0]["nomeTurma"], "1A")
        self.assertEqual(resp.json()[0]["codTipoEscola"], 1)
        mock_service.assert_called_once_with("000001")

    @patch(
        "apps.professores.views.services.montar_turmas_atribuidas_professor"
    )
    def test_204_quando_lista_vazia(self, mock_service: MagicMock) -> None:
        """Retorna 204 quando não há turmas do professor."""
        mock_service.return_value = []
        client = _cliente_autenticado()

        resp = client.get("/api/professores/000001/turmas")

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)

    def test_400_quando_codigo_rf_e_somente_espacos(self) -> None:
        """Testa 400 quando o código RF do professor é apenas espaços."""
        client = _cliente_autenticado()

        resp = client.get("/api/professores/%20/turmas")

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            {"detail": "É necessário informar o codigoRF."},
        )


class FuncionarioTurmaDisciplinasViewTest(SimpleTestCase):
    """Valida disciplinas por turma."""

    @patch("apps.professores.views.services.get_disciplinas_turma")
    def test_200_retorna_disciplinas(self, mock_service: MagicMock) -> None:
        mock_service.return_value = [
            {
                "codigo": 512,
                "codigo_componente_curricular_pai": None,
                "descricao": "Arte",
                "tipo_escola": "1",
                "territorio_saber": False,
            }
        ]
        client = _cliente_autenticado()

        resp = client.get("/api/funcionarios/turmas/9100001/disciplinas")

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(
            resp.json(),
            [
                {
                    "codDisciplina": 512,
                    "codDisciplinaPai": None,
                    "codCompTerritorioSaber": 0,
                    "disciplina": "Arte",
                    "professor": None,
                    "regencia": False,
                    "tipoEscola": None,
                    "territorioSaber": False,
                    "codigosTerritoriosAgrupamento": [],
                }
            ],
        )
        mock_service.assert_called_once_with("9100001")

    @patch("apps.professores.views.services.get_disciplinas_turma")
    def test_204_quando_lista_vazia(self, mock_service: MagicMock) -> None:
        mock_service.return_value = []
        client = _cliente_autenticado()

        resp = client.get("/api/funcionarios/turmas/9100001/disciplinas")

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)

    def test_400_quando_codigo_turma_e_somente_espacos(self) -> None:
        client = _cliente_autenticado()

        resp = client.get("/api/funcionarios/turmas/%20/disciplinas")

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            {"detail": "É necessário informar o codigoTurma."},
        )


class FuncionarioPerfilTurmaDisciplinasViewTest(SimpleTestCase):
    """Valida disciplinas do funcionário por turma."""

    @patch("apps.professores.views.services.get_disciplinas_funcionario_turma")
    def test_200_repassa_parametros_temporarios(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = [
            {
                "codigo": 512,
                "codigo_componente_curricular_pai": None,
                "descricao": "Arte",
                "tipo_escola": "1",
                "territorio_saber": False,
            }
        ]
        client = _cliente_autenticado()

        resp = client.get(
            "/api/funcionarios/000001/perfis/perfil-x"
            "/turmas/9100001/disciplinas?abrangencia=3&cargos=3239"
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json()[0]["codDisciplina"], 512)
        mock_service.assert_called_once_with(
            "000001",
            "perfil-x",
            "9100001",
            abrangencia=3,
            cargos=[3239],
        )

    @patch("apps.professores.views.services.get_disciplinas_funcionario_turma")
    def test_204_quando_lista_vazia(self, mock_service: MagicMock) -> None:
        mock_service.return_value = []
        client = _cliente_autenticado()

        resp = client.get(
            "/api/funcionarios/000001/perfis/perfil-x"
            "/turmas/9100001/disciplinas"
        )

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)

    @patch("apps.professores.views.services.get_disciplinas_funcionario_turma")
    def test_400_quando_login_vazio(self, mock_service: MagicMock) -> None:
        client = _cliente_autenticado()

        resp = client.get(
            "/api/funcionarios/%20/perfis/perfil-x"
            "/turmas/9100001/disciplinas"
        )

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(), {"detail": "É necessário informar o login."}
        )
        mock_service.assert_not_called()


class FuncionarioPerfilTurmaDisciplinasPlanejamentoViewTest(SimpleTestCase):
    """Valida disciplinas de planejamento."""

    @patch("apps.professores.views.services.get_disciplinas_funcionario_turma")
    def test_200_repassa_planejamento_e_abrangencia(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = [
            {
                "codigo": 512,
                "codigo_componente_curricular_pai": None,
                "descricao": "Arte",
                "tipo_escola": "1",
                "territorio_saber": False,
            }
        ]
        client = _cliente_autenticado()

        resp = client.get(
            "/api/funcionarios/000001/perfis/perfil-x"
            "/turmas/9100001/disciplinas/planejamento?abrangencia=2"
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json()[0]["codDisciplina"], 512)
        mock_service.assert_called_once_with(
            "000001",
            "perfil-x",
            "9100001",
            planejamento=True,
            abrangencia=2,
        )

    @patch("apps.professores.views.services.get_disciplinas_funcionario_turma")
    def test_204_quando_lista_vazia(self, mock_service: MagicMock) -> None:
        mock_service.return_value = []
        client = _cliente_autenticado()

        resp = client.get(
            "/api/funcionarios/000001/perfis/perfil-x"
            "/turmas/9100001/disciplinas/planejamento"
        )

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)


class FuncionarioPerfilTurmasViewTest(SimpleTestCase):
    """Valida abrangência de turmas por perfil."""

    @patch(
        "apps.professores.views.services.get_abrangencia_funcionario_perfil"
    )
    def test_200_repassa_parametros_temporarios(
        self, mock_service: MagicMock
    ) -> None:
        payload: dict[str, object] = {"abrangencia": None, "dres": []}
        mock_service.return_value = payload
        client = _cliente_autenticado()

        resp = client.get(
            "/api/funcionarios/000001/perfis/perfil-x/turmas"
            "?abrangencia=4&cargos=3239&funcoesId=1&grupo=2"
            "&dreCodigo=100001&ehPerfilManual=true"
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(
            resp.json(),
            {
                "abrangencia": {
                    "grupoID": "perfil-x",
                    "cargosId": [3239],
                    "funcoesId": [1],
                    "grupo": 2,
                    "abrangencia": 4,
                    "ehPerfilManual": True,
                },
                "dres": [],
            },
        )
        mock_service.assert_called_once_with(
            "000001",
            "perfil-x",
            abrangencia=4,
            cargos=[3239],
            funcoes=[1],
            grupo=2,
            dre_codigo="100001",
            eh_perfil_manual=True,
        )

    @patch(
        "apps.professores.views.services.get_abrangencia_funcionario_perfil"
    )
    def test_204_quando_sem_conteudo(self, mock_service: MagicMock) -> None:
        mock_service.return_value = None
        client = _cliente_autenticado()

        resp = client.get("/api/funcionarios/000001/perfis/perfil-x/turmas")

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)

    @patch(
        "apps.professores.views.services.get_abrangencia_funcionario_perfil"
    )
    def test_400_quando_perfil_vazio(self, mock_service: MagicMock) -> None:
        client = _cliente_autenticado()

        resp = client.get("/api/funcionarios/000001/perfis/%20/turmas")

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(), {"detail": "É necessário informar o perfil."}
        )
        mock_service.assert_not_called()


class FuncionariosTurmasViewTest(SimpleTestCase):
    """Valida abrangência de turmas por UEs."""

    @patch("apps.professores.views.services.get_abrangencia_ues")
    def test_200_retorna_abrangencia(self, mock_service: MagicMock) -> None:
        mock_service.return_value = []
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/turmas",
            ["000102"],
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json(), {"abrangencia": None, "dres": []})
        mock_service.assert_called_once_with(["000102"])

    @patch("apps.professores.views.services.get_abrangencia_ues")
    def test_204_quando_sem_conteudo(self, mock_service: MagicMock) -> None:
        mock_service.return_value = None
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/turmas",
            ["000102"],
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)


class FuncionariosBuscarTurmasElegiveisViewTest(SimpleTestCase):
    """Valida busca de turmas elegíveis."""

    @patch("apps.professores.views.services.get_turmas_elegiveis")
    def test_200_retorna_turmas(self, mock_service: MagicMock) -> None:
        payload = {
            "CodigoRf": "000001",
            "CodigoTurma": 1,
            "ComponenteCurricular": 2,
        }
        mock_service.return_value = [
            {"nome_turma": "1A", "cod_turma": 9100001}
        ]
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/BuscarTurmasElegiveis",
            payload,
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(
            resp.json(), [{"nomeTurma": "1A", "codTurma": 9100001}]
        )
        mock_service.assert_called_once_with(payload)

    @patch("apps.professores.views.services.get_turmas_elegiveis")
    def test_204_quando_lista_vazia(self, mock_service: MagicMock) -> None:
        mock_service.return_value = []
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/BuscarTurmasElegiveis",
            {
                "CodigoRf": "000001",
                "CodigoTurma": 1,
                "ComponenteCurricular": 2,
            },
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)


class FuncionariosViewTest(SimpleTestCase):
    """Valida busca de funcionários por filtros."""

    @patch("apps.professores.views.services.get_funcionarios")
    def test_200_retorna_funcionarios(self, mock_service: MagicMock) -> None:
        payload = {"CodigoUE": "000102"}
        mock_service.return_value = [{"codigo_rf": "000001"}]
        client = _cliente_autenticado()

        resp = client.post("/api/funcionarios", payload, format="json")

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json()[0]["codigoRf"], "000001")
        mock_service.assert_called_once_with(payload)

    @patch("apps.professores.views.services.get_funcionarios")
    def test_204_quando_sem_conteudo(self, mock_service: MagicMock) -> None:
        mock_service.return_value = None
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios",
            {"CodigoUE": "000102"},
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)


class ProfessorBuscarPorRfDreUeViewTest(SimpleTestCase):
    """Valida a busca de professor por RF, DRE e UE."""

    @patch("apps.professores.views.services.get_professor_por_rf_dre_ue")
    def test_200_retorna_professor(self, mock_service: MagicMock) -> None:
        """Testa retorno de professor por RF, DRE e UE."""
        mock_service.return_value = {
            "codigo_rf": "000001",
            "nome": "NOME PROFESSOR",
        }
        client = _cliente_autenticado()

        resp = client.get("/api/professores/000001/BuscarPorRfDreUe/2026")

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(
            resp.json(),
            {"codigoRF": "000001", "nome": "NOME PROFESSOR"},
        )
        mock_service.assert_called_once_with("000001", 2026, {})

    @patch("apps.professores.views.services.get_professor_por_rf_dre_ue")
    def test_200_repassa_filtros(self, mock_service: MagicMock) -> None:
        """Repassa filtros de DRE, UE e outros cargos."""
        mock_service.return_value = {
            "codigo_rf": "000001",
            "nome": "NOME PROFESSOR",
        }
        client = _cliente_autenticado()

        resp = client.get(
            "/api/professores/000001/BuscarPorRfDreUe/2026"
            "?dre_id=1&ue_id=000103&buscar_outros_cargos=true"
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        mock_service.assert_called_once_with(
            "000001",
            2026,
            {
                "dre_id": "1",
                "ue_id": "000103",
                "buscar_outros_cargos": "true",
            },
        )

    @patch("apps.professores.views.services.get_professor_por_rf_dre_ue")
    def test_204_quando_professor_ausente(
        self, mock_service: MagicMock
    ) -> None:
        """Retorna 204 quando professor está ausente."""
        mock_service.return_value = None
        client = _cliente_autenticado()

        resp = client.get("/api/professores/000001/BuscarPorRfDreUe/2026")

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)

    def test_400_quando_codigo_rf_e_somente_espacos(self) -> None:
        """Testa 400 quando o código RF do professor é apenas espaços."""
        client = _cliente_autenticado()

        resp = client.get("/api/professores/%20/BuscarPorRfDreUe/2026")

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            {"detail": "É necessário informar o codigoRF."},
        )


class AdministradorSgpEscolaViewTest(SimpleTestCase):
    """Valida endpoint de administradores SGP da escola."""

    @patch("apps.professores.views.services.get_administradores_sgp_escola")
    def test_200_retorna_lista_de_rfs(self, mock_service: MagicMock) -> None:
        """Retorna 200 com array de RFs."""
        mock_service.return_value = ["7821972", "7980302"]
        client = _cliente_autenticado()

        resp = client.get("/api/escolas/000103/administrador-sgp")

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json(), ["7821972", "7980302"])
        mock_service.assert_called_once_with("000103")

    @patch("apps.professores.views.services.get_administradores_sgp_escola")
    def test_200_retorna_array_vazio_quando_sem_dados(
        self, mock_service: MagicMock
    ) -> None:
        """Retorna 200 com array vazio quando não há administradores."""
        mock_service.return_value = []
        client = _cliente_autenticado()

        resp = client.get("/api/escolas/999999/administrador-sgp")

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json(), [])

    @patch("apps.professores.views.services.get_administradores_sgp_escola")
    def test_200_permite_duplicatas(self, mock_service: MagicMock) -> None:
        """Mantém duplicatas como no legado."""
        mock_service.return_value = ["6940773", "6940773", "7385005"]
        client = _cliente_autenticado()

        resp = client.get("/api/escolas/100003/administrador-sgp")

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json(), ["6940773", "6940773", "7385005"])

    def test_400_quando_codigo_ue_vazio(self) -> None:
        """Retorna 400 quando código UE é vazio."""
        client = _cliente_autenticado()

        resp = client.get("/api/escolas/%20/administrador-sgp")

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)

    @patch("apps.professores.views.services.get_administradores_sgp_escola")
    def test_200_retorna_array_direto_nao_objeto(
        self, mock_service: MagicMock
    ) -> None:
        """Garante que retorna array JSON direto, não objeto."""
        mock_service.return_value = ["1234567"]
        client = _cliente_autenticado()

        resp = client.get("/api/escolas/000103/administrador-sgp")

        # Deve ser array, não {"items": [...]}
        self.assertIsInstance(resp.json(), list)


class ProfessoresBuscarPorListaRfAnoViewTest(SimpleTestCase):
    """Valida a busca de professores por lista de RF e ano."""

    @patch("apps.professores.views.services.get_professores_por_lista_rf_ano")
    def test_200_retorna_professores(self, mock_service: MagicMock) -> None:
        """Testa retorno de professores por lista de RF e ano."""
        mock_service.return_value = [
            {"codigo_rf": "000001", "nome": "NOME PROFESSOR"},
        ]
        client = _cliente_autenticado()

        resp = client.post(
            "/api/professores/2026/BuscarPorListaRF",
            ["000001"],
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(
            resp.json(),
            [{"codigoRF": "000001", "nome": "NOME PROFESSOR"}],
        )
        mock_service.assert_called_once_with(2026, ["000001"])

    @patch("apps.professores.views.services.get_professores_por_lista_rf_ano")
    def test_204_quando_sem_conteudo(self, mock_service: MagicMock) -> None:
        """Retorna 204 quando não há professores."""
        mock_service.return_value = None
        client = _cliente_autenticado()

        resp = client.post(
            "/api/professores/2026/BuscarPorListaRF",
            ["000001"],
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)

    def test_400_quando_lista_vazia(self) -> None:
        """Testa 400 quando a lista de RF está vazia."""
        client = _cliente_autenticado()

        resp = client.post(
            "/api/professores/2026/BuscarPorListaRF",
            [],
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)


class FuncionariosUnidadeViewTest(SimpleTestCase):
    """Valida funcionarios por unidade."""

    @patch("apps.professores.views.services.get_funcionarios_unidade")
    def test_200_retorna_funcionarios(self, mock_service: MagicMock) -> None:
        mock_service.return_value = [
            {
                "login": "11122233388",
                "nome_servidor": "LUCAS FICTICIO",
                "perfil": "5be1e074-37d6-e911-abd6-f81654fe895d",
            }
        ]
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/unidade/100004",
            ["5BE1E074-37D6-E911-ABD6-F81654FE895D"],
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(
            resp.json(),
            [
                {
                    "login": "11122233388",
                    "nomeServidor": "LUCAS FICTICIO",
                    "perfil": "5be1e074-37d6-e911-abd6-f81654fe895d",
                }
            ],
        )
        mock_service.assert_called_once_with(
            "100004",
            ["5BE1E074-37D6-E911-ABD6-F81654FE895D"],
        )

    @patch("apps.professores.views.services.get_funcionarios_unidade")
    def test_404_quando_lista_vazia(self, mock_service: MagicMock) -> None:
        mock_service.return_value = []
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/unidade/0",
            ["perfil"],
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(resp.json(), "Nao foram encontrados funcionarios.")

    def test_400_quando_body_invalido(self) -> None:
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/unidade/100004",
            [],
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)

    @patch("apps.professores.views.services.get_funcionarios_unidade")
    def test_502_quando_sidecar_retorna_objeto(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = {"erro": "contrato"}
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/unidade/100004",
            ["perfil"],
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_502_BAD_GATEWAY)


class FuncionariosAdminsSmeViewTest(SimpleTestCase):
    """Valida administradores SME por perfis."""

    @patch("apps.professores.views.services.get_funcionarios_admins_sme")
    def test_200_retorna_array_de_strings(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = ["9521992", "9466002"]
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/admins/sme",
            ["EA741BF4-47EA-486D-8B88-5327521BCFC5"],
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json(), ["9521992", "9466002"])
        mock_service.assert_called_once_with(
            ["EA741BF4-47EA-486D-8B88-5327521BCFC5"]
        )

    @patch("apps.professores.views.services.get_funcionarios_admins_sme")
    def test_200_retorna_array_vazio(self, mock_service: MagicMock) -> None:
        mock_service.return_value = []
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/admins/sme",
            ["perfil"],
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json(), [])

    def test_400_quando_body_invalido(self) -> None:
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/admins/sme",
            {"perfil": "x"},
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)

    @patch("apps.professores.views.services.get_funcionarios_admins_sme")
    def test_502_quando_sidecar_retorna_objeto(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = {"erro": "contrato"}
        client = _cliente_autenticado()

        resp = client.post(
            "/api/funcionarios/admins/sme",
            ["perfil"],
            format="json",
        )

        self.assertEqual(resp.status_code, status.HTTP_502_BAD_GATEWAY)


class FuncionarioDadosSigpaeViewTest(SimpleTestCase):
    """Valida dados SIGPAE do funcionario."""

    @patch("apps.professores.views.services.get_funcionario_dados_sigpae")
    def test_200_retorna_dados_sigpae(self, mock_service: MagicMock) -> None:
        mock_service.return_value = {
            "rf": "7900001",
            "cpf": "11122233344",
            "email": "funcionario.ficticio@sme.prefeitura.sp.gov.br",
            "cargos": [
                {
                    "codigo_cargo": 3239,
                    "descricao_cargo": "PROF.ED.INF.E ENS.FUND.I",
                    "codigo_unidade": "000101",
                    "descricao_unidade": "EMEF FICTICIA DE TESTE",
                    "codigo_dre": "100000",
                    "contrato_externo": False,
                }
            ],
            "nome": "FUNCIONARIO FICTICIO TESTE",
            "inexistente_eol": False,
        }
        client = _cliente_autenticado()

        resp = client.get("/api/funcionarios/DadosSigpae/7900001")

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json()["inexistenteEol"], False)
        self.assertEqual(resp.json()["cargos"][0]["codigoCargo"], 3239)
        mock_service.assert_called_once_with("7900001")

    @patch("apps.professores.views.services.get_funcionario_dados_sigpae")
    def test_preserva_erro_http_do_sidecar(
        self, mock_service: MagicMock
    ) -> None:
        request = httpx.Request("GET", "https://professores.local/test")
        response = httpx.Response(
            601,
            json="Sem informacoes na base de dados para o Codigo Rf informado",
            request=request,
        )
        mock_service.side_effect = httpx.HTTPStatusError(
            "erro",
            request=request,
            response=response,
        )
        client = _cliente_autenticado()

        resp = client.get("/api/funcionarios/DadosSigpae/0")

        self.assertEqual(resp.status_code, 601)
        self.assertEqual(
            resp.json(),
            "Sem informacoes na base de dados para o Codigo Rf informado",
        )

    @patch("apps.professores.views.services.get_funcionario_dados_sigpae")
    def test_502_quando_sidecar_retorna_lista(
        self, mock_service: MagicMock
    ) -> None:
        mock_service.return_value = []
        client = _cliente_autenticado()

        resp = client.get("/api/funcionarios/DadosSigpae/7900001")

        self.assertEqual(resp.status_code, status.HTTP_502_BAD_GATEWAY)


class ProfessorEhEmeiViewTest(SimpleTestCase):
    """Valida a verificação de vínculo do professor com EMEI."""

    @patch("apps.professores.views.services.get_eh_emei")
    def test_200_retorna_booleano(self, mock_service: MagicMock) -> None:
        """Retorna booleano de vínculo com EMEI."""
        mock_service.return_value = True
        client = _cliente_autenticado()

        resp = client.get("/api/professores/000001/ehEmei")

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertTrue(resp.json())
        mock_service.assert_called_once_with("000001")

    def test_400_quando_codigo_rf_e_somente_espacos(self) -> None:
        """Testa 400 quando o código RF do professor é apenas espaços."""
        client = _cliente_autenticado()

        resp = client.get("/api/professores/%20/ehEmei")

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            {"detail": "É necessário informar o codigoRF."},
        )


class ProfessorAutoCompleteViewTest(SimpleTestCase):
    """Valida o autocomplete de professores por DRE e ano."""

    @patch("apps.professores.views.services.get_autocomplete_professores")
    def test_200_retorna_professores(self, mock_service: MagicMock) -> None:
        """Testa retorno de professores para autocomplete por DRE e ano."""
        mock_service.return_value = [
            {"codigo_rf": "000001", "nome_servidor": "ANA FICTICIA"},
        ]
        client = _cliente_autenticado()

        resp = client.get(
            "/api/professores/2026/AutoComplete/1?ue_id=000103&nome=ana"
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(
            resp.json(),
            [{"codigoRF": "000001", "nome": "ANA FICTICIA"}],
        )
        mock_service.assert_called_once_with(
            2026,
            "1",
            {"ue_id": "000103", "nome": "ana"},
        )

    @patch("apps.professores.views.services.get_autocomplete_professores")
    def test_200_lista_vazia_quando_sem_conteudo(
        self, mock_service: MagicMock
    ) -> None:
        """Retorna lista vazia quando não há conteúdo."""
        mock_service.return_value = None
        client = _cliente_autenticado()

        resp = client.get(
            "/api/professores/2026/AutoComplete/1?ue_id=000103&nome=ana"
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json(), [])

    @patch("apps.professores.views.services.get_autocomplete_professores")
    def test_200_lista_vazia_quando_lista_vazia(
        self, mock_service: MagicMock
    ) -> None:
        """Retorna lista vazia."""
        mock_service.return_value = []
        client = _cliente_autenticado()

        resp = client.get(
            "/api/professores/2026/AutoComplete/1?ue_id=000103&nome=ana"
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json(), [])

    @patch("apps.professores.views.services.get_autocomplete_professores")
    def test_502_quando_sidecar_retorna_texto(
        self, mock_service: MagicMock
    ) -> None:
        """Testa 502 quando o sidecar retorna texto para autocomplete."""
        mock_service.return_value = "erro de contrato"
        client = _cliente_autenticado()

        resp = client.get(
            "/api/professores/2026/AutoComplete/1?ue_id=000103&nome=ana"
        )

        self.assertEqual(resp.status_code, status.HTTP_502_BAD_GATEWAY)
        self.assertEqual(
            resp.json(),
            {"detail": "Resposta inválida da API de professores."},
        )

    def test_400_quando_dre_id_e_somente_espacos(self) -> None:
        """Testa 400 quando o dreId é apenas espaços."""
        client = _cliente_autenticado()

        resp = client.get(
            "/api/professores/2026/AutoComplete/%20?ue_id=000103&nome=ana"
        )

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            {"detail": "É necessário informar o dreId."},
        )

    @patch("apps.professores.views.services.get_autocomplete_professores")
    def test_400_quando_ue_id_ausente(self, mock_service: MagicMock) -> None:
        """Testa 400 quando o ueId não é informado."""
        client = _cliente_autenticado()

        resp = client.get("/api/professores/2026/AutoComplete/1?nome=ana")

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            {"detail": "É necessário informar o ueId."},
        )
        mock_service.assert_not_called()

    @patch("apps.professores.views.services.get_autocomplete_professores")
    def test_400_quando_nome_ausente(self, mock_service: MagicMock) -> None:
        """Testa 400 quando o nome não é informado."""
        client = _cliente_autenticado()

        resp = client.get("/api/professores/2026/AutoComplete/1?ue_id=000103")

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            {"detail": "É necessário informar o nome."},
        )
        mock_service.assert_not_called()

    @patch("apps.professores.views.services.get_autocomplete_professores")
    def test_204_quando_nome_menor_que_dois_caracteres(
        self, mock_service: MagicMock
    ) -> None:
        """Testa 204 quando o nome informado tem menos de dois caracteres."""
        client = _cliente_autenticado()

        resp = client.get(
            "/api/professores/2026/AutoComplete/1?ue_id=000103&nome=a"
        )

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)
        mock_service.assert_not_called()


class ProfessorBuscaTurmasAtribuidasEscolaViewTest(SimpleTestCase):
    """Valida turmas atribuídas ao professor por escola."""

    @patch(
        "apps.professores.views.services."
        "get_turmas_atribuidas_professor_escola"
    )
    def test_200_retorna_turmas(self, mock_service: MagicMock) -> None:
        mock_service.return_value = [_turma_atribuida_simplificada()]
        client = _cliente_autenticado()

        resp = client.get(
            "/api/professores/000001/escolas/000103/turmas/anos_letivos/2026"
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json(), [_turma_atribuida_simplificada()])
        mock_service.assert_called_once_with("000001", "000103", 2026)

    @patch(
        "apps.professores.views.services."
        "get_turmas_atribuidas_professor_escola"
    )
    def test_404_quando_sem_conteudo(self, mock_service: MagicMock) -> None:
        mock_service.return_value = []
        client = _cliente_autenticado()

        resp = client.get(
            "/api/professores/000001/escolas/000103/turmas/anos_letivos/2026"
        )

        self.assertEqual(resp.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(resp.json(), _MSG_TURMAS_NAO_ENCONTRADAS)

    @patch(
        "apps.professores.views.services."
        "get_turmas_atribuidas_professor_escola"
    )
    def test_400_quando_codigo_escola_e_somente_espacos(
        self, mock_service: MagicMock
    ) -> None:
        client = _cliente_autenticado()

        resp = client.get(
            "/api/professores/000001/escolas/%20/turmas/anos_letivos/2026"
        )

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            {"detail": "É necessário informar o codigoUE."},
        )
        mock_service.assert_not_called()


class BuscaTurmasAtribuidasProfessoresEscolaViewTest(SimpleTestCase):
    """Valida turmas atribuídas aos professores por escola."""

    @patch(
        "apps.professores.views.services."
        "get_turmas_atribuidas_professores_escola"
    )
    def test_200_retorna_turmas(self, mock_service: MagicMock) -> None:
        mock_service.return_value = [_turma_atribuida_simplificada()]
        client = _cliente_autenticado()

        resp = client.get(
            "/api/professores/escolas/000103/turmas/anos_letivos/2026"
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json(), [_turma_atribuida_simplificada()])
        mock_service.assert_called_once_with("000103", 2026)

    @patch(
        "apps.professores.views.services."
        "get_turmas_atribuidas_professores_escola"
    )
    def test_404_quando_sem_conteudo(self, mock_service: MagicMock) -> None:
        mock_service.return_value = None
        client = _cliente_autenticado()

        resp = client.get(
            "/api/professores/escolas/000103/turmas/anos_letivos/2026"
        )

        self.assertEqual(resp.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(resp.json(), _MSG_TURMAS_NAO_ENCONTRADAS)

    @patch(
        "apps.professores.views.services."
        "get_turmas_atribuidas_professores_escola"
    )
    def test_400_quando_codigo_escola_e_somente_espacos(
        self, mock_service: MagicMock
    ) -> None:
        client = _cliente_autenticado()

        resp = client.get(
            "/api/professores/escolas/%20/turmas/anos_letivos/2026"
        )

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            {"detail": "É necessário informar o codigoRF."},
        )
        mock_service.assert_not_called()


class ProfessorBuscarTurmasAtribuidasViewTest(SimpleTestCase):
    """Valida turmas atribuídas ao professor por ano letivo."""

    @patch("apps.professores.views.services.get_turmas_atribuidas_professor")
    def test_200_retorna_turmas(self, mock_service: MagicMock) -> None:
        mock_service.return_value = [_turma_atribuida_simplificada()]
        client = _cliente_autenticado()

        resp = client.get("/api/professores/000001/turmas/anos_letivos/2026")

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json(), [_turma_atribuida_simplificada()])
        mock_service.assert_called_once_with("000001", 2026)

    @patch("apps.professores.views.services.get_turmas_atribuidas_professor")
    def test_404_quando_sem_conteudo(self, mock_service: MagicMock) -> None:
        mock_service.return_value = []
        client = _cliente_autenticado()

        resp = client.get("/api/professores/000001/turmas/anos_letivos/2026")

        self.assertEqual(resp.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(resp.json(), _MSG_TURMAS_NAO_ENCONTRADAS)

    @patch("apps.professores.views.services.get_turmas_atribuidas_professor")
    def test_400_quando_codigo_rf_e_somente_espacos(
        self, mock_service: MagicMock
    ) -> None:
        client = _cliente_autenticado()

        resp = client.get("/api/professores/%20/turmas/anos_letivos/2026")

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            {"detail": "É necessário informar o codigoRF."},
        )
        mock_service.assert_not_called()


class ProfessorVerificarAtribuicaoDisciplinaViewTest(SimpleTestCase):
    """Valida os parâmetros da verificação de atribuição por disciplina."""

    _URL = (
        "/api/professores/000001/turmas/123/disciplinas/456"
        "/atribuicao/verificar/data"
    )

    @patch(
        "apps.professores.views.services."
        "verificar_atribuicao_disciplina_territorio_saber"
    )
    def test_repassa_false_booleano_e_retorno_true(
        self,
        mock_service: MagicMock,
    ) -> None:
        mock_service.return_value = True
        client = _cliente_autenticado()

        resp = client.get(
            self._URL,
            {
                "dataConsulta": "2026-07-28",
                "territorioSaber": "false",
            },
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertIs(resp.json(), True)
        mock_service.assert_called_once_with(
            "000001",
            "123",
            "456",
            "2026-07-28",
            False,
        )

    @patch(
        "apps.professores.views.services."
        "verificar_atribuicao_disciplina_territorio_saber"
    )
    def test_400_para_data_invalida(
        self,
        mock_service: MagicMock,
    ) -> None:
        client = _cliente_autenticado()

        resp = client.get(self._URL, {"dataConsulta": "28/07/2026"})

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        mock_service.assert_not_called()


class ProfessorVerificarAtribuicaoViewTest(SimpleTestCase):
    """Valida a verificação de atribuição unificada (data ISO + território)."""

    _URL = (
        "/api/professores/000001/turmas/123/disciplinas/456"
        "/atribuicao/verificar/datas"
    )

    @patch(
        "apps.professores.views.services."
        "verificar_atribuicao_disciplina_territorio_saber"
    )
    def test_repassa_false_booleano_e_retorno_true(
        self,
        mock_service: MagicMock,
    ) -> None:
        mock_service.return_value = True
        client = _cliente_autenticado()

        resp = client.get(
            self._URL,
            {
                "data": "2026-07-28",
                "territorioSaber": "false",
            },
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertIs(resp.json(), True)
        mock_service.assert_called_once_with(
            "000001",
            "123",
            "456",
            "2026-07-28",
            False,
        )

    @patch(
        "apps.professores.views.services."
        "verificar_atribuicao_disciplina_territorio_saber"
    )
    def test_repassa_true_booleano_e_retorno_false(
        self,
        mock_service: MagicMock,
    ) -> None:
        mock_service.return_value = False
        client = _cliente_autenticado()

        resp = client.get(
            self._URL,
            {
                "data": "2026-07-28",
                "territorioSaber": "true",
            },
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertIs(resp.json(), False)
        mock_service.assert_called_once_with(
            "000001",
            "123",
            "456",
            "2026-07-28",
            True,
        )

    @patch(
        "apps.professores.views.services."
        "verificar_atribuicao_disciplina_territorio_saber"
    )
    def test_territorio_saber_default_false_quando_ausente(
        self,
        mock_service: MagicMock,
    ) -> None:
        mock_service.return_value = True
        client = _cliente_autenticado()

        client.get(self._URL, {"data": "2026-07-28"})

        mock_service.assert_called_once_with(
            "000001",
            "123",
            "456",
            "2026-07-28",
            False,
        )

    @patch(
        "apps.professores.views.services."
        "verificar_atribuicao_disciplina_territorio_saber"
    )
    def test_400_para_data_ausente(
        self,
        mock_service: MagicMock,
    ) -> None:
        client = _cliente_autenticado()

        resp = client.get(self._URL)

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        mock_service.assert_not_called()

    @patch(
        "apps.professores.views.services."
        "verificar_atribuicao_disciplina_territorio_saber"
    )
    def test_400_para_data_invalida(
        self,
        mock_service: MagicMock,
    ) -> None:
        client = _cliente_autenticado()

        resp = client.get(self._URL, {"data": "28/07/2026"})

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        mock_service.assert_not_called()

    @patch(
        "apps.professores.views.services."
        "verificar_atribuicao_disciplina_territorio_saber"
    )
    def test_400_quando_codigo_rf_e_somente_espacos(
        self,
        mock_service: MagicMock,
    ) -> None:
        client = _cliente_autenticado()

        resp = client.get(
            "/api/professores/%20/turmas/123/disciplinas/456"
            "/atribuicao/verificar/datas",
            {"data": "2026-07-28"},
        )

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        mock_service.assert_not_called()

    @patch(
        "apps.professores.views.services."
        "verificar_atribuicao_disciplina_territorio_saber"
    )
    def test_false_quando_codigo_turma_tem_letras(
        self,
        mock_service: MagicMock,
    ) -> None:
        """Reproduz o false do .NET para codigoTurma não numérico."""
        client = _cliente_autenticado()

        resp = client.get(
            "/api/professores/000001/turmas/abc/disciplinas/456"
            "/atribuicao/verificar/datas",
            {"data": "2026-07-28"},
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertIs(resp.json(), False)
        mock_service.assert_not_called()

    @patch(
        "apps.professores.views.services."
        "verificar_atribuicao_disciplina_territorio_saber"
    )
    def test_false_quando_disciplina_id_tem_letras(
        self,
        mock_service: MagicMock,
    ) -> None:
        """Reproduz o false do .NET para disciplinaId não numérico."""
        client = _cliente_autenticado()

        resp = client.get(
            "/api/professores/000001/turmas/123/disciplinas/abc"
            "/atribuicao/verificar/datas",
            {"data": "2026-07-28"},
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertIs(resp.json(), False)
        mock_service.assert_not_called()


class ProfessorVerificarAtribuicaoDataViewTest(SimpleTestCase):
    """Valida a verificação da atribuição por data."""

    _URL_BASE = "/api/professores/000001/turmas/9100002"
    _URL = _URL_BASE + "/atribuicao/verificar/data"

    @patch(
        "apps.professores.views.services."
        "verificar_atribuicao_professor_turma"
    )
    def test_200_repassa_parametros_e_retorno(
        self,
        mock_service: MagicMock,
    ) -> None:
        mock_service.return_value = True

        resp = _cliente_autenticado().get(
            self._URL,
            {"dataConsulta": "2026-07-28"},
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertIs(resp.json(), True)
        mock_service.assert_called_once_with(
            "000001",
            "9100002",
            "2026-07-28",
        )

    @patch(
        "apps.professores.views.services."
        "verificar_atribuicao_professor_turma"
    )
    def test_400_quando_data_ausente(
        self,
        mock_service: MagicMock,
    ) -> None:
        resp = _cliente_autenticado().get(self._URL)

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        mock_service.assert_not_called()


class ProfessorVerificarAtribuicaoPeriodoViewTest(SimpleTestCase):
    """Valida o endpoint de atribuição por período."""

    _URL = (
        "/api/professores/000001/turmas/9100002/componentes/89"
        "/atribuicao/periodo/inicio/2026-07-01/fim/2026-07-31"
    )

    @patch(
        "apps.professores.views.services."
        "get_atribuicoes_professor_turma_disciplina"
    )
    @patch("apps.professores.views.services.verificar_atribuicao_periodo")
    def test_post_200_repassa_periodo_e_retorna_booleano(
        self,
        mock_service: MagicMock,
        mock_atribuicoes: MagicMock,
    ) -> None:
        """Repassa os parâmetros normalizados para o serviço."""
        mock_service.return_value = True
        mock_atribuicoes.return_value = [
            {
                "codigo_turma": 9100002,
                "disciplina_id": 89,
                "data_inicio_atribuicao": "2026-07-01T00:00:00",
                "data_fim_atribuicao": "2026-07-31T00:00:00",
            }
        ]

        resp = _cliente_autenticado().post(self._URL)

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertIs(resp.json(), True)
        mock_service.assert_called_once_with(
            "000001",
            "9100002",
            "89",
            "2026-07-01T00:00:00-03:00",
            "2026-07-31T00:00:00-03:00",
            [
                {
                    "codigo_turma": "9100002",
                    "ano_letivo": None,
                    "nome_turma": None,
                    "data_inicio_atribuicao": "2026-07-01T00:00:00",
                    "data_fim_atribuicao": "2026-07-31T00:00:00",
                    "data_fim_turma": None,
                    "ano_atribuicao": None,
                    "codigo_rf": None,
                    "disciplina_id": "89",
                    "disciplina_nome": None,
                    "disciplinas_agrupadas_ids": [],
                    "nome_professor": None,
                }
            ],
        )

    @patch("apps.professores.views.services.verificar_atribuicao_periodo")
    def test_post_400_quando_data_e_invalida(
        self,
        mock_service: MagicMock,
    ) -> None:
        """Rejeita data que não esteja em formato ISO 8601."""
        url = self._URL.replace("2026-07-01", "data-invalida")

        resp = _cliente_autenticado().post(url)

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(resp.json(), "Parâmetros do período são inválidos.")
        mock_service.assert_not_called()

    @patch("apps.professores.views.services.verificar_atribuicao_periodo")
    def test_post_400_quando_periodo_esta_invertido(
        self,
        mock_service: MagicMock,
    ) -> None:
        """Rejeita início posterior ao fim do período."""
        url = self._URL.replace(
            "inicio/2026-07-01/fim/2026-07-31",
            "inicio/2026-08-01/fim/2026-07-31",
        )

        resp = _cliente_autenticado().post(url)

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(resp.json(), "Parâmetros do período são inválidos.")
        mock_service.assert_not_called()

    def test_get_405_para_endpoint_post(self) -> None:
        """Mantém o verbo HTTP compatível com o endpoint .NET."""
        resp = _cliente_autenticado().get(self._URL)

        self.assertEqual(resp.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)


class _CodigoTurmaInvalidoMixin:
    """Valida o 400 genérico do .NET para codigoTurma não numérico.

    Compartilhado entre a rota depreciada e a rota atual de titulares por
    turma, que têm o mesmo comportamento de validação de path param.
    """

    _URL: str

    @patch(
        "apps.professores.views.services."
        "buscar_professores_titulares_por_turma"
    )
    def test_400_quando_codigo_turma_tem_letras(
        self,
        mock_service: MagicMock,
    ) -> None:
        """Reproduz o 400 genérico do .NET para codigoTurma não numérico."""
        url = self._URL.replace("9100002", "abc123")

        resp = _cliente_autenticado().get(url)

        test_case: Any = self
        test_case.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        test_case.assertEqual(
            resp.json(),
            "Houve um comportamento inesperado do sistema. "
            "Por favor, contate a SME.",
        )
        mock_service.assert_not_called()


class ProfessoresTitularesPorTurmaViewTest(
    _CodigoTurmaInvalidoMixin, SimpleTestCase
):
    """Valida a busca de professores titulares por turma."""

    _URL = (
        "/api/professores/9100002/titulares"
        "/realizaAgrupamentoComponente/true"
    )

    @patch(
        "apps.professores.views.services."
        "buscar_professores_titulares_por_turma"
    )
    def test_200_repassa_filtros_e_retorna_professores(
        self,
        mock_service: MagicMock,
    ) -> None:
        """Delega a busca ao service com os filtros convertidos."""
        mock_service.return_value = [
            {
                "professor_rf": "000001",
                "nome_professor": "PROFESSOR",
                "disciplina": "CIENCIAS",
                "disciplina_id": "89",
                "disciplinas_id": "89,90",
                "turma_id": 9100002,
            }
        ]

        resp = _cliente_autenticado().get(
            self._URL,
            {"codigoRF": "000001", "dataReferencia": "2026-07-28"},
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(
            resp.json(),
            [
                {
                    "professorRf": "000001",
                    "nome_Professor": "PROFESSOR",
                    "disciplina": "CIENCIAS",
                    "disciplina_Id": "89",
                    "disciplinas_Id": "89,90",
                    "turma_Id": 9100002,
                }
            ],
        )
        argumentos = mock_service.call_args.args
        self.assertEqual(argumentos[0], "9100002")
        self.assertEqual(argumentos[1].date().isoformat(), "2026-07-28")
        self.assertIs(argumentos[2], True)

    @patch(
        "apps.professores.views.services."
        "buscar_professores_titulares_por_turma"
    )
    def test_nao_repassa_codigo_rf_ao_service(
        self,
        mock_service: MagicMock,
    ) -> None:
        """A rota atual ignora codigoRF: passa string vazia ao service."""
        mock_service.return_value = []

        _cliente_autenticado().get(self._URL, {"codigoRF": "0000001"})

        argumentos = mock_service.call_args.args
        self.assertEqual(argumentos[3], "")
        self.assertNotIn("0000001", argumentos)

    @patch(
        "apps.professores.views.services."
        "buscar_professores_titulares_por_turma"
    )
    def test_204_quando_nao_encontra_professores(
        self,
        mock_service: MagicMock,
    ) -> None:
        """Retorna ausência de conteúdo para uma lista vazia."""
        mock_service.return_value = []

        resp = _cliente_autenticado().get(self._URL)

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)
        mock_service.assert_called_once()

    @patch(
        "apps.professores.views.services."
        "buscar_professores_titulares_por_turma"
    )
    def test_400_para_data_referencia_invalida(
        self,
        mock_service: MagicMock,
    ) -> None:
        """Reproduz o 400 genérico do .NET para data em formato inválido."""
        resp = _cliente_autenticado().get(
            self._URL,
            {"dataReferencia": "data-invalida"},
        )

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            "Houve um comportamento inesperado do sistema. "
            "Por favor, contate a SME.",
        )
        mock_service.assert_not_called()

    @patch(
        "apps.professores.views.services."
        "buscar_professores_titulares_por_turma"
    )
    def test_404_para_realiza_agrupamento_invalido(
        self,
        mock_service: MagicMock,
    ) -> None:
        """Não chama o service quando o booleano é inválido."""
        url = self._URL.replace("/true", "/valor-invalido")

        resp = _cliente_autenticado().get(url)

        self.assertEqual(resp.status_code, status.HTTP_404_NOT_FOUND)
        mock_service.assert_not_called()


class ProfessoresTitularesPorTurmaPorRfViewTest(
    _CodigoTurmaInvalidoMixin, SimpleTestCase
):
    """Valida a busca de titulares por turma com filtro de RF."""

    _URL = (
        "/api/professores/9100002/titularesPorRf"
        "/realizaAgrupamentoComponente/true"
    )

    @patch(
        "apps.professores.views.services."
        "buscar_professores_titulares_por_turma"
    )
    def test_200_repassa_codigo_rf_ao_service(
        self,
        mock_service: MagicMock,
    ) -> None:
        """Repassa o codigoRF como quarto argumento do service."""
        mock_service.return_value = [
            {
                "professor_rf": "0000001",
                "nome_professor": "PROFESSOR",
                "disciplina": "CIENCIAS",
                "disciplina_id": "89",
                "disciplinas_id": "89",
                "turma_id": 9100002,
            }
        ]

        resp = _cliente_autenticado().get(
            self._URL,
            {"codigoRF": "0000001", "dataReferencia": "2026-07-28"},
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        argumentos = mock_service.call_args.args
        self.assertEqual(argumentos[0], "9100002")
        self.assertEqual(argumentos[1].date().isoformat(), "2026-07-28")
        self.assertIs(argumentos[2], True)
        self.assertEqual(argumentos[3], "0000001")

    @patch(
        "apps.professores.views.services."
        "buscar_professores_titulares_por_turma"
    )
    def test_200_sem_codigo_rf_repassa_string_vazia(
        self,
        mock_service: MagicMock,
    ) -> None:
        """Sem codigoRF na query, o service recebe string vazia."""
        mock_service.return_value = []

        resp = _cliente_autenticado().get(self._URL)

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)
        argumentos = mock_service.call_args.args
        self.assertEqual(argumentos[3], "")

    @patch(
        "apps.professores.views.services."
        "buscar_professores_titulares_por_turma"
    )
    def test_400_para_data_referencia_invalida(
        self,
        mock_service: MagicMock,
    ) -> None:
        """Reproduz o 400 genérico do .NET para data em formato inválido."""
        resp = _cliente_autenticado().get(
            self._URL,
            {"dataReferencia": "data-invalida"},
        )

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            "Houve um comportamento inesperado do sistema. "
            "Por favor, contate a SME.",
        )
        mock_service.assert_not_called()

    @patch(
        "apps.professores.views.services."
        "buscar_professores_titulares_por_turma"
    )
    def test_404_para_agrupa_invalido(
        self,
        mock_service: MagicMock,
    ) -> None:
        """Não chama o service quando o booleano da rota é inválido."""
        url = self._URL.replace("/true", "/valor-invalido")

        resp = _cliente_autenticado().get(url)

        self.assertEqual(resp.status_code, status.HTTP_404_NOT_FOUND)
        mock_service.assert_not_called()


class ProfessorTitularPorTurmaDisciplinaViewTest(SimpleTestCase):
    """Valida a busca singular de professor titular."""

    _URL = (
        "/api/professores/titular/turmas/9100002"
        "/componentes-curriculares/89"
    )

    @patch(
        "apps.professores.views.services."
        "buscar_professor_titular_por_turma_disciplina"
    )
    def test_200_retorna_objeto_no_contrato_legado(
        self,
        mock_service: MagicMock,
    ) -> None:
        """Retorna um objeto, sem encapsulá-lo em uma lista."""
        mock_service.return_value = {
            "professor_rf": "000001",
            "nome_professor": "PROFESSOR",
            "disciplina": "CIENCIAS",
            "disciplina_id": "89",
            "disciplinas_id": "89,90",
            "turma_id": 9100002,
        }

        resp = _cliente_autenticado().get(self._URL)

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(
            resp.json(),
            {
                "professorRf": "000001",
                "nome_Professor": "PROFESSOR",
                "disciplina": "CIENCIAS",
                "disciplina_Id": "89",
                "disciplinas_Id": "89,90",
                "turma_Id": 9100002,
            },
        )
        mock_service.assert_called_once_with("9100002", "89")

    @patch(
        "apps.professores.views.services."
        "buscar_professor_titular_por_turma_disciplina"
    )
    def test_204_quando_professor_nao_e_encontrado(
        self,
        mock_service: MagicMock,
    ) -> None:
        """Retorna ausência de conteúdo quando o service retorna None."""
        mock_service.return_value = None

        resp = _cliente_autenticado().get(self._URL)

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)

    @patch(
        "apps.professores.views.services."
        "buscar_professor_titular_por_turma_disciplina"
    )
    def test_400_quando_codigo_turma_esta_em_branco(
        self,
        mock_service: MagicMock,
    ) -> None:
        """Não consulta o service sem código de turma válido."""
        url = self._URL.replace("9100002", "%20%20")

        resp = _cliente_autenticado().get(url)

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(), "Código RF e Código de Turma, são obrigatórios."
        )
        mock_service.assert_not_called()


class ProfessoresTitularesPorUeViewTest(SimpleTestCase):
    """Valida a busca de professores titulares por UE."""

    _URL = "/api/professores/titulares/ue/094765/2026-08-10"

    @patch(
        "apps.professores.views.services."
        "buscar_professores_titulares_por_ue"
    )
    def test_200_repassa_parametros_e_serializa_retorno(
        self,
        mock_service: MagicMock,
    ) -> None:
        """Delega a busca e preserva os campos do DTO legado."""
        mock_service.return_value = [
            {
                "professor_rf": "000001",
                "nome_professor": "PROFESSOR",
                "disciplina": "CIENCIAS",
                "disciplina_id": "89",
                "disciplinas_id": "89,90",
                "turma_id": 9100002,
            }
        ]

        resp = _cliente_autenticado().get(
            self._URL,
            {"realizaAgrupamento": "true"},
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json()[0]["professorRf"], "000001")
        self.assertEqual(resp.json()[0]["turma_Id"], 9100002)
        argumentos = mock_service.call_args.args
        self.assertEqual(argumentos[0], "094765")
        self.assertEqual(argumentos[1].date().isoformat(), "2026-08-10")
        self.assertIs(argumentos[2], True)

    @patch(
        "apps.professores.views.services."
        "buscar_professores_titulares_por_ue"
    )
    def test_204_quando_nao_encontra_professores(
        self,
        mock_service: MagicMock,
    ) -> None:
        """Retorna ausência de conteúdo para uma lista vazia."""
        mock_service.return_value = []

        resp = _cliente_autenticado().get(self._URL)

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)
        argumentos = mock_service.call_args.args
        self.assertIs(argumentos[2], False)

    @patch(
        "apps.professores.views.services."
        "buscar_professores_titulares_por_ue"
    )
    def test_400_quando_data_referencia_e_invalida(
        self,
        mock_service: MagicMock,
    ) -> None:
        """Rejeita uma data de referência inválida."""
        url = self._URL.replace("2026-08-10", "data-invalida")

        resp = _cliente_autenticado().get(url)

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(resp.json(), "A data de referência é obrigatória.")
        mock_service.assert_not_called()

    @patch(
        "apps.professores.views.services."
        "buscar_professores_titulares_por_ue"
    )
    def test_400_quando_codigo_ue_esta_em_branco(
        self,
        mock_service: MagicMock,
    ) -> None:
        """Retorna a mensagem legada quando o código da UE está em branco."""
        url = self._URL.replace("094765", "%20%20")

        resp = _cliente_autenticado().get(url)

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(resp.json(), "O código da Ue é obrigatório.")
        mock_service.assert_not_called()


class ProfessoresTitularesPorTurmasViewTest(SimpleTestCase):
    """Valida a busca de professores titulares por várias turmas."""

    _URL = "/api/professores/titulares"

    @patch(
        "apps.professores.views.services."
        "buscar_professores_titulares_por_turmas",
    )
    def test_200_repassa_lista_e_serializa_retorno(
        self,
        mock_service: MagicMock,
    ) -> None:
        """Repassa parâmetros repetidos e preserva o contrato legado."""
        mock_service.return_value = [
            {
                "professor_rf": "000001",
                "nome_professor": "PROFESSOR",
                "disciplina": "CIENCIAS",
                "disciplina_id": "89",
                "disciplinas_id": "89,90",
                "turma_id": 9100002,
            }
        ]

        resp = _cliente_autenticado().get(
            self._URL,
            [
                ("codigosTurmas", "3022108"),
                ("codigosTurmas", "3022109"),
            ],
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json()[0]["professorRf"], "000001")
        self.assertEqual(resp.json()[0]["turma_Id"], 9100002)
        mock_service.assert_called_once_with(["3022108", "3022109"])

    @patch(
        "apps.professores.views.services."
        "buscar_professores_titulares_por_turmas",
    )
    def test_400_quando_codigos_nao_sao_informados(
        self,
        mock_service: MagicMock,
    ) -> None:
        """Rejeita a consulta sem códigos de turmas."""
        resp = _cliente_autenticado().get(self._URL)

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(),
            {"detail": "Códigos de Turmas, são obrigatórios."},
        )
        mock_service.assert_not_called()

    @patch(
        "apps.professores.views.services."
        "buscar_professores_titulares_por_turmas",
    )
    def test_204_quando_nao_encontra_professores(
        self,
        mock_service: MagicMock,
    ) -> None:
        """Retorna ausência de conteúdo para uma lista vazia."""
        mock_service.return_value = []

        resp = _cliente_autenticado().get(
            self._URL,
            {"codigosTurmas": "3022108"},
        )

        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)
        mock_service.assert_called_once_with(["3022108"])


class ProfessorStatusAtribuicaoViewTest(SimpleTestCase):
    """Valida a consulta do status da atribuição."""

    @patch(
        "apps.professores.views.services."
        "get_status_atribuicao_professor_turma"
    )
    def test_200_repassa_parametros_e_retorno(
        self,
        mock_service: MagicMock,
    ) -> None:
        mock_service.return_value = {
            "ano_atribuicao": 2026,
            "data_cancelamento": None,
            "data_disponibilizacao": None,
            "data_fim_turma": None,
            "codigo_motivo_disponibilizacao": None,
        }

        resp = _cliente_autenticado().get(
            "/api/professores/000001/turmas/9100002/atribuicao/status"
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json()["anoAtribuicao"], 2026)
        mock_service.assert_called_once_with("000001", "9100002")


class ProfessorVerificarAtribuicaoDataTickViewTest(SimpleTestCase):
    """Valida a verificação da atribuição por data tick."""

    _URL_BASE = "/api/professores/000001/turmas/9100002/disciplinas/89"
    _URL = _URL_BASE + "/atribuicao/verificar/datatick"

    @patch(
        "apps.professores.views.services."
        "verificar_atribuicao_professor_turma_disciplina"
    )
    def test_200_repassa_tick_e_retorno(
        self,
        mock_service: MagicMock,
    ) -> None:
        mock_service.return_value = True

        resp = _cliente_autenticado().get(
            self._URL,
            {"dataConsultaTick": "639207072000000000"},
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertIs(resp.json(), True)
        mock_service.assert_called_once_with(
            "000001",
            "9100002",
            "89",
            "639207072000000000",
        )

    @patch(
        "apps.professores.views.services."
        "verificar_atribuicao_professor_turma_disciplina"
    )
    def test_400_quando_tick_invalido(
        self,
        mock_service: MagicMock,
    ) -> None:
        resp = _cliente_autenticado().get(
            self._URL,
            {"dataConsultaTick": "invalido"},
        )

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        mock_service.assert_not_called()


class ProfessorAtribuicaoTurmaDisciplinaViewTest(SimpleTestCase):
    """Valida a consulta das atribuições por disciplina."""

    _URL = "/api/professores/9100002/disciplinas/89/atribuicao/data"

    @patch("apps.professores.views.services.get_atribuicoes_turma_disciplina")
    def test_200_repassa_tick_e_retorna_lista(
        self,
        mock_service: MagicMock,
    ) -> None:
        mock_service.return_value = [
            {
                "codigo_turma": "9100002",
                "ano_letivo": None,
                "nome_turma": None,
                "data_inicio_atribuicao": None,
                "data_fim_atribuicao": None,
                "data_fim_turma": None,
                "ano_atribuicao": None,
                "codigo_rf": None,
                "disciplina_id": None,
                "disciplina_nome": None,
                "disciplinas_agrupadas_ids": None,
                "nome_professor": None,
            }
        ]

        resp = _cliente_autenticado().get(
            self._URL,
            {"dataTicks": "639207072000000000"},
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json()[0]["codigoTurma"], 9100002)
        mock_service.assert_called_once_with(
            "9100002",
            "89",
            "639207072000000000",
        )

    @patch("apps.professores.views.services.get_atribuicoes_turma_disciplina")
    def test_400_quando_tick_ausente(
        self,
        mock_service: MagicMock,
    ) -> None:
        resp = _cliente_autenticado().get(self._URL)

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        mock_service.assert_not_called()


class ProfessorAtribuicaoTurmaDisciplinaDataIsoViewTest(SimpleTestCase):
    """Valida a consulta das atribuições por disciplina, em ISO 8601."""

    _URL = "/api/professores/9100002/disciplinas/89/atribuicao/data-iso"

    @patch(
        "apps.professores.views.services.get_atribuicoes_turma_disciplina_iso"
    )
    def test_200_repassa_data_e_retorna_lista(
        self,
        mock_service: MagicMock,
    ) -> None:
        mock_service.return_value = [
            {
                "codigo_turma": "9100002",
                "ano_letivo": None,
                "nome_turma": None,
                "data_inicio_atribuicao": None,
                "data_fim_atribuicao": None,
                "data_fim_turma": None,
                "ano_atribuicao": None,
                "codigo_rf": None,
                "disciplina_id": None,
                "disciplina_nome": None,
                "disciplinas_agrupadas_ids": None,
                "nome_professor": None,
            }
        ]

        resp = _cliente_autenticado().get(
            self._URL,
            {"data": "2026-09-03"},
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json()[0]["codigoTurma"], 9100002)
        mock_service.assert_called_once_with(
            "9100002",
            "89",
            "2026-09-03",
        )

    @patch(
        "apps.professores.views.services.get_atribuicoes_turma_disciplina_iso"
    )
    def test_400_quando_data_ausente(
        self,
        mock_service: MagicMock,
    ) -> None:
        resp = _cliente_autenticado().get(self._URL)

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        mock_service.assert_not_called()

    @patch(
        "apps.professores.views.services.get_atribuicoes_turma_disciplina_iso"
    )
    def test_400_quando_data_invalida(
        self,
        mock_service: MagicMock,
    ) -> None:
        resp = _cliente_autenticado().get(self._URL, {"data": "03/09/2026"})

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        mock_service.assert_not_called()

    @patch(
        "apps.professores.views.services.get_atribuicoes_turma_disciplina_iso"
    )
    def test_200_lista_vazia_quando_codigo_turma_tem_letras(
        self,
        mock_service: MagicMock,
    ) -> None:
        """Reproduz o 200 com lista vazia do .NET para IDs não numéricos."""
        url = self._URL.replace("9100002", "abc123")

        resp = _cliente_autenticado().get(url, {"data": "2026-09-03"})

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json(), [])
        mock_service.assert_not_called()

    @patch(
        "apps.professores.views.services.get_atribuicoes_turma_disciplina_iso"
    )
    def test_200_lista_vazia_quando_disciplina_id_tem_letras(
        self,
        mock_service: MagicMock,
    ) -> None:
        """Reproduz o 200 com lista vazia do .NET para IDs não numéricos."""
        url = self._URL.replace("/89", "/abc")

        resp = _cliente_autenticado().get(url, {"data": "2026-09-03"})

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json(), [])
        mock_service.assert_not_called()


class ProfessorVerificarRecorrenciaDatasViewTest(SimpleTestCase):
    """Valida a verificação das datas recorrentes da atribuição."""

    _URL = (
        "/api/professores/000001/turmas/9100002/disciplinas/89"
        "/atribuicao/recorrencia/verificar/datas"
    )

    @patch(
        "apps.professores.views.services."
        "get_atribuicoes_professor_turma_disciplina"
    )
    @patch("apps.professores.views.services.verificar_recorrencia_datas")
    def test_200_repassa_ticks_e_serializa_retorno(
        self,
        mock_service: MagicMock,
        mock_atribuicoes: MagicMock,
    ) -> None:
        mock_service.return_value = [
            {"data": "2026-07-27T00:00:00", "pode_persistir": True}
        ]
        mock_atribuicoes.return_value = [
            {
                "codigo_turma": 9100002,
                "disciplina_id": 89,
                "data_inicio_atribuicao": "2026-07-01T00:00:00",
                "data_fim_atribuicao": "2026-07-31T00:00:00",
            }
        ]

        resp = _cliente_autenticado().get(
            self._URL,
            [
                ("datasTicks", "639207072000000000"),
                ("datasTicks", "639207936000000000"),
            ],
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(
            resp.json(),
            [{"data": "2026-07-27T00:00:00", "podePersistir": True}],
        )
        mock_service.assert_called_once_with(
            "000001",
            "9100002",
            "89",
            ["639207072000000000", "639207936000000000"],
            [
                {
                    "codigo_turma": "9100002",
                    "ano_letivo": None,
                    "nome_turma": None,
                    "data_inicio_atribuicao": "2026-07-01T00:00:00",
                    "data_fim_atribuicao": "2026-07-31T00:00:00",
                    "data_fim_turma": None,
                    "ano_atribuicao": None,
                    "codigo_rf": None,
                    "disciplina_id": "89",
                    "disciplina_nome": None,
                    "disciplinas_agrupadas_ids": [],
                    "nome_professor": None,
                }
            ],
        )

    @patch("apps.professores.views.services.verificar_recorrencia_datas")
    def test_400_quando_datas_ticks_ausentes(
        self, mock_service: MagicMock
    ) -> None:
        resp = _cliente_autenticado().get(self._URL)

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(), "É necessário informar as datas em ticks!"
        )
        mock_service.assert_not_called()


class ProfessorVerificarRecorrenciaDatasIsoViewTest(SimpleTestCase):
    """Valida a verificação das datas recorrentes, em ISO 8601."""

    _URL = (
        "/api/professores/000001/turmas/9100002/disciplinas/89"
        "/atribuicao/recorrencia/verificar/datas-iso"
    )

    @patch(
        "apps.professores.views.services."
        "get_atribuicoes_professor_turma_disciplina"
    )
    @patch("apps.professores.views.services.verificar_recorrencia_datas_iso")
    def test_200_repassa_datas_e_serializa_retorno(
        self,
        mock_service: MagicMock,
        mock_atribuicoes: MagicMock,
    ) -> None:
        mock_service.return_value = [
            {"data": "2026-07-27T00:00:00", "pode_persistir": True}
        ]
        mock_atribuicoes.return_value = [
            {
                "codigo_turma": 9100002,
                "disciplina_id": 89,
                "data_inicio_atribuicao": "2026-07-01T00:00:00",
                "data_fim_atribuicao": "2026-07-31T00:00:00",
            }
        ]

        resp = _cliente_autenticado().get(
            self._URL,
            [
                ("datas", "2026-07-27"),
                ("datas", "2026-08-01"),
            ],
        )

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(
            resp.json(),
            [{"data": "2026-07-27T00:00:00", "podePersistir": True}],
        )
        mock_atribuicoes.assert_called_once_with("000001", "89", 2026)
        mock_service.assert_called_once_with(
            "000001",
            "9100002",
            "89",
            ["2026-07-27", "2026-08-01"],
            [
                {
                    "codigo_turma": "9100002",
                    "ano_letivo": None,
                    "nome_turma": None,
                    "data_inicio_atribuicao": "2026-07-01T00:00:00",
                    "data_fim_atribuicao": "2026-07-31T00:00:00",
                    "data_fim_turma": None,
                    "ano_atribuicao": None,
                    "codigo_rf": None,
                    "disciplina_id": "89",
                    "disciplina_nome": None,
                    "disciplinas_agrupadas_ids": [],
                    "nome_professor": None,
                }
            ],
        )

    @patch("apps.professores.views.services.verificar_recorrencia_datas_iso")
    def test_400_quando_datas_ausentes(self, mock_service: MagicMock) -> None:
        resp = _cliente_autenticado().get(self._URL)

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(resp.json(), "É necessário informar as datas!")
        mock_service.assert_not_called()

    @patch("apps.professores.views.services.verificar_recorrencia_datas_iso")
    def test_400_quando_alguma_data_invalida(
        self, mock_service: MagicMock
    ) -> None:
        resp = _cliente_autenticado().get(
            self._URL,
            [("datas", "2026-07-27"), ("datas", "27/07/2026")],
        )

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        mock_service.assert_not_called()


class BooleanConverterTest(SimpleTestCase):
    """Valida a conversão booleana usada nas rotas de professores."""

    def test_converte_de_e_para_url(self) -> None:
        """Converte literais da rota e gera valores em minúsculas."""
        converter = _BooleanConverter()

        self.assertTrue(converter.to_python("True"))
        self.assertFalse(converter.to_python("false"))
        self.assertEqual(converter.to_url(True), "true")
        self.assertEqual(converter.to_url(False), "false")


class ProfessorVerificarRecorrenciaDatasInvalidasViewTest(SimpleTestCase):
    """Valida ticks inválidos na verificação de recorrência."""

    _URL = (
        "/api/professores/000001/turmas/9100002/disciplinas/89"
        "/atribuicao/recorrencia/verificar/datas"
    )

    @patch("apps.professores.views.services.verificar_recorrencia_datas")
    def test_400_quando_uma_data_tick_e_invalida(
        self, mock_service: MagicMock
    ) -> None:
        resp = _cliente_autenticado().get(
            self._URL,
            [
                ("datasTicks", "639207072000000000"),
                ("datasTicks", "abc"),
            ],
        )

        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            resp.json(), "É necessário informar as datas em ticks!"
        )
        mock_service.assert_not_called()
