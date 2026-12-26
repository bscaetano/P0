# Tradutor com IA — P0

Aplicação web de tradução de textos utilizando um Large Language Model (LLM), desenvolvida em Python com Flask e integrada ao Ollama.

## 1. Problema escolhido

A tradução de textos entre diferentes idiomas é uma necessidade comum em atividades acadêmicas, profissionais e cotidianas. O projeto propõe uma aplicação simples e acessível para realizar traduções utilizando inteligência artificial.

## 2. Público-alvo

Pessoas que precisam traduzir pequenos textos entre diferentes idiomas, especialmente estudantes e usuários que buscam uma ferramenta simples de tradução.

## 3. Justificativa para utilização de um LLM

Um Large Language Model permite interpretar o contexto das frases e produzir traduções considerando o significado do texto, em vez de realizar apenas substituições isoladas de palavras.

O projeto utiliza o modelo `qwen3.5:9b-q4_K_M`, disponibilizado por meio do Ollama na infraestrutura da SOFTEX.

## 4. Funcionamento da solução

A aplicação apresenta uma interface web na qual o usuário:

1. Digita o texto que deseja traduzir.
2. Seleciona o idioma de destino.
3. Aciona o botão de tradução.
4. Recebe o resultado apresentado na página.

O Flask recebe os dados do formulário e encaminha uma solicitação à API de chat do Ollama. A resposta do modelo é apresentada na interface.

### Tecnologias utilizadas

- Python
- Flask
- HTML e CSS
- Requests
- Ollama
- Modelo Qwen 3.5
- Docker
- Gunicorn

## 5. Limites do projeto

A aplicação foi desenvolvida com foco em tradução de textos e possui algumas limitações:

- Depende da disponibilidade do servidor de IA.
- A qualidade da tradução depende do modelo utilizado.
- Não possui histórico de traduções.
- Não possui autenticação de usuários.
- Não oferece tradução de arquivos ou imagens.
- O tempo de resposta depende do processamento do modelo.

## 6. Estrutura do projeto

```text
tradutor-ia-git/
├── app/
│   ├── __init__.py
│   ├── app.py
│   ├── tradutor.py
│   └── templates/
│       └── index.html
├── tests/
│   ├── test_app.py
│   ├── test_cli.py
│   └── test_tradutor.py
├── .dockerignore
├── .env.example
├── .gitignore
├── Dockerfile
├── cli.py
├── requirements.txt
├── README.md
└── RELATORIO_EXECUCAO.md
```

## 7. Instalação

### Requisitos

- Python 3.14.x (versão utilizada nos testes: 3.14.4).
- pip.
- Acesso a um servidor Ollama compatível com a API de chat.

### Clone o repositório

```bash
git clone https://github.com/bscaetano/P0.git
cd P0
```

### Crie e ative um ambiente virtual

```bash
python -m venv .venv
source .venv/bin/activate
```

No Windows, a ativação pode ser feita com:

```powershell
.venv\Scripts\activate
```

### Instale as dependências

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

As dependências possuem versões fixadas no arquivo `requirements.txt` para favorecer a reprodução do ambiente utilizado no desenvolvimento e nos testes.

## 8. Configuração do acesso ao LLM

A aplicação utiliza variáveis de ambiente para configurar o acesso ao servidor Ollama e os parâmetros de geração do modelo. Essas configurações podem ser alteradas sem modificar o código principal.

| Variável | Valor padrão | Descrição |
|---|---|---|
| `OLLAMA_URL` | `https://llm-internal.softex:9001/api/chat` | Endereço da API de chat. |
| `MODEL` | `qwen3.5:9b-q4_K_M` | Modelo de linguagem utilizado. |
| `OLLAMA_TIMEOUT` | `180` | Tempo limite da requisição, em segundos. |
| `OLLAMA_VERIFY_SSL` | `false` | Define se o certificado SSL será validado. |
| `OLLAMA_TEMPERATURE` | `0.7` | Controla a aleatoriedade das respostas. Aceita valores de 0 a 2. |
| `OLLAMA_TOP_P` | `0.9` | Controla a seleção de tokens. Aceita valores maiores que 0 e até 1. |
| `OLLAMA_TOP_K` | `40` | Limita a seleção aos tokens mais prováveis. Deve ser um inteiro positivo. |
| `OLLAMA_NUM_PREDICT` | `512` | Limita a quantidade de tokens gerados. Deve ser um inteiro positivo. |

### Configuração das variáveis

O arquivo `.env.example` contém um exemplo das configurações disponíveis. Ele serve como referência e não é carregado automaticamente pela aplicação.

As variáveis devem ser configuradas no ambiente antes da execução. No Linux, por exemplo:

```bash
export OLLAMA_TEMPERATURE=0.7
export OLLAMA_TOP_P=0.9
export OLLAMA_TOP_K=40
export OLLAMA_NUM_PREDICT=512
```
No Windows PowerShell, utilize `$env:NOME_DA_VARIAVEL="valor"` para configurar cada variável.

**Atenção:** `OLLAMA_VERIFY_SSL=false` desativa a validação do certificado SSL. Essa configuração é utilizada no ambiente interno da SOFTEX, que possui certificado próprio, e não deve ser adotada indiscriminadamente em ambientes públicos.

## 9. Execução

Com o ambiente virtual ativado, as dependências instaladas e as variáveis de ambiente configuradas, execute:

```bash
python -m app.app
```

A aplicação ficará disponível em:

```text
http://localhost:8080
```

### Execução pelo terminal (CLI)

A aplicação também pode ser utilizada diretamente pelo terminal, por meio do arquivo `cli.py`.

Antes de executar, configure as variáveis de ambiente necessárias:

```bash
export OLLAMA_URL="https://llm-internal.softex:9001/api/chat"
export MODEL="qwen3.5:9b-q4_K_M"
export OLLAMA_TIMEOUT="180"
export OLLAMA_VERIFY_SSL="false"
```

Execute o programa:

```bash
python cli.py
```

O terminal solicitará o texto que deverá ser traduzido e o idioma de destino. Em seguida, exibirá o resultado da tradução.

**Observação:** o endpoint interno da SOFTEX só é acessível a partir da infraestrutura da plataforma. Portanto, a execução local da CLI não consegue realizar traduções reais por esse serviço. Os testes automatizados da CLI utilizam respostas simuladas (*mocks*).

### Execução com Docker

Construa a imagem:

```bash
docker build -t tradutor-ia:p0-avancado .
```

Para utilizar configurações personalizadas, crie um arquivo `.env` com as variáveis desejadas, utilizando `.env.example` como referência.

Execute o container:

```bash
docker run -d --name tradutor-ia -p 8080:8080 --env-file .env tradutor-ia:p0-avancado
```

Se preferir utilizar os valores padrão, execute sem a opção `--env-file`:

```bash
docker run -d --name tradutor-ia -p 8080:8080 tradutor-ia:p0-avancado
```

Acesse:

```text
http://localhost:8080
```

Para consultar os registros de execução do container:

```bash
docker logs tradutor-ia
```

Para interromper o container:

```bash
docker stop tradutor-ia
```

**Observação:** a execução pelo Docker disponibiliza a aplicação web, mas não elimina a necessidade de acesso à infraestrutura interna da SOFTEX para realizar traduções reais.

## 10. Exemplo de entrada e saída

**Entrada:**

```text
Good morning! How are you today?
```

**Idioma de destino:** Português

**Exemplo de saída esperada:**

```text
Bom dia! Como você está hoje?
```

## 11. Testes realizados

Foram implementados 20 testes automatizados utilizando `unittest`, o cliente de testes do Flask e simulações (*mocks*), sem necessidade de chamadas reais à LLM.

### Testes da aplicação web e CLI

| Teste | Objetivo | Resultado |
|---|---|---|
| Página inicial | Verificar o carregamento da interface web | Sucesso |
| Texto vazio (web) | Verificar a validação de entrada | Sucesso |
| Tradução com sucesso (web) | Simular uma resposta positiva da API | Sucesso |
| Timeout da LLM (web) | Verificar o tratamento de demora na resposta | Sucesso |
| Tradução com sucesso (CLI) | Verificar a tradução pelo terminal | Sucesso |
| Texto vazio (CLI) | Verificar a validação do texto | Sucesso |
| Idioma vazio (CLI) | Verificar a validação do idioma | Sucesso |
| Timeout (CLI) | Verificar o tratamento de timeout | Sucesso |
| Tradução vazia (CLI) | Verificar o tratamento de resposta vazia | Sucesso |

### Testes de configuração e lógica do tradutor

| Teste | Objetivo | Resultado |
|---|---|---|
| Configuração padrão | Verificar os valores padrão dos parâmetros | Sucesso |
| Configuração personalizada | Verificar a leitura de parâmetros configurados | Sucesso |
| Temperature inválida | Verificar a rejeição de valores fora do intervalo | Sucesso |
| Top P inválido | Verificar a validação do parâmetro | Sucesso |
| Top K inválido | Verificar a validação de inteiro positivo | Sucesso |
| Num Predict inválido | Verificar a validação de inteiro positivo | Sucesso |
| Requisição com parâmetros | Verificar o envio das opções de geração à API | Sucesso |
| Texto vazio | Verificar a validação do texto de entrada | Sucesso |
| Idioma vazio | Verificar a validação do idioma de destino | Sucesso |
| Resposta inválida | Verificar o tratamento de resposta inesperada | Sucesso |
| Falha de conexão | Simular e verificar o tratamento de erro de comunicação | Sucesso |

**Resultado da execução:** 20 testes aprovados (`Ran 20 tests ... OK`).

Os testes utilizam respostas simuladas (*mocks*) quando necessário, permitindo validar a lógica local sem depender de chamadas reais à LLM.

A integração com o modelo Qwen 3.5 está implementada, mas a execução de traduções reais depende do acesso à infraestrutura interna da SOFTEX.

### Como executar os testes automatizados

Com o ambiente virtual ativado e as dependências instaladas, execute:

```bash
python -m unittest discover -s tests -v
```

O comando executa os testes da aplicação web, da interface de terminal e da lógica de configuração e comunicação com o serviço de IA.

## 12. Limitações conhecidas

- A aplicação depende da infraestrutura e da disponibilidade do serviço de IA.
- O acesso ao endpoint interno da SOFTEX não funciona fora da rede da plataforma.
- O certificado SSL autogerado exige configuração específica para a comunicação interna.
- A execução local permite validar a aplicação, mas não garante acesso ao serviço interno de IA.

## 13. Vídeo de demonstração

[Link do vídeo](https://youtu.be/R-SDcpm7lUw?si=uTpDcbxl8Kc9hZaK)

## 14. Repositório

[GitHub — P0](https://github.com/bscaetano/P0)
