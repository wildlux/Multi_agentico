#!/usr/bin/env python3
"""
Test rapido dell'agente MCP
"""

import sys
import os

# Aggiungi il percorso del progetto al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from agent.mcp_agent import MCPAgent

def quick_test():
    """Test rapido delle funzionalità principali"""
    print("🚀 Test rapido MCP-Ollama-Agent")
    print("=" * 40)
    
    try:
        # Crea l'agente
        agent = MCPAgent()
        print(f"✓ Agente creato")
        print(f"  Modello: {agent.current_model}")
        print(f"  Modelli disponibili: {len(agent.available_models)}")
        
        # Test rapido
        print("\n📝 Test interazione semplice:")
        prompt = "Ciao!"
        print(f"  Prompt: {prompt}")
        
        response = agent.think(prompt, use_memory=False)
        if response:
            print(f"  ✓ Risposta: {response[:50]}...")
        else:
            print("  ✗ Nessuna risposta")
        
        # Test memoria
        print("\n🧠 Test memoria:")
        stats = agent.get_memory_stats()
        print(f"  Breve termine: {stats['short_term_count']}")
        print(f"  Lungo termine: {stats['long_term_count']}")
        
        # Test cambio modello
        print("\n🔄 Test cambio modello:")
        if agent.set_model("llama3.2:1b"):  # Modello più leggero
            print(f"  ✓ Modello cambiato: {agent.current_model}")
        
        # Pulizia
        agent.shutdown()
        
        print("\n✅ Test completato!")
        print("\nPer un'interfaccia completa, esegui:")
        print("  python simple_cli.py")
        
    except Exception as e:
        print(f"❌ Errore: {e}")
        return False
    
    return True

if __name__ == "__main__":
    quick_test()