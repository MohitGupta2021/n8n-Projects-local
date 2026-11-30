# Local RAG with Google Drive

An n8n workflow that ingests files from a Google Drive folder into Qdrant and answers questions with locally hosted Ollama models. PostgreSQL stores n8n chat memory. Document content is processed locally by the services in this Compose stack; Google Drive access still requires your own Google OAuth credentials.

![n8n workflow overview](./LOCAL-RAG-DOCKER-Qdrant-Drive-Ollama-Postgress.png)

## Stack

- n8n — workflow orchestration and chat UI
- Ollama — `llama3.2:latest` chat model and `nomic-embed-text:latest` embeddings
- Qdrant — vector storage (collection: `midjourney`)
- PostgreSQL — n8n chat memory
- Google Drive OAuth2 — your own Drive account and selected folder/file

## Requirements

- Docker Desktop with Docker Compose
- A Google Cloud project with the Google Drive API enabled
- Google OAuth credentials configured in n8n
- Enough memory and disk space for the Ollama models you choose

## Start the services

From this directory, make a local environment file and replace both example values with strong, unique secrets:

```powershell
Copy-Item .env.example .env
notepad .env
docker compose up -d
docker compose exec ollama ollama pull llama3.2:latest
docker compose exec ollama ollama pull nomic-embed-text:latest
```

Open n8n at <http://localhost:5678>. Qdrant's local dashboard is at <http://localhost:6333/dashboard>. Both services are bound to loopback only.

## Import and configure the workflow

1. Import `LOCAL-RAG-DOCKER-Qdrant-Drive-Ollama-Postgress.json` in n8n.
2. Create credentials in n8n and assign them to the relevant nodes:
   - Ollama: base URL `http://ollama:11434`
   - Qdrant: URL `http://qdrant:6333`
   - PostgreSQL: host `postgres`, database/user `n8n`, and the password from your `.env`
   - Google Drive OAuth2: authorize your own Google account
3. In the **File Created** and **File Updated** nodes, select your own Drive folder and file. The exported workflow intentionally contains no personal Drive IDs or URLs.
4. Confirm both Qdrant nodes use the `midjourney` collection and both embedding nodes use `nomic-embed-text:latest`.
5. Test the ingestion workflow with a non-sensitive document, then open the chat trigger and ask a question grounded in that document.

The workflow export has no active credentials. n8n may require you to select the matching credential for each node after import. It does not include any Drive files.

## Useful commands

```powershell
docker compose ps
docker compose logs -f n8n
docker compose logs -f ollama
docker compose down
```

Do not run `docker compose down -v` unless you intend to delete persistent databases and indexed vectors. Do not expose n8n or Qdrant publicly without adding appropriate authentication and access controls.
