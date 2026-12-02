"""Paso 7: chequeos de duplicados y contaminación, antes de escribir resultados.
Uso: python src/07_chequeos.py
Solo lee data/processed/dataset.csv; no modifica nada.
"""
import pandas as pd

from utils import MARCAS_PE_CORTAS, MARCAS_MULTINACIONALES, dominio_registrado

df = pd.read_csv("data/processed/dataset.csv", low_memory=False)
df = df[df["pais"].isna()]          # fuera los controles
ph = df[df["y"] == 1]
pe = ph[ph["peru"] == 1].copy()     # phishing peruano (prueba del experimento B)
tr = ph[ph["peru"] == 0].copy()     # phishing de entrenamiento

# --- 1. ¿Cuántos casos independientes hay realmente entre los peruanos? ---
pe["dominio"] = pe["host"].map(dominio_registrado)
pe["plantilla"] = (pe["host"].str.replace(r"^www\.", "", regex=True)
                   .str.replace(r"\d+", "0", regex=True))
print("=== 1. Independencia de los casos peruanos ===")
print(f"Hosts peruanos:                          {len(pe)}")
print(f"Plantillas distintas (sin www ni dígitos): {pe['plantilla'].nunique()}")
print(f"Dominios registrados distintos:          {pe['dominio'].nunique()}")
print("Dominios que más se repiten (los de hosting gratuito agrupan campañas distintas):")
print(pe["dominio"].value_counts().head(10).to_string())

# --- 2. ¿Hay phishing con marcas peruanas escondido en el entrenamiento? ---
print("\n=== 2. Posible phishing peruano dentro del entrenamiento ===")
marcas = MARCAS_PE_CORTAS + MARCAS_MULTINACIONALES
cont = {m: int(tr["host"].str.contains(m, regex=False).sum()) for m in marcas}
print("Hosts de entrenamiento (peru=0, phishing) que contienen cada marca como subcadena:")
print(pd.Series(cont).sort_values(ascending=False).to_string())
patron = "|".join(marcas)
sospechosos = tr[tr["host"].str.contains(patron)]
print(f"\nTotal de hosts con alguna marca: {len(sospechosos)} de {len(tr)} en entrenamiento")
print("Muestra de 30 para revisar a ojo:")
print(sospechosos["host"].sample(min(30, len(sospechosos)), random_state=1).to_string(index=False))