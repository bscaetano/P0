
from flask import Flask, render_template, request

from app.tradutor import (
    traduzir,
    ErroTimeout,
    ErroConexao,
    ErroResposta,
    ErroTraducao
)

app = Flask(__name__)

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
            try:
                translation = traduzir(
                    original_text,
                    target_language
                )

            except ErroTimeout as exc:
                error = str(exc)

            except ErroConexao as exc:
                error = str(exc)

            except ErroResposta as exc:
                error = str(exc)

            except ErroTraducao as exc:
                error = str(exc)

            except Exception as exc:
                app.logger.error(
                    "Erro inesperado durante a tradução (tipo: %s).",
                    type(exc).__name__
                )
                error = "Ocorreu um erro inesperado durante a tradução."

    return render_template(
        "index.html",
        translation=translation,
        error=error,
        original_text=original_text,
        target_language=target_language
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
