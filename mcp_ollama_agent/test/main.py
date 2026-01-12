#!/usr/bin/env python3
"""
Punto di ingresso principale per MCP-Ollama-Agent
"""

from cli import MCPCLI

def main():
    """Funzione principale"""
    cli = MCPCLI()
    cli.run()

if __name__ == "__main__":
    main()