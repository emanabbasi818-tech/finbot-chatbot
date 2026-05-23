"""
cli_chatbot.py
--------------
Command-line interface for the Financial Analysis Chatbot.
No web browser or Flask required — runs entirely in your terminal.

Usage:
    python cli_chatbot.py
"""

from chatbot_logic import simple_chatbot

BANNER = """
╔══════════════════════════════════════════════════════╗
║         💹  FINANCIAL ANALYSIS CHATBOT  💹           ║
║   Microsoft · Tesla · Apple  |  FY2022 – FY2024     ║
║         Source: SEC EDGAR 10-K Filings               ║
╚══════════════════════════════════════════════════════╝
Type your question and press Enter.  Type 'quit' to exit.
Type 'help' to see example questions.
"""

def strip_md(text: str) -> str:
    """Remove basic markdown for terminal output."""
    import re
    text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)
    text = re.sub(r'\*(.+?)\*',     r'\1', text)
    text = re.sub(r'`(.+?)`',       r'\1', text)
    return text


def main():
    print(BANNER)
    while True:
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\nGoodbye! 👋")
            break

        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit", "bye"):
            print("\nGoodbye! 👋")
            break

        response = simple_chatbot(user_input)
        print(f"\nFinBOT:\n{strip_md(response)}\n")
        print("─" * 54)


if __name__ == "__main__":
    main()
