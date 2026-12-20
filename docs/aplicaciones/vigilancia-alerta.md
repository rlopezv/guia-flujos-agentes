# A8 · Vigilancia y alerta

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 21 de diciembre de 2026 | marzo de 2027 | Las notificaciones que ofrece Argo CD, marcadas con *[Volátil]*; el log y el escenario son sintéticos | Ejemplo ilustrativo; no validado en un caso real |

Este documento desarrolla [A8 · Vigilancia y alerta](../guia/07-arquetipos.md#a8--vigilancia-y-alerta) con los logs de despliegue de una plataforma ficticia. El flujo lee cada día lo que nadie revisa, descarta el ruido conocido y alerta solo de lo nuevo o de lo que empeora. También muestra dónde termina la vigilancia y empieza el [triaje](../guia/07-arquetipos.md#a1--triaje).

## Cuándo encaja

- **Encaja bien:** fuentes que cambian de forma continua y que nadie revisa a diario; casi todo lo que contienen es irrelevante; perderse un cambio importante sale caro.
- **Encaja peor:** el sistema ya informa del estado que interesa (basta una regla o su propia notificación), nadie va a atender las alertas, o hay que dar salida a cada elemento (A1).

## Caso aplicado: problemas que crecen en los logs de Argo CD

Una plataforma ficticia despliega cinco aplicaciones (`pagos`, `catalogo`, `facturas`, `usuarios`, `informes`) con Argo CD. El controlador de aplicaciones escribe entre 150 y 180 líneas al día, de las que entre 30 y 60 son de nivel `warning` o `error`. Nadie las lee.

### Qué se vigila y qué no

| Situación | Quién la detecta | Arquetipo |
|---|---|---|
| Una sincronización falla o una aplicación se degrada | Argo CD, que ya lo notifica (por ejemplo, con los disparadores `on-sync-failed` y `on-health-degraded`) *[Volátil]* | A1: cada fallo se clasifica, se prioriza y se asigna |
| Problemas que no rompen el despliegue: avisos nuevos, reintentos que crecen, APIs obsoletas | Nadie, salvo que alguien lea el log | **A8**: este caso |

Detectar que un despliegue ha fallado no necesita un modelo: el estado de Argo CD ya lo dice. Por eso la vigilancia no vuelve a alertar de esos fallos y los deja al triaje.

### Datos

El log sintético cubre siete días, del 16 al 22 de noviembre de 2026, con 1.122 líneas en un formato que imita el del controlador. Los mensajes, las aplicaciones y las direcciones son inventados.

```text
time="2026-11-16T00:00:00Z" level=info msg="Reconciliation completed" application=argocd/pagos revision=286157bc9c
time="2026-11-16T00:09:39Z" level=warning msg="Cluster cache not ready, skipping reconciliation" application=argocd/pagos revision=286157bc9c
time="2026-11-16T00:19:18Z" level=warning msg="Failed to get repository revision: context deadline exceeded" application=argocd/informes revision=d929789a5a
```

Las líneas de nivel `warning` o `error` se reparten así:

| Familia de mensajes | 16 | 17 | 18 | 19 | 20 | 21 | 22 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Caché del clúster no lista | 20 | 18 | 21 | 19 | 22 | 20 | 19 |
| *Timeouts* del repo-server (dos textos distintos) | 7 | 7 | 8 | 8 | 7 | 7 | 8 |
| Reintentos de sincronización en `catalogo` | 2 | 2 | 3 | 5 | 9 | 15 | 26 |
| API obsoleta `policy/v1beta1` en `pagos` | — | — | — | 6 | 6 | 6 | 6 |
| Conexión rechazada en `usuarios` | — | 2 | — | — | — | — | — |
| Sincronización fallida de `facturas` | — | — | — | — | — | 3 | — |

### Memoria al empezar la semana

El flujo recuerda lo que ya ha visto (C3). Esa memoria es lo que le permite distinguir lo nuevo de lo conocido:

| Familia | Estado | Regla |
|---|---|---|
| Caché del clúster no lista | Aceptada: ruido conocido | Alerta solo si supera 40 al día |
| *Timeouts* del repo-server | Aceptada; sus dos textos se confirmaron como el mismo problema | Alerta solo si supera 15 al día |
| Reintentos de sincronización | Vigilada, en torno a 2 al día | Alerta si se duplica |

### Reglas de decisión

```mermaid
flowchart TD
  L["Leer el log cada día"] --> N["Normalizar y agrupar mensajes"]
  N --> F{"¿Es un fallo de despliegue?"}
  F -->|Sí| T["Derivar a triaje A1"]
  F -->|No| M{"¿Es conocido o nuevo?"}
  M -->|Conocido| U{"¿Supera umbral o empeora?"}
  U -->|No| G["Registrar; no alertar"]
  U -->|Sí| A["Enviar alerta"]
  M -->|Nuevo| S{"¿Es relevante según las reglas?"}
  S -->|No| G
  S -->|Sí| A
  A --> C["Persona confirma agrupación o nuevo ruido"]
  C --> E["Actualizar memoria para la próxima ejecución"]
  G --> E
```

- **Nuevo:** alerta si aparece con 5 o más líneas en un día o reaparece otro día; si no, se registra sin alertar.
- **Aceptado:** alerta solo si supera su umbral.
- **Vigilado:** alerta si duplica la mediana de los tres días anteriores con al menos 5 líneas. Después de una alerta, solo vuelve a alertar si se duplica respecto a la última.
- **Fallo de despliegue:** no genera alerta; va a triaje, porque Argo CD ya lo notifica.

### Una semana de ejecuciones diarias

| Día | Líneas | `warning` o `error` | Decisión |
|---|---:|---:|---|
| 16 | 149 | 29 | — |
| 17 | 149 | 29 | Conexión rechazada en `usuarios` (2): aislada, se registra sin alerta |
| 18 | 152 | 32 | — |
| 19 | 158 | 38 | **Alerta, nueva:** API obsoleta en `pagos` (6). **Alerta, crece:** reintentos en `catalogo` (5; mediana previa 2) |
| 20 | 164 | 44 | — |
| 21 | 171 | 51 | **Alerta, empeora:** reintentos en `catalogo` (15; última alerta con 5). Sincronización fallida de `facturas` (3): a triaje |
| 22 | 179 | 59 | — |

En total: 1.122 líneas leídas, 282 de nivel `warning` o `error`, **3 alertas**, 1 error aislado registrado y 1 fallo derivado a triaje. Los reintentos llegan a 26 el último día sin una cuarta alerta, porque no duplican la última.

### Las alertas que recibe el equipo

> **19 nov · Nueva · `pagos`.** Desde hoy, cada reconciliación avisa de que un `PodDisruptionBudget` usa `policy/v1beta1`, una versión que Kubernetes dejó de servir en la 1.25. El despliegue funciona en el clúster actual, pero fallará cuando se actualice. Comprobar si hubo un cambio reciente en el chart de `pagos` y actualizar la plantilla a `policy/v1`.

> **19 nov · Crece · `catalogo`.** Los reintentos de sincronización han pasado de unos 2 al día a 5. Ningún despliegue ha fallado todavía.

> **21 nov · Empeora · `catalogo`.** Los reintentos siguen creciendo: 15 hoy, frente a 5 en la alerta anterior. Si la tendencia sigue, las sincronizaciones empezarán a fallar.

Las tres llegan antes de que nada se rompa. Con el triaje solo, nadie se habría enterado hasta el primer despliegue fallido.

### Dónde aporta el modelo

| Tarea | Con reglas | Con modelo |
|---|---|---|
| Detectar un despliegue fallido | Sí: el estado de Argo CD | No hace falta |
| Contar, normalizar números y comparar con umbrales | Sí | No hace falta |
| Agrupar mensajes con textos distintos que son el mismo problema (los dos *timeouts*) | No | Propone la agrupación; una persona la confirma y pasa a la memoria |
| Decidir si un mensaje nuevo importa cuando las reglas no bastan | No | Aplica el criterio de relevancia (S1) |
| Explicar qué significa un mensaje nuevo y qué hacer | No | Redacta la alerta con contexto |

El script del caso aplica solo las reglas. Lo que haría el modelo aparece como contenido de la memoria: las agrupaciones ya confirmadas.

### Por qué este caso necesita A8 y no A1

- **No llega nada.** El log no envía las APIs obsoletas ni los reintentos: hay que ir a buscarlos.
- **Casi todo se descarta.** De 282 líneas relevantes salen 3 alertas.
- **Necesita memoria.** Sin recordar lo ya visto, alertaría cada día de la caché y de los *timeouts*. Sin recordar la última alerta, habría alertado cuatro días seguidos por los reintentos.
- **Los riesgos son otros.** En A1, el error grave es clasificar mal. Aquí es callar ante un cambio importante o hacer tanto ruido que nadie lea las alertas.

### Diseño del flujo

- **Fórmula:** P2 + O3[calendario diario] + H2[lectura de logs] + S1[criterio de relevancia] + C3[familias, estados y última alerta] + O4[notificar] + G2[alertas etiquetadas].
- **Herramientas:** solo lectura de los logs. Sin permisos en el clúster ni en Argo CD.
- **Lo que no hace:** no reintenta ni revierte (A6, con aprobación), no corrige el chart (A9) y no diagnostica la causa de los reintentos (A3 o A10, si se pide).
- **Seguridad:** los mensajes de los logs pueden contener texto que controla un tercero (nombres de recursos, errores de servicios externos). Se tratan como contenido no confiable; el flujo no tiene herramientas con las que actuar.
- **Evaluación:** logs históricos con problemas sembrados de cada tipo (nuevo, creciente, aislado, fallo de despliegue) para medir el *recall*. Revisión semanal de las alertas, marcadas como útiles o no, para medir la precisión.
- **Autonomía:** N3 para alertar. La memoria solo cambia con confirmación humana cuando se agrupan familias o se acepta un ruido nuevo.
- **Métrica:** problemas sembrados detectados · alertas útiles sobre el total · días de antelación respecto al primer fallo.

## Datos y código del caso

En la carpeta [`caso-a8/`](caso-a8/):

- `controlador.log`: el log sintético de siete días.
- `generar_log.py`: genera el log de forma determinista.
- `vigilar.py`: simula las siete ejecuciones diarias y reproduce todas las cifras de este documento.

```bash
cd docs/aplicaciones/caso-a8
python3 vigilar.py
```

Solo necesitan Python 3, sin dependencias.

## Fuentes

- Argo CD, [*Triggers and Templates Catalog*](https://argo-cd.readthedocs.io/en/stable/operator-manual/notifications/catalog/), consultado en diciembre de 2026.
- Kubernetes, [*Deprecated API Migration Guide*](https://kubernetes.io/docs/reference/using-api/deprecation-guide/#v1-25), versión 1.25.

---

[← Índice de aplicaciones](README.md) · [Guía principal](../guia/01-vision-general.md) · [Análisis exploratorio de datos (A10) →](analisis-exploratorio-datos.md)
