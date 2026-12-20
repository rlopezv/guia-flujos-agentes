# Retos técnicos, operativos y de seguridad

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Ninguno | Estable |

Los sistemas con modelos de lenguaje pueden fallar de formas distintas a un
programa convencional. El riesgo y el control adecuado dependen del caso de
uso; esta página sirve de mapa, no de lista exhaustiva ni de garantía.

| Área | Reto | Qué diseñar o comprobar |
|---|---|---|
| **Calidad y fiabilidad** | Confabulaciones o alucinaciones; variación entre ejecuciones; pérdida de información relevante en contextos largos (*Lost in the Middle*) | Fuentes verificables («no consta» como resultado válido y citas comprobadas: ver [cuando falta un dato](10-seguridad.md#cuando-al-agente-le-falta-un-dato)), formatos validados y pruebas representativas. No asumir que una ventana grande equivale a usar bien todo su contenido. Ver [evaluación](03-elementos.md), [método](05-metodo.md) y [banco de pruebas](../validacion/banco-pruebas.md). |
| **Seguridad** | Instrucciones maliciosas directas o dentro de contenido recuperado; exposición de contexto o instrucciones internas; herramientas con permisos excesivos | Separar instrucciones de datos, no tratar el prompt como mecanismo de secreto, aplicar mínimo privilegio y controlar las salidas. Ver [seguridad de los agentes](10-seguridad.md). |
| **Coste, latencia y disponibilidad** | Llamadas repetidas, contextos extensos, límites de uso o indisponibilidad de proveedores | Medir coste y latencia por tarea; fijar límites y decidir qué hacer ante errores, esperas o agotamiento de cuota. El streaming puede reducir la espera percibida, pero no necesariamente el tiempo total de ejecución. Ver [coste y latencia](03-elementos.md) y [elección de patrón](06-elegir-patron.md). |
| **Operación y gobernanza** | Cambios de modelo o configuración que alteran el comportamiento; dificultad para medir calidad; propiedad intelectual y obligaciones legales o de supervisión | Versionar componentes, repetir evaluaciones y mantener trazas adecuadas. Revisar el [plan de validación](../validacion/banco-pruebas.md) y el [marco legal y de propiedad intelectual](11-marco-legal.md). |

La evaluación no se reduce a comparar la respuesta con una cadena exacta. Según
la tarea, puede combinar casos de referencia, tests, rúbricas, revisión humana y
evaluadores automáticos; un juez basado en un modelo también puede equivocarse
y no debería ser la única medida.

Los riesgos de seguridad y los requisitos normativos necesitan tratamiento
específico: esta síntesis no sustituye a sus páginas ni es asesoramiento
jurídico.

## Fuentes

- [NIST, *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile*](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence), julio de 2024.
- [Liu et al., *Lost in the Middle: How Language Models Use Long Contexts*](https://aclanthology.org/2024.tacl-1.9/), 2024.

---

<!-- navegación -->
[← Plantilla de diseño de flujo](08-plantilla.md) · [Índice](../index.md) · [Seguridad de los agentes →](10-seguridad.md)
