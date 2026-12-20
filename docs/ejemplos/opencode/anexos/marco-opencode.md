# Anexo: configuración del marco común con OpenCode

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Todo el anexo: configuración, comandos, rutas y detalles de OpenCode 2 consultados en diciembre de 2026 | Instantánea de referencia; verificar antes de usar |

> [!WARNING]
> Instantánea de la configuración de OpenCode consultada en diciembre de 2026. Las claves, comandos, rutas y capacidades pueden haber cambiado: verifica la documentación y la configuración antes de reutilizarlos. Los nombres de repositorios, dominios y proveedores son ficticios.
> Redactado para **OpenCode 2**. La configuración de OpenCode 1 (`permission`, `bash`, `agent`, `mcp` sin `servers`) sigue cargando, pero no debe usarse en piezas nuevas. Comprueba siempre la configuración efectiva con `opencode debug config`.

El diseño estable del marco está en el [documento principal](../marco.md). Cada apartado de este anexo implementa el apartado de igual nombre de ese documento y solo contiene lo que depende de la versión de OpenCode.

Las rutas de decisiones y especificaciones que aparecen en los ejemplos siguientes son ilustrativas y opcionales. Adáptalas a la organización del proyecto o elimínalas si no se mantiene ese tipo de documentación.

---

## Capas y precedencia

| Capa | Dónde vive en OpenCode |
|---|---|
| **Marco común** | Repositorio central `marco-comun`, instalado en la configuración global o mediante un plugin común |
| **Organización** | Configuración de sistema: `/etc/opencode/opencode.json` (Linux), `/Library/Application Support/opencode/opencode.json` o preferencias MDM (macOS), `%ProgramData%\opencode\opencode.json` (Windows) |
| **Repositorio** | `AGENTS.md`, `opencode.jsonc`, `.opencode/` |
| **Persona** | `~/.config/opencode/` |

Reglas de precedencia:

- En configuración normal gana la más cercana (repositorio sobre global), pero la **configuración de sistema gana a todas**.
- Las **`policies` invierten el orden**: la más amplia gana y solo restringen, nunca conceden. Un repositorio puede restringir proveedores; no puede habilitar uno que la organización deniega.
- En `permissions` gana la **última regla que coincide**: primero las generales, después las excepciones.
- Sin configuración de sistema, las políticas del repositorio siguen aplicándose, pero la persona puede editar su copia.

## Contrato mínimo

| Elemento del contrato | En OpenCode |
|---|---|
| Instrucciones del proyecto | `AGENTS.md` en la raíz ([plantilla](../../../plantillas/instrucciones-proyecto.md)); `AGENTS.md` anidados en los módulos |
| Configuración del agente | `opencode.jsonc` en la raíz |
| Skills y comandos propios | `.opencode/skills/`, `.opencode/commands/` |
| Decisiones que el agente debe cargar | `instructions` en `opencode.jsonc` |

Ejemplo de `opencode.jsonc` del repositorio:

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

## Agentes y comandos

OpenCode trae **build** (principal, edita), **plan** (principal, no edita), **general** y **explore** (subagentes). El marco los usa para los roles de implementación, planificación y exploración, y añade `revisor`, `tests`, `seguridad` y `lector` en `marco-comun/agents/`. Un subagente sin `model` usa el modelo de la sesión que lo lanza.

> [!WARNING]
> El agente `explore` incluido permite acciones web por defecto. Para leer contenido no confiable, usa `lector`.

Ejemplo: `marco-comun/agents/revisor.md`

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

Los comandos se publican en `marco-comun/commands/`, uno por fichero. Agente que usa cada uno: `/tarea`, `/verificar`, `/pr` y `/arranque` con `build`; `/especificar` y `/plan` con `plan`; `/revisar` con `revisor`; `/tests` con `tests`.

Ejemplo: `marco-comun/commands/revisar.md`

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

Ejemplo: `marco-comun/commands/arranque.md`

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

## Flujo y niveles de autonomía

| Paso del flujo | Agente en OpenCode |
|---|---|
| Especificar | Persona, con `/especificar` (`plan`) |
| Explorar | `plan` o `explore` |
| Planificar | `plan` |
| Implementar y verificar | `build` |
| Revisar | `revisor` |
| Preparar la PR | `build` (`/pr`) |

| Nivel | Permisos en OpenCode |
|---|---|
| **N0 · Consulta** | Solo lectura: agente `plan` |
| **N1 · Asistido** | Comandos en `ask`, salvo los del repositorio |
| **N2 · Tarea acotada** | Comandos del repositorio en `allow`; `steps` limitados |
| **N3 · Desatendido** | Sin reglas `ask`: solo `allow` o `deny` |

## Modelos y proveedores

Asignación de modelos a roles en la configuración global (`~/.config/opencode/opencode.jsonc`) o en la plantilla que publica la organización:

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

Verifica en el piloto que una entrada parcial (solo `model`) se combina con la definición completa del agente común en lugar de sustituirla. Si no se combina, publica los agentes comunes en JSON con el modelo como variable de entorno (`"model": "{env:OC_MODELO_REVISION}"`) y que cada persona u organización defina esas variables.

Los accesos corporativos y propios se definen como proveedores con identificador propio (`corp-…`, `onprem-…`); los accesos personales usan los identificadores estándar del proveedor. Repositorio confidencial, en su `opencode.jsonc`:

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

Definición de un proveedor corporativo o propio, en la capa de organización o en la plantilla global:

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

Ajusta `models` al esquema publicado (`https://opencode.ai/config.json`). Los parámetros de muestreo se fijan en **variantes del modelo**, no en el agente. Los modelos servidos con vLLM pueden aparecer con las herramientas desactivadas hasta configurarlos.

## Políticas de seguridad

Política base, en la capa de organización cuando existe; si no, en la plantilla global y en el `opencode.jsonc` de cada repositorio:

```jsonc
{
  "policies": [
    // Nunca, en ningún repositorio
    { "action": "tool.use", "resource": "read:*.env",              "effect": "deny" },
    { "action": "tool.use", "resource": "read:*.env.*",            "effect": "deny" },
    { "action": "tool.use", "resource": "shell:git push -f*",      "effect": "deny" },
    { "action": "tool.use", "resource": "shell:git push * -f*",    "effect": "deny" },
    { "action": "tool.use", "resource": "shell:git push *--force*", "effect": "deny" }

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
- La lectura de `.env` es `ask` por defecto; el marco la **deniega**. Con la exclusión anterior, `.env.example` también queda bloqueado: si un repositorio lo necesita, documenta la plantilla en `AGENTS.md`.
- Las políticas se aplican después de los permisos y de las aprobaciones guardadas, y no preguntan: lo que coincide queda bloqueado.
- **Los patrones de `git push` comparan texto.** `*` admite cualquier carácter, también espacios, así que un patrón como `*-f*` bloquearía también `git push origin feature-flags` o `--follow-tags`. Los tres patrones anteriores bloquean `-f`, `-fu` y `--force` (incluido `--force-with-lease`) en cualquier posición, pero no cubren todas las formas de forzar: `-uf`, la referencia con `+` (`git push origin +main`) o `git -C <ruta> push`. Con `shell` en `ask`, esos casos piden aprobación. La garantía es la **protección de la rama principal en el servidor**, que rechaza pushes forzados venga de donde venga.
- Donde la organización gestiona los equipos: revisa el bloqueo de los dominios de acceso remoto (túneles) que indica la documentación de empresa de OpenCode y fija una versión mínima.
- Los plugins de servidor tienen un gancho (`context`) que puede modificar la petición justo antes de enviarla al modelo. Permite seudonimizar **dentro del cliente**, la única opción en tránsito cuando no hay pasarela (por ejemplo, con clave de API personal).

| Control del marco | Cómo en OpenCode |
|---|---|
| Canales de salida del agente que edita | En `build`: `webfetch` y `websearch` en `ask`; `shell` de `curl *`, `wget *`, `git push *` en `ask` |
| Cuarentena del contenido no confiable | Subagente `lector`: solo `read`, `grep`, `glob`, `webfetch`; `edit` y `shell` denegados |
| Lista permitida de MCP | `policies` con `mcp.use`. Denegar con `permissions` las herramientas de escritura de cada servidor (`<servidor>_<herramienta>`) en los agentes que no las necesitan |
| Lista permitida de plugins y skills | `policies` con `plugin.use` y `skill.use`. Skills solo del catálogo del marco y del propio repositorio |
| Responsables de las instrucciones | `AGENTS.md`, `opencode.jsonc` y `.opencode/` en el fichero de propietarios del código, con revisión obligatoria |
| Comandos fuera de los permisos | Bloques `` !`…` `` de los comandos: solo lectura y de confianza |
| Trazas | Conservar el registro de llamadas a herramientas de las sesiones en N2 y N3 |

Reglas para `build`, en el `opencode.jsonc` del repositorio o en la plantilla del marco:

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

## Distribución

| Pieza | Mecanismo | Notas |
|---|---|---|
| Políticas y proveedores de la organización | Configuración de sistema, si la organización gestiona los equipos | Única forma de que no se puedan saltar |
| Asignación de modelos por rol | Capa de organización o plantilla global | Ver [modelos y proveedores](#modelos-y-proveedores) |
| Skills comunes | Catálogo HTTP con `index.json`, referenciado en `skills` | Se actualizan sin tocar los equipos |
| Normas comunes | URL en `instructions` | Se descargan al cargar la configuración (5 s de espera; si falla, se usa la última copia o se omite) |
| Agentes y comandos | Script de instalación en `~/.config/opencode/` o plugin común | Verificar en el piloto la opción más robusta |
| Plantillas de repositorio | PR automatizada (campaña A7) | Una por clasificación |

## Pipeline

Revisión desatendida (N3) de una PR:

```bash
opencode run --standalone --agent revisor --format json \
  "Revisa el cambio de esta PR frente a la rama principal"
```

- **No uses `--auto`** salvo con un agente de reglas cerradas: aprueba todo lo que no esté denegado.
- El mismo mecanismo ejecuta las tareas del [banco de pruebas](../../../validacion/banco-pruebas.md) con `--model <proveedor>/<modelo>`.

## Listas de comprobación

**Marco común**
- [ ] Agentes y comandos sin modelos fijados
- [ ] Banco de pruebas con umbrales por rol y tabla de aptitud publicada
- [ ] Plantillas de repositorio por clasificación

**Organización**
- [ ] Matriz de clasificación y tipo de acceso aprobada por Seguridad y protección de datos
- [ ] Proveedores corporativos y propios con identificador propio (`corp-…`, `onprem-…`)
- [ ] Asignación de modelos por rol publicada (capa de organización o plantilla global)
- [ ] Si gestiona equipos: configuración de sistema desplegada y versión mínima fijada

**Repositorio**
- [ ] `AGENTS.md` con clasificación, comandos exactos, estructura, convenciones y límites
- [ ] Comando de verificación único y en verde
- [ ] `opencode.jsonc` con permisos y, si es confidencial o restringido, política de proveedores
- [ ] Rama principal protegida en el servidor contra pushes forzados
- [ ] Sin secretos ni datos reales en el espacio de trabajo

**Persona**
- [ ] Modelos asignados a cada rol según lo disponible
- [ ] `opencode debug config` muestra el marco común y, si existe, la capa de organización
- [ ] Conoce qué tipos de acceso puede usar en cada repositorio

## Comprobaciones para el piloto

- Si una asignación parcial de modelo en la configuración de la persona se combina con el agente común o hay que usar variables de entorno.
- Qué mecanismo distribuye mejor agentes y comandos comunes: script de instalación o plugin.
- Si las llamadas con suscripción personal pasan por el gancho `context` de los plugins.
- Qué versión mínima de OpenCode aplica todas las políticas usadas.

## Fuentes (OpenCode, consultadas en diciembre de 2026)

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
