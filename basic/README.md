# Local AI Summarizer

A minimal n8n webhook workflow that accepts text and summarizes it with a local Ollama model. `main.py` sends an example request to the n8n test webhook.

![Summarizer workflow](./workflow.svg)

## Requirements

- Docker Desktop with Docker Compose
- Python 3.9 or newer

## Run n8n and Ollama

From this directory:

```powershell
Copy-Item .env.example .env
notepad .env
docker compose up -d
docker compose exec ollama ollama pull qwen3.5:4b
```

Set a unique, long `N8N_ENCRYPTION_KEY` in `.env` before starting. Open n8n at <http://localhost:5678>.

## Import and test

1. Import `Local AI Summarizer.json` into n8n.
2. Create an Ollama API credential with base URL `http://ollama:11434`, then select it in the **Ollama Model1** node.
3. Keep the workflow inactive for a test. Click **Test workflow** in n8n to start listening for a test webhook.
4. Install the Python dependency and send the sample request:

   ```powershell
   python -m pip install -r requirements.txt
   python main.py
   ```

`main.py` uses `http://localhost:5678/webhook-test/summarize` by default. To call an activated workflow instead, set `N8N_WEBHOOK_URL` to `http://localhost:5678/webhook/summarize`.

## Notes

- The workflow is imported inactive so it cannot unexpectedly expose a webhook.
- The default prompt uses the request's `text` field. Send a JSON body such as `{"text":"Text to summarize"}`.
- Model availability depends on your Ollama installation; update the workflow model and pull command if you choose another model.
- Do not expose n8n or Ollama publicly without configuring appropriate security controls.
