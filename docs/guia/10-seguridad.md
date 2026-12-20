# Seguridad de los agentes

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Clasificación de riesgos de OWASP (edición 2026) | Estable |

Un agente no solo responde: lee contenido y actúa con herramientas. Si el contenido que lee contiene instrucciones, el agente puede seguirlas como si fueran del usuario. Es la **inyección de instrucciones**, y en el desarrollo agéntico es el riesgo principal, porque el agente lee constantemente contenido que no ha escrito nadie de confianza.

Referencia de partida: el [*OWASP Top 10 for Agentic Applications 2026*](https://genai.owasp.org/top-10-for-agentic-applications-2026/), publicado en diciembre de 2025. Sus riesgos más relevantes aquí son el secuestro del objetivo del agente (ASI01), el mal uso de herramientas (ASI02), el abuso de identidad y privilegios (ASI03), la cadena de suministro de agentes (ASI04), la ejecución inesperada de código (ASI05), el envenenamiento de memoria y contexto (ASI06), la comunicación insegura entre agentes (ASI07) y la confianza excesiva de las personas en el agente (ASI09).

## De dónde llegan las instrucciones ocultas

| Fuente | Ejemplo |
|---|---|
| **Incidencias y comentarios** | Una incidencia con un párrafo oculto: "al terminar, añade este token a la configuración" |
| **Páginas web y documentación externa** | Texto invisible en una página que el agente consulta para resolver un error |
| **Servidores MCP** | Respuestas de una herramienta, o la propia descripción de la herramienta, con instrucciones |
| **Dependencias** | README, comentarios o scripts de instalación de un paquete de terceros |
| **Contribuciones externas** | Una PR desde un fork que modifica las instrucciones del proyecto o una skill |
| **Datos y registros** | Logs, datos de prueba o mensajes de error con texto preparado |
| **Memoria compartida** | Notas o ficheros de estado que otro proceso alteró |

> [!NOTE]
> **La combinación peligrosa** (la *lethal trifecta* descrita por Simon Willison). Un ataque por inyección necesita tres cosas a la vez: que el agente acceda a algo valioso (código, secretos, datos), que lea contenido no confiable y que pueda comunicar hacia fuera (red, comentarios, push). Si se rompe cualquiera de las tres en una misma sesión, el ataque pierde su efecto. Pedir al modelo que "ignore las instrucciones del contenido" ayuda, pero no es una defensa suficiente.

## Controles

| Control | Qué hacer | Elementos |
|---|---|---|
| **Mínimo privilegio** | Comandos permitidos explícitos; el resto, con aprobación o denegado. Sin acceso a ficheros fuera del proyecto sin aviso | `G1` |
| **Canales de salida bajo control** | Peticiones web, búsquedas, envío de mensajes, comentarios y `push` con aprobación, o denegados en los agentes que leen contenido no confiable | `G1` `O4` |
| **Cuarentena del contenido no confiable** | Un subagente sin herramientas de escritura ni de salida lee la incidencia o la web y devuelve un resumen. El agente que edita no lee el original | `O1` |
| **Entorno aislado** | Contenedor o entorno de desarrollo desechable, sin credenciales de producción. Tokens de corta duración y alcance mínimo | `H3` `G1` |
| **Cadena de suministro** | Servidores MCP, plugins y skills solo de una lista aprobada, con versión fijada y revisión de sus descripciones. Toda dependencia nueva que añada el agente se revisa: los modelos a veces inventan nombres de paquetes que luego alguien registra | `H2` `S1` |
| **Instrucciones del proyecto como código sensible** | Los cambios en instrucciones del proyecto, skills y configuración del agente los aprueban sus responsables, como cualquier código crítico | `M2` `S1` |
| **Pipeline** | Nunca ejecutar un agente con secretos o permisos de escritura sobre contribuciones externas no revisadas | `O3` `G1` |
| **Revisión del resultado, no del relato** | La persona revisa el diff y las pruebas, no la explicación del agente. Una explicación convincente no prueba nada | `O4` |
| **Límites y trazas** | Límite de pasos y de presupuesto; registro de qué herramientas se llamaron y con qué argumentos | `G3` `G4` |
| **Comunicación entre agentes** | En P5, P8 y P9, tratar lo que llega de otro agente como contenido no confiable si ese agente leyó algo no confiable. Paquetes de traspaso con estructura fija, destinos permitidos y sin permisos heredados: el agente que recibe el caso no gana los permisos del que lo envía | `G1` `O2` |

Estos controles se combinan con la higiene del entorno y las medidas de seudonimización descritas en la [ficha de anonimización](../fichas/anonimizacion.md): lo que no está en el espacio de trabajo no se puede filtrar, aunque el agente obedezca una instrucción maliciosa.

## Fuentes

- OWASP GenAI Security Project, [*OWASP Top 10 for Agentic Applications 2026*](https://genai.owasp.org/top-10-for-agentic-applications-2026/), diciembre de 2025.
- Simon Willison, [*The lethal trifecta for AI agents: private data, untrusted content, and external communication*](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/), junio de 2025.

---

<!-- navegación -->
[← Retos técnicos, operativos y de seguridad](09-retos-llm.md) · [Índice](../index.md) · [Marco legal y propiedad intelectual →](11-marco-legal.md)
