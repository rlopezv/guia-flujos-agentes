# Cómo contribuir

Normas mínimas para que el contenido sea uniforme y para que `CHANGELOG.md` no se separe de lo que cambia. Valen igual para personas y para agentes. Todo lo que se puede comprobar lo comprueba `tools/comprobar.py`; lo demás, la lista de la plantilla de pull request.

## Principios

- **Un dato, un sitio.** La versión vigente solo está en `CHANGELOG.md`. Los códigos se definen en una sola página (elementos en la 03, arquetipos en la 07) y se resumen en la portada; las demás páginas enlazan.
- **Toda norma tiene su comprobación.** Si una norma no la puede comprobar el script, va como casilla en la plantilla de pull request. Una norma que nadie comprueba acaba desalineada.
- **Pocas normas.** Esta página fija el mínimo. Antes de añadir una norma nueva, piensa cómo se va a comprobar.

## Tipos de documento

| Tipo | Dónde | Plantilla | Estructura obligatoria |
|---|---|---|---|
| Página de la guía | `docs/guia/NN-nombre.md` | [`pagina-guia.md`](tools/plantillas/pagina-guia.md) | Título, tabla de revisión, cuerpo, «Fuentes» si hace falta, navegación |
| Ficha de elemento | Dentro de `docs/guia/03-elementos.md` | [`ficha-elemento.md`](tools/plantillas/ficha-elemento.md) | Qué es, Cuándo, Evitar, Ejemplo |
| Ficha de arquetipo | Dentro de `docs/guia/07-arquetipos.md` | [`ficha-arquetipo.md`](tools/plantillas/ficha-arquetipo.md) | Señal, Secuencia, Fórmula, Parámetros, Comprobación, Autonomía máxima, Métrica, Cuándo no, Instancias |
| Aplicación | `docs/aplicaciones/` | [`aplicacion.md`](tools/plantillas/aplicacion.md) | Título, tabla de revisión, arquetipo que desarrolla, cuándo encaja, fuentes, navegación |
| Ficha de flujo resuelta | `docs/fichas/` | [`ficha-flujo.md`](docs/plantillas/ficha-flujo.md) | Las ocho secciones de la plantilla |
| Perfil de organización | `docs/perfiles/` | [`perfil.md`](tools/plantillas/perfil.md) | Las diez secciones comunes, en orden |
| Ejemplo con una herramienta | `docs/ejemplos/<herramienta>/` | — | Tabla de revisión; lo propio de la herramienta, marcado como *[Volátil]*; fuentes con fecha de consulta |
| Plantilla para lectores | `docs/plantillas/` | — | Título, tabla de revisión, para qué sirve y dónde se explica, bloque con la plantilla |

Las plantillas de `tools/plantillas/` son para quien escribe la guía. Las de `docs/plantillas/` son para quien la usa.

## Reglas comunes

### Tabla de revisión

Todo documento de `docs/` y la hoja de ruta empiezan, justo después del título, con esta tabla:

```markdown
| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Ninguno | Estable |
```

- **Revisado:** fecha completa del último cambio, en el formato del ejemplo. Se actualiza en cada cambio del documento.
- **Próxima revisión:** mes y año, o un hito («tras la primera ejecución»). Un mes vencido hace fallar la comprobación mensual.
- **Contenido volátil:** qué partes caducan, o «Ninguno».
- **Estado:** preferiblemente uno de estos: «Borrador», «Sin validar en un caso real», «Estable», «Orientativo». Se puede añadir una aclaración.

### Códigos

| Familia | Rango | Se define en |
|---|---|---|
| M, H, S, C, O, G | Según la taxonomía (M1–M3, H1–H4, S1–S3, C1–C4, O1–O4, G1–G4) | `docs/guia/03-elementos.md` |
| P | P1–P9 | `docs/guia/03-elementos.md` |
| A | A1–A11 | `docs/guia/07-arquetipos.md` |
| N | N0–N3 | `docs/guia/07-arquetipos.md` |
| V, T, R | V1–V6, T01–T14, R1–R4 | `docs/validacion/banco-pruebas.md` |

- Los códigos son estables: no se renumeran ni se reutilizan. Un código retirado queda reservado.
- Excepción: el código de un **candidato** que nunca llegó a consolidarse se puede reasignar una sola vez, con una nota en la página que lo define y una entrada en `CHANGELOG.md`. Como el candidato nunca fue estable, la reasignación no cuenta como cambio de significado a efectos de versión. Así se reasignó A8, de la pasarela de control candidata a Vigilancia y alerta.
- Para añadir uno: definirlo en su página, añadirlo a la portada (`docs/index.md`) y a la taxonomía si es un elemento, ampliar el rango en `CODIGOS` de `tools/comprobar.py` y anotarlo en `CHANGELOG.md`.
- Cambiar el significado de un código exige revisar todas las páginas que lo usan (`grep -rn "P5" docs`).

### Fuentes, atribución y contenido volátil

- Toda afirmación sobre el estado actual (normas, productos, versiones, estudios, cifras) lleva un enlace en la sección «Fuentes» del documento, con su fecha.
- Las ideas tomadas de otros autores se atribuyen en el texto y en «Fuentes», aunque se reformulen.
- Lo que caduca se marca con *[Volátil]*. Un documento con contenido marcado como volátil tiene sección «Fuentes» (se comprueba).
- La guía no nombra productos concretos salvo como ejemplos marcados como volátiles. Lo propio de una herramienta va en `docs/ejemplos/`.
- No se enlazan repositorios privados ni repositorios relacionados de madurez inferior a 2: se citan por su nombre.

### Enlaces

- Relativos entre ficheros `.md`. Las anclas se comprueban con el algoritmo de GitHub: si cambias un título, busca quién lo enlaza.
- Las páginas de `docs/guia/` terminan con la navegación anterior · índice · siguiente.

### Estilo

- Español de España, registro claro y directo, frases cortas. Las instrucciones van en imperativo de segunda persona del singular («Copia esta ficha»).
- Usa el término técnico más extendido en la comunidad de práctica, aunque sea inglés; no lo traduzcas por sistema. En el cuerpo, no añadas equivalencias españolas entre paréntesis. Si una traducción ayuda, inclúyela entre paréntesis, como máximo, en la definición del glosario. La primera aparición del término en inglés va en cursiva.
- Avisos con `> [!NOTE]` o `> [!WARNING]`; diagramas en bloques `mermaid`.
- Ejemplos con nombres y datos ficticios. Nunca información sobre organizaciones reales concretas ni datos personales.
- Código en línea separado por « · » cuando se enumeran varios elementos: `` `a` · `b` ``.

Glosario mínimo. La columna de equivalencia orienta a quien lee; no prescribe una traducción para el cuerpo:

| Término preferido | Equivalencia orientativa | Definición |
|---|---|---|
| *handoff* | (traspaso entre pares) | Transferencia del control y del contexto entre agentes especialistas. |
| *workflow* | (flujo de trabajo) | Recorrido de pasos fijados de antemano, en contraste con un agente que decide el recorrido. «Flujo» se mantiene como término general. |
| *evals* | (evaluaciones) | Conjunto de casos y medidas para comprobar la calidad de forma repetible. |
| *prompt injection* | (inyección de instrucciones) | Instrucción adversaria dentro de contenido que procesa el modelo. |
| *prompt chaining* | (encadenamiento de prompts) | Patrón P2: secuencia fija donde la salida de un paso alimenta el siguiente. |
| *routing* | (enrutamiento) | Patrón P3: clasificación de la entrada para elegir una ruta. |
| *recall* | (exhaustividad) | Proporción de los casos positivos que el sistema detecta. |
| *brief* | (encargo) | Instrucciones y datos de partida para preparar una pieza, en especial de comunicación o marketing. |
| *pipeline* | (cadena de integración) | Secuencia automatizada de comprobaciones o tareas de desarrollo. |
| *feedback* | (retroalimentación) | Información que devuelve el entorno y permite saber si una acción o resultado ha funcionado. |
| seudonimización | pseudonimización, pseudoanonimización | Forma preferida en español. |
| *skill*, *hook* | — | Se mantienen como nombres de mecanismos sin traducción asentada. |

## Cambios y versiones

### En cada pull request

1. Haz el cambio.
2. Actualiza **Revisado** en cada documento que toques.
3. Añade una línea en la sección **«## Sin publicar»** de `CHANGELOG.md`, bajo «Añadido», «Cambiado», «Retirado» o «Corregido».
4. Si cierras un punto de la hoja de ruta, márcalo con `[x]` y cítalo en la línea del CHANGELOG.
5. Ejecuta `python tools/comprobar.py --base origin/main`.

El CI ejecuta lo mismo contra la rama base de la pull request, o contra el commit anterior si se empuja directamente a `main`. Falla si el cambio toca contenido sin añadir nada a `CHANGELOG.md` o si un documento modificado conserva su fecha de revisión.

### Publicar una versión

1. Cambia `## Sin publicar` por `## X.Y.Z · <fecha>` y añade encima una sección `## Sin publicar` nueva, con el texto «Nada por ahora.».
2. Elige el número:
   - **Mayor**: cambia el significado de un código o se renumeran páginas.
   - **Menor**: se añaden patrones, arquetipos, documentos o comprobaciones.
   - **Parche**: correcciones y aclaraciones.
3. Opcionalmente, etiqueta el commit: `git tag -a vX.Y.Z -m "X.Y.Z"`.

La comprobación verifica que las versiones están ordenadas y que ningún documento tiene una fecha de revisión posterior a la última versión, salvo que «Sin publicar» tenga entradas. Así, un cambio sin anotar se detecta aunque no pase por una pull request.

### Por qué así

En diciembre de 2026 se publicó una reorganización completa sin entrada en el CHANGELOG, y la hoja de ruta seguía diciendo «versión 0.1.x» cuando la última era la 0.2.2. Las dos causas eran anotar los cambios después de hacerlos y repetir el número de versión en varios sitios. Anotar en la misma pull request y dejar la versión en un único sitio elimina las dos.

## Comprobaciones

```bash
python tools/comprobar.py                     # contenido
python tools/comprobar.py --base origin/main  # además, CHANGELOG y fechas de lo modificado
python tools/test_comprobar.py                # pruebas del propio script
```

Solo necesitan Python 3.9 o posterior, sin dependencias. La lista completa de lo que se comprueba está al principio de `tools/comprobar.py`.
