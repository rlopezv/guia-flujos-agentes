# Casos de uso y su composición

Cada caso se describe con la fórmula de elementos que lo compone. Usa la tabla como punto de partida: busca el caso más parecido al tuyo y adapta la fórmula.

| Caso de uso | Patrón | Elementos clave | Por qué esta combinación |
|---|---|---|---|
| **Atención al cliente de primer nivel** | `P3` | `H2` `S2` `S3` `O4` `G2` | Consultas de tipos distintos; cada ruta con su base de conocimiento. Escalado a humano para casos sensibles. |
| **Triaje de incidencias** | `P3` `P2` | `O3` `H2` `M1` pequeño`G3` | Alto volumen y decisiones simples: clasificar, priorizar, asignar. Prima el coste por unidad. |
| **Informe de investigación** | `P5` | `O1` `H1` búsqueda web`C2` `P6` | No se sabe cuántas fuentes hacen falta; subagentes en paralelo y verificación final de datos. |
| **Revisión de contratos** | `P4` `P6` | `S1` política legal`S2` `O4` | Revisiones independientes por área, contrastadas con la política interna; firma humana. |
| **Contenido de marketing** | `P2` `P6` | `S1` guía de marca`S3` `O4` | Etapas conocidas (brief, borrador, revisión) y criterios de marca evaluables. |
| **Análisis de datos ad hoc** | `P7` | `H3` `H2` `G1` solo lectura | Preguntas abiertas que requieren explorar; el código garantiza cálculos exactos. |
| **Informe semanal recurrente** | `P2` | `O3` `S1` `H3` `G3` | Mismo procedimiento cada semana: ideal para una skill disparada por calendario. |
| **Asistente interno de RR. HH.** | `P1` | `S2` `C3` `G1` | Preguntas acotadas sobre políticas; una llamada con buena recuperación basta. |
| **Migración o refactor de código** | `P5` `P7` | `O1` `O2` `G2` tests | Muchos ficheros independientes; los tests dan el feedback que permite autonomía. Ver arquetipos A9 y A7. |
| **Gestión de facturas de proveedores** | `P2` | `H4` `H3` `O4` | Portales sin API, extracción de datos y aprobación antes del pago. |
