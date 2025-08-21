# AI-Powered FAQ Chatbot with Voice Assistant 🎤🤖

A lightweight, production-ready template for an **FAQ chatbot** with a **voice assistant** front-end.  
- **FastAPI** backend for FAQ retrieval using **TF‑IDF + cosine similarity** (no GPU required).  
- **Web Speech API** (browser) for **speech-to-text** and **text-to-speech**.  
- Clean **vanilla HTML/CSS/JS** front-end.  
- Dockerfile, tests, and clear docs — ready for GitHub.

---

## ✨ Features
- 🔎 Intelligent FAQ matching using TF‑IDF with n‑grams
- 🗣️ Click-to-talk mic button (Speech Recognition) + voice responses (Speech Synthesis)
- 🌐 REST API (`POST /api/ask`) with JSON output
- 📦 Docker support
- 🧪 Basic API test with pytest
- ⚙️ Environment-based threshold and settings

---

## 🗂️ Project Structure
```
faq-voice-chatbot/
 ├─ README.md
 ├─ LICENSE
 ├─ .gitignore
 ├─ .env.example
 ├─ requirements.txt
 ├─ Dockerfile
 ├─ Makefile
 ├─ data/
 │   └─ faqs.json
 ├─ app/
 │   ├─ main.py
 │   └─ utils.py
 ├─ public/
 │   ├─ index.html
 │   ├─ styles.css
 │   └─ script.js
 └─ tests/
     └─ test_api.py
```

---

## 🚀 Quickstart

### 1) Local (Python)
```bash
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env  # optional: adjust THRESHOLD / APP_NAME

uvicorn app.main:app --reload
# Open http://127.0.0.1:8000  (frontend)
# API docs: http://127.0.0.1:8000/docs
```

### 2) Docker
```bash
docker build -t faq-voice-chatbot .
docker run --rm -p 8000:8000 faq-voice-chatbot
```

### 3) Run tests
```bash
pip install -r requirements.txt
pytest -q
```

---

## 🧠 How it works
- On startup, the backend loads `data/faqs.json`, vectorizes questions with **TF‑IDF (1–2 grams)**, and serves `/api/ask`.
- When the user asks a question (typed or spoken), the frontend sends it to `/api/ask`.
- The backend returns the **best matching FAQ** with a similarity score; if score < `THRESHOLD`, a fallback message is used.
- The browser **speaks the answer** back to the user.

---

## 🔧 Configuration (`.env`)
- `APP_NAME`: Name shown in the page header (default: `FAQ Voice Chatbot`)
- `THRESHOLD`: 0–1 similarity threshold to accept an answer (default: `0.35`)
- `CORS_ALLOW_ORIGINS`: Comma-separated origins (default: `*`)

---

## 📝 Customize FAQs
Edit `data/faqs.json` to include your own FAQs:
```json
[
  { "question": "What are your support hours?", "answer": "We are available 24/7 via chat and email." },
  { "question": "Where can I track my order?", "answer": "Visit /orders and enter your order ID." }
]
```

---

## 🛡️ Privacy
- Voice features use your browser’s **Web Speech API**.
- Audio is **not uploaded** to the server; speech recognition runs in the browser where available (Chrome/Edge).

---

## 📜 License
MIT (see `LICENSE`).
