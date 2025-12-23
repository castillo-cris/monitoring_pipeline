from pytrends.request import TrendReq
import pandas as pd
import os
import time
import config
from utils import log

pd.set_option('future.no_silent_downcasting', True)

def collect_trends(keywords: list, timeframe: str = 'now 7-d', geo: str = 'CO') -> pd.DataFrame:
    """Recolecta datos de Google Trends para un grupo de keywords."""
    pytrends = TrendReq(hl='es-CO', tz=360)
    pytrends.build_payload(keywords, timeframe=timeframe, geo=geo)
    df = pytrends.interest_over_time()
    if df is None or df.empty:
        return pd.DataFrame(columns=['date'] + keywords)
    df = df.reset_index()
    if 'isPartial' in df.columns:
        df = df.drop(columns=['isPartial'])
    return df

if __name__ == "__main__":
    print("[RUN] Ejecutando: collect_trends.py")

    os.makedirs(config.PATH_TRENDS, exist_ok=True)
    dfs = []

    for group in config.CANDIDATE_GROUPS:
        try:
            df = collect_trends(group)
            if not df.empty:
                dfs.append(df)
                log(f"Datos recolectados para grupo {group} con {len(df)} registros")
        except Exception as e:
            log(f"Error al recolectar grupo {group}: {e}", to_file=True)
        time.sleep(5)  # pausa entre cada grupo para evitar bloqueo 429

    if dfs:
        df_trends = pd.concat(dfs, axis=1)
        df_trends = df_trends.loc[:, ~df_trends.columns.duplicated()]
        out_path = os.path.join(config.PATH_TRENDS, f"trends_{config.TS}.csv")
        df_trends.to_csv(out_path, index=False)
        print(f"[OK] Guardado en {out_path}")
        log(f"Trends guardados con {df_trends.shape[0]} filas y {df_trends.shape[1]} columnas", to_file=True)
    else:
        print("[WARN] Sin datos de trends.")
        log("Sin datos de trends en esta corrida", to_file=True)