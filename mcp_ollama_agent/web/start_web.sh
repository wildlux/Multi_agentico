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

# Avvia l'applicazione web
cd "$(dirname "$0")"
echo "Avvio del server Flask..."
echo "L'interfaccia web sarà disponibile all'indirizzo: http://localhost:5000"
echo ""
echo "Premi CTRL+C per terminare il server"
echo ""
echo "Il server aprirà automaticamente il browser tra 10 secondi..."
echo "Premi Invio ora per aprirlo immediatamente."
echo ""

python app.py