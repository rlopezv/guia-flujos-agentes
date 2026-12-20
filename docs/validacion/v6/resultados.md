# V6 · Cobertura de los arquetipos: resultados provisionales

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | cuando clasifique una segunda persona | Ninguno: resultado sobre la muestra fijada en `muestra.csv` | Provisional: clasificaron una persona y una sesión de modelo sin contexto |

Resultado de aplicar el [protocolo de V6](protocolo.md) a los 100 casos de la muestra. **Los arquetipos cubren el 83 % de los casos, pero el acuerdo inicial se queda en el 71 %.** La cobertura cumple el criterio; el acuerdo no. Los desacuerdos se concentran en cuatro fronteras entre arquetipos, en cómo se elige el principal de una composición y en una cuestión de alcance, que se recogen en RC-45 de la [revisión de calidad](../revision-calidad-2026-12.md).

## Resumen

| Medida | Resultado | Criterio | Evaluación |
|---|---|---|---|
| Casos asignados tras conciliar | 83 de 100 (83 %) | ≥ 80 % | Cumple |
| Acuerdo inicial en el arquetipo principal | 71 de 100 (71 %) | ≥ 80 % | No cumple |
| Kappa de Cohen sobre el arquetipo principal | 0,67 | — | Acuerdo sustancial |
| Acuerdo en la clasificación completa, con composición | 62 de 100 | — | |
| Asignados sobre los casos clasificables | 83 de 89 (93,3 %) | — | Sin los 11 `INSUFICIENTE` |

Antes de conciliar, la persona asignó 83 casos y la sesión 81: cada una por separado ya supera el 80 %.

## Desviación del protocolo

El protocolo pide dos personas. No había una segunda disponible, así que la segunda clasificación la hizo **una sesión nueva de modelo, sin acceso al historial de esta conversación**. Solo recibió la hoja de casos y el documento de arquetipos; no accedió a la clasificación de la persona ni a otros ficheros del repositorio. No se registró un hash con fecha que permita acreditar el cierre previo de ambas hojas. La conciliación la hizo la persona, con las notas de la sesión como argumento de la otra parte: de los 38 desacuerdos, 22 se resolvieron con el valor de la persona, 15 con el de la sesión y uno con un valor nuevo.

Consecuencias:

- **El resultado es provisional.** V6 queda abierta hasta que clasifique una segunda persona.
- **La persona es autora de la guía.** El acuerdo mide también cuánto se parece su lectura a la de alguien que solo tiene el texto. Que la sesión no conociera la historia del diseño hace los desacuerdos más útiles, no menos.

## Cobertura

Arquetipo principal tras conciliar: A2 23 · A11 15 · A10 12 · A5 10 · A1 5 · A3 4 · A6 4 · A8 4 · A9 4 · A4 2. Hay 16 composiciones. A7 no aparece: es un compuesto de dominio, poco frecuente en un catálogo de casos de uso.

Los seis casos `NO ENCAJA` no forman un arquetipo candidato:

| Tipo | Casos | Lectura |
|---|---|---|
| Investigación científica: diseño de proteínas, simulación biológica | 2 | Fuera del alcance de una guía de flujos de trabajo |
| Generación de música | 1 | Producto creativo; está cerca de A2 |
| Personalización de contenido para cada usuario | 1 | Sistema de recomendación; ver la cuestión de alcance |
| Acceso unificado a modelos | 1 | Infraestructura, próxima al componente pasarela de control |
| Entrenamiento de modelos propios | 1 | Desarrollo de modelos, no un flujo de trabajo |

Hay además 11 casos `INSUFICIENTE`: descripciones de infraestructura o de beneficios que no dicen qué hace el sistema.

## Acuerdo

Por tipo de agente de Google:

| Tipo | Acuerdo inicial |
|---|---|
| Cliente | 14 de 15 |
| Empleado | 24 de 32 |
| Seguridad | 5 de 7 |
| Código | 6 de 8 |
| Datos | 12 de 20 |
| Creativo | 10 de 18 |

Los 29 desacuerdos en el arquetipo principal se agrupan así:

| Frontera | Casos | Pregunta que la guía no resuelve |
|---|---|---|
| A5 frente a A10 | 3 | Si el caso prepara datos y también los analiza, ¿cuál es el resultado principal? |
| Orden de la composición | 3 | Mismos arquetipos, distinto principal |
| A2 frente a A3 | 2 | Resumir documentos: ¿se produce un documento o se responde a una pregunta? |
| A3 frente a A11 | 2 | Búsqueda en sistemas internos: ¿investigación o asistente? |
| A2 frente a A11 | 2 | Asistentes de redacción interactivos |
| Recomendación y predicción | 4 | Recomendaciones, previsiones y perfiles sintéticos: ¿A1 o A10, o fuera de alcance? |
| Descripción suficiente o no | 4 | `INSUFICIENTE` frente a `NO ENCAJA` o a un arquetipo, en casos de infraestructura o muy vagos |
| Otras, de un caso o dos | 9 | Entre ellas, A5 o A2 como principal cuando se preparan datos para producir contenido, A4 frente a A5 y A1 frente a A8 |

La cuestión de fondo es la recomendación y la predicción con aprendizaje automático clásico, sin agente. La guía no dice si entra en su alcance, y cada clasificación lo resolvió de una manera.

## Contraste con la página 13

La [correspondencia con el catálogo de Google](../../guia/13-otros-catalogos.md#arquetipos) acierta en 63 de los 83 casos asignados. La mayor diferencia está en los agentes de empleado (17 de 26): la página los relaciona con A2, A3 y A11, pero en la muestra también aparecen A1, A5, A6, A8 y A10.

## Conclusiones

1. **Los arquetipos cubren los casos publicados.** Con 83 de 100, y 83 de 89 si se descartan las descripciones sin contenido, no hace falta un arquetipo nuevo.
2. **El vocabulario no es todavía inequívoco.** Un 71 % de acuerdo indica que la guía debe explicar mejor las fronteras A5/A10, A2/A3, A3/A11 y A2/A11, y cómo se elige el principal de una composición.
3. **Hay que decidir el alcance** de la recomendación y la predicción sin agente, y de la investigación científica.
4. **La página 13** debe ampliar la correspondencia de los agentes de empleado.

## Ficheros

| Fichero | Contenido |
|---|---|
| `clasificacion-persona.csv` | Clasificación de la persona, por identificador |
| `clasificacion-sesion.csv` | Clasificación de la sesión sin contexto, por identificador |
| `conciliacion.csv` | Clasificación conciliada |

Las notas de cada clasificación se quedan fuera del repositorio porque parafrasean los textos del catálogo. Para reproducir las cifras:

```bash
python3 concordancia.py clasificacion-persona.csv clasificacion-sesion.csv
python3 concordancia.py --final conciliacion.csv
```
