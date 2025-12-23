# scripts/sentiment_analysis.py
try:
    from transformers import pipeline
    sentiment_model = pipeline("sentiment-analysis", model="nlptown/bert-base-multilingual-uncased-sentiment")
except Exception:
    sentiment_model = None

def analyze_sentiment(text: str) -> str:
    if not text:
        return "neutral"
    if sentiment_model is None:
        # Fallback heurístico básico
        negative_words = ["crisis", "corrupción", "violencia", "problema", "denuncia", "homicidio"]
        positive_words = ["progreso", "apoyo", "mejora", "beneficio", "logro"]
        score = 0
        if any(w in text for w in negative_words): score -= 1
        if any(w in text for w in positive_words): score += 1
        return "positivo" if score > 0 else "negativo" if score < 0 else "neutral"
    try:
        res = sentiment_model(text[:512])[0]['label']
        # Mapea de 1-5 estrellas a etiquetas
        if res in ("1 star", "2 stars"): return "negativo"
        if res in ("4 stars", "5 stars"): return "positivo"
        return "neutral"
    except Exception:
        return "neutral"