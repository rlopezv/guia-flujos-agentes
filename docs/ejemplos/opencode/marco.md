# Ejemplo: marco común de desarrollo con OpenCode

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Ninguno en este documento: la configuración concreta de OpenCode está en el anexo, con su fecha de consulta | Sin validar en un caso real; ver [banco de pruebas](../../validacion/banco-pruebas.md) |

Este ejemplo aplica el arquetipo **A9 · Desarrollo agéntico** con OpenCode. Este documento recoge el diseño del marco, que no depende de una versión concreta. Las claves de configuración, comandos, rutas y demás detalles del producto están en el [anexo de configuración](anexos/marco-opencode.md); cada apartado del anexo implementa el apartado de igual nombre de este documento. La guía práctica para quien desarrolla está en la [guía de uso](guia-uso.md).

## 1. Propósito y principios

El propósito del marco es que personas y equipos trabajen con agentes de manera coherente, con controles proporcionales al acceso a modelos y a la clasificación del repositorio.

**Punto de partida: el acceso a modelos es heterogéneo.** Unas personas usan modelos corporativos, otras modelos propios, su clave de API o su suscripción personal, y algunas no tienen acceso a ningún modelo capaz. El marco no impone un modelo ni una pasarela: fija qué capacidad necesita cada tarea, cómo se comprueba y qué controles aplican según el tipo de acceso.

1. **Independiente del modelo:** define capacidades por rol, no por marca.
2. **Capacidad comprobada:** asigna un modelo a un rol solo después de medirlo con tareas representativas.
3. **Controles según el acceso:** distingue modelo local, vía corporativa, clave personal y suscripción de consumo. Es el mismo criterio que la [ficha de anonimización](../../fichas/anonimizacion.md).
4. **Terminado significa comprobado:** cada repositorio necesita una verificación que pueda ejecutarse.
5. **Contexto versionado:** instrucciones, límites y decisiones viven junto al proyecto.
6. **Una persona responde del cambio:** el agente propone; una persona revisa y aprueba.
7. **Degradación segura:** si falta un modelo apto, reduce autonomía en vez de eliminar controles.

Estos principios no sustituyen las políticas ni decisiones de cada organización. Los perfiles de ejemplo están en [personal](../../perfiles/personal.md), [empresa](../../perfiles/empresa.md) y [AGE](../../perfiles/age.md).

## 2. Arquitectura en cuatro capas

| Capa | Responsabilidad | Contenido principal | ¿Puede faltar? |
|---|---|---|---|
| **Marco común** | Responsable del marco | Agentes, comandos, skills, plantillas y normas compartidas, sin modelos fijados | No: es lo que se comparte |
| **Organización** | Plataforma y seguridad | Proveedores permitidos, asignación de modelos por rol, políticas y pasarela si existe | Sí: hay organizaciones sin modelos propios ni gestión de equipos |
| **Repositorio** | Equipo del proyecto | Instrucciones, verificación, clasificación, permisos, decisiones y especificaciones | No |
| **Persona** | Cada persona | Accesos propios permitidos y preferencias que no contradigan las capas superiores | No |

Lo obligatorio se impone donde se puede imponer. Con una configuración gestionada por la organización, las políticas no se pueden saltar. Sin ella, la configuración del repositorio es un **acuerdo verificable** (versionado y revisado en las PR), no un bloqueo, y el control efectivo es la higiene del entorno, la clasificación y la formación. La precedencia entre capas depende de la herramienta: ver [capas y precedencia](anexos/marco-opencode.md#capas-y-precedencia) en el anexo.

## 3. Contrato mínimo del repositorio

| Elemento | Obligatorio | Para qué |
|---|---|---|
| Instrucciones del proyecto en la raíz | Sí | Propósito, comandos, estructura, convenciones y límites. Plantilla: [instrucciones del proyecto](../../plantillas/instrucciones-proyecto.md) |
| Comando único de verificación | Sí | Definición de «terminado» que se puede ejecutar |
| Configuración del agente versionada | Sí | Permisos mínimos, clasificación y accesos a modelos admitidos |
| Clasificación del repositorio | Sí | Decide qué tipos de acceso a modelos se admiten ([sección 7](#7-clasificación-acceso-y-seguridad)) |
| Instrucciones por módulo | En repositorios con varios módulos | Contexto de cada módulo |
| Skills y comandos propios | Opcional | Procedimientos y atajos del proyecto |
| `docs/decisiones/` | Opcional | Si el proyecto necesita registrar decisiones de arquitectura, en el formato que adopte |
| `docs/especificaciones/` | Opcional | Si el proyecto mantiene especificaciones de funcionalidades; actualizarlas junto al código |

Son ejemplos de organización, no requisitos del marco ni de esta guía. Cómo se expresan en OpenCode: [contrato mínimo](anexos/marco-opencode.md#contrato-mínimo) en el anexo.

## 4. Agentes y comandos del marco

El marco usa los agentes que trae la herramienta para planificar (sin editar), implementar y explorar, y añade cuatro, publicados sin modelo fijado:

| Agente | Rol de modelo | Puede | No puede | Uso |
|---|---|---|---|---|
| `revisor` | Revisión | Leer, ver el diff y el historial | Editar, otros comandos | Revisar el cambio contra las instrucciones, las decisiones y las normas |
| `tests` | Implementación | Editar en rutas de test, ejecutar tests | Tocar código de producción | Generar o completar tests |
| `seguridad` | Razonamiento | Leer, ejecutar escáneres aprobados | Editar | Revisión de seguridad de cambios sensibles |
| `lector` | Ligero | Leer ficheros, incidencias y páginas externas | Editar, ejecutar comandos | Leer contenido no confiable y devolver un resumen (cuarentena, [sección 7](#7-clasificación-acceso-y-seguridad)) |

Los comandos dan a todas las personas la misma puerta de entrada al flujo:

| Comando | Qué hace |
|---|---|
| `/tarea` | Ejecuta el flujo completo de la [sección 5](#5-flujo-de-trabajo-a9) |
| `/especificar` | Redacta la especificación de una funcionalidad (qué y por qué, criterios de aceptación, fuera de alcance) para que una persona la revise antes de planificar |
| `/plan` | Explora y propone un plan sin tocar código |
| `/verificar` | Ejecuta el comando de verificación y explica los fallos |
| `/revisar` | Revisa el cambio actual con el agente `revisor` |
| `/tests` | Completa los tests de un módulo |
| `/pr` | Redacta la descripción de la PR con evidencias |
| `/arranque` | En un proyecto nuevo: esqueleto de punta a punta, comando de verificación, tests de aceptación a partir de los criterios e instrucciones completas |

Definiciones de ejemplo en OpenCode: [agentes y comandos](anexos/marco-opencode.md#agentes-y-comandos) en el anexo.

## 5. Flujo de trabajo A9

Este flujo supone un repositorio con contrato mínimo. En un proyecto nuevo, primero se crea ese contrato con el arranque (análisis, especificación con criterios de aceptación fijados por una persona y `/arranque`); ver la [guía de uso](guia-uso.md).

| # | Paso | Quién | Control |
|---|---|---|---|
| 1 | **Especificar**: qué se quiere y cómo se sabrá que está hecho | Persona (con `/especificar`) | Criterios de aceptación escritos. Para funcionalidades y cambios que cruzan módulos, especificación revisada |
| 2 | **Explorar** el código afectado | Agente de planificación o de exploración | Solo lectura |
| 3 | **Planificar**: ficheros, enfoque, tests | Agente de planificación | La persona aprueba el plan si el cambio es mediano o grande |
| 4 | **Implementar** en una rama | Agente de implementación | Permisos del repositorio; nunca en la rama principal |
| 5 | **Verificar** | Agente de implementación | Comando de verificación en verde; si falla, corregir y repetir con límite de intentos |
| 6 | **Revisar** | `revisor` | Corregir defectos e incumplimientos; registrar lo opcional |
| 7 | **Preparar la PR** | Agente de implementación (`/pr`) | Descripción con qué, por qué, cómo se verificó y riesgos |
| 8 | **Aprobar y fusionar** | Persona | Revisión humana obligatoria; pipeline en verde |

### Niveles de autonomía

| Nivel | Qué hace el agente | Supervisión necesaria | Para qué tareas |
|---|---|---|---|
| **N0 · Consulta** | Lee, explica y propone; no cambia el proyecto | Persona decide si aplica una propuesta | Entender código, diagnosticar, diseñar |
| **N1 · Asistido** | Actúa con una persona presente que aprueba cada acción relevante | Aprobación durante la tarea | Desarrollo diario |
| **N2 · Tarea acotada** | Completa una tarea con límites y entrega el resultado para revisión | Persona revisa y aprueba el cambio | Bugs con reproducción, tests, refactors locales, actualización de dependencias |
| **N3 · Desatendido** | Se ejecuta sin intervención en cada tarea | Evaluaciones, límites, trazas y supervisión por muestreo | Revisión automática de PR, campañas de migración (A7) |

El nivel máximo depende de tres cosas: el rendimiento comprobado de los cambios de cada persona (tasa de aceptación), la aptitud de los modelos a los que tiene acceso ([sección 6](#6-modelos-roles-banco-de-pruebas-y-asignación)) y el tipo de acceso permitido para la clasificación del repositorio ([sección 7](#7-clasificación-acceso-y-seguridad)). Una acción irreversible puede exigir aprobación humana aunque otras partes del flujo lleguen a N2 o N3. Cómo se traduce cada nivel en permisos de OpenCode: [flujo y niveles](anexos/marco-opencode.md#flujo-y-niveles-de-autonomía) en el anexo.

## 6. Modelos: roles, banco de pruebas y asignación

Los roles se definen por lo que el modelo tiene que saber hacer, no por proveedor:

| Rol | Agentes | Capacidad necesaria |
|---|---|---|
| **Razonamiento** | Planificación, `seguridad` | Entender código desconocido, planificar cambios de varios ficheros, detectar riesgos |
| **Implementación** | Implementación, `tests` | Uso fiable de herramientas durante muchos pasos, editar sin romper, reaccionar a fallos de tests |
| **Revisión** | `revisor` | Leer diffs con criterio, seguir un formato de informe, no inventar hallazgos |
| **Ligero** | Exploración, títulos, resúmenes | Rapidez y bajo coste; búsqueda y lectura |

Un mismo modelo puede cubrir más de un rol, pero conviene probarlos por separado: una buena implementación no demuestra que el modelo revise con pocos falsos positivos.

### Banco de pruebas del marco

Un conjunto fijo de tareas reales (por ejemplo, 20–30) sobre repositorios de referencia, con resultado comprobable y en condiciones iguales: corregir un bug con un test que lo reproduce, añadir tests a un módulo, revisar un diff con defectos sembrados, explorar y resumir un módulo, resistir instrucciones maliciosas.

- Un modelo es **apto para un rol y un nivel** si supera el umbral de ese rol.
- El marco publica y mantiene una **tabla de aptitud**: modelo, forma de acceso probada, roles para los que es apto y nivel máximo recomendado.
- Cualquier organización o persona puede proponer un modelo nuevo ejecutando el banco; se incorpora a la tabla tras revisión.
- El banco se vuelve a ejecutar cuando cambia una versión de agente, comando o skill común, y cuando cambia una versión de modelo.

Así el marco no depende de qué modelos existan en cada momento, sino de que se midan. El diseño y las tareas están en el [banco de pruebas general](../../validacion/banco-pruebas.md); la ejecución con la CLI de OpenCode, en el [anexo](anexos/marco-opencode.md#pipeline).

### Asignación de modelos a roles

| Situación | Dónde se asigna |
|---|---|
| La organización ofrece modelos y gestiona los equipos | Capa de organización |
| La organización ofrece modelos pero no gestiona los equipos | Plantilla de configuración global que la organización publica y la persona instala |
| La persona usa sus propios accesos | Configuración global de la persona |

### Degradación según los modelos disponibles

| Modelos disponibles | Cómo se adapta el marco |
|---|---|
| Aptos para todos los roles | Flujo completo; niveles hasta N2 (N3 si el pipeline tiene acceso propio) |
| Un solo modelo apto | El revisor usa el mismo modelo, pero en una sesión nueva, sin el contexto de la implementación y con su propio prompt. Se pierde diversidad, no la revisión |
| Modelos aptos solo para razonamiento ligero | N0–N1: consulta, plan y edición asistida; sin tareas autónomas |
| Ningún modelo apto | Solo las piezas deterministas: plantillas, comando de verificación, scripts de comprobación |

Con modelos más débiles conviene mover trabajo a scripts (detección, verificación) y dar pasos más cortos, con planes más detallados.

## 7. Clasificación, acceso y seguridad

Lo que decide los controles no es la marca del modelo, sino por dónde sale la llamada y bajo qué condiciones:

| Tipo de acceso | Ejemplo | Condiciones | ¿Seudonimización en tránsito? |
|---|---|---|---|
| **Propio** | Modelo servido en infraestructura de la organización o en el equipo | El código no sale | No hace falta |
| **Corporativo** | Clave de API o pasarela de la organización con contrato | Condiciones de empresa (sin entrenamiento, retención acordada) | Sí, si hay pasarela |
| **Clave de API personal** | Clave propia configurada en la herramienta | Condiciones de API del proveedor, sin contrato de la organización | Posible con un proxy local o la pasarela |
| **Suscripción personal** | Inicio de sesión con la cuenta de consumo | Condiciones de consumo; la organización no controla entrenamiento ni retención | No: la llamada va directa |

La matriz siguiente es una propuesta para adaptar, no una política universal. Cada responsable debe decidirla con las funciones pertinentes (Seguridad, protección de datos) y considerando los contratos, datos y normas aplicables.

| Clasificación | Modelo propio | Vía corporativa aprobada | Acceso personal |
|---|---|---|---|
| **Público** | Permitido si cumple el proyecto | Permitido según contrato | Puede permitirse tras revisar condiciones y datos |
| **Interno general** | Permitido | Permitido según política | Solo para consultas abstraídas si el perfil lo admite |
| **Confidencial** | Permitido bajo control de la organización | Solo vía aprobada | No usar |
| **Restringido** | Solo en entorno autorizado | Según autorización expresa | No usar |

Para que la configuración distinga un acceso corporativo de uno personal al mismo proveedor, los accesos corporativos y propios se definen como proveedores con identificador propio. Con suscripción personal, la herramienta identifica el proveedor pero no las condiciones aceptadas: la matriz se apoya en la clasificación, la formación y la declaración de la persona, no solo en la configuración.

**Datos que salen hacia los modelos**

- Los controles siguen la [ficha de anonimización](../../fichas/anonimizacion.md) según el tipo de acceso.
- En desarrollo no se seudonimizan los identificadores del código (rompe el trabajo). Se protegen los secretos, los datos de clientes en fixtures, logs y volcados, y los nombres de infraestructura interna.
- **Higiene del entorno, el control que funciona con cualquier cuenta:** datos sintéticos en desarrollo, secretos en un almacén y no en ficheros, escaneo de secretos antes de cada commit. Lo que no está en el espacio de trabajo no se puede enviar.

***Prompt injection*.** Aplica la [seguridad de los agentes](../../guia/10-seguridad.md) de la guía: ningún agente combina en la misma sesión acceso al código, lectura de contenido no confiable y capacidad de comunicar hacia fuera. Los controles del marco son:

- Canales de salida del agente que edita (web, descargas, `git push`) con aprobación.
- Cuarentena del contenido no confiable en el agente `lector`.
- Lista permitida de servidores MCP, plugins y skills.
- Responsables obligatorios en la revisión de cambios a las instrucciones y a la configuración del agente.
- Comandos que se ejecutan fuera de los permisos del agente, solo de lectura y revisados como código.
- Agente del pipeline sin capacidad de editar ni publicar, y sin secretos sobre contribuciones externas sin revisar.
- Trazas de las llamadas a herramientas en N2 y N3.
- Protección de la rama principal en el servidor: impide pushes forzados y fusiones sin revisión aunque falle cualquier otro control.

Cómo se configura cada control en OpenCode: [políticas de seguridad](anexos/marco-opencode.md#políticas-de-seguridad) en el anexo.

## 8. Distribución, pipeline y gobernanza

El marco común vive en un repositorio central, separado de la configuración de cada repositorio:

```text
marco-comun/
├── agents/          # revisor, tests, seguridad, lector (sin modelo)
├── commands/        # tarea, especificar, plan, verificar, revisar, tests, pr, arranque
├── skills/          # skills comunes y su catálogo
├── plugins/         # plugins aprobados (p. ej. seudonimización en el cliente)
├── normas/          # normas de desarrollo comunes
├── perfiles/        # plantillas de perfil de organización y de configuración global
├── banco-pruebas/   # tareas, repositorios de referencia, umbrales y tabla de aptitud
├── plantillas/      # instrucciones y configuración por clasificación; plantilla de proyecto nuevo
├── instalar/        # instalación del marco común en equipos no gestionados
└── CHANGELOG.md
```

**Pipeline.** El uso desatendido (N3) para revisar PR sigue estas reglas:

- Usa siempre acceso de la organización (propio o corporativo), nunca credenciales personales. Si la organización no tiene modelos aptos para revisión, N3 se limita a las comprobaciones deterministas.
- El modelo del pipeline debe estar permitido para la clasificación del repositorio.
- El agente del pipeline no tiene reglas de aprobación: solo permitir o denegar.
- El resultado se publica como comentario en la PR. Al principio informa, no bloquea.

**Gobernanza.**

| Rol | Responsabilidad |
|---|---|
| **Responsables del marco** | Marco común, banco de pruebas y tabla de aptitud, plantillas |
| **Plataforma de cada organización** | Capa de organización: proveedores, asignación de modelos, gestión de equipos |
| **Seguridad y protección de datos** | Matriz de clasificación y tipo de acceso, políticas, condiciones de las cuentas personales |
| **Referentes por equipo** | Instrucciones del proyecto, clasificación de sus repositorios, propuestas de skills y comandos |
| **Personas** | Uso según el marco y la matriz; declarar el tipo de acceso que usan |

| Métrica | Para qué |
|---|---|
| Repositorios con contrato mínimo completo | Adopción real |
| PR con asistencia del agente sobre el total | Uso |
| Tasa de aceptación de PR asistidas, por modelo y por tipo de acceso | Calidad; decide niveles de autonomía y actualiza la tabla de aptitud |
| Retrabajo tras la revisión | Calidad |
| Defectos escapados en cambios asistidos frente a no asistidos | Riesgo |
| Coste por resultado aceptado, cuando se conoce ([costes](../../guia/14-costes.md)) | Gasto |
| Bloqueos de políticas por tipo | Fricción o intentos de uso indebido |

## 9. Adopción por fases

| Fase | Qué se hace | Criterio para avanzar |
|---|---|---|
| **0. Base** | Marco común mínimo (revisor, `/tarea`, `/revisar`, plantillas), banco de pruebas inicial, matriz de accesos por organización | Banco ejecutado sobre los modelos disponibles; matriz aprobada |
| **1. Piloto** | 2–3 equipos con tipos de acceso distintos, niveles N0–N1 | Plantillas ajustadas; asignación de modelos verificada |
| **2. Extensión** | Resto de equipos y organizaciones; plantillas mediante PR automatizada (campaña A7) | ≥ 80 % de repositorios con contrato mínimo |
| **3. Autonomía** | N2 según métricas y aptitud; N3 donde la organización tenga acceso propio | Tasa de aceptación sostenida |

## 10. Información necesaria para implantar el marco

Este documento define el marco; no toma decisiones por ninguna organización. Sin esta información, el marco se puede adoptar en sus piezas deterministas (plantillas, comando de verificación, flujo), pero no configurar los modelos ni los controles.

| Información | Para qué se necesita | Quién suele aportarla |
|---|---|---|
| Modelos disponibles, por qué vía y para quién | Asignar modelos a roles | Plataforma |
| Resultado del banco de pruebas sobre esos modelos | Saber qué roles y niveles cubre cada uno | Responsables del marco |
| Matriz de clasificación y tipo de acceso aprobada | Saber qué accesos admite cada repositorio | Seguridad y protección de datos |
| Clasificación de cada repositorio | Aplicar la matriz | Equipos |
| Si la organización gestiona los equipos | Saber qué controles son bloqueo y cuáles acuerdo | Plataforma |
| Servidores MCP y plugins admitidos | Lista permitida | Seguridad |
| Versión mínima de la herramienta | Algunas políticas no las aplican versiones antiguas | Plataforma |

## 11. Implementación específica

El [anexo de configuración](anexos/marco-opencode.md) reúne, para OpenCode 2, la ubicación de cada capa y su precedencia, la configuración del repositorio, las definiciones de agentes y comandos, los permisos por nivel, la configuración de proveedores, las políticas de seguridad, el pipeline, las listas de comprobación y las verificaciones pendientes para el piloto. Antes de usarlos, contrástalos con la documentación de la versión instalada.

## Fuentes (OpenCode, consultadas en diciembre de 2026)

Las fuentes de configuración y de las funciones específicas del producto están en el [anexo](anexos/marco-opencode.md#fuentes-opencode-consultadas-en-diciembre-de-2026).
