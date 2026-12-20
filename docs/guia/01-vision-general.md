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
  G["Gobernanza: permisos, *evals*, trazas(G1–G4)"] -.supervisa.-> A
```

## Del proceso al flujo

Diseñar un flujo no empieza eligiendo un modelo ni decidiendo cuántos agentes usar: empieza por el resultado y avanza hacia la solución más sencilla que lo pueda producir y comprobar. El [inicio rápido](../inicio-rapido.md) recorre esas decisiones en siete preguntas; el [método](05-metodo.md) las desarrolla, y el [ejemplo completo de triaje](../aplicaciones/triaje-soporte.md) muestra una ficha de flujo terminada.

## Cómo leer la guía

| Si necesitas… | Empieza por… |
|---|---|
| Entender las piezas del sistema | [Taxonomía](02-taxonomia.md) y [elementos](03-elementos.md) |
| Decidir qué tipo de flujo construir | [Casos de uso](04-casos-de-uso.md) y [arquetipos](07-arquetipos.md) |
| Diseñar los pasos y documentar decisiones | [Método](05-metodo.md), [elección del patrón](06-elegir-patron.md) y [plantilla](08-plantilla.md) |
| Evitar riesgos de seguridad, operación o coste | [Retos](09-retos-llm.md), [seguridad](10-seguridad.md), [marco legal](11-marco-legal.md), [buenas prácticas y antipatrones](12-antipatrones.md) y [costes](14-costes.md) |
| Ver ejemplos desarrollados por arquetipo | [Mapa de casos de uso aplicados](../aplicaciones/README.md) |
| Implementar un agente: componentes, contratos, composición y ficheros | [Arquitectura de un agente implementado](15-arquitectura.md) |
| Adaptar o implantar un flujo | [Perfiles](../perfiles/personal.md) y [ejemplo con OpenCode](../ejemplos/opencode/marco.md) |
| Verificar resultados, calibrar un juez o medir la variación | [Verificar el trabajo de los agentes](16-verificacion.md) |
| Saber si el marco funciona | [Banco de pruebas y plan de validación](../validacion/banco-pruebas.md) |

## Tres niveles de decisión

No confundas estas tres decisiones:

- **Arquetipo:** el tipo de resultado y el esqueleto de pasos que se repite.
- **Patrón:** cómo se coordinan los pasos, modelos y agentes para producir ese resultado.
- **Instancia:** la configuración concreta para un proceso, sus datos, permisos, herramientas, umbrales y responsables.

El arquetipo y el patrón dan una estructura inicial; no sustituyen la evaluación del caso. Si una regla determinista resuelve la tarea con menor coste y riesgo, no hace falta añadir un agente.

---

<!-- navegación -->
[Índice](../index.md) · [Taxonomía completa →](02-taxonomia.md)
