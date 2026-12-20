# Elegir el patrón

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Ninguno | Estable |

Recorre las preguntas de arriba abajo y quédate en el primer patrón que encaje.

```mermaid
flowchart TD
  A{"¿Basta una llamada con buen contexto y herramientas?"} -->|Sí| P1["P1 · Llamada aumentada"]
  A -->|No| B{"¿Los pasos se conocen de antemano?"}
  B -->|Sí| C{"¿Las entradas son de tipos muy distintos?"}
  C -->|Sí| P3["P3 · Enrutamiento (+ P2 por ruta)"]
  C -->|No| D{"¿Hay partes independientes?"}
  D -->|Sí| P4["P4 · Paralelización"]
  D -->|No| P2["P2 · Encadenamiento"]
  B -->|No| G{"¿Varias especialidades deben acordar un criterio sobre la misma pieza?"}
  G -->|Sí| P9["P9 · Deliberación en grupo"]
  G -->|No| E{"¿Especialistas se pasan el control según los hallazgos, sin supervisor central?"}
  E -->|Sí| P8["P8 · Traspaso entre pares"]
  E -->|No| F{"¿Un agente central reparte subtareas que no se conocen de antemano?"}
  F -->|Sí| P5["P5 · Orquestador–trabajadores"]
  F -->|No| P7["P7 · Agente autónomo"]
  P2 -.-> Q{"¿Hay criterios claros y la revisión mejora el resultado?"}
  P4 -.-> Q
  P5 -.-> Q
  P7 -.-> Q
  P8 -.-> Q
  P9 -.-> Q
  Q -->|Sí| P6["Añadir P6 · Evaluador–optimizador"]
```

El traspaso no es lo mismo que el enrutamiento: en P3 se clasifica la entrada y
se elige una ruta; en P8 los especialistas se transfieren el caso durante el
trabajo, según lo que va descubriendo cada uno. P9 tampoco es una votación: en
P4 las opiniones son independientes; en P9 cada agente responde a los demás.

Si eliges P5, decide también su variante: un solo nivel, jerárquica o con libro
de tareas revisable ([fichas](03-elementos.md#p5--orquestadortrabajadores)).

> [!NOTE]
> **Regla práctica.** Antes de pasar de un workflow a un agente, pregúntate si el agente tiene forma de saber que va bien (tests, validadores, datos de contraste). Sin feedback del entorno, la autonomía solo multiplica los errores.

---

<!-- navegación -->
[← Método en siete pasos](05-metodo.md) · [Índice](../index.md) · [Arquetipos de flujo →](07-arquetipos.md)
