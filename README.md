# phishing-peru-urls

¿Un modelo entrenado con datos globales de phishing detecta bien los ataques dirigidos a marcas peruanas?

Estudio de generalización con datos abiertos, costo 0, reproducible en una laptop.

## Estructura

```
data/raw/        datos descargados (NO se suben a GitHub)
data/external/   listas pequeñas hechas a mano (sí se suben)
data/interim/    resultados intermedios
data/processed/  dataset final (NO se sube)
src/             scripts numerados 01 a 08
docs/            manual del equipo y cuaderno de decisiones
results/         métricas del experimento
```

## Inicio rápido (flujo básico)

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows (en Linux/Mac: source .venv/bin/activate)
pip install -r requirements.txt

python src/01_contar_urls.py --entrada data/raw/phishing-links-ACTIVE.txt
python src/02_preparar_legitimos.py --top 50000
python src/03_construir_dataset.py --phishing data/raw/phishing-links-ACTIVE.txt
python src/04_modelos.py
```

Fuentes, fechas de descarga y licencias: ver `DATA_SOURCES.md`.
Guía paso a paso para el equipo: `docs/MANUAL_COMPANERO.md`.

## Reproducir los resultados del artículo

Requisitos: Python 3.10 o superior y `pip install -r requirements.txt`.

1. Descargar `phishing-links-ACTIVE.txt` de Phishing.Database (licencia MIT) y guardarlo en `data/raw/`. El corte del estudio se identifica por su SHA-256: `BE4A179B3AC92B7135595B459C2C9867FE681C12209489DD99517DB8407A67C6` (descargado el 29/11/2026, hora de Lima).
2. Descargar la lista Tranco 648JX (https://tranco-list.eu/list/648JX) y guardarla como `data/raw/tranco.csv`.
3. `python src/02_preparar_legitimos.py --top 50000` (usa la semilla `data/external/dominios_peru_legitimos.txt`)
4. `python src/03_construir_dataset.py --phishing data/raw/phishing-links-ACTIVE.txt`
5. `python src/04_modelos.py` (experimentos A, B y C)
6. `python src/06_bootstrap.py` (intervalos de confianza al 95 %)
7. `python src/08_complementario.py` (acuerdo con tres categorías y falsos positivos por sufijo)

La validación manual ya está incluida: `data/interim/revision_A.csv`, `data/interim/revision_B.csv`, `data/interim/decisiones_finales.csv` y `data/interim/peru_validadas.txt` (se regeneran con `src/05_comparar_revisiones.py`). Las decisiones metodológicas están en `docs/DECISIONES.md`, las fuentes de datos en `DATA_SOURCES.md` y los resultados finales en `results/`. Los datos brutos y la lista Tranco no se redistribuyen en este repositorio.

## Licencia

El código es MIT. Los datos conservan la licencia de su fuente original (ver `DATA_SOURCES.md`).
