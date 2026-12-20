# Método en siete pasos

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Ninguno | Sin validar en un caso real |

El orden importa: cada paso depende del anterior. Documenta cada respuesta en la [plantilla](08-plantilla.md). Si el proceso encaja en un [arquetipo](07-arquetipos.md), parte de él.

1. **Define el resultado y quién lo usa.** Qué se entrega, a quién, con qué frecuencia y qué significa "bien hecho". Si no puedes describir un buen resultado, el agente tampoco podrá.
2. **Mapea el proceso actual.** Cómo lo hace hoy una persona, paso a paso. Marca qué pasos son mecánicos, cuáles requieren criterio y cuáles son decisiones de riesgo.
3. **Identifica el arquetipo y elige el patrón.** Pregúntate qué produce el flujo y comprueba si encaja en un [arquetipo](07-arquetipos.md#elegir-un-arquetipo); si no, usa el [árbol de decisión](06-elegir-patron.md). Si dudas entre dos, empieza por el más simple y sube solo si las evaluaciones lo justifican.
4. **Asigna capacidades y conocimiento.** Para cada paso: qué herramientas (H) necesita, qué skills o documentos (S) y qué modelo (M1). Mínimo privilegio desde el inicio.
5. **Diseña contexto y puntos de control.** Qué información entra en cada paso (C), dónde para a validar una persona (O4) y qué reglas fijas aplican los hooks (O2). Fija el nivel de autonomía a partir del [tipo de comprobación](07-arquetipos.md#comprobación-y-autonomía) disponible y del riesgo de cada acción.
6. **Construye un conjunto de evaluación.** 20–50 casos reales, incluidos los difíciles y los que deben escalarse. Define cómo se puntúa cada uno. Con pocos casos el resultado es orientativo: con 30, un 90 % de acierto es compatible con un acierto real de entre el 74 % y el 97 %. Para los casos críticos (urgencias, los que deben escalarse) incluye al menos 20 ejemplos de cada tipo, aunque haya que sobrerrepresentarlos.
7. **Prototipa, mide e itera.** Ejecuta, revisa trazas (G3), corrige instrucciones y herramientas antes que añadir complejidad. Pasa a producción con disparador (O3) y monitorización.

## Ejemplo completo

El [triaje de solicitudes de soporte](../aplicaciones/triaje-soporte.md) recorre los siete pasos con un caso ficticio y termina con una ficha de flujo rellenada. El ejemplo deja visible qué decisiones se toman en cada paso y qué queda pendiente de medir; no es una validación de un caso real.

---

<!-- navegación -->
[← Casos de uso y su composición](04-casos-de-uso.md) · [Índice](../index.md) · [Elegir el patrón →](06-elegir-patron.md)
