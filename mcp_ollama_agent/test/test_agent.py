#!/usr/bin/env python3
"""
Script di test per l'agente MCP
"""

import sys
import os

# Aggiungi il percorso del progetto al path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agent.mcp_agent import MCPAgent

def test_agent():
    """Testa le funzionalità principali dell'agente"""
    print("Avvio del test dell'agente MCP...")
    
    try:
        # Crea l'agente
        agent = MCPAgent()
        print(f"✓ Agente creato con successo")
        print(f"  Modello corrente: {agent.current_model}")
        print(f"  Modelli disponibili: {len(agent.available_models)}")
        
        # Test della memoria
        print("\nTest della memoria:")
        stats = agent.get_memory_stats()
        print(f"  Memoria a breve termine: {stats['short_term_count']}/{stats['short_term_limit']}")
        print(f"  Memoria a lungo termine: {stats['long_term_count']}")
        
        # Test di una semplice interazione
        print("\nTest di interazione semplice:")
        prompt = "Ciao, come stai?"
        print(f"  Prompt: {prompt}")
        
        response = agent.think(prompt)
        if response:
            print(f"  ✓ Risposta ricevuta: {response[:100]}...")
        else:
            print("  ✗ Nessuna risposta ricevuta")
        
        # Test della ricerca nella memoria
        print("\nTest della ricerca nella memoria:")
        results = agent.search_memory("Ciao")
        print(f"  Trovati {len(results)} risultati nella memoria")
        
        # Test del cambio modello
        print("\nTest del cambio modello:")
        if agent.set_model("mistral:latest"):
            print(f"  ✓ Modello cambiato in: {agent.current_model}")
        else:
            print("  ✗ Cambio modello fallito")
        
        # Test delle statistiche
        print("\nStatistiche finali:")
        status = agent.get_status()
        print(f"  Stato: {status['status']}")
        print(f"  Task completati: {status['task_stats']['completed_tasks']}")
        
        # Pulizia
        agent.shutdown()
        print("\n✓ Tutti i test completati con successo!")
        
    except Exception as e:
        print(f"✗ Errore durante il test: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True

if __name__ == "__main__":
    success = test_agent()
    sys.exit(0 if success else 1)