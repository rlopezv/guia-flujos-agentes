# Seguridad de los agentes

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Clasificación de riesgos de OWASP (edición 2026) | Estable |

Un agente no solo responde: lee contenido y actúa con herramientas. Si el contenido que lee contiene instrucciones, el agente puede seguirlas como si fueran del usuario. Es *prompt injection*, y en el desarrollo agéntico es el riesgo principal, porque el agente lee constantemente contenido que no ha escrito nadie de confianza.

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
| **Mínimo privilegio** | Comandos permitidos explícitos; el resto, con aprobación o denegado. Sin acceso a ficheros fuera del proyecto sin aviso. Herramientas que devuelven solo los campos que el paso necesita | `G1` `H1` |
| **Canales de salida bajo control** | Peticiones web, búsquedas, envío de mensajes, comentarios y `push` con aprobación, o denegados en los agentes que leen contenido no confiable | `G1` `O4` |
| **Cuarentena del contenido no confiable** | Un subagente sin herramientas de escritura ni de salida lee la incidencia o la web y devuelve un resumen. El agente que edita no lee el original | `O1` |
| **Búsqueda sin contexto interno** | La búsqueda externa la hace un subagente sin acceso a datos internos, a partir de una pregunta abstracta; la consulta pasa por el filtro de salida. Es la cuarentena al revés: protege lo que sale, no lo que entra ([cuando falta un dato](#cuando-al-agente-le-falta-un-dato)) | `O1` `O2` `G1` |
| **Entorno aislado** | Contenedor o entorno de desarrollo desechable, sin credenciales de producción. Tokens de corta duración y alcance mínimo | `H3` `G1` |
| **Cadena de suministro** | Servidores MCP, plugins y skills solo de una lista aprobada, con versión fijada y revisión de sus descripciones. Toda dependencia nueva que añada el agente se revisa: los modelos a veces inventan nombres de paquetes que luego alguien registra | `H2` `S1` |
| **Instrucciones del proyecto como código sensible** | Los cambios en instrucciones del proyecto, skills y configuración del agente los aprueban sus responsables, como cualquier código crítico | `M2` `S1` |
| **Pipeline** | Nunca ejecutar un agente con secretos o permisos de escritura sobre contribuciones externas no revisadas | `O3` `G1` |
| **Revisión del resultado, no del relato** | La persona revisa el diff y las pruebas, no la explicación del agente. Una explicación convincente no prueba nada | `O4` |
| **Límites y trazas** | Límite de pasos y de presupuesto; registro de qué herramientas se llamaron y con qué argumentos | `G3` `G4` |
| **Comunicación entre agentes** | En P5, P8 y P9, tratar lo que llega de otro agente como contenido no confiable si ese agente leyó algo no confiable. Paquetes de *handoff* con estructura fija, destinos permitidos y sin permisos heredados: el agente que recibe el caso no gana los permisos del que lo envía | `G1` `O2` |

Estos controles se combinan con la higiene del entorno y las medidas de seudonimización descritas en la [ficha de anonimización](../fichas/anonimizacion.md): lo que no está en el espacio de trabajo no se puede filtrar, aunque el agente obedezca una instrucción maliciosa.

## Cuando al agente le falta un dato

Cuando al agente le falta un dato tiene dos salidas malas: **inventarlo** o **buscarlo fuera llevando el contexto interno en la consulta**. Una consulta de búsqueda con el nombre de un cliente, una cifra no publicada o un fragmento de un documento de la organización saca ese dato de la organización, aunque el agente no envíe nada más. El diseño cierra las dos:

1. **«No consta» es un resultado válido.** Las instrucciones lo piden y explican por qué; el formato de salida tiene un estado para ello. Las *evals* incluyen casos cuya respuesta correcta es «no consta»: si no los hay, el agente aprende que inventar puntúa.
2. **Cada afirmación lleva su fuente, y un script la comprueba.** El agente cita el documento y el fragmento. Un script comprueba que la fuente existe y contiene lo citado. Lo que no pasa vuelve al generador una vez, con el motivo; si sigue sin fuente, se marca o se retira. Es P6 con un evaluador determinista ([elementos](03-elementos.md#p6--evaluadoroptimizador)).
3. **Las fuentes se consultan en orden:** primero el conocimiento interno (S2), después los dominios aprobados y, solo en los flujos que lo admitan, la web abierta con aprobación (O4).
4. **Si hay que buscar fuera, se busca sin el contexto interno.** El agente que tiene los datos internos formula una pregunta abstracta, al nivel de la [abstracción de la ficha de anonimización](../fichas/anonimizacion.md#abstraer-antes-de-seudonimizar). Un subagente sin acceso a datos internos ni herramientas de escritura hace la búsqueda. La consulta pasa por el filtro de salida de la ficha, y lo que vuelve se trata como contenido no confiable.

```mermaid
flowchart LR
  A["Agente con datos internos"] -->|Pregunta abstracta| F["Filtro de salida"]
  F --> B["Subagente de búsqueda sin datos internos"]
  B -->|Resultados no confiables| A
  A --> V["Script: ¿cada cita existe y dice lo citado?"]
  V -->|Sí| R["Respuesta con fuentes"]
  V -->|No| A
  A -->|Sin fuente| N["«No consta»"]
```

## Fuentes

- OWASP GenAI Security Project, [*OWASP Top 10 for Agentic Applications 2026*](https://genai.owasp.org/top-10-for-agentic-applications-2026/), diciembre de 2025.
- Simon Willison, [*The lethal trifecta for AI agents: private data, untrusted content, and external communication*](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/), junio de 2025.

---

<!-- navegación -->
[← Retos técnicos, operativos y de seguridad](09-retos-llm.md) · [Índice](../index.md) · [Marco legal y propiedad intelectual →](11-marco-legal.md)
