# Fuentes de datos

Completar una fila por cada descarga. Sin esto el estudio no es reproducible.

| Fuente | Archivo | Fecha de descarga | Versión/checksum | Licencia o términos | Notas |
|---|---|---|---|---|---|
| Phishing.Database | phishing-links-ACTIVE.txt | AAAA-MM-DD | (versión mostrada en la página) | MIT (verificar en su repo) | Solo enlaces activos el día de la descarga |
| Phishing.Database | ALL-phishing-links.tar.gz | pendiente | pendiente | MIT | Dio error 503; reintentar |
| OpenPhish (feed comunitario) | (anotar) | AAAA-MM-DD | n/a | REVISAR términos de uso | No redistribuir URLs crudas si los términos lo limitan |
| Tranco | tranco.csv | AAAA-MM-DD | ID de lista Tranco | Revisar en tranco-list.eu | Dominios legítimos |
| Semilla peruana | data/external/dominios_peru_legitimos.txt | AAAA-MM-DD | n/a | Elaboración propia | Verificar a mano cada dominio |

## Limitaciones conocidas (para la sección del artículo)

- PhishTank cerró nuevos registros, por eso no se usa.
- Usar solo enlaces ACTIVOS introduce un sesgo temporal: el dataset es una foto de un día.
- El filtro por marca en el hostname subestima el phishing peruano que no nombra la marca.
- Hay campañas masivas casi idénticas; por eso la división train/test es por grupo.
- Algunas entradas de los feeds son ruido (clones de práctica en github.io, por ejemplo).
- Hosts de BBVA o Scotiabank sin señal explícita de Perú quedan fuera del subconjunto peruano, aunque algunos podrían ser de Perú