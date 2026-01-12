#!/usr/bin/env python3
"""
Interfaccia a riga di comando per l'agente MCP Ollama
"""

import sys
import os
import time
import json
import logging
from typing import Optional, Dict, List

# Aggiungi il percorso del progetto al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Configura il logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('mcp_agent.log'),
        logging.StreamHandler()
    ]
)

from agent.mcp_agent import MCPAgent

class MCPCLI:
    """Interfaccia a riga di comando per l'agente MCP"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.agent = MCPAgent()
        self.running = True
    
    def display_header(self) -> None:
        """Mostra l'intestazione dell'applicazione"""
        print("=" * 60)
        print("MCP-Ollama-Agent - Interfaccia a riga di comando")
        print("=" * 60)
        print(f"Modello corrente: {self.agent.current_model}")
        print(f"Modelli disponibili: {len(self.agent.available_models)}")
        print("Digita 'help' per vedere i comandi disponibili")
        print("=" * 60)
    
    def display_help(self) -> None:
        """Mostra l'elenco dei comandi disponibili"""
        help_text = """
Comandi disponibili:

  help, ?                    - Mostra questo messaggio di aiuto
  exit, quit, esci           - Esce dall'applicazione
  clear                      - Pulisce lo schermo
  
  model, modello             - Mostra il modello corrente
  models, modelli            - Elenca tutti i modelli disponibili
  set_model <nome>           - Imposta un modello specifico
  
  memory, memoria            - Mostra statistiche della memoria
  search <query>             - Cerca nella memoria
  clear_memory               - Pulisce la memoria a breve termine
  
  status                     - Mostra lo stato dell'agente
  tasks                      - Mostra statistiche dei task
  
  embed <testo>              - Crea un embedding dal testo
  info <modello>             - Mostra informazioni su un modello
  
  stream <prompt>            - Esegue una richiesta in streaming
  async <prompt>             - Esegue una richiesta asincrona

Comandi specializzati:
  code_analyze <codice>      - Analizza il codice sorgente
  generate_story <prompt>    - Genera una storia creativa
  grammar_check <testo>      - Controllo grammaticale avanzato
  solve_math <equazione>     - Risolvi un'equazione matematica

Comandi psicologici:
  emotional_analysis <testo> - Analizza il contenuto emotivo
  wellbeing_advice <situazione> - Consigli di benessere
  relaxation [tipo]        - Tecnica di rilassamento
  stress_help <problema>    - Strategie per gestire lo stress
  
  Per interagire normalmente, digita semplicemente il tuo messaggio.
"""
        print(help_text)
    
    def handle_command(self, command: str) -> bool:
        """Gestisce i comandi speciali"""
        parts = command.split()
        cmd = parts[0].lower()
        args = parts[1:]
        
        if cmd in ['help', '?']:
            self.display_help()
            return True
            
        elif cmd in ['exit', 'quit', 'esci']:
            self.running = False
            return True
            
        elif cmd in ['clear', 'cls']:
            os.system('cls' if os.name == 'nt' else 'clear')
            self.display_header()
            return True
            
        elif cmd in ['model', 'modello']:
            print(f"Modello corrente: {self.agent.current_model}")
            return True
            
        elif cmd in ['models', 'modelli']:
            print(f"Modelli disponibili ({len(self.agent.available_models)}):")
            for i, model in enumerate(sorted(self.agent.available_models), 1):
                print(f"  {i}. {model}")
            return True
            
        elif cmd == 'set_model':
            if args:
                model_name = ' '.join(args)
                if self.agent.set_model(model_name):
                    print(f"Modello impostato su: {model_name}")
                else:
                    print(f"Modello {model_name} non disponibile.")
            else:
                print("Specifica il nome del modello.")
            return True
            
        elif cmd in ['memory', 'memoria']:
            stats = self.agent.get_memory_stats()
            print(f"Statistiche memoria:")
            print(f"  Memoria a breve termine: {stats['short_term_count']}/{stats['short_term_limit']}")
            print(f"  Memoria a lungo termine: {stats['long_term_count']}")
            return True
            
        elif cmd == 'search':
            if args:
                query = ' '.join(args)
                results = self.agent.search_memory(query)
                print(f"Risultati della ricerca per '{query}':")
                for i, result in enumerate(results, 1):
                    print(f"\n{i}. {result['timestamp']}")
                    print(f"   Utente: {result.get('prompt', '')}")
                    print(f"   Agente: {result.get('response', '')}")
            else:
                print("Specifica una query di ricerca.")
            return True
            
        elif cmd == 'clear_memory':
            self.agent.clear_memory()
            print("Memoria a breve termine pulita.")
            return True
            
        elif cmd == 'status':
            status = self.agent.get_status()
            print(f"Stato dell'agente:")
            print(f"  Modello corrente: {status['current_model']}")
            print(f"  Modelli disponibili: {status['available_models']}")
            print(f"  Memoria: {status['memory_stats']['short_term_count']}/{status['memory_stats']['short_term_limit']}")
            print(f"  Task attivi: {status['task_stats']['active_tasks']}")
            print(f"  Task completati: {status['task_stats']['completed_tasks']}")
            return True
            
        elif cmd == 'tasks':
            stats = self.agent.get_task_stats()
            print(f"Statistiche task:")
            print(f"  Task attivi: {stats['active_tasks']}")
            print(f"  Task completati: {stats['completed_tasks']}")
            print(f"  Coda task: {stats['queue_size']}")
            print(f"  Max task concorrenti: {stats['max_concurrent']}")
            return True
            
        elif cmd == 'embed':
            if args:
                text = ' '.join(args)
                embedding = self.agent.create_embedding(text)
                if embedding:
                    print(f"Embedding creato per: '{text}'")
                    print(f"Dimensione: {len(embedding.get('embedding', []))}")
                else:
                    print("Errore nella creazione dell'embedding.")
            else:
                print("Specifica il testo da embeddare.")
            return True
            
        elif cmd == 'info':
            if args:
                model_name = ' '.join(args)
                info = self.agent.get_model_info(model_name)
                if info:
                    print(f"Informazioni su {model_name}:")
                    print(f"  Dimensione: {info.get('size', 'N/A')} bytes")
                    print(f"  Famiglia: {info.get('details', {}).get('family', 'N/A')}")
                    print(f"  Parametri: {info.get('details', {}).get('parameter_size', 'N/A')}")
                    print(f"  Quantizzazione: {info.get('details', {}).get('quantization_level', 'N/A')}")
                else:
                    print(f"Modello {model_name} non trovato.")
            else:
                print("Specifica il nome del modello.")
            return True
        
        # Comandi specializzati
        elif cmd == 'code_analyze':
            if args:
                code = ' '.join(args)
                result = self.agent.analyze_code(code)
                print(f"Analisi del codice: {result.get('analysis', result.get('error', 'Nessun risultato'))}")
            else:
                print("Specifica il codice da analizzare.")
            return True
            
        elif cmd == 'generate_story':
            if args:
                prompt = ' '.join(args)
                story = self.agent.generate_story(prompt)
                print(f"\n{story}")
            else:
                print("Specifica un prompt per la storia.")
            return True
            
        elif cmd == 'grammar_check':
            if args:
                text = ' '.join(args)
                result = self.agent.grammar_check(text)
                print(f"Analisi grammaticale: {result.get('analysis', result.get('error', 'Nessun risultato'))}")
            else:
                print("Specifica il testo da analizzare.")
            return True
            
        elif cmd == 'solve_math':
            if args:
                equation = ' '.join(args)
                result = self.agent.solve_equation(equation)
                print(f"Soluzione: {result.get('solution', result.get('error', 'Nessun risultato'))}")
            else:
                print("Specifica l'equazione da risolvere.")
            return True
        
        # Comandi per il modulo psicologico
        elif cmd == 'emotional_analysis':
            if args:
                text = ' '.join(args)
                result = self.agent.emotional_analysis(text)
                analysis = result.get('analysis', result.get('error', 'Nessun risultato'))
                print(f"Analisi emotiva: {analysis[:200]}...")
            else:
                print("Specifica il testo da analizzare.")
            return True
            
        elif cmd == 'wellbeing_advice':
            if args:
                situation = ' '.join(args)
                advice = self.agent.well_being_advice(situation)
                print(f"\nConsigli per il benessere:\n{advice[:300]}...")
            else:
                print("Specifica la situazione.")
            return True
            
        elif cmd == 'relaxation':
            technique = args[0] if args else "respirazione"
            result = self.agent.relaxation_technique(technique)
            technique_info = result.get('technique', result.get('error', 'Nessun risultato'))
            print(f"Tecnica di rilassamento:\n{technique_info[:300]}...")
            return True
            
        elif cmd == 'stress_help':
            if args:
                stress_source = ' '.join(args)
                result = self.agent.stress_management(stress_source)
                strategies = result.get('strategies', result.get('error', 'Nessun risultato'))
                print(f"Strategie per gestire lo stress:\n{strategies[:300]}...")
            else:
                print("Specifica la fonte di stress.")
            return True
            
        elif cmd == 'stream':
            if args:
                prompt = ' '.join(args)
                print(f"Esecuzione in streaming... (Ctrl+C per interrompere)")
                try:
                    response_gen = self.agent.think(prompt, stream=True)
                    if response_gen:
                        full_response = ""
                        for chunk in response_gen:
                            print(chunk, end='', flush=True)
                            full_response += chunk
                        print()
                        # Salva l'interazione in memoria
                        self.agent.memory.add_to_memory({
                            'prompt': prompt,
                            'response': full_response,
                            'model': self.agent.current_model
                        })
                except KeyboardInterrupt:
                    print("\nStreaming interrotto.")
            else:
                print("Specifica un prompt.")
            return True
            
        elif cmd == 'async':
            if args:
                prompt = ' '.join(args)
                def callback(result):
                    print(f"\nRisultato asincrono: {result}")
                
                task_id = self.agent.think_async(prompt, callback)
                print(f"Task asincrono avviato con ID: {task_id}")
            else:
                print("Specifica un prompt.")
            return True
        
        return False
    
    def run(self) -> None:
        """Avvia l'interfaccia a riga di comando"""
        self.display_header()
        
        while self.running:
            try:
                user_input = input("\nTu: ")
                
                if not user_input.strip():
                    continue
                
                # Controlla se è un comando
                if user_input.startswith('/') or user_input.split()[0] in ['help', 'exit', 'quit', 'esci', 'clear', 'model', 'models', 'set_model', 'memory', 'search', 'clear_memory', 'status', 'tasks', 'embed', 'info', 'stream', 'async']:
                    if not self.handle_command(user_input.lstrip('/')):
                        # Se non è un comando riconosciuto, tratta come prompt normale
                        response = self.agent.think(user_input)
                        if response:
                            print(f"Agente: {response}")
                else:
                    # Tratta come prompt normale
                    response = self.agent.think(user_input)
                    if response:
                        print(f"Agente: {response}")
                        
            except KeyboardInterrupt:
                print("\nInterrotto dall'utente.")
                break
            except Exception as e:
                self.logger.error(f"Errore imprevisto: {e}")
                print(f"Errore: Si è verificato un problema. Controlla i log per dettagli.")
                break
        
        # Pulizia
        self.agent.shutdown()
        print("\nGrazie per aver usato MCP-Ollama-Agent!")

def main():
    """Punto di ingresso principale"""
    try:
        cli = MCPCLI()
        cli.run()
    except Exception as e:
        print(f"Errore fatale: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()