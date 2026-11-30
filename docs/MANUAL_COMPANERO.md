# Manual paso a paso (para el compañero)
Estado actual (30/11/2026): por ahora lo único que tienes que hacer es la revisión manual de 121 hosts (Pasos 1 y 3-4). Los Pasos 2, 5, 6 y 7 los haremos después, cuando los dos terminen de etiquetar. No subas nada a GitHub hasta que Gio te avise.

Regla del equipo: al terminar cada paso, avisa los resultados antes de pasar al siguiente.
No avances si algo no cuadra.

## Paso 0. Requisitos (una sola vez)

- Python 3.10 o superiorPython 3.10 o superior, GitHub Desktop y un editor (VS Code o Excel para el CSV), Git y VS Code.
- Cuenta de GitHub (aceptar la invitación al repositorio).
- NUNCA pegues claves o tokens en chats, código o commits. Las claves van en `.env`, que está ignorado por Git.

## Paso 1. Clonar y preparar el entorno

En GitHub Desktop: File > Clone repository, elige phishing-peru-urls y la carpeta donde guardarlo. Luego, en una terminal dentro de esa carpeta, crea el entorno e instala (la primera vez que importe scikit-learn tarda más de un minuto, no lo canceles):

```powershell
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Si solo va a etiquetar, ni siquiera necesita el entorno de Python todavía, pero no estorba tenerlo.

Verificación: `python -c "import pandas, sklearn, tldextract; print('ok')"` debe imprimir `ok`.

## Paso 2. Poner los datos de phishing

1. Descargar `phishing-links-ACTIVE.txt` desde la tabla "File Sources" de Phishing.Database (columna "Official Source", NO la de checksums).
2. Guardarlo en `data/raw/`.
3. Si `ALL-phishing-links.tar.gz` da error 503, reintentar otro día u otra hora. Mientras tanto se trabaja con el ACTIVE.
4. Anotar en `DATA_SOURCES.md`: fecha de descarga, versión que muestra la página y licencia.

Verificación: el archivo debe abrirse como texto con una URL por línea.

## Paso 3-4. Revisión manual (tú solo, sin ver la de Gio)

1. En GitHub Desktop pulsa **Fetch origin** y luego **Pull origin**, para bajar `data/interim/revision_manual_completa.csv`.
2. En el Explorador, copia ese archivo en la misma carpeta y renombra la copia como `revision_B.csv`.
3. Ábrelo y llena solo la columna `etiqueta_B` con este criterio:
   - `1` = el host imita claramente a una entidad o servicio peruano. Ejemplo: `zonasegura-viainterbank.com`.
   - `0` = no es peruano, o es el sitio legítimo. Ejemplo: `millennium-bcp.com` (banco portugués).
   - `?` = no se puede saber solo con el host. Ejemplo: `sunat2003.github.io`.
4. No abras los enlaces en el navegador. Con leer el host alcanza.
5. Guarda como **CSV UTF-8**. No marques ni subas `revision_B.csv` en GitHub Desktop hasta que Gio te lo indique.
6. Anota aparte los hosts en los que dudaste y por qué.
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

En GitHub Desktop, pestaña Changes: marca solo los archivos que tocaste, revisa que no aparezca .env ni nada de data/raw, escribe un resumen, pulsa Commit to main y luego Push origin.

Si en Changes aparece .env o archivos de data/raw, no hagas commit y avisa.

## Entregables que el equipo debe traer de vuelta

- revision_B.csv completo (121 filas), cuando Gio te lo pida.
- La nota con los hosts que te dieron duda.
