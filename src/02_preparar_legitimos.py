"""Paso 2: arma la lista de dominios legítimos (Tranco + semilla peruana).
Descarga manual de Tranco: https://tranco-list.eu -> guardar como data/raw/tranco.csv (rank,dominio).
Uso: python src/02_preparar_legitimos.py --top 50000
"""
import argparse

import pandas as pd

ap = argparse.ArgumentParser()
ap.add_argument("--tranco", default="data/raw/tranco.csv")
ap.add_argument("--top", type=int, default=50000)
a = ap.parse_args()

t = pd.read_csv(a.tranco, header=None, names=["rank", "host"]).head(a.top)
t["origen"] = "tranco"
t["peru"] = 0

with open("data/external/dominios_peru_legitimos.txt", encoding="utf-8") as f:
    pe = [l.strip().lower() for l in f if l.strip() and not l.startswith("#")]
p = pd.DataFrame({"rank": None, "host": pe, "origen": "semilla_peru", "peru": 1})

out = pd.concat([t, p], ignore_index=True).drop_duplicates("host", keep="last")
out.to_csv("data/interim/legitimos.csv", index=False)
print(f"Legítimos: {len(out)} (peruanos: {int(out['peru'].sum())})")
