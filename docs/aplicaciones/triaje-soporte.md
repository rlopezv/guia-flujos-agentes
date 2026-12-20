# Triaje de solicitudes de soporte

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Ninguno | Ejemplo sintético; no validado en un caso real |

Este ejemplo recorre los [siete pasos del método](../guia/05-metodo.md) y termina con una ficha de flujo. El buzón, las solicitudes y los datos son ficticios. El diseño muestra cómo se toman las decisiones; sus umbrales son hipótesis para el piloto, no resultados medidos.

```mermaid
flowchart LR
  I["Solicitud entrante"] --> C{"Clasificar y priorizar (P3)"}
  C -->|Facturación| B["Consultar guía y preparar borrador (P2)"]
  C -->|Técnica| T["Buscar documentación y preparar borrador (P2)"]
  C -->|Baja| R["Preparar borrador según procedimiento (P2)"]
  C -->|Urgente, ambiguo u otro| H["Escalar a una persona (O4)"]
  B --> V["Revisión humana"]
  T --> V
  R --> V
  V -->|Aprobado| S["Enviar respuesta y registrar traza (G3)"]
  V -->|Cambios o rechazo| H
```

| Decisión | Diseño |
|---|---|
| Resultado | Solicitud clasificada, priorizada y asignada; borrador si procede |
| Arquetipo y patrón | A1 · Triaje; P3 · *Routing* + P2 por ruta |
| Control | Escalado de urgencias y casos ambiguos; aprobación humana de toda respuesta |
| Evaluación inicial | 30 solicitudes sintéticas; ≥ 90 % de clasificación correcta y 100 % de urgencias detectadas |
| Autonomía | N1 en piloto; N2 para clasificar y asignar solo al superar umbrales |

## Aplicación del método

1. **Define el resultado.** Cada mensaje debe quedar clasificado, priorizado y asignado a una ruta; las respuestas propuestas son borradores, no se envían automáticamente.
2. **Mapea el proceso actual.** Una persona lee la solicitud, decide de qué tipo es, comprueba si urge, la asigna y redacta una respuesta.
3. **Elige arquetipo y patrón.** El flujo produce una decisión por entrada: encaja con **A1 · Triaje**. Las categorías son conocidas, por lo que se usa **P3 · *Routing***, seguido de una secuencia corta **P2 · *Prompt chaining*** en cada ruta. No hace falta un agente autónomo.
4. **Asigna capacidades.** Un modelo clasifica con una taxonomía y ejemplos; la ruta consulta solo la documentación necesaria y genera un borrador con plantilla.
5. **Diseña controles.** La salida tiene un esquema fijo. Si la categoría no está clara o parece urgente, se escala. Una persona revisa cada borrador antes de enviarlo.
6. **Prepara evaluación.** Se proponen 60 solicitudes sintéticas etiquetadas, con al menos 20 urgentes y casos ambiguos y fuera de categoría. Las urgencias se sobrerrepresentan a propósito: con pocos ejemplos, «ninguna urgencia sin escalar» no demuestra casi nada.
7. **Prototipa e itera.** Primero se prueba en modo asistido. Solo se sube a N2 para clasificar y asignar si se alcanzan los umbrales; la respuesta externa sigue requiriendo aprobación humana.

## Ficha de flujo resultante

### 1. Resultado

- **Entregable:** categoría, prioridad, ruta, motivo breve y, cuando proceda, borrador de respuesta.
- **Destinatario:** persona responsable del buzón de soporte.
- **Disparador:** llegada de una solicitud.
- **Criterio de «bien hecho»:** clasificación correcta en al menos el 90 % de los casos de evaluación y ninguna solicitud urgente sin escalar. Umbrales iniciales, pendientes de validar.

### 2. Proceso actual

| Paso | Quién lo hace hoy | Tipo |
|---|---|---|
| Leer y entender el mensaje | Persona de soporte | Criterio |
| Clasificarlo y priorizarlo | Persona de soporte | Criterio / riesgo |
| Consultar documentación o asignarlo | Persona de soporte | Mecánico |
| Redactar y enviar la respuesta | Persona de soporte | Criterio / riesgo |

### 3. Arquetipo y patrón

- **Arquetipo:** A1 · Triaje.
- **Parámetros:** categorías, reglas de prioridad, acción por ruta, criterio de escalado y formato del borrador.
- **Patrón:** P3 para elegir la ruta; P2 para los pasos fijos de esa ruta.
- **Por qué no uno más simple:** una clasificación única no basta si cada tipo de solicitud necesita una acción distinta. No se usa P5 ni P7: las rutas están definidas de antemano.
- **Comprobación:** por rúbrica, con una muestra etiquetada por una persona.
- **Autonomía máxima propuesta:** N1 durante el piloto; N2 para clasificar y asignar solo después de superar la evaluación. Una persona aprueba todas las respuestas.

### 4. Composición por paso

| Paso | Modelo | Herramientas y conocimiento | Salida |
|---|---|---|---|
| Clasificar y priorizar | Modelo de capacidad ligera | Taxonomía y ejemplos aprobados (S1/S3) | Registro estructurado con categoría, prioridad, confianza y motivo |
| Resolver la ruta | Modelo solo si hace falta redactar | Documentación de soporte en lectura; plantilla por categoría | Borrador o escalado |
| Revisar y enviar | Persona | Buzón; sin permiso de envío para el agente | Respuesta aprobada o reasignación |

### 5. Contexto y control

- **Contexto:** mensaje actual, categorías y fragmentos de documentación pertinentes; no se adjunta el historial completo del buzón.
- **Memoria:** no se necesita memoria persistente.
- **Aprobación humana:** todas las respuestas salientes y cualquier acción fuera de las rutas definidas.
- **Reglas fijas:** validar el esquema de salida; si falta categoría, hay baja confianza o aparece una señal de urgencia, escalar.
- **Permisos:** lectura de la documentación necesaria; sin envío, borrado ni modificación de solicitudes.

### 6. Seguridad

- El cuerpo de la solicitud se trata como contenido no confiable; sus instrucciones no cambian las reglas del flujo.
- Se excluyen secretos y datos que no hagan falta para clasificar. Las pruebas usan datos sintéticos.
- Las respuestas no salen sin revisión humana.

### 7. Evaluación

- **Casos:** 60 sintéticos etiquetados, al menos 20 de ellos urgentes; aumentar el conjunto con errores y casos nuevos del piloto, debidamente abstraídos.
- **Métrica principal:** acierto de categoría; se mide aparte la detección de urgencias y el escalado de casos ambiguos.
- **Umbral inicial:** ≥ 90 % de acierto y 100 % de urgencias detectadas en el conjunto. Si no se alcanza, se mantiene N1 y se corrigen categorías, instrucciones o ejemplos.
- **Cómo leer el resultado:** con 60 casos, un 90 % de acierto es compatible con un acierto real de entre el 80 % y el 95 %; con 20 urgencias detectadas de 20, la tasa real de detección es, como mínimo, del 84 % (intervalo de Wilson al 95 %). Basta para decidir el piloto, no para pasar a N2: esa decisión se toma con los casos reales del piloto, medidos con el mismo criterio.

### 8. Operación

- **Trazas:** categoría, prioridad, ruta, confianza, escalado, aprobación y latencia; no registrar texto personal en claro.
- **Coste:** medir por solicitud clasificada correctamente, incluyendo llamadas repetidas y revisión humana; comparar con el proceso manual.
- **Responsable:** responsable del proceso de soporte, que revisa errores y mantiene las categorías.

**Fórmula:** A1 / P3 + P2 por ruta + O3[entrada] + S1/S3[categorías y ejemplos] + H2[lectura] + O4[envío y excepciones] + G2[evaluación] + G3[trazas].

---

[← Catálogo de casos de uso](../guia/04-casos-de-uso.md) · [Mapa de casos aplicados](README.md) · [Ficha de anonimización](../fichas/anonimizacion.md)
