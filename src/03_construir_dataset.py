"""Paso 3: construye el dataset con features de hostname, etiqueta y grupo de campaña.
Uso: python src/03_construir_dataset.py --phishing data/raw/phishing-links-ACTIVE.txt
Opcional: data/interim/peru_validadas.txt (un host por línea, confirmados a mano por los dos).
"""
import argparse
import os

import pandas as pd

from utils import candidata_peru, features_host, grupo, host

ap = argparse.ArgumentParser()
ap.add_argument("--phishing", required=True)
ap.add_argument("--legitimos", default="data/interim/legitimos.csv")
ap.add_argument("--peru-validadas", default="data/interim/peru_validadas.txt")
a = ap.parse_args()

with open(a.phishing, encoding="utf-8", errors="ignore") as f:
    lineas = [l.strip() for l in f if l.strip() and not l.startswith("#")]
ph = pd.DataFrame({"url": lineas})
ph["host"] = ph["url"].map(host)
ph = ph[ph["host"] != ""].drop_duplicates("host")   # 1 fila por host (D-002)
ph["y"] = 1

if os.path.exists(a.peru_validadas):
    with open(a.peru_validadas, encoding="utf-8") as f:
        val = {l.strip().lower() for l in f if l.strip()}
    ph["peru"] = ph["host"].isin(val).astype(int)
    print(f"Peruanos usando lista validada a mano: {int(ph['peru'].sum())}")
    _f = "data/interim/desacuerdos_para_discutir.csv"
    if os.path.exists(_f):
        dud = set(pd.read_csv(_f, sep=";", dtype=str, encoding="utf-8-sig")["host"].str.strip().str.lower()) - val
        ph.loc[ph["host"].isin(dud), "peru"] = -1   # dudosos: fuera de entrenamiento y de prueba
        n_dud = int((ph["peru"] == -1).sum())
        print(f"Dudosos marcados con peru = -1: {n_dud}")
else:
    ph["peru"] = ph["host"].map(candidata_peru).astype(int)
    print("AVISO: usando candidatas automáticas (sin validar a mano).")

lg = pd.read_csv(a.legitimos)[["host", "peru", "pais"]]
lg["y"] = 0

df = pd.concat([ph[["host", "y", "peru"]], lg], ignore_index=True).drop_duplicates("host")
df["pais"] = df["pais"].fillna("")
feats = pd.DataFrame([features_host(h) for h in df["host"]])
df = pd.concat([df.reset_index(drop=True), feats], axis=1)
df["grupo"] = df["host"].map(grupo)

df.to_csv("data/processed/dataset.csv", index=False)
print(df.groupby(["y", "peru", "pais"]).size().rename("filas"))
print(f"Grupos distintos: {df['grupo'].nunique()}")
