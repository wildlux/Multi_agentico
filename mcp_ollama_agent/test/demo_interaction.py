#!/usr/bin/env python3
"""
Demo interattiva dell'agente MCP
"""

import sys
import os
import time

# Aggiungi il percorso del progetto al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from agent.mcp_agent import MCPAgent

def demo_interaction():
    """Esegue una demo interattiva con l'agente"""
    print("🚀 Avvio demo interattiva MCP-Ollama-Agent")
    print("=" * 60)
    
    try:
        # Crea l'agente
        agent = MCPAgent()
        print(f"✓ Agente creato - Modello: {agent.current_model}")
        
        # Demo 1: Interazione semplice
        print("\n📝 Demo 1: Interazione semplice")
        print("-" * 40)
        
        prompts = [
            "Ciao, come stai?",
            "Qual è la capitale della Francia?",
            "Puoi spiegare brevemente cosa è l'intelligenza artificiale?"
        ]
        
        for i, prompt in enumerate(prompts, 1):
            print(f"\nDomanda {i}: {prompt}")
            print("Elaborazione... ", end='', flush=True)
            
            start_time = time.time()
            response = agent.think(prompt)
            end_time = time.time()
            
            if response:
                print(f"✓ ({end_time - start_time:.2f}s)")
                print(f"Risposta: {response[:150]}...")
            else:
                print("✗ Nessuna risposta")
        
        # Demo 2: Cambio modello
        print("\n🔄 Demo 2: Cambio modello")
        print("-" * 40)
        
        if agent.set_model("mistral:latest"):
            print(f"✓ Modello cambiato in: {agent.current_model}")
            
            prompt = "Quali sono le differenze tra Python e JavaScript?"
            print(f"\nDomanda con nuovo modello: {prompt}")
            
            response = agent.think(prompt)
            if response:
                print(f"Risposta: {response[:150]}...")
        
        # Demo 3: Memoria
        print("\n🧠 Demo 3: Funzionalità di memoria")
        print("-" * 40)
        
        stats = agent.get_memory_stats()
        print(f"Statistiche memoria:")
        print(f"  Breve termine: {stats['short_term_count']} interazioni")
        print(f"  Lungo termine: {stats['long_term_count']} interazioni")
        
        # Cerca nella memoria
        results = agent.search_memory("capitale")
        print(f"\nRicerca 'capitale' nella memoria: {len(results)} risultati trovati")
        
        # Demo 4: Task asincroni
        print("\n⏱️ Demo 4: Task asincroni")
        print("-" * 40)
        
        def callback(result):
            print(f"  ✓ Task completato: {result[:50]}...")
        
        task_id = agent.think_async("Analizza i vantaggi dell'energia rinnovabile", callback)
        print(f"Task asincrono avviato: {task_id}")
        time.sleep(1)  # Aspetta un po' per il completamento
        
        # Demo 5: Embedding
        print("\n🔗 Demo 5: Creazione di embedding")
        print("-" * 40)
        
        text = "L'intelligenza artificiale sta rivoluzionando il mondo"
        embedding = agent.create_embedding(text)
        
        if embedding:
            emb_data = embedding.get('embedding', [])
            print(f"✓ Embedding creato per: '{text}'")
            print(f"  Dimensione: {len(emb_data)} elementi")
            print(f"  Primo elemento: {emb_data[0]}")
        
        # Statistiche finali
        print("\n📊 Statistiche finali")
        print("-" * 40)
        
        status = agent.get_status()
        print(f"Modello corrente: {status['current_model']}")
        print(f"Memoria breve termine: {status['memory_stats']['short_term_count']}")
        print(f"Task completati: {status['task_stats']['completed_tasks']}")
        
        # Pulizia
        agent.shutdown()
        
        print("\n✅ Demo completata con successo!")
        print("\nPuoi ora:")
        print("  1. Usare python simple_cli.py per un'interfaccia interattiva")
        print("  2. Esplorare il codice e personalizzare l'agente")
        print("  3. Aggiungere nuovi modelli a Ollama e usarli con l'agente")
        
    except Exception as e:
        print(f"❌ Errore durante la demo: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True

if __name__ == "__main__":
    success = demo_interaction()
    sys.exit(0 if success else 1)