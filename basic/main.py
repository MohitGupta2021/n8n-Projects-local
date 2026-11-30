
import requests
import json
import os

WEBHOOK_URL = os.getenv(
    "N8N_WEBHOOK_URL",
    "http://localhost:5678/webhook-test/summarize",
)

payload = {
    "text": """
    Artificial Intelligence is transforming software development.
    Large language models can summarize documents, generate code,
    answer questions and automate repetitive tasks.
    """
}

try:
    response = requests.post(
        WEBHOOK_URL,
        json=payload,
        headers={"Content-Type": "application/json"},
        timeout=120
    )

    print("Status Code:", response.status_code)
    print("Response:")

    try:
        print(json.dumps(response.json(), indent=4))
    except ValueError:
        print(response.text)

except requests.exceptions.RequestException as error:
    print("Request failed:", error)
