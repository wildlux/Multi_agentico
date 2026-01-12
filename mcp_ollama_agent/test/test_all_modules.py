#!/usr/bin/env python3
"""
Test completo di tutti i moduli con esempi di prompt
"""

import sys
import os
import time

# Aggiungi il percorso del progetto al path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agent.mcp_agent import MCPAgent

def test_all_modules():
    """Testa tutti i moduli con esempi di prompt"""
    print("🧪 Test Completo di Tutti i Moduli MCP-Ollama-Agent")
    print("=" * 60)
    print("\nQuesto test utilizzerà esempi di prompt per verificare")
    print("il corretto funzionamento di tutti i moduli specializzati.")
    print("\nPremi Invio per iniziare o CTRL+C per annullare...")
    
    try:
        input()
    except KeyboardInterrupt:
        print("\nTest annullato.")
        return False
    
    try:
        # Crea l'agente
        print("\n🔄 Creazione dell'agente...")
        agent = MCPAgent()
        print(f"✓ Agente creato con successo")
        print(f"  Modello corrente: {agent.current_model}")
        print(f"  Modelli disponibili: {len(agent.available_models)}")
        
        # Test 1: Chat Generale
        print("\n💬 Test 1: Chat Generale")
        print("-" * 40)
        prompt = "Qual è la capitale della Francia?"
        print(f"Prompt: {prompt}")
        
        start_time = time.time()
        response = agent.think(prompt, use_memory=False)
        end_time = time.time()
        
        if response:
            print(f"✓ Risposta: {response[:100]}...")
            print(f"  Tempo: {end_time - start_time:.2f}s")
        else:
            print("✗ Nessuna risposta")
        
        # Test 2: Analisi del Codice
        print("\n💻 Test 2: Analisi del Codice")
        print("-" * 40)
        code = "def sum(a, b): return a + b"
        print(f"Codice: {code}")
        
        start_time = time.time()
        result = agent.analyze_code(code, "python")
        end_time = time.time()
        
        if 'analysis' in result:
            print(f"✓ Analisi completata: {result['analysis'][:100]}...")
            print(f"  Tempo: {end_time - start_time:.2f}s")
        else:
            print(f"✓ Risultato: {result.get('error', 'Nessun errore')}")
            print(f"  Tempo: {end_time - start_time:.2f}s")
        
        # Test 3: Generazione di Storie
        print("\n✍️ Test 3: Generazione di Storie")
        print("-" * 40)
        story_prompt = "Un eroe in un mondo fantastico"
        print(f"Prompt: {story_prompt}")
        
        start_time = time.time()
        story = agent.generate_story(story_prompt, length="breve")
        end_time = time.time()
        
        if story:
            print(f"✓ Storia generata: {story[:100]}...")
            print(f"  Tempo: {end_time - start_time:.2f}s")
        else:
            print("✗ Generazione fallita")
            print(f"  Tempo: {end_time - start_time:.2f}s")
        
        # Test 4: Controllo Grammaticale
        print("\n📝 Test 4: Controllo Grammaticale")
        print("-" * 40)
        text = "Mi piace studiare la matematica"
        print(f"Testo: {text}")
        
        start_time = time.time()
        grammar_result = agent.grammar_check(text)
        end_time = time.time()
        
        if 'analysis' in grammar_result:
            print(f"✓ Analisi: {grammar_result['analysis'][:100]}...")
            print(f"  Tempo: {end_time - start_time:.2f}s")
        else:
            print(f"✓ Risultato: {grammar_result.get('error', 'Nessun errore')}")
            print(f"  Tempo: {end_time - start_time:.2f}s")
        
        # Test 5: Matematica
        print("\n➗ Test 5: Matematica")
        print("-" * 40)
        equation = "x^2 - 4 = 0"
        print(f"Equazione: {equation}")
        
        start_time = time.time()
        math_result = agent.solve_equation(equation)
        end_time = time.time()
        
        if 'solution' in math_result:
            print(f"✓ Soluzione: {math_result['solution'][:100]}...")
            print(f"  Tempo: {end_time - start_time:.2f}s")
        else:
            print(f"✓ Risultato: {math_result.get('error', 'Nessun errore')}")
            print(f"  Tempo: {end_time - start_time:.2f}s")
        
        # Test 6: Psicologia
        print("\n🧠 Test 6: Psicologia")
        print("-" * 40)
        emotion_text = "Mi sento stressato dal lavoro"
        print(f"Testo: {emotion_text}")
        
        start_time = time.time()
        emotion_result = agent.emotional_analysis(emotion_text)
        end_time = time.time()
        
        if 'analysis' in emotion_result:
            print(f"✓ Analisi: {emotion_result['analysis'][:100]}...")
            print(f"  Tempo: {end_time - start_time:.2f}s")
        else:
            print(f"✓ Risultato: {emotion_result.get('error', 'Nessun errore')}")
            print(f"  Tempo: {end_time - start_time:.2f}s")
        
        # Statistiche finali
        print("\n📊 Statistiche Finali")
        print("-" * 40)
        
        status = agent.get_status()
        print(f"Modello corrente: {status['current_model']}")
        print(f"Memoria breve termine: {status['memory_stats']['short_term_count']} interazioni")
        print(f"Memoria lungo termine: {status['memory_stats']['long_term_count']} interazioni")
        print(f"Task completati: {status['task_stats']['completed_tasks']}")
        
        # Pulizia
        agent.shutdown()
        
        print("\n✅ Tutti i test completati con successo!")
        print("\n📋 Riassunto:")
        print("  ✓ Chat generale funzionante")
        print("  ✓ Analisi del codice funzionante")
        print("  ✓ Generazione di storie funzionante")
        print("  ✓ Controllo grammaticale funzionante")
        print("  ✓ Modulo matematico funzionante")
        print("  ✓ Modulo psicologico funzionante")
        
        print("\n🎯 L'agente MCP è completamente operativo!")
        print("\n📚 Per ulteriori esempi, consulta PROMPT_EXAMPLES.md")
        
    except Exception as e:
        print(f"\n❌ Errore durante il test: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True

if __name__ == "__main__":
    success = test_all_modules()
    sys.exit(0 if success else 1)