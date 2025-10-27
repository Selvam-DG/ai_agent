# 🧠 AI Agent – Llama 4 Maverick (OpenRouter)

A full-stack AI agent using **Flask API**, **React + TailwindCSS frontend**, and **Nginx reverse proxy**.  
The backend connects to **OpenRouter’s Llama-4-Maverick** model via an **OpenAI-compatible API**.  
Everything runs in **Docker containers** orchestrated with **docker-compose**.

---

## 🚀 Tech Stack

| Layer | Technology |
|:--|:--|
| AI Model | [Llama-4-Maverick](https://openrouter.ai/meta-llama/llama-4-maverick) via OpenRouter |
| Backend | Flask (Python 3.11) |
| Frontend | React + Tailwind CSS + Vite |
| Reverse Proxy | Nginx |
| Containerization | Docker & Docker Compose |

---

## 📂 Project Structure
```
ai-agent-openrouter/
├── api/
│ ├── Dockerfile
│ ├── requirements.txt
│ ├── .env.example
│ └── app/
│ ├── init.py
│ ├── main.py
│ └── openrouter_client.py
├── frontend/
│ ├── Dockerfile
│ ├── package.json
│ ├── tailwind.config.js
│ ├── postcss.config.js
│ ├── src/
│ │ ├── index.jsx
│ │ ├── App.jsx
│ │ └── styles.css
│ └── index.html
│ └── nginx.conf
├── docker-compose.yml
└── README.md
└── .gitignore
```


---

## 🧩 How It Works

1. **Frontend (React + TailwindCSS)**  
   Displays a simple chat interface for the user.

2. **Flask API**  
   Exposes `/api/chat` endpoint that forwards messages to OpenRouter’s API.

3. **OpenRouter API**  
   Provides access to the `meta-llama/llama-4-maverick` model using an OpenAI-style `/chat/completions` endpoint.

4. **Nginx**  
   Serves static frontend files and proxies `/api` requests to Flask.

---

## 🔑 Requirements

- Docker + Docker Compose
- OpenRouter account → [openrouter.ai](https://openrouter.ai)
- Obtain an API key and set it in your `.env`

---

## ⚙️ Environment Variables

Create a `.env` file inside the `api/` folder based on `.env.example`:

```env
FLASK_ENV=production
FLASK_PORT=8000
OPENROUTER_API_KEY=your_openrouter_api_key_here
LLAMA_MODEL=meta-llama/llama-4-maverick
```

## Setup & Run
1. Clone the repository

```bash
git clone https://github.com/yourusername/ai-agent-openrouter.git
cd ai-agent-openrouter
```

2. Configure environment

- Copy `.env.example` to `.env` inside api/ and insert your OpenRouter API key.

3️⃣ Build frontend (optional local step)
```bash
cd frontend
npm install
npm run build
cd ..
```
4. Build and start containers
```bash
docker compose build
docker compose up
```
5. Open in browser

Visit http://localhost:3000

You’ll see the chat UI.
Type a message and the response will come from Llama 4 Maverick.

## Production Deployment
1. For cloud deployment:
2. Use a domain + SSL (via Nginx + Certbot).
3. Add rate-limiting or auth middleware in Flask.
4. Configure environment secrets securely (e.g., Docker Secrets or .env.production).
5. Optionally push to a container registry (Docker Hub, GHCR, etc.)

## Future Enhancements
- Streaming responses with Server-Sent Events (SSE).
- User Authentication & per-user API quotas.
- Chat history persistence (SQLite / PostgreSQL).
- Frontend improvements (avatars, timestamps, markdown render).
- Kubernetes (K3s) deployment for scaling experiments.

## References
- [OpenRouter API Docs](https://openrouter.ai/docs)
- [Llama 4 Maverick Model](https://openrouter.ai/meta-llama/llama-4-maverick?utm_source=chatgpt.com)
- [Flask Docs](https://flask.palletsprojects.com/)
- [React Docs](https://react.dev/)
- [ailwindCSS Docs](https://tailwindcss.com/)
- [Nginx Docs](https://nginx.org/en/docs/)

## License
- MIT License © 2025 Selvam-DG