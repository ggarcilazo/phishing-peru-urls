"""Paso 8: analisis complementario (no cambia ningun resultado anterior).
 1) Acuerdo entre anotadores con "?" como tercera categoria (kappa de Cohen y PABAK).
 2) Falsos positivos de los legitimos .pe por sufijo (edu.pe, gob.pe, com.pe, otros).
Uso: python src/08_complementario.py
Lee: results/acuerdo.json, data/processed/dataset.csv, results/errores_B.csv
Escribe: results/acuerdo_3cat.json, results/analisis_sufijo.csv
"""
import json

import numpy as np
import pandas as pd

with open("results/acuerdo.json", encoding="utf-8") as f:
    m = json.load(f)["matriz"]
cats = ["0", "1", "?"]
M = np.array([[m[r][c] for c in cats] for r in cats], dtype=float)
n = M.sum()
po = np.trace(M) / n
pe = (M.sum(axis=1) * M.sum(axis=0)).sum() / n ** 2
kappa = (po - pe) / (1 - pe)
pabak = (len(cats) * po - 1) / (len(cats) - 1)
res = {"n": int(n), "coincidencia_pct": round(float(100 * po), 1),
       "kappa_3_categorias": round(float(kappa), 3), "pabak_3_categorias": round(float(pabak), 3)}
with open("results/acuerdo_3cat.json", "w", encoding="utf-8") as f:
    json.dump(res, f, indent=2)
print(res)

df = pd.read_csv("data/processed/dataset.csv", low_memory=False)
df = df[df["pais"].isna()]
t = df[(df["peru"] == 1) & (df["y"] == 0)].copy()


def sufijo(h):
    for s in ("edu.pe", "gob.pe", "com.pe"):
        if h.endswith("." + s):
            return s
    return "otros .pe"


t["sufijo"] = t["host"].map(sufijo)
err = pd.read_csv("results/errores_B.csv")
fp = err[err["real"] == 0].copy()
fp["sufijo"] = fp["host"].map(sufijo)
tab = t["sufijo"].value_counts().rename("n_legitimos").to_frame()
for modelo, g in fp.groupby("modelo"):
    tab["FP_" + modelo] = g["sufijo"].value_counts()
tab = tab.fillna(0).astype(int)
for modelo in fp["modelo"].unique():
    tab["FPR_pct_" + modelo] = (100 * tab["FP_" + modelo] / tab["n_legitimos"]).round(1)
tab.to_csv("results/analisis_sufijo.csv")
print(tab.to_string())
print("Total legitimos .pe:", len(t))
