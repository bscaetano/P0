
import os
import requests
import urllib3

OLLAMA_URL = os.getenv("OLLAMA_URL")
MODEL = os.getenv("MODEL")

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def traduzir(texto, idioma):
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
                "content": f"Traduza para {idioma}:\n\n{texto}"
            }
        ]
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        verify=False,
        timeout=180
    )

    response.raise_for_status()

    resultado = response.json()

    traducao = resultado.get("message", {}).get("content")

    if not isinstance(traducao, str):
        raise ValueError("Resposta inválida do servidor.")

    return traducao



def main():
    print("\n=== TRADUTOR COM IA ===\n")

    if not OLLAMA_URL or not MODEL:
        print("Erro: configuração do serviço de IA não encontrada.")
        print("Verifique as variáveis OLLAMA_URL e MODEL.")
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

        if not traducao or not traducao.strip():
            print("Erro: o serviço de IA retornou uma tradução vazia.")
            return

        print("Resultado:")
        print(traducao)

    except requests.exceptions.Timeout:
        print("Erro: o servidor de IA demorou demais para responder.")

    except requests.exceptions.ConnectionError:
        print("Erro: não foi possível conectar ao servidor de IA.")

    except requests.exceptions.HTTPError:
        print("Erro: o servidor de IA recusou a solicitação.")

    except (KeyError, ValueError):
        print("Erro: o servidor retornou uma resposta inesperada.")

    except requests.exceptions.RequestException:
        print("Erro: ocorreu um problema na comunicação com o servidor de IA.")



if __name__ == "__main__":
    main()
