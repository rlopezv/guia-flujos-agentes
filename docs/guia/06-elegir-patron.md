# Elegir el patrón

Recorre las preguntas de arriba abajo y quédate en el primer patrón que encaje.

```mermaid
flowchart TD
  A{"¿Se resuelve con una llamadacon buen contexto y herramientas?"} -->|Sí| P1["P1 · Llamada aumentada"]
  A -->|No| B{"¿Los pasos se conocende antemano?"}
  B -->|Sí| C{"¿Las entradas son detipos muy distintos?"}
  C -->|Sí| P3["P3 · Enrutamiento(+ P2 en cada ruta)"]
  C -->|No| D{"¿Hay partesindependientes?"}
  D -->|Sí| P4["P4 · Paralelización"]
  D -->|No| P2["P2 · Encadenamiento"]
  B -->|No| E{"¿Se puede dividir ensubtareas delegables?"}
  E -->|Sí| P5["P5 · Orquestador–trabajadores"]
  E -->|No| P7["P7 · Agente autónomo"]
  P2 -.-> F{"¿Hay criterios de calidadclaros y la revisión mejora?"}
  P5 -.-> F
  F -->|Sí| P6["Añadir P6 · Evaluador–optimizador"]
```

> [!NOTE]
> **Regla práctica.** Antes de pasar de un workflow a un agente, pregúntate si el agente tiene forma de saber que va bien (tests, validadores, datos de contraste). Sin feedback del entorno, la autonomía solo multiplica los errores.

---

<!-- navegación -->
[← Método en siete pasos](05-metodo.md) · [Índice](../index.md) · [Arquetipos de flujo →](07-arquetipos.md)
