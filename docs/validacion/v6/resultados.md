# V6 · Cobertura de los arquetipos: resultados

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | si se repite la validación | Ninguno | Aprobada con condiciones |

Resultado de aplicar el [protocolo de V6](protocolo.md) a 100 casos del catálogo público de Google Cloud. **V6 se cierra con condiciones, no como cumplimiento íntegro de los dos criterios.** La cobertura medida antes de decidir el alcance fue del 83 %; al excluir los casos de predicción o recomendación sin un flujo agéntico, la estimación queda entre el 79 % y el 81 %. El acuerdo inicial medido fue del 71 %, por debajo del 80 %. Con los criterios de desempate que la guía añadió después (RC-45), el acuerdo estimado llega al 87 %; esa estimación se evaluará con nuevos casos.

## Resumen

| Medida | Resultado | Criterio | Evaluación |
|---|---|---|---|
| Casos asignados tras conciliar, antes de decidir el alcance | 83 de 100 (83 %) | ≥ 80 % | Cumple en la clasificación original |
| Acuerdo inicial medido en el arquetipo principal | 71 de 100 (71 %) | ≥ 80 % | No cumple |
| Acuerdo estimado con los criterios de RC-45 | hasta 87 de 100 (87 %) | ≥ 80 % | Cumpliría; estimación pendiente de evaluar con los casos que se aborden |
| Cobertura estimada tras aplicar la decisión de alcance | entre 79 % y 81 % | ≥ 80 % | No concluyente |
| Kappa de Cohen sobre el arquetipo principal | 0,67 | — | Acuerdo sustancial |
| Asignados sobre los casos clasificables | 83 de 89 (93,3 %) | — | Sin los 11 casos de descripción insuficiente |

Arquetipo principal tras conciliar: A2 23 · A11 15 · A10 12 · A5 10 · A1 5 · A3 4 · A6 4 · A8 4 · A9 4 · A4 2. A7 no aparece, algo esperable en un compuesto de dominio. Los seis casos que no encajan (investigación científica, generación de música, personalización de contenido, acceso a modelos y entrenamiento de modelos) no forman un arquetipo candidato.

## Condiciones de la aprobación

1. **Una persona y una sesión de modelo.** El protocolo pide dos personas. La segunda clasificación la hizo una sesión nueva de modelo, sin acceso al historial de la conversación en que se diseñó la guía. Solo recibió la hoja de casos y el documento de arquetipos; no recibió el protocolo ni la clasificación de la persona. No se registró un hash con fecha que permita acreditar el cierre previo de ambas hojas. La conciliación la hizo la persona, autora de la guía, con las notas de la sesión como argumento de la otra parte.
2. **El acuerdo medido no alcanza el criterio; el estimado sí.** Los desacuerdos se concentraron en las fronteras A5/A10, A2/A3, A3/A11 y A2/A11, en el orden de las composiciones y en el alcance de la predicción y la recomendación. La guía incluye ahora criterios de desempate, una regla para las composiciones y una decisión de alcance ([elegir un arquetipo](../../guia/07-arquetipos.md#elegir-un-arquetipo)). Aplicados a los mismos casos, cubren 16 de los 29 desacuerdos: de ahí el 87 %. Es una estimación y no una medición, porque los criterios se escribieron a partir de esos casos. **Se evaluará con los casos que se aborden:** cada caso aplicado nuevo que se clasifique con los criterios publicados indicará si el acuerdo se sostiene, y los desacuerdos que aparezcan se registrarán para revisar los criterios.
3. **La cobertura se midió antes de la decisión de alcance.** Con la regla nueva, algunos casos asignados de predicción o recomendación sin agente quedarían fuera de alcance. Según cuántos, la cobertura estaría entre el 79 % y el 81 %.
4. **Una sola fuente, comercial y de descripciones breves.** El resultado dice que el vocabulario de arquetipos sirve para ordenar casos publicados, no que un flujo diseñado con él funcione: eso lo validan V2 a V4.

## Fundamento conceptual y correspondencia

Los códigos A1–A11 son propios de la guía y agrupan flujos por **el resultado que producen**. No son una copia de una taxonomía externa: sus estructuras se componen con patrones P1–P9. La [correspondencia de patrones](../../guia/13-otros-catalogos.md#patrones) permite rastrear esa base en catálogos publicados. Algunos ejemplos de la relación:

| Arquetipo | Estructura de la guía | Correspondencias de los patrones |
|---|---|---|
| A1 · Triaje | P3 + P2 por ruta | *Routing* y secuencias en Anthropic, OpenAI, Microsoft y Google |
| A2 · Producción documental | P2 + P6 | *Prompt chaining* y evaluación iterativa en Anthropic, Microsoft y Google |
| A3 · Investigación y síntesis | P5 + P6 | *Orchestrator-workers*, *manager* o *coordinator*; revisión y crítica en Anthropic, OpenAI, Microsoft y Google |
| A5 · Transformación de datos | P2 + herramientas | Secuencias y uso de herramientas en Microsoft, Google y Andrew Ng |
| A10 · Análisis exploratorio de datos | P7 + cálculo con herramientas | Bucle de agente y uso de herramientas en Anthropic, OpenAI, Microsoft, Google y LangGraph |
| A11 · Asistente conversacional | P1; P3 o P8 si hay rutas o traspasos | Agente único, *routing* y *handoff* en los catálogos de la página 13 |

Las referencias de Anthropic, OpenAI, Microsoft, Google Cloud, LangChain, Andrew Ng y Liu et al. sustentan el vocabulario estructural. No definen directamente cada A ni demuestran por sí solas su cobertura.

La [correspondencia de arquetipos](../../guia/13-otros-catalogos.md#arquetipos) cruza ese eje de resultados con los seis tipos de agente del catálogo de Google, que se organizan por **a quién sirve** el agente. Con la correspondencia ampliada tras RC-45, 72 de los 83 casos asignados tienen un arquetipo principal incluido en la fila de su tipo:

| Tipo de agente | Casos cubiertos por la correspondencia |
|---|---:|
| Cliente | 12 de 15 |
| Empleado | 26 de 26 |
| Creativo | 11 de 16 |
| Código | 4 de 5 |
| Datos | 15 de 16 |
| Seguridad | 4 de 5 |

Es un contraste descriptivo, no una validación independiente: la correspondencia de empleados se amplió después de observar esta misma muestra y el catálogo de Google es también la fuente de V6. Sirve para mostrar que un tipo de usuario puede requerir varios resultados distintos; no corrige el 71 % de acuerdo medido ni convierte el 87 % estimado en una medición.

Si en el futuro hay una segunda persona disponible, conviene repetir la medición con una muestra nueva, con los criterios de desempate ya publicados y con un valor `FUERA DE ALCANCE` distinto de `NO ENCAJA`, fijado en el protocolo antes de clasificar.
