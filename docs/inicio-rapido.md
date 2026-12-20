# Inicio rápido: de un proceso a una ficha de flujo

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Ninguno | Sin validar en un caso real |

Para quien tiene un proceso concreto y quiere saber si conviene un agente y cómo diseñarlo, sin leer antes toda la guía. Siete preguntas, en orden. Cada una dice qué decidir y dónde ampliar solo si hay dudas. Al final tendrás una [ficha de flujo](plantillas/ficha-flujo.md) con lo esencial.

## 1. ¿Qué resultado necesitas y cómo sabrás que es correcto?

Describe el entregable, quién lo usa y qué lo hace correcto. Después decide cómo se comprueba:

- **Ejecutable:** un programa lo dice (tests, validadores, totales que cuadran).
- **Por rúbrica:** criterios explícitos que aplica un evaluador.
- **Humana:** solo una persona experta puede juzgarlo.

Esa respuesta fija el **techo de autonomía**: con comprobación humana, el agente propone y una persona decide. Si no sabes distinguir un resultado bueno de uno malo, todavía no hay nada que delegar. Ampliar: [comprobación y autonomía](guia/07-arquetipos.md#comprobación-y-autonomía) y [verificación](guia/16-verificacion.md).

## 2. ¿Hace falta un agente?

Si una regla, una consulta o un script resuelven la tarea, no hace falta modelo. Si el procedimiento es siempre el mismo, basta un flujo fijo. Un agente solo compensa cuando los pasos dependen de lo que va encontrando. Ampliar: [costes](guia/14-costes.md#elegir-entre-una-skill-un-flujo-fijo-y-un-agente).

## 3. ¿Qué produce el flujo?

Busca el resultado en la columna «Qué produce» de la [tabla de arquetipos](index.md#códigos). Si dudas entre dos, aplica los [criterios de desempate](guia/07-arquetipos.md#desempatar-arquetipos-cercanos); si encajan varios, es una [composición](guia/07-arquetipos.md#composición-de-arquetipos), con el resultado principal primero. Si no encaja ninguno, diseña desde el [árbol de patrones](guia/06-elegir-patron.md). Anota por qué has elegido ese arquetipo.

## 4. ¿Cuál es el patrón más simple que funciona?

Empieza por una llamada con buen contexto (P1) o una secuencia fija (P2). Sube a un patrón más complejo solo si las pruebas del paso 6 lo justifican. Ampliar: [elegir el patrón](guia/06-elegir-patron.md).

## 5. ¿Qué puede salir mal?

Responde a cuatro preguntas. Cada «sí» tiene una respuesta en la guía:

| Pregunta | Si la respuesta es sí |
|---|---|
| ¿Lee contenido que no controlas (correos, web, documentos de terceros) y además tiene datos internos y una vía de salida? | Rompe esa combinación: [seguridad](guia/10-seguridad.md#controles) |
| ¿Trata datos de personas, decide sobre ellas o conversa con ellas? | [Marco legal](guia/11-marco-legal.md#flujos-que-tratan-datos-de-personas-o-deciden-sobre-ellas); si decide sobre personas, autonomía N1 |
| ¿Envía datos a un modelo que no gobierna tu organización? | [Ficha de anonimización](fichas/anonimizacion.md) |
| ¿Hay alguna acción irreversible o de alto impacto? | Aprobación humana en ese paso, aunque todo lo demás sea automático |

Da al agente solo las herramientas y los datos que necesita, con límite de pasos y de presupuesto.

## 6. ¿Cómo lo vas a probar?

Reúne entre 20 y 50 casos reales, incluidos los difíciles, los que deben escalarse y alguno cuya respuesta correcta sea «no consta». Repite cada caso varias veces: lo que solo sale bien a veces no es fiable. Si el juez es un modelo, comprueba antes con casos revisados por personas que coincide con ellas. Ampliar: [método](guia/05-metodo.md) y [verificación](guia/16-verificacion.md).

## 7. Rellena la ficha

Con las respuestas anteriores puedes completar las secciones 1, 3, 6 y 7 de la [ficha de flujo](plantillas/ficha-flujo.md). Las demás se completan al prototipar. El [ejemplo de triaje](aplicaciones/triaje-soporte.md) muestra una ficha terminada.

## Lo que puedes dejar para después

Las fichas completas de los 31 elementos, los arquetipos que no son el tuyo, la correspondencia con otros catálogos, la arquitectura de un agente implementado y los perfiles de organización. Son material de consulta: vuelve a ellos cuando el diseño lo pida.

---

[Portada](index.md) · [Mapa por capas, la guía completa →](guia/01-vision-general.md)
