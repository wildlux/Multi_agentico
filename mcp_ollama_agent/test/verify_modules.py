#!/usr/bin/env python3
"""
Verifica l'inizializzazione dei moduli specializzati
"""

import sys
import os

# Aggiungi il percorso del progetto al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from agent.mcp_agent import MCPAgent

def verify_modules():
    """Verifica che i moduli siano correttamente inizializzati"""
    print("🔍 Verifica moduli specializzati")
    print("=" * 40)
    
    try:
        # Crea l'agente
        agent = MCPAgent()
        print(f"✓ Agente MCP creato")
        print(f"  Modello corrente: {agent.current_model}")
        print(f"  Modelli disponibili: {len(agent.available_models)}")
        
        # Verifica i moduli specializzati
        print("\n📋 Verifica moduli:")
        
        # Modulo code
        if hasattr(agent.specialized, 'code'):
            print("  ✓ Modulo CodeAnalysis pronto")
        else:
            print("  ✗ Modulo CodeAnalysis non trovato")
        
        # Modulo creative
        if hasattr(agent.specialized, 'creative'):
            print("  ✓ Modulo CreativeWriting pronto")
        else:
            print("  ✗ Modulo CreativeWriting non trovato")
        
        # Modulo text_revision
        if hasattr(agent.specialized, 'text_revision'):
            print("  ✓ Modulo TextRevision pronto")
        else:
            print("  ✗ Modulo TextRevision non trovato")
        
        # Modulo math
        if hasattr(agent.specialized, 'math'):
            print("  ✓ Modulo Math pronto")
        else:
            print("  ✗ Modulo Math non trovato")
        
        # Verifica metodi
        print("\n🔧 Verifica metodi:")
        methods = [
            'analyze_code',
            'generate_documentation',
            'debug_code',
            'generate_story',
            'create_character',
            'improve_writing',
            'grammar_check',
            'style_analysis',
            'plagiarism_check',
            'solve_equation',
            'explain_concept',
            'calculate'
        ]
        
        for method in methods:
            if hasattr(agent, method):
                print(f"  ✓ Metodo {method} disponibile")
            else:
                print(f"  ✗ Metodo {method} non trovato")
        
        # Pulizia
        agent.shutdown()
        
        print("\n✅ Verifica completata!")
        print("\n🎯 L'agente MCP è pronto per:")
        print("  💻 Informatica e programmazione")
        print("  ✍️ Scrittura creativa")
        print("  📝 Revisione testi")
        print("  ➗ Matematica e analisi")
        print("\n📚 Per utilizzare i moduli specializzati:")
        print("  - Usa i comandi nella CLI: code_analyze, generate_story, ecc.")
        print("  - Oppure chiama direttamente i metodi dall'agente")
        
    except Exception as e:
        print(f"❌ Errore durante la verifica: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True

if __name__ == "__main__":
    verify_modules()