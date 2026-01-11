import sys
import os

# Adiciona o diretório raiz (pai de src) ao sys.path para permitir imports absolutos como 'from src...'
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.ui.app import BankingBotApp

if __name__ == "__main__":
    app = BankingBotApp()
    app.mainloop()
