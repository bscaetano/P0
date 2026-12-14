import os
import logging
import requests
from dataclasses import dataclass
from urllib.parse import urlparse


class ErroConfiguracao(Exception):
    """Erro nas configurações do serviço de IA."""


@dataclass
class ConfiguracaoTradutor:
    ollama_url: str
    model: str
    timeout: int
    verify_ssl: bool


def carregar_configuracao():
    """Carrega e valida as configurações do serviço de IA."""

    ollama_url = os.getenv(
        "OLLAMA_URL",
        "https://llm-internal.softex:9001/api/chat"
    ).strip()

    model = os.getenv(
        "MODEL",
        "qwen3.5:9b-q4_K_M"
    ).strip()

    timeout_texto = os.getenv("OLLAMA_TIMEOUT", "180").strip()
    verify_ssl_texto = os.getenv("OLLAMA_VERIFY_SSL", "false").strip().lower()

    parsed_url = urlparse(ollama_url)

    if (
        parsed_url.scheme not in ("http", "https")
        or not parsed_url.hostname
        or parsed_url.username
        or parsed_url.password
    ):
        raise ErroConfiguracao("A URL do serviço de IA é inválida.")

    if not model:
        raise ErroConfiguracao("O modelo de IA não foi informado.")

    try:
        timeout = int(timeout_texto)
        if timeout <= 0:
            raise ValueError
    except ValueError:
        raise ErroConfiguracao(
            "O tempo limite deve ser um número inteiro positivo."
        )

    if verify_ssl_texto not in ("true", "false"):
        raise ErroConfiguracao(
            "OLLAMA_VERIFY_SSL deve ser true ou false."
        )

    return ConfiguracaoTradutor(
        ollama_url=ollama_url,
        model=model,
        timeout=timeout,
        verify_ssl=(verify_ssl_texto == "true")
    )


logger = logging.getLogger(__name__)


class ErroTraducao(Exception):
    """Erro durante o processo de tradução."""


class ErroTimeout(ErroTraducao):
    pass


class ErroConexao(ErroTraducao):
    pass


class ErroResposta(ErroTraducao):
    pass


def traduzir(texto, idioma, configuracao=None):
    """Envia o texto ao Ollama e retorna a tradução."""

    if not isinstance(texto, str) or not texto.strip():
        raise ErroTraducao("O texto para tradução não foi informado.")

    if not isinstance(idioma, str) or not idioma.strip():
        raise ErroTraducao("O idioma de destino não foi informado.")

    if configuracao is None:
        configuracao = carregar_configuracao()

    payload = {
        "model": configuracao.model,
        "stream": False,
        "messages": [
            {
                "role": "system",
                "content": (
                    "Você é um tradutor profissional. "
                    "Traduza o texto para o idioma solicitado. "
                    "Preserve o sentido e a formatação original. "
                    "Retorne somente a tradução."
                )
            },
            {
                "role": "user",
                "content": (
                    f"Traduza para {idioma}:\n\n{texto}"
                )
            }
        ]
    }

    try:
        response = requests.post(
            configuracao.ollama_url,
            json=payload,
            verify=configuracao.verify_ssl,
            timeout=configuracao.timeout
        )

        response.raise_for_status()

    except requests.exceptions.Timeout as exc:
        logger.error("Tempo limite excedido na comunicação com o Ollama.")
        raise ErroTimeout(
            "O servidor de IA demorou demais para responder."
        ) from exc

    except requests.exceptions.ConnectionError as exc:
        logger.error("Falha de conexão com o Ollama.")
        raise ErroConexao(
            "Não foi possível conectar ao servidor de IA."
        ) from exc

    except requests.exceptions.RequestException as exc:
        logger.error("Erro na comunicação HTTP com o Ollama.")
        raise ErroTraducao(
            "Ocorreu um problema na comunicação com o servidor de IA."
        ) from exc

    try:
        resultado = response.json()
        traducao = resultado["message"]["content"]

        if not isinstance(traducao, str) or not traducao.strip():
            raise ValueError

    except (ValueError, KeyError, TypeError) as exc:
        logger.error("O Ollama retornou uma resposta inválida ou vazia.")
        raise ErroResposta(
            "O servidor retornou uma resposta inesperada."
        ) from exc

    logger.info("Tradução concluída com sucesso.")
    return traducao.strip()