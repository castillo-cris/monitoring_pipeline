import os
import pandas as pd
from datetime import datetime
import config  # importa rutas y constantes
import re
from textblob import TextBlob  # para análisis de sentimiento

def save_csv(df: pd.DataFrame, base_path: str, source: str) -> str:
    """
    Guarda un DataFrame en CSV dentro de la carpeta base_path.
    Crea subcarpeta por fecha y archivo con timestamp.
    """
    date_folder = datetime.now().strftime("%Y-%m-%d")
    hour_file = datetime.now().strftime("%H-%M")

    full_path = os.path.join(base_path, date_folder)
    os.makedirs(full_path, exist_ok=True)

    filename = os.path.join(full_path, f"{source}_{hour_file}.csv")
    df.to_csv(filename, index=False, encoding="utf-8")
    return filename

def log(msg: str, to_file: bool = False):
    """
    Imprime un mensaje con timestamp. 
    Si to_file=True, también lo guarda en logs/pipeline.log
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_msg = f"[LOG] {timestamp} — {msg}"
    print(log_msg)

    if to_file:
        logs_dir = os.path.join(config.BASE_DIR, "logs")
        os.makedirs(logs_dir, exist_ok=True)
        log_file = os.path.join(logs_dir, "pipeline.log")
        with open(log_file, "a", encoding="utf-8") as f:
            f.write(log_msg + "\n")

# ───────────────────────────────
# Clasificación de temas
# ───────────────────────────────
def classify_topic(text: str) -> str:
    """Clasifica un titular/contenido en un tema general."""
    text = text.lower()
    if any(word in text for word in ["elección", "candidato", "campaña", "voto", "partido"]):
        return "Electoral"
    elif any(word in text for word in ["corrupción", "transparencia", "escándalo"]):
        return "Corrupción"
    elif any(word in text for word in ["seguridad", "violencia", "crimen", "homicidio"]):
        return "Seguridad"
    elif any(word in text for word in ["salud", "hospital", "vacuna", "covid"]):
        return "Salud"
    elif any(word in text for word in ["educación", "colegio", "universidad", "profesor"]):
        return "Educación"
    elif any(word in text for word in ["economía", "inflación", "empleo", "dinero"]):
        return "Economía"
    else:
        return "Otros"

# ───────────────────────────────
# Clasificación de problemáticas
# ───────────────────────────────
def classify_problematic(text: str) -> str:
    """Detecta problemáticas sociales en el texto."""
    text = text.lower()
    if "corrupción" in text:
        return "Corrupción"
    if "violencia" in text or "crimen" in text:
        return "Seguridad"
    if "desempleo" in text or "inflación" in text:
        return "Economía"
    if "hospital" in text or "salud" in text:
        return "Salud"
    if "educación" in text or "colegio" in text:
        return "Educación"
    return "No identificado"

# ───────────────────────────────
# Extracción de candidatos con alias
# ───────────────────────────────
CANDIDATE_ALIASES = {
    "Juan Daniel Oviedo": ["oviedo", "juan daniel oviedo"],
    "María Fernanda Cabal": ["cabal", "maría fernanda cabal"],
    "Juan Manuel Galán": ["galán", "juan manuel galán"],
    "Paloma Valencia": ["valencia", "paloma valencia"],
    "Sergio Fajardo": ["fajardo", "sergio fajardo"],
    "Iván Cepeda": ["cepeda", "iván cepeda"],
    "Daniel Quintero": ["quintero", "daniel quintero", "exalcalde quintero"],
    "David Luna": ["luna", "david luna"],
    "Mauricio Cárdenas": ["cárdenas", "mauricio cárdenas"],
    "Vicky Dávila": ["vicky dávila", "dávila"],
    "Abelardo de La Espriella": ["Abelardo de la Espriella", "Abelardo", "De la Espriella", "Espriella"]
}

def extract_candidates(text: str) -> list:
    """Extrae nombres de candidatos mencionados en el texto usando alias y regex."""
    found = []
    text_low = text.lower()
    for candidate, aliases in CANDIDATE_ALIASES.items():
        for alias in aliases:
            if re.search(r"\b" + re.escape(alias) + r"\b", text_low):
                found.append(candidate)
                break
    return found if found else []

# ───────────────────────────────
# Análisis de sentimiento
# ───────────────────────────────

NEGATIVE_KEYWORDS = [
    "accidente", "choque", "herido", "muerto", "tragedia", "desastre",
    "violencia", "asesinato", "homicidio", "explosión", "incendio"
]

def analyze_sentiment(text: str) -> str:
    text_low = text.lower()
    if any(word in text_low for word in NEGATIVE_KEYWORDS):
        return "Negativo"
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    if polarity > 0.1:
        return "Positivo"
    elif polarity < -0.1:
        return "Negativo"
    else:
        return "Neutro"

# ───────────────────────────────
# Enriquecimiento del DataFrame
# ───────────────────────────────
def enrich_news(df: pd.DataFrame) -> pd.DataFrame:
    """Agrega columnas de análisis a las noticias."""
    combined = df["titular"] + " " + df["contenido"]
    df["tema"] = combined.apply(classify_topic)
    df["problemática"] = combined.apply(classify_problematic)
    df["candidatos"] = combined.apply(extract_candidates)
    df["sentimiento"] = combined.apply(analyze_sentiment)
    return df
