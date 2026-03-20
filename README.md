# Inicio LangChain com Ollama e Llama

Projeto atualizado para usar as APIs mais recentes do LangChain com um modelo
open source da familia Llama rodando via Ollama.

## Stack

- Python 3.13
- `langchain` 1.2+
- `langchain-ollama` 1.0+
- agente criado com `langchain.agents.create_agent`
- modelo inicializado com `langchain.chat_models.init_chat_model`

## Arquivos principais

- `agent.py`: cria o agente, verifica o Ollama e executa a pergunta
- `main.py`: entrada mais curta para rodar o exemplo
- `run_agent.py`: preflight mais detalhado do ambiente local
- `agent_test.py`: smoke test local

## Como preparar o ambiente

1. Instale as dependencias:

   ```bash
   uv sync
   ```

2. Instale o Ollama:

   https://ollama.com/download

3. Inicie o Ollama.

4. Baixe um modelo Llama. O projeto usa `llama3.2` por padrao para facilitar o
   primeiro uso, mas voce pode trocar para `llama3.1:8b` se quiser mais qualidade.

   ```bash
   ollama pull llama3.2
   ```

5. Rode o agente:

   ```bash
   uv run python main.py
   uv run python main.py "what is the weather in Rio de Janeiro?"
   ```

## Variaveis opcionais

- `OLLAMA_MODEL`: troca o modelo padrao. Exemplo: `llama3.1:8b`
- `OLLAMA_BASE_URL`: troca a URL do servidor Ollama. Padrao:
  `http://localhost:11434`

Exemplo no PowerShell:

```powershell
$env:OLLAMA_MODEL="llama3.1:8b"
uv run python main.py "resuma o que voce consegue fazer"
```

## Observacoes

- O projeto nao usa mais Anthropic.
- Nenhuma API key fica hardcoded no codigo.
- Se o Ollama nao estiver rodando ou o modelo ainda nao estiver baixado, os
  scripts mostram o passo a passo de configuracao.
