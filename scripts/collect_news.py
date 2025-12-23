# scripts/collect_news.py
import feedparser
import pandas as pd
from datetime import datetime
import os
import config
from utils import enrich_news, log

def collect_rss(feed_url: str, limit: int = 100) -> pd.DataFrame:
    feed = feedparser.parse(feed_url)
    rows = []
    for entry in feed.entries[:limit]:
        fecha = getattr(entry, "published", None) or getattr(entry, "updated", None)
        try:
            fecha_parsed = pd.to_datetime(fecha) if fecha else datetime.now()
        except Exception:
            fecha_parsed = datetime.now()
        rows.append({
            "fecha": fecha_parsed.strftime("%Y-%m-%d %H:%M"),
            "titular": getattr(entry, "title", ""),
            "contenido": getattr(entry, "summary", "") or getattr(entry, "description", ""),
            "link": getattr(entry, "link", ""),
            "fuente": feed_url
        })
    return pd.DataFrame(rows)

if __name__ == "__main__":
    os.makedirs(config.PATH_NEWS, exist_ok=True)
    dfs = []
    for url in config.RSS_FEEDS:
        df = collect_rss(url)
        if not df.empty:
            dfs.append(df)
    if dfs:
        df_total = pd.concat(dfs, ignore_index=True).drop_duplicates(subset=["link", "titular"])
        
        df_total = enrich_news(df_total)

        out_path = os.path.join(config.PATH_NEWS, f"news_rss_{config.TS}.csv")
        df_total.to_csv(out_path, index=False, encoding="utf-8")
        print(f"[OK] Guardado en {out_path}")
        log(f"Noticias guardadas con {len(df_total)} registros", to_file=True)
    else:
        print("[WARN] Sin noticias.")
        log("Sin noticias en esta corrida", to_file=True)
