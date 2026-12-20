# Arquetipos de flujo

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 21 de diciembre de 2026 | marzo de 2027 | Ninguno | Cobertura contrastada en V6, aprobada con condiciones ([resultados](../validacion/v6/resultados.md)); el método sigue sin validar en un caso real |

Un arquetipo fija la **estructura** de un flujo (pasos y patrón) y deja **huecos** que se rellenan con parámetros para cada caso. Así se generaliza sin perder calidad: el esqueleto se reutiliza y el conocimiento específico entra por configuración y skills.

Los arquetipos se organizan en dos grupos:

- **Básicos**, uno por cada tipo de resultado que produce el flujo (A1–A6, A8, A10, A11).
- **Compuestos de dominio**, que combinan básicos para un ámbito concreto (A7, A9).

Los controles que se colocan en el camino de cualquier flujo, como la pasarela de control, no son arquetipos sino [componentes](#biblioteca-de-componentes-compartidos).

```mermaid
flowchart LR
  P["Patrones P1–P9"] --> A["Arquetipo: resultado y estructura reutilizable"]
  A --> I["Instancia: arquetipo más configuración del caso"]
  B["Arquetipos básicos"] --> I
  C["Compuestos de dominio: A7 y A9"] --> I
  X["Componentes compartidos"] -. "se incorporan si hacen falta" .-> I
```

> [!NOTE]
> En V6, los arquetipos cubrieron 83 de 100 casos antes de decidir si las predicciones y recomendaciones sin agente quedaban dentro del alcance; con esa decisión, la estimación de cobertura queda entre el 79 % y el 81 %. El acuerdo inicial fue del 71 %. V6 se cierra con condiciones, no como cumplimiento íntegro de los criterios ([resultados](../validacion/v6/resultados.md)).

Notación: `S1[política]` significa "el elemento S1, rellenado con la política del caso concreto".

Consulta el [mapa de casos de uso aplicados](../aplicaciones/README.md) para
pasar de cada arquetipo a un caso desarrollado o ver qué ejemplos faltan.

| Nivel | Qué se generaliza | Qué cambia en cada caso |
|---|---|---|
| **Patrón** | La forma del flujo (P1–P9) | Todo lo demás |
| **Arquetipo** | Secuencia de pasos, patrón y tipos de elementos | Parámetros, skills, fuentes, umbrales |
| **Componente** | Piezas concretas: un conector, una skill, un evaluador, un hook | Nada; se reutilizan tal cual |
| **Instancia** | Nada | Es el flujo concreto en producción: arquetipo + configuración |

## Elegir un arquetipo

Pregunta: **¿qué produce el flujo?**

| El flujo produce… | Arquetipo |
|---|---|
| Una decisión sobre cada entrada: categoría, prioridad, destino | [A1 · Triaje](#a1--triaje) |
| Una alerta cuando cambia algo relevante en fuentes que se observan de forma continua | [A8 · Vigilancia y alerta](#a8--vigilancia-y-alerta) |
| Un documento con estructura conocida | [A2 · Producción documental](#a2--producción-documental) |
| Una respuesta documentada a una pregunta abierta, a partir de fuentes | [A3 · Investigación y síntesis](#a3--investigación-y-síntesis) |
| Una respuesta calculada a una pregunta sobre datos | [A10 · Análisis exploratorio de datos](#a10--análisis-exploratorio-de-datos) |
| Un juicio sobre un entregable frente a una norma | [A4 · Revisión y conformidad](#a4--revisión-y-conformidad) |
| Datos limpios en otro formato o destino | [A5 · Transformación de datos](#a5--transformación-de-datos) |
| Cambios en otros sistemas | [A6 · Ejecución operativa](#a6--ejecución-operativa) |
| Una conversación útil con una persona | [A11 · Asistente conversacional](#a11--asistente-conversacional) |

- **Si el resultado es código** que se puede comprobar ejecutándolo, el arquetipo es [A9](#a9--desarrollo-agéntico). Si la misma transformación se repite en muchas unidades, es [A7](#a7--migración-asistida).
- **Si encajan varios**, el proceso es una [composición](#composición-de-arquetipos).
- **Si no encaja ninguno**, diseña desde el [árbol de patrones](06-elegir-patron.md) y anota el caso. Con tres instancias parecidas, puede proponerse un arquetipo nuevo (regla de tres).

### Desempatar arquetipos cercanos

| Duda | Elige… | Ejemplo |
|---|---|---|
| **A5 o A10** | A5 si la salida principal son datos limpios en otro destino; A10 si se exploran datos para responder una pregunta concreta. | En una plataforma de cadena de suministro, el ETL es A5; la optimización y las respuestas sobre la cadena son A10. Normalizar un catálogo para cargarlo es A5; explicar por qué aumentaron las incidencias es A10. |
| **A2 o A3** | A2 si el encargo es producir un documento de estructura conocida; A3 si lo central es responder una pregunta abierta investigando fuentes que no se conocen de antemano. El formato de informe, por sí solo, no convierte A3 en A2. | Un sistema que resume contratos y destaca cláusulas es A2 si el resumen es el entregable; sería A3 si hubiera que investigar una pregunta abierta en fuentes desconocidas. |
| **A3 o A11** | A3 si se encarga una investigación con una respuesta final; A11 si el valor está en una conversación de varios turnos que aclara y resuelve la petición de una persona. | Una búsqueda empresarial en varios sistemas es A3 si se encarga investigar y sintetizar; A11 si una persona dialoga con el asistente para resolver consultas. |
| **A2 o A11** | A2 si se encarga un entregable escrito; A11 si se encarga asistencia conversacional, aunque durante el diálogo se redacte un texto. | En un asistente de redacción de correos, si el objetivo es entregar un correo redactado, es A2; si el valor principal es ayudar en varios turnos a formularlo y ajustarlo, es A11. |

Una frontera se decide por el **resultado que aporta valor**, no por la herramienta, el tipo de modelo o un paso intermedio. Si el caso declara dos resultados distintos que se necesitan, usa una composición; si uno solo es el resultado y el otro es una técnica para obtenerlo, usa un arquetipo.

> [!NOTE]
> La guía clasifica flujos agénticos, no cualquier sistema que use IA. Una predicción o recomendación producida directamente por un modelo, sin un agente que explore datos o gestione entradas, queda fuera del alcance (`NO ENCAJA`). Si un agente explora datos para responder una pregunta concreta, es A10; si clasifica y dirige cada entrada, es A1. La investigación científica encaja en A3 cuando el agente busca y sintetiza fuentes, o en A10 cuando analiza datos para responder una pregunta. El diseño de proteínas o una simulación científica como resultado de un sistema especializado, sin ese flujo agéntico, queda fuera del alcance.

## Comprobación y autonomía

El tipo de comprobación disponible es lo que más limita la autonomía de un flujo. Un agente solo puede trabajar sin supervisión si algo le dice, en cada vuelta, si va bien.

| Tipo de comprobación | Qué es | Autonomía máxima recomendada | Patrón habitual |
|---|---|---|---|
| **Ejecutable** | Un programa dice si el resultado es correcto: tests, validadores, esquemas, conciliación de totales | N2; N3 solo con evaluaciones (G2) que lo respalden | P7 acotado; P2 con validaciones |
| **Por rúbrica** | Criterios explícitos que aplica un evaluador, modelo o persona; si es un modelo, calibrado antes ([verificación](16-verificacion.md)) | N1–N2: el evaluador filtra y una persona aprueba lo que sale | P6 |
| **Humana** | Solo una persona experta puede juzgar el resultado | N1: el agente propone y la persona decide | O4 en cada salida |

Niveles de autonomía de un flujo:

| Nivel | Qué hace el agente |
|---|---|
| **N0 · Consulta** | Lee, explica y propone; no cambia nada |
| **N1 · Asistido** | Actúa con una persona que aprueba cada acción relevante |
| **N2 · Tarea acotada** | Ejecuta el flujo completo y entrega el resultado para su aprobación |
| **N3 · Desatendido** | Se ejecuta sin intervención en cada ejecución; se supervisa por muestreo y métricas |

El [ejemplo con OpenCode](../ejemplos/opencode/marco.md#niveles-de-autonomía) concreta estos niveles para A9 con permisos de herramientas.

> [!WARNING]
> **El riesgo de la acción puede bajar el nivel, nunca subirlo.** Una acción irreversible o de alto impacto exige intervención humana (O4) aunque exista una comprobación ejecutable.

## Arquetipos básicos

### A1 · Triaje

- **Señal:** Llegan muchas entradas heterogéneas que hay que repartir o resolver.
- **Secuencia:** Recibir → Clasificar → Priorizar → Resolver o asignar → Escalar

```mermaid
flowchart LR
  I["Entrada"] --> C["Clasificar y priorizar"]
  C --> R{"¿Ruta clara?"}
  R -->|Sí| A["Resolver o asignar"]
  R -->|No| H["Escalar"]
```

- **Fórmula:** P3 + P2 por ruta + O3[evento] + H2[sistema origen] + S2[base de conocimiento] + S3[ejemplos por categoría] + O4[criterio de escalado]
- **Parámetros:** `fuente` · `categorías` · `reglas de prioridad` · `acción por ruta` · `escalado` · `modelo clasificador`
- **Comprobación:** Por rúbrica: casos etiquetados con su categoría y prioridad correctas.
- **Autonomía máxima:** N2 para clasificar y asignar. Las respuestas que salen de la organización, según su riesgo: envío automático solo con umbral de confianza respaldado por evaluaciones. Si lo que se clasifica son personas y la clasificación influye en decisiones sobre ellas, N1.
- **Métrica:** Acierto de categoría · urgencias no escaladas · tiempo a primera respuesta
- **Cuándo no:** Categorías imposibles de definir de antemano o muy solapadas. Volumen tan bajo que una persona lo hace más barato. Entradas que solo se entienden conversando (A11). Nadie envía entradas y hay que observar unas fuentes para descubrir qué merece atención (A8).
- **Instancias:** Soporte al cliente, incidencias IT, solicitudes a RR. HH., cribado de candidaturas (ver la advertencia). Caso desarrollado: [triaje de soporte](../aplicaciones/triaje-soporte.md).

> [!WARNING]
> **Clasificar personas no es clasificar tickets.** Cribar candidaturas o solicitudes de prestaciones puede ser de alto riesgo según el Reglamento de IA. El artículo 22 del RGPD se aplica si la decisión se basa únicamente en tratamiento automatizado y produce efectos jurídicos o afecta significativamente a la persona. Como criterio de diseño, limita la autonomía a N1, garantiza intervención humana efectiva y evalúa por grupos ([marco legal](11-marco-legal.md#flujos-que-tratan-datos-de-personas-o-deciden-sobre-ellas)).

### A8 · Vigilancia y alerta

- **Señal:** Hay que enterarse a tiempo de cambios relevantes en fuentes que nadie revisa a diario.
- **Secuencia:** Observar → Detectar cambios respecto a lo ya visto → Filtrar por relevancia → Agrupar y priorizar → Alertar → Registrar la respuesta

```mermaid
flowchart LR
  F["Observar fuentes"] --> C["Comparar con lo ya visto"]
  C --> R{"¿Cambio relevante?"}
  R -->|Sí| A["Alertar"]
  R -->|No| G["Registrar sin alertar"]
  A --> M["Actualizar memoria"]
  G --> M
```

- **Fórmula:** P2 + O3[calendario o evento] + H1/H2[fuentes, solo lectura] + S1[criterio de relevancia] + C3[estado de lo ya visto] + O4[notificar] + G2[alertas etiquetadas]
- **Parámetros:** `fuentes` · `frecuencia` · `criterio de relevancia` · `umbral de alerta` · `destinatarios y canal` · `agrupación` · `exclusiones`
- **Comprobación:** Por rúbrica: alertas etiquetadas como útiles o no, y cambios importantes sembrados en las fuentes para medir los que se escapan.
- **Autonomía máxima:** N3 para alertar. Cualquier acción posterior pasa a A6, con su propio control.
- **Métrica:** *Recall* de cambios relevantes · alertas útiles sobre el total (precisión) · tiempo hasta la alerta
- **Cuándo no:** Basta una regla fija, como un umbral numérico o un estado que ya informa el sistema. Nadie va a atender las alertas. Las fuentes son contenido hostil y el flujo tiene acceso a datos valiosos: lectura en cuarentena ([seguridad](10-seguridad.md)). Vigilar a personas (rendimiento o comportamiento de trabajadores) es otro problema: alto riesgo y protección de datos ([marco legal](11-marco-legal.md#flujos-que-tratan-datos-de-personas-o-deciden-sobre-ellas)).
- **Instancias:** Vigilancia normativa, seguimiento de competidores, problemas que crecen en los logs de despliegue, anomalías en métricas de negocio, vencimientos de contratos y certificados

> A1 da salida a cada entrada que llega; A8 observa unas fuentes y casi siempre concluye que no hay nada que contar. Si hay que dar salida a cada elemento, es A1. Si lo habitual es descartar casi todo y el valor está en no perderse lo importante, es A8. Sus riesgos son distintos: en A1, clasificar mal; en A8, callar ante un cambio importante o alertar tanto que nadie lea las alertas.

Desarrollado con un caso ficticio en [Vigilancia y alerta](../aplicaciones/vigilancia-alerta.md).

### A2 · Producción documental

- **Señal:** Hay que generar un documento con estructura conocida a partir de datos.
- **Secuencia:** Brief → Recopilar datos → Borrador → Revisar contra rúbrica → Aprobar

```mermaid
flowchart LR
  B["Encargo y datos"] --> D["Redactar borrador"]
  D --> R["Revisar con rúbrica"]
  R -->|Ajustes| D
  R -->|Conforme| H["Aprobación humana"]
```

- **Fórmula:** P2 + P6[rúbrica] + H2/H3[fuentes] + S1[guía del dominio] + S3[documentos modelo] + O4[aprobador]
- **Parámetros:** `tipo de documento` · `fuentes` · `plantilla` · `rúbrica` · `máx. iteraciones` · `aprobador`
- **Comprobación:** Por rúbrica. Ejecutable para el formato y para las cifras que se pueden recalcular.
- **Autonomía máxima:** N2 para el borrador; una persona aprueba antes de difundir.
- **Métrica:** Cumplimiento de rúbrica · ediciones humanas por documento
- **Cuándo no:** Documentos únicos sin estructura que se repita. Textos cuyo valor es el criterio de quien los firma: ahí basta con asistencia puntual (P1).
- **Instancias:** Informe mensual, propuesta comercial, acta de reunión, artículo de blog

Caso de uso de referencia: [informe semanal recurrente](04-casos-de-uso.md); aún no tiene desarrollo aplicado.

### A3 · Investigación y síntesis

- **Señal:** Una pregunta abierta que exige consultar fuentes que no se conocen de antemano.
- **Secuencia:** Pregunta → Planificar fuentes → Buscar en paralelo → Verificar → Sintetizar

```mermaid
flowchart LR
  P["Pregunta abierta"] --> B["Planificar y buscar fuentes"]
  B --> V["Verificar citas y datos"]
  V -->|Falta respaldo| B
  V -->|Respaldado| S["Sintetizar respuesta"]
  S --> H["Validación humana"]
```

- **Fórmula:** P5 + O1[trabajadores] + H1[búsqueda] + C2[notas] + P6[verificación de datos]
- **Parámetros:** `pregunta` · `fuentes permitidas` · `nº máx. de subagentes` · `profundidad` · `formato de salida`
- **Comprobación:** Humana para las conclusiones. Por rúbrica para la trazabilidad: cada afirmación tiene una fuente que la respalda.
- **Autonomía máxima:** N2 para recopilar y ordenar fuentes; N1 para las conclusiones.
- **Métrica:** Afirmaciones con fuente verificada · cobertura frente a revisión experta
- **Cuándo no:** La respuesta está en una fuente conocida (basta P1 con S2). La pregunta es sobre datos propios (A10). La misma pregunta se repite de forma continua sobre las mismas fuentes (A8). El contenido que se lee es hostil y el flujo tiene acceso a datos valiosos: ver [seguridad](10-seguridad.md).
- **Riesgos propios:** Afirmaciones sin fuente para rellenar huecos; consultas de búsqueda que llevan el contexto interno de la pregunta. Verificación de citas con un script y búsqueda sin contexto interno ([cuando falta un dato](10-seguridad.md#cuando-al-agente-le-falta-un-dato)).
- **Instancias:** Análisis de competidores, impacto de una norma ya publicada, due diligence, estado del arte

Caso de uso de referencia: [informe de investigación](04-casos-de-uso.md); aún no tiene desarrollo aplicado.

### A10 · Análisis exploratorio de datos

- **Señal:** Una pregunta sobre datos que no tiene un informe hecho y exige explorar, calcular y contrastar hipótesis.
- **Secuencia:** Pregunta → Entender los datos → Calcular con código → Contrastar → Presentar con el método

```mermaid
flowchart LR
  P["Pregunta sobre datos"] --> E["Explorar datos"]
  E --> C["Calcular con código"]
  C --> V["Contrastar resultados"]
  V -->|Falla| E
  V -->|Pasa| R["Explicar método y límites"]
```

- **Fórmula:** P7[acotado] + H3[cálculo] + H2[orígenes] + G1[solo lectura] + C2[cuaderno de análisis] + O4[conclusiones]
- **Parámetros:** `fuentes de datos` · `permisos de lectura` · `entorno de ejecución` · `límite de pasos` · `formato de salida` · `quién valida`
- **Comprobación:** Ejecutable para los cálculos, porque el código se puede volver a ejecutar. Humana para la interpretación.
- **Autonomía máxima:** N2 para calcular; una persona valida las conclusiones antes de usarlas.
- **Métrica:** Resultados idénticos al volver a ejecutar · cifras que coinciden con un control manual · preguntas resueltas sin rehacer el análisis
- **Cuándo no:** El mismo análisis se repite cada semana: entonces es A5 + A2. Los datos no pueden llevarse al entorno de cálculo. La pregunta exige datos personales que el flujo no está autorizado a tratar.
- **Instancias:** Análisis de ventas ad hoc, causas de un aumento de incidencias, exploración de una encuesta, dimensionado de capacidad

Desarrollado con un caso ficticio en [Análisis exploratorio de datos](../aplicaciones/analisis-exploratorio-datos.md).

> A5 y A10 trabajan con datos, pero no producen lo mismo. A5 deja datos limpios en un destino y se repite igual en cada ejecución. A10 responde a una pregunta y cada ejecución es distinta.

### A4 · Revisión y conformidad

- **Señal:** Hay que comprobar un documento o entregable contra una política o norma.
- **Secuencia:** Recibir → Dividir por áreas → Revisar contra política → Informe de hallazgos → Decisión humana

```mermaid
flowchart LR
  D["Entregable"] --> A["Revisar por áreas"]
  A --> H["Consolidar hallazgos"]
  H --> R["Informe con evidencia"]
  R --> P["Decisión humana"]
```

- **Fórmula:** P4[por área] + S1[política] + S2[normativa] + P6[consolidación] + O4[decisión]. Si las áreas deben acordar un criterio común, P9 en lugar de P4.
- **Parámetros:** `tipo de documento` · `áreas` · `política aplicable` · `niveles de severidad` · `umbral de decisión`
- **Comprobación:** Por rúbrica: hallazgos contra la norma, con una muestra revisada por una persona experta para medir el *recall*.
- **Autonomía máxima:** N2 para informar; la decisión es humana.
- **Métrica:** *Recall* frente a revisión experta · falsos positivos
- **Cuándo no:** Normas ambiguas sin criterio que se pueda aplicar caso por caso. Decisiones con efectos jurídicos sobre personas: el flujo prepara, decide una persona (ver [marco legal](11-marco-legal.md#flujos-que-tratan-datos-de-personas-o-deciden-sobre-ellas)).
- **Instancias:** Contratos, facturas, auditoría de gastos, revisión de código, accesibilidad

Caso aplicado en composición con A5: [ficha de anonimización](../fichas/anonimizacion.md).

### A5 · Transformación de datos

- **Señal:** Datos de un origen deben limpiarse, convertirse y llevarse a otro destino.
- **Secuencia:** Extraer → Limpiar → Transformar → Validar → Cargar o publicar

```mermaid
flowchart LR
  O["Origen"] --> L["Limpiar y transformar"]
  L --> V{"¿Pasa las validaciones?"}
  V -->|No| X["Detener y corregir"]
  V -->|Sí| D["Cargar en destino"]
```

- **Fórmula:** P2 + H3[código] + H2[origen, destino] + O2[validaciones] + G2[controles de calidad]
- **Parámetros:** `origen` · `esquema destino` · `reglas de limpieza` · `validaciones` · `frecuencia`
- **Comprobación:** Ejecutable: esquemas, reglas de validación y conciliación de totales.
- **Autonomía máxima:** N3, con validaciones que bloquean la carga y alertas (G3).
- **Métrica:** Registros válidos · discrepancias frente a control manual
- **Cuándo no:** Basta con reglas deterministas: un proceso ETL sin modelo es más barato y fiable. El modelo se reserva para lo no estructurado (texto libre, documentos escaneados).
- **Instancias:** Conciliación bancaria, migración de CRM, cuadro de mando, consolidación de Excel

Caso aplicado en composición con A4: [ficha de anonimización](../fichas/anonimizacion.md).

### A6 · Ejecución operativa

- **Señal:** Un evento obliga a realizar acciones en varios sistemas.
- **Secuencia:** Disparador → Comprobar condiciones → Actuar en sistemas → Confirmar → Registrar

```mermaid
flowchart LR
  E["Evento"] --> C["Comprobar condiciones"]
  C --> A{"¿Acción irreversible?"}
  A -->|Sí| H["Aprobación humana"]
  A -->|No| X["Actuar"]
  H --> X
  X --> V["Confirmar estado y registrar"]
```

- **Fórmula:** P2 + O3[evento] + H2[sistemas con API] o H4[sistemas sin API] + G1[permisos] + O4[acciones irreversibles]
- **Parámetros:** `disparador` · `condiciones previas` · `acciones y sistemas` · `acciones con aprobación` · `registro`
- **Comprobación:** Ejecutable si se puede confirmar el estado final en cada sistema; si no, humana.
- **Autonomía máxima:** N2 para acciones reversibles. Las irreversibles, siempre con O4.
- **Métrica:** Tareas completadas sin intervención · errores por acción
- **Cuándo no:** Una integración determinista sin modelo ya resuelve el proceso. Acciones irreversibles sin forma de confirmar el resultado.
- **Instancias:** Alta de empleado, gestión de pedidos, reservas, cierre de cuentas

Caso de uso de referencia: [gestión de facturas de proveedores](04-casos-de-uso.md); aún no tiene desarrollo aplicado.

### A11 · Asistente conversacional

- **Señal:** Personas preguntan o piden cosas en lenguaje natural y la respuesta se construye en varios turnos.
- **Secuencia:** Entender la petición → Aclarar lo que falta → Consultar conocimiento o sistemas → Responder o actuar → Escalar a una persona

```mermaid
flowchart LR
  P["Petición"] --> C{"¿Falta contexto?"}
  C -->|Sí| A["Aclarar"] --> C
  C -->|No| F["Consultar fuentes"]
  F --> R{"¿Hay respaldo?"}
  R -->|Sí| S["Responder"]
  R -->|No| H["Decir no consta o escalar"]
```

- **Fórmula:** P1 (P3 si hay dominios distintos; P8 si el caso pasa entre especialistas) + S2[base de conocimiento] + H2[sistemas, solo lectura por defecto] + C3[memoria con política] + G1 + O4[escalado] + G2[conversaciones de prueba]
- **Parámetros:** `audiencia` · `ámbito permitido` · `fuentes de conocimiento` · `acciones permitidas` · `criterio de escalado` · `memoria y retención` · `canal`
- **Comprobación:** Por rúbrica, sobre conversaciones de prueba y una muestra de conversaciones reales. Humana para los casos sensibles.
- **Autonomía máxima:** N2 para informar desde fuentes aprobadas. Las acciones en sistemas, como en A6. La persona sabe desde el principio que habla con un sistema de IA.
- **Métrica:** Consultas resueltas sin escalar · escalados correctos · respuestas con la fuente correcta · satisfacción
- **Cuándo no:** Las entradas llegan por un canal asíncrono y solo hay que repartirlas (A1). La respuesta exige criterio profesional con responsabilidad (jurídico, médico): el asistente ayuda a quien responde, no responde por él.
- **Riesgos propios:** Memoria persistente con datos personales (C3), suplantación de la persona usuaria, instrucciones ocultas en los documentos de la base de conocimiento, respuestas inventadas cuando la base no tiene el dato (la respuesta correcta es «no consta» o escalar). Obligación de informar de que se interactúa con una IA ([marco legal](11-marco-legal.md#flujos-que-tratan-datos-de-personas-o-deciden-sobre-ellas)).
- **Instancias:** Atención al cliente de primer nivel, asistente interno de RR. HH., mesa de ayuda de TI, asistente de formación

Desarrollado con un caso ficticio en [Asistente conversacional](../aplicaciones/asistente-conversacional.md).

## Arquetipos compuestos de dominio

### A7 · Migración asistida

Desarrollado en [Migración asistida](../aplicaciones/migracion-asistida.md).

- **Señal:** Muchas unidades (repositorios, servicios, esquemas, documentos) deben llegar a un destino conocido con transformaciones que se repiten.
- **Secuencia:** Extraer el contrato del destino → Revisar cada unidad contra el catálogo → Planificar → Aplicar → Verificar → Registrar el estado

```mermaid
flowchart LR
  D["Contrato destino"] --> U["Revisar cada unidad"]
  U --> P["Planificar cambio"]
  P --> A["Aplicar por unidad"]
  A --> V["Verificar y registrar"]
  V -->|Brecha común| B["Backlog de plataforma"]
```

- **Fórmula:** A5[contrato] + A4[catálogo] + A2[plan] + A6 o A9[aplicar] + C3[catálogo y estado por unidad] + O3[campaña] + O4[aprobación por unidad]
- **Parámetros:** `unidad` · `contrato del destino` · `catálogo de patrones` · `modo de despliegue` · `oleadas` · `criterio de equivalencia`
- **Comprobación:** Ejecutable cuando la equivalencia entre origen y destino se puede comprobar (compilación, tests, cifras comparadas). Si no, por rúbrica del catálogo.
- **Autonomía máxima:** N3 en modo verificación, que solo informa. N2 en modo campaña, con un cambio revisado por unidad.
- **Métrica:** Cambios aceptados sin cambios mayores · unidades migradas por oleada · patrones nuevos incorporados al catálogo
- **Cuándo no:** Una única pieza grande. Cambios de diseño más que de patrones. Destino sin definir. Cambios que exigen coordinar varias unidades a la vez.
- **Instancias:** Actualización de versión de lenguaje o framework, cambio de plantillas de despliegue, secretos a un gestor central, cambio de base de datos

### A9 · Desarrollo agéntico

Desarrollado en [Desarrollo agéntico](../aplicaciones/desarrollo-agentico.md).

- **Señal:** Hay que cambiar código que tiene una verificación ejecutable.
- **Secuencia:** Especificar → Explorar → Planificar → Implementar en rama → Verificar → Revisar con otro agente → Proponer con evidencias → Aprobación humana

```mermaid
flowchart LR
  T["Tarea y criterios"] --> I["Implementar en rama"]
  I --> V["Ejecutar comprobaciones"]
  V -->|Falla| I
  V -->|Pasa| R["Revisión independiente"]
  R --> H["Aprobación humana"]
```

- **Fórmula:** P7[acotado] + H3[verificación ejecutable] + S1[contexto del repositorio] + O1[revisor independiente] + G1[permisos de comandos] + O4[fusión] + G2[tasa de aceptación]
- **Parámetros:** `comando de verificación` · `nivel de autonomía` · `límite de pasos` · `modelo por rol` · `comandos permitidos` · `criterio de revisión`
- **Comprobación:** Ejecutable: tests, compilación, linter y comprobación de tipos. Es la condición para usar este arquetipo.
- **Autonomía máxima:** N2. N3 solo para revisión automática o dentro de una campaña de A7.
- **Métrica:** Cambios aceptados sin cambios mayores · retrabajo tras revisión · defectos escapados
- **Cuándo no:** No hay verificación ejecutable: el cambio se trata como A2 (borrador revisado por una persona). Proyecto nuevo sin código ni tests: primero la variante de arranque.
- **Instancias:** Funcionalidad nueva, corrección de bugs, generación de tests, actualización de dependencias, corrección de vulnerabilidades, refactor local

> [!NOTE]
> **A9 es el caso más claro de la regla de comprobación y autonomía.** Con una verificación ejecutable fiable, P7 deja de ser el último recurso porque el entorno dice al agente, en cada vuelta, si va bien.

## Un arquetipo, dos instancias

El mismo arquetipo A1 configurado para dos departamentos. El esqueleto, los componentes y la forma de evaluar son idénticos; solo cambia la configuración.

**`a1-soporte-clientes.yaml`**

```text
arquetipo: A1-triaje
nombre: soporte-clientes
disparador: correo en soporte@empresa
entrada: conector-correo
clasificador:
  modelo: pequeño
  categorias: [facturación, técnica, baja, otros]
  ejemplos: skills/soporte/ejemplos
prioridad:
  urgente_si: [cliente premium, caída de servicio]
rutas:
  facturación: {herramienta: crm-lectura,
                accion: borrador}
  técnica:     {conocimiento: kb-producto,
                accion: borrador}
  baja:        {skill: retencion,
                accion: borrador}
  otros:       {accion: escalar}
aprobacion:
  revisar: todos
  auto_enviar_si: facturación y confianza > 0.9
evaluacion: evals/soporte-50-casos
```

**`a1-solicitudes-rrhh.yaml`**

```text
arquetipo: A1-triaje
nombre: solicitudes-rrhh
disparador: formulario de la intranet
entrada: conector-formularios
clasificador:
  modelo: pequeño
  categorias: [vacaciones, nóminas,
               certificados, conflicto]
  ejemplos: skills/rrhh/ejemplos
prioridad:
  urgente_si: [conflicto, baja médica]
rutas:
  vacaciones:   {herramienta: sistema-ausencias,
                 accion: responder}
  nóminas:      {conocimiento: politica-retributiva,
                 accion: borrador}
  certificados: {skill: generar-certificado,
                 accion: borrador}
  conflicto:    {accion: escalar}
aprobacion:
  revisar: nóminas, certificados
evaluacion: evals/rrhh-40-casos
```

## Biblioteca de componentes compartidos

Estas piezas se construyen una vez y se reutilizan entre arquetipos. Son la inversión que más rentabiliza la generalización.

| Componente | Tipo | Lo usan | Qué aporta |
|---|---|---|---|
| Clasificador con ejemplos | `M1` `S3` | A1, A4, A8, A11 | Clasificar cualquier entrada a partir de una lista de categorías y ejemplos. |
| Evaluador por rúbrica | `P6` | A2, A3, A4, A11 | Puntuar un texto contra criterios configurables y devolver correcciones. |
| Skill de estilo corporativo | `S1` | A1, A2, A3, A11 | Tono, terminología y formato de la organización en todo lo que se redacta. |
| Conectores de sistemas | `H2` | Todos | Acceso a correo, CRM, ERP, documentos, con permisos ya definidos. |
| Verificador de fuentes | `P6` `H1` | A3, A4 | Comprobar que cada afirmación tiene respaldo en una fuente citada. |
| Entorno de cálculo aislado | `H3` `G1` | A5, A9, A10 | Ejecutar código sobre datos de solo lectura, sin salida a la red. |
| Pasarela de control | `O2` `H3` `S1` `G1` `G3` | Todos los que envían contenido a modelos o sistemas externos | Interceptar, inspeccionar, transformar o bloquear y registrar lo que entra o sale de un modelo. Ver la descripción más abajo. |
| Hook de envío externo | `O2` | A1, A2, A6, A11 | Instancia de la pasarela: bloquear cualquier envío fuera de la organización sin aprobación y seudonimizar lo que sale hacia modelos públicos ([ficha de anonimización](../fichas/anonimizacion.md)). |
| Paso de aprobación | `O4` | Todos | Presentar propuesta, motivo y opciones a una persona, y registrar la decisión. |
| Registro de trazas | `G3` | Todos | Formato común de logs para comparar flujos y detectar fallos. |

### Pasarela de control

Hasta la versión 0.2 figuraba como arquetipo candidato **A8**. Se retiró como arquetipo porque no produce un resultado propio: es un control que se coloca en el camino de cualquier flujo. Como nunca fue un arquetipo consolidado, el código A8 se reasignó a [Vigilancia y alerta](#a8--vigilancia-y-alerta) ([`CONTRIBUTING.md`](../../CONTRIBUTING.md#códigos)).

- **Secuencia:** Interceptar → Inspeccionar → Transformar o bloquear → Dejar pasar → Restaurar → Registrar
- **Fórmula:** P2 + O2[pasarela] + H3[detectores] + S1[política] + C2[estado de sesión] + G1[salida solo por la pasarela] + G3
- **Parámetros:** `destinos` · `puntos de inserción` · `categorías y acción` · `umbral de bloqueo` · `retención`
- **Métrica:** *Recall* por categoría · utilidad de la respuesta · latencia añadida
- **Instancias:** Seudonimización de consultas a modelos públicos ([ficha de anonimización](../fichas/anonimizacion.md)). Candidatas: filtro de *prompt injection* en las entradas, control de acciones irreversibles en las salidas de herramientas.

## Composición de arquetipos

Los procesos reales suelen encadenar arquetipos. La salida de uno es la entrada del siguiente, con un formato acordado entre ambos.

- Pon primero el arquetipo del **resultado principal**: el que responde al objetivo por el que se usa el flujo. Añade después solo los arquetipos que producen otro resultado necesario; las fuentes, los modelos, la búsqueda y los pasos auxiliares no forman por sí solos una composición.
- Si dos resultados tienen importancia equivalente, elige primero el que el caso presenta como objetivo principal. Si el texto no lo aclara, registra la duda en vez de inferir el orden a partir de la secuencia técnica.
- **A1 → A2:** se clasifica una solicitud y se genera el documento que responde a ella (oferta, certificado).
- **A8 → A1:** lo que detecta la vigilancia entra como una entrada más en una cola de triaje.
- **A8 → A3:** una alerta abre una investigación sobre su alcance (por ejemplo, el impacto de una norma recién publicada).
- **A3 → A2:** se investiga y después se redacta un informe con formato corporativo.
- **A10 → A2:** se analiza una pregunta sobre datos y se redacta el informe con el método y las cifras.
- **A11 → A1 o A6:** el asistente recoge la petición en la conversación y la pasa a triaje o a ejecución.
- **A5 → A4 → A6:** se consolidan las facturas, se revisan contra la política y se lanza el pago de las aprobadas.

## Reglas para generalizar bien

- **Regla de tres.** Convierte un flujo en arquetipo solo después de haber construido dos o tres instancias parecidas.
- **Conocimiento en skills.** Lo específico del dominio va en skills y ejemplos, nunca dentro del esqueleto del flujo.
- **Interfaces fijas.** Cada paso recibe y devuelve un formato acordado, para poder cambiar uno sin tocar los demás.
- **Pocos parámetros.** Si un arquetipo necesita más de diez parámetros para cubrir un caso, probablemente son dos arquetipos.
- **Aprobación por instancia.** Dónde interviene una persona depende del riesgo del caso concreto, no del arquetipo. La autonomía máxima del arquetipo es un techo, no un objetivo.
- **Evaluación por instancia.** La métrica es del arquetipo; el conjunto de casos de prueba es de cada instancia.

---

<!-- navegación -->
[← Elegir el patrón](06-elegir-patron.md) · [Índice](../index.md) · [Plantilla de diseño de flujo →](08-plantilla.md)
