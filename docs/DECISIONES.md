# Cuaderno de decisiones

Sin asesor, esto es lo que sostiene la metodología. Anoten cada criterio con fecha y autor.

| ID | Fecha | Decisión | Motivo | Autor |
|---|---|---|---|---|
| D-001 | | Features solo del hostname, sin la ruta | Los legítimos de Tranco son dominios sin ruta; si usáramos la ruta, el modelo aprendería "tiene ruta = phishing" | |
| D-002 | | Una fila por host (se eliminan duplicados) | Evita que una campaña con miles de URLs domine el dataset | |
| D-003 | | División train/test por grupo de campaña | Evita fuga de datos entre variantes casi idénticas | |
| D-004 | | Las marcas peruanas definen el subconjunto pero NO son feature | Evita circularidad en el experimento de generalización | |
| D-005 | | (pendiente) Criterio de "dirigido a Perú" tras la revisión manual | | |

## Pendientes por decidir

- Tamaño de la lista de legítimos (top 50 000 por defecto).
- Si se ampliará la lista de dominios peruanos legítimos (hoy son solo 13, así que los falsos positivos en Perú se medirán con muy poca muestra).
