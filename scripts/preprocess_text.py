# scripts/preprocess_text.py
import re

def clean_text(text: str) -> str:
    if not isinstance(text, str):
        return ""
    text = re.sub(r"<.*?>", " ", text)    # quitar HTML
    text = re.sub(r"\s+", " ", text)      # espacios múltiples
    return text.strip().lower()