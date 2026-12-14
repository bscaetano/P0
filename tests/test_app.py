import unittest
from unittest.mock import patch

from app.app import app


class TradutorTestCase(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_pagina_inicial(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Tradutor com IA", response.data)

    def test_texto_vazio(self):
        response = self.client.post(
            "/",
            data={
                "text": "",
                "language": "Português"
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(
            "Digite um texto para traduzir.".encode(),
            response.data
        )

    @patch("app.tradutor.requests.post")
    def test_traducao_com_sucesso(self, mock_post):
        mock_post.return_value.json.return_value = {
            "message": {
                "content": "Bom dia! Como você está hoje?"
            }
        }
        mock_post.return_value.raise_for_status.return_value = None

        response = self.client.post(
            "/",
            data={
                "text": "Good morning! How are you today?",
                "language": "Português"
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(
            "Bom dia! Como você está hoje?".encode(),
            response.data
        )

    @patch("app.tradutor.requests.post")
    def test_timeout_da_llm(self, mock_post):
        import requests

        mock_post.side_effect = requests.exceptions.Timeout

        response = self.client.post(
            "/",
            data={
                "text": "Hello",
                "language": "Português"
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(
            "O servidor de IA demorou demais para responder.".encode(),
            response.data
        )


if __name__ == "__main__":
    unittest.main()