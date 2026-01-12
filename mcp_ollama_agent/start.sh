#!/bin/bash

echo "🎯 MCP-Ollama-Agent - Menu di Avvio"
echo "===================================="
echo ""
echo "Scegli il metodo di interazione:"
echo ""
echo "1. 🌐 Avvia Interfaccia Web (Raccomandata)"
echo "2. 💻 Avvia Interfaccia CLI"
echo "3. ⚡ Esegui Test Rapido"
echo "4. 🔍 Verifica Moduli"
echo "5. 🧪 Esegui Test Completo con Esempi"
echo "6. 📝 Mostra Esempi di Prompt"
echo "7. 📖 Mostra Documentazione"
echo ""
echo "0. 🚪 Esci"
echo ""

read -p "Scelta: " choice

case $choice in
    1)
        echo ""
        echo "Avvio dell'interfaccia web..."
        cd web
        ./start_web.sh
        ;;
    2)
        echo ""
        echo "Avvio dell'interfaccia CLI..."
        python simple_cli.py
        ;;
    3)
        echo ""
        echo "Esecuzione test rapido..."
        python quick_test.py
        ;;
    4)
        echo ""
        echo "Verifica dei moduli..."
        python verify_modules.py
        ;;
    5)
        echo ""
        echo "Esecuzione test completo con esempi..."
        python test_all_modules.py
        ;;
    6)
        echo ""
        echo "Mostra esempi di prompt..."
        echo ""
        echo "📋 Esempi di prompt disponibili in PROMPT_EXAMPLES.md"
        echo ""
        echo "Ecco alcuni esempi:"
        echo ""
        echo "💬 Chat: 'Qual è la capitale della Francia?'"
        echo "💻 Codice: 'def sum(a, b): return a + b'"
        echo "✍️ Storia: 'Un eroe in un mondo fantastico'"
        echo "📝 Grammatica: 'Mi piace studiare la matematica'"
        echo "➗ Matematica: 'x^2 - 4 = 0'"
        echo "🧠 Psicologia: 'Mi sento stressato dal lavoro'"
        echo ""
        ;;
    5)
        echo ""
        echo "Documentazione:"
        echo "============="
        echo ""
        echo "📖 Documentazione completa disponibile in README.md"
        echo ""
        echo "🌐 Per l'interfaccia web: web/README.md"
        echo ""
        echo "💻 Per la CLI: esegui 'python simple_cli.py'"
        echo ""
        ;;
    0)
        echo ""
        echo "Arrivederci! 👋"
        exit 0
        ;;
    *)
        echo ""
        echo "Scelta non valida. Uscita."
        exit 1
        ;;
esac