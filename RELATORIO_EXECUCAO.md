# Relatório de Execução — Projeto P0

## 1. Identificação

**Projeto:** Tradutor com IA  
**Repositório:** https://github.com/bscaetano/P0  
**Tecnologias:** Python, Flask, Ollama e Docker  
**Modelo utilizado:** qwen3.5:9b-q4_K_M

## 2. Evolução por nível

### Básico

Foi desenvolvida uma aplicação web utilizando Python e Flask, com formulário para entrada de texto, seleção do idioma de destino e apresentação da tradução.

A interface foi construída com HTML e CSS.

### Intermediário

Foi realizada a integração da aplicação com a API de chat do Ollama, utilizando o modelo Qwen 3.5.

Foram implementados o envio das mensagens, o recebimento da resposta e o tratamento de erros de comunicação e tempo de espera.

### Avançado

Foi realizada a conteinerização da aplicação utilizando Docker e Gunicorn, seguida da publicação na infraestrutura da plataforma SOFTEX.

A aplicação foi disponibilizada por uma porta pública e teve sua integração com a LLM interna validada por meio de uma tradução real.

**Observação:** esta descrição registra as etapas efetivamente realizadas. Funcionalidades adicionais eventualmente exigidas para cada nível deverão ser avaliadas separadamente.

## 3. Decisões principais

| Decisão | Alternativa considerada | Justificativa |
|---|---|---|
| Utilizar Flask | Outros frameworks web Python | Simplicidade e rapidez no desenvolvimento |
| Utilizar Ollama com Qwen 3.5 | Serviço externo de tradução | Aproveitamento da infraestrutura de IA disponibilizada pela SOFTEX |
| Utilizar Docker | Publicação direta do código Python | Garantir portabilidade e padronização do ambiente |
| Utilizar Gunicorn | Servidor de desenvolvimento do Flask | Disponibilizar um servidor WSGI adequado à execução em container |

## 4. Testes e resultados

Foram implementados e executados 20 testes automatizados com `unittest`, utilizando o cliente de testes do Flask e simulações (*mocks*) para validar a aplicação web, a interface CLI e a lógica do tradutor.

### Cobertura dos testes

Os testes verificam:

- Carregamento da página inicial.
- Validação de texto e idioma vazios.
- Tradução simulada pela aplicação web e pela CLI.
- Tratamento de timeout e falhas de conexão.
- Validação de respostas inválidas ou vazias.
- Carregamento de configurações padrão e personalizadas.
- Validação dos parâmetros `temperature`, `top_p`, `top_k` e `num_predict`.
- Preparação da requisição com os parâmetros de geração configurados.

### Resultado dos testes automatizados

**20 testes executados e 20 aprovados.**

Comando utilizado:

```bash
python -m unittest discover -s tests -v
```

### Validação em ambiente limpo

Foi criado um novo ambiente virtual utilizando Python 3.14.4, independente do ambiente de desenvolvimento original.

As dependências foram instaladas a partir do arquivo `requirements.txt`, com versões fixadas.

A execução dos testes nesse ambiente também apresentou o resultado de 20 testes aprovados, sem necessidade de chamadas reais à LLM.

### Validação da integração

A integração com o modelo Qwen 3.5 foi validada anteriormente na infraestrutura SOFTEX por meio de uma tradução real.

No ambiente local, os testes de comunicação utilizam respostas simuladas, pois o endpoint interno da plataforma não está acessível fora de sua infraestrutura.

## 5. Falhas e limitações

### Acesso à LLM no ambiente local

**O que aconteceu:** durante os testes locais, o endpoint interno da LLM da SOFTEX não estava acessível.

**Como foi identificado:** a aplicação conseguia iniciar e apresentar sua interface, mas a comunicação com o serviço interno dependia da infraestrutura da plataforma.

**Como foi tratado:** a aplicação foi publicada na infraestrutura SOFTEX, onde o endpoint interno está disponível.

**Por que permanece:** o endereço `llm-internal.softex` é destinado à comunicação interna da plataforma e não pode ser acessado diretamente pelo ambiente local.

### Tempo de inicialização da LLM

Após iniciar o container, a plataforma informou que a LLM ainda estava indisponível.

O serviço tornou-se disponível após aproximadamente dois minutos de espera. A tradução foi realizada com sucesso posteriormente.

### Certificado SSL

O serviço interno utiliza certificado SSL autogerado. Para permitir a comunicação, foi utilizada a opção `verify=False` na biblioteca Requests.

Essa configuração é uma limitação de segurança e não é recomendada para comunicação com serviços públicos em produção.

### Configuração dos parâmetros do modelo

Os parâmetros de geração da LLM passaram a ser configuráveis por variáveis de ambiente, incluindo `temperature`, `top_p`, `top_k` e `num_predict`.

**Como foi tratado:** foram definidos valores padrão e validações para impedir configurações inválidas. Dessa forma, é possível ajustar o comportamento da geração sem modificar o código principal.

### Registros de execução e segurança

Foram mantidos registros de eventos e falhas para facilitar o diagnóstico da aplicação.

**Como foi tratado:** os registros de erros inesperados identificam o tipo da exceção, sem registrar o texto enviado pelo usuário ou informações sensíveis desnecessárias. O Gunicorn também foi configurado para disponibilizar os registros de acesso e de erro do servidor.

## 6. Uso de IA no desenvolvimento

**Ferramenta utilizada:** ChatGPT.

A ferramenta foi utilizada como apoio durante o desenvolvimento, principalmente nas seguintes atividades:

- Estruturação inicial da aplicação Flask.
- Elaboração da interface HTML.
- Integração com a API de chat do Ollama.
- Orientação para configuração do Docker e Gunicorn.
- Diagnóstico de problemas no ambiente WSL2 e Docker Desktop.
- Preparação da documentação do projeto.

**Resultados aproveitados:** códigos, configurações e orientações foram utilizados como base para a implementação.

**Correções e alterações:** os comandos, arquivos e configurações foram ajustados durante a implementação conforme os resultados dos testes e as características da infraestrutura SOFTEX.

**Verificação:** a aplicação foi executada localmente, conteinerizada e publicada na plataforma SOFTEX. A integração foi validada por meio de uma tradução real.

## 7. Reflexão final

O principal aprendizado foi compreender o processo completo de desenvolvimento e publicação de uma aplicação que utiliza inteligência artificial, desde a implementação da interface até a integração com um modelo de linguagem e sua execução em container.

A competência mais desenvolvida foi a integração entre tecnologias Python, APIs de IA e Docker.

Como aspecto a aprimorar, destaca-se a implementação de testes automatizados, melhorias no tratamento de indisponibilidade do serviço de IA e aperfeiçoamento das práticas de segurança na comunicação entre serviços.

## 8. Evidências e demonstração

**Repositório:** https://github.com/bscaetano/P0

**Vídeo de demonstração:** https://youtu.be/R-SDcpm7lUw
