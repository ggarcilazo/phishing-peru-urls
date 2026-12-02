# Cuaderno de decisiones

Sin asesor, esto es lo que sostiene la metodología. Anoten cada criterio con fecha y autor.

| ID | Fecha | Decisión | Motivo | Autor |
|---|---|---|---|---|
| D-001 | 2026-11-30 | Features solo del hostname, sin la ruta | Los legítimos de Tranco son dominios sin ruta; si usáramos la ruta, el modelo aprendería "tiene ruta = phishing" | Giovanni |
| D-002 | 2026-11-30 | Una fila por host (se eliminan duplicados) | Evita que una campaña con miles de URLs domine el dataset | Giovanni |
| D-003 | 2026-11-30 | División train/test por grupo de campaña | Evita fuga de datos entre variantes casi idénticas | Giovanni |
| D-004 | 2026-11-30 | Las marcas peruanas definen el subconjunto pero NO son feature | Evita circularidad en el experimento de generalización | Giovanni |
| D-005 | 2026-11-30 | Filtro de candidatas peruanas por reglas: marcas fuertes por subcadena, marcas cortas como palabra completa, BBVA/Scotiabank solo con señal de Perú, y `.pe` ya no cuenta por sí solo | El filtro simple daba 930 hosts con mucho ruido (plin en "ziplin", dominios .pe alojando phishing de Facebook). Tras ajustar quedaron 121; marcas cortas pegadas a otras letras se aceptan solo si el host trae una señal peruana (zonasegura, peru, reactiva) | Giovanni |
| D-006 | 2026-11-30 | Criterio de etiquetado: 1 = el host imita a una entidad o servicio peruano (no importa la extensión del dominio); 0 = no lo imita o es el sitio oficial; ? = no se puede saber solo con el host. | Criterio de etiquetado: 1 = el host imita a una entidad peruana; 0 = no; ? = duda | Giovanni |
| D-007 | 2026-11-30 | Se quita "www." del host antes de calcular features; se elimina la feature empieza_www | Los legítimos de Tranco no traen www. y el phishing sí; el modelo aprendería eso en vez de señales reales | Giovanni |
| D-008 | 2026-11-30 | De los legítimos peruanos de Tranco se excluyen hosts de apuestas, transmisión pirata y contenido adulto (lista EXCLUIR en 02_preparar_legitimos.py) | No son phishing, pero tampoco sitios de reputación clara; contarlos como "legítimos" distorsionaría los falsos positivos | Giovanni |
| D-009 | 2026-11-30 | XGBoost con scale_pos_weight (proporción de legítimos entre phishing) | Sin esto, XGBoost marcaba 198 de 296 dominios peruanos legítimos como phishing, mientras logreg y random forest ya compensaban el desbalance con class_weight | Giovanni |
| D-010 | 2026-11-30 | Grupo de control de 300 dominios sin sufijo peruano por cada una de .cl, .co, .mx y .ar, tomados al azar de Tranco dentro del mismo rango de ranking que los .pe | Separar el efecto "dominio regional poco conocido" del efecto "Perú" en los falsos positivos | Giovanni |
| D-011 | 2026-11-30 | Solo entran a la lista validada los hosts con 1 en ambas revisiones o con decisión conjunta 1; los hosts con "?" o en desacuerdo quedan fuera hasta que se decidan | Evita que el resultado dependa de un criterio individual y deja constancia de cuántos casos eran dudosos | Giovanni |
| D-012 | 2026-12-02 | Ampliar HOSTING_COMPARTIDO con glitch.me, web.app, firebaseapp.com, repl.co, 000webhostapp.com, pantheonsite.io, duckdns.org, herokuapp.com, azurewebsites.net y surge.sh | Muchos casos peruanos usan estos hostings gratuitos y sin esto se agrupaban en una sola campaña; también activa la feature hosting_compartido para esos dominios | Giovanni |
| D-013 | 2026-12-02 | El IC del recall peruano se calcula también con bootstrap por campaña (grupo) | Los casos de una misma campaña no son independientes y el IC por host es demasiado estrecho | Giovanni |
| D-014 | 2026-12-02 | No se excluyen del entrenamiento los 364 hosts de phishing con marcas ambiguas (bcp, yape, plin, olva, bbva, scotiabank) | Son el 0,08 % del entrenamiento y en una muestra de 30 solo 1 parecía peruano, así que su efecto esperado es mínimo | Giovanni |

## Pendientes por decidir

- Criterio final para los casos con etiqueta "?" tras comparar las revisiones de Gio y su compañero.


