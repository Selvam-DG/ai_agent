import os
import requests

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
BASE_URL = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")

if not OPENROUTER_API_KEY:
    raise RuntimeError("OPENROUTER_API_KEY not set")

HEADERS = {
    "Authorization": f"Bearer {OPENROUTER_API_KEY}",
    "Content-Type" : "application/json",
}

def chat_completion(messages, model="meta-llama/llama-4-maverick", max_tokens=512, temperature=0.2):
    """
    Simple wrapper calling openRouter chat/completion endpoint (OpenAI-compatible).
    Returns the model text output (or raises on non-200).
    """
    url = f"{BASE_URL}/chat/completions"
    payload = {
        "model" : model,
        "messages": messages,
        "max_tokens" : max_tokens,
        "temperature": temperature
    }
    response = requests.post(url, headers=HEADERS, json=payload, timeout=120)
    response.raise_for_status()
    data = response.json()
    # The response is OpenAI-like; extract assistant message(s)
    # This is defensive: different providers may structure slightly differently
    if "choices" in data and len(data["choices"]) > 0:
        return data["choices"][0].get("message", {}).get("content") or data["choices"][0].get("text")
    return data