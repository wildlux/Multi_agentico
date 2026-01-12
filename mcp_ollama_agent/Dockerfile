# Dockerfile per MCP-Ollama-Agent

# Usa un'immagine Python ufficiale come base
FROM python:3.11-slim

# Imposta variabili d'ambiente
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Installa dipendenze di sistema
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    git \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Crea e imposta la directory di lavoro
WORKDIR /app

# Copia i file dell'applicazione
COPY . .

# Installa le dipendenze Python
RUN pip install --no-cache-dir -r requirements.txt

# Installa Ollama (se necessario)
# RUN curl -fsSL https://ollama.com/install.sh | sh

# Espone la porta del server Flask
EXPOSE 5000

# Comando per avviare l'applicazione
CMD ["python", "web/app.py"]