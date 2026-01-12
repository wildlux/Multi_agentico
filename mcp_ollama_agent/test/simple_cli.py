#!/usr/bin/env python3
"""
Versione semplificata dell'interfaccia CLI per test
"""

import sys
import os

# Aggiungi il percorso del progetto al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from agent.mcp_agent import MCPAgent

def simple_cli():
    """Interfaccia CLI semplificata"""
    print("=" * 50)
    print("MCP-Ollama-Agent - Modalità semplice")
    print("=" * 50)
    print("Digita il tuo messaggio o 'exit' per uscire")
    print("=" * 50)
    
    agent = MCPAgent()
    
    while True:
        try:
            user_input = input("\nTu: ")
            
            if user_input.lower() in ['exit', 'quit', 'esci']:
                print("Arrivederci!")
                break
            
            if user_input.lower() in ['help', '?']:
                print("Comandi disponibili:")
                print("  exit/quit/esci - Esce dal programma")
                print("  help/? - Mostra questo messaggio")
                print("  models - Elenca i modelli disponibili")
                print("  clear - Pulisce la memoria")
                continue
            
            if user_input.lower() == 'models':
                print(f"Modelli disponibili ({len(agent.available_models)}):")
                for i, model in enumerate(sorted(agent.available_models)[:10], 1):
                    print(f"  {i}. {model}")
                if len(agent.available_models) > 10:
                    print(f"  ... e altri {len(agent.available_models) - 10}")
                continue
            
            if user_input.lower() == 'clear':
                agent.clear_memory()
                print("Memoria pulita!")
                continue
            
            # Interazione normale
            response = agent.think(user_input)
            if response:
                print(f"Agente: {response}")
            else:
                print("Nessuna risposta ricevuta.")
                
        except KeyboardInterrupt:
            print("\nInterrotto dall'utente.")
            break
        except Exception as e:
            print(f"Errore: {e}")
            break
    
    agent.shutdown()

if __name__ == "__main__":
    simple_cli()