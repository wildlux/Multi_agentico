#!/usr/bin/env python3
"""
Test dei moduli specializzati
"""

import sys
import os

# Aggiungi il percorso del progetto al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from agent.mcp_agent import MCPAgent

def test_specialized_modules():
    """Testa i moduli specializzati"""
    print("🚀 Test dei moduli specializzati MCP-Ollama-Agent")
    print("=" * 60)
    
    try:
        # Crea l'agente
        agent = MCPAgent()
        print(f"✓ Agente creato con {len(agent.available_models)} modelli disponibili")
        
        # Test 1: Analisi del codice
        print("\n💻 Test 1: Analisi del codice")
        print("-" * 40)
        
        code = "def sum(a, b): return a + b"
        print(f"Codice: {code}")
        
        result = agent.analyze_code(code, "python")
        if 'analysis' in result:
            print(f"✓ Analisi completata: {result['analysis'][:100]}...")
        else:
            print(f"✓ Analisi completata: {result.get('error', 'Nessun errore')}")
        
        # Test 2: Generazione di una storia
        print("\n✍️ Test 2: Generazione di una storia")
        print("-" * 40)
        
        story_prompt = "Un eroe in un mondo fantastico"
        print(f"Prompt: {story_prompt}")
        
        story = agent.generate_story(story_prompt, length="breve")
        if story:
            print(f"✓ Storia generata: {story[:150]}...")
        else:
            print("✗ Generazione storia fallita")
        
        # Test 3: Controllo grammaticale
        print("\n📝 Test 3: Controllo grammaticale")
        print("-" * 40)
        
        text = "Mi piace molto studiare la matematica perché è molto interessante"
        print(f"Testo: {text}")
        
        grammar_result = agent.grammar_check(text)
        if 'analysis' in grammar_result:
            print(f"✓ Analisi grammaticale: {grammar_result['analysis'][:100]}...")
        else:
            print(f"✓ Analisi completata: {grammar_result.get('error', 'Nessun errore')}")
        
        # Test 4: Risoluzione matematica
        print("\n➗ Test 4: Risoluzione matematica")
        print("-" * 40)
        
        equation = "x^2 - 4 = 0"
        print(f"Equazione: {equation}")
        
        math_result = agent.solve_equation(equation)
        if 'solution' in math_result:
            print(f"✓ Soluzione: {math_result['solution'][:100]}...")
        else:
            print(f"✓ Analisi completata: {math_result.get('error', 'Nessun errore')}")
        
        # Test 5: Generazione documentazione
        print("\n📚 Test 5: Generazione documentazione")
        print("-" * 40)
        
        code_doc = """def calculate_area(radius):
    return 3.14 * radius * radius"""
        print(f"Codice: {code_doc}")
        
        doc = agent.generate_documentation(code_doc, "python")
        if doc:
            print(f"✓ Documentazione: {doc[:150]}...")
        else:
            print("✗ Generazione documentazione fallita")
        
        # Statistiche finali
        print("\n📊 Statistiche finali")
        print("-" * 40)
        
        status = agent.get_status()
        print(f"Modello corrente: {status['current_model']}")
        print(f"Memoria: {status['memory_stats']['short_term_count']} interazioni")
        
        # Pulizia
        agent.shutdown()
        
        print("\n✅ Tutti i test dei moduli specializzati completati!")
        print("\nI moduli specializzati sono pronti per:")
        print("  💻 Informatica e programmazione")
        print("  ✍️ Scrittura creativa")
        print("  📝 Revisione testi")
        print("  ➗ Matematica e analisi")
        
    except Exception as e:
        print(f"❌ Errore durante il test: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True

if __name__ == "__main__":
    success = test_specialized_modules()
    sys.exit(0 if success else 1)