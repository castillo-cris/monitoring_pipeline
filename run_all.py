# run_all.py
import subprocess
from datetime import datetime

print("=== PIPELINE DE MONITOREO — EJECUCIÓN TOTAL ===")
print(f"Inicio: {datetime.now()}")

def run(cmd: list, label: str):
    print(f"\n[RUN] Ejecutando: {label}")
    try:
        subprocess.run(cmd, check=True)
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] Problema en {label}: {e}")

run(["python", "scripts/collect_trends.py"], "collect_trends.py")
run(["python", "scripts/collect_news.py"], "collect_news.py")
print(f"\nFIN DEL PIPELINE.\nHora final: {datetime.now()}")