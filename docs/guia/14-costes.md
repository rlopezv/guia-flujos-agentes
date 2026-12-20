# Costes y latencia

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Ninguno: el método no fija precios ni proveedores | Orientativo |

El coste no es solo la factura del modelo. Compara alternativas que alcanzan el mismo criterio de calidad y cuenta el trabajo humano, los errores y la operación. Las tarifas cambian; usa los precios vigentes de cada vía de acceso en el cálculo real y anota la fecha.

## Qué medir

| Componente | Qué incluir |
|---|---|
| **Modelo** | Tokens de entrada y salida por llamada, número de llamadas, repeticiones, evaluadores y llamadas a subagentes |
| **Herramientas y servicios** | APIs, búsquedas, almacenamiento, ejecución de código y servicios auxiliares |
| **Infraestructura** | Cómputo, memoria, red, registros, retención y capacidad reservada ociosamente |
| **Tiempo humano** | Preparación, revisión, aprobaciones, corrección de fallos y mantenimiento de instrucciones y evaluaciones |
| **Retrabajo y fallos** | Salidas rechazadas, ejecuciones repetidas, incidentes, recuperación y coste de errores escapados |

Una estimación sencilla por ejecución es:

```text
C_total =
    C_modelo
  + C_herramientas
  + C_infraestructura
  + C_personas
  + C_retrabajo
```

Para el modelo, calcula cada llamada por separado:

```text
C_modelo = suma(llamadas × [tokens_entrada × tarifa_entrada
                            + tokens_salida × tarifa_salida])
```

Usa las unidades y reglas de facturación reales del proveedor, incluidos los cargos por herramientas o almacenamiento si los hay. No supongas que una llamada equivale a una ejecución: un agente puede hacer varias llamadas, repetirlas o lanzar subagentes.

## Compara por resultado aceptado

El coste por ejecución puede ocultar que una opción falla más o exige más revisión. Usa:

```text
C_aceptado = coste total del periodo / resultados aceptados que cumplen el criterio
```

Compara solo opciones que hayan alcanzado un nivel de calidad equivalente. Registra también latencia p50/p95, tasa de aceptación, intervenciones, repeticiones y errores. Si una opción cuesta menos pero produce más defectos o más revisión, no es necesariamente más eficiente.

Antes de automatizar, toma una línea base del proceso actual: tiempo por unidad, variación, errores, volumen y coste de corregirlos. Para tareas nuevas sin línea base, etiqueta la estimación como hipótesis y mide un piloto.

## Elegir entre una skill, un flujo fijo y un agente

| Opción | Coste que suele dominar | Cuándo probarla primero |
|---|---|---|
| **Skill o instrucciones reutilizables** | Tokens de contexto y mantenimiento; cada llamada sigue usando el modelo | El proceso cabe en una llamada y solo hace falta conocimiento o procedimiento reutilizable |
| **Flujo de pasos fijos** | Llamadas y servicios previsibles; desarrollo y mantenimiento de la integración | Los pasos, rutas y validaciones se conocen de antemano |
| **Agente con autonomía** | Llamadas y tokens variables, herramientas, reintentos, ejecución y supervisión | El recorrido no se puede fijar por adelantado y el agente obtiene información útil del entorno para decidir el siguiente paso |

No son opciones excluyentes: un flujo puede usar skills, y un agente puede trabajar dentro de un flujo fijo. Empieza por la alternativa más simple y añade autonomía solo si la evaluación muestra una mejora que compense el coste y el riesgo.

## Limita el gasto y la demora

- Fija límites de pasos, llamadas, tokens, tiempo y coste por ejecución. Define qué hace el flujo al alcanzarlos: parar, escalar o entregar un resultado parcial.
- Usa código o reglas deterministas para validaciones que no requieren juicio del modelo.
- No repitas el contexto completo si basta con pasar un resumen verificable o una referencia.
- Reserva modelos y evaluadores más capaces para los pasos que lo justifiquen; valida que el modelo barato mantiene el umbral de calidad.
- No paralelices tareas dependientes. El paralelismo puede reducir la demora y aumentar el coste.
- Mide por separado el coste de fallos y reintentos. Un bucle sin condición de parada puede multiplicar ambos.

El coste puede ser un presupuesto duro, un umbral de escalado o una métrica de observación. En todos los casos, el flujo necesita una ruta segura cuando no puede completar la tarea dentro de sus límites.

## Registro mínimo para una decisión

Anota por alternativa: versión del flujo y del modelo, vía de acceso, volumen, periodo, tarifas consultadas y fecha, llamadas medias y p95, coste total, tiempo humano, tasa de aceptación, errores y coste por resultado aceptado. Evita registrar prompts o datos sensibles solo para medir gasto; los recuentos agregados suelen bastar.

---

[← Correspondencia con otros catálogos](13-otros-catalogos.md) · [Índice](../index.md) · [Arquitectura de un agente implementado →](15-arquitectura.md)
