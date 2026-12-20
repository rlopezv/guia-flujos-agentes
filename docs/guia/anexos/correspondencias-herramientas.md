# Anexo: correspondencias por herramienta

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Todo el anexo: rutas, nombres y comportamiento de OpenCode 2, Claude Code y Codex consultados en diciembre de 2026 | Instantánea de referencia; verificar antes de usar |

> [!WARNING]
> *[Volátil]* Instantánea consultada en diciembre de 2026. Las herramientas cambian rutas, campos y comportamiento con frecuencia: comprueba la documentación de la versión que uses. Una celda «no verificado» indica que no se ha encontrado en la documentación oficial, no que no exista.

El modelo estable está en [arquitectura de un agente implementado](../15-arquitectura.md). Este anexo solo dice dónde se expresa cada pieza en cada herramienta. El detalle de OpenCode, con ejemplos de configuración, está en el [anexo del marco con OpenCode](../../ejemplos/opencode/anexos/marco-opencode.md).

## Ficheros y rutas

| Pieza | OpenCode 2 | Claude Code | Codex |
|---|---|---|---|
| Instrucciones del proyecto | `AGENTS.md` en la raíz y en los módulos | `CLAUDE.md` en la raíz y en subdirectorios | `AGENTS.md` en la raíz o en directorios anidados; `~/.codex/AGENTS.md` para la persona |
| Configuración del *harness* | `opencode.jsonc` en el proyecto; `~/.config/opencode/` para la persona; configuración de sistema para la organización | `.claude/settings.json` (compartida), `.claude/settings.local.json` (sin versionar), `~/.claude/settings.json` y configuración gestionada | `.codex/config.toml` en el proyecto; `~/.codex/config.toml` para la persona |
| Agentes y subagentes | `.opencode/agents/<nombre>.md` o `~/.config/opencode/agents/`, con `mode` `primary`, `subagent` o `all` | `.claude/agents/<nombre>.md` o `~/.claude/agents/`; los gestionados tienen prioridad | `.codex/agents/<nombre>.toml` o `~/.codex/agents/`; ajustes globales en `[agents]` |
| *Skills* | `.opencode/skills/` | `.claude/skills/<nombre>/SKILL.md` o `~/.claude/skills/` | `.agents/skills` en el repositorio o `~/.agents/skills` |
| Comandos | `.opencode/commands/` | Integrados en las *skills*: una *skill* crea `/<nombre>`; `.claude/commands/` sigue funcionando | No verificado como mecanismo separado; las *skills* se pueden invocar explícitamente |
| *Hooks* | Dentro de *plugins* de servidor, que reaccionan a eventos | En los ficheros de configuración, por evento (`PreToolUse`, `PostToolUse`…); el código de salida 2 bloquea | `hooks.json` o tablas `[hooks]` en `config.toml` |
| Servidores MCP | Configuración de OpenCode, con lista permitida por políticas | `.mcp.json`, en el proyecto o en un *plugin* | Tablas de servidores MCP en `config.toml` |
| *Plugins* | *Plugins* de servidor; lista permitida con políticas | Carpeta con `.claude-plugin/plugin.json` y sus *skills*, agentes, *hooks* y servidores MCP; se distribuyen por catálogos | No verificado |

## Diferencias que afectan al diseño

- **Permisos de los subagentes.**
  - **OpenCode:** cada agente declara sus `permissions`; gana la última regla que coincide.
  - **Claude Code:** los subagentes integrados heredan los permisos de la conversación principal, con restricciones adicionales de herramientas. Los subagentes que llegan en un *plugin* ignoran por seguridad los campos `hooks`, `mcpServers` y `permissionMode`.
  - **Codex:** cada agente propio es una capa de configuración que puede cambiar, por ejemplo, el *sandbox* a solo lectura.
- **Profundidad de anidamiento.** En Codex, `agents.max_depth` vale 1 por defecto: el agente principal puede lanzar subagentes, pero estos no pueden lanzar otros. Comprueba el límite equivalente en la herramienta que uses.
- **Configuración del proyecto no confiable.** Codex ignora las capas `.codex/` de un proyecto que no se ha marcado como confiable, incluidos sus *hooks*. Es la protección frente a un repositorio que trae su propia configuración.
- **Comandos y *skills*.** En Claude Code son ya el mismo mecanismo. En OpenCode siguen separados. Al trasladar definiciones entre herramientas, el comando de una puede ser una *skill* de otra.

## Fuentes

- OpenCode, [*Agents*](https://opencode.ai/docs/agents/), consultado en diciembre de 2026. El resto de fuentes de OpenCode, en el [anexo del marco](../../ejemplos/opencode/anexos/marco-opencode.md#fuentes-opencode-consultadas-en-diciembre-de-2026).
- Anthropic, documentación de Claude Code, consultada en diciembre de 2026: [*skills*](https://code.claude.com/docs/en/skills), [subagentes](https://code.claude.com/docs/en/sub-agents), [*hooks*](https://code.claude.com/docs/en/hooks), [*plugins*](https://code.claude.com/docs/en/plugins) y [referencia de *plugins*](https://code.claude.com/docs/en/plugins-reference).
- OpenAI, documentación de Codex, consultada en diciembre de 2026: [*Customization*](https://developers.openai.com/codex/concepts/customization), [*Subagents*](https://developers.openai.com/codex/subagents), [configuración avanzada](https://developers.openai.com/codex/config-advanced) y [*Multi-agent*](https://developers.openai.com/codex/multi-agent).
