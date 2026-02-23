#!/usr/bin/env python3
"""
Entry point for the TaxGPT financial chatbot.
Run with: python run_chatbot.py
Or with Streamlit UI: streamlit run run_chatbot.py --server.headless true
"""

import sys
from pathlib import Path

# Ensure project root is on path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from src.chatbot import Chatbot


def main_cli() -> None:
    """Simple REPL in the terminal."""
    print("TaxGPT — Financial data chatbot (vector + graph retrieval)")
    print("Data directory: data/ (transactions, accounts, financial_statements)")
    print("Type your question and press Enter. Type 'quit' or 'exit' to stop.\n")

    bot = Chatbot(rebuild_index=False)
    while True:
        try:
            q = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not q:
            continue
        if q.lower() in ("quit", "exit", "q"):
            break
        result = bot.ask(q)
        print("\nBot:", result["answer"])
        print()
    print("Goodbye.")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "ui":
        # Launch Streamlit
        import subprocess
        subprocess.run([
            sys.executable, "-m", "streamlit", "run",
            str(Path(__file__).parent / "app_ui.py"),
            "--server.headless", "true",
        ], check=True)
    else:
        main_cli()
