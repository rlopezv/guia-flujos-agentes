# Guía de flujos de trabajo con agentes

Una guía para diseñar flujos de trabajo con agentes de IA: una taxonomía de los elementos que los componen, patrones de arquitectura, arquetipos reutilizables, un método de diseño y plantillas. Incluye aplicaciones a distintos arquetipos y una ficha completa de anonimización, además de perfiles de ejemplo para distintos contextos.

> [!WARNING]
> **Trabajo personal.** Este repositorio se ha elaborado a título personal, fuera del ejercicio de cualquier función pública y sin medios de ninguna organización. Se basa solo en información pública. No representa la posición de ningún organismo ni empresa. Se ha elaborado con asistencia de IA y lo ha revisado el autor. Nada de lo que contiene es asesoramiento jurídico.

## Estado

| | |
|---|---|
| **Revisado** | 11 de diciembre de 2026 |
| **Próxima revisión** | marzo de 2027 |
| **Validación** | Los arquetipos y el método **no se han validado todavía en un caso real completo**. El plan está en el [banco de pruebas](validacion/banco-pruebas.md) |
| **Contenido volátil** | Normas, servicios, productos y versiones, marcados con *[Volátil]*. Se revisan cada trimestre |

## Mapa de la documentación

| Parte | Para quién | Qué contiene |
|---|---|---|
| [Guía](guia/01-vision-general.md) | Quien diseña flujos | Taxonomía, elementos, patrones, arquetipos A1–A9, método, plantilla, retos transversales, seguridad, marco legal y antipatrones |
| [Aplicaciones y casos](aplicaciones/README.md) | Quien busca una aplicación concreta | Desarrollo agéntico (A9), migración asistida (A7) y triaje (A1) |
| [Perfiles de organización](perfiles/personal.md) | Quien adapta el marco a un contexto | Tres perfiles de ejemplo con la misma estructura: [personal](perfiles/personal.md), [empresa privada](perfiles/empresa.md) y [Administración General del Estado](perfiles/age.md) |
| [Ficha de anonimización](fichas/anonimizacion.md) | Plataforma, seguridad, protección de datos | Flujo resuelto de seudonimización de consultas a modelos públicos |
| [Ejemplo con OpenCode](ejemplos/opencode/marco.md) | Quien implanta | Marco común de desarrollo agéntico con una herramienta concreta, y su [guía de uso](ejemplos/opencode/guia-uso.md) |
| [Banco de pruebas](validacion/banco-pruebas.md) | Quien evalúa modelos o valida la guía | Tareas, métricas, umbrales, tabla de aptitud y plan de validación |
| [Plantillas](plantillas/ficha-flujo.md) | Cualquiera | Ficha de flujo, instrucciones de proyecto, especificación y entrada de catálogo |

## Códigos

**Taxonomía (30 elementos, 7 familias)**

| Código | Familia | Elementos |
|---|---|---|
| M | Núcleo | M1 Modelo · M2 Instrucciones · M3 Bucle agéntico |
| H | Capacidades | H1 Herramientas · H2 Conectores MCP · H3 Ejecución de código · H4 Navegador / uso del ordenador |
| S | Conocimiento | S1 Skills · S2 Recuperación documental · S3 Ejemplos y plantillas |
| C | Contexto y memoria | C1 Ventana de contexto · C2 Memoria de trabajo · C3 Memoria persistente · C4 Compactación |
| P | Patrones | P1 Llamada aumentada · P2 Encadenamiento · P3 Enrutamiento · P4 Paralelización · P5 Orquestador–trabajadores · P6 Evaluador–optimizador · P7 Agente autónomo · P8 Handoff entre pares |
| O | Orquestación | O1 Subagentes · O2 Hooks · O3 Disparadores · O4 Intervención humana |
| G | Gobernanza | G1 Permisos · G2 Evaluaciones · G3 Observabilidad · G4 Coste y latencia |

**Arquetipos**

| Código | Nombre | Una línea |
|---|---|---|
| A1 | Triaje | Clasificar, priorizar y repartir entradas heterogéneas |
| A2 | Producción documental | Generar un documento de estructura conocida y revisarlo contra una rúbrica |
| A3 | Investigación y síntesis | Responder una pregunta abierta consultando fuentes en paralelo |
| A4 | Revisión y conformidad | Comprobar un entregable contra una política o norma |
| A5 | Transformación de datos | Extraer, limpiar, transformar, validar y cargar |
| A6 | Ejecución operativa | Actuar en varios sistemas ante un evento |
| A7 | Migración asistida (compuesto) | Llevar muchas unidades a un destino conocido con un catálogo de patrones |
| (A8) | Pasarela de control (candidato) | Interceptar, inspeccionar, transformar o bloquear y registrar lo que entra o sale de un modelo |
| A9 | Desarrollo agéntico | Un agente modifica código y comprueba su trabajo con tests, compilación y linter |

**Niveles y modos (no confundir)**

| Término | Dónde | Significado |
|---|---|---|
| N0–N3 | Desarrollo agéntico | **Nivel de autonomía** del agente: consulta, asistido, tarea acotada, desatendido |
| Modo asistente, verificación, campaña | Migración asistida (A7) | **Modo de despliegue** del asistente: una persona en una unidad, el pipeline en cada cambio, un orquestador sobre todas las unidades |
| Situaciones A–D | Guía de uso (ejemplo con OpenCode) | **Situación de partida** de una persona: equipo gestionado, modelos de la organización sin gestión del equipo, solo accesos personales, sin modelos aptos |
| T01–T14, V1–V5 | Banco de pruebas | Tareas de medición de modelos y validaciones de la guía |

## Licencia

Documentación bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es); código y plantillas ejecutables bajo [EUPL 1.2](https://interoperable-europe.ec.europa.eu/collection/eupl). Detalle en el fichero `LICENSE.md` del repositorio.
