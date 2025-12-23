import re
import config  # usar el diccionario central

ALIAS = config.DEFAULT_CANDIDATES

def extract_candidates(text: str) -> list:
    found = set()
    lower = text.lower()
    for name, aliases in ALIAS.items():
        if name.lower() in lower:
            found.add(name)
            continue
        for a in aliases:
            if a and a.lower() in lower:
                found.add(name)
                break
    return sorted(found)