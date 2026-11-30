"""Paso 1: cuenta URLs, detecta candidatas peruanas y genera muestra para revisión manual.
Uso: python src/01_contar_urls.py --entrada data/raw/phishing-links-ACTIVE.txt
"""
import argparse
from pathlib import Path

import pandas as pd

from utils import candidata_peru, host

ap = argparse.ArgumentParser()
ap.add_argument("--entrada", required=True)
ap.add_argument("--muestra", type=int, default=50)
a = ap.parse_args()

with open(a.entrada, encoding="utf-8", errors="ignore") as f:
    lineas = [l.strip() for l in f if l.strip() and not l.startswith("#")]
urls = pd.DataFrame({"url": lineas})
urls["host"] = urls["url"].map(host)
urls = urls[urls["host"] != ""]

cand = urls[urls["host"].map(candidata_peru)].copy()
print(f"Total URLs:                 {len(urls)}")
print(f"Hosts únicos:               {urls['host'].nunique()}")
print(f"URLs candidatas peruanas:   {len(cand)}")
print(f"Hosts únicos candidatos:    {cand['host'].nunique()}")

Path("data/interim").mkdir(parents=True, exist_ok=True)
cand.to_csv("data/interim/candidatas_peru.csv", index=False)

n = min(a.muestra, cand["host"].nunique())
m = cand.drop_duplicates("host").sample(n, random_state=42) if n else cand
m = m.assign(etiqueta_A="", etiqueta_B="")  # 1 = realmente dirigida a Perú, 0 = no, ? = duda
m.to_csv("data/interim/muestra_revision_manual.csv", index=False)
print("Guardado: data/interim/candidatas_peru.csv y muestra_revision_manual.csv")
