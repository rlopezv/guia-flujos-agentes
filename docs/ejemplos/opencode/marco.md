# Ejemplo: marco común de desarrollo con OpenCode

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 8 de diciembre de 2026 | marzo de 2027 | Detalles de OpenCode 2 (claves de configuración, comandos, rutas) en las secciones 2–10, marcados con *[Volátil]* en sus ejemplos. Los principios, roles, matriz y flujo son estables | Sin validar en un caso real; ver [banco-pruebas](../../validacion/banco-pruebas.md) |

> **Ejemplo de aplicación.** Muestra cómo concretar el arquetipo **A9 · Desarrollo agéntico** de la [guía](../../index.md) con una herramienta fijada, **OpenCode**, elegida por admitir varios proveedores y modelos propios. No describe el marco de ninguna organización real: los nombres de repositorios, dominios y proveedores son de ejemplo.
> La guía práctica para quien desarrolla (preparar el equipo, empezar en un repositorio, arrancar un proyecto desde cero) está en [guia-uso](guia-uso.md).
> Redactado para **OpenCode 2** (diciembre de 2026). La configuración de OpenCode 1 (`permission`, `bash`, `agent`, `mcp` sin `servers`) sigue cargando, pero no debe usarse en piezas nuevas. Comprobar siempre con `opencode debug config`.

---

## 1. Propósito y principios

**Propósito:** que cualquier persona o equipo use OpenCode de la misma forma y con las mismas garantías, **sea cual sea el modelo al que tenga acceso** y sin configurarlo desde cero.

**Punto de partida: el acceso a modelos es heterogéneo.** No todas las organizaciones tienen los mismos modelos, ni todas las personas dentro de una organización. Unas usan modelos corporativos, otras modelos on-premise, otras su clave de API o su suscripción personal, y algunas no tienen acceso a ningún modelo capaz. El marco no impone un modelo ni una pasarela: fija **qué capacidad necesita cada tarea, cómo se comprueba y qué controles aplican según el tipo de acceso**.

**Principios**

1. **Independiente del modelo.** El marco común (agentes, comandos, skills, plantillas) no fija modelos. Cada organización o persona asigna los que tiene disponibles a cada rol.
2. **Capacidad comprobada, no marca.** Un modelo es apto para un rol si supera el banco de pruebas del marco, no por ser de un proveedor concreto.
3. **Los controles dependen de por dónde sale la llamada.** El tipo de acceso (corporativo, on-premise, clave personal, suscripción personal) y la clasificación del repositorio deciden qué se permite. Es el mismo criterio que la ficha de anonimización ([anonimizacion](../../fichas/anonimizacion.md)).
4. **La definición de "terminado" es ejecutable.** Cada repositorio tiene un comando que verifica el cambio (build, tests, lint, tipos). Sin él, el agente no sabe si va bien y la autonomía solo multiplica errores.
5. **El contexto vive en el repositorio.** Convenciones, comandos y límites están en `AGENTS.md` y en la configuración versionada.
6. **Lo obligatorio se impone donde se pueda imponer.** Con configuración de sistema gestionada, las políticas no se pueden saltar. Sin ella (equipos personales, cuentas personales), el control efectivo es la higiene del entorno, la clasificación del repositorio y la formación, y así se asume.
7. **Una persona fusiona siempre.** El agente propone cambios en ramas y PR; la aprobación es humana.
8. **Se degrada con elegancia.** Con modelos menos capaces el marco sigue funcionando: baja el nivel de autonomía, no se rompe el flujo.

---

## 2. Arquitectura en cuatro capas

| Capa | Dónde vive | Quién la mantiene | Qué contiene | ¿Puede faltar? |
|---|---|---|---|---|
| **1. Marco común** | Repositorio central `marco-comun` | Equipo responsable del marco | Agentes, comandos, skills, plantillas y normas **sin modelos fijados** | No: es lo que se comparte |
| **2. Perfil de organización** | Configuración de sistema (`/etc/opencode/opencode.json`, `/Library/Application Support/opencode/opencode.json` o preferencias MDM, `%ProgramData%\opencode\opencode.json`) | Plataforma + Seguridad de cada organización | Proveedores que la organización ofrece, asignación de modelos por rol, políticas, pasarela si existe | **Sí.** Hay organizaciones sin modelos propios ni gestión de equipos |
| **3. Repositorio** | `AGENTS.md`, `opencode.jsonc`, `.opencode/` | Cada equipo | Contexto, comando de verificación, permisos, **clasificación del repositorio** y proveedores admitidos para ella | No |
| **4. Persona** | `~/.config/opencode/` | Cada persona | Sus accesos (claves o suscripciones personales, modelo local), asignación de modelos por rol si la organización no la fija, preferencias | No |

Reglas de precedencia que conviene conocer:
- En configuración normal gana la más cercana (repositorio sobre global), pero la **configuración de sistema gana a todas**.
- Las **`policies` invierten el orden**: la más amplia gana y solo restringen, nunca conceden. Un repositorio puede restringir proveedores; no puede habilitar uno que la organización deniega.
- En `permissions` gana la **última regla que coincide**: primero las generales, después las excepciones.

Ejemplos de perfil de organización, con su matriz de accesos: [personal](../../perfiles/personal.md), [empresa privada](../../perfiles/empresa.md) y [AGE](../../perfiles/age.md).

Sin capa 2, las políticas del repositorio siguen aplicándose en OpenCode, pero la persona puede editar su copia: son un **acuerdo verificable** (están versionadas y se revisan en las PR), no un bloqueo.

---

## 3. Lo que debe tener cada repositorio (contrato mínimo)

| Elemento | Obligatorio | Para qué |
|---|---|---|
| `AGENTS.md` en la raíz | Sí | Contexto del proyecto para cualquier agente |
| Comando único de verificación (p. ej. `make verify`) | Sí | Definición de "terminado" ejecutable |
| `opencode.jsonc` | Sí | Permisos de los comandos, clasificación y proveedores admitidos |
| Clasificación del repositorio | Sí | Decide qué tipos de acceso a modelos se admiten (sección 7) |
| `AGENTS.md` anidados | En monorepos | Contexto de cada módulo |
| `.opencode/skills/`, `.opencode/commands/` | Opcional | Procedimientos y atajos propios |
| `docs/decisiones/` | Recomendado | Decisiones de arquitectura que el agente debe respetar |
| `docs/especificaciones/` | Recomendado | Especificaciones de funcionalidades, ancladas al código: se actualizan en la misma PR |

### Plantilla de `AGENTS.md`

```markdown
# <nombre del servicio>

## Qué es
Una o dos frases: qué hace, quién lo usa, con qué otros sistemas habla.

## Clasificación
Interno general. (Ver la tabla de accesos admitidos del marco.)

## Cómo se trabaja aquí
- Verificar un cambio: `make verify` (build + tests + lint + tipos). Un cambio no está terminado si falla.
- Tests de un módulo: `make test MOD=<módulo>`
- Arrancar en local: `make run`

## Estructura
- `src/api/`: controladores. Sin lógica de negocio.
- `src/dominio/`: lógica de negocio. Sin dependencias de infraestructura.
- `src/infra/`: acceso a datos y servicios externos.

## Convenciones
- Estilo: el que aplica el formateador; no discutirlo en revisiones.
- Errores: excepciones de dominio en `src/dominio/errores`; nunca devolver `null`.
- Tests: uno por caso de uso, en `test/` con la misma ruta que el código.

## Límites
- No modificar `src/generado/` (se genera con `make gen`).
- No añadir dependencias sin indicarlo en la descripción de la PR.
- Datos de prueba sintéticos; nunca datos reales de clientes.

## Decisiones vigentes
Ver `docs/decisiones/`. Respetarlas salvo que la tarea diga lo contrario.
```

### Ejemplo de `opencode.jsonc` del repositorio

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "instructions": ["docs/decisiones/*.md"],
  "permissions": [
    { "action": "shell", "resource": "*",              "effect": "ask" },
    { "action": "shell", "resource": "make verify *",  "effect": "allow" },
    { "action": "shell", "resource": "make test *",    "effect": "allow" },
    { "action": "shell", "resource": "git status *",   "effect": "allow" },
    { "action": "shell", "resource": "git diff *",     "effect": "allow" },
    { "action": "shell", "resource": "git log *",      "effect": "allow" },
    { "action": "edit",  "resource": "src/generado/*", "effect": "deny" }
  ]
}
```

Un patrón de shell que termina en ` *` también cubre el comando sin argumentos. Los comandos compuestos se dividen y se comprueba cada parte.

---

## 4. Agentes estándar

OpenCode trae **build** (principal, edita), **plan** (principal, no edita), **general** y **explore** (subagentes). El marco los conserva y añade cuatro, publicados **sin modelo fijado**.

| Agente | Tipo | Rol de modelo | Puede | No puede | Uso |
|---|---|---|---|---|---|
| `plan` (incluido) | Principal | Razonamiento | Leer, buscar, preguntar | Editar | Entender el código y acordar un plan |
| `build` (incluido) | Principal | Implementación | Editar, ejecutar comandos permitidos | Lo que prohíban políticas y permisos | Implementar |
| `explore` (incluido) | Subagente | Ligero | Leer y buscar | Editar | Explorar sin llenar el contexto principal |
| `revisor` | Subagente / principal | Revisión | Leer, `git diff`, `git log` | Editar, otros comandos | Revisar el cambio contra `AGENTS.md`, decisiones y normas |
| `tests` | Subagente | Implementación | Editar en rutas de test, ejecutar tests | Tocar código de producción | Generar o completar tests |
| `seguridad` | Subagente | Razonamiento | Leer, ejecutar escáneres aprobados | Editar | Revisión de seguridad de cambios sensibles |
| `lector` | Subagente | Ligero | Leer ficheros, incidencias y páginas externas | Editar, ejecutar comandos | Leer contenido no confiable y devolver un resumen (cuarentena, sección 8) |

Un subagente sin `model` usa el modelo de la sesión que lo lanza. El modelo concreto de cada rol lo asigna la organización o la persona (sección 7.3).

### Ejemplo: `marco-comun/agents/revisor.md`

```markdown
---
description: Revisa un cambio contra AGENTS.md, las decisiones vigentes y las normas. No edita.
mode: all
steps: 15
permissions:
  - action: edit
    resource: "*"
    effect: deny
  - action: shell
    resource: "*"
    effect: deny
  - action: shell
    resource: "git diff *"
    effect: allow
  - action: shell
    resource: "git log *"
    effect: allow
---
Revisa el cambio actual frente a la rama principal.

1. Lee AGENTS.md y docs/decisiones/.
2. Lee el diff completo y los ficheros afectados.
3. Informa con este formato, de más a menos grave:
   - Defectos (comportamiento incorrecto, con fichero y línea)
   - Incumplimientos de AGENTS.md o de una decisión vigente
   - Tests que faltan para el comportamiento nuevo
   - Mejoras opcionales
4. No propongas cambios de estilo que ya resuelve el formateador.
Si no hay hallazgos en una categoría, dilo explícitamente.
```

---

## 5. Comandos estándar

Publicados en `marco-comun/commands/`. Dan a todos la misma puerta de entrada al flujo.

| Comando | Agente | Qué hace |
|---|---|---|
| `/tarea <descripción o id>` | `build` | Ejecuta el flujo completo de la sección 6 |
| `/especificar <descripción>` | `plan` | Redacta la especificación de una funcionalidad (qué y por qué, criterios de aceptación, fuera de alcance) en `docs/especificaciones/`, para que una persona la revise antes de planificar |
| `/plan <descripción>` | `plan` | Explora y propone un plan sin tocar código |
| `/verificar` | `build` | Ejecuta el comando de verificación y explica los fallos |
| `/revisar` | `revisor` | Revisa el cambio actual |
| `/tests <ruta>` | `tests` | Completa tests del módulo indicado |
| `/pr` | `build` | Redacta la descripción de la PR con evidencias |
| `/arranque` | `build` | En un proyecto nuevo: esqueleto de punta a punta, comando de verificación, tests de aceptación a partir de los criterios y `AGENTS.md` completo |

### Ejemplo: `marco-comun/commands/revisar.md`

```markdown
---
description: Revisa el cambio actual frente a la rama principal
agent: revisor
---
Revisa el cambio actual. Foco adicional: $ARGUMENTS

Resumen del cambio:
!`git diff --stat origin/main...HEAD`
```

Los bloques `` !`…` `` se ejecutan fuera del control de permisos del agente: solo comandos de confianza y de solo lectura.

### Ejemplo: `marco-comun/commands/arranque.md`

```markdown
---
description: Arranca un proyecto nuevo dejando lista la comprobación automática
agent: build
---
Arranca este proyecto. Entrada: docs/especificacion.md y docs/decisiones/. Indicaciones adicionales: $ARGUMENTS

1. Si falta la especificación o no tiene criterios de aceptación, para y pídelos. No los inventes.
2. Crea el esqueleto mínimo que funcione de punta a punta con las decisiones vigentes.
3. Crea un único comando de verificación (build, tests, lint, tipos) y déjalo en verde.
4. Escribe un test de aceptación por cada criterio de la especificación, sin implementar la funcionalidad: deben fallar.
5. Completa AGENTS.md: qué es, clasificación, comandos exactos, estructura, convenciones y límites.
6. Resume qué criterio cubre cada test de aceptación para que la persona lo revise.
```

---

## 6. Flujo de trabajo estándar (A9 · Desarrollo agéntico)

Este flujo supone un repositorio con contrato mínimo. En un proyecto nuevo, primero se crea ese contrato con el arranque (análisis, especificación con criterios de aceptación fijados por una persona y `/arranque`); ver la guía de uso, sección 8.


| # | Paso | Agente | Control |
|---|---|---|---|
| 1 | **Especificar**: qué se quiere y cómo se sabrá que está hecho | Persona (+ `/especificar`) | Criterios de aceptación escritos. Para funcionalidades y cambios que cruzan módulos, especificación revisada en `docs/especificaciones/` (desarrollo guiado por especificaciones, ver la guía) |
| 2 | **Explorar** el código afectado | `plan` / `explore` | Solo lectura |
| 3 | **Planificar**: ficheros, enfoque, tests | `plan` | La persona aprueba el plan si el cambio es mediano o grande |
| 4 | **Implementar** en una rama | `build` | Permisos del repositorio; nunca en la rama principal |
| 5 | **Verificar** | `build` | Comando de verificación en verde; si falla, corregir y repetir con límite de intentos |
| 6 | **Revisar** | `revisor` | Corregir defectos e incumplimientos; registrar lo opcional |
| 7 | **Preparar la PR** | `build` (`/pr`) | Descripción con qué, por qué, cómo se verificó y riesgos |
| 8 | **Aprobar y fusionar** | Persona | Revisión humana obligatoria; pipeline en verde |

### Niveles de autonomía

| Nivel | Qué hace el agente | Permisos | Para qué tareas |
|---|---|---|---|
| **N0 · Consulta** | Explica, busca, propone | Solo lectura (`plan`) | Entender código, diagnosticar, diseñar |
| **N1 · Asistido** | Edita con la persona delante | Comandos en `ask` salvo los del repositorio | Desarrollo diario |
| **N2 · Tarea acotada** | Ejecuta el flujo completo y entrega una PR | Comandos del repositorio en `allow`; `steps` limitados | Bugs con reproducción, tests, refactors locales, actualización de dependencias |
| **N3 · Desatendido** | Se ejecuta en el pipeline o en lote | Sin reglas `ask`: solo `allow` o `deny` | Revisión automática de PR, campañas de migración (A7) |

El nivel máximo que alcanza cada persona depende de **tres cosas**: el rendimiento comprobado de sus cambios (tasa de aceptación), la **aptitud de los modelos a los que tiene acceso** (sección 7.2) y el **tipo de acceso** permitido para la clasificación del repositorio (sección 7.5).

---

## 7. Modelos en un entorno heterogéneo

### 7.1 Roles por capacidad

El marco define roles por lo que el modelo tiene que saber hacer, no por proveedor:

| Rol | Agentes | Capacidad necesaria |
|---|---|---|
| **Razonamiento** | `plan`, `seguridad` | Entender código desconocido, planificar cambios de varios ficheros, detectar riesgos |
| **Implementación** | `build`, `tests` | Uso fiable de herramientas durante muchos pasos, editar sin romper, reaccionar a fallos de tests |
| **Revisión** | `revisor` | Leer diffs con criterio, seguir un formato de informe, no inventar hallazgos |
| **Ligero** | `explore`, títulos, resúmenes | Rapidez y bajo coste; búsqueda y lectura |

### 7.2 Banco de pruebas del marco

Un conjunto fijo de tareas reales (por ejemplo, 20–30) sobre repositorios de referencia, con resultado comprobable: corregir un bug con test que lo reproduce, añadir tests a un módulo, revisar un diff con defectos sembrados, explorar y resumir un módulo.

- Un modelo es **apto para un rol y un nivel** si supera el umbral de ese rol en el banco de pruebas.
- El marco publica y mantiene una **tabla de aptitud**: modelo, forma de acceso probada, roles para los que es apto y nivel máximo recomendado.
- Cualquier organización o persona puede proponer un modelo nuevo ejecutando el banco de pruebas; se incorpora a la tabla tras revisión.
- El banco se vuelve a ejecutar cuando cambia una versión de agente, comando o skill común, y cuando cambia una versión de modelo.

Así el marco no depende de qué modelos existan en cada momento: depende de que se midan.

### 7.3 Asignación de modelos a roles

Los agentes comunes no fijan modelo. La asignación se hace en la capa que corresponda:

| Situación | Dónde se asigna |
|---|---|
| La organización ofrece modelos y gestiona los equipos | Perfil de organización (capa 2) |
| La organización ofrece modelos pero no gestiona los equipos | Plantilla de configuración global que la organización publica y la persona instala |
| La persona usa sus propios accesos | Configuración global de la persona (capa 4) |

Ejemplo de configuración global (`~/.config/opencode/opencode.jsonc`):

```jsonc
{
  "model": "<proveedor>/<modelo-implementacion>",
  "agents": {
    "plan":      { "model": "<proveedor>/<modelo-razonamiento>" },
    "seguridad": { "model": "<proveedor>/<modelo-razonamiento>" },
    "revisor":   { "model": "<otro-proveedor>/<modelo-revision>" },
    "explore":   { "model": "<proveedor>/<modelo-ligero>" }
  }
}
```

Verificar en el piloto que una entrada parcial (solo `model`) se combina con la definición completa del agente común en lugar de sustituirla. Si no se combina, publicar los agentes comunes en JSON con el modelo como variable de entorno (`"model": "{env:OC_MODELO_REVISION}"`) y que cada persona u organización defina esas variables.

### 7.4 Degradación según los modelos disponibles

| Modelos disponibles | Cómo se adapta el marco |
|---|---|
| Aptos para todos los roles | Flujo completo; niveles hasta N2 (N3 si el pipeline tiene acceso propio) |
| Un solo modelo apto | El revisor usa el mismo modelo, pero en una sesión nueva sin el contexto de la implementación y con su propio prompt. Se pierde diversidad, no la revisión |
| Modelos aptos solo para razonamiento ligero | N0–N1: consulta, plan y edición asistida; sin tareas autónomas |
| Ningún modelo apto | Se usan solo las piezas deterministas del marco: plantillas, comando de verificación, scripts de comprobación. El marco sigue aportando |

Con modelos más débiles conviene mover trabajo a scripts (detección, verificación) y dar pasos más cortos (`steps` bajos, planes más detallados).

### 7.5 Tipos de acceso y clasificación del repositorio

Lo que decide los controles no es la marca del modelo, sino **por dónde sale la llamada y bajo qué condiciones**:

| Tipo de acceso | Ejemplo | Condiciones | ¿Seudonimización en tránsito? |
|---|---|---|---|
| **On-premise o propio** | Modelo servido en infraestructura de la organización o en el equipo | El código no sale | No hace falta |
| **Corporativo** | Clave de API o pasarela de la organización con contrato | Condiciones de empresa (sin entrenamiento, retención acordada) | Sí, si hay pasarela |
| **Clave de API personal** | Clave propia de la persona configurada en OpenCode | Condiciones de API del proveedor; sin contrato de la organización | Posible con un proxy local o la pasarela |
| **Suscripción personal** | Inicio de sesión con la cuenta de consumo | Condiciones de consumo; la organización no controla entrenamiento ni retención | No: la llamada va directa |

Propuesta de matriz por defecto (**cada organización la ajusta y firma con Seguridad y el DPD**):

| Clasificación del repositorio | On-premise | Corporativo | Clave personal | Suscripción personal |
|---|---|---|---|---|
| **Público** (código abierto) | Sí | Sí | Sí | Sí |
| **Interno general** | Sí | Sí | Con seudonimización y endurecimiento | Solo N0, con higiene del entorno |
| **Confidencial** | Sí | Solo con contrato aprobado | No | No |
| **Restringido** | Sí | No | No | No |

El endurecimiento para cuentas personales es el de la ficha de anonimización: bloquear secretos y contenido clasificado, seudónimos nuevos en cada sesión, solo texto y registro de lo enviado.

### 7.6 Cómo se refleja en la configuración

Para que las políticas distingan un acceso corporativo de uno personal al mismo proveedor, **los accesos corporativos y on-premise se definen como proveedores con identificador propio** (p. ej. `corp-…`, `onprem-…`). Los accesos personales usan los identificadores estándar del proveedor.

Repositorio confidencial (en su `opencode.jsonc`):

```jsonc
{
  "policies": [
    { "action": "provider.use", "resource": "*",        "effect": "deny" },
    { "action": "provider.use", "resource": "onprem-*", "effect": "allow" },
    { "action": "provider.use", "resource": "corp-*",   "effect": "allow" }
  ]
}
```

Repositorio restringido: igual, sin la línea `corp-*`.

Definición de un proveedor corporativo o on-premise (perfil de organización o plantilla global):

```jsonc
{
  "providers": {
    "onprem-llm": {
      "name": "Modelos on-premise",
      "package": "@opencode/ai/providers/openai-compatible",
      "env": ["ONPREM_LLM_KEY"],
      "settings": { "baseURL": "https://llm.interno.example/v1" },
      "models": { /* modelos servidos */ }
    }
  }
}
```

Ajustar `models` al esquema publicado (`https://opencode.ai/config.json`). Los parámetros de muestreo se fijan en **variantes del modelo**, no en el agente. Los modelos servidos con vLLM pueden aparecer con las herramientas desactivadas hasta configurarlos.

Limitación: con suscripción personal, OpenCode identifica el proveedor pero no puede saber qué condiciones ha aceptado la persona. La matriz se apoya en la clasificación, la formación y la declaración de la persona, no solo en la configuración.

---

## 8. Seguridad y datos

### Política base (independiente del modelo)

Recomendada en el perfil de organización cuando existe; si no, en la plantilla global y en el `opencode.jsonc` de cada repositorio:

```jsonc
{
  "policies": [
    // Nunca, en ningún repositorio
    { "action": "tool.use", "resource": "read:*.env",              "effect": "deny" },
    { "action": "tool.use", "resource": "read:*.env.*",            "effect": "deny" },
    { "action": "tool.use", "resource": "shell:git push --force*", "effect": "deny" },
    { "action": "tool.use", "resource": "shell:git push -f*",      "effect": "deny" }

    // Opcional por organización: solo MCP y plugins aprobados
    // { "action": "mcp.use",    "resource": "*", "effect": "deny" },
    // { "action": "mcp.use",    "resource": "<servidor-aprobado>", "effect": "allow" },
    // { "action": "plugin.use", "resource": "*", "effect": "deny" },
    // { "action": "plugin.use", "resource": "<plugin-aprobado>",   "effect": "allow" }
  ],
  "permissions": [
    { "action": "external_directory", "resource": "*", "effect": "ask" }
  ]
}
```

Notas:
- **`external_directory` está permitido por defecto en OpenCode 2.** El marco lo pone en `ask` para que el agente no salga del repositorio sin avisar.
- La lectura de `.env` es `ask` por defecto; el marco la **deniega**. Con la exclusión anterior, `.env.example` también queda bloqueado: si un repositorio lo necesita, documentar la plantilla en `AGENTS.md`.
- Las políticas se aplican después de los permisos y de las aprobaciones guardadas.
- Donde la organización gestiona los equipos: revisar el bloqueo de los dominios de acceso remoto (túneles) que indica la documentación de empresa de OpenCode y fijar una versión mínima.

### Datos que salen hacia los modelos

- Los controles dependen del tipo de acceso (sección 7.5) y siguen la ficha de anonimización.
- Para desarrollo: no seudonimizar identificadores de código (rompe el trabajo); proteger secretos, datos de clientes en fixtures, logs y volcados, y nombres de infraestructura interna.
- **Higiene del entorno, el control que funciona con cualquier cuenta:** datos sintéticos en desarrollo, secretos en un almacén y no en ficheros, escaneo de secretos antes de commit. Lo que no está en el espacio de trabajo no se puede enviar, ni con cuenta corporativa ni con cuenta personal.
- Los plugins de servidor de OpenCode 2 tienen un gancho (`context`) que puede modificar la petición justo antes de enviarla al modelo. Permite aplicar la seudonimización **dentro del cliente**, que es la única opción en tránsito cuando no hay pasarela (p. ej. con clave de API personal). Con suscripción personal, comprobar en el piloto si la llamada pasa por ese gancho.

### Inyección de instrucciones: controles en OpenCode

Aplica la sección "Seguridad de los agentes" de la guía general. El objetivo es que ningún agente combine en la misma sesión acceso al código, lectura de contenido no confiable y capacidad de comunicar hacia fuera.

| Control | Cómo en OpenCode *[Volátil]* |
|---|---|
| Canales de salida del agente que edita | En `build`: `webfetch` y `websearch` en `ask`; `shell` de `curl *`, `wget *`, `git push *` en `ask` |
| Cuarentena del contenido no confiable | Subagente `lector`: solo `read`, `grep`, `glob`, `webfetch`; `edit` y `shell` denegados. Lee incidencias o páginas externas y devuelve un resumen. Ojo: el `explore` incluido permite acciones web por defecto |
| MCP | Lista permitida con `policies` (`mcp.use`). Denegar con `permissions` las herramientas de escritura de cada servidor (`<servidor>_<herramienta>`) en los agentes que no las necesitan |
| Plugins y skills | Lista permitida con `policies` (`plugin.use`, `skill.use`). Skills solo del catálogo del marco y del propio repositorio |
| Instrucciones del proyecto | `AGENTS.md`, `opencode.jsonc` y `.opencode/` con responsables obligatorios en la revisión de PR (fichero de propietarios del código) |
| Comandos con `` !`…` `` | Se ejecutan fuera de los permisos del agente: solo comandos de lectura y de confianza, revisados como código |
| Pipeline | El agente del pipeline no edita ni publica; no se ejecuta con secretos sobre PR de contribuciones externas sin revisar; nunca con `--auto` |
| Trazas | Conservar el registro de llamadas a herramientas de las sesiones en modo N2 y N3 |

Ejemplo de reglas para `build` en el `opencode.jsonc` del repositorio o en la plantilla del marco:

```jsonc
{
  "agents": {
    "build": {
      "permissions": [
        { "action": "webfetch",  "resource": "*",          "effect": "ask" },
        { "action": "websearch", "resource": "*",          "effect": "ask" },
        { "action": "shell",     "resource": "curl *",     "effect": "ask" },
        { "action": "shell",     "resource": "wget *",     "effect": "ask" },
        { "action": "shell",     "resource": "git push *", "effect": "ask" }
      ]
    }
  }
}
```

---

## 9. Distribución del marco común

Repositorio central `marco-comun`:

```
marco-comun/
├── agents/          # revisor.md, tests.md, seguridad.md, lector.md (sin modelo)
├── commands/        # tarea.md, plan.md, verificar.md, revisar.md, tests.md, pr.md
├── skills/          # skills comunes + index.json del catálogo
├── plugins/         # plugins aprobados (p. ej. seudonimización en cliente)
├── normas/          # normas de desarrollo comunes (instrucciones)
├── perfiles/        # plantillas de perfil de organización y de configuración global
├── banco-pruebas/   # tareas, repositorios de referencia, umbrales y tabla de aptitud
├── plantillas/      # AGENTS.md, opencode.jsonc por clasificación; plantilla de proyecto nuevo
├── instalar/        # script de instalación del marco común para equipos no gestionados
└── CHANGELOG.md
```

| Pieza | Mecanismo | Notas |
|---|---|---|
| Políticas y proveedores de la organización | Configuración de sistema, si la organización gestiona los equipos | Única forma de que no se puedan saltar |
| Asignación de modelos por rol | Perfil de organización o plantilla global | Ver 7.3 |
| Skills comunes | Catálogo HTTP con `index.json`, referenciado en `skills` | Se actualizan sin tocar los equipos |
| Normas comunes | URL en `instructions` | Se descargan al cargar la configuración (timeout de 5 s; si falla, se usa la última copia o se omite) |
| Agentes y comandos | Script de instalación en `~/.config/opencode/` o plugin común | Verificar en piloto la opción más robusta |
| Plantillas de repositorio | PR automatizada (campaña A7) | Una por clasificación |

---

## 10. Integración con el pipeline

Uso desatendido (nivel N3) para revisar PR:

```bash
opencode run --standalone --agent revisor --format json \
  "Revisa el cambio de esta PR frente a la rama principal"
```

- El pipeline usa **siempre acceso de la organización** (on-premise o corporativo), nunca credenciales personales. Si la organización no tiene modelos aptos para revisión, N3 se limita a las comprobaciones deterministas.
- El modelo del pipeline debe estar permitido para la clasificación del repositorio.
- El agente del pipeline **no debe tener reglas `ask`**: solo `allow` o `deny`.
- **No usar `--auto`** salvo con un agente de reglas cerradas: aprueba todo lo que no esté denegado.
- El resultado se publica como comentario en la PR. Al principio **informa, no bloquea**.

---

## 11. Gobernanza

| Rol | Responsabilidad |
|---|---|
| **Responsables del marco** | Marco común (`marco-comun`), banco de pruebas y tabla de aptitud, plantillas |
| **Plataforma de cada organización** | Perfil de organización: proveedores, asignación de modelos, gestión de equipos |
| **Seguridad / DPD de cada organización** | Matriz de clasificación × tipo de acceso, políticas, condiciones de las cuentas personales |
| **Referentes por equipo** | `AGENTS.md`, clasificación de sus repositorios, propuestas de skills y comandos |
| **Personas** | Uso según el marco y la matriz; declarar el tipo de acceso que usan |

### Métricas

| Métrica | Para qué |
|---|---|
| Repositorios con contrato mínimo completo | Adopción real |
| PR con asistencia del agente / total | Uso |
| Tasa de aceptación de PR asistidas, **por modelo y por tipo de acceso** | Calidad; decide niveles de autonomía y actualiza la tabla de aptitud |
| Retrabajo tras la revisión | Calidad |
| Defectos escapados en cambios asistidos frente a no asistidos | Riesgo |
| Coste por modelo, cuando se conoce | Gasto |
| Bloqueos de políticas por tipo | Fricción o intentos de uso indebido |

---

## 12. Adopción por fases

| Fase | Qué se hace | Criterio para avanzar |
|---|---|---|
| **0. Base** | Marco común mínimo (revisor, `/tarea`, `/revisar`, plantillas), banco de pruebas inicial, matriz de accesos por organización | Banco ejecutado sobre los modelos disponibles; matriz firmada |
| **1. Piloto** | 2–3 equipos con **tipos de acceso distintos**, niveles N0–N1 | Plantillas ajustadas; asignación de modelos verificada (7.3) |
| **2. Extensión** | Resto de equipos y organizaciones; plantillas por PR automatizada | ≥ 80 % de repositorios con contrato mínimo |
| **3. Autonomía** | N2 según métricas y aptitud; N3 donde la organización tenga acceso propio | Tasa de aceptación sostenida |

---

## 13. Checklists

**Marco común**
- [ ] Agentes y comandos sin modelos fijados
- [ ] Banco de pruebas con umbrales por rol y tabla de aptitud publicada
- [ ] Plantillas de repositorio por clasificación

**Organización**
- [ ] Matriz clasificación × tipo de acceso firmada por Seguridad y DPD
- [ ] Proveedores corporativos y on-premise con identificador propio (`corp-…`, `onprem-…`)
- [ ] Asignación de modelos por rol publicada (perfil o plantilla global)
- [ ] Si gestiona equipos: configuración de sistema desplegada y versión mínima fijada

**Repositorio**
- [ ] `AGENTS.md` con clasificación, comandos exactos, estructura, convenciones y límites
- [ ] Comando de verificación único y en verde
- [ ] `opencode.jsonc` con permisos y, si es confidencial o restringido, política de proveedores
- [ ] Sin secretos ni datos reales en el espacio de trabajo

**Persona**
- [ ] Modelos asignados a cada rol según lo disponible
- [ ] `opencode debug config` muestra el marco común y, si existe, el perfil de organización
- [ ] Conoce qué tipos de acceso puede usar en cada repositorio

---

## 14. Información necesaria para implantar el marco

Este documento define el marco; no toma decisiones por ninguna organización. Para implantarlo, cada organización tiene que reunir esta información. Sin ella, el marco se puede adoptar en sus piezas deterministas (plantillas, comando de verificación, flujo), pero no configurar los modelos ni los controles.

| Información | Para qué se necesita | Quién suele aportarla |
|---|---|---|
| Modelos disponibles, por qué vía y para quién | Asignar modelos a roles (7.3) | Plataforma |
| Resultado del banco de pruebas sobre esos modelos | Saber qué roles y niveles cubre cada uno (7.2) | Responsables del marco |
| Matriz clasificación × tipo de acceso aprobada | Saber qué accesos admite cada repositorio (7.5) | Seguridad y DPD |
| Clasificación de cada repositorio | Aplicar la matriz | Equipos |
| Si la organización gestiona los equipos | Saber qué controles son bloqueo y cuáles acuerdo (2) | Plataforma |
| Servidores MCP y plugins admitidos | Lista permitida (8) | Seguridad |
| Versión mínima de OpenCode | Algunas políticas no las aplican versiones antiguas | Plataforma |

**Comprobaciones técnicas para el piloto de implantación**
- Si una asignación parcial de modelo en la configuración de la persona se combina con el agente común (7.3), o hay que usar variables de entorno.
- Qué mecanismo distribuye mejor agentes y comandos comunes: script de instalación o plugin.
- Si las llamadas con suscripción personal pasan por el gancho `context` de los plugins (8).

---

### Fuentes (OpenCode, consultadas en diciembre de 2026)

- Migración de V1 a V2: https://opencode.ai/docs/migrate-v1/
- Agentes: https://opencode.ai/docs/agents/
- Permisos: https://opencode.ai/docs/permissions/
- Políticas: https://opencode.ai/docs/policies/
- Empresa: https://opencode.ai/docs/enterprise/
- Configuración: https://opencode.ai/docs/config/
- Instrucciones (AGENTS.md): https://opencode.ai/docs/instructions/
- Comandos: https://opencode.ai/docs/commands/
- Skills: https://opencode.ai/docs/skills/
- Servidores MCP: https://opencode.ai/docs/mcp-servers
- Proveedores: https://opencode.ai/docs/providers/
- CLI: https://opencode.ai/docs/cli/commands/
- Plugins de servidor: https://opencode.ai/docs/build/plugins/server/
