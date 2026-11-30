# Manual paso a paso (para el compañero)

Regla del equipo: al terminar cada paso, avisa los resultados antes de pasar al siguiente.
No avances si algo no cuadra.

## Paso 0. Requisitos (una sola vez)

- Python 3.10 o superior, Git y VS Code.
- Cuenta de GitHub (aceptar la invitación al repositorio).
- NUNCA pegues claves o tokens en chats, código o commits. Las claves van en `.env`, que está ignorado por Git.

## Paso 1. Clonar y preparar el entorno

```powershell
git clone https://github.com/ggarcilazo/phishing-peru-urls.git
cd phishing-peru-urls
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Verificación: `python -c "import pandas, sklearn, tldextract; print('ok')"` debe imprimir `ok`.

## Paso 2. Poner los datos de phishing

1. Descargar `phishing-links-ACTIVE.txt` desde la tabla "File Sources" de Phishing.Database (columna "Official Source", NO la de checksums).
2. Guardarlo en `data/raw/`.
3. Si `ALL-phishing-links.tar.gz` da error 503, reintentar otro día u otra hora. Mientras tanto se trabaja con el ACTIVE.
4. Anotar en `DATA_SOURCES.md`: fecha de descarga, versión que muestra la página y licencia.

Verificación: el archivo debe abrirse como texto con una URL por línea.

## Paso 3. Contar URLs peruanas (el paso clave)

```powershell
python src/01_contar_urls.py --entrada data/raw/phishing-links-ACTIVE.txt
```

Reportar al equipo estos 4 números que imprime el script: total de URLs, hosts únicos, URLs candidatas peruanas y hosts únicos candidatos.

## Paso 4. Revisión manual (los dos, por separado)

1. Abrir `data/interim/muestra_revision_manual.csv`.
2. Cada persona llena SU columna (`etiqueta_A` o `etiqueta_B`) sin mirar la del otro:
   - `1` = el sitio realmente imita algo peruano (banco, Yape, SUNAT, etc.).
   - `0` = no es peruano (falso positivo del filtro).
   - `?` = duda.
3. NO abrir los enlaces en el navegador normal. Si necesitan inspeccionar uno, hacerlo en una máquina virtual o con un servicio de análisis de URLs. Mirar solo el texto del host suele bastar.
4. Calcular cuántos coinciden entre A y B y cuántos de los 50 son realmente peruanos.
5. Los hosts confirmados por ambos se guardan en `data/interim/peru_validadas.txt` (uno por línea).

Anotar en `docs/DECISIONES.md` el criterio usado para decidir "dirigido a Perú" (D-005).

## Paso 5. Dominios legítimos

1. Descargar la lista Tranco desde tranco-list.eu y guardarla como `data/raw/tranco.csv` (columnas: rank,dominio, sin encabezado).
2. Revisar y ampliar `data/external/dominios_peru_legitimos.txt`, verificando cada dominio a mano.
3. Ejecutar:

```powershell
python src/02_preparar_legitimos.py --top 50000
```

## Paso 6. Construir el dataset

```powershell
python src/03_construir_dataset.py --phishing data/raw/phishing-links-ACTIVE.txt
```

Debe mostrar cuántas filas hay por clase (`y`: 1 = phishing, 0 = legítimo) y por origen peruano (`peru`). Reportar esa tabla.

## Paso 7. Modelos

```powershell
python src/04_modelos.py
```

Genera `results/metricas.json`. Si el experimento B (peruanos) trae muy pocos casos, es una limitación que se declara en el artículo, no un error.

## Paso 8. Subir cambios a GitHub

```powershell
git add .
git status          # revisar que NO aparezcan .env ni archivos de data/raw
git commit -m "Describe lo que hiciste"
git push
```

Si `git status` muestra `.env` o datos pesados, no hagas commit y avisa.

## Entregables que el equipo debe traer de vuelta

- Los 4 números del Paso 3.
- Cuántas de las 50 revisadas a mano son realmente peruanas, y el nivel de acuerdo entre A y B.
- La tabla del Paso 6.
- `results/metricas.json`.
