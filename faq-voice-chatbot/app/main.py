import json, os
from typing import List, Optional
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from dotenv import load_dotenv

from .utils import normalize

# Load .env
load_dotenv()

APP_NAME = os.getenv("APP_NAME", "FAQ Voice Chatbot")
THRESHOLD = float(os.getenv("THRESHOLD", "0.35"))
CORS_ALLOW_ORIGINS = [o.strip() for o in os.getenv("CORS_ALLOW_ORIGINS", "*").split(",")]

class AskRequest(BaseModel):
    query: str

class AskResponse(BaseModel):
    answer: str
    matched_question: Optional[str] = None
    score: float
    fallback: bool = False

class FAQSearch:
    def __init__(self, faqs: List[dict]):
        self.faqs = faqs
        self.questions = [normalize(item["question"]) for item in faqs]
        self.answers = [item["answer"] for item in faqs]
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
        self.matrix = self.vectorizer.fit_transform(self.questions)

    def ask(self, q: str):
        qn = normalize(q)
        qv = self.vectorizer.transform([qn])
        scores = cosine_similarity(qv, self.matrix)[0]
        best_idx = int(scores.argmax())
        return best_idx, float(scores[best_idx])

def load_faqs(path: str) -> List[dict]:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

# FastAPI app
app = FastAPI(title=APP_NAME)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] if CORS_ALLOW_ORIGINS == ["*"] else CORS_ALLOW_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static files (frontend)
app.mount("/", StaticFiles(directory="public", html=True), name="static")

# Global search object
SEARCH: Optional[FAQSearch] = None

@app.on_event("startup")
def startup_event():
    global SEARCH
    faqs = load_faqs("data/faqs.json")
    SEARCH = FAQSearch(faqs)

@app.get("/health")
def health():
    return {"status": "ok", "app": APP_NAME}

@app.post("/api/ask", response_model=AskResponse)
def api_ask(payload: AskRequest):
    idx, score = SEARCH.ask(payload.query)
    answer = SEARCH.answers[idx]
    matched_q = SEARCH.questions[idx]
    fallback = False
    if score < THRESHOLD:
        fallback = True
        answer = "I'm not fully sure. Could you rephrase your question or check our Help Center?"
    return AskResponse(answer=answer, matched_question=matched_q, score=score, fallback=fallback)
