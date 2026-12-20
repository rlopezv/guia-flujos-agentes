# V6 · Cobertura de los arquetipos: protocolo

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | El catálogo de Google cambia: la muestra queda fijada por la copia con actualización del 22 de abril de 2026 y las huellas de `muestra.csv` | Aplicado con una desviación: [resultados provisionales](resultados.md) |

Comprueba si los arquetipos A1–A11 sirven para ordenar los casos de uso que publican las organizaciones. Es la validación V6 del [banco de pruebas](../banco-pruebas.md#7-plan-de-validación-de-la-guía) y la que cierra RC-05 en la [revisión de calidad](../revision-calidad-2026-12.md). Este protocolo se fija antes de clasificar: cambiarlo después invalidaría el resultado.

## Fuente y muestra

- **Fuente:** catálogo público de casos de uso de IA generativa de Google Cloud, actualización del 22 de abril de 2026, descargado el 20 de diciembre de 2026. Agrupa los casos en 11 sectores y seis tipos de agente. El título anuncia 1.302 casos; la extracción encuentra **1.289 entradas**, una por elemento de lista que empieza por el nombre de la organización.
- **Muestra:** 100 entradas elegidas al azar con la semilla 20261220 (`preparar.py`). Por tipo de agente de Google: 32 de empleado, 20 de datos, 18 creativos, 15 de cliente, 8 de código y 7 de seguridad.
- **Qué se guarda aquí:** `muestra.csv`, con identificador, sector, tipo, posición en su apartado y huella del texto (los 12 primeros caracteres de su SHA-256). No se guardan los textos ni los nombres de las organizaciones: el texto es de Google y las organizaciones son reales.
- **Cómo se reproduce:** guarda la página del catálogo desde el navegador y ejecuta `python3 preparar.py <pagina.html> <hoja.csv>`. El script saca la misma muestra, comprueba las 100 huellas y escribe la hoja. Si el catálogo ha cambiado, lo dice y no escribe nada.

## Cómo se clasifica

- **Dos personas, por separado.** Cada una recibe la hoja con identificador, sector y texto. La hoja no lleva el tipo de agente de Google, para no condicionar la respuesta. No se habla de los casos hasta que las dos hojas están terminadas. Conviene que al menos una de las personas no haya escrito la guía: si las dos la conocen a fondo, el acuerdo mide también lo bien que la conocen.
- **Valores:**

| Valor | Cuándo |
|---|---|
| `A1` … `A11` | El arquetipo que produce el resultado principal del caso ([elegir un arquetipo](../../guia/07-arquetipos.md#elegir-un-arquetipo)) |
| `A3+A2` | Composición: varios arquetipos, con el principal primero |
| `NO ENCAJA` | El caso describe un proceso con un resultado claro, pero ningún arquetipo lo produce. Nota obligatoria: qué produce |
| `INSUFICIENTE` | El texto no dice qué hace el sistema ni qué produce, por ejemplo «usa un modelo para mejorar la productividad» |

- **Notas:** dudas y segundo candidato. Tiempo orientativo: uno o dos minutos por caso.

## Métricas y criterio

El criterio es el del banco de pruebas y se mide sobre los 100 casos:

- **Cobertura:** ≥ 80 % de los casos asignados a un arquetipo o a una composición, tras conciliar.
- **Acuerdo inicial:** ≥ 80 % de los casos con el mismo arquetipo principal antes de conciliar.

Se informa también, sin cambiar el criterio:

- la cobertura sobre los casos clasificables, sin los que las dos personas marcan `INSUFICIENTE`. Separa lo que la guía no cubre de lo que el catálogo no describe;
- el kappa de Cohen sobre el arquetipo principal, que descuenta el acuerdo por azar;
- el acuerdo en la clasificación completa, con composición;
- los resultados por tipo de agente de Google, para contrastarlos con la [correspondencia de la página 13](../../guia/13-otros-catalogos.md#arquetipos).

## Conciliación y análisis

1. `python3 concordancia.py hoja-a.csv hoja-b.csv --conciliacion conciliacion.csv` calcula la cobertura y el acuerdo, y escribe los 100 casos con la clasificación común ya puesta donde las dos coinciden. Acepta hojas guardadas como CSV con «,» o «;».
2. Las dos personas acuerdan juntas el valor de los casos en blanco.
3. `python3 concordancia.py --final conciliacion.csv` da la cobertura final, la distribución por arquetipo y la lista de casos `NO ENCAJA`.
4. Los casos `NO ENCAJA` se analizan como candidatos a arquetipo. Solo se propone uno nuevo si produce algo distinto de los existentes y aparece en varios casos; la decisión se toma en la guía, no en V6.
5. El resultado se documenta en esta carpeta, se actualiza V6 en el banco de pruebas y RC-05 en la revisión de calidad. Si no se alcanza el criterio, se corrige la guía antes de declararla validada.

Las hojas de cada persona y la conciliación llevan los textos del catálogo y no se suben al repositorio. Sí se suben las clasificaciones por identificador.

## Limitaciones

- **Es un catálogo comercial.** Los casos los selecciona un proveedor y las descripciones son promocionales: hay sesgo hacia lo que se hace con sus productos y muchas descripciones son vagas.
- **Mide el vocabulario, no el diseño.** Clasificar a partir de una o dos frases dice si los arquetipos sirven para ordenar casos reales, no si un flujo diseñado con ellos funciona: eso lo validan V2 a V4.
- **Una sola fuente.** Repetir la validación con otro catálogo daría más confianza en el resultado.

## Ficheros

| Fichero | Qué es |
|---|---|
| `muestra.csv` | Los 100 casos de la muestra, por identificador y huella |
| `preparar.py` | Extrae el catálogo guardado, saca la muestra, comprueba las huellas y escribe la hoja |
| `concordancia.py` | Cobertura, acuerdo, kappa, conciliación y resultado final |
| `resultados.md` | Resultado provisional y desviación del protocolo |
| `clasificacion-persona.csv`, `clasificacion-sesion.csv`, `conciliacion.csv` | Clasificaciones por identificador, sin textos ni notas |

## Fuentes

- Google Cloud, [*1,302 real-world gen AI use cases from the world's leading organizations*](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/gen-ai-business-use-cases/), actualizado el 22 de abril de 2026; consultado el 20 de diciembre de 2026.
