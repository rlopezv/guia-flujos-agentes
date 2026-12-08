# Taxonomía completa

Veintiocho elementos en siete familias. La columna "Pregunta de diseño" es la que debes responder para decidir si el elemento entra en tu flujo.

| Familia | Elementos | Pregunta de diseño |
|---|---|---|
| `M` Núcleo | M1 Modelo · M2 Instrucciones · M3 Bucle agéntico | ¿Qué nivel de razonamiento necesito y quién decide los pasos? |
| `H` Capacidades | H1 Herramientas (tools) · H2 Conectores MCP · H3 Ejecución de código · H4 Navegador y uso del ordenador | ¿Qué acciones debe poder realizar y en qué sistemas? |
| `S` Conocimiento | S1 Skills · S2 Recuperación documental (RAG) · S3 Ejemplos y plantillas | ¿Qué procedimientos e información específicos de mi organización necesita? |
| `C` Contexto y memoria | C1 Ventana de contexto · C2 Memoria de trabajo · C3 Memoria persistente · C4 Compactación | ¿Cuánta información maneja y qué debe recordar después? |
| `P` Patrones | P1 Llamada aumentada · P2 Encadenamiento · P3 Enrutamiento · P4 Paralelización · P5 Orquestador–trabajadores · P6 Evaluador–optimizador · P7 Agente autónomo | ¿Conozco los pasos de antemano o debe descubrirlos el modelo? |
| `O` Orquestación | O1 Subagentes · O2 Hooks · O3 Disparadores y programación · O4 Intervención humana | ¿Cómo empieza, quién participa y dónde hay que parar a validar? |
| `G` Gobernanza | G1 Permisos y salvaguardas · G2 Evaluaciones · G3 Observabilidad · G4 Coste y latencia | ¿Cómo sé que funciona, que es seguro y que es rentable? |

> [!NOTE]
> **Workflow o agente.** Los patrones P1–P4 y P6 son *workflows*: el código fija el recorrido y el modelo ejecuta cada paso. P5 y P7 son *agentes*: el modelo decide el recorrido. Cuanto más arriba en la lista, más predecible, barato y fácil de depurar; cuanto más abajo, más flexible.

---

<!-- navegación -->
[← Mapa por capas](01-vision-general.md) · [Índice](../index.md) · [Fichas de elementos →](03-elementos.md)
