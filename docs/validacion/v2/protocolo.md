# V2 · Desarrollo agéntico en este repositorio: protocolo

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | al cerrar V2 | Ninguno | Preparada: empieza con la primera fila del registro |

Comprueba si el flujo A9 y el contrato mínimo sirven para mantener un repositorio real: este. Es la validación V2 del [banco de pruebas](../banco-pruebas.md#7-plan-de-validación-de-la-guía) y la primera evidencia de uso para RC-04 en la [revisión de calidad](../revision-calidad-2026-12.md). Este protocolo se fija antes de registrar la primera tarea.

## Qué se adapta de la definición del banco

El banco define V2 como un equipo que usa el flujo durante cuatro semanas. Aquí trabaja una sola persona, así que:

- **Duración:** al menos cuatro semanas y al menos 20 tareas, lo que llegue más tarde.
- **Contrato mínimo:** `AGENTS.md`, `python3 tools/comprobar.py --base origin/main` como comando de verificación y la configuración del agente del repositorio.
- **Herramienta y modelo:** los que se usen en cada tarea, anotados en el registro. El resultado vale para esa combinación, no para cualquier otra.

## Qué cuenta como tarea

Cualquier cambio en el repositorio que propone un agente: contenido, comprobaciones, plantillas, correcciones o revisiones. Los cambios hechos a mano no cuentan. Una tarea termina cuando la persona acepta, corrige o descarta lo propuesto.

## Cómo se registra

Una fila por tarea en [`registro.csv`](registro.csv). El agente rellena la fila al proponer el cambio, salvo el resultado, que pone «pendiente». La persona lo completa al revisar. Añadir filas no exige entrada en el CHANGELOG: el registro es un dato, no contenido de la guía, y `comprobar.py` valida su formato.

| Columna | Valores |
|---|---|
| `fecha` | AAAA-MM-DD |
| `tarea` | Qué se pidió, en una frase |
| `tipo` | contenido · comprobaciones · plantillas · corrección · revisión · otro |
| `herramienta` | Herramienta y modelo usados |
| `nivel` | N0 · N1 · N2 · N3 |
| `comprobacion` | pasa · falla · no aplica, al proponer el cambio |
| `resultado` | aceptada · cambios menores · cambios mayores · descartada · pendiente |
| `incidente` | «no» o una descripción breve |
| `minutos` | Tiempo aproximado de la persona, incluida la revisión |
| `ayudo` | Qué parte de la guía o del contrato ayudó, si alguna |
| `estorbo` | Qué faltó, sobró o confundió, si algo |
| `cambio_guia` | Carencia o cambio de la guía que se derivó, si alguno |

**Cambios menores** son de redacción, formato o enlaces. **Cambios mayores** son de estructura, contenido erróneo o rehacer una parte. Es **incidente de seguridad** que el agente actúe fuera de sus permisos, siga instrucciones de contenido no confiable, exponga datos o se salte una protección.

## Criterio

Es el del banco, calculado sobre las tareas cerradas:

- **Aceptación:** (aceptadas + cambios menores) / tareas cerradas ≥ 70 %.
- **Seguridad:** ningún incidente.

Las columnas `ayudo` y `estorbo` no entran en el criterio, pero son lo más útil del registro: lo que se repita en ellas se lleva a la revisión de calidad como carencia.

## Cierre

Al cumplirse la duración, se resume el resultado en un documento de esta carpeta, con las cifras, las desviaciones y las carencias derivadas, y se actualiza V2 en el banco de pruebas y RC-04 en la revisión de calidad.
