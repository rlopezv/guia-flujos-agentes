# Mapa por capas

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Ninguno | Estable |

Todo flujo con agentes se puede describir con siete familias de elementos. Cada elemento tiene un código (por ejemplo `P5`) que usarás en las fichas de diseño para describir un flujo en una línea.

- **M · Núcleo.** El modelo, sus instrucciones y el bucle que le permite actuar. Es el "cerebro" que decide.
- **H · Capacidades (herramientas).** Lo que el agente puede hacer en el mundo: llamar APIs, conectarse a apps, ejecutar código, usar un navegador.
- **S · Conocimiento.** Lo que el agente sabe hacer bien y la información que consulta: skills, bases documentales, ejemplos.
- **C · Contexto y memoria.** Qué tiene presente el agente en cada momento y qué recuerda entre pasos o sesiones.
- **P · Patrones de arquitectura.** La forma del flujo: cómo se encadenan, reparten o revisan las llamadas al modelo.
- **O · Orquestación y ejecución.** Cómo se lanza y coordina el trabajo: subagentes, disparadores, hooks, intervención humana.
- **G · Gobernanza.** Cómo se controla, mide y mejora: permisos, evaluaciones, trazas, coste.

```mermaid
flowchart LR
  T["Disparador(O3)"] --> A
  subgraph A["Agente"]
    direction TB
    M["Modelo + instrucciones(M1, M2)"] --> L{"Bucle agéntico(M3)"}
    L --> H["Herramientas / MCP(H1–H4)"]
    H --> L
    K["Skills y conocimiento(S1–S3)"] -.carga bajo demanda.-> M
    C["Contexto y memoria(C1–C4)"] -.-> M
  end
  A --> HU["Revisión humana(O4)"]
  HU --> R["Resultado"]
  G["Gobernanza: permisos, evals, trazas(G1–G4)"] -.supervisa.-> A
```

---

<!-- navegación -->
[Índice](../index.md) · [Taxonomía completa →](02-taxonomia.md)
