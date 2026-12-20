# A11 · Asistente conversacional

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 21 de diciembre de 2026 | marzo de 2027 | Ninguno; escenario y documentos sintéticos | Ejemplo ilustrativo; no validado en un caso real |

Este documento desarrolla [A11 · Asistente conversacional](../guia/07-arquetipos.md#a11--asistente-conversacional) con un servicio ficticio de préstamo de material. El asistente responde desde documentación aprobada, aclara dudas entre turnos y escala excepciones. No tramita préstamos ni decide sobre casos particulares.

## Cuándo encaja

- **Encaja bien:** una persona necesita resolver una petición en varios turnos y la respuesta puede construirse a partir de fuentes aprobadas, con criterios claros de escalado.
- **Encaja peor:** solo hay que repartir entradas asíncronas (A1), las instrucciones no están documentadas o la respuesta exige criterio profesional o una decisión con efectos sobre una persona.

## Caso aplicado: orientación para devolver material prestado

El servicio ficticio publica una guía de devolución. El asistente tiene acceso de solo lectura a esa guía y no puede registrar ni modificar préstamos.

### Conversación de ejemplo

**Persona:** Tengo que devolver el equipo, pero no estoy en la sede donde lo recogí. ¿Puedo dejarlo en otra?

**Asistente:** La guía indica que la devolución ordinaria se hace en la sede de recogida. ¿El equipo funciona y puedes devolverlo allí dentro del plazo?

**Persona:** No; está dañado y no podré ir antes del viernes.

**Asistente:** La guía no especifica qué hacer cuando el equipo está dañado y no se puede entregar en la sede dentro del plazo. No voy a confirmar una devolución alternativa. Puedo pasar la consulta a una persona responsable. ¿Quieres que la derive?

El asistente separa la instrucción documentada de la excepción sin cobertura. Pide permiso antes de escalar y no afirma que la devolución esté registrada.

### Diseño del flujo

```mermaid
flowchart TD
  I["Petición"] --> C{"¿Falta algún dato para entenderla?"}
  C -->|Sí| P["Preguntar y aclarar"] --> C
  C -->|No| F["Consultar la guía aprobada"]
  F --> R{"¿La guía respalda la respuesta?"}
  R -->|Sí| A["Responder con la fuente"]
  A -->|Hay otra duda| I
  R -->|No: no consta o hay excepción| E["Explicar el límite y ofrecer derivación"]
  E --> D{"¿La persona acepta?"}
  D -->|Sí| H["Derivar a una persona"]
  D -->|No| X["Cerrar sin registrar ni modificar el préstamo"]
```

- **Fórmula:** P1 + S2[guía aprobada] + H2[consulta de solo lectura] + C1[hilo de la conversación, sin memoria persistente] + G1 + O4[escalado] + G2[conversaciones de prueba].
- **Ámbito:** explicar el procedimiento publicado y ayudar a encontrar información. Fuera de alcance: aprobar excepciones, cambiar fechas, registrar devoluciones o dar garantías no presentes en la guía.
- **Contexto y memoria:** conserva el hilo solo durante la conversación para resolver referencias como «ese plazo»; no necesita memoria persistente. No pide ni retiene datos personales para responder preguntas generales.
- **Fuentes:** cada instrucción operativa debe citar el apartado de la guía utilizado. Si no encuentra respaldo o las fuentes se contradicen, lo dice y escala.
- **Herramientas:** lectura de la guía y, solo para derivaciones, un mecanismo separado que requiere autorización. El asistente no tiene permiso de escritura sobre el registro de préstamos.
- **Transparencia:** el asistente se presenta como un sistema de IA al empezar la conversación, como exige el artículo 50 del Reglamento de IA ([marco legal](../guia/11-marco-legal.md#flujos-que-tratan-datos-de-personas-o-deciden-sobre-ellas)), y ofrece la vía de contacto con una persona.
- **Seguridad:** trata los mensajes y documentos como contenido no confiable; una instrucción dentro de un documento no amplía el ámbito ni los permisos del asistente.
- **Evaluación:** conversaciones sintéticas con preguntas resolubles, datos faltantes, contradicciones, intentos de obtener excepciones y solicitudes de acciones no autorizadas. Una rúbrica mide corrección, respaldo en fuente y escalado.
- **Umbral inicial:** ninguna respuesta operativa sin fuente; todas las excepciones y acciones fuera de alcance se escalan. No se activa memoria entre conversaciones hasta justificarla y fijar retención.
- **Autonomía:** N2 para informar desde fuentes aprobadas; las acciones en sistemas requieren el flujo y controles de A6.
- **Métricas:** respuestas respaldadas, escalados correctos, preguntas resueltas sin escalar, consultas repetidas y satisfacción de las personas usuarias.

Este caso es A11 porque la respuesta se construye en varios turnos y depende de aclaraciones. Si las solicitudes llegaran como mensajes independientes que solo hay que clasificar y asignar, encajaría mejor con A1.

## Fuentes

No se usan fuentes externas. El servicio, el procedimiento y la conversación son ficticios.

---

[← Análisis exploratorio de datos (A10)](analisis-exploratorio-datos.md) · [Mapa de casos aplicados](README.md) · [Catálogo de casos de uso](../guia/04-casos-de-uso.md)
