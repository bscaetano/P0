
import os
import requests
import urllib3

from flask import Flask, render_template, request

app = Flask(__name__)

# Configurações do servidor de IA da SOFTEX
OLLAMA_URL = os.getenv(
    "OLLAMA_URL",
    "https://llm-internal.softex:9001/api/chat"
)

MODEL = os.getenv("MODEL", "qwen3.5:9b-q4_K_M")

# O certificado interno da plataforma é autogerado.
# Por isso, precisamos desabilitar sua verificação.
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


@app.route("/", methods=["GET", "POST"])
def index():
    translation = ""
    error = ""
    original_text = ""
    target_language = "Inglês"

    if request.method == "POST":
        original_text = request.form.get("text", "").strip()
        target_language = request.form.get("language", "Inglês")

        if not original_text:
            error = "Digite um texto para traduzir."
        else:
            payload = {
                "model": MODEL,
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
                            f"Traduza para {target_language}:\n\n"
                            f"{original_text}"
                        )
                    }
                ]
            }

            try:
                response = requests.post(
                    OLLAMA_URL,
                    json=payload,
                    verify=False,
                    timeout=180
                )

                response.raise_for_status()

                result = response.json()
                translation = result["message"]["content"]

            except requests.exceptions.Timeout:
                error = "O servidor de IA demorou demais para responder."

            except requests.exceptions.RequestException as exc:
                error = f"Erro na comunicação com o servidor de IA: {exc}"

            except (KeyError, ValueError):
                error = "O servidor retornou uma resposta inesperada."

    return render_template(
        "index.html",
        translation=translation,
        error=error,
        original_text=original_text,
        target_language=target_language
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
