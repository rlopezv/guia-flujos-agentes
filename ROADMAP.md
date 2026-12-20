# Hoja de ruta

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Ninguno | Contenido completo en borrador, sin validar en un caso real |

Trabajo pendiente, por prioridad. Al cerrar un punto, se marca aquí y se anota en «Sin publicar» de `CHANGELOG.md`. La versión vigente está solo en `CHANGELOG.md`. Los códigos RC remiten a la [revisión de calidad de diciembre de 2026](docs/validacion/revision-calidad-2026-12.md).

## 1. Validar la guía

La guía es plausible pero no está demostrada. Plan completo en [`docs/validacion/banco-pruebas.md`](docs/validacion/banco-pruebas.md).

- [ ] **V2 en este mismo repositorio.** Mantener la guía con OpenCode siguiendo el flujo A9 y el contrato mínimo (`AGENTS.md`, comando de comprobación, `opencode.jsonc`). Registrar qué funciona y qué no: es el primer caso real.
  - [x] Comprobación de navegación: pasa con enlaces correctos y detecta uno anterior/siguiente incorrecto.
- [ ] **V1 · Banco de pruebas.** Preparar los repositorios de referencia R1–R4 y ejecutar las tareas T01–T14 con al menos dos modelos de capacidad distinta. Requiere un entorno de modelos (ver 2.4).
- [ ] **V5 · Guía de uso.** Pedir a personas en situaciones distintas que preparen su entorno solo con la [guía de uso](docs/ejemplos/opencode/guia-uso.md) y recoger los puntos de bloqueo.
- [ ] **V3 · Desde cero.** Un proyecto nuevo pequeño con la variante de arranque, junto con el piloto de las plantillas de documentación (ver 2.1).
- [ ] **V4 · Migración asistida.** Piloto de campaña en modo simulación.
- [ ] **V6 · Cobertura de los arquetipos** (RC-05). Clasificar 100 casos publicados en A1–A11. No necesita modelos: es la validación más barata y conviene hacerla primero.

## 2. Integrar repositorios relacionados

Solo se enlazan (desde la guía y desde esta hoja de ruta) los repositorios de madurez 2 o superior, con licencia y recreados con historial limpio; hasta entonces se citan por su nombre. Propuesta: recrearlos con historial limpio, autor con dirección `noreply` y contenido curado.

| Orden | Repositorio | Madurez | Qué falta |
|---|---|---|---|
| 2.1 | `ai-assisted-docs-spec`: plantillas de documentación por capas | 3 · completo, sin validar | Licencia. Alinear sus plantillas de requisitos y decisiones con la [especificación](docs/plantillas/especificacion.md) y con `docs/decisiones/`. Piloto real junto con V3 |
| 2.2 | `llm-interaction-spec`: protocolo de interacción conversacional con LLM | 2 · borrador | El contenido está en la rama `draft`. Curar (`spec/`, `runtime/`, `distribution/`, `examples/`), dejar fuera el material de sesiones, licencia |
| 2.3 | `mesa-anonimizacion` (repositorio nuevo, privado): prototipo con especificación y hoja de ruta | 1 · prototipo | Tests, librerías incluidas en el repositorio, sin conexiones salientes. Es el caso V3. Enlazarlo desde la [ficha](docs/fichas/anonimizacion.md) al llegar a madurez 2 |
| 2.4 | `pasarela-llm.git`: plataforma de laboratorio para desplegar y evaluar pasarelas LLM | 1 · prototipo | Validar las combinaciones de runtime pendientes, documentar la conexión desde agentes y usarla para proporcionar modelos locales al banco de pruebas; enlazar al alcanzar madurez 2 |
| 2.5 | `prompt-engieneering-tutorial`: itinerario formativo | 1 · niveles vacíos | Contenido de los 15 niveles, licencia, corregir el nombre. Decidir si el manual de la rama `notes` (`.work/`) se integra en la guía o se publica aparte |

## 3. Contenido

**Prioridad alta**

- [ ] Verificar con `opencode debug config` que el bloque `policies` de `opencode.jsonc` carga y bloquea lo que dice; corregir su forma si no (RC-22).
- [ ] Ejemplo completo del método de principio a fin, con la ficha de flujo rellenada (RC-19).

**Prioridad media**

- [ ] Documentos desarrollados de A10 y A11, cada uno con un caso aplicado (RC-07).
- [ ] Separar el contenido volátil de la ficha de anonimización y del marco con OpenCode en anexos fechados, para que la revisión trimestral sea abarcable (RC-24).
- [ ] Verificar el estado actual de ADIA en el [perfil AGE](docs/perfiles/age.md).
- [ ] Revisión trimestral de todo lo marcado como *[Volátil]* (marzo de 2027).
- [ ] Página de costes: coste por ejecución según el patrón y cuándo compensa una skill, un flujo o un agente.
- [ ] Plantilla de registro de decisiones de arquitectura, alineada con `ai-assisted-docs-spec`, y creación de `docs/decisiones/`, que la hoja de ruta ya cita (RC-26).

**Prioridad baja**

- [ ] Pasarela de control (componente): construir dos instancias más, filtro de inyección de instrucciones y control de acciones irreversibles.
- [ ] Revisar los anglicismos que quedan con el glosario de [`CONTRIBUTING.md`](CONTRIBUTING.md#estilo) (RC-25).
- [ ] Posibles perfiles adicionales: sector regulado (banca, sanidad).

## 4. Publicación

- [ ] Revisar el repositorio completo antes de anunciarlo. El repositorio ya es accesible públicamente: decidir si esta hoja de ruta debe seguir citando repositorios privados y ramas internas (`draft`, `notes`) (RC-23).
- [ ] Añadir el mapa común de repositorios y el aviso de trabajo personal a los README de los repositorios relacionados.

## Cómo trabajar

Normas de contenido y procedimiento de cambios en [`CONTRIBUTING.md`](CONTRIBUTING.md); instrucciones para agentes en [`AGENTS.md`](AGENTS.md). Comprobar cada cambio con:

```bash
python tools/comprobar.py
```
