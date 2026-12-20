# Guía de flujos de trabajo con agentes

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Normas, servicios, productos y versiones, marcados con *[Volátil]* en cada documento. Se revisan cada trimestre | Los arquetipos y el método **no se han validado todavía en un caso real completo**. El plan está en el [banco de pruebas](validacion/banco-pruebas.md) |

Una guía para diseñar flujos de trabajo con agentes de IA: una taxonomía de los elementos que los componen, patrones de arquitectura, arquetipos reutilizables, un método de diseño y plantillas. Incluye un mapa de casos de uso aplicados, una ficha completa de anonimización y perfiles de ejemplo para distintos contextos.

> [!WARNING]
> **Trabajo personal.** Este repositorio se ha elaborado a título personal, fuera del ejercicio de cualquier función pública y sin medios de ninguna organización. Se basa solo en información pública. No representa la posición de ningún organismo ni empresa. Se ha elaborado con asistencia de IA y lo ha revisado el autor. Nada de lo que contiene es asesoramiento jurídico.

**¿Primera vez?** Empieza por el [inicio rápido](inicio-rapido.md): siete preguntas para pasar de un proceso a una ficha de flujo.

La versión vigente y la lista de cambios están en el fichero `CHANGELOG.md` del repositorio; las carencias conocidas, en la [revisión de calidad](validacion/revision-calidad-2026-12.md).

## Mapa de la documentación

| Parte | Para quién | Qué contiene |
|---|---|---|
| [Guía](guia/01-vision-general.md) | Quien diseña flujos | Taxonomía, elementos, patrones, arquetipos A1–A11, método, plantilla, retos transversales, seguridad, marco legal, buenas prácticas y antipatrones, correspondencia con otros catálogos, costes, arquitectura de un agente implementado y verificación, con su [anexo de correspondencias por herramienta](guia/anexos/correspondencias-herramientas.md) |
| [Casos de uso aplicados](aplicaciones/README.md) | Quien busca un ejemplo desarrollado | Mapa entre arquetipos A1–A11, casos de referencia y desarrollos disponibles |
| [Perfiles de organización](perfiles/personal.md) | Quien adapta el marco a un contexto | Tres perfiles de ejemplo con la misma estructura: [personal](perfiles/personal.md), [empresa privada](perfiles/empresa.md) y [Administración General del Estado](perfiles/age.md) |
| [Ficha de anonimización](fichas/anonimizacion.md) | Plataforma, seguridad, protección de datos | Flujo resuelto de seudonimización de consultas a modelos públicos y [anexo de implementación](fichas/anexos/implementacion.md) |
| [Ejemplo con OpenCode](ejemplos/opencode/marco.md) | Quien implanta | Marco común de desarrollo agéntico y [anexo de configuración](ejemplos/opencode/anexos/marco-opencode.md), más su [guía de uso](ejemplos/opencode/guia-uso.md) |
| [Banco de pruebas](validacion/banco-pruebas.md) | Quien evalúa modelos o valida la guía | Tareas, métricas, umbrales, tabla de aptitud y plan de validación |
| [Revisión de calidad](validacion/revision-calidad-2026-12.md) | Quien mantiene la guía | Carencias detectadas, prioridad, solución y estado |
| [Plantillas](plantillas/ficha-flujo.md) | Cualquiera | Ficha de flujo, instrucciones de proyecto, especificación, rúbrica de verificación y entrada de catálogo |

## Códigos

**Taxonomía (31 elementos, 7 familias)**

| Código | Familia | Elementos |
|---|---|---|
| M | Núcleo | M1 Modelo · M2 Instrucciones · M3 Bucle agéntico |
| H | Capacidades | H1 Herramientas · H2 Conectores MCP · H3 Ejecución de código · H4 Navegador / uso del ordenador |
| S | Conocimiento | S1 Skills · S2 Recuperación documental · S3 Ejemplos y plantillas |
| C | Contexto y memoria | C1 Ventana de contexto · C2 Memoria de trabajo · C3 Memoria persistente · C4 Compactación |
| P | Patrones | P1 Llamada aumentada · P2 *Prompt chaining* · P3 *Routing* · P4 Paralelización · P5 Orquestador–trabajadores · P6 Evaluador–optimizador · P7 Agente autónomo · P8 *Handoff* entre pares · P9 Deliberación en grupo |
| O | Orquestación | O1 Subagentes · O2 Hooks · O3 Disparadores · O4 Intervención humana |
| G | Gobernanza | G1 Permisos · G2 *Evals* · G3 Observabilidad · G4 Coste y latencia |

**Arquetipos y casos aplicados** · Los enlaces llevan al ejemplo disponible; los huecos están detallados en el [mapa de casos de uso aplicados](aplicaciones/README.md).

| Código | Grupo | Arquetipo | Qué produce | Caso aplicado |
|---|---|---|---|---|
| A1 | Básico | [Triaje](guia/07-arquetipos.md#a1--triaje) | Una decisión sobre cada entrada: categoría, prioridad, destino | [Triaje de soporte](aplicaciones/triaje-soporte.md) |
| A2 | Básico | [Producción documental](guia/07-arquetipos.md#a2--producción-documental) | Un documento de estructura conocida, revisado contra una rúbrica | Pendiente; consultar el [mapa](aplicaciones/README.md) |
| A3 | Básico | [Investigación y síntesis](guia/07-arquetipos.md#a3--investigación-y-síntesis) | Una respuesta documentada a una pregunta abierta | Pendiente; consultar el [mapa](aplicaciones/README.md) |
| A4 | Básico | [Revisión y conformidad](guia/07-arquetipos.md#a4--revisión-y-conformidad) | Un juicio sobre un entregable frente a una política o norma | [Ficha de anonimización](fichas/anonimizacion.md), con A5 |
| A5 | Básico | [Transformación de datos](guia/07-arquetipos.md#a5--transformación-de-datos) | Datos limpios y validados en otro formato o destino | [Ficha de anonimización](fichas/anonimizacion.md), con A4 |
| A6 | Básico | [Ejecución operativa](guia/07-arquetipos.md#a6--ejecución-operativa) | Acciones en varios sistemas ante un evento | Pendiente; consultar el [mapa](aplicaciones/README.md) |
| A7 | Compuesto de dominio | [Migración asistida](guia/07-arquetipos.md#a7--migración-asistida) | Muchas unidades llevadas a un destino conocido con un catálogo de patrones | [Migración asistida](aplicaciones/migracion-asistida.md) |
| A8 | Básico | [Vigilancia y alerta](guia/07-arquetipos.md#a8--vigilancia-y-alerta) | Una alerta cuando cambia algo relevante en fuentes observadas de forma continua | [Vigilancia de logs de despliegue](aplicaciones/vigilancia-alerta.md) |
| A9 | Compuesto de dominio | [Desarrollo agéntico](guia/07-arquetipos.md#a9--desarrollo-agéntico) | Cambios de código comprobados con tests, compilación y linter | [Desarrollo agéntico](aplicaciones/desarrollo-agentico.md) |
| A10 | Básico | [Análisis exploratorio de datos](guia/07-arquetipos.md#a10--análisis-exploratorio-de-datos) | Una respuesta calculada y reproducible a una pregunta sobre datos | [Análisis exploratorio de datos](aplicaciones/analisis-exploratorio-datos.md) |
| A11 | Básico | [Asistente conversacional](guia/07-arquetipos.md#a11--asistente-conversacional) | Una conversación útil con una persona, con escalado cuando hace falta | [Asistente conversacional](aplicaciones/asistente-conversacional.md) |

**Niveles y modos (no confundir)**

| Término | Dónde | Significado |
|---|---|---|
| N0–N3 | Arquetipos (concretado para A9 en el ejemplo con OpenCode) | **Nivel de autonomía** de un flujo: consulta, asistido, tarea acotada, desatendido |
| Ejecutable, por rúbrica, humana | Arquetipos | **Tipo de comprobación** del resultado; fija la autonomía máxima recomendada |
| Modo asistente, verificación, campaña | Migración asistida (A7) | **Modo de despliegue** del asistente: una persona en una unidad, el pipeline en cada cambio, un orquestador sobre todas las unidades |
| Situaciones A–D | Guía de uso (ejemplo con OpenCode) | **Situación de partida** de una persona: equipo gestionado, modelos de la organización sin gestión del equipo, solo accesos personales, sin modelos aptos |
| T01–T14, V1–V6 | Banco de pruebas | Tareas de medición de modelos y validaciones de la guía |

## Licencia

Documentación bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es); código y plantillas ejecutables bajo [EUPL 1.2](https://interoperable-europe.ec.europa.eu/collection/eupl). Detalle en el fichero `LICENSE.md` del repositorio.
