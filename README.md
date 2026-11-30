# phishing-peru-urls

¿Un modelo entrenado con datos globales de phishing detecta bien los ataques dirigidos a marcas peruanas?

Estudio de generalización con datos abiertos, costo 0, reproducible en una laptop.

## Estructura

```
data/raw/        datos descargados (NO se suben a GitHub)
data/external/   listas pequeñas hechas a mano (sí se suben)
data/interim/    resultados intermedios
data/processed/  dataset final (NO se sube)
src/             scripts numerados 01 a 04
docs/            manual del equipo y cuaderno de decisiones
results/         métricas del experimento
```

## Cómo reproducir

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

## Licencia

El código es MIT. Los datos conservan la licencia de su fuente original (ver `DATA_SOURCES.md`).
