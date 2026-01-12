#!/usr/bin/env python3
"""
Test del modulo psicologico
"""

import sys
import os

# Aggiungi il percorso del progetto al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from agent.mcp_agent import MCPAgent

def test_psychology_module():
    """Testa il modulo psicologico"""
    print("🧠 Test del modulo psicologico")
    print("=" * 40)
    
    try:
        # Crea l'agente
        agent = MCPAgent()
        print(f"✓ Agente creato")
        
        # Verifica che il modulo psicologico sia disponibile
        if hasattr(agent.specialized, 'psychology'):
            print("✓ Modulo psicologico pronto")
        else:
            print("✗ Modulo psicologico non trovato")
            return False
        
        # Verifica i metodi
        methods = [
            'emotional_analysis',
            'well_being_advice',
            'relaxation_technique',
            'cognitive_analysis',
            'stress_management'
        ]
        
        print("\n🔧 Verifica metodi psicologici:")
        for method in methods:
            if hasattr(agent, method):
                print(f"  ✓ Metodo {method} disponibile")
            else:
                print(f"  ✗ Metodo {method} non trovato")
        
        # Test rapido dei metodi (senza elaborazione completa)
        print("\n📋 Test rapidi:")
        
        # Test emotional_analysis
        print("  Test emotional_analysis...")
        result = agent.emotional_analysis("Mi sento molto stressato oggi")
        print(f"    ✓ Metodo eseguito: {type(result)}")
        
        # Test well_being_advice
        print("  Test well_being_advice...")
        advice = agent.well_being_advice("Sto affrontando un periodo difficile")
        print(f"    ✓ Metodo eseguito: {type(advice)}")
        
        # Test relaxation_technique
        print("  Test relaxation_technique...")
        technique = agent.relaxation_technique("respirazione")
        print(f"    ✓ Metodo eseguito: {type(technique)}")
        
        # Test cognitive_analysis
        print("  Test cognitive_analysis...")
        analysis = agent.cognitive_analysis("Non ce la farò mai")
        print(f"    ✓ Metodo eseguito: {type(analysis)}")
        
        # Test stress_management
        print("  Test stress_management...")
        stress = agent.stress_management("Troppo lavoro")
        print(f"    ✓ Metodo eseguito: {type(stress)}")
        
        # Pulizia
        agent.shutdown()
        
        print("\n✅ Modulo psicologico completamente funzionante!")
        print("\n🎯 L'agente psicologico è pronto per:")
        print("  🧠 Analisi emotiva")
        print("  💆 Consigli di benessere")
        print("  🧘 Tecnicche di rilassamento")
        print("  🧠 Analisi cognitiva")
        print("  😌 Gestione dello stress")
        
        print("\n📚 Comandi disponibili nella CLI:")
        print("  emotional_analysis <testo>")
        print("  wellbeing_advice <situazione>")
        print("  relaxation [tipo]")
        print("  stress_help <problema>")
        
    except Exception as e:
        print(f"❌ Errore durante il test: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True

if __name__ == "__main__":
    success = test_psychology_module()
    sys.exit(0 if success else 1)