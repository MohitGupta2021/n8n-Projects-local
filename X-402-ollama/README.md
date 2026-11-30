# x402 + Ollama

An n8n example that accepts a request with an `x-payment` header, checks the payment payload through 1Shot nodes, and only then sends the query to a local Ollama model.

![x402 payment workflow](./workflow.svg)

## Requirements

- An n8n instance with the LangChain nodes and the 1Shot community nodes used by this workflow
- A configured 1Shot credential and contract/method appropriate for your selected network
- An Ollama instance and a chat model

## Import and configure

1. Import `flow.json` into n8n. The workflow is inactive by default.
2. Install the 1Shot node package expected by the export if the node types are unavailable.
3. Create and select your own 1Shot OAuth credential for the **Simulate Payment** and **1Shot API Submit & Wait** nodes.
4. Create an Ollama API credential for **Ollama Engine**. Use an Ollama base URL reachable from the n8n process or container, then select a model installed in Ollama.
5. Review the recipient address, token/contract, method, and amount validation before enabling the endpoint.
6. Test with a safe test environment and a valid sample payment payload before activating the workflow.

The flow expects the request body to contain a `query` property and the payment details in the base64-encoded `x-payment` header. The sample webhook test URL is `http://localhost:5678/webhook-test/x402-inference`; start the test listener in n8n before calling it.

## Security and payment warning

- No API keys, OAuth tokens, wallet secrets, or real payment payloads are included in this repository. Add credentials only through n8n's credential UI.
- This is a demonstration workflow, not an audited payment processor. Its checks are not a substitute for application-level validation, replay protection, rate limiting, monitoring, and contract review.
- Do not use real funds or expose the webhook publicly until the complete payment path has been independently reviewed and secured.
- Keep API credentials private and do not commit `.env` files or exported data containing credentials.
