import customtkinter as ctk
import threading
from src.ui.chat_interface import ChatInterface
from src.logic.data_manager import DataManager
from src.logic.ai_engine import AIEngine

class BankingBotApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Banking Bot Assistant")
        self.geometry("1100x700")

        # Configuração do Tema
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        # Inicializa Lógica
        self.data_manager = DataManager(data_dir=r"data")
        self.data_manager.load_all_data()
        
        self.ai = AIEngine(data_dir=r"data")
        
        self.current_mode = "gastos" # Padrão
        self.user_context = {} 

        # Layout Principal
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.create_sidebar()
        self.create_chat_area()

        # Simula login com um perfil para demonstração (pega o primeiro lista)
        if self.data_manager.perfis:
             self.user_context["user_profile"] = self.data_manager.perfis[0]
        self.user_context["products"] = self.data_manager.produtos

        self.welcome_message()

    def create_sidebar(self):
        self.sidebar = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_rowconfigure(4, weight=1)

        self.logo_label = ctk.CTkLabel(self.sidebar, text="Banking Bot", font=ctk.CTkFont(size=20, weight="bold"))
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))

        self.btn_gastos = ctk.CTkButton(self.sidebar, text="Alertas de Gastos", command=lambda: self.switch_mode("gastos"))
        self.btn_gastos.grid(row=1, column=0, padx=20, pady=10)

        self.btn_invest = ctk.CTkButton(self.sidebar, text="Consultoria Invest.", command=lambda: self.switch_mode("investimentos"))
        self.btn_invest.grid(row=2, column=0, padx=20, pady=10)

        self.btn_metas = ctk.CTkButton(self.sidebar, text="Planejamento de Metas", command=lambda: self.switch_mode("metas"))
        self.btn_metas.grid(row=3, column=0, padx=20, pady=10)
        
        self.profile_label = ctk.CTkLabel(self.sidebar, text=f"Perfil: {self.user_context.get('user_profile', {}).get('nome', 'Visitante')}", font=ctk.CTkFont(size=12))
        self.profile_label.grid(row=5, column=0, padx=20, pady=20)


    def create_chat_area(self):
        self.chat = ChatInterface(self, send_callback=self.handle_user_message)
        self.chat.grid(row=0, column=1, sticky="nsew")

    def switch_mode(self, mode):
        self.current_mode = mode
        self.chat.clear()
        
        mode_names = {
            "gastos": "Alertas de Gastos (Financial Controller)",
            "investimentos": "Consultoria de Investimentos (Robo-Advisor)",
            "metas": "Planejamento de Metas (Strategist)"
        }
        
        self.chat.add_message("Sistema", f"Modo alterado para: {mode_names.get(mode)}\nComo posso ajudar?")

    def welcome_message(self):
        self.chat.add_message("Sistema", "Bem-vindo ao Banking Bot Agentic.\nSelecione um modo no menu lateral para começar.")

    def handle_user_message(self, message):
        self.chat.set_loading_state(True)
        # Executa em thread para não travar a UI
        threading.Thread(target=self._get_ai_response, args=(message,), daemon=True).start()

    def _get_ai_response(self, message):
        try:
            response = self.ai.generate_response(self.current_mode, message, context=self.user_context)
            # Atualiza UI na thread principal
            self.chat.add_message("Bot", response)
        finally:
            self.chat.set_loading_state(False)
