import requests
import json
from typing import Dict, List, Optional, Union
import time

class OllamaInterface:
    """Interfaccia avanzata per la comunicazione con Ollama"""
    
    def __init__(self, base_url: str = "http://localhost:11434", timeout: int = 30):
        self.base_url = base_url
        self.timeout = timeout
        self.session = requests.Session()
        
    def generate(
        self,
        model: str,
        prompt: str,
        options: Optional[Dict] = None,
        stream: bool = False,
        keep_alive: Optional[int] = None
    ) -> Union[Dict, None]:
        """
        Genera una risposta dal modello Ollama
        
        Args:
            model: Nome del modello
            prompt: Testo di input
            options: Parametri di generazione
            stream: Se True, restituisce un generatore per lo streaming
            keep_alive: Durata in minuti per mantenere il modello in memoria
            
        Returns:
            Risposta del modello o None in caso di errore
        """
        url = f"{self.base_url}/api/generate"
        data = {
            "model": model,
            "prompt": prompt,
            "stream": stream,
            "options": options or {},
            "keep_alive": keep_alive or "5m"
        }
        
        try:
            if stream:
                response = self.session.post(url, json=data, stream=True, timeout=self.timeout)
                response.raise_for_status()
                return self._handle_stream(response)
            else:
                response = self.session.post(url, json=data, timeout=self.timeout)
                response.raise_for_status()
                return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Errore nella connessione a Ollama: {e}")
            return None
    
    def _handle_stream(self, response) -> str:
        """Gestisce lo streaming della risposta"""
        full_response = ""
        for line in response.iter_lines():
            if line:
                try:
                    json_response = json.loads(line)
                    if 'response' in json_response:
                        full_response += json_response['response']
                        yield json_response['response']
                    if json_response.get('done', False):
                        break
                except json.JSONDecodeError:
                    continue
        
        return full_response
    
    def list_models(self) -> List[Dict]:
        """Elenca tutti i modelli disponibili"""
        url = f"{self.base_url}/api/tags"
        try:
            response = self.session.get(url, timeout=self.timeout)
            response.raise_for_status()
            return response.json().get("models", [])
        except requests.exceptions.RequestException as e:
            print(f"Errore nel recupero dei modelli: {e}")
            return []
    
    def get_model_info(self, model_name: str) -> Optional[Dict]:
        """Recupera informazioni dettagliate su un modello specifico"""
        models = self.list_models()
        for model in models:
            if model["name"] == model_name:
                return model
        return None
    
    def show_model(self, model_name: str) -> bool:
        """Mostra informazioni su un modello"""
        url = f"{self.base_url}/api/show"
        data = {"name": model_name}
        try:
            response = self.session.post(url, json=data, timeout=self.timeout)
            response.raise_for_status()
            return True
        except requests.exceptions.RequestException as e:
            print(f"Errore nel caricamento del modello: {e}")
            return False
    
    def create_embedding(self, model: str, prompt: str) -> Optional[Dict]:
        """Crea un embedding dal testo"""
        url = f"{self.base_url}/api/embeddings"
        data = {
            "model": model,
            "prompt": prompt
        }
        try:
            response = self.session.post(url, json=data, timeout=self.timeout)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Errore nella creazione dell'embedding: {e}")
            return None