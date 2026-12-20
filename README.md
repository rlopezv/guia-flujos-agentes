# Guía de flujos de trabajo con agentes

Guía para diseñar flujos de trabajo con agentes de IA: taxonomía de elementos, patrones de arquitectura, arquetipos reutilizables, método de diseño y plantillas. Incluye aplicaciones a distintos arquetipos, una ficha de seudonimización y perfiles de ejemplo para varios contextos.

> **Trabajo personal.** Elaborado a título personal, fuera del ejercicio de cualquier función pública y sin medios de ninguna organización. Se basa solo en información pública. No representa la posición de ningún organismo ni empresa. Elaborado con asistencia de IA y revisado por el autor. No es asesoramiento jurídico.

## Estado

- **Revisado:** 20 de diciembre de 2026. Próxima revisión: marzo de 2027. Versión vigente y cambios en [`CHANGELOG.md`](CHANGELOG.md).
- **Validación:** los arquetipos y el método aún no se han validado en un caso real completo. El plan está en [`docs/validacion/banco-pruebas.md`](docs/validacion/banco-pruebas.md).
- **Contenido volátil** (normas, servicios, productos, versiones): marcado con *[Volátil]*.

## Contenido

| Ruta | Qué es |
|---|---|
| [`docs/index.md`](docs/index.md) | Portada: mapa de la documentación y códigos |
| [`docs/guia/`](docs/guia/) | Recorrido principal de la guía |
| [`docs/aplicaciones/`](docs/aplicaciones/) | Aplicaciones desarrolladas de los arquetipos y casos |
| [`docs/perfiles/`](docs/perfiles/) | Perfiles de organización de ejemplo: personal, empresa privada, AGE |
| [`docs/fichas/`](docs/fichas/) | Fichas de flujo resueltas (anonimización de consultas a modelos públicos) |
| [`docs/ejemplos/opencode/`](docs/ejemplos/opencode/) | Ejemplo de marco de desarrollo agéntico con OpenCode y su guía de uso |
| [`docs/validacion/`](docs/validacion/) | Banco de pruebas, plan de validación y [revisión de calidad](docs/validacion/revision-calidad-2026-12.md) |
| [`docs/plantillas/`](docs/plantillas/) | Plantillas reutilizables |
| [`ROADMAP.md`](ROADMAP.md) | Trabajo pendiente, prioridades y [mapa de repositorios de apoyo](ROADMAP.md#2-integrar-repositorios-relacionados) |
| [`CHANGELOG.md`](CHANGELOG.md) | Versión vigente y cambios |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Normas de contenido y procedimiento de cambios |
| [`opencode.jsonc`](opencode.jsonc) | Configuración de OpenCode para trabajar en el repositorio |
| [`tools/comprobar.py`](tools/comprobar.py) | Comprobaciones de coherencia: estructura, códigos, enlaces, fuentes y CHANGELOG |

## Cómo leerla

Directamente en GitHub. Si tienes un proceso concreto, empieza por el [inicio rápido](docs/inicio-rapido.md); para el conjunto, por [`docs/index.md`](docs/index.md), que tiene el mapa de la documentación y los códigos. Cada página de la guía enlaza con la anterior y la siguiente.

## Alcance y repositorios de apoyo

Esta guía ofrece criterios y estructuras reutilizables para diseñar flujos de trabajo con agentes. No es una implementación ejecutable, un catálogo exhaustivo de productos ni una especificación que haya que adoptar íntegramente. Sus casos, perfiles y ejemplos son ilustrativos; cada proyecto decide qué prácticas necesita y las valida en su contexto.

Los repositorios de apoyo son trabajos separados: pueden desarrollar plantillas, protocolos, prototipos o ejemplos relacionados, pero no forman parte de esta guía ni son dependencias obligatorias. Su función, estado y relación con ella se resumen en el [mapa de la hoja de ruta](ROADMAP.md#2-integrar-repositorios-relacionados); el mapa no implica que estén completos ni validados.

Las rutas `docs/decisiones/` y `docs/especificaciones/` que aparecen en algunos ejemplos son opciones para un proyecto que quiera mantener esos documentos, no carpetas obligatorias ni una convención prescrita por esta guía. Se pueden usar formatos ADR/MADR u otros adecuados al contexto; no se proporciona una plantilla propia.

## Contribuir

Las propuestas de cambio son bienvenidas mediante *issues* o *pull requests*. Las normas de contenido y el procedimiento están en [`CONTRIBUTING.md`](CONTRIBUTING.md). Antes de enviar una:

```bash
python tools/comprobar.py --base origin/main
```

Las instrucciones para agentes que trabajen en este repositorio están en [`AGENTS.md`](AGENTS.md).

## Licencia

- Documentación: [CC BY 4.0](LICENSES/CC-BY-4.0.txt).
- Código y plantillas ejecutables: [EUPL 1.2](LICENSES/EUPL-1.2.txt).

Detalle en [`LICENSE.md`](LICENSE.md).
