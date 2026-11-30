# Cuaderno de decisiones

Sin asesor, esto es lo que sostiene la metodología. Anoten cada criterio con fecha y autor.

| ID | Fecha | Decisión | Motivo | Autor |
|---|---|---|---|---|
| D-001 | 2026-11-30 | Features solo del hostname, sin la ruta | Los legítimos de Tranco son dominios sin ruta; si usáramos la ruta, el modelo aprendería "tiene ruta = phishing" | Giovanni |
| D-002 | 2026-11-30 | Una fila por host (se eliminan duplicados) | Evita que una campaña con miles de URLs domine el dataset | Giovanni |
| D-003 | 2026-11-30 | División train/test por grupo de campaña | Evita fuga de datos entre variantes casi idénticas | Giovanni |
| D-004 | 2026-11-30 | Las marcas peruanas definen el subconjunto pero NO son feature | Evita circularidad en el experimento de generalización | Giovanni |
| D-005 | 2026-11-30 | Filtro de candidatas peruanas por reglas: marcas fuertes por subcadena, marcas cortas como palabra completa, BBVA/Scotiabank solo con señal de Perú, y `.pe` ya no cuenta por sí solo | El filtro simple daba 930 hosts con mucho ruido (plin en "ziplin", dominios .pe alojando phishing de Facebook). Tras ajustar quedaron 121; marcas cortas pegadas a otras letras se aceptan solo si el host trae una señal peruana (zonasegura, peru, reactiva) | Gio |
| D-006 | 2026-11-30 | Criterio de etiquetado: 1 = el host imita a una entidad peruana; 0 = no; ? = duda | Evita que cada uno etiquete con su propio criterio | Giovanni |


## Pendientes por decidir

- Tamaño de la lista de legítimos (top 50 000 por defecto).
- Si se ampliará la lista de dominios peruanos legítimos (hoy son solo 13, así que los falsos positivos en Perú se medirán con muy poca muestra).


