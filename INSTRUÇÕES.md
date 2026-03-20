# Como executar o agente com Ollama e Llama

## Pre-requisitos

1. Python 3.13+
2. Dependencias instaladas com `uv sync`
3. Ollama instalado localmente
4. Pelo menos um modelo Llama baixado no Ollama

## Fluxo recomendado

### 1. Instalar dependencias Python

```bash
uv sync
```

### 2. Instalar e iniciar o Ollama

Baixe em:

https://ollama.com/download

Depois abra o aplicativo ou rode:

```bash
ollama serve
```

### 3. Baixar um modelo Llama

Opcao mais leve para comecar:

```bash
ollama pull llama3.2
```

Opcao mais forte:

```bash
ollama pull llama3.1:8b
```

### 4. Executar o projeto

Entrada principal:

```bash
uv run python main.py
```

Com uma pergunta customizada:

```bash
uv run python main.py "what is the weather in Salvador?"
```

Preflight mais detalhado:

```bash
uv run python run_agent.py
```

Smoke test:

```bash
uv run python agent_test.py
```

## Variaveis de ambiente opcionais

### PowerShell

```powershell
$env:OLLAMA_MODEL="llama3.1:8b"
$env:OLLAMA_BASE_URL="http://localhost:11434"
uv run python main.py
```

### CMD

```cmd
set OLLAMA_MODEL=llama3.1:8b
set OLLAMA_BASE_URL=http://localhost:11434
uv run python main.py
```

## O que mudou

- Anthropic saiu do projeto
- o agente agora usa `create_agent`
- o modelo agora usa `init_chat_model`
- a configuracao foi preparada para Ollama local
- o codigo nao guarda mais API keys no fonte

## Troubleshooting

Se aparecer erro de setup:

1. confirme que o Ollama esta aberto
2. rode `ollama list`
3. se o modelo nao existir, rode `ollama pull llama3.2`
4. execute novamente `uv run python main.py`
