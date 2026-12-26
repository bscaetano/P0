import os
import unittest
from unittest.mock import patch

import requests

from app.tradutor import (
    carregar_configuracao,
    traduzir,
    ErroConfiguracao,
    ErroTraducao,
    ErroResposta,
    ConfiguracaoTradutor
)


class ConfiguracaoTradutorTestCase(unittest.TestCase):

    def tearDown(self):
        for variavel in (
            "OLLAMA_URL",
            "MODEL",
            "OLLAMA_TIMEOUT",
            "OLLAMA_VERIFY_SSL",
            "OLLAMA_TEMPERATURE",
            "OLLAMA_TOP_P",
            "OLLAMA_TOP_K",
            "OLLAMA_NUM_PREDICT"
        ):
            os.environ.pop(variavel, None)

    def test_configuracao_padrao(self):
        configuracao = carregar_configuracao()

        self.assertEqual(configuracao.timeout, 180)
        self.assertFalse(configuracao.verify_ssl)
        self.assertEqual(configuracao.temperature, 0.7)
        self.assertEqual(configuracao.top_p, 0.9)
        self.assertEqual(configuracao.top_k, 40)
        self.assertEqual(configuracao.num_predict, 512)

    def test_configuracao_personalizada(self):
        os.environ["OLLAMA_TEMPERATURE"] = "0.5"
        os.environ["OLLAMA_TOP_P"] = "0.8"
        os.environ["OLLAMA_TOP_K"] = "30"
        os.environ["OLLAMA_NUM_PREDICT"] = "256"

        configuracao = carregar_configuracao()

        self.assertEqual(configuracao.temperature, 0.5)
        self.assertEqual(configuracao.top_p, 0.8)
        self.assertEqual(configuracao.top_k, 30)
        self.assertEqual(configuracao.num_predict, 256)

    def test_temperature_invalida(self):
        os.environ["OLLAMA_TEMPERATURE"] = "3"

        with self.assertRaises(ErroConfiguracao):
            carregar_configuracao()

    def test_top_p_invalido(self):
        os.environ["OLLAMA_TOP_P"] = "1.5"

        with self.assertRaises(ErroConfiguracao):
            carregar_configuracao()

    def test_top_k_invalido(self):
        os.environ["OLLAMA_TOP_K"] = "0"

        with self.assertRaises(ErroConfiguracao):
            carregar_configuracao()

    def test_num_predict_invalido(self):
        os.environ["OLLAMA_NUM_PREDICT"] = "abc"

        with self.assertRaises(ErroConfiguracao):
            carregar_configuracao()


class TraducaoTestCase(unittest.TestCase):

    def setUp(self):
        self.configuracao = ConfiguracaoTradutor(
            ollama_url="http://localhost:11434/api/chat",
            model="modelo-teste",
            timeout=30,
            verify_ssl=False,
            temperature=0.7,
            top_p=0.9,
            top_k=40,
            num_predict=512
        )

    @patch("app.tradutor.requests.post")
    def test_requisicao_com_parametros(self, mock_post):
        mock_post.return_value.json.return_value = {
            "message": {
                "content": "Bom dia"
            }
        }
        mock_post.return_value.raise_for_status.return_value = None

        resultado = traduzir(
            "Good morning",
            "Português",
            self.configuracao
        )

        self.assertEqual(resultado, "Bom dia")

        argumentos = mock_post.call_args.kwargs
        payload = argumentos["json"]

        self.assertEqual(payload["model"], "modelo-teste")
        self.assertEqual(payload["options"]["temperature"], 0.7)
        self.assertEqual(payload["options"]["top_p"], 0.9)
        self.assertEqual(payload["options"]["top_k"], 40)
        self.assertEqual(payload["options"]["num_predict"], 512)

    def test_texto_vazio(self):
        with self.assertRaises(ErroTraducao):
            traduzir("", "Português", self.configuracao)

    def test_idioma_vazio(self):
        with self.assertRaises(ErroTraducao):
            traduzir("Hello", "", self.configuracao)

    @patch("app.tradutor.requests.post")
    def test_resposta_invalida(self, mock_post):
        mock_post.return_value.json.return_value = {}

        with self.assertRaises(ErroResposta):
            traduzir(
                "Hello",
                "Português",
                self.configuracao
            )

    @patch("app.tradutor.requests.post")
    def test_falha_de_conexao(self, mock_post):
        mock_post.side_effect = requests.exceptions.ConnectionError

        with self.assertRaises(ErroTraducao):
            traduzir(
                "Hello",
                "Português",
                self.configuracao
            )


if __name__ == "__main__":
    unittest.main()