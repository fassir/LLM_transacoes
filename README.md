<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:1F9BD4,50:2E75B6,100:16265F&height=200&section=header&text=LLM_transacoes&fontSize=52&fontColor=ffffff&fontAlignY=38&desc=Bot%20Financeiro%20Inteligente%20com%20IA%20Generativa%20Local&descAlignY=58&descSize=18" />

</div>

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.10%2B-1F9BD4?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Ollama](https://img.shields.io/badge/Ollama-LLM%20Local-2E75B6?style=for-the-badge&logo=ollama&logoColor=white)](https://ollama.ai)
[![Docker](https://img.shields.io/badge/Docker-Compose-16265F?style=for-the-badge&logo=docker&logoColor=white)](https://docker.com)
[![n8n](https://img.shields.io/badge/n8n-Automação-1F9BD4?style=for-the-badge&logo=n8n&logoColor=white)](https://n8n.io)
[![CustomTkinter](https://img.shields.io/badge/CustomTkinter-UI%20Moderna-2E75B6?style=for-the-badge&logo=python&logoColor=white)](#)

</div>

---

## 🧠 Sobre o Projeto

> **LLM_transacoes** é um bot financeiro inteligente que utiliza **IA Generativa totalmente local** via Ollama — sem envio de dados para a nuvem, com total privacidade e controle sobre seus dados financeiros.

O sistema opera com **três personas especializadas**, cada uma com comportamento, tom e objetivos distintos, permitindo análises financeiras completas: desde alertas de gastos até estratégias de investimento e planejamento de metas de longo prazo.

<div align="center">

```
┌─────────────────────────────────────────────────────────────┐
│                    LLM_TRANSACOES                           │
│                                                             │
│   Transações ──► Contexto Dinâmico ──► Ollama (LLM Local)  │
│                        │                      │            │
│              ┌─────────┴──────────┐           │            │
│              │  Injeção de Prompts│◄──── txt  │            │
│              │  (data/prompts/)   │           │            │
│              └────────────────────┘           ▼            │
│                                        Resposta IA         │
│                                             │              │
│                              ┌──────────────┴───────────┐  │
│                              │   Interface CustomTkinter │  │
│                              └──────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

</div>

---

## 🎭 As 3 Personas

<div align="center">

| Persona | Papel | Foco Principal |
|:---:|:---|:---|
| 💼 **Financial Controller** | Analista de gastos | Alertas de despesas, limites orçamentários, relatórios de consumo |
| 📈 **Robo-Advisor** | Consultor de investimentos | Produtos financeiros, perfil de risco, RAG com base de conhecimento |
| 🎯 **Strategist** | Planejador financeiro | Metas SMART, projeções de longo prazo, análise de progresso |

</div>

---

## ⚙️ Como Funciona

<details>
<summary>🔄 Injeção de Contexto Dinâmica</summary>

<br>

O sistema carrega **prompts de arquivos `.txt`** em tempo de execução, permitindo alterar o comportamento do LLM sem modificar o código-fonte:

```
data/
├── prompts/
│   ├── financial_controller.txt   # Persona: alertas de gastos
│   ├── robo_advisor.txt           # Persona: investimentos
│   └── strategist.txt             # Persona: metas SMART
└── knowledge_base/
    ├── perfil_investidor.txt      # RAG: perfil do usuário
    ├── produtos_financeiros.txt   # RAG: produtos disponíveis
    └── regras_investimento.txt    # RAG: regras e critérios
```

</details>

<details>
<summary>🧩 RAG Simplificado (Modo Investimentos)</summary>

<br>

No modo **Robo-Advisor**, o sistema implementa um **RAG (Retrieval-Augmented Generation) simplificado**:

```python
# Fluxo RAG no modo investimentos
contexto = carregar_perfil_investidor()     # perfil + histórico
produtos = carregar_produtos_financeiros()  # fundos, ações, FIIs
regras   = carregar_regras_investimento()   # critérios e limites

prompt_final = f"""
{persona_robo_advisor}

CONTEXTO DO USUÁRIO:
{contexto}

PRODUTOS DISPONÍVEIS:
{produtos}

REGRAS:
{regras}

PERGUNTA: {query_usuario}
"""
resposta = ollama.chat(model="llama3", messages=[{"role": "user", "content": prompt_final}])
```

</details>

<details>
<summary>🤖 Automação com n8n</summary>

<br>

O **n8n** (executado via Docker) gerencia os fluxos de automação e mensageria:

- 📩 Recebimento de transações por webhook
- 🔁 Processamento e roteamento para a persona correta
- 📤 Envio de respostas e alertas
- 📅 Agendamentos e relatórios periódicos

</details>

---

## 🛠️ Stack de Tecnologias

<div align="center">

[![My Skills](https://skillicons.dev/icons?i=python,docker&theme=dark)](https://skillicons.dev)

</div>

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10+-1F9BD4?style=flat-square&logo=python&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-LLM%20Local-2E75B6?style=flat-square&logoColor=white)
![CustomTkinter](https://img.shields.io/badge/CustomTkinter-UI-16265F?style=flat-square&logo=python&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Compose-1F9BD4?style=flat-square&logo=docker&logoColor=white)
![n8n](https://img.shields.io/badge/n8n-Automação-2E75B6?style=flat-square&logo=n8n&logoColor=white)
![JSON](https://img.shields.io/badge/JSON-Dados-aebcd4?style=flat-square&logo=json&logoColor=white)

</div>

---

## 📦 Instalação e Execução

### Pré-requisitos

```bash
# 1. Clone o repositório
git clone https://github.com/fassir/LLM_transacoes.git
cd LLM_transacoes

# 2. Crie e ative o ambiente virtual
python -m venv venv
source venv/bin/activate       # Linux/macOS
# venv\Scripts\activate        # Windows

# 3. Instale as dependências Python
pip install -r requirements.txt
```

### Configurando o Ollama

```bash
# Instale o Ollama
curl -fsSL https://ollama.ai/install.sh | sh

# Baixe o modelo (ex: llama3, mistral, phi3)
ollama pull llama3

# Verifique se está rodando
ollama list
```

### Subindo o n8n via Docker

```bash
# Suba os serviços de automação
docker compose up -d

# Verifique os containers
docker ps
```

### Iniciando a Aplicação

```bash
# Execute a interface principal
python src/ui/app.py
```

---

## ✨ Funcionalidades

<div align="center">

| Funcionalidade | Descrição | Status |
|:---|:---|:---:|
| 💼 Persona Financial Controller | Análise e alertas de gastos em tempo real | ✅ |
| 📈 Persona Robo-Advisor | Sugestões de investimento com RAG | ✅ |
| 🎯 Persona Strategist | Planejamento de metas SMART | ✅ |
| 🔒 IA 100% Local | Sem envio de dados para a nuvem | ✅ |
| 🔄 Injeção de Contexto Dinâmica | Prompts carregados de arquivos txt | ✅ |
| 🧩 RAG Simplificado | Perfil + Produtos + Regras → LLM | ✅ |
| 🖥️ Interface CustomTkinter | UI moderna e responsiva | ✅ |
| 🤖 Automação n8n | Fluxos e mensageria via Docker | ✅ |
| 📊 Relatórios Periódicos | Agendamentos automáticos | ✅ |

</div>

---

## 📂 Estrutura de Arquivos

```
LLM_transacoes/
├── 📁 data/
│   ├── 📁 prompts/
│   │   ├── financial_controller.txt
│   │   ├── robo_advisor.txt
│   │   └── strategist.txt
│   └── 📁 knowledge_base/
│       ├── perfil_investidor.txt
│       ├── produtos_financeiros.txt
│       └── regras_investimento.txt
├── 📁 src/
│   ├── 📁 logic/
│   │   ├── llm_client.py          # Integração Ollama
│   │   ├── context_injector.py    # Injeção de contexto dinâmica
│   │   ├── rag_engine.py          # RAG simplificado
│   │   └── personas.py            # Gerenciamento de personas
│   └── 📁 ui/
│       ├── app.py                 # Entrada principal
│       ├── main_window.py         # Janela principal CustomTkinter
│       └── components/            # Componentes reutilizáveis
├── 📁 n8n/
│   └── workflows/                 # Fluxos n8n exportados
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

## 👤 Autor

<div align="center">

<img src="https://github.com/fassir.png" width="100" style="border-radius:50%"/>

**Fabio Piassi**

[![GitHub](https://img.shields.io/badge/GitHub-fassir-1F9BD4?style=for-the-badge&logo=github&logoColor=white)](https://github.com/fassir)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Fabio%20Piassi-2E75B6?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/fassir)

*Física • Ciência de Dados • DevSecOps • Inteligência Artificial*

</div>

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:16265F,50:2E75B6,100:1F9BD4&height=120&section=footer" />

</div>
