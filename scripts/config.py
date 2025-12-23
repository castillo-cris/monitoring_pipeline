import os
from datetime import datetime

# Ruta base del proyecto
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

# Subcarpetas
PATH_TRENDS = os.path.join(DATA_DIR, "google_trends")
PATH_NEWS = os.path.join(DATA_DIR, "news_rss")

# Fecha actual para nombrar archivos
TS = datetime.now().strftime("%Y-%m-%d_%H-%M")

# RSS (lista completa, tomada de scripts/collect_news.py)
RSS_FEEDS = [
    "https://www.eltiempo.com/rss/politica.xml",
    "https://www.elespectador.com/rss/politica.xml",
    "https://www.rcnradio.com/rss.xml",
    "http://rss.cnn.com/rss/edition_world.rss",
    "http://feeds.bbci.co.uk/mundo/rss.xml",
    "https://www.eltiempo.com/rss/colombia.xml",
    "https://www.semana.com/economia/home-rss/",
    "https://www.larepublica.co/rss/",
    "https://www.portafolio.co/rss",
    "https://www.lafm.com.co/rss/rss.xml",
    "https://caracol.com.co/arc/outboundfeeds/rss/category/actualidad/?outputType=xml",
    "https://www.elcolombiano.com/rss",
    "https://www.infobae.com/argentina-footer/infobae/rss/",
    "https://www.pulzo.com/ultimas-noticias",
    "https://www.bluradio.com/rss",
    "https://www.alertabogota.com/rss"
]

# Candidatos para Trends (grupos)
CANDIDATE_GROUPS = [
    ["Juan Daniel Oviedo", "María Fernanda Cabal", "Juan Manuel Galán", "Sergio Fajardo"],
    ["Iván Cepeda", "Daniel Quintero", "David Luna", "Mauricio Cárdenas"],
    ["Paloma Valencia", "Vicky Dávila", "Abelardo de la Espriella"]
]

# Diccionario de NER (alias)
DEFAULT_CANDIDATES = {
    "Paloma Valencia": ["Valencia", "Paloma"],
    "Juan Daniel Oviedo": ["Oviedo", "Exdirector DANE"],
    "Mauricio Cárdenas": ["Cárdenas", "Mauricio Cárdenas"],
    "David Luna": ["Luna", "David Luna"],
    "Vicky Dávila": ["Vicky", "Dávila"],
    "Juan Manuel Galán": ["Galán", "Juan Galán"],
    "Abelardo de la Espriella": ["De la Espriella", "Abelardo"],
    "María Fernanda Cabal": ["Cabal", "María Fernanda"],
    "Claudia López": ["Claudia López", "Claudia"],
    "Daniel Quintero": ["Quintero", "Daniel Quintero"],
    "Iván Cepeda": ["Cepeda", "Iván Cepeda"],
    "Sergio Fajardo": ["Fajardo", "Profesor Fajardo"],
    "Abelardo de La Espriella": ["Abelardo de la Espriella", "Abelardo", "De la Espriella", "Espriella"]
}
