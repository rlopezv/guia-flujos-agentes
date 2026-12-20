# Arquitectura de un agente implementado

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Ninguno. Las rutas y los nombres de cada herramienta están en el [anexo de correspondencias](anexos/correspondencias-herramientas.md) | Sin validar en un caso real |

Las páginas anteriores describen qué piezas tiene un flujo y cómo se combinan. Esta explica cómo quedan esas piezas cuando el agente se construye de verdad: qué componente hace cada cosa, quién lo activa, dónde debe vivir cada regla, qué contrato tiene un agente y cómo se organizan sus ficheros. No añade códigos: relaciona los que ya existen. Está pensada para quien pasa de la [ficha de flujo](08-plantilla.md) a la implementación.

## Definición, ejecución y sesión

Tres cosas distintas se llaman a menudo «el agente»:

| Concepto | Qué es | Dura | Qué la limita | Elementos |
|---|---|---|---|---|
| **Definición** | Fichero versionado con rol, instrucciones, herramientas, permisos, modelo o rol de modelo y límites | Hasta que se cambia o se retira | Permisos y políticas de la organización | `M2` `H1` `G1` |
| **Ejecución** | Una invocación concreta de la definición con un objetivo | Desde que arranca hasta que termina, se bloquea o alcanza un límite | Pasos, presupuesto, tiempo y criterio de terminado | `M3` `G4` |
| **Sesión** | El contexto acumulado en una o varias ejecuciones: conversación, resultados de herramientas, plan | Hasta que se cierra; puede compactarse o reanudarse | Ventana de contexto | `C1` `C2` `C4` |

La memoria persistente (C3) vive fuera de la sesión y la sobrevive. Por eso tiene sus propias reglas de qué se guarda y cuándo se borra.

Ciclo de vida de una definición: se escribe, se revisa como código sensible ([seguridad](10-seguridad.md#controles)), se evalúa con *evals* (G2), se distribuye, se ejecuta, se observa (G3) y se retira cuando deja de usarse. Un cambio en la definición, en el modelo o en una herramienta vuelve a pasar por las *evals*.

## Componentes

| Componente | Qué es | Quién lo activa | ¿Determinista? | Elementos |
|---|---|---|---|---|
| **Modelo** | Genera texto y decide qué herramienta llamar | El *harness* | No | `M1` |
| ***Harness*** | El programa que ejecuta el bucle: monta el contexto, llama al modelo, ejecuta herramientas, aplica permisos y *hooks*, guarda la sesión | Una persona o un disparador | Su código sí; lo que hace el modelo dentro, no | `M3` `G1` `O3` |
| **Instrucciones** | Texto que se carga siempre: rol, objetivo, criterios y límites, del agente y del proyecto | El *harness*, al arrancar | — | `M2` |
| **Herramienta** | Función con nombre, descripción y parámetros | El modelo solicita la llamada; el *harness* la ejecuta | La ejecución sí; la decisión de llamarla, no | `H1` `H3` |
| **Servidor MCP** | Servicio que expone herramientas, recursos o instrucciones mediante un protocolo estándar | El modelo elige una herramienta expuesta; el cliente MCP del *harness* llama al servidor | La ejecución sí; la decisión de llamarla, no | `H2` |
| ***Skill*** | Procedimiento con instrucciones y, opcionalmente, scripts, plantillas y referencias. Solo se carga entero cuando hace falta | El modelo, por su descripción, o la persona | Las instrucciones no; sus scripts, sí | `S1` `S3` |
| **Script** | Código que hace una parte del trabajo de forma exacta y repetible | El modelo (como herramienta), un comando o un *hook* | Sí | `H3` |
| **Comando** | Punto de entrada que lanza la persona con instrucciones fijas; puede ejecutar scripts antes de pasar el resultado al modelo | La persona | La parte que ejecuta scripts, sí | `M2` `O3` |
| ***Hook*** | Código que el *harness* ejecuta ante un evento: antes o después de una herramienta, al terminar, al compactar | El *harness*, siempre | Sí | `O2` |
| **Subagente** | Otra definición que trabaja en su propio contexto y devuelve un resultado | El modelo, al delegar, o la persona | No | `O1` |
| ***Plugin*** | Unidad de distribución que puede agrupar *skills*, agentes, *hooks*, servidores MCP o código que reacciona a eventos | Quien lo instala o la administración | Depende de lo que contiene | `G1` (cadena de suministro) |
| **Adaptador** | Pieza que traduce entre el *harness* y algo externo: un proveedor de modelos (pasarela), una API sin MCP o el formato de otra herramienta | Se configura; actúa en cada llamada | Sí | `H1` `H2` `M1` |

La columna «Quién lo activa» es la que importa para el diseño. Lo que activa el modelo puede no ocurrir. Lo que activa el *harness* ocurre siempre.

## Dónde vive la lógica: modelo, script o *hook*

**El modelo decide qué hacer y cuándo; el script decide cómo y garantiza el resultado.** Cada regla del flujo va en el sitio más determinista que pueda cumplirla:

| Si la regla… | Va en… | Ejemplo |
|---|---|---|
| Debe cumplirse siempre, aunque el modelo no colabore | Un *hook* o un control fuera del agente | Bloquear `git push` a la rama principal; seudonimizar antes de enviar al modelo |
| Exige exactitud o se repite igual en cada ejecución | Un script, dentro de una *skill* o de un comando | Calcular una métrica, validar un formato, extraer campos, comparar con lo ya visto |
| Es un procedimiento que la persona inicia siempre igual | Un comando que ejecuta los scripts y deja al modelo la interpretación | `/verificar`: ejecuta las pruebas y pide al modelo que explique los fallos |
| Es un procedimiento que el modelo debe saber cuándo usar | Una *skill* con una descripción precisa | Preparar el informe trimestral con la plantilla y las fórmulas de la organización |
| Requiere criterio sobre contenido no estructurado | El modelo, con instrucciones que explican el porqué | Decidir si una incidencia es urgente a partir del texto del cliente |

Un script como comprobador convierte una comprobación por rúbrica en una ejecutable, y eso sube el techo de autonomía del flujo ([comprobación y autonomía](07-arquetipos.md#comprobación-y-autonomía)). Los casos de [A10](../aplicaciones/analisis-exploratorio-datos.md) y [A8](../aplicaciones/vigilancia-alerta.md) siguen esta regla: el cálculo y la comparación con lo ya visto están en scripts; el modelo interpreta y redacta.

El script no elimina el no determinismo: lo traslada a dos decisiones, si el modelo lo llama y con qué argumentos. Se acotan así:

- Un **comando** o un ***hook*** lo ejecuta siempre, en vez de esperar a que el modelo lo decida.
- La **salida del modelo** se valida contra un esquema antes de usarla.
- Las ***evals*** repiten cada caso varias veces: un resultado que solo aparece a veces no es fiable.

### Cómo desarrollar los scripts

Son código y se tratan como tal, con el mismo flujo que cualquier cambio ([A9](07-arquetipos.md#a9--desarrollo-agéntico)):

- **Contrato.** Entrada por argumentos o entrada estándar; salida estructurada (JSON o tabla) por la salida estándar; errores por la salida de errores con un mensaje que diga qué hacer; código de salida distinto de cero si falla. El modelo lee el error: si no lo entiende, reintenta a ciegas.
- **Sin efectos ocultos.** Sin red ni credenciales salvo que sea su función. Los que leen, idempotentes. Los que actúan, con un modo de prueba que muestra qué harían.
- **Pruebas con casos fijos**, incluidos los casos límite y un caso que debe fallar. Si el script genera datos, una prueba de que los regenera igual.
- **Versión y revisión.** Viven junto a la *skill* o el comando que los usa, con las dependencias fijadas, y se revisan como las instrucciones: son parte del comportamiento del agente.
- **De dónde salen.** Cuando las trazas (G3) muestran que el agente escribe el mismo código improvisado en varias ejecuciones, ese código pasa a ser un script probado de la *skill*.

## Identidad, contrato y permisos

- **Nombre y principal de seguridad no son lo mismo.** El nombre del agente (`revisor`) es una etiqueta en su definición. El principal de seguridad es la identidad con la que se ejecutan sus herramientas: el usuario del sistema, el token o la cuenta de servicio. Si el revisor y el implementador corren en el mismo proceso con las mismas credenciales, la diferencia entre ellos la pone el *harness*, no el sistema al que acceden.
- **Los permisos del *harness* acotan; los del principal garantizan.** Una regla de configuración que impide escribir es un acuerdo que el *harness* aplica. Una credencial de solo lectura lo garantiza aunque el *harness* falle. Para lo crítico, las dos ([mínimo privilegio](10-seguridad.md#controles)).
- **Contrato de un agente.** Entrada: objetivo, contexto necesario y límites. Salida: el resultado en un formato fijo, las evidencias y un estado (terminado, bloqueado, necesita a una persona). Es el mismo contrato que P5 pide para los trabajadores y P8 para el paquete de *handoff* ([elementos](03-elementos.md#p8--handoff-entre-pares)).
- **Permisos de los subagentes.** En muchas herramientas, un subagente hereda los permisos del agente que lo lanza si no se restringen. Defínelos en cada definición: el que lee contenido no confiable no debe poder escribir ni sacar datos ([comunicación entre agentes](10-seguridad.md#controles)).

## Composición entre agentes

| Forma | Quién da la respuesta final | Contexto que recibe | Patrón |
|---|---|---|---|
| **Subagente** | El agente que delega | Un encargo con objetivo, formato y límites; contexto propio y limpio | `O1`, `P5` |
| **Agente como herramienta** | El agente que lo llama | Una llamada con entrada y salida tipadas, como cualquier herramienta | Variante de `P5` |
| ***Handoff*** | El agente que recibe el caso | El paquete de *handoff*: estado, decisiones, evidencias y pendientes | `P8` |
| **Hilo compartido** | El moderador | Todo el hilo | `P9` |

Subagente y agente como herramienta suelen ser el mismo mecanismo; cambia lo estricto del contrato. Con un contrato tipado, el resultado se puede validar con un script antes de usarlo. Limita también la profundidad: un subagente que lanza subagentes multiplica coste y superficie de riesgo.

## Alternativas de implementación

| Opción | Qué construyes | Qué te dan hecho | Encaja con | Control que puedes imponer |
|---|---|---|---|---|
| **API del modelo y código propio** | Todo: bucle, herramientas, permisos, trazas | Solo el modelo | P1–P4 en sistemas existentes; flujos deterministas con pasos de modelo | Total, en tu código |
| **SDK de agentes** | Herramientas, orquestación y despliegue | Bucle, llamadas a herramientas, subagentes, trazas | Productos propios con agentes (A1, A6, A11) | Alto, en tu código y tu despliegue |
| ***Harness* configurable** | Ficheros: instrucciones, *skills*, agentes, comandos, *hooks*, permisos | Todo el entorno de ejecución | Trabajo de personas en repositorios (A9, A7) y tareas en el *pipeline* | El que admita la herramienta; con configuración gestionada, impuesto; sin ella, acordado ([marco con OpenCode](../ejemplos/opencode/marco.md#2-arquitectura-en-cuatro-capas)) |
| **Producto de agente** | Configuración de usuario o de administración | Todo, incluido dónde se ejecuta | Uso individual o de equipo con poca personalización | El que ofrezca el proveedor ([perfiles](../perfiles/personal.md)) |

Criterios para elegir: dónde se ejecuta y con qué credenciales, qué controles se pueden imponer y no solo acordar, cuánto cuesta cambiar de proveedor de modelos y cuánto trabajo propio se puede mantener. La comparación de coste está en [costes](14-costes.md#elegir-entre-una-skill-un-flujo-fijo-y-un-agente).

## Organización de ficheros

Una organización conceptual, válida para cualquier herramienta. Cada una impone sus rutas: la correspondencia está en el [anexo](anexos/correspondencias-herramientas.md).

```text
proyecto/
├── AGENTS.md            instrucciones del proyecto (M2)
├── agentes/             una definición por agente: rol, contrato, herramientas, permisos, límites
├── skills/              una carpeta por procedimiento (S1)
│   └── <skill>/
│       ├── SKILL.md     cuándo usarla y cómo
│       ├── scripts/     código determinista, con su contrato
│       ├── pruebas/     casos fijos de los scripts
│       └── plantillas/  ejemplos y formatos (S3)
├── comandos/            puntos de entrada que lanza la persona
├── hooks/               controles que se ejecutan siempre (O2)
├── herramientas/        servidores MCP y herramientas propias (H1, H2)
├── politicas/           permisos, límites y listas permitidas (G1, G4)
└── evals/               casos, umbrales y resultados (G2)
```

- **Una sola fuente.** Si el proyecto usa varias herramientas, las definiciones viven en un sitio y se generan o enlazan hacia las rutas de cada una, para que no diverjan.
- ***Skills* portables.** El formato de carpeta con `SKILL.md` lo comparten varias herramientas; escribir las *skills* sin depender de campos propios de una facilita reutilizarlas.
- **Fuera del repositorio:** credenciales y configuración personal. Lo que la organización impone va en su capa gestionada, no en el proyecto.

## Fuentes

- Anthropic, [*Building effective agents*](https://www.anthropic.com/engineering/building-effective-agents), diciembre de 2024: herramientas, subagentes y la recomendación de empezar por lo más simple.
- Model Context Protocol, [*What is MCP?*](https://modelcontextprotocol.io/introduction): protocolo abierto para conectar aplicaciones de IA con herramientas y fuentes de datos.
- Anthropic, [*Extend Claude with skills*](https://code.claude.com/docs/en/skills), documentación de Claude Code: las *skills* siguen el estándar abierto Agent Skills, que usan varias herramientas.
- OpenAI, [*Customization*](https://developers.openai.com/codex/concepts/customization), documentación de Codex: instrucciones del proyecto, *skills*, MCP y subagentes como piezas complementarias.
- Las rutas y los detalles de cada herramienta, con su fecha de consulta, están en el [anexo de correspondencias](anexos/correspondencias-herramientas.md).

---

<!-- navegación -->
[← Costes y latencia](14-costes.md) · [Índice](../index.md) · [Verificar el trabajo de los agentes →](16-verificacion.md)
