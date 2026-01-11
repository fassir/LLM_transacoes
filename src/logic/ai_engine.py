import requests
import json
import os

class AIEngine:
    def __init__(self, data_dir="data", model="llama3"):
        self.data_dir = data_dir
        self.model = model
        # Conexão direta com Ollama
        self.api_url = "http://localhost:11434/api/generate" 
        self.prompts = {}
        self.load_prompts()

    def load_prompts(self):
        """Carrega os arquivos de prompt do sistema."""
        files = {
            "gastos": "Alertas de gastos.txt",
            "investimentos": "Consultoria de Investimentos.txt",
            "metas": "Foco em planejamento de Metas.txt",
            "cruzamento": "cruzamento.txt"
        }
        
        for key, filename in files.items():
            path = os.path.join(self.data_dir, filename)
            try:
                with open(path, 'r', encoding='utf-8') as f:
                    self.prompts[key] = f.read()
            except Exception as e:
                print(f"Erro ao carregar prompt {filename}: {e}")
                self.prompts[key] = "Erro ao carregar prompt."

    def generate_response(self, mode, user_input, context=None):
        """
        Gera resposta enviando diretamente para o Ollama.
        """
        
        system_prompt = self.prompts.get(mode, "")
        
        # Injeção de Contexto Específico
        if mode == "investimentos" and context:
            cruzamento_rules = self.prompts.get("cruzamento", "")
            profile_str = json.dumps(context.get("user_profile", {}), indent=2, ensure_ascii=False)
            products_str = json.dumps(context.get("products", []), indent=2, ensure_ascii=False)
            
            system_prompt += f"\n\n{cruzamento_rules}\n"
            system_prompt += f"\n\n# DADOS ATUAIS\nUSER_PROFILE: {profile_str}\nPRODUCT_DB: {products_str}\n"

        full_prompt = f"{system_prompt}\n\nUsuário: {user_input}"
        
        payload = {
            "model": self.model,
            "prompt": full_prompt,
            "stream": False
        }

        try:
            # Envia diretamente para OLLAMA
            response = requests.post(self.api_url, json=payload)
            response.raise_for_status()
            
            data = response.json()
            return data.get("response", "Erro: Campo 'response' vazio do Ollama.")
            
        except requests.exceptions.ConnectionError:
            return "Erro: Não foi possível conectar ao Ollama (http://localhost:11434). Verifique se o serviço está rodando (`ollama serve`)."
        except Exception as e:
            return f"Erro na comunicação com Ollama: {str(e)}"

if __name__ == "__main__":
    ai = AIEngine(data_dir=r"d:\codes\LLM_transacoes\data")
    print("Testando conexão (Gastos)...")
    res = ai.generate_response("gastos", "Quero comprar uma TV de 5000 reais")
    print(res)
