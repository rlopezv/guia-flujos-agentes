# Plantilla: instrucciones del proyecto (`AGENTS.md`)

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Ninguno | Estable |

Contrato mínimo de un repositorio para el desarrollo agéntico (A9). Se explica en [Desarrollo agéntico](../aplicaciones/desarrollo-agentico.md) y en el [ejemplo con OpenCode](../ejemplos/opencode/marco.md).

```markdown
# <nombre del servicio>

## Qué es
Una o dos frases: qué hace, quién lo usa, con qué otros sistemas habla.

## Clasificación
<público | interno | confidencial | restringido>, según el perfil de organización.

## Cómo se trabaja aquí
- Comprobar un cambio: `<comando único>` (build + tests + lint + tipos). Un cambio no está terminado si falla.
- Tests de un módulo: `<comando>`
- Arrancar en local: `<comando>`

## Estructura
- `<carpeta>/`: <qué contiene y qué no>

## Convenciones
- <convención concreta y su porqué>

## Límites
- <qué no debe tocar el agente y por qué>
- Datos de prueba sintéticos; nunca datos reales.

## Decisiones vigentes
Si el proyecto registra decisiones en `docs/decisiones/` (o en otra ubicación/formato), consultarlas y respetarlas salvo que la tarea diga lo contrario. Si no mantiene un registro de decisiones, elimina esta sección.

## Especificaciones
Si el proyecto mantiene especificaciones en `docs/especificaciones/` (o en otra ubicación), consultarlas y actualizarlas junto al código. Si no las mantiene, elimina esta sección.
```

Cuanto más concreto, mejor: comandos exactos, rutas reales y el porqué de cada límite.
