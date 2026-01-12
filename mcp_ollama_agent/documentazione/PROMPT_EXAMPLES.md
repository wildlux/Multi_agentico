# 📋 Esempi di Prompt per MCP-Ollama-Agent

Questo documento contiene esempi di prompt per testare e utilizzare tutti i moduli dell'agente MCP.

## 💬 Chat Generale

### Domande Generali
- `Ciao, come stai?`
- `Qual è la capitale della Francia?`
- `Puoi spiegarmi cosa è l'intelligenza artificiale?`

### Richieste di Informazioni
- `Quali sono le ultime notizie sulla tecnologia?`
- `Puoi consigliarmi un libro di fantascienza?`
- `Come posso imparare a programmare in Python?`

### Compiti Complessi
- `Scrivi un riassunto di 200 parole sull'energia rinnovabile`
- `Crea un piano di studio settimanale per imparare l'inglese`
- `Analizza i pro e i contro del lavoro da remoto`

## 💻 Programmazione

### Analisi del Codice

#### Python
```python
def calculate_factorial(n):
    if n == 0:
        return 1
    else:
        return n * calculate_factorial(n-1)
```

#### JavaScript
```javascript
function findMax(arr) {
    let max = arr[0];
    for (let i = 1; i < arr.length; i++) {
        if (arr[i] > max) {
            max = arr[i];
        }
    }
    return max;
}
```

#### Codice con Errori
```python
def divide(a, b):
    return a / b
```

### Generazione di Documentazione

#### Funzione Python
```python
def calculate_area(radius):
    """Calcola l'area di un cerchio"""
    return 3.14 * radius * radius
```

#### Richiesta di Esempi
```
Fornisci 3 esempi d'uso per la funzione filter() in Python
```

## ✍️ Scrittura Creativa

### Generazione di Storie

#### Fantasy
```
Scrivi una storia fantasy breve su un cavaliere che deve salvare un regno da un drago maledetto
```

#### Fantascienza
```
Crea una storia di fantascienza ambientata su Marte nel 2150
```

#### Realismo
```
Scrivi un racconto realista su un'insegnante che cambia la vita dei suoi studenti
```

#### Horror
```
Genera una storia horror breve su una casa infestata
```

### Creazione di Personaggi

#### Guerriero Elfo
```
Crea un personaggio dettagliato per un guerriero elfo in un mondo fantasy
```

#### Detective Moderno
```
Descrivi un detective privato in una città moderna
```

#### Soldato Storico
```
Crea un personaggio basato su un soldato della seconda guerra mondiale
```

## 📝 Revisione Testi

### Controllo Grammaticale

#### Testo Semplice
```
Mi piace molto studiare la matematica perché è molto interessante e utile per il futuro.
```

#### Testo Complesso
```
Nonostante le difficoltà incontrate durante il progetto, il team è riuscito a completare il lavoro in tempo.
```

#### Testo Tecnico
```
L'algoritmo di machine learning ha dimostrato una accuratezza del 95% nel dataset di test.
```

### Analisi dello Stile

#### Testo Letterario
```
Il sole tramontava dietro le montagne, tingendo il cielo di sfumature arancioni e rosse.
```

#### Testo Tecnico
```
Il protocollo TCP/IP garantisce una comunicazione affidabile tra dispositivi in rete.
```

#### Testo Giornalistico
```
Il nuovo studio rivela dati preoccupanti sulla situazione ambientale globale.
```

## ➗ Matematica

### Risoluzione di Equazioni

#### Lineari
```
Risolvi: 2x + 5 = 15
```

#### Quadratiche
```
Risolvi: x² - 4x + 4 = 0
```

#### Quadratica senza soluzioni reali
```
Risolvi: x² - x + 2 = 0
```

#### Quadratica con grafico
```
Risolvi con grafico: y = x² - 5x + 6
```

#### Sistemi di Equazioni
```
Risolvi il sistema:
2x + y = 5
x - y = 1
```

#### Trigonometriche
```
Risolvi: sin(x) = 0.5
```

#### Con Grafico
```
Risolvi con grafico: y = x^2 - 4x + 3
```

#### Passaggi Dettagliati
```
Risolvi con tutti i passaggi: (x+2)(x-3) = 0
```

### Spiegazioni di Concetti

#### Numeri Primi
```
Spiegami cosa sono i numeri primi
```

#### Fattorizzazione
```
Spiegami come funziona la fattorizzazione di polinomi
```

#### Derivate
```
Spiegami il concetto di derivata in analisi matematica
```

#### Teorema di Pitagora
```
Spiegami il teorema di Pitagora con esempi pratici
```

## 🧠 Psicologia

### Analisi Emotiva

#### Stress da Lavoro
```
Mi sento molto stressato ultimamente a causa del lavoro
```

#### Difficoltà Decisionali
```
Non riesco a prendere una decisione importante e questo mi crea ansia
```

#### Problemi di Comunicazione
```
Ho difficoltà a comunicare con il mio partner e questo mi rende triste
```

### Consigli di Benessere

#### Gestione dello Stress
```
Sto affrontando un periodo molto stressante al lavoro
```

#### Gestione dell'Ansia
```
Ho ansia per un esame importante che devo sostenere
```

#### Miglioramento dell'Umore
```
Mi sento giù di morale e non riesco a trovare motivazione
```

## ⚡ Scorciatoie Matematiche

### Scuola Superiore

#### Algebra
- **Equazione lineare**: `2x + 3 = 7`
- **Sistema lineare**: `2x + y = 5; x - y = 1`
- **Equazione quadratica**: `x² - 5x + 6 = 0`
- **Scomposizione**: `x² - 9 = 0`

#### Geometria
- **Teorema di Pitagora**: `In un triangolo con lati 3 e 4, trova l'ipotenusa`
- **Aree e perimetri**: `Calcola area e perimetro di un cerchio con raggio 5`
- **Geometria analitica**: `Trova la distanza tra (1,2) e (4,6)`

#### Trigonometria
- **Equazioni trigonometriche**: `sin(x) = 0.5`
- **Identità trigonometriche**: `Dimostra che sin²x + cos²x = 1`
- **Triangoli rettangoli**: `In un triangolo con angolo 30°, lato opposto 5, trova ipotenusa`

### Università

#### Calcolo
- **Derivate**: `f(x) = x² + 3x - 2`
- **Integrali**: `∫(2x + 1) dx`
- **Limiti**: `lim(x→2) (x² - 4)/(x - 2)`
- **Serie**: `Somma della serie 1 + 1/2 + 1/4 + 1/8 + ...`

#### Algebra Lineare
- **Matrici**: `[[1,2],[3,4]] * [[5,6],[7,8]]`
- **Determinanti**: `det([[a,b],[c,d]])`
- **Sistemi lineari**: `Risolvi: 2x + y + z = 5; x - y = 1; 3x + 2z = 8`

#### Analisi Matematica
- **Funzioni**: `Analizza f(x) = x³ - 3x² + 2x`
- **Ottimizzazione**: `Trova i massimi e minimi di f(x) = x² - 4x + 5`
- **Equazioni differenziali**: `Risolvi y' + 2y = 0`

## 🎯 Utilizzo dei Prompt

### Nella CLI
```bash
# Chat generale
Tu: Qual è la capitale della Francia?

# Analisi del codice
Tu: /code_analyze "def sum(a, b): return a + b"

# Generazione storia
Tu: /generate_story "Un eroe in un mondo fantastico"

# Controllo grammaticale
Tu: /grammar_check "Mi piace studiare la matematica"

# Risoluzione matematica
Tu: /solve_math "x^2 - 4 = 0"

# Analisi emotiva
Tu: /emotional_analysis "Mi sento stressato"
```

### Nell'Interfaccia Web
1. Seleziona la sezione appropriata dalla sidebar
2. Inserisci il prompt nel campo di testo
3. Clicca sul pulsante di invio
4. Visualizza i risultati nell'area dedicata

## 📚 Suggerimenti per Prompt Efficaci

1. **Sii specifico**: Più dettagli fornisci, migliori saranno i risultati
2. **Sii chiaro**: Usa un linguaggio semplice e diretto
3. **Fornisci contesto**: Spiega la situazione o il problema
4. **Sii paziente**: Per compiti complessi, l'agente potrebbe impiegare più tempo
5. **Sperimenta**: Prova diversi approcci per ottenere i migliori risultati

---

**Buon divertimento con l'agente MCP!** 🚀