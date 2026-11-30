# Cuaderno de decisiones

Sin asesor, esto es lo que sostiene la metodología. Anoten cada criterio con fecha y autor.

| ID | Fecha | Decisión | Motivo | Autor |
|---|---|---|---|---|
| D-001 | | Features solo del hostname, sin la ruta | Los legítimos de Tranco son dominios sin ruta; si usáramos la ruta, el modelo aprendería "tiene ruta = phishing" | |
| D-002 | | Una fila por host (se eliminan duplicados) | Evita que una campaña con miles de URLs domine el dataset | |
| D-003 | | División train/test por grupo de campaña | Evita fuga de datos entre variantes casi idénticas | |
| D-004 | | Las marcas peruanas definen el subconjunto pero NO son feature | Evita circularidad en el experimento de generalización | |
| D-005 | 2026-11-30 | Filtro de candidatas peruanas por reglas: marcas fuertes por subcadena, marcas cortas como palabra completa, BBVA/Scotiabank solo con señal de Perú, y `.pe` ya no cuenta por sí solo | El filtro simple daba 930 hosts con mucho ruido (plin en "ziplin", dominios .pe alojando phishing de Facebook). Tras ajustar quedaron 121 | Gio |
| D-006 | 2026-11-30 | Criterio de etiquetado: 1 = el host imita a una entidad peruana; 0 = no; ? = duda | Evita que cada uno etiquete con su propio criterio | Gio |


## Pendientes por decidir

- Tamaño de la lista de legítimos (top 50 000 por defecto).
- Si se ampliará la lista de dominios peruanos legítimos (hoy son solo 13, así que los falsos positivos en Perú se medirán con muy poca muestra).


