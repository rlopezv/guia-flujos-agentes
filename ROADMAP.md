# Hoja de ruta

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Ninguno | Contenido completo en borrador, sin validar en un caso real |

Trabajo pendiente, por prioridad. Al cerrar un punto, se marca aquí y se anota en «Sin publicar» de `CHANGELOG.md`. La versión vigente está solo en `CHANGELOG.md`. Los códigos RC remiten a la [revisión de calidad de diciembre de 2026](docs/validacion/revision-calidad-2026-12.md).

## 1. Validar la guía

La guía es plausible pero no está demostrada. Plan completo en [`docs/validacion/banco-pruebas.md`](docs/validacion/banco-pruebas.md).

- [ ] **V2 en este mismo repositorio.** Mantener la guía con OpenCode siguiendo el flujo A9 y el contrato mínimo (`AGENTS.md`, comando de comprobación, `opencode.jsonc`). Registrar qué funciona y qué no: es el primer caso real (RC-04).
  - [x] Comprobación de navegación: pasa con enlaces correctos y detecta uno anterior/siguiente incorrecto.
  - [x] [Protocolo](docs/validacion/v2/protocolo.md) y registro de tareas preparados; `comprobar.py` valida el registro. Falta usarlo durante cuatro semanas y al menos 20 tareas.
- [ ] **V1 · Banco de pruebas.** Preparar los repositorios de referencia R1–R4 y ejecutar las tareas T01–T14 con al menos dos modelos de capacidad distinta. Requiere un entorno de modelos (ver 2.4).
- [ ] **V5 · Guía de uso.** Pedir a personas en situaciones distintas que preparen su entorno solo con la [guía de uso](docs/ejemplos/opencode/guia-uso.md) y recoger los puntos de bloqueo.
- [ ] **V3 · Desde cero.** Un proyecto nuevo pequeño con la variante de arranque, junto con el piloto de las plantillas de documentación (ver 2.1).
- [ ] **V4 · Migración asistida.** Piloto de campaña en modo simulación.
- [x] **V6 · Cobertura de los arquetipos** (RC-05). Aprobada con condiciones: cobertura 83 %, acuerdo inicial medido 71 % y estimado 87 % con los criterios de RC-45 ([resultados](docs/validacion/v6/resultados.md)). La estimación se evaluará con los casos que se aborden.
  - [x] Criterios de desempate entre arquetipos, orden de las composiciones, alcance y correspondencia de la página 13 (RC-45).

## 2. Integrar repositorios relacionados

Solo se enlazan (desde la guía y desde esta hoja de ruta) los repositorios de madurez 2 o superior, con licencia y recreados con historial limpio; hasta entonces se citan por su nombre. Propuesta: recrearlos con historial limpio, autor con dirección `noreply` y contenido curado.

| Orden | Repositorio | Madurez | Qué falta |
|---|---|---|---|
| 2.1 | `ai-assisted-docs-spec`: plantillas de documentación por capas | 3 · completo, sin validar | Revisar su papel como repositorio de apoyo y la licencia. No asumir que sus plantillas de decisiones son necesarias: contrastarlas con ADR/MADR y con las necesidades reales antes de alinearlas o enlazarlas |
| 2.2 | `llm-interaction-spec`: protocolo de interacción conversacional con LLM | 2 · borrador | Curar (`spec/`, `runtime/`, `distribution/`, `examples/`), dejar fuera el material de sesiones, licencia |
| 2.3 | `mesa-anonimizacion`: prototipo con especificación y hoja de ruta | 1 · prototipo | Tests, librerías incluidas en el repositorio, sin conexiones salientes. Es el caso V3. Enlazarlo desde la [ficha](docs/fichas/anonimizacion.md) al llegar a madurez 2 |
| 2.4 | `pasarela-llm.git`: plataforma de laboratorio para desplegar y evaluar pasarelas LLM | 1 · prototipo | Validar las combinaciones de runtime pendientes, documentar la conexión desde agentes y usarla para proporcionar modelos locales al banco de pruebas; enlazar al alcanzar madurez 2 |
| 2.5 | `prompt-engineering-tutorial`: itinerario formativo | 1 · niveles vacíos | Contenido de los 15 niveles y licencia. Decidir si las notas del manual se integran en la guía o se publican aparte |

## 3. Contenido

**Prioridad alta**

- [x] Verificar que `policies` bloquea lecturas de `.env` y `git push --force`; ampliar los patrones para cubrir la opción después de otros argumentos (RC-22).
- [x] Ejemplo completo del método de principio a fin, con la ficha de flujo rellenada; ampliación de la visión general (RC-19).
- [x] Consultas a modelos no gobernados: prompts de anonimización y de aviso, credenciales e infraestructura además de datos personales, y ajustes mínimos por proveedor con tabla fechada (RC-41).
- [x] Bucles que evitan inventar o buscar fuera con contexto interno: «no consta» como resultado válido, verificación de citas y búsqueda sin contexto privilegiado (RC-42).

**Prioridad media**

- [x] Documentos desarrollados de A10 y A11, cada uno con un caso aplicado (RC-07).
- [x] Separar el contenido volátil de la ficha de anonimización y del marco con OpenCode en anexos con fecha de consulta, para que la revisión trimestral sea abarcable (RC-24).
- [x] Verificar el estado actual de ADIA en el [perfil AGE](docs/perfiles/age.md): queda como ejemplo sectorial de Justicia, sin disponibilidad confirmada para otros organismos. No se abre una búsqueda general de soluciones equivalentes en la AGE: no se puede demostrar que no existan soluciones internas (RC-38).
- [ ] Revisión trimestral de todo lo marcado como *[Volátil]* (marzo de 2027).
- [x] Página de costes: coste por resultado aceptado y cuándo compensa una skill, un flujo o un agente (RC-19).
- [x] Delimitar qué es y qué no es la guía, aclarar que los repositorios de apoyo son independientes y que las carpetas `docs/decisiones/` y `docs/especificaciones/` son opcionales; no crear una plantilla propia (RC-26).
- [x] Modelo de arquitectura para agentes implementados: contratos e identidad, ciclo de ejecución y sesión, componentes y extensiones, composición entre agentes, alternativas de implementación y organización conceptual de ficheros con correspondencias por herramienta (RC-37).
- [x] Página de inicio rápido: de un proceso a una ficha de flujo en siete preguntas (RC-46).
- [x] Medir la variación entre ejecuciones en las *evals* y minimizar los datos que devuelven las herramientas (RC-43).
- [x] Verificación del trabajo de los agentes: verificador separado del ejecutor, rúbricas binarias y calibración del modelo como juez. Cuándo compensa una especificación previa fuera de A9, como opción y no como requisito (RC-44).

**Prioridad baja**

- [ ] Pasarela de control (componente): construir dos instancias más, filtro de inyección de instrucciones y control de acciones irreversibles.
- [x] Revisar los anglicismos con la norma y el glosario de [`CONTRIBUTING.md`](CONTRIBUTING.md#estilo) (RC-25).
- [ ] Posibles perfiles adicionales: sector regulado (banca, sanidad).
- [x] Recontar automáticamente la tabla resumen del registro de carencias y comprobar su coherencia con esta hoja de ruta (RC-40).

## 4. Publicación

- [x] Retirar de esta hoja de ruta las menciones al estado privado de repositorios y a nombres de ramas internas (RC-23).
- [x] Publicar el mapa de repositorios de apoyo en esta hoja de ruta y enlazarlo desde el README, sin duplicar su contenido (RC-26).

## Cómo trabajar

Normas de contenido y procedimiento de cambios en [`CONTRIBUTING.md`](CONTRIBUTING.md); instrucciones para agentes en [`AGENTS.md`](AGENTS.md). Comprobar cada cambio con:

```bash
python tools/comprobar.py
```
