# 🐳 Docker per MCP-Ollama-Agent

## 📋 Descrizione

Questo progetto include un Dockerfile e un file docker-compose per semplificare la distribuzione e l'esecuzione dell'agente MCP.

## 🚀 Utilizzo

### 1. Costruisci l'immagine Docker

```bash
docker-compose build
```

### 2. Avvia i container

```bash
docker-compose up
```

### 3. Accedi all'applicazione

L'applicazione sarà disponibile all'indirizzo: [http://localhost:5000](http://localhost:5000)

## 📂 Struttura

```
Dockerfile              # Configurazione del container
docker-compose.yml      # Configurazione dei servizi
DOCKER_README.md        # Questo file
```

## 🎯 Vantaggi

1. **Isolamento**: L'applicazione gira in un ambiente isolato
2. **Portabilità**: Funziona su qualsiasi sistema con Docker
3. **Stabilità**: Dipendenze e configurazione fissate
4. **Scalabilità**: Facile da distribuire su cloud o server

## 🔧 Configurazione

### Variabili d'ambiente

- `FLASK_ENV`: Imposta l'ambiente Flask (development/production)
- `OLLAMA_BASE_URL`: URL per connessione a Ollama (default: http://localhost:11434)

### Volumi

- Il volume `.:/app` permette di modificare il codice senza ricostruire l'immagine
- Per la produzione, rimuovi il volume per maggiore isolamento

## 📖 Note

1. **Ollama**: Per usare Ollama in Docker, decommenta la sezione `ollama` in docker-compose.yml
2. **Sviluppo**: Il volume montato permette modifiche live al codice
3. **Produzione**: Per la produzione, rimuovi i volumi e usa `FLASK_ENV=production`

## 🎯 Comandi Utili

- **Costruisci e avvia**: `docker-compose up --build`
- **Ferma i container**: `docker-compose down`
- **Visualizza log**: `docker-compose logs -f`
- **Esegui comandi nel container**: `docker-compose exec mcp-ollama-agent bash`

---

**Goditi la potenza di MCP-Ollama-Agent in un container Docker!** 🚀