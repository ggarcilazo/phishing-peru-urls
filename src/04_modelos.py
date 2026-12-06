"""Paso 4: entrena y evalúa. Dos experimentos:
 A) Global: división por GRUPO (campaña) para evitar fuga de datos.
 B) Generalización: entrena sin filas peruanas, prueba solo en peruanas.
Uso: python src/04_modelos.py
"""
import json

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import GroupShuffleSplit
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

df = pd.read_csv("data/processed/dataset.csv", low_memory=False)
X_cols = [c for c in df.columns if c not in ("host", "y", "peru", "grupo", "pais")]
ctrl = df[df["pais"].notna()].copy()   # controles: solo se usan para prueba
df = df[df["pais"].isna()].copy()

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


def metricas(y, p):
    return {"precision": float(precision_score(y, p, zero_division=0)),
            "recall": float(recall_score(y, p, zero_division=0)),
            "f1": float(f1_score(y, p, zero_division=0)), "n": int(len(y))}


res = {"A_global_por_grupo": {}, "B_generalizacion_peru": {}, "C_control_falsos_positivos": {}}

gss = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
tr, te = next(gss.split(df, df["y"], groups=df["grupo"]))
for nombre, m in modelos().items():
    m.fit(df.iloc[tr][X_cols], df.iloc[tr]["y"])
    y_te = df.iloc[te]["y"]
    p_te = m.predict(df.iloc[te][X_cols])
    r = metricas(y_te, p_te)
    r["fpr"] = float(((p_te == 1) & (y_te == 0)).sum() / max((y_te == 0).sum(), 1))
    r["auc"] = float(roc_auc_score(y_te, m.predict_proba(df.iloc[te][X_cols])[:, 1]))
    res["A_global_por_grupo"][nombre] = r

train, test = df[df["peru"] == 0], df[df["peru"] == 1]
grupos_fuera = set(test["grupo"]) | set(df.loc[df["peru"] == -1, "grupo"])
train = train[~train["grupo"].isin(grupos_fuera)]   # sin fuga: ningun grupo de la prueba queda en el entrenamiento
print("Entrenamiento B:", len(train), "filas; prueba B:", len(test), "filas")
errores = []
if len(test):
    for nombre, m in modelos().items():
        m.fit(train[X_cols], train["y"])
        p = m.predict(test[X_cols])
        r = metricas(test["y"], p)
        r["n_phishing_peru"] = int((test["y"] == 1).sum())
        r["falsos_positivos_legitimos_peru"] = int(((p == 1) & (test["y"] == 0)).sum())
        for h, y_real, y_pred in zip(test["host"], test["y"], p):
            if y_real != y_pred:
                errores.append({"modelo": nombre, "host": h, "real": int(y_real), "pred": int(y_pred)})
        res["B_generalizacion_peru"][nombre] = r
        legit_pe = test[test["y"] == 0]
        ctl = {"peru": float((m.predict(legit_pe[X_cols]) == 1).mean())}
        for pais, g in ctrl.groupby("pais"):
            ctl[pais] = float((m.predict(g[X_cols]) == 1).mean())
        res["C_control_falsos_positivos"][nombre] = ctl
else:
    print("AVISO: no hay filas peruanas para el experimento B.")

pd.DataFrame(errores).to_csv("results/errores_B.csv", index=False)

with open("results/metricas.json", "w", encoding="utf-8") as f:
    json.dump(res, f, indent=2, ensure_ascii=False)
print(json.dumps(res, indent=2, ensure_ascii=False))
