import os
from flask import Flask, request, jsonify
from dotenv import load_dotenv

from .openrouter_client import chat_completion

load_dotenv()

app = Flask(__name__)

@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status":"ok"}), 200

@app.route("/api/chat", methods=["POST"])
def chat():
    payload = request.get_json(force=True)
    messages = payload.get("messages")
    model = payload.get("model") or os.getenv("LLAMA_MODEL", "meta-llama/llama-4-maverick")
    if not messages:
        return jsonify({"error":"messages required"}), 400
    try:
        result = chat_completion(messages=messages, model=model)
        return jsonify({"reply":result})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    
if __name__=="__main__":
    port = int(os.getenv("FLASK_PORT", 8000))
    app.run(host="0.0.0.0", port=port)