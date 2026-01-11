import pandas as pd
import json
import os

class DataManager:
    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        self.transacoes = pd.DataFrame()
        self.produtos = []
        self.perfis = []
        self.historico = pd.DataFrame()

    def load_all_data(self):
        """Carrega todos os dados dos arquivos."""
        self.load_transacoes()
        self.load_produtos()
        self.load_perfis()
        self.load_historico()

    def load_transacoes(self):
        path = os.path.join(self.data_dir, "transacoes.csv")
        try:
            self.transacoes = pd.read_csv(path)
            # Remove linhas em branco se houver
            self.transacoes.dropna(how='all', inplace=True)
        except Exception as e:
            print(f"Erro ao carregar transacoes.csv: {e}")

    def load_historico(self):
        path = os.path.join(self.data_dir, "historico.csv")
        try:
            self.historico = pd.read_csv(path)
        except Exception as e:
            print(f"Erro ao carregar historico.csv: {e}")

    def load_produtos(self):
        path = os.path.join(self.data_dir, "produtos financeiros.json")
        try:
            with open(path, 'r', encoding='utf-8') as f:
                self.produtos = json.load(f)
        except Exception as e:
            print(f"Erro ao carregar produtos financeiros.json: {e}")

    def load_perfis(self):
        path = os.path.join(self.data_dir, "perfilDeInvestidor.json")
        try:
            with open(path, 'r', encoding='utf-8') as f:
                self.perfis = json.load(f)
        except Exception as e:
            print(f"Erro ao carregar perfilDeInvestidor.json: {e}")

    def get_summary(self):
        """Retorna um resumo dos dados carregados."""
        return {
            "transacoes_count": len(self.transacoes),
            "produtos_count": len(self.produtos),
            "perfis_count": len(self.perfis),
            "cols_transacoes": list(self.transacoes.columns)
        }

    def get_client_profile_by_name(self, name_part):
        """Busca um perfil de cliente por parte do nome."""
        name_part = name_part.lower()
        for perfil in self.perfis:
            if name_part in perfil.get("nome", "").lower():
                return perfil
        return None

if __name__ == "__main__":
    dm = DataManager(data_dir=r"d:\codes\LLM_transacoes\data")
    dm.load_all_data()
    print(dm.get_summary())
