"""
MCP-Ollama-Agent - Agente multi-componente per l'interfaccia con modelli Ollama

Questo pacchetto fornisce un agente avanzato per l'interazione con modelli
linguistici locali tramite Ollama.
"""

from .agent.mcp_agent import MCPAgent
from .cli import MCPCLI

__version__ = "1.0.0"
__author__ = "MCP-Ollama-Agent"
__license__ = "MIT"

__all__ = ['MCPAgent', 'MCPCLI']