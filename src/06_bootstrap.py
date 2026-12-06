"""Paso 6: intervalos de confianza (bootstrap) para saber qué diferencias son reales.

Reentrena los modelos como en el experimento B (sin filas peruanas) y calcula, con IC 95 %:
  - tasa de falsos positivos en legítimos de cada grupo (Perú, ar, cl, co, mx)
  - diferencia de tasas Perú menos cada control (si el IC no incluye 0, la diferencia es real)
  - recall sobre el phishing peruano

Uso: python src/06_bootstrap.py
Salida: results/bootstrap.csv
"""
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

N_BOOT = 2000
rng = np.random.default_rng(42)

df = pd.read_csv("data/processed/dataset.csv", low_memory=False)
X_cols = [c for c in df.columns if c not in ("host", "y", "peru", "grupo", "pais")]
ctrl = df[df["pais"].notna()].copy()
df = df[df["pais"].isna()].copy()
train, test = df[df["peru"] == 0], df[df["peru"] == 1]
grupos_fuera = set(test["grupo"]) | set(df.loc[df["peru"] == -1, "grupo"])
train = train[~train["grupo"].isin(grupos_fuera)]   # sin fuga: ningun grupo de la prueba queda en el entrenamiento
print("Entrenamiento B:", len(train), "filas; prueba B:", len(test), "filas")


def modelos():
    m = {
        "logreg": make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000, class_weight="balanced")),
        "random_forest": RandomForestClassifier(n_estimators=300, class_weight="balanced",
                                                random_state=42, n_jobs=-1),
    }
    try:
        from xgboost import XGBClassifier
        m["xgboost"] = XGBClassifier(n_estimators=300, max_depth=6, learning_rate=0.1,
                                     eval_metric="logloss", random_state=42,
                                     scale_pos_weight=(df["y"] == 0).sum() / (df["y"] == 1).sum())
    except ImportError:
        print("xgboost no instalado: se omite.")
    return m


def remuestras(v):
    """Tasa de 1s en N_BOOT remuestreos con reemplazo del vector v (0/1)."""
    idx = rng.integers(0, len(v), size=(N_BOOT, len(v)))
    return v[idx].mean(axis=1)


def ic(x):
    return np.percentile(x, 2.5), np.percentile(x, 97.5)


filas = []
for nombre, m in modelos().items():
    m.fit(train[X_cols], train["y"])
    pred = lambda d: (m.predict(d[X_cols]) == 1).astype(int)

    # Falsos positivos: legítimos peruanos y cada grupo de control
    grupos = {"peru": pred(test[test["y"] == 0])}
    for pais, g in ctrl.groupby("pais"):
        grupos[pais] = pred(g)
    boot = {g: remuestras(v) for g, v in grupos.items()}

    for g, v in grupos.items():
        lo, hi = ic(boot[g])
        filas.append({"modelo": nombre, "medida": f"FPR_{g}", "n": len(v), "valor": v.mean(),
                      "ic95_bajo": lo, "ic95_alto": hi, "ic_excluye_0": ""})
    for g in grupos:
        if g == "peru":
            continue
        dif = boot["peru"] - boot[g]
        lo, hi = ic(dif)
        filas.append({"modelo": nombre, "medida": f"dif_FPR_peru_menos_{g}", "n": len(grupos["peru"]),
                      "valor": grupos["peru"].mean() - grupos[g].mean(),
                      "ic95_bajo": lo, "ic95_alto": hi, "ic_excluye_0": bool(lo > 0 or hi < 0)})

    # Recall sobre el phishing peruano
    tp = test[test["y"] == 1]
    v = pred(tp)
    lo, hi = ic(remuestras(v))
    filas.append({"modelo": nombre, "medida": "recall_phishing_peru", "n": len(v), "valor": v.mean(),
                  "ic95_bajo": lo, "ic95_alto": hi, "ic_excluye_0": ""})
    cod, ig = np.unique(tp["grupo"].values, return_inverse=True)
    sumas, cuentas = np.bincount(ig, weights=v), np.bincount(ig)
    sel = rng.integers(0, len(cod), size=(N_BOOT, len(cod)))
    lo, hi = ic(sumas[sel].sum(axis=1) / cuentas[sel].sum(axis=1))
    filas.append({"modelo": nombre, "medida": "recall_phishing_peru_por_campana", "n": len(cod),
                  "valor": v.mean(), "ic95_bajo": lo, "ic95_alto": hi, "ic_excluye_0": ""})
    dud = df[df["peru"] == -1]   # sensibilidad: dudosos contados como phishing peruano
    if len(dud):
        v2 = np.concatenate([v, pred(dud)])
        lo, hi = ic(remuestras(v2))
        filas.append({"modelo": nombre, "medida": "recall_sensibilidad_con_dudosos", "n": len(v2),
                      "valor": v2.mean(), "ic95_bajo": lo, "ic95_alto": hi, "ic_excluye_0": ""})
    
out = pd.DataFrame(filas)
out.to_csv("results/bootstrap.csv", index=False)
pd.set_option("display.width", 200)
print(out.round(3).to_string(index=False))