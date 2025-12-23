# scripts/classifier.py
def classify_topic(text: str) -> str:
    if not text:
        return "otros"
    keywords = {
        "economía": ["empleo", "inflación", "salarios", "trabajo", "economía"],
        "seguridad": ["violencia", "homicidio", "crimen", "seguridad", "delincuencia"],
        "educación": ["colegio", "escuela", "universidad", "educación"],
        "salud": ["hospital", "salud", "eps", "enfermedad", "vacuna"],
        "corrupción": ["corrupción", "contratos", "transparencia"]
    }
    for topic, words in keywords.items():
        if any(w in text for w in words):
            return topic
    return "otros"

def classify_problematic(text: str) -> str:
    if not text:
        return "general"
    if "corrupción" in text: return "corrupción"
    if "desempleo" in text or "empleo" in text: return "desempleo"
    if "violencia" in text: return "violencia"
    if "pobreza" in text: return "pobreza"
    if "salud" in text: return "salud"
    return "general"