# Fichas de elementos

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Ninguno | Estable |

Cada ficha responde a lo mismo: qué es, cuándo usarlo, cuándo evitarlo y un ejemplo concreto. Algunas añaden variantes, un contrato o una métrica cuando hace falta.

## Núcleo (M)

*Lo mínimo para que exista un agente.*

### M1 · Modelo

- **Qué es:** El LLM que razona y decide. Los modelos se ordenan por capacidad, velocidad y coste; cada proveedor ofrece familias con modelos de distinto tamaño.
- **Cuándo:** Modelos grandes para planificar, razonar o escribir con criterio; modelos pequeños para clasificar, extraer o resumir en volumen.
- **Evitar:** Usar el modelo más caro en todos los pasos. Mezcla tamaños según la dificultad de cada paso.
- **Ejemplo:** Un modelo pequeño clasifica 2.000 correos al día; uno grande redacta solo las respuestas complejas.

### M2 · Instrucciones (system prompt)

- **Qué es:** El texto que fija rol, objetivo, criterios, límites y formato de salida del agente.
- **Cuándo:** Siempre. Es el elemento más barato de mejorar y el que más impacto tiene.
- **Evitar:** Listas de reglas sin el porqué. Explica la intención para que el modelo generalice a casos no previstos.
- **Ejemplo:** "Eres analista de compras. Prioriza el coste total sobre el precio unitario porque…"

### M3 · Bucle agéntico

- **Qué es:** El ciclo pensar → actuar (llamar herramienta) → observar resultado → repetir, hasta cumplir el objetivo o un límite.
- **Cuándo:** Cuando el número de pasos no se conoce de antemano o depende de lo que se vaya encontrando.
- **Evitar:** Bucles sin condición de parada. Define siempre máximo de iteraciones, presupuesto y criterio de "terminado".
- **Ejemplo:** Depurar un fallo: leer el log, formular hipótesis, probar, revisar, repetir.

## Capacidades (H)

*Las manos del agente. Una herramienta bien descrita vale más que un prompt largo.*

### H1 · Herramientas (tools)

- **Qué es:** Funciones con nombre, descripción y parámetros que el modelo puede invocar: buscar, consultar una base de datos, enviar un correo.
- **Cuándo:** Cuando el agente necesita datos actuales o producir efectos reales.
- **Evitar:** Herramientas ambiguas o solapadas. Pocas, con nombres claros, errores informativos y salidas compactas. Que devuelvan más datos de los que el paso necesita: devuelve solo los campos útiles y, si hay datos personales, ya seudonimizados. Lo que el modelo no ve no lo puede filtrar ni usar en una búsqueda.
- **Ejemplo:** `buscar_pedido(id)`, `crear_ticket(titulo, prioridad)`.

### H2 · Conectores MCP

- **Qué es:** Model Context Protocol: estándar abierto que empaqueta herramientas y datos de un sistema (mensajería, documentos, gestor de incidencias, CRM) para cualquier agente compatible.
- **Cuándo:** Para acceder a aplicaciones de la organización sin programar integraciones a medida.
- **Evitar:** Conectar decenas de servidores "por si acaso": cada uno ocupa contexto y amplía la superficie de riesgo.
- **Ejemplo:** Un agente lee las incidencias del gestor de tickets y publica un resumen en el canal de mensajería del equipo.

### H3 · Ejecución de código

- **Qué es:** Un entorno aislado (sandbox) donde el agente escribe y ejecuta scripts, normalmente Python o shell.
- **Cuándo:** Cálculos exactos, análisis de datos, transformar ficheros, generar documentos o gráficos.
- **Evitar:** Pedir al modelo que calcule "de cabeza" lo que un script hace sin errores.
- **Ejemplo:** Cargar un Excel de ventas, calcular márgenes por región y producir un gráfico.

### H4 · Navegador y uso del ordenador

- **Qué es:** El agente ve la pantalla o la página y hace clic, escribe y navega como una persona.
- **Cuándo:** Sistemas sin API: portales antiguos, formularios web, aplicaciones de escritorio.
- **Evitar:** Usarlo cuando existe API o conector: es más lento, más frágil y más caro.
- **Ejemplo:** Descargar facturas mensuales de un portal de proveedor que solo tiene interfaz web.

## Conocimiento (S)

*Lo que convierte a un agente genérico en uno experto en tu forma de trabajar.*

### S1 · Skills

- **Qué es:** Carpeta con un `SKILL.md` (instrucciones), y opcionalmente scripts, plantillas y referencias. El agente solo ve nombre y descripción, y carga el contenido cuando la tarea lo requiere (divulgación progresiva).
- **Cuándo:** Procedimientos que se repiten: "cómo hacemos un informe trimestral", "cómo revisar un contrato según nuestra política".
- **Evitar:** Descripciones vagas: la descripción decide cuándo se activa la skill. Escribe exactamente en qué situaciones usarla.
- **Ejemplo:** Skill `informe-ventas`: estructura, fuentes, fórmulas y plantilla de marca.

### S2 · Recuperación documental (RAG)

- **Qué es:** Buscar fragmentos relevantes en una base de documentos e incorporarlos al contexto antes de responder.
- **Cuándo:** Bases de conocimiento grandes o cambiantes: manuales, normativa, histórico de tickets.
- **Evitar:** RAG para documentos pequeños que caben enteros en el contexto: inclúyelos directamente.
- **Ejemplo:** Responder dudas de empleados consultando 600 páginas de políticas internas.

### S3 · Ejemplos y plantillas

- **Qué es:** Muestras de entrada y salida esperada (few-shot) y formatos de referencia.
- **Cuándo:** Cuando importa el formato, el tono o un criterio difícil de describir con palabras.
- **Evitar:** Ejemplos todos iguales: el modelo copiará sus detalles. Varía casos y longitudes.
- **Ejemplo:** Tres respuestas modelo a reclamaciones: una sencilla, una con reembolso, una escalada.

## Contexto y memoria (C)

*El contexto es un recurso limitado. Diseñar qué entra y cuándo es tan importante como el prompt.*

### C1 · Ventana de contexto

- **Qué es:** Todo lo que el modelo "ve" en una llamada: instrucciones, historial, resultados de herramientas, documentos.
- **Cuándo:** Siempre presente; el diseño consiste en mantenerla relevante.
- **Evitar:** Volcar resultados enormes de herramientas. Filtra y resume antes de devolverlos.
- **Ejemplo:** La herramienta devuelve las 10 filas relevantes, no la tabla de 50.000.

### C2 · Memoria de trabajo

- **Qué es:** Notas, listas de tareas o ficheros que el agente escribe durante la tarea para no perder el hilo.
- **Cuándo:** Tareas largas con muchos pasos o que se reparten entre subagentes.
- **Evitar:** Confiar en que el modelo recuerde todo del historial en tareas de horas.
- **Ejemplo:** Un fichero `progreso.md` con lo hecho, lo pendiente y las decisiones tomadas.

### C3 · Memoria persistente

- **Qué es:** Información que sobrevive entre sesiones: preferencias, datos del cliente, decisiones previas.
- **Cuándo:** Asistentes recurrentes que deben conocer al usuario o al proyecto.
- **Evitar:** Guardar datos sensibles sin política de retención y sin que el usuario pueda verlos y borrarlos.
- **Ejemplo:** Un asistente de ventas recuerda el historial de cada cuenta.

### C4 · Compactación

- **Qué es:** Resumir o recortar el historial cuando se acerca al límite, conservando lo esencial.
- **Cuándo:** Conversaciones o bucles largos que superarían la ventana.
- **Evitar:** Compactar sin conservar decisiones y restricciones clave: el agente las "olvida".
- **Ejemplo:** Tras 80 pasos, se sustituye el historial por un resumen de estado y la lista de pendientes.

## Patrones de arquitectura (P)

*Empieza por el patrón más sencillo que resuelva tu caso. Se pueden combinar.*

> [!NOTE]
> **Origen.** P1–P7 siguen la clasificación de Anthropic en *Building effective agents* (diciembre de 2024). P8 y P9 proceden de los catálogos de orquestación multiagente de OpenAI, Microsoft, Google y LangGraph. La [correspondencia con otros catálogos](13-otros-catalogos.md) relaciona cada código con sus nombres en cada marco.

### P1 · Llamada aumentada

- **Qué es:** Una sola llamada al modelo con buenas instrucciones, herramientas y contexto recuperado.
- **Cuándo:** Preguntas y tareas acotadas. Resuelve más casos de lo que parece.
- **Evitar:** Saltar a multiagentes sin haber probado esto antes.
- **Ejemplo:** Responder una consulta de cliente con acceso a su pedido.

```mermaid
flowchart LR
  U["Petición"] --> X["Contexto y herramientas"]
  X --> M["Una llamada al modelo"]
  M --> R["Respuesta"]
```

### P2 · *Prompt chaining*

- **Qué es:** Secuencia fija de pasos; la salida de uno es la entrada del siguiente, con validaciones intermedias.
- **Cuándo:** La tarea se descompone limpiamente en etapas conocidas.
- **Evitar:** Cadenas largas sin controles: un error temprano se arrastra hasta el final.
- **Ejemplo:** Esquema → borrador → revisión de estilo → traducción.

```mermaid
flowchart LR
  A["Paso 1"] --> B["Paso 2"]
  B --> C["Paso 3"]
  C --> R["Resultado"]
```

### P3 · *Routing*

- **Qué es:** Un clasificador decide a qué flujo especializado va cada entrada.
- **Cuándo:** Entradas de tipos distintos que se tratan de forma distinta.
- **Evitar:** Categorías solapadas; incluye siempre una ruta "otros / humano".
- **Ejemplo:** Soporte: facturación, incidencia técnica, baja, otros.

```mermaid
flowchart LR
  U["Entrada"] --> C{"Clasificador"}
  C -->|Tipo A| A["Flujo especialista A"]
  C -->|Tipo B| B["Flujo especialista B"]
  C -->|Otros| H["Persona"]
```

### P4 · Paralelización

- **Qué es:** Varias llamadas a la vez. *Sectioning*: cada una hace una parte. *Voting*: varias hacen lo mismo y se compara.
- **Cuándo:** Subtareas independientes, o decisiones donde conviene una segunda opinión.
- **Evitar:** Paralelizar pasos que dependen unos de otros.
- **Ejemplo:** Revisar un contrato en paralelo: cláusulas legales, financieras y de datos.

```mermaid
flowchart LR
  I["Tarea"] --> A["Agente A"]
  I --> B["Agente B"]
  I --> C["Agente C"]
  A --> R["Consolidar resultados"]
  B --> R
  C --> R
```

### P5 · Orquestador–trabajadores

- **Qué es:** Un agente principal planifica, reparte subtareas dinámicamente a trabajadores y sintetiza los resultados.
- **Cuándo:** No sabes de antemano cuántas subtareas habrá ni cuáles.
- **Evitar:** Encargos vagos a los trabajadores: dales objetivo, formato de salida y límites.
- **Ejemplo:** Investigación de mercado: el orquestador decide qué competidores analizar y lanza uno por cada uno.
- **Variantes:**
  - *Jerárquica:* los trabajadores también orquestan; hay supervisores de supervisores. Para tareas que no caben en un solo contexto. Cada nivel añade coste y latencia.
  - *Con libro de tareas:* el orquestador mantiene un plan explícito (objetivos, subtareas, estado) que corrige a medida que aprende. El plan es un artefacto revisable antes de actuar (O4) y queda como registro (G3). Para problemas abiertos en los que los trabajadores cambian sistemas.
  - *Trabajadores como herramientas o traspaso:* si el orquestador llama a los trabajadores como herramientas, conserva la respuesta final. Si quien debe responder es el especialista, el patrón es P8.

```mermaid
flowchart LR
  U["Objetivo"] --> O["Orquestador"]
  O --> A["Trabajador A"]
  O --> B["Trabajador B"]
  A --> O
  B --> O
  O -->|Más tareas| O
  O --> R["Síntesis"]
```

### P6 · Evaluador–optimizador

- **Qué es:** Un modelo genera, otro evalúa con criterios explícitos y devuelve correcciones, en bucle.
- **Cuándo:** Hay criterios de calidad claros y la iteración mejora el resultado.
- **Evitar:** Evaluadores sin rúbrica concreta, o sin límite de iteraciones. Que el generador se evalúe a sí mismo en el mismo contexto: el evaluador trabaja aparte y no recibe la explicación del generador ([verificación](16-verificacion.md#quién-verifica)).
- **Ejemplo:** Redactar una propuesta comercial y revisarla contra una lista de requisitos del cliente.
- **Variantes:**
  - *Con modelo como juez:* criterios binarios, razonamiento antes del veredicto y calibración contra casos revisados por personas antes de fiarse de él ([calibrar al juez](16-verificacion.md#calibrar-al-juez)).
  - *Con evaluador determinista:* el evaluador es un script, para lo que se puede comprobar sin criterio: que cada cita exista y diga lo citado, que el formato valide, que las cifras cuadren. Más barato y fiable que un modelo; el modelo evalúa solo lo que exige criterio ([cuando falta un dato](10-seguridad.md#cuando-al-agente-le-falta-un-dato)).

```mermaid
flowchart LR
  G["Generar"] --> E["Evaluar con criterios"]
  E -->|Corregir| G
  E -->|Aprobado| R["Resultado"]
```

### P7 · Agente autónomo

- **Qué es:** Bucle abierto (M3) con herramientas, donde el modelo decide todo el recorrido hasta cumplir el objetivo.
- **Cuándo:** Tareas abiertas, largas o impredecibles, en entornos con buen feedback (tests, validadores).
- **Evitar:** Acciones irreversibles sin supervisión, o entornos sin forma de comprobar el progreso.
- **Ejemplo:** Resolver una incidencia de código hasta que pasen los tests.

```mermaid
flowchart LR
  A["Agente"] -->|Acción| H["Herramientas"]
  H -->|Observación| A
  A -->|Terminado| R["Resultado"]
```

### P8 · *Handoff* entre pares

- **Qué es:** Agentes especialistas se transfieren directamente el control y un paquete explícito de contexto cuando el resultado de uno requiere la intervención de otro. No hay un supervisor central que planifique todas las subtareas.
- **Contrato de *handoff*:** objetivo y estado actual, decisiones y evidencias, restricciones, asuntos pendientes, siguiente acción y agente destinatario. Debe quedar en un contexto compartido o artefacto portable, no solo en el historial de una sesión.
- **Cuándo:** La siguiente especialidad depende de lo que se descubre durante el trabajo y cada agente puede decidir a quién pasar el caso dentro de unas rutas permitidas.
- **Evitar:** Transferencias sin motivo, ciclos entre agentes o pérdida de decisiones y evidencias. Define destinos permitidos, responsable actual y condición de parada.
- **Ejemplo:** Un agente de diagnóstico detecta que un fallo requiere revisar permisos y pasa el caso, con las pruebas y decisiones ya tomadas, a un agente especialista en seguridad.
- **Métrica:** *Handoffs* útiles · trabajo repetido · transferencias fallidas por falta de contexto · tiempo y coste hasta resolver.

```mermaid
flowchart LR
  A["Especialista A"] -->|Handoff con contexto| B["Especialista B"]
  B -->|Nuevo hallazgo| C["Especialista C"]
  B -->|Resuelto| R["Resultado"]
  C -->|Resuelto| R
```

### P9 · Deliberación en grupo

- **Qué es:** Varios agentes, y si hace falta personas, trabajan sobre la misma pieza en un hilo compartido. Un moderador decide quién interviene en cada turno y cuándo se ha llegado a un resultado. A diferencia de P4, las aportaciones no son independientes: cada agente responde a lo que han dicho los demás.
- **Cuándo:** Varias especialidades deben acordar un criterio común, o conviene contrastar argumentos antes de decidir: revisión multidisciplinar, evaluación de propuestas, análisis de riesgos.
- **Evitar:** Usarlo cuando basta una votación independiente (P4) o un evaluador (P6). Grupos grandes: con más de tres agentes crecen el coste y el ruido. Moderadores sin criterio objetivo de terminación.
- **Ejemplo:** Un agente jurídico, uno de seguridad y uno de negocio revisan un contrato con un proveedor y deben acordar qué cláusulas bloquean la firma; una persona valida el acuerdo.
- **Métrica:** Hallazgos que ningún agente detectaba solo · turnos hasta el acuerdo · coste frente a P4.

```mermaid
flowchart LR
  M{"Moderador"} -->|Turno| A["Agente A"]
  M -->|Turno| B["Agente B"]
  M -->|Turno| C["Agente C"]
  A --> T[("Hilo compartido")]
  B --> T
  C --> T
  T --> M
  M -->|Acuerdo| R["Resultado"]
```

## Orquestación y ejecución (O)

*Cómo arranca, se coordina y se detiene el trabajo.*

### O1 · Subagentes

- **Qué es:** Agentes hijos con su propio contexto limpio y, a menudo, sus propias herramientas e instrucciones.
- **Cuándo:** Aislar exploraciones que generan mucho ruido, especializar roles o trabajar en paralelo.
- **Evitar:** Usarlos para tareas pequeñas: cada subagente arranca de cero y consume más tokens.
- **Ejemplo:** Un subagente "revisor" con acceso solo de lectura evalúa el trabajo del principal.

### O2 · Hooks

- **Qué es:** Código que se ejecuta automáticamente antes o después de ciertas acciones del agente.
- **Cuándo:** Reglas que deben cumplirse siempre, sin depender de que el modelo las recuerde.
- **Evitar:** Lógica de negocio compleja en hooks: son para validar, bloquear, registrar o formatear.
- **Ejemplo:** Bloquear cualquier envío de correo a dominios externos; formatear el código tras cada edición.

### O3 · Disparadores y programación

- **Qué es:** Lo que inicia el flujo: una petición, un horario (cron), un evento (correo nuevo, ticket creado, webhook).
- **Cuándo:** Tareas recurrentes o reactivas que no deben depender de que alguien las lance.
- **Evitar:** Flujos programados sin notificación de resultado ni de error.
- **Ejemplo:** Cada lunes a las 8:45, informe de métricas de la semana anterior.

### O4 · Intervención humana

- **Qué es:** Puntos donde el flujo se detiene para que una persona apruebe, corrija o decida.
- **Cuándo:** Acciones irreversibles, de alto impacto, con clientes o con dinero.
- **Evitar:** Pedir aprobación para todo: la gente acaba aprobando sin leer.
- **Ejemplo:** El agente prepara el reembolso; un supervisor lo aprueba si supera 200 €.
- **Modos:** *Notificar* (avisa de algo importante sin actuar), *preguntar* (pide un dato o una aclaración para seguir) y *revisar* (presenta una acción para que se apruebe, corrija o rechace). Son especialmente útiles en flujos que se lanzan por eventos (O3) y trabajan sin nadie delante.

## Gobernanza (G)

*Lo que hace que un prototipo pase a producción.*

### G1 · Permisos y salvaguardas

- **Qué es:** Qué puede tocar el agente: herramientas permitidas, solo lectura o escritura, listas de dominios, límites de gasto.
- **Cuándo:** Desde el primer día. Principio de mínimo privilegio.
- **Evitar:** Dar permisos amplios "para probar" y olvidarlos. Ojo con *prompt injection* en contenido externo.
- **Ejemplo:** El agente de análisis lee la base de datos con un usuario sin permisos de escritura.

### G2 · *Evals*

- **Qué es:** Conjunto de casos reales con resultado esperado para medir la calidad de forma repetible.
- **Cuándo:** Antes de cambiar prompts, modelos o herramientas, y para decidir si algo está listo.
- **Evitar:** Evaluar "a ojo" con dos ejemplos. Empieza con 20–50 casos representativos. Incluye casos cuya respuesta correcta es «no consta»: sin ellos, inventar puntúa. Ejecuta cada caso varias veces: lo que solo acierta a veces no es fiable ([variación entre ejecuciones](16-verificacion.md#medir-la-variación-entre-ejecuciones)).
- **Ejemplo:** 40 tickets históricos etiquetados para medir el acierto del enrutador.

### G3 · Observabilidad

- **Qué es:** Trazas de cada paso: qué decidió el agente, qué herramientas llamó, qué devolvieron, cuánto costó.
- **Cuándo:** Siempre en producción; imprescindible para depurar agentes.
- **Evitar:** Registrar solo la salida final: no sabrás dónde se torció.
- **Ejemplo:** Panel con tasa de éxito, pasos medios y errores por herramienta.

### G4 · Coste y latencia

- **Qué es:** Tokens consumidos, tiempo de respuesta y su relación con el valor aportado.
- **Cuándo:** Al elegir patrón y modelo, y al escalar volumen.
- **Evitar:** Ignorar que los sistemas multiagente multiplican el consumo de tokens.
- **Ejemplo:** Caché de instrucciones repetidas y modelo pequeño para pasos sencillos.
- **Cómo estimarlo:** consulta [Costes y latencia](14-costes.md); compara el coste por resultado aceptado, no solo el coste por ejecución.

## Fuentes

- Anthropic, [*Building effective agents*](https://www.anthropic.com/engineering/building-effective-agents), diciembre de 2024. Origen de P1–P7.
- OpenAI, [*A practical guide to building agents*](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf), abril de 2025. Patrón gestor (agentes como herramientas) y traspaso descentralizado.
- Microsoft, [*AI agent orchestration patterns*](https://learn.microsoft.com/azure/architecture/ai-ml/guide/ai-agent-design-patterns). *Handoff*, chat de grupo y orquestación con libro de tareas (*magentic*).
- Google Cloud, [*Choose a design pattern for your agentic AI system*](https://docs.cloud.google.com/architecture/choose-design-pattern-agentic-ai-system). Descomposición jerárquica y enjambre.
- LangChain, [*Introducing ambient agents*](https://blog.langchain.com/introducing-ambient-agents), enero de 2025. Modos de intervención humana en agentes por eventos.

---

<!-- navegación -->
[← Taxonomía completa](02-taxonomia.md) · [Índice](../index.md) · [Casos de uso y su composición →](04-casos-de-uso.md)
