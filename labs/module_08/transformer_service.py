"""Модуль 8 (гл. 10): Упаковка NLP-модели в REST-микросервис FastAPI."""
try:
    from fastapi import FastAPI
    from fastapi.testclient import TestClient
    from pydantic import BaseModel
except ImportError:
    FastAPI = None

def simple_sentiment_classifier(text: str) -> dict:
    """Лёгкий детерминированный классификатор для проверки контракта FastAPI без загрузки GPU-весов."""
    t = text.lower()
    pos_words = ("fast", "great", "reliable", "clean", "scalable", "отлично", "быстро")
    neg_words = ("slow", "error", "crash", "broken", "fail", "ошибка", "падает")
    score = sum(1 for w in pos_words if w in t) - sum(1 for w in neg_words if w in t)
    label = "POSITIVE" if score > 0 else ("NEGATIVE" if score < 0 else "NEUTRAL")
    return {"label": label, "confidence": round(min(0.99, 0.65 + abs(score) * 0.15), 2)}

if FastAPI is not None:
    app = FastAPI(title="Transformer NLP Inference Service", version="1.0.0")

    class PredictRequest(BaseModel):
        text: str

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.post("/predict")
    def predict(req: PredictRequest):
        return {"text": req.text, **simple_sentiment_classifier(req.text)}

if __name__ == "__main__":
    if FastAPI is None:
        print("FastAPI not installed; standalone inference check:", simple_sentiment_classifier("Fast and scalable API"))
    else:
        client = TestClient(app)
        resp = client.post("/predict", json={"text": "Fast and scalable transformer service"})
        assert resp.status_code == 200
        print("FastAPI TestClient /predict response:", resp.json())
