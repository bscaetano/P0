import unittest
from unittest.mock import patch, Mock

import requests
import cli


class TradutorCLITestCase(unittest.TestCase):

    @patch("builtins.input", side_effect=["Good morning", "Português"])
    @patch("builtins.print")
    @patch("cli.traduzir", return_value="Bom dia")
    def test_traducao_com_sucesso(
        self, mock_traduzir, mock_print, mock_input
    ):
        with patch.object(cli, "OLLAMA_URL", "https://teste"):
            with patch.object(cli, "MODEL", "modelo-teste"):
                cli.main()

        mock_traduzir.assert_called_once_with(
            "Good morning", "Português"
        )
        mock_print.assert_any_call("Bom dia")

    @patch("builtins.input", side_effect=["", "Português"])
    @patch("builtins.print")
    def test_texto_vazio(self, mock_print, mock_input):
         with patch.object(cli, "OLLAMA_URL", "https://teste"):
            with patch.object(cli, "MODEL", "modelo-teste"):
                cli.main()

            mock_print.assert_any_call(
                "\nErro: digite um texto para traduzir."
            )

    @patch("builtins.input", side_effect=["Good morning", ""])
    @patch("builtins.print")
    def test_idioma_vazio(self, mock_print, mock_input):
        with patch.object(cli, "OLLAMA_URL", "https://teste"):
            with patch.object(cli, "MODEL", "modelo-teste"):
                cli.main()

            mock_print.assert_any_call(
                "\nErro: informe o idioma de destino."
            )

    @patch("builtins.input", side_effect=["Good morning", "Português"])
    @patch("builtins.print")
    @patch("cli.traduzir", side_effect=requests.exceptions.Timeout)
    def test_timeout(self, mock_traduzir, mock_print, mock_input):
        with patch.object(cli, "OLLAMA_URL", "https://teste"):
            with patch.object(cli, "MODEL", "modelo-teste"):
                cli.main()

        mock_print.assert_any_call(
            "Erro: o servidor de IA demorou demais para responder."
        )

    @patch("builtins.input", side_effect=["Good morning", "Português"])
    @patch("builtins.print")
    @patch("cli.traduzir", return_value="")
    def test_traducao_vazia(self, mock_traduzir, mock_print, mock_input):
        with patch.object(cli, "OLLAMA_URL", "https://teste"):
            with patch.object(cli, "MODEL", "modelo-teste"):
                cli.main()

        mock_print.assert_any_call(
            "Erro: o serviço de IA retornou uma tradução vazia."
        )


if __name__ == "__main__":
    unittest.main()