// Funzione per inviare messaggi alla chat
function sendMessage() {
    const input = document.getElementById('chat-input');
    const message = input.value.trim();
    
    if (!message) return;
    
    // Aggiungi il messaggio dell'utente
    addMessage('user', message);
    input.value = '';
    
    // Mostra il caricamento
    const loadingId = addLoadingMessage();
    
    // Ottieni le impostazioni
    const useMemory = document.getElementById('memory-check').checked;
    
    // Invia la richiesta
    fetch('/chat', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            prompt: message,
            use_memory: useMemory
        })
    })
    .then(response => response.json())
    .then(data => {
        // Rimuovi il messaggio di caricamento
        removeMessage(loadingId);
        
        if (data.error) {
            addMessage('agent', `Errore: ${data.error}`);
        } else {
            addMessage('agent', data.response);
        }
        
        // Scorri in basso
        scrollToBottom('chat-container');
    })
    .catch(error => {
        removeMessage(loadingId);
        addMessage('agent', `Errore: ${error.message}`);
        scrollToBottom('chat-container');
    });
}

// Funzione per aggiungere messaggi
function addMessage(sender, text) {
    const container = document.getElementById('chat-container');
    const messageDiv = document.createElement('div');
    
    messageDiv.className = `message ${sender}-message`;
    messageDiv.innerHTML = `<p>${escapeHtml(text)}</p>`;
    
    container.appendChild(messageDiv);
    scrollToBottom('chat-container');
    
    return messageDiv.id = `msg-${Date.now()}`;
}

// Funzione per aggiungere messaggio di caricamento
function addLoadingMessage() {
    const container = document.getElementById('chat-container');
    const messageDiv = document.createElement('div');
    
    messageDiv.className = 'message agent-message';
    messageDiv.id = `loading-${Date.now()}`;
    messageDiv.innerHTML = '<div class="loading"></div> Sto pensando...';
    
    container.appendChild(messageDiv);
    scrollToBottom('chat-container');
    
    return messageDiv.id;
}

// Funzione per rimuovere un messaggio
function removeMessage(messageId) {
    const message = document.getElementById(messageId);
    if (message) {
        message.remove();
    }
}

// Funzione per scorrere in basso
function scrollToBottom(containerId) {
    const container = document.getElementById(containerId);
    container.scrollTop = container.scrollHeight;
}

// Funzione per analizzare il codice
function analyzeCode() {
    const code = document.getElementById('code-input').value;
    const language = document.getElementById('language-select').value;
    const resultDiv = document.getElementById('code-result');
    
    if (!code.trim()) {
        resultDiv.innerHTML = '<div class="alert alert-warning">Inserisci del codice da analizzare.</div>';
        return;
    }
    
    resultDiv.innerHTML = '<div class="text-center"><div class="loading"></div> Analisi in corso...</div>';
    
    fetch('/code/analyze', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            code: code,
            language: language
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            resultDiv.innerHTML = `<div class="alert alert-danger">Errore: ${data.error}</div>`;
        } else {
            displayCodeResult(data);
        }
    })
    .catch(error => {
        resultDiv.innerHTML = `<div class="alert alert-danger">Errore: ${error.message}</div>`;
    });
}

// Funzione per visualizzare i risultati dell'analisi del codice
function displayCodeResult(data) {
    const resultDiv = document.getElementById('code-result');
    const previewDiv = document.getElementById('code-preview');
    const previewContent = document.getElementById('code-preview-content');
    
    // Nascondi l'anteprima
    previewDiv.style.display = 'none';
    
    if (data.analysis) {
        resultDiv.innerHTML = `
            <h5>Analisi del Codice</h5>
            <div class="card mb-2">
                <div class="card-body">
                    <pre>${escapeHtml(data.analysis)}</pre>
                </div>
            </div>
        `;
    } else if (data.error) {
        resultDiv.innerHTML = `<div class="alert alert-danger">${data.error}</div>`;
    } else {
        resultDiv.innerHTML = '<div class="alert alert-info">Nessun risultato disponibile.</div>';
    }
    
    // Mostra l'anteprima del codice se disponibile
    if (data.formatted_code) {
        previewDiv.style.display = 'block';
        previewContent.innerHTML = data.formatted_code;
    }
}

// Funzione per generare una storia
function generateStory() {
    const prompt = document.getElementById('story-prompt').value;
    const style = document.getElementById('story-style').value;
    const length = document.getElementById('story-length').value;
    const resultDiv = document.getElementById('story-result');
    
    if (!prompt.trim()) {
        resultDiv.innerHTML = '<div class="alert alert-warning">Inserisci un prompt per la storia.</div>';
        return;
    }
    
    resultDiv.innerHTML = '<div class="text-center"><div class="loading"></div> Generazione in corso...</div>';
    
    fetch('/creative/story', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            prompt: prompt,
            style: style,
            length: length
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            resultDiv.innerHTML = `<div class="alert alert-danger">Errore: ${data.error}</div>`;
        } else {
            resultDiv.innerHTML = `
                <h5>${prompt}</h5>
                <p>${escapeHtml(data.story)}</p>
            `;
        }
    })
    .catch(error => {
        resultDiv.innerHTML = `<div class="alert alert-danger">Errore: ${error.message}</div>`;
    });
}

// Funzione per controllare la grammatica
function checkGrammar() {
    const text = document.getElementById('text-input').value;
    const resultDiv = document.getElementById('text-result');
    
    if (!text.trim()) {
        resultDiv.innerHTML = '<div class="alert alert-warning">Inserisci del testo da analizzare.</div>';
        return;
    }
    
    resultDiv.innerHTML = '<div class="text-center"><div class="loading"></div> Analisi in corso...</div>';
    
    fetch('/text/grammar', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            text: text
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            resultDiv.innerHTML = `<div class="alert alert-danger">Errore: ${data.error}</div>`;
        } else {
            displayTextResult(data);
        }
    })
    .catch(error => {
        resultDiv.innerHTML = `<div class="alert alert-danger">Errore: ${error.message}</div>`;
    });
}

// Funzione per visualizzare i risultati del controllo grammaticale
function displayTextResult(data) {
    const resultDiv = document.getElementById('text-result');
    
    if (data.analysis) {
        resultDiv.innerHTML = `
            <h5>Analisi Grammaticale</h5>
            <div class="card mb-2">
                <div class="card-body">
                    ${escapeHtml(data.analysis)}
                </div>
            </div>
        `;
    } else if (data.error) {
        resultDiv.innerHTML = `<div class="alert alert-danger">${data.error}</div>`;
    } else {
        resultDiv.innerHTML = '<div class="alert alert-info">Nessun risultato disponibile.</div>';
    }
}

// Funzione per risolvere equazioni matematiche
function solveMath() {
    const equation = document.getElementById('math-input').value;
    const resultDiv = document.getElementById('math-result');
    const stepsDiv = document.getElementById('math-steps');
    const graphDiv = document.getElementById('math-graph');
    const stepsContent = document.getElementById('math-steps-content');
    const graphContent = document.getElementById('math-graph-content');
    
    // Nascondi sezioni aggiuntive
    stepsDiv.style.display = 'none';
    graphDiv.style.display = 'none';
    
    if (!equation.trim()) {
        resultDiv.innerHTML = '<div class="alert alert-warning">Inserisci un\'equazione da risolvere.</div>';
        return;
    }
    
    resultDiv.innerHTML = '<div class="text-center"><div class="loading"></div> Risoluzione in corso...</div>';
    
    fetch('/math/solve', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            equation: equation
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            resultDiv.innerHTML = `<div class="alert alert-danger">Errore: ${data.error}</div>`;
        } else {
            // Visualizza la soluzione
            let solutionHtml = `<h5>Soluzione</h5>`;
            
            if (data.soluzione) {
                solutionHtml += `
                <div class="card mb-3">
                    <div class="card-body">
                        <strong>Risposta:</strong> ${escapeHtml(data.soluzione)}
                    </div>
                </div>`;
            }
            
            // Visualizza i passaggi se disponibili
            if (data.passaggi && data.passaggi.length > 0) {
                stepsDiv.style.display = 'block';
                let stepsHtml = '<ol class="mb-0">';
                data.passaggi.forEach(step => {
                    stepsHtml += `<li>${escapeHtml(step)}</li>`;
                });
                stepsHtml += '</ol>';
                stepsContent.innerHTML = stepsHtml;
            }
            
            // Visualizza il grafico se disponibile
            if (data.grafico) {
                graphDiv.style.display = 'block';
                graphContent.textContent = data.grafico;
            }
            
            // Aggiungi spiegazione e verifica
            if (data.spiegazione) {
                solutionHtml += `
                <div class="card mb-3">
                    <div class="card-body">
                        <strong>Spiegazione:</strong> ${escapeHtml(data.spiegazione)}
                    </div>
                </div>`;
            }
            
            if (data.verifica) {
                solutionHtml += `
                <div class="card">
                    <div class="card-body">
                        <strong>Verifica:</strong> ${escapeHtml(data.verifica)}
                    </div>
                </div>`;
            }
            
            resultDiv.innerHTML = solutionHtml;
        }
    })
    .catch(error => {
        resultDiv.innerHTML = `<div class="alert alert-danger">Errore: ${error.message}</div>`;
    });
}

// Funzione per l'analisi emotiva
function analyzeEmotion() {
    const text = document.getElementById('emotion-input').value;
    const resultDiv = document.getElementById('psychology-result');
    
    if (!text.trim()) {
        resultDiv.innerHTML = '<div class="alert alert-warning">Descrivi come ti senti.</div>';
        return;
    }
    
    resultDiv.innerHTML = '<div class="text-center"><div class="loading"></div> Analisi in corso...</div>';
    
    fetch('/psychology/emotion', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            text: text
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            resultDiv.innerHTML = `<div class="alert alert-danger">Errore: ${data.error}</div>`;
        } else {
            displayPsychologyResult(data);
        }
    })
    .catch(error => {
        resultDiv.innerHTML = `<div class="alert alert-danger">Errore: ${error.message}</div>`;
    });
}

// Funzione per ottenere consigli di benessere
function getWellbeingAdvice() {
    const situation = document.getElementById('wellbeing-input').value;
    const mood = document.getElementById('mood-select').value;
    const resultDiv = document.getElementById('psychology-result');
    
    if (!situation.trim()) {
        resultDiv.innerHTML = '<div class="alert alert-warning">Descrivi la tua situazione.</div>';
        return;
    }
    
    resultDiv.innerHTML = '<div class="text-center"><div class="loading"></div> Generazione consigli...</div>';
    
    fetch('/psychology/advice', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            situation: situation,
            mood: mood
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            resultDiv.innerHTML = `<div class="alert alert-danger">Errore: ${data.error}</div>`;
        } else {
            resultDiv.innerHTML = `
                <h5>Consigli di Benessere</h5>
                <div class="card">
                    <div class="card-body">
                        ${escapeHtml(data.advice)}
                    </div>
                </div>
            `;
        }
    })
    .catch(error => {
        resultDiv.innerHTML = `<div class="alert alert-danger">Errore: ${error.message}</div>`;
    });
}

// Funzione per visualizzare i risultati psicologici
function displayPsychologyResult(data) {
    const resultDiv = document.getElementById('psychology-result');
    
    if (data.analysis) {
        resultDiv.innerHTML = `
            <h5>Analisi Emotiva</h5>
            <div class="card">
                <div class="card-body">
                    ${escapeHtml(data.analysis)}
                </div>
            </div>
        `;
    } else if (data.error) {
        resultDiv.innerHTML = `<div class="alert alert-danger">${data.error}</div>`;
    } else {
        resultDiv.innerHTML = '<div class="alert alert-info">Nessun risultato disponibile.</div>';
    }
}

// Funzione per le scorciatoie matematiche
function quickMath(type) {
    const input = document.getElementById('math-input');
    const examples = {
        'quadratica': 'x² - 5x + 6 = 0',
        'lineare': '2x + 3 = 7',
        'sistemi': '2x + y = 5\nx - y = 1',
        'trigonometria': 'sin(x) = 0.5',
        'derivata': 'f(x) = x² + 3x - 2',
        'integrale': '∫(2x + 1) dx',
        'limite': 'lim(x→2) (x² - 4)/(x - 2)',
        'matrici': '[[1,2],[3,4]] * [[5,6],[7,8]]'
    };
    
    input.value = examples[type] || '';
    
    // Mostra notifica
    const container = document.getElementById('math-result');
    container.innerHTML = `<div class="alert alert-info">
        <i class="fas fa-lightbulb me-2"></i> Esempio di ${type} caricato. Modifica se necessario.
    </div>`;
}

// Funzione per mostrare aiuto
function showHelp() {
    const container = document.getElementById('chat-container');
    const helpMessage = document.createElement('div');
    helpMessage.className = 'message agent-message';
    helpMessage.innerHTML = `
        <p><strong>💡 Suggerimenti per l'uso:</strong></p>
        <ul>
            <li><strong>Chat:</strong> Prova "Ciao!" o "Qual è la capitale della Francia?"</li>
            <li><strong>Codice:</strong> Inserisci del codice Python o JavaScript per l'analisi</li>
            <li><strong>Storie:</strong> Usa "Un eroe in un mondo fantastico" per generare una storia</li>
            <li><strong>Testi:</strong> Inserisci un testo per il controllo grammaticale</li>
            <li><strong>Matematica:</strong> Prova "x² - 4 = 0" o usa le scorciatoie</li>
            <li><strong>Psicologia:</strong> Descrivi come ti senti per un'analisi emotiva</li>
        </ul>
        <p><em>Clicca su una sezione della sidebar per funzionalità specifiche!</em></p>
    `;
    container.appendChild(helpMessage);
    scrollToBottom('chat-container');
}

// Funzione per escape HTML
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// Funzione per toggle dark mode
function toggleDarkMode() {
    document.body.classList.toggle('dark-mode');
    const button = document.querySelector('button[onclick="toggleDarkMode()"]');
    const icon = button.querySelector('i');

    if (document.body.classList.contains('dark-mode')) {
        icon.className = 'fas fa-sun';
        button.innerHTML = '<i class="fas fa-sun me-2"></i> Light Mode';
        localStorage.setItem('darkMode', 'enabled');
    } else {
        icon.className = 'fas fa-moon';
        button.innerHTML = '<i class="fas fa-moon me-2"></i> Dark Mode';
        localStorage.setItem('darkMode', 'disabled');
    }
}

// Funzione per caricare i modelli
function loadModels() {
    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), 5000); // 5 secondi timeout

    fetch('/models', {
        signal: controller.signal
    })
        .then(response => {
            clearTimeout(timeoutId);
            return response.json();
        })
        .then(data => {
            const select = document.getElementById('model-select');
            select.innerHTML = '<option value="">Seleziona un modello</option>';
            if (data.models && data.models.length > 0) {
                data.models.forEach(model => {
                    const option = document.createElement('option');
                    option.value = model;
                    option.textContent = model;
                    select.appendChild(option);
                });
            } else {
                select.innerHTML = '<option value="">Nessun modello disponibile</option>';
            }
        })
        .catch(error => {
            clearTimeout(timeoutId);
            console.error('Errore nel caricamento dei modelli:', error);
            const select = document.getElementById('model-select');
            select.innerHTML = '<option value="">Errore caricamento modelli</option>';
        });
}

// Funzione per cambiare modello
function changeModel() {
    const select = document.getElementById('model-select');
    const selectedModel = select.value;
    if (selectedModel) {
        fetch('/section/set', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                section: 'chat',
                model: selectedModel
            })
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                console.log(`Modello cambiato a: ${selectedModel}`);
            } else {
                console.error('Errore nel cambio modello:', data.error);
            }
        })
        .catch(error => {
            console.error('Errore nella richiesta:', error);
        });
    }
}

// Carica la preferenza dark mode e i modelli al caricamento della pagina
document.addEventListener('DOMContentLoaded', function() {
    // Carica i modelli
    loadModels();

    // Gestisci dark mode
    const darkMode = localStorage.getItem('darkMode');
    if (darkMode === 'enabled') {
        document.body.classList.add('dark-mode');
        const button = document.querySelector('button[onclick="toggleDarkMode()"]');
        if (button) {
            button.innerHTML = '<i class="fas fa-sun me-2"></i> Light Mode';
        }
    }
});