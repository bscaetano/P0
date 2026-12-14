import unittest
from unittest.mock import patch

import cli

from app.tradutor import ErroTimeout, ErroResposta


class TradutorCLITestCase(unittest.TestCase):

    @patch("builtins.input", side_effect=["Good morning", "Português"])
    @patch("builtins.print")
    @patch("cli.carregar_configuracao")
    @patch("cli.traduzir", return_value="Bom dia")
    def test_traducao_com_sucesso(
        self, mock_traduzir, mock_config, mock_print, mock_input
    ):
        cli.main()

        mock_traduzir.assert_called_once_with(
            "Good morning", "Português"
        )
        mock_print.assert_any_call("Bom dia")

    @patch("builtins.input", side_effect=["", "Português"])
    @patch("builtins.print")
    @patch("cli.carregar_configuracao")
    def test_texto_vazio(self, mock_config, mock_print, mock_input):
        cli.main()

        mock_print.assert_any_call(
            "\nErro: digite um texto para traduzir."
        )

    @patch("builtins.input", side_effect=["Good morning", ""])
    @patch("builtins.print")
    @patch("cli.carregar_configuracao")
    def test_idioma_vazio(self, mock_config, mock_print, mock_input):
        cli.main()

        mock_print.assert_any_call(
            "\nErro: informe o idioma de destino."
        )

    @patch("builtins.input", side_effect=["Good morning", "Português"])
    @patch("builtins.print")
    @patch("cli.carregar_configuracao")
    @patch(
        "cli.traduzir",
        side_effect=ErroTimeout(
            "O servidor de IA demorou demais para responder."
        )
    )
    def test_timeout(
        self, mock_traduzir, mock_config, mock_print, mock_input
    ):
        cli.main()

        mock_print.assert_any_call(
            "Erro: O servidor de IA demorou demais para responder."
        )

    @patch("builtins.input", side_effect=["Good morning", "Português"])
    @patch("builtins.print")
    @patch("cli.carregar_configuracao")
    @patch(
        "cli.traduzir",
        side_effect=ErroResposta(
            "O servidor retornou uma resposta inesperada."
        )
    )
    def test_traducao_vazia(
        self, mock_traduzir, mock_config, mock_print, mock_input
    ):
        cli.main()

        mock_print.assert_any_call(
            "Erro: O servidor retornou uma resposta inesperada."
        )


if __name__ == "__main__":
    unittest.main()