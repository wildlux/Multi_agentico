"""
Applicazione web Flask per MCP-Ollama-Agent
"""

import os
import sys
import json
from flask import Flask, render_template, request, jsonify

# Aggiungi il percorso del progetto al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/..')

from agent.mcp_agent import MCPAgent

# Crea l'agente (singleton) con percorso assoluto alla configurazione
import os
config_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'config', 'config.yaml')
agent = MCPAgent(config_path)

app = Flask(__name__)
app.config['SECRET_KEY'] = 'mcp-ollama-secret-key'

@app.route('/')
def index():
    """Pagina principale"""
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """Endpoint per la chat con l'agente"""
    data = request.get_json()
    prompt = data.get('prompt', '')
    use_memory = data.get('use_memory', True)
    
    if not prompt:
        return jsonify({'error': 'Nessun prompt fornito'}), 400
    
    try:
        response = agent.think(prompt, use_memory=use_memory)
        return jsonify({'response': response})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/code/analyze', methods=['POST'])
def analyze_code():
    """Analisi del codice con colorazione sintattica"""
    data = request.get_json()
    code = data.get('code', '')
    language = data.get('language', 'python')
    
    try:
        result = agent.analyze_code(code, language)
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/creative/story', methods=['POST'])
def generate_story():
    """Generazione di storie"""
    data = request.get_json()
    prompt = data.get('prompt', '')
    style = data.get('style', 'realistico')
    length = data.get('length', 'medio')
    
    try:
        story = agent.generate_story(prompt, style, length)
        return jsonify({'story': story})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/text/grammar', methods=['POST'])
def check_grammar():
    """Controllo grammaticale"""
    data = request.get_json()
    text = data.get('text', '')
    
    try:
        result = agent.grammar_check(text)
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/math/solve', methods=['POST'])
def solve_math():
    """Risoluzione di equazioni"""
    data = request.get_json()
    equation = data.get('equation', '')
    
    try:
        result = agent.solve_equation(equation)
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/psychology/emotion', methods=['POST'])
def emotional_analysis():
    """Analisi emotiva"""
    data = request.get_json()
    text = data.get('text', '')
    
    try:
        result = agent.emotional_analysis(text)
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/psychology/advice', methods=['POST'])
def wellbeing_advice():
    """Consigli di benessere"""
    data = request.get_json()
    situation = data.get('situation', '')
    mood = data.get('mood', 'neutro')
    
    try:
        advice = agent.well_being_advice(situation, mood)
        return jsonify({'advice': advice})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/status')
def get_status():
    """Restituisce lo stato dell'agente"""
    try:
        status = agent.get_status()
        return jsonify(status)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/models')
def get_models():
    """Restituisce i modelli disponibili"""
    try:
        models = agent.get_available_models()
        return jsonify({'models': models})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/section/set', methods=['POST'])
def set_section():
    """Imposta la sezione corrente e il modello ottimale"""
    data = request.get_json()
    section = data.get('section', 'chat')
    
    try:
        result = agent.set_section(section)
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/section/status')
def get_section_status():
    """Restituisce lo stato corrente della sezione"""
    try:
        status = agent.get_status()
        return jsonify({
            'section': status['current_section'],
            'model': status['current_model'],
            'mappings': agent.model_mapper.get_all_mappings()
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/math/shortcuts')
def get_math_shortcuts():
    """Restituisce le scorciatoie matematiche"""
    try:
        shortcuts = {
            'scuola': {
                'algebra': ['2x + 3 = 7', 'x² - 5x + 6 = 0', '2x + y = 5\nx - y = 1'],
                'geometria': ['Teorema di Pitagora con lati 3 e 4', 'Area cerchio raggio 5'],
                'trigonometria': ['sin(x) = 0.5']
            },
            'universita': {
                'calcolo': ['f(x) = x² + 3x - 2', '∫(2x + 1) dx', 'lim(x→2) (x² - 4)/(x - 2)'],
                'algebra_lineare': ['[[1,2],[3,4]] * [[5,6],[7,8]]'],
                'analisi': ['Analizza f(x) = x³ - 3x² + 2x']
            }
        }
        return jsonify({'shortcuts': shortcuts})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("Avvio dell'applicazione web MCP-Ollama-Agent...")
    print("L'applicazione sarà disponibile all'indirizzo: http://localhost:5000")
    
    # Chiedi se aprire il browser
    try:
        import webbrowser
        import time
        print("\nPremi Invio per aprire il browser automaticamente o aspetta 10 secondi...")
        try:
            input()  # Aspetta che l'utente prema Invio
            time.sleep(1)  # Aspetta che il server sia pronto
            webbrowser.open('http://localhost:5000')
            print("Browser aperto!")
        except:
            print("\nAvvio del server senza aprire il browser...")
    except ImportError:
        print("\nImpossibile aprire il browser automaticamente (webbrowser non disponibile)")
    
    app.run(debug=True, host='0.0.0.0', port=5000)