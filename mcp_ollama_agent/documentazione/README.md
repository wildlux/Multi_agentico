# MCP-Ollama-Agent

**Agente Multi-Component Processing per l'interfaccia offline con modelli Ollama**

## 📋 Descrizione

MCP-Ollama-Agent è un agente avanzato per l'interazione con modelli linguistici locali tramite Ollama. Questo progetto fornisce un'interfaccia completa per utilizzare i tuoi modelli Ollama in modalità offline con funzionalità avanzate come:

- **Gestione multi-modello**: Supporto per più modelli Ollama con switching dinamico
- **Memoria a breve e lungo termine**: Conservazione delle interazioni per un contesto persistente
- **Gestione dei task asincroni**: Esecuzione parallela di più operazioni
- **Interfaccia a riga di comando interattiva**: CLI completa con comandi avanzati
- **Streaming delle risposte**: Supporto per lo streaming in tempo reale
- **Embedding**: Creazione di embedding da testo

## 🚀 Installazione

### Prerequisiti

- Python 3.7+
- Ollama installato e in esecuzione (`ollama serve`)
- Almeno un modello Ollama scaricato (es. `llama3.2`)

### Installazione

```bash
# Clona il repository o copia i file
cd mcp_ollama_agent

# Installa le dipendenze
pip install -r requirements.txt
```

## 🎯 Utilizzo

### 1. Interfaccia Web (Raccomandata)

```bash
cd web
./start_web.sh
```

L'interfaccia web sarà disponibile all'indirizzo: [http://localhost:5000](http://localhost:5000)

### 2. Interfaccia CLI

```bash
python main.py
```

### Comandi principali

- `help` - Mostra l'elenco dei comandi disponibili
- `models` - Elenca tutti i modelli disponibili
- `set_model <nome>` - Cambia il modello corrente
- `memory` - Mostra statistiche della memoria
- `search <query>` - Cerca nella memoria delle interazioni
- `stream <prompt>` - Esegue una richiesta in streaming
- `async <prompt>` - Esegue una richiesta asincrona
- `embed <testo>` - Crea un embedding dal testo
- `exit` - Esce dall'applicazione

### Esempio di utilizzo

```
Tu: Ciao, come stai?
Agente: Ciao! Sto bene, grazie. E tu? Come posso aiutarti oggi?

Tu: /models
Modelli disponibili (36):
  1. bakllava:latest
  2. codellama:7b
  3. codellama:latest
  ...

Tu: /set_model mistral:latest
Modello impostato su: mistral:latest

Tu: Qual è la capitale della Francia?
Agente: La capitale della Francia è Parigi.
```

## 🔧 Configurazione

Il file `config/config.yaml` contiene tutte le impostazioni configurabili:

```yaml
agent:
  name: "MCP-Ollama-Agent"
  version: "1.0.0"

ollama:
  base_url: "http://localhost:11434"
  default_model: "llama3.2:latest"
  timeout: 30

models:
  primary: "llama3.2:latest"
  secondary: "mistral:latest"
  code_assistant: "codellama:latest"
  math_specialist: "qwen2-math:latest"

generation:
  temperature: 0.7
  top_p: 0.9
  top_k: 40
  repeat_penalty: 1.1
  max_tokens: 2048
```

## 📂 Struttura del progetto

```
mcp_ollama_agent/
├── agent/
│   ├── mcp_agent.py          # Agente principale
│   ├── ollama_interface.py   # Interfaccia con Ollama
│   ├── memory_manager.py     # Gestione della memoria
│   ├── task_manager.py       # Gestione dei task asincroni
│   ├── specialized_modules.py # Moduli specializzati
│   ├── model_mapping.py      # Mappatura modelli
│   ├── request_blocker.py    # Blocco richieste
│   └── direct_math.py        # Matematica diretta
├── config/
│   └── config.yaml           # Configurazione
├── web/                     # Interfaccia web
│   ├── app.py                # Applicazione Flask
│   ├── start_web.sh          # Script di avvio
│   ├── static/js/
│   │   └── main.js           # JavaScript principale
│   └── templates/
│       └── index.html        # Template HTML
├── test/                    # Test
│   ├── test_all_modules.py   # Test completo con esempi
│   ├── test_agent.py         # Script di test agente
│   └── ...
├── documentazione/          # Documentazione
├── cli.py                    # Interfaccia a riga di comando
├── main.py                   # Punto di ingresso principale
├── long_term_memory.json     # Memoria a lungo termine
├── requirements.txt          # Dipendenze
├── start.sh                  # Script di avvio
└── README.md                 # Documentazione
```

## 🔄 Funzionalità avanzate

### Interfaccia Web Moderna
L'agente include un'interfaccia web completa con:
- Dashboard interattiva con tutte le funzionalità
- Chat in tempo reale con l'agente
- Sezioni specializzate per ogni modulo
- Design responsive e dark mode
- Accessibile da qualsiasi dispositivo con un browser

### Memoria persistente
L'agente salva automaticamente le interazioni nella memoria a lungo termine nel file `long_term_memory.json`.

### Task asincroni
È possibile eseguire più operazioni in parallelo:
```
Tu: /async "Analizza questo lungo documento..."
Task asincrono avviato con ID: abc123...
```

### Streaming
Per risposte in tempo reale:
```
Tu: /stream "Raccontami una storia lunga"
Esecuzione in streaming...
C'era una volta, in un regno lontano...
```

## 🛠️ Personalizzazione

È possibile estendere l'agente aggiungendo:

1. **Nuovi moduli**: Aggiungi nuovi componenti nella cartella `agent/`
2. **Nuovi comandi**: Estendi la classe `MCPCLI` in `cli.py`
3. **Nuove funzionalità**: Modifica il file di configurazione YAML

## 📜 Licenza

MIT License - vedi il file LICENSE per i dettagli.

## 🤝 Contributi

I contributi sono benvenuti! Sentiti libero di aprire issue o pull request.

---

**Goditi il tuo agente MCP personalizzato per Ollama!** 🚀