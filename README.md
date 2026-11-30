# n8n-Projects-local

A collection of small, self-hosted AI workflow examples built with n8n, Ollama, and local data services. Each project is independent; open its folder for setup instructions and workflow files.

## Projects

| Project | Description |
| --- | --- |
| [Local RAG with Google Drive](<./Create-a-private document Q&A system with Ollama, Postgres, Qdrant and Google Drive/>) | Ask questions about Drive documents using Ollama, Qdrant, and PostgreSQL chat memory. |
| [Personal Document Q&A](./Personal-Document-QA/) | Index local PDFs and chat with their contents using Ollama and Qdrant. |
| [Local AI Summarizer](./basic/) | Submit text to an n8n webhook and summarize it with a local Ollama model. |
| [x402 + Ollama](./X-402-ollama/) | Example n8n workflow for validating x402 payments before local model inference. |

## Before publishing or running

- Never commit `.env` files, API keys, OAuth tokens, private documents, or personal Drive links.
- Workflow exports contain no usable credential secrets; create and select your own credentials in n8n after import.
- Keep n8n, Ollama, Qdrant, and PostgreSQL private unless you have configured appropriate authentication and network controls.
- See each project README for its requirements, setup, and limitations.
