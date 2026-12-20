# Ejemplo: guía de uso del entorno de trabajo con OpenCode

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Comandos, rutas e instalación de OpenCode 2 (pasos 1, 3, 4, 6 y sección 9). Los pasos y el orden son estables | Sin validar en un caso real |

> **Ejemplo de aplicación**, complemento del [marco con OpenCode](marco.md). Para quien desarrolla. Explica, paso a paso, cómo dejar tu equipo listo para trabajar con agentes según el **marco común de desarrollo** ([marco](marco.md)), cómo empezar en un repositorio existente y cómo arrancar un proyecto desde cero.
> Redactada para **OpenCode 2** (diciembre de 2026). Si algo no coincide con lo que ves, comprueba tu versión y consulta el marco.

---

## 0. Antes de empezar: identifica tu situación

El acceso a modelos no es igual para todo el mundo. Lo que tienes que hacer depende de tu situación:

| Situación | Cómo la reconoces | Qué cambia en esta guía |
|---|---|---|
| **A. Equipo gestionado** | Tu organización instala la configuración de OpenCode en tu equipo (aparece en `opencode debug config` como configuración de sistema) | Proveedores, políticas y modelos por rol ya vienen dados. Te saltas buena parte de los pasos 3 a 5 |
| **B. La organización ofrece modelos, pero no gestiona tu equipo** | Te dan acceso a modelos (on-premise o corporativos) y una plantilla de configuración | Instalas tú la plantilla y conectas los accesos que te den |
| **C. Solo accesos personales** | Usas tu propia clave de API o tu suscripción | Configuras todo tú y aplicas el endurecimiento para cuentas personales |
| **D. Sin acceso a modelos aptos** | No tienes ningún modelo que aparezca en la tabla de aptitud del marco | Usas las piezas que no dependen del modelo: plantillas, comando de verificación y flujo de trabajo |

Antes de seguir, averigua también:
- **La clasificación de los repositorios** en los que vas a trabajar (público, interno general, confidencial, restringido).
- **Qué tipos de acceso admite cada clasificación** en tu organización ([matriz del marco](marco.md#7-clasificación-acceso-y-seguridad)).

Si trabajas con una cuenta personal en un repositorio cuya clasificación no la admite, no conectes ese acceso para ese repositorio.

Los perfiles de ejemplo muestran cómo cambia esto según el contexto: [personal](../../perfiles/personal.md), [empresa privada](../../perfiles/empresa.md) y [AGE](../../perfiles/age.md). Por ejemplo, en el perfil AGE la clasificación sale de la categoría ENS del sistema y las cuentas personales solo se admiten para consultas abstraídas, sin código ni datos del sistema.

---

## 1. Instalar OpenCode

| Sistema | Cómo |
|---|---|
| macOS y Linux | `curl -fsSL https://opencode.ai/v2/install \| bash` (también hay paquetes de Homebrew, npm, Bun, pnpm, AUR y mise) |
| Windows | Descargar el CLI independiente (zip) desde la documentación oficial; los gestores de paquetes de Windows no están soportados |

- Si tenías **OpenCode 1** instalado con un gestor de paquetes, desinstálalo antes: el instalador de la versión 2 sustituye el binario y no conviven.
- Con **mise**, hace falta mise 2026.10.9 o posterior; con versiones anteriores se instala OpenCode 1.
- En situación A, usa la versión que indique tu organización (algunas políticas no las aplican versiones antiguas).

---

## 2. Preparar el equipo antes de conectar ningún modelo

Es el control que funciona con cualquier cuenta: **lo que no está en tu espacio de trabajo, el agente no lo puede enviar.**

- [ ] **Una carpeta de trabajo para los repositorios.** Abre OpenCode siempre dentro de un repositorio, nunca en tu carpeta personal.
- [ ] **Secretos fuera de los ficheros del proyecto.** Usa el gestor de secretos de tu organización o variables de entorno de la sesión. Si un repositorio necesita un `.env`, que no tenga valores reales de producción.
- [ ] **Escáner de secretos antes de cada commit** (gancho de pre-commit con la herramienta que indique tu organización).
- [ ] **Datos de prueba sintéticos.** Nada de volcados de producción, logs con datos de clientes ni ficheros con datos personales en el repositorio o en carpetas cercanas.
- [ ] **Sin repositorios restringidos o confidenciales mezclados** en la misma carpeta de trabajo que uses con accesos personales.

---

## 3. Conectar el acceso a los modelos

### Proveedores estándar (claves de API o suscripciones)

En el cliente de terminal:

```
/connect          # elige proveedor y método de autenticación
/models           # elige modelo
```

O desde la línea de comandos:

```bash
opencode auth login                       # selector de proveedor
opencode auth login <proveedor> --method key
opencode auth list                        # cuentas conectadas
opencode auth switch <proveedor> <cuenta> # cambiar de cuenta (p. ej. trabajo / personal)
opencode auth logout <proveedor> <cuenta>
```

Las claves y los tokens se guardan en la base de datos local de OpenCode (`opencode debug paths db` muestra dónde). No edites ese fichero a mano.

Puedes tener **varias cuentas del mismo proveedor** (por ejemplo, una corporativa y otra personal). Comprueba siempre cuál está activa antes de trabajar en un repositorio con clasificación restringida.

### Proveedores de la organización (on-premise o corporativos)

En situaciones A y B, la organización define sus proveedores con identificador propio (`onprem-…`, `corp-…`) en la configuración que te da. Normalmente solo tienes que aportar la credencial como variable de entorno.

En OpenCode 2 los modelos los llama un **servidor en segundo plano**, así que la variable tiene que estar en ese servidor, no solo en tu terminal:

```bash
opencode service set env ONPREM_LLM_KEY <valor>
opencode service unset env ONPREM_LLM_KEY
```

Cambiar una variable detiene el servidor; se vuelve a arrancar al abrir OpenCode.

### Si usas accesos personales (situación C)

Comprueba antes que tu organización los admite para ese repositorio.

Aplica el endurecimiento de la ficha de anonimización ([anonimizacion](../../fichas/anonimizacion.md)):
- Desactiva el uso de tus conversaciones para entrenamiento y la memoria en la cuenta del proveedor, si lo permite.
- Con **clave de API personal**, si tu organización ofrece seudonimización en cliente (plugin) o un proxy local, actívalo.
- Con **suscripción personal**, la llamada va directa al proveedor: limítate a lo que permita la matriz (normalmente consulta, nivel N0) y extrema la higiene del paso 2.

---

## 4. Instalar el marco común

El marco común son los agentes (`revisor`, `tests`, `seguridad`), los comandos (`/tarea`, `/plan`, `/verificar`, `/revisar`, `/tests`, `/pr`, `/arranque`), las skills y las normas comunes, publicados en el repositorio `marco-comun`.

| Situación | Cómo se instala |
|---|---|
| A | Ya viene instalado. No hagas nada |
| B y C | Con el script de instalación de `marco-comun` (o el plugin común, según publique la organización). Copia agentes y comandos en `~/.config/opencode/` y añade el catálogo de skills y las normas a tu configuración global |

Comprueba que están disponibles:

```bash
opencode debug agents     # deben aparecer revisor, tests y seguridad
```

En el cliente, escribe `/` y comprueba que aparecen los comandos del marco.

---

## 5. Asignar modelos a cada rol

Los agentes del marco no traen modelo fijado. Asigna a cada rol el mejor modelo que tengas **entre los que la tabla de aptitud considera aptos** para ese rol.

En situación A ya está hecho. En B y C, en `~/.config/opencode/opencode.jsonc`:

```jsonc
{
  "model": "<proveedor>/<modelo-implementacion>",
  "agents": {
    "plan":      { "model": "<proveedor>/<modelo-razonamiento>" },
    "seguridad": { "model": "<proveedor>/<modelo-razonamiento>" },
    "revisor":   { "model": "<otro-proveedor-o-modelo>/<modelo-revision>" },
    "explore":   { "model": "<proveedor>/<modelo-ligero>" }
  }
}
```

- Si tienes un solo modelo apto, déjalo en todos los roles: el revisor trabaja igualmente en una sesión limpia.
- Si tu organización publica los agentes con el modelo como variable de entorno, define esas variables con `opencode service set env` en lugar de editar el fichero.

### Ajustes personales recomendados

```jsonc
{
  "default_agent": "plan",   // empezar cada sesión sin editar; cambiar a build cuando haya plan
  "update": "notify"         // avisar de versiones nuevas sin instalarlas solo
}
```

Empezar en `plan` evita que la primera instrucción ambigua acabe en cambios en el código.

---

## 6. Comprobar que todo está bien

| Comprobación | Cómo | Qué esperar |
|---|---|---|
| Fuentes de configuración | `opencode debug config` | Tu configuración global, la del repositorio y, en situación A, la de sistema |
| Agentes | `opencode debug agents` | Los del marco, con sus permisos |
| Modelos | `/models` | Solo los que puedes usar; en un repositorio confidencial, solo los admitidos |
| Secretos protegidos | En un repositorio de prueba, pide al agente que lea `.env` | Lo rechaza |
| Salida del repositorio | Pide al agente que lea un fichero fuera del repositorio | Te pregunta antes |
| Marco común | Ejecuta `/plan explica la estructura de este repositorio` | Responde sin editar nada |

Si algo falla, consulta la sección 9.

---

## 7. Trabajar en un repositorio existente

1. **Comprueba el contrato mínimo** del marco:
   - `AGENTS.md` en la raíz, con la clasificación del repositorio;
   - un comando único de verificación que pasa en verde;
   - `opencode.jsonc` con los permisos de los comandos del proyecto y, si es confidencial o restringido, la política de proveedores.
2. **Si falta algo, esa es la primera tarea.** Pide al agente `plan` que proponga el `AGENTS.md` a partir del código y de la documentación, revísalo tú y súbelo en una PR propia. Sin comando de verificación, trabaja en nivel N0–N1.
3. **Elige un acceso permitido** para la clasificación del repositorio (`opencode auth switch` si tienes varias cuentas).
4. **Trabaja con el flujo del marco:**

```
/plan <qué quieres conseguir>      # explorar y acordar un plan
/tarea <tarea o id de la incidencia>  # implementar, comprobar y revisar
/revisar                           # segunda revisión, si hace falta
/pr                                # descripción de la PR con evidencias
```

5. **Tú fusionas.** Revisa la PR como revisarías la de una compañera.

**Cuidado con lo que lee el agente.** Una incidencia, una página web o la respuesta de un servidor MCP pueden contener instrucciones ocultas. Si la tarea parte de contenido externo, pide primero al subagente `lector` que lo resuma, y revisa siempre el diff, no la explicación del agente. Si el agente propone añadir una dependencia nueva, compruébala antes de aceptarla.

---

## 8. Empezar un proyecto desde cero

En un proyecto nuevo no hay código, tests ni convenciones que guíen al agente. **El primer entregable no es la funcionalidad, sino lo que permite comprobarla.**

| # | Paso | Con qué | Qué sale | Quién decide |
|---|---|---|---|---|
| 1 | **Crear el repositorio** a partir de la plantilla de proyecto nuevo del marco | Plantilla de `marco-comun` | `AGENTS.md` inicial con la clasificación, `opencode.jsonc`, `docs/` | Tú |
| 2 | **Analizar**: requisitos, alternativas técnicas, restricciones | `/plan` | Notas de análisis | Tú |
| 3 | **Especificar y decidir**: criterios de aceptación y, si conviene, especificación y decisiones de arquitectura | `/plan` + redacción | Criterios en el formato adecuado al proyecto; por ejemplo, `docs/especificacion.md` y `docs/decisiones/` | **Tú escribes o revisas los criterios de aceptación** |
| 4 | **Arrancar**: esqueleto mínimo que funcione de punta a punta, comando de verificación, tests de aceptación a partir de los criterios y `AGENTS.md` completo | `/arranque` | Proyecto con comprobación automática real | Tú revisas que los tests de aceptación reflejan los criterios |
| 5 | **Desarrollar por incrementos** | `/tarea` por funcionalidad | PR pequeñas y comprobadas | Tú fusionas |
| 6 | **Mantener el contexto** | Al cerrar cada decisión nueva | `AGENTS.md` y, si el proyecto registra decisiones, su documentación actualizada | Tú |

Por qué el paso 3 es tuyo: si el agente escribe a la vez el código y los tests que lo validan, ambos pueden compartir el mismo error de interpretación. Los criterios de aceptación fijados por una persona son el juez independiente que en un proyecto existente aportan los tests previos.

Hasta que el paso 4 no esté terminado, trabaja en nivel N0–N1. A partir de ahí, el proyecto se trata como cualquier repositorio existente.

---

## 9. Problemas frecuentes

| Síntoma | Causa probable | Qué hacer |
|---|---|---|
| No aparece un modelo en `/models` | Una política de la organización o del repositorio deniega ese proveedor | Es intencionado: usa un acceso permitido para esa clasificación |
| El proveedor de la organización no funciona | La variable de la credencial está en tu terminal, no en el servidor | `opencode service set env <VARIABLE> <valor>` |
| Trabajo con la cuenta equivocada | Varias cuentas del mismo proveedor; la última conectada es la activa | `opencode auth list` y `opencode auth switch` |
| El agente pregunta antes de cada comando | El repositorio no declara sus comandos | Añadir los comandos del proyecto a `permissions` en `opencode.jsonc` (PR al repositorio) |
| No aparecen los agentes o comandos del marco | No se instaló el marco común o se instaló en otra ruta | Repetir el paso 4 y comprobar con `opencode debug agents` |
| Una skill no se usa nunca | Le falta `description` o es poco concreta | Las skills sin descripción no se ofrecen al modelo |
| Avisos de configuración antigua | Ficheros con formato de OpenCode 1 (`permission`, `bash`, `agent`) | Migrarlos al formato de OpenCode 2 o usar las plantillas del marco |
| El agente se para a mitad de una tarea larga | Llegó al límite de pasos del agente | Es intencionado: revisa el resumen y continúa con una instrucción nueva |

---

## 10. Resumen

- [ ] Sé mi situación (A, B, C o D) y la clasificación de mis repositorios
- [ ] OpenCode 2 instalado
- [ ] Equipo preparado: sin secretos ni datos reales en el espacio de trabajo, escáner de secretos activo
- [ ] Accesos conectados, solo los permitidos para mis repositorios
- [ ] Marco común instalado
- [ ] Modelos asignados a cada rol
- [ ] Comprobaciones del paso 6 superadas

---

### Fuentes (OpenCode, consultadas en diciembre de 2026)

- Introducción e instalación: https://opencode.ai/docs
- Proveedores en el CLI (`/connect`, `opencode auth`, variables en el servidor): https://opencode.ai/docs/cli/providers/
- Comandos del CLI: https://opencode.ai/docs/cli/commands/
- Configuración: https://opencode.ai/docs/config/
- Migración de V1 a V2: https://opencode.ai/docs/migrate-v1/
