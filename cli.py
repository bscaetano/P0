from app.tradutor import (
    traduzir,
    carregar_configuracao,
    ErroConfiguracao,
    ErroTimeout,
    ErroConexao,
    ErroResposta,
    ErroTraducao
)


def main():
    print("\n=== TRADUTOR COM IA ===\n")

    try:
        carregar_configuracao()

    except ErroConfiguracao as exc:
        print(f"Erro de configuração: {exc}")
        return

    texto = input("Digite o texto para traduzir: ").strip()

    if not texto:
        print("\nErro: digite um texto para traduzir.")
        return

    idioma = input("Digite o idioma de destino: ").strip()

    if not idioma:
        print("\nErro: informe o idioma de destino.")
        return

    print("\nTraduzindo...\n")

    try:
        traducao = traduzir(texto, idioma)

        print("Resultado:")
        print(traducao)

    except ErroTimeout as exc:
        print(f"Erro: {exc}")

    except ErroConexao as exc:
        print(f"Erro: {exc}")

    except ErroResposta as exc:
        print(f"Erro: {exc}")

    except ErroTraducao as exc:
        print(f"Erro: {exc}")


if __name__ == "__main__":
    main()