---
tipo: registro-dudas
proyecto: phishing-peru-urls
tags:
  - etiquetado
  - dudas
  - entregable
---

# Dudas de Etiquetado (`revision_B.csv`)

Registro de los hosts de los **121 casos** de [[03 - Revisión Manual (revision_B)]] que generaron duda, ambigüedad o corresponden a casos trampa (legítimos / falsos positivos). Este documento forma parte de los **entregables** del equipo.

## Criterio rápido de referencia

- `1`: imita claramente a una entidad o servicio peruano (ej. `zonasegura-viainterbank.com`).
- `0`: no es peruano, o es el sitio legítimo (ej. `millennium-bcp.com`, banco portugués).
- `?`: no se puede saber solo con el host (ej. `sunat2003.github.io`).

## Registro de hosts dudosos y casos límite

| # | Host | Etiqueta puesta (`1` / `0` / `?`) | Por qué generó duda |
| :-: | :--- | :-: | :--- |
| 1 | `11121bcp--cieudabol.repl.co` | `?` | Contiene `bcp`, pero `cieudabol` remite a UDABOL (Bolivia, donde también opera BCP Bolivia) alojado en Replit; solo con el host no se distingue si apunta a Perú, Bolivia o un proyecto académico/prueba. |
| 2 | `campusvirtual.sunarp.gob.pe` | `0` | Caso trampa de sitio legítimo: pertenece al dominio oficial `.gob.pe` de la SUNARP en Perú (no es phishing). |
| 3 | `dev-ficohsainterbank.pantheonsite.io` | `0` | Contiene la palabra `interbank`, pero corresponde a Grupo Ficohsa (banco centroamericano cuya banca en línea se denomina Interbanca), no a Interbank Perú. |
| 4 | `serpostale.justns.ru` | `?` | Puede interpretarse como `serpost` + sufijo o como el término `postale` (italiano/francés) en un dominio `.ru`; solo con el host no queda claro si imita a Serpost Perú. |
| 5 | `interbankasesoriaparati.pe` | `?` | Usa la marca Interbank bajo `.pe` con frase tipo campaña ("asesoría para ti"), por lo que solo viendo el host no se descarta al 100 % que haya sido un micrositio de campaña frente a phishing (el dominio oficial principal es `interbank.pe`). |
| 6 | `interbankingg.weebly.com` | `?` | `interbankingg` puede aludir a Interbanking (Argentina) o a un término genérico de banca interbancaria, sin referencia clara a Interbank Perú. |
| 7 | `sunat2003.github.io` | `?` | Ejemplo explícito del manual: aunque incluye `sunat`, está alojado en GitHub Pages con un número (`2003`) y solo leyendo el host no puede determinarse si es suplantación o proyecto personal/estudiantil. |
| 8 | `ultra-tall-cow-bcp.glitch.me` | `?` | Subdominio autogenerado por Glitch con `-bcp` sin `via`, `peru` ni otro indicador peruano; podría ser BCP Perú, BCP Bolivia, Millennium BCP o una prueba. |
| 9 | `userpost-pruebas-4546787.000webhostapp.com` | `0` | Falso positivo por coincidencia de subcadena (`serpost` dentro de `u-serpost-pruebas`); además indica explícitamente que es un entorno de pruebas. |
| 10 | `interbankconciertos.apps-interbank.com`, `interbanktepremia.apps-interbank.com`, `www.interbankconciertos.apps-interbank.com` | `1` | Dominio `.com` no oficial (`interbank.pe` es el oficial) usando nombres de campañas de Interbank Perú (conciertos/premios). Duda menor: sin WHOIS no se descarta al 100 % un micrositio externo de marketing, aunque se clasifica como `1` por imitación de marca fuera del dominio oficial. |
| 11 | `www.canaisdigitais.app.interbankpe.net` | `1` | `interbankpe.net` apunta claramente a Interbank Perú fuera del `.pe` oficial, pero el subdominio `canaisdigitais` está en portugués (posible reutilización de plantilla/kit de phishing). |

---

## Notas relacionadas

- [[00 - Índice del Proyecto]]
- [[03 - Revisión Manual (revision_B)]]
