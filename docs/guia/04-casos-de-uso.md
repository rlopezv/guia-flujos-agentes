# Casos de uso y su composición

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Ninguno | Estable; las posiciones del diagrama son orientativas |

Cada caso se describe con la fórmula de elementos que lo compone. Usa la tabla como punto de partida: busca el caso más parecido al tuyo y adapta la fórmula.

El diagrama sitúa los casos según dos ejes: cuánta autonomía necesita el agente (de un flujo de pasos fijos a un agente que decide el recorrido) y cuánto se repite la tarea (de puntual a alto volumen). Ayuda a decidir por dónde empezar: los casos de arriba a la izquierda son los más fáciles de automatizar y los que más se amortizan.

```mermaid
quadrantChart
    title Casos de uso según autonomía y repetición
    x-axis Flujo fijo --> Agente autónomo
    y-axis Tarea puntual --> Alto volumen
    quadrant-1 Agentes en volumen - vigilar coste y control
    quadrant-2 Automatizar primero
    quadrant-3 Asistencia puntual
    quadrant-4 Agentes para tareas abiertas
    Triaje de incidencias: [0.18, 0.93]
    Atención al cliente: [0.32, 0.85]
    Facturas de proveedores: [0.24, 0.74]
    Informe semanal: [0.14, 0.68]
    Vigilancia de logs: [0.2, 0.8]
    Asistente de RR. HH.: [0.08, 0.58]
    Contenido de marketing: [0.34, 0.52]
    Revisión de contratos: [0.42, 0.42]
    Migración o refactor de código: [0.78, 0.55]
    Informe de investigación: [0.72, 0.22]
    Análisis de datos ad hoc: [0.9, 0.28]
```

La posición es orientativa: el mismo caso se mueve en el diagrama según cómo se diseñe. Una migración de código, por ejemplo, pasa a la derecha y arriba cuando se lanza como campaña sobre muchos repositorios.

| Caso de uso | Patrón | Elementos clave | Por qué esta combinación |
|---|---|---|---|
| **Atención al cliente de primer nivel** | `P3` | `H2` `S2` `S3` `O4` `G2` | Consultas de tipos distintos; cada ruta con su base de conocimiento. Escalado a humano para casos sensibles. |
| **Triaje de incidencias** | `P3` `P2` | `O3` `H2` `M1` pequeño `G3` | Alto volumen y decisiones simples: clasificar, priorizar, asignar. Ver el [ejemplo aplicado](../aplicaciones/triaje-soporte.md). |
| **Informe de investigación** | `P5` | `O1` `H1` búsqueda web `C2` `P6` | No se sabe cuántas fuentes hacen falta; subagentes en paralelo y verificación final de datos. |
| **Revisión de contratos** | `P4` `P6` | `S1` política legal `S2` `O4` | Revisiones independientes por área, contrastadas con la política interna; firma humana. |
| **Contenido de marketing** | `P2` `P6` | `S1` guía de marca `S3` `O4` | Etapas conocidas (*brief*, borrador, revisión) y criterios de marca evaluables. |
| **Análisis de datos ad hoc** | `P7` | `H3` `H2` `G1` solo lectura | Preguntas abiertas que requieren explorar; el código garantiza cálculos exactos. Arquetipo A10. |
| **Vigilancia de logs de despliegue** | `P2` | `O3` calendario `C3` `O4` notificar `G2` | Casi todo lo que se lee es ruido conocido; el valor está en detectar lo nuevo y lo que crece sin repetir alertas. Arquetipo A8. Ver el [ejemplo aplicado](../aplicaciones/vigilancia-alerta.md). |
| **Informe semanal recurrente** | `P2` | `O3` `S1` `H3` `G3` | Mismo procedimiento cada semana: ideal para una skill disparada por calendario. |
| **Asistente interno de RR. HH.** | `P1` | `S2` `C3` `G1` | Preguntas acotadas sobre políticas; una llamada con buena recuperación basta. Arquetipo A11. |
| **Migración o refactor de código** | `P5` `P7` | `O1` `O2` `G2` tests | Muchos ficheros independientes; los tests dan el feedback que permite autonomía. Ver arquetipos A9 y A7. |
| **Gestión de facturas de proveedores** | `P2` | `H4` `H3` `O4` | Portales sin API, extracción de datos y aprobación antes del pago. |
| **Revisión multidisciplinar de un contrato con proveedor** | `P9` | `S1` políticas por área `O4` `G2` | Jurídico, seguridad y negocio deben acordar qué cláusulas bloquean la firma; sus criterios interactúan. |
| **Diagnóstico técnico con transferencia entre especialidades** | `P8` | `C2` `G2` `O4` | Cada especialista pasa contexto y control al siguiente según los hallazgos; no hay un supervisor que planifique todas las subtareas. |

Los desarrollos de arquetipos y los ejemplos completos están reunidos en
[Casos de uso aplicados](../aplicaciones/README.md), con un mapa que distingue
los casos de referencia de los que ya tienen desarrollo.

---

<!-- navegación -->
[← Fichas de elementos](03-elementos.md) · [Índice](../index.md) · [Método en siete pasos →](05-metodo.md)
