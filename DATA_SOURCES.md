# Fuentes de datos

Completar una fila por cada descarga. Sin esto el estudio no es reproducible.

| Fuente | Archivo | Fecha de descarga | Versión/checksum | Licencia o términos | Notas |
|---|---|---|---|---|---|
| Phishing.Database | phishing-links-ACTIVE.txt | 2026-11-29 22:42 (hora de Lima; 2026-11-30 03:42 UTC) | SHA-256 BE4A179B3AC92B7135595B459C2C9867FE681C12209489DD99517DB8407A67C6 (la lista no publica versión) | MIT | Solo enlaces activos el día de la descarga. 789 054 URLs, 436 843 hosts únicos |
| Phishing.Database | ALL-phishing-links.tar.gz | No se usó | No aplica | MIT | Dio error 503; se trabajó con el archivo ACTIVE |
| Tranco | tranco.csv | 2026-11-29 23:34 (hora de Lima) | Lista 648JX (https://tranco-list.eu/list/648JX) | Mixta: combina fuentes con licencias distintas; no se redistribuye | Se usan las primeras 50 000 filas, hasta 300 dominios .pe y 300 por cada control (.cl, .co, .mx, .ar) |
| Semilla peruana | data/external/dominios_peru_legitimos.txt | 2026-11-30 | n/a | Elaboración propia | Verificar a mano cada dominio |

## Limitaciones conocidas (para la sección del artículo)

- PhishTank cerró nuevos registros, por eso no se usa.
- Usar solo enlaces ACTIVOS introduce un sesgo temporal: el dataset es una foto de un día.
- El filtro por marca en el hostname subestima el phishing peruano que no nombra la marca.
- Hay campañas masivas casi idénticas; por eso la división train/test es por grupo.
- Algunas entradas de los feeds son ruido (clones de práctica en github.io, por ejemplo).
- Hosts de BBVA o Scotiabank sin señal explícita de Perú quedan fuera del subconjunto peruano, aunque algunos podrían ser de Perú.
- Los legítimos peruanos se definen por terminar en .pe, mientras que el phishing peruano se define por imitar una marca; el modelo podría aprender parte de esa diferencia.
- Los legítimos de entrenamiento (top 50 000 de Tranco) son dominios muy populares y cortos, distintos a un dominio .pe promedio; esto puede inflar los falsos positivos en Perú.
- Validez del control: las medianas de ranking de los dominios de control (.ar 106 879, .cl 124 925, .co 122 317, .mx 116 142) están a menos de 10 % de la de los .pe (114 080).
- Chequeo de contaminación: de 436 722 hosts de phishing de entrenamiento, 364 contienen marcas ambiguas (bcp, yape, plin, olva, bbva, scotiabank); en una muestra de 30, solo 1 parecía dirigido a Perú, y el resto era ruido de subcadenas o phishing de otros países.
- El filtro peruano tiene falsos negativos reales, por ejemplo hosts donde "pe" va pegado a otra palabra (enlinepe).