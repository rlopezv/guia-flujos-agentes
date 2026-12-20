# Verificar el trabajo de los agentes

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Ninguno | Sin validar en un caso real |

El tipo de comprobación disponible fija la autonomía máxima de un flujo ([comprobación y autonomía](07-arquetipos.md#comprobación-y-autonomía)). Esta página explica cómo construir esa comprobación: quién verifica, con qué rúbrica, cómo se sabe que el verificador acierta, cuánto varía el resultado entre ejecuciones y cuándo compensa escribir una especificación antes de construir.

## Quién verifica

**Quien hace el trabajo no lo aprueba.** Un agente que revisa su propio resultado en el mismo contexto comparte las suposiciones que lo produjeron y tiende a darlo por bueno. El verificador trabaja aparte:

- **Otro contexto.** Recibe el resultado, la evidencia y los criterios, no el historial ni la explicación del ejecutor. Así juzga lo que hay, no el relato de cómo se hizo.
- **Otro modelo, si se puede.** Un modelo de otra familia comparte menos sesgos con el ejecutor.
- **Sin permisos de escritura** sobre lo que verifica.

Cada criterio se encarga al verificador más barato que pueda aplicarlo bien:

| Verificador | Para qué | Límites |
|---|---|---|
| **Script** | Lo que se puede expresar como regla: formato, cifras que cuadran, citas que existen, tests | Solo ve lo que se ha programado |
| **Modelo como juez** | Lo que exige criterio sobre contenido: completitud, adecuación a una norma, tono | Tiene sesgos, puede desviarse con el tiempo y hay que calibrarlo |
| **Persona** | Lo que exige responsabilidad o conocimiento experto, y toda acción irreversible | Lenta y cara; también falla por cansancio o rutina |

## Rúbricas que un juez puede aplicar

- **Un criterio binario cada vez:** cumple o no cumple. Las escalas de 1 a 10 dan puntuaciones inestables entre ejecuciones y difíciles de calibrar.
- **Criterios observables en el resultado.** «Cita la norma aplicable» se puede comprobar; «es de calidad» no.
- **Razonamiento antes del veredicto y evidencia citada.** El juez explica por qué y copia el fragmento que lo justifica. La salida tiene un formato fijo que un script valida.
- **Criterios críticos por separado.** Cuando un fallo es caro, ese criterio se evalúa en una llamada propia; los demás pueden ir juntos.

La [plantilla de rúbrica de verificación](../plantillas/rubrica-verificacion.md) recoge esta estructura. Es opcional.

## Sesgos conocidos del modelo como juez

| Sesgo | Qué pasa | Cómo se compensa |
|---|---|---|
| Posición | Al comparar dos resultados, tiende a preferir el primero | Evaluar en los dos órdenes y exigir el mismo veredicto |
| Longitud | Tiende a preferir respuestas largas | Criterios que no premien la extensión |
| Autopreferencia | Tiende a preferir textos de su propia familia de modelos | Un juez de otra familia cuando sea posible |
| Arrastre del relato | Se deja convencer por la explicación del ejecutor | El juez recibe el resultado y la evidencia, no la explicación |

## Calibrar al juez

Un juez es un componente más y tiene sus propias *evals*:

1. **Antes de fiarse de él**, una persona revisa una muestra de 30 a 50 casos con la misma rúbrica. Se mide el acuerdo por criterio. Orientativamente, se busca un 80 % de acuerdo o más y ningún «cumple» falso en los criterios críticos.
2. **Los errores no pesan igual.** Un juez que aprueba lo malo es peor que uno demasiado exigente: el primero deja pasar errores sin que nadie los vea.
3. **Se recalibra** al cambiar el modelo, la rúbrica o el tipo de entrada.
4. **En producción**, una persona revisa por muestreo una parte de lo que el juez aprueba, y las discrepancias se registran (G3).

## Qué puede sustituir un juez y qué no

- **Sí puede** filtrar y priorizar la revisión humana en N1 y N2: la persona revisa lo que el juez marca y una muestra de lo que aprueba. También puede detectar regresiones en las *evals* cuando no hay una comprobación ejecutable.
- **No sustituye** una comprobación ejecutable disponible: el script es más barato y más fiable. Tampoco sustituye la aprobación humana de lo irreversible ni de lo que decide sobre personas.
- **No sube el techo de autonomía.** Un juez calibrado sigue siendo una comprobación por rúbrica: el máximo recomendado no cambia.

## Medir la variación entre ejecuciones

El mismo caso no da siempre el mismo resultado. Por eso cada caso de las *evals* se ejecuta varias veces, al menos tres:

- **Pasa alguna vez** indica que el flujo es capaz de resolverlo.
- **Pasa todas las veces** indica que es fiable, y es lo que importa para automatizar.

Las dos medidas se separan deprisa. Un flujo que acierta el 90 % de las veces, con errores independientes, pasa tres repeticiones seguidas solo el 73 % de las veces. Un caso que unas veces pasa y otras no es una señal: la instrucción es ambigua, falta contexto o hay un paso que debería ser un script ([dónde vive la lógica](15-arquitectura.md#dónde-vive-la-lógica-modelo-script-o-hook)). Repetir multiplica el coste: se repite el conjunto crítico, y siempre antes de subir la autonomía.

## Especificar antes de construir: cuándo compensa

La guía no exige una especificación escrita. Lo que exige es el paso 1 del [método](05-metodo.md): saber qué es un resultado correcto antes de construir, con el formato que convenga. Una especificación escrita es una forma de hacerlo que compensa en unos casos y no en otros:

| Compensa | No compensa |
|---|---|
| Otra persona revisará el resultado y necesita los mismos criterios | Prototipos y exploración de una idea |
| Los criterios se van a convertir en *evals* o en tests | Tareas pequeñas en las que revisar el resultado cuesta menos que especificarlo |
| El trabajo se encarga a terceros o a una ejecución larga sin supervisión | Cuando la especificación empieza a parecer pseudocódigo |
| Varias personas o agentes deben compartir la misma definición de terminado | |

Si se escribe, cada criterio de aceptación se convierte en un caso de las *evals* o en un criterio de la rúbrica: así la especificación pasa a ser verificación. Los formatos son libres. La forma «Cuando…, el sistema…» de la [plantilla de especificación](../plantillas/especificacion.md) procede de EARS, y el formato «Dado…, cuando…, entonces…» de Gherkin encaja cuando los criterios se automatizan como tests. Las herramientas de desarrollo guiado por especificaciones y la evidencia sobre ellas están en el [desarrollo agéntico](../aplicaciones/desarrollo-agentico.md#enfoques-del-mercado-y-cómo-encajan).

## Fuentes

- Anthropic, [*Building effective agents*](https://www.anthropic.com/engineering/building-effective-agents), diciembre de 2024: patrón evaluador–optimizador.
- L. Zheng *et al.*, [*Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*](https://arxiv.org/abs/2306.05685), 2023: sesgos de posición, longitud y autopreferencia del modelo como juez.
- S. Yao *et al.*, [*τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains*](https://arxiv.org/abs/2406.12045), 2024: la medida *pass^k*, que exige acertar en todas las repeticiones.
- A. Mavin *et al.*, [*Easy Approach to Requirements Syntax (EARS)*](https://doi.org/10.1109/RE.2009.9), IEEE International Requirements Engineering Conference, 2009.
- Cucumber, [*Gherkin reference*](https://cucumber.io/docs/gherkin/reference/).

---

<!-- navegación -->
[← Arquitectura de un agente implementado](15-arquitectura.md) · [Índice](../index.md)
