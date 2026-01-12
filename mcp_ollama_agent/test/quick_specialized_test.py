#!/usr/bin/env python3
"""
Test rapido dei moduli specializzati
"""

import sys
import os

# Aggiungi il percorso del progetto al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from agent.mcp_agent import MCPAgent

def quick_specialized_test():
    """Test rapido dei moduli specializzati"""
    print("🚀 Test rapido moduli specializzati")
    print("=" * 40)
    
    try:
        # Crea l'agente
        agent = MCPAgent()
        print(f"✓ Agente creato")
        
        # Test 1: Analisi del codice (semplice)
        print("\n💻 Test analisi codice:")
        code = "x = 10"
        result = agent.analyze_code(code, "python")
        print(f"  Codice: {code}")
        print(f"  ✓ Modulo code pronto")
        
        # Test 2: Generazione storia (breve)
        print("\n✍️ Test generazione storia:")
        story = agent.generate_story("Un gatto curioso", length="breve")
        print(f"  ✓ Modulo creative pronto")
        
        # Test 3: Controllo grammaticale
        print("\n📝 Test controllo grammaticale:")
        text = "Ciao mondo"
        grammar = agent.grammar_check(text)
        print(f"  ✓ Modulo text_revision pronto")
        
        # Test 4: Matematica
        print("\n➗ Test modulo matematico:")
        equation = "2+2"
        math = agent.solve_equation(equation)
        print(f"  ✓ Modulo math pronto")
        
        # Pulizia
        agent.shutdown()
        
        print("\n✅ Tutti i moduli specializzati sono operativi!")
        print("\nL'agente è pronto per:")
        print("  💻 Informatica e programmazione")
        print("  ✍️ Scrittura creativa")
        print("  📝 Revisione testi")
        print("  ➗ Matematica e analisi")
        
    except Exception as e:
        print(f"❌ Errore: {e}")
        return False
    
    return True

if __name__ == "__main__":
    quick_specialized_test()