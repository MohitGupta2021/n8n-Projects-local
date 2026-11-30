# Personal Document Q&A

An n8n workflow that indexes local PDF files into Qdrant and answers questions using locally hosted Ollama models. Your PDFs stay on your machine and are mounted read-only into the n8n container.

![Personal document Q&A architecture](./workflow.svg)

## Requirements

- Docker Desktop with Docker Compose
- Enough memory and disk space for the Ollama models

## Start the stack

From this directory:

```powershell
Copy-Item .env.example .env
notepad .env
docker compose up -d
docker compose exec ollama ollama pull nomic-embed-text
docker compose exec ollama ollama pull qwen3.5:4b
```

Replace the sample encryption key in `.env` with a unique, long secret before starting. n8n is available at <http://localhost:5678>; Qdrant's local dashboard is at <http://localhost:6333/dashboard>.

Create the Qdrant collection before the first ingestion:

```powershell
Invoke-RestMethod -Method Put -Uri "http://localhost:6333/collections/documents" -ContentType "application/json" -Body '{"vectors":{"size":768,"distance":"Cosine"}}'
```

## Add documents and import the workflow

1. Copy your own text-based PDFs into the `documents` folder. This folder is ignored by Git except for its placeholder file.
2. Import `Personal Document Chat.json` into n8n.
3. Verify the **Read PDFs from folder** node points at `/documents/**/*.pdf`.
4. Run the ingestion workflow once, then open the chat trigger and ask a question grounded in your PDF.

The workflow uses the Docker service names `ollama` and `qdrant`; do not change these URLs to `localhost` inside n8n. The included export is inactive. If prompted, configure the Ollama credential with base URL `http://ollama:11434`.

## Important limitations

- The workflow scans PDFs every five minutes and reprocesses content. It is a demo, not an incremental production indexer.
- Scanned/image-only PDFs need OCR; text extraction alone cannot read page images.
- Citations are filename-level, not verified page-level citations.
- Do not add private PDFs, `.env` files, or credentials to a public repository.
- Do not expose n8n, Ollama, or Qdrant to the public internet without suitable security controls.

## Useful commands

```powershell
docker compose ps
docker compose logs -f n8n
docker compose down
```

Avoid `docker compose down -v` unless you intend to delete n8n state, Ollama models, and indexed documents.
