# 🤖 Banking Transaction AI Bot

Este projeto é um assistente financeiro inteligente desenvolvido em **Python** que utiliza **IA Generativa local (Ollama)** para oferecer consultoria financeira personalizada. O sistema atua com três personas distintas diretamente integradas ao modelo de IA.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Ollama](https://img.shields.io/badge/AI-Ollama-orange)

## 🎯 Modos de Operação

O bot possui três "personalidades" especializadas, definidas por prompts de sistema rigorosos:

### 1. 🛡️ Alertas de Gastos (Financial Controller)
*   **Função:** Auditor financeiro rigoroso.
*   **Objetivo:** Evitar compras por impulso e desperdícios.
*   **Comportamento:** Analisa o custo de oportunidade (tempo de trabalho vs preço), diferencia desejo de necessidade e sugere alternativas mais baratas.

### 2. 📈 Consultoria de Investimentos (Robo-Advisor)
*   **Função:** Consultor Sênior de Investimentos.
*   **Objetivo:** Cruzar o perfil do cliente com produtos financeiros adequados.
*   **Lógica:** Verifica liquidez, risco (suitability) e acessibilidade antes de sugerir qualquer produto. Baseia-se em uma base de dados local (`produtos financeiros.json`).

### 3. 🎯 Planejamento de Metas (Strategist)
*   **Função:** Estrategista de Produtividade (Métodos Ágeis).
*   **Objetivo:** Transformar sonhos em planos SMART (Específico, Mensurável, Atingível, Relevante, Temporal).
*   **Comportamento:** Quebra grandes objetivos em micro-passos executáveis e prevê obstáculos.

---

## 🛠️ Tecnologias Utilizadas

*   **Linguagem:** Python 3.x
*   **Interface Gráfica (GUI):** CustomTkinter (Visual moderno e responsivo)
*   **Motor de IA:** Ollama (LLM rodando localmente, ex: Llama 3, Mistral)
*   **Manipulação de Dados:** Pandas

---

## 📂 Estrutura do Projeto

```
📦 LLM_transacoes
 ┣ 📂 data/                 # Base de conhecimento e Prompts
 ┃ ┣ 📜 Alertas de gastos.txt
 ┃ ┣ 📜 Consultoria de Investimentos.txt
 ┃ ┣ 📜 Foco em planejamento de Metas.txt
 ┃ ┣ 📜 cruzamento.txt      # Regras de lógica para investimentos
 ┃ ┣ 📜 produtos financeiros.json
 ┃ ┗ 📜 perfilDeInvestidor.json
 ┣ 📂 src/                  # Código Fonte
 ┃ ┣ 📂 logic/              # Lógica de Negócio (IA, Dados)
 ┃ ┣ 📂 ui/                 # Interface Gráfica
 ┃ ┗ 📜 main.py             # Ponto de entrada
 ┣ 📜 requirements.txt      # Dependências Python
 ┗ 📜 README.md             # Este arquivo
```

---

## 🚀 Como Executar

### Pré-requisitos
1.  **Python 3.10+** instalado.
2.  **Ollama** instalado e rodando.
    *   Execute `ollama serve` no terminal.
    *   Garanta que tenha um modelo baixado (ex: `ollama pull llama3`).

### Instalação

1.  **Clone o repositório:**
    ```bash
    git clone https://github.com/seu-usuario/LLM_transacoes.git
    cd LLM_transacoes
    ```

2.  **Crie e ative o ambiente virtual:**
    ```bash
    # Windows
    python -m venv venv
    .\venv\Scripts\Activate
    ```

3.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

### Execução

1.  Certifique-se que o Ollama está rodando.
2.  Inicie a aplicação:
    ```bash
    python src/main.py
    ```

---

## 🧠 Como Funciona o Motor de IA

O sistema utiliza **Injeção de Contexto Dinâmica**. Ao selecionar um modo, o arquivo de texto correspondente em `data/` é carregado como *System Prompt*.

No modo de **Investimentos**, o sistema realiza um passo adicional (RAG simplificado):
1.  Lê o perfil do usuário.
2.  Lê a lista de produtos disponíveis.
3.  Injeta ambos no prompt junto com as regras de lógica (`cruzamento.txt`).
4.  O LLM processa e retorna apenas recomendações que respeitam as regras matemáticas.

---

## 📝 Licença

Este projeto é de uso educacional e demonstrativo.

Este projeto é um assistente financeiro inteligente desenvolvido em **Python** que utiliza **IA Generativa local (Ollama)** para oferecer consultoria financeira personalizada. O sistema foi projetado para atuar com três personas distintas, garantindo rigor técnico e alinhamento com os objetivos do usuário.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Ollama](https://img.shields.io/badge/AI-Ollama-orange)
![n8n](https://img.shields.io/badge/Workflow-n8n-red)
![Docker](https://img.shields.io/badge/Container-Docker-blue)

## 🎯 Modos de Operação

O bot possui três "personalidades" especializadas, definidas por prompts de sistema rigorosos:

### 1. 🛡️ Alertas de Gastos (Financial Controller)
*   **Função:** Auditor financeiro rigoroso.
*   **Objetivo:** Evitar compras por impulso e desperdícios.
*   **Comportamento:** Analisa o custo de oportunidade (tempo de trabalho vs preço), diferencia desejo de necessidade e sugere alternativas mais baratas.

### 2. 📈 Consultoria de Investimentos (Robo-Advisor)
*   **Função:** Consultor Sênior de Investimentos.
*   **Objetivo:** Cruzar o perfil do cliente com produtos financeiros adequados.
*   **Lógica:** Verifica liquidez, risco (suitability) e acessibilidade antes de sugerir qualquer produto. Baseia-se em uma base de dados local (`produtos financeiros.json`).

### 3. 🎯 Planejamento de Metas (Strategist)
*   **Função:** Estrategista de Produtividade (Métodos Ágeis).
*   **Objetivo:** Transformar sonhos em planos SMART (Específico, Mensurável, Atingível, Relevante, Temporal).
*   **Comportamento:** Quebra grandes objetivos em micro-passos executáveis e prevê obstáculos.

---

## 🛠️ Tecnologias Utilizadas

*   **Linguagem:** Python 3.x
*   **Interface Gráfica (GUI):** CustomTkinter (Visual moderno e responsivo)
*   **Motor de IA:** Ollama (LLM rodando localmente, ex: Llama 3, Mistral)
*   **Manipulação de Dados:** Pandas
*   **Automação/Mensageria:** n8n (via Docker)

---

## 📂 Estrutura do Projeto

```
📦 LLM_transacoes
 ┣ 📂 data/                 # Base de conhecimento e Prompts
 ┃ ┣ 📜 Alertas de gastos.txt
 ┃ ┣ 📜 Consultoria de Investimentos.txt
 ┃ ┣ 📜 Foco em planejamento de Metas.txt
 ┃ ┣ 📜 cruzamento.txt      # Regras de lógica para investimentos
 ┃ ┣ 📜 produtos financeiros.json
 ┃ ┗ 📜 perfilDeInvestidor.json
 ┣ 📂 src/                  # Código Fonte
 ┃ ┣ 📂 logic/              # Lógica de Negócio (IA, Dados)
 ┃ ┣ 📂 ui/                 # Interface Gráfica
 ┃ ┗ 📜 main.py             # Ponto de entrada
 ┣ 📜 docker-compose.yml    # Configuração do n8n
 ┣ 📜 requirements.txt      # Dependências Python
 ┗ 📜 README.md             # Este arquivo
```

---

## 🚀 Como Executar

### Pré-requisitos
1.  **Python** instalado.
2.  **Docker Desktop** instalado (para o n8n).
3.  **Ollama** instalado e rodando.
    *   Execute `ollama serve` no terminal.
    *   Garanta que tenha um modelo baixado: `ollama pull llama3`.

### Instalação

1.  **Clone o repositório:**
    ```bash
    git clone https://github.com/seu-usuario/LLM_transacoes.git
    cd LLM_transacoes
    ```

2.  **Suba o container do n8n:**
    ```bash
    docker-compose up -d
    ```

3.  **Crie e ative o ambiente virtual:**
    ```bash
    # Windows
    python -m venv venv
    .\venv\Scripts\Activate
    ```

4.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

### Execução

Inicie a aplicação:
```bash
python src/main.py
```

---

## 🧠 Como Funciona o Motor de IA

O sistema utiliza **Injeção de Contexto Dinâmica**. Ao selecionar um modo, o arquivo de texto correspondente em `data/` é carregado como *System Prompt*.

No modo de **Investimentos**, o sistema realiza um passo adicional (RAG simplificado):
1.  Lê o perfil do usuário.
2.  Lê a lista de produtos disponíveis.
3.  Injeta ambos no prompt junto com as regras de lógica (`cruzamento.txt`).
4.  O LLM processa e retorna apenas recomendações que respeitam as regras matemáticas.

---

## 📝 Licença

Este projeto é de uso educacional e demonstrativo.
