#!/bin/bash

echo "🚀 Avvio dell'interfaccia web MCP-Ollama-Agent"
echo "============================================"
echo ""

# Verifica che Ollama sia in esecuzione
if ! curl -s http://localhost:11434/api/tags > /dev/null; then
    echo "❌ Errore: Ollama non sembra essere in esecuzione."
    echo "Avvia Ollama con 'ollama serve' e riprova."
    exit 1
fi

echo "✓ Ollama è in esecuzione"
echo ""

# Crea ambiente virtuale se non esiste
if [ ! -d "../venv" ]; then
    echo "🏗️ Creazione ambiente virtuale..."
    python -m venv ../venv
    echo "✓ Ambiente virtuale creato"
fi

# Attiva l'ambiente virtuale
source ../venv/bin/activate
echo "✓ Ambiente virtuale attivato"

# Installa dipendenze se necessario
if ! python -c "import flask" 2>/dev/null; then
    echo "📦 Installazione dipendenze..."
    pip install -r ../requirements.txt
    echo "✓ Dipendenze installate"
fi

# Avvia l'applicazione web dalla directory radice
cd "$(dirname "$0")/.."
echo "Avvio del server Flask..."
echo "L'interfaccia web sarà disponibile all'indirizzo: http://localhost:5000"
echo ""
echo "Premi CTRL+C per terminare il server"
echo ""
echo "Il server aprirà automaticamente il browser tra 10 secondi..."
echo "Premi Invio ora per aprirlo immediatamente."
echo ""

python web/app.py