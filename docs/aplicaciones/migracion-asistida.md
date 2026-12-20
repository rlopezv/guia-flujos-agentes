# A7 · Migración asistida

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Ninguno | Sin validar en un caso real |

Un modelo para llevar **muchas unidades** (repositorios, servicios, esquemas, documentos) de un **origen** a un **destino conocido** aplicando transformaciones que se repiten. Es independiente de la tecnología: lo que se describe aquí es el modelo, no una implementación concreta.

Combina cuatro arquetipos con una memoria persistente: `A5` extraer el contrato del destino, `A4` revisar cada unidad contra un catálogo, `A2` generar su plan y `A6` aplicar los cambios. Cuando las unidades son repositorios de código, cada cambio se aplica con `A9` (Desarrollo agéntico): A7 es A9 repetido sobre muchas unidades, con catálogo, estado y campaña encima.

```mermaid
flowchart LR
  D["Destino(configuración, schema, norma)"] -->|A5 extraer| K["Contrato + catálogode patrones"]
  O["Unidad en origen"] -->|detectar señales| R{"A4 revisarcontra catálogo"}
  K --> R
  R -->|A2| P["Plan y estadode la unidad"]
  P -->|A6 aplicar| C["Cambios verificados"]
  R -->|brechas que la unidadno puede resolver| B["Backlog de plataforma"]
  C -->|revisiones de las PRs| K
```

## Componentes invariantes

| Componente | Qué es | Por qué importa |
|---|---|---|
| **Contrato del destino** | Lo que el destino exige y ofrece, extraído de una fuente verificable | Convierte la revisión en algo objetivo, no en opiniones |
| **Comportamiento del origen** | Lo que la unidad hace hoy | Es lo que no se debe perder al migrar |
| **Catálogo de patrones** | Entradas con señal, riesgo, mecanismo en destino, cambio y severidad | Es el activo que crece: cada patrón nuevo mejora la migración de todas las unidades |
| **Detección e interpretación** | Scripts para lo verificable; modelo para criterio, prioridad y explicación | Fiabilidad, menor coste y robustez con modelos modestos |
| **Estado por unidad** | Fichero versionado dentro de la unidad con lo hecho y lo pendiente | Memoria compartida entre personas, sesiones y herramientas |
| **Unidad frente a plataforma** | Separar lo que resuelve la unidad de lo que hay que construir una vez | Evita apaños repetidos; el agregado prioriza el trabajo de plataforma |
| **Distribución central** | Una fuente única del asistente y una referencia ligera en cada unidad | Las mejoras llegan a todos sin tocar cada unidad |
| **Tres modos de despliegue** | Asistente, verificación y campaña | Se adopta por pasos, justificando cada uno con datos |
| **Evidencia y evaluación** | Métricas reales y unidades ya migradas como referencia | Priorizar por impacto y medir la calidad del asistente |

> [!NOTE]
> **La pregunta que más condiciona el diseño.** ¿cómo se comprueba que origen y destino son equivalentes? Cuanto más mecánica es esa comprobación, más trabajo pasa a los scripts, más fiable es el resultado y antes se puede automatizar y bloquear.

## Cuándo encaja

- **Encaja bien.** Muchas unidades con la misma transformación · destino definido y estable, con fuente verificable · cambios locales a cada unidad · señales detectables en código, configuración o datos.

- **Encaja peor.** Una única pieza grande · cambios de diseño más que de patrones · destino aún sin definir · cambios que exigen coordinación entre unidades (migraciones de datos con parada).

## Ocho preguntas para arrancar

| Pregunta | Qué define |
|---|---|
| **Unidad**: ¿qué se migra una a una? | El alcance de cada ejecución y del estado |
| **Contrato destino**: ¿cuál es la fuente de verdad de lo que exige el destino? | Contra qué se revisa |
| **Origen**: ¿qué comportamiento hay que preservar y dónde está descrito? | Qué no se puede perder |
| **Catálogo inicial**: ¿cuáles son los 5–10 patrones más frecuentes? | El primer valor que entrega el asistente |
| **Señales**: ¿cuáles se detectan con un script? | Qué parte es determinista |
| **Equivalencia**: ¿cómo se verifica que el resultado se comporta igual? | Cuánto se puede automatizar y cuándo bloquear |
| **Plataforma**: ¿qué brechas no se resuelven en la unidad y quién las resuelve? | El backlog central |
| **Distribución**: ¿dónde vive el asistente y cómo llega a cada unidad? | Adopción y mantenimiento |

## Dos casos tipo

La misma estructura aplicada a dos migraciones habituales en desarrollo de software. Lo que cambia entre ambas es, sobre todo, el grado de verificabilidad.

| Componente | Actualización de versión de lenguaje o framework | Cambio de plantillas de despliegue |
|---|---|---|
| **Unidad** | Repositorio de aplicación | Servicio en el repositorio de despliegue, con su configuración por entorno |
| **Contrato destino** | Guía oficial de migración de la versión objetivo, versiones de dependencias compatibles (lista de materiales o BOM de la organización), opciones de compilación | Esquema de configuración de las nuevas plantillas, valores por defecto, claves consumidas y validaciones obligatorias |
| **Origen** | APIs, dependencias y configuración que usa hoy el código | Los manifiestos que hoy se generan y llegan al entorno |
| **Ejemplos de catálogo** | APIs eliminadas o renombradas; dependencias incompatibles; espacios de nombres cambiados; configuración obsoleta; avisos de compilación que pasan a errores | Claves renombradas; manifiestos propios; secretos en el repositorio; tareas previas al despliegue; contenedores auxiliares; configuración duplicada entre entornos; APIs obsoletas |
| **Verificación de equivalencia** | Alta si hay buenos tests: compilación, tests y análisis estático. Baja si la cobertura es pobre | **Total**: generar los manifiestos con la plantilla antigua y la nueva por entorno y compararlos semánticamente |
| **Riesgos propios** | Cambios sutiles de comportamiento en ejecución (fechas, serialización, reflexión) que los tests no cubren | Campos inmutables, recursos renombrados (pérdida de volúmenes), propiedad de los recursos, orden de despliegue |
| **Backlog de plataforma** | Imágenes base, librerías internas y herramientas de build que también deben actualizarse | Funcionalidades que las nuevas plantillas no soportan |
| **Modo verificación** | Bloquear si no compila o fallan los tests; informar del resto | Bloquear desde el principio si hay diferencias sin clasificar en producción |

Si la cobertura de tests es pobre, el primer paso de la migración es añadir tests de caracterización (ver la tarea T06 del [banco de pruebas](../validacion/banco-pruebas.md)).

## Estructura de una entrada de catálogo

**`capacidades/CAP-XXX-00.md`**

```text
id: CAP-XXX-00
titulo:
origen:        # cómo se hacía antes
señales:       # patrones detectables (regex, ficheros, ausencias)
riesgo:        # qué pasa si no se adapta
destino:       # cómo lo ofrece la plataforma nueva
cambio:        # qué hacer, con ejemplo antes/después
verificacion:  # cómo comprobar que quedó bien
severidad:     # bloqueante | pérdida | cambio | limpieza | recomendación
ambito:        # unidad | plataforma
estado:        # activa | en pruebas | pausada
```

**Ejemplo: `CAP-API-01`**

```text
id: CAP-API-01
titulo: Espacio de nombres de una API renombrado
origen: imports del espacio de nombres antiguo
        de la API (p. ej. javax.* → jakarta.*)
señales: 'import javax\.(servlet|persistence)'
         en *.java; dependencias antiguas en el
         fichero de build
riesgo: no compila con la versión objetivo
destino: espacio de nombres nuevo y
         dependencias de la versión objetivo
cambio: reescribir imports y dependencias
        (herramienta de recetas si existe)
verificacion: compila; tests en verde;
              ningún import antiguo
severidad: bloqueante
ambito: unidad
estado: activa
```

## Distribución del asistente

Las skills siguen un formato abierto (`SKILL.md`) que entienden varias herramientas de agentes, como Claude Code u OpenCode. El asistente se diseña una vez y se empaqueta según la herramienta de la organización.

- **Repo central** del equipo responsable: una skill autocontenida por migración (procedimientos de diagnóstico, aplicación y estado), su catálogo y scripts, comandos de entrada, un agente con modelo y permisos, y un instalador.
- **En cada unidad**: una sección en `AGENTS.md` que da contexto y explica cómo instalar el asistente si falta, más el fichero de estado.
- **Robustez con varios modelos**: lo determinista en scripts con salida JSON, `SKILL.md` corto y procedimental, carga solo de las entradas con señales detectadas, y evaluación del mismo conjunto de casos en cada modelo permitido.

## Tres modos de despliegue

No confundir con los niveles de autonomía del agente (N0–N3): los modos dicen quién lanza el asistente y sobre cuántas unidades; los niveles, cuánta libertad tiene el agente en cada ejecución.

### Modo asistente

- **Quién lo lanza:** Una persona, en su unidad, desde la herramienta de agentes.
- **Qué produce:** Diagnóstico, plan en el fichero de estado y cambios aplicados con explicación.
- **Cuándo basta:** Pocas unidades, o equipos que prefieren llevar su propio ritmo.

### Modo verificación

- **Quién lo lanza:** El pipeline, al abrir una PR o por calendario.
- **Qué produce:** Comentario en la PR con hallazgos; bloqueo solo con comprobaciones deterministas.
- **Cuándo añadirlo:** Para que ningún equipo se quede sin diagnóstico y para evitar retrocesos. Puede empezar solo con los scripts, sin modelo.

### Modo campaña

- **Quién lo lanza:** Un orquestador que recorre todas las unidades de la organización.
- **Qué produce:** PRs verificadas, tablero de avance y backlog de plataforma agregado.
- **Cuándo añadirlo:** Cuando el catálogo está probado en el piloto y hay muchas unidades.

## La campaña: un bucle exterior determinista

El bucle que recorre las unidades es código, no un agente. El modelo trabaja dentro de cada unidad con un alcance cerrado. Así la campaña es reproducible, reanudable y con coste acotado.

```mermaid
flowchart TD
  S["Orquestador (O3 programado)"] --> L["Listar y filtrar unidades"]
  L --> Q["Cola con concurrencia limitada"]
  Q --> W1["Clonar y crear rama"]
  W1 --> W2["Detectar con scripts"]
  W2 --> W3["Aplicar cambio con skill y modelo"]
  W3 --> W4{"Verificaciónbuild, tests, render"}
  W4 -->|OK| PR["Abrir PR con evidencias (O4)"]
  W4 -->|Falla| H["Marcar 'requiere persona'"]
  PR --> T["Tablero y seguimiento (G3)"]
  H --> T
  T --> A["Aprender de las revisiones"]
  A -->|ajustar o pausar entradas| C["Catálogo"]
  C --> W2
```

| Fase | Qué se hace | Modelo |
|---|---|---|
| **Inventario** | Scripts de detección en todas las unidades; primer mapa real de la migración | No |
| **Clasificación** | Verde (mecánico), ámbar (requiere criterio), rojo (bloqueos o riesgo alto) | Opcional |
| **Piloto** | 5–10 unidades en modo simulación y revisión a fondo de cada cambio | Sí |
| **Oleadas** | Por tipo de cambio y por riesgo, empezando por los verdes | Sí |
| **Seguimiento** | Rebasar conflictos, recordar, reintentar | Mínimo |
| **Cierre** | Lo restante pasa a trabajo manual o al backlog de plataforma | No |

**`campaña.yaml` (ilustrativo)**

```text
campaña: actualizacion-lenguaje
seleccion:
  incluir: ["proyecto-a/*", "proyecto-b/*"]
  excluir: [archivados, "legacy-*"]
cambios: [CAP-API-01, CAP-DEP-01, CAP-CFG-01]
modo: simulacion        # simulacion | prs
limites:
  concurrencia: 5
  prs_abiertas_por_repo: 1
  prs_por_dia: 30
  tokens_por_repo: 200000
verificacion: [build, tests]
modelo: <proveedor-onprem>/<modelo>
```

- **Una PR por cambio.** Pequeñas y homogéneas; el revisor aprende el patrón una vez. Permite medir la aceptación de cada entrada.
- **Idempotencia.** Rama con nombre fijo y comprobación de PR existente: relanzar no duplica nada.
- **Puerta de verificación.** Sin build, tests o render correctos no se abre la PR.
- **Interruptor de parada.** Detener la campaña al primer síntoma de problema.
- **Fusión siempre humana.** Hasta que una entrada acumule un historial largo de aceptación sin cambios.
- **Comunicación.** Anunciar oleadas y explicar el porqué en cada PR: ayuda, no imposición.

## Otras migraciones con el mismo modelo

| Migración | Unidad | Fuente del contrato | Señales típicas | Equivalencia |
|---|---|---|---|---|
| Java 8 → 21, .NET Framework → .NET 8 | Repo | Guías de migración, BOM corporativo | APIs eliminadas, dependencias incompatibles | Compilación y tests |
| Secretos a un gestor central | Servicio | Convenciones y políticas del gestor | Credenciales en ficheros o variables | Arranque con secretos del gestor |
| Oracle → PostgreSQL | Esquema o aplicación | Guía de equivalencias | PL/SQL, `ROWNUM`, `NVL`, secuencias | Resultados de consultas comparados |
| Despliegues a GitOps | Servicio | Estructura del repo de despliegue | Despliegues imperativos en scripts | Diff del controlador GitOps |
| Cambio de herramienta BI | Informe | Modelo semántico del destino | Fórmulas propias de la herramienta antigua | Cifras comparadas por informe |
| Adaptación a una normativa | Aplicación o documento | El texto normativo como requisitos | Datos personales, accesibilidad | Auditoría por requisito |

---

<!-- navegación -->
[← Desarrollo agéntico](desarrollo-agentico.md) · [Mapa de casos aplicados](README.md) · [Catálogo de casos de uso](../guia/04-casos-de-uso.md) · [Plantilla de diseño de flujo](../guia/08-plantilla.md)
