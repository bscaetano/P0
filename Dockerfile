
FROM python:3.14-slim

# Configurações do Python
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Diretório de trabalho dentro do container
WORKDIR /app

# Copia e instala as dependências
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copia os arquivos da aplicação
COPY app/ ./app/

# Porta utilizada pela aplicação
EXPOSE 8080

# Inicializa o servidor
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "--workers", "2", "--timeout", "200", "--access-logfile", "-", "--error-logfile", "-", "--capture-output", "app.app:app"]
