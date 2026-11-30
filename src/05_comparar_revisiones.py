"""Paso 5: compara las revisiones manuales de A y B, mide el acuerdo y genera la lista validada.

Entradas (en data/interim/):
  revision_A.csv            columnas: host;etiqueta_A  (A llena etiqueta_A)
  revision_B.csv            columnas: host;etiqueta_B  (B llena etiqueta_B)
  decisiones_finales.csv    OPCIONAL: columnas host;decision_final (1 o 0), con lo que
                            acuerden entre los dos para los hosts en desacuerdo o con "?"

Salidas:
  data/interim/desacuerdos_para_discutir.csv   hosts donde no coinciden o hay "?"
  data/interim/peru_validadas.txt              hosts confirmados como dirigidos a Perú
  results/acuerdo.json                         métricas de acuerdo para el artículo

Uso: python src/05_comparar_revisiones.py
"""
import argparse
import json
import os

import pandas as pd
from sklearn.metrics import cohen_kappa_score

ap = argparse.ArgumentParser()
ap.add_argument("--a", default="data/interim/revision_A.csv")
ap.add_argument("--b", default="data/interim/revision_B.csv")
ap.add_argument("--decisiones", default="data/interim/decisiones_finales.csv")
a = ap.parse_args()

VALIDOS = {"1", "0", "?"}


def leer(ruta, col):
    """Lee el CSV (separador ; o , según lo guarde Excel) y normaliza etiquetas."""
    with open(ruta, encoding="utf-8-sig") as f:
        sep = ";" if ";" in f.readline() else ","
    d = pd.read_csv(ruta, sep=sep, dtype=str, encoding="utf-8-sig").fillna("")
    d["host"] = d["host"].str.strip().str.lower()
    d[col] = d[col].str.strip()
    d = d[d["host"] != ""].drop_duplicates("host")
    return d[["host", col]]


A = leer(a.a, "etiqueta_A")
B = leer(a.b, "etiqueta_B")

# --- Validaciones: mejor parar que calcular con datos incompletos ---
for nombre, d, col in (("A", A, "etiqueta_A"), ("B", B, "etiqueta_B")):
    vacias = int((d[col] == "").sum())
    raras = d[(d[col] != "") & (~d[col].isin(VALIDOS))]
    if vacias:
        print(f"ERROR: {nombre} tiene {vacias} etiquetas vacías. Termina de etiquetar.")
    if len(raras):
        print(f"ERROR: {nombre} tiene valores no válidos (solo 1, 0 o ?):")
        print(raras.head(10).to_string(index=False))
    if vacias or len(raras):
        raise SystemExit(1)

solo_a = set(A["host"]) - set(B["host"])
solo_b = set(B["host"]) - set(A["host"])
if solo_a or solo_b:
    print(f"AVISO: hosts que están solo en A: {len(solo_a)}, solo en B: {len(solo_b)}. "
          "Se comparan únicamente los comunes. ¿Usaron la misma lista?")

M = A.merge(B, on="host", how="inner")
n = len(M)
coincide = M["etiqueta_A"] == M["etiqueta_B"]

# --- Métricas de acuerdo ---
res = {"n_hosts_comparados": n,
       "coincidencia_total_pct": round(100 * coincide.mean(), 1),
       "matriz": pd.crosstab(M["etiqueta_A"], M["etiqueta_B"]).to_dict()}

duros = M[M["etiqueta_A"].isin({"0", "1"}) & M["etiqueta_B"].isin({"0", "1"})]
res["n_sin_duda_en_ambos"] = len(duros)
if len(duros):
    po = float((duros["etiqueta_A"] == duros["etiqueta_B"]).mean())
    res["coincidencia_sin_duda_pct"] = round(100 * po, 1)
    # PABAK: kappa ajustado por prevalencia; útil cuando casi todo es "1"
    res["pabak"] = round(2 * po - 1, 3)
    if duros["etiqueta_A"].nunique() > 1 or duros["etiqueta_B"].nunique() > 1:
        res["kappa_cohen"] = round(float(cohen_kappa_score(duros["etiqueta_A"], duros["etiqueta_B"])), 3)
    else:
        res["kappa_cohen"] = None  # no definido: no hay variación en las etiquetas
res["n_con_duda_en_alguno"] = int((~M.index.isin(duros.index)).sum())

# --- Desacuerdos y casos con duda ---
discutir = M[(~coincide) | (M["etiqueta_A"] == "?") | (M["etiqueta_B"] == "?")].copy()
discutir["decision_final"] = ""
discutir.to_csv("data/interim/desacuerdos_para_discutir.csv", index=False, sep=";", encoding="utf-8-sig")

# --- Lista validada: 1 en ambos, o decisión final conjunta = 1 ---
ambos_1 = set(M.loc[(M["etiqueta_A"] == "1") & (M["etiqueta_B"] == "1"), "host"])
decididos_1, pendientes = set(), set(discutir["host"])
if os.path.exists(a.decisiones):
    with open(a.decisiones, encoding="utf-8-sig") as f:
        sep = ";" if ";" in f.readline() else ","
    D = pd.read_csv(a.decisiones, sep=sep, dtype=str, encoding="utf-8-sig").fillna("")
    D["host"] = D["host"].str.strip().str.lower()
    D["decision_final"] = D["decision_final"].str.strip()
    decididos = D[D["decision_final"].isin({"0", "1"})]
    decididos_1 = set(decididos.loc[decididos["decision_final"] == "1", "host"])
    pendientes -= set(decididos["host"])

validadas = sorted(ambos_1 | (decididos_1 & set(M["host"])))
with open("data/interim/peru_validadas.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(validadas) + "\n")

res["n_validadas_en_ambos"] = len(ambos_1)
res["n_validadas_por_decision_conjunta"] = len(decididos_1 & set(M["host"]) - ambos_1)
res["n_validadas_total"] = len(validadas)
res["n_pendientes_de_decision"] = len(pendientes)

os.makedirs("results", exist_ok=True)
with open("results/acuerdo.json", "w", encoding="utf-8") as f:
    json.dump(res, f, indent=2, ensure_ascii=False)

print(json.dumps(res, indent=2, ensure_ascii=False))
print(f"\nHosts a discutir: {len(discutir)} -> data/interim/desacuerdos_para_discutir.csv")
print(f"Lista validada: {len(validadas)} hosts -> data/interim/peru_validadas.txt")
if pendientes:
    print(f"AVISO: {len(pendientes)} hosts siguen sin decisión conjunta y NO están en la lista.")