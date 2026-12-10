# Chat with current exchange rates

The chat uses Ollama's `qwen3:4b` model with tool calling and Fixer via APILayer.
Python executes only the allowed `get_exchange_rates` tool and sends its result
back to the model. Responses retain the source date: "latest" means the latest
rates available under the Fixer subscription, not necessarily real-time rates.

## Setup (PowerShell)

Install `ollama` and `requests` in your Python environment if they are missing.
Download the model once:

```powershell
ollama pull qwen3:4b
```

Keep the Ollama application or `ollama serve` running. In the terminal used to
run Python, set your APILayer Fixer key without saving it in source code:

```powershell
$env:FIXER_API_KEY = '<your Fixer API key>'
python .\main.py
```

Run these commands from this directory. Enter `exit` to finish the chat.
For example, ask: `What are the latest EUR to USD and GBP exchange rates?`

The tool defaults to EUR as the base. Other base currencies may require a
different Fixer plan. Network, authentication, API and malformed-response errors
are surfaced explicitly rather than replaced with invented rates.
