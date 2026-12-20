# Desarrollo agéntico

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 21 de diciembre de 2026 | marzo de 2027 | Enfoques del mercado, evidencia y herramientas de ejemplo, marcados con *[Volátil]* | Sin validar en un caso real |

Desarrollo agéntico (arquetipo **A9**): un agente modifica código y comprueba su propio trabajo ejecutando tests, compilación, linter o comprobación de tipos. La ficha del arquetipo está en [Arquetipos de flujo](../guia/07-arquetipos.md). Esta página reúne lo necesario para aplicarlo: el arranque de proyectos desde cero, la preparación del entorno de trabajo, los enfoques del mercado, el mapa del ciclo de desarrollo y el marco común con sus perfiles de organización.

Un ejemplo completo de aplicación con una herramienta concreta está en [Ejemplo con OpenCode](../ejemplos/opencode/marco.md).

## A9 desde cero

```mermaid
flowchart LR
  T["Tarea"] --> C["Persona fija criterios de aceptación"]
  C --> P["Agente explora y propone plan"]
  P --> I["Agente implementa en una rama"]
  I --> V["Ejecuta comprobaciones"]
  V --> R{"¿Pasan las comprobaciones?"}
  R -->|No| I
  R -->|Sí| Q["Revisión independiente"]
  Q --> H{"¿La persona aprueba el cambio?"}
  H -->|Pide cambios| I
  H -->|Sí| M["Fusión humana"]
```

A9 supone un proyecto que ya tiene código, comprobación automática y contexto escrito. En un proyecto nuevo no hay nada de eso, y el riesgo cambia: si el agente escribe a la vez el código y los tests que lo validan, ambos pueden compartir el mismo error de interpretación. **El primer entregable no es la funcionalidad, sino lo que permite comprobarla.**

| Paso | Arquetipo | Qué sale | Quién decide |
|---|---|---|---|
| **1. Analizar**: requisitos, alternativas, restricciones | `A3` | Notas de análisis | Persona |
| **2. Especificar y decidir** | `A2` | Especificación, criterios de aceptación, decisiones de arquitectura escritas | **La persona fija los criterios de aceptación** |
| **3. Arrancar** | Fase de arranque | Esqueleto que funciona de punta a punta, comando de verificación, tests de aceptación a partir de los criterios, instrucciones del proyecto | La persona revisa que los tests reflejan los criterios |
| **4. Desarrollar por incrementos** | `A9` | Cambios pequeños y comprobados | La persona fusiona |
| **5. Mantener el contexto** | — | Instrucciones y decisiones actualizadas con cada decisión nueva | Persona |

Hasta terminar el arranque, el agente trabaja solo en modo consulta o asistido. Después, el proyecto se trata como cualquier repositorio existente.

## Preparar el entorno de trabajo

Antes de usar A9, cada persona deja su equipo listo. Con independencia de la herramienta de agentes:

1. **Identificar la situación de partida.** Equipo gestionado por la organización, modelos de la organización sin gestión del equipo, solo accesos personales, o sin modelos aptos. Y la clasificación de los repositorios en los que se va a trabajar.
2. **Instalar la herramienta de agentes.** En la versión que admita el marco de la organización.
3. **Preparar el equipo antes de conectar modelos.** Sin secretos ni datos reales en el espacio de trabajo, escáner de secretos antes de cada commit, datos de prueba sintéticos. Lo que no está en el espacio de trabajo no se puede enviar.
4. **Conectar solo los accesos permitidos.** Según el tipo de acceso (propio, corporativo, clave o suscripción personal) y la clasificación de cada repositorio. Con varias cuentas, saber cuál está activa.
5. **Instalar el marco común.** Agentes, comandos, skills y normas compartidas, desde la fuente central de la organización.
6. **Asignar modelos a cada rol.** Razonamiento, implementación, revisión y ligero, entre los modelos que el banco de pruebas considera aptos.
7. **Comprobar.** Qué configuración se carga, qué modelos aparecen, que los secretos están protegidos y que el agente no sale del repositorio sin avisar.

## Enfoques del mercado y cómo encajan

Tres términos dominan hoy la conversación sobre desarrollo con agentes. No son arquetipos nuevos: son grados distintos de rigor sobre A9.

| Enfoque | Qué es | Relación con la guía | Cuándo sí | Cuándo no |
|---|---|---|---|---|
| **Vibe coding** | Pedir al agente lo que se quiere y aceptar el resultado si parece funcionar, sin leer el código en detalle. Término popularizado por Andrej Karpathy en 2025 | A9 sin especificación, sin comprobación automática y sin revisión. Es el antipatrón de la guía para código que va a producción | Prototipos desechables, exploración de una idea, herramientas personales, aprendizaje. Siempre con datos sintéticos | Código que se mantiene, se despliega o maneja datos reales |
| **Ingeniería agéntica** | Trabajar con agentes manteniendo el listón de calidad profesional: la persona sigue siendo responsable del software. Término usado por el propio Karpathy en 2026 como contrapunto al vibe coding | Es A9 tal como lo define la guía: comprobación automática, revisión independiente, fusión humana | Todo el desarrollo profesional | — |
| **Desarrollo guiado por especificaciones** (*spec-driven development*) | Antes de generar código, se escribe una especificación revisada por una persona (qué y por qué, criterios de aceptación, fuera de alcance), un plan técnico y una lista de tareas. El agente implementa contra ella | Formaliza el paso "Especificar" de A9 y la variante desde cero. Se apoya en unas reglas del proyecto (a veces llamadas "constitución") equivalentes a las instrucciones del proyecto | Funcionalidades nuevas, cambios que tocan varios ficheros o límites entre módulos, proyectos desde cero, trabajo que otra persona tendrá que entender o aceptar | Correcciones pequeñas, refactors locales, tests: añade coste sin mejora clara |

**Tres grados de especificación.** *Especificación primero*: guía la generación y luego puede quedar desfasada. *Especificación anclada*: se mantiene junto al código y los tests vigilan que coincidan. *Especificación como fuente*: las personas solo editan la especificación y el código se regenera. La guía recomienda el grado intermedio: el código y los tests siguen siendo la verdad ejecutable, y la especificación explica por qué.

**Lo que dice la evidencia** *[Volátil]*. Es escasa y no apunta en una sola dirección. Un estudio de 2026 sobre cómo se practica encuentra que los equipos especifican sobre todo funcionalidades nuevas y perciben un agente más fiable, a cambio de más trabajo de planificación y revisión. Otro, sobre pull requests de proyectos abiertos, no encuentra menos defectos cuando hay especificación una vez se descuenta la complejidad de la tarea. Los fabricantes de herramientas no publican datos propios. Criterio práctico: especificar cuando el cambio es una funcionalidad, cruza módulos o tiene varios criterios de aceptación, y medir el efecto en la propia organización (tasa de aceptación y retrabajo) antes de generalizarlo.

**Riesgos.** Convertirse en una cascada con otro nombre; especificaciones tan detalladas que son pseudocódigo; y la falsa confianza de una especificación equivocada que el código cumple al pie de la letra. Por eso la persona revisa la especificación, no solo el código.

**Herramientas de ejemplo** *[Volátil]*: GitHub Spec Kit (abierta, independiente del modelo), Kiro de AWS (entorno de desarrollo propio), OpenSpec, Tessl, BMAD. Ninguna es necesaria: una carpeta de especificaciones en el repositorio y un comando que pida al agente especificar antes de implementar cubren lo esencial.

## Mapa del ciclo de desarrollo de software

Cada etapa del desarrollo con el arquetipo que le corresponde. Es la entrada a la guía para un equipo de desarrollo.

| Etapa | Tarea típica | Arquetipo | Nivel de autonomía razonable |
|---|---|---|---|
| **Requisitos** | Triaje de peticiones e issues, detección de duplicados | `A1` | Alta: clasifica y propone |
| **Análisis** | Investigar una librería, comparar alternativas técnicas | `A3` | Alta: solo lectura |
| **Diseño** | Redactar una propuesta o registro de decisión | `A2` | Media: borrador revisado por una persona |
| **Implementación** | Funcionalidad, bug, refactor | `A9` | Según la verificación disponible |
| **Pruebas** | Generar o completar tests | `A9` | Alta si el código de producción no se toca |
| **Revisión** | Revisión de PR contra normas y decisiones | `A4` | Alta: informa; decide una persona |
| **Seguridad** | Corregir vulnerabilidades y dependencias | `A9` sobre muchos repositorios: `A7` | Media: PR siempre revisada |
| **Entrega** | Notas de versión, documentación técnica | `A2` | Alta |
| **Plataforma** | Adaptar repositorios a una plataforma nueva | `A7` | Por oleadas |
| **Operación** | Triaje de alertas, diagnóstico de incidentes, runbooks | `A1` + `A6` | Baja en acciones: diagnostica; actúa una persona |
| **Transversal** | Que no salgan secretos ni datos hacia los modelos | Pasarela de control (componente) | Siempre activo |

**Para fijar un marco común de desarrollo en una organización**, defina con la herramienta de agentes elegida: (1) la configuración en capas (organización, plataforma común, repositorio, persona) y qué capa puede imponer qué; (2) el contrato mínimo de cada repositorio: instrucciones del proyecto, comando de verificación único y permisos de sus comandos; (3) los agentes y comandos estándar del flujo A9; (4) los roles de modelo por capacidad, sin fijar proveedores, y un banco de pruebas común que decide qué modelo es apto para cada rol; (5) los controles según el tipo de acceso al modelo (propio, corporativo, clave o suscripción personal) y la clasificación del repositorio; (6) cómo se degrada el flujo cuando solo hay modelos menos capaces; (7) las políticas que no se pueden saltar donde se puedan imponer; (8) la distribución desde un repositorio central; (9) los niveles de autonomía y cuándo se sube de nivel; y (10) las métricas.

El acceso a modelos suele ser heterogéneo: no todas las organizaciones ni todas las personas tienen los mismos modelos, y algunas usan cuentas personales. Un marco común no debe suponer un modelo ni una pasarela únicos.

Lo que cambia de un contexto a otro se recoge en un **perfil de organización**: la misma estructura de secciones, con distinta matriz de accesos y distintos controles. Tres perfiles de ejemplo:

| Tema | Personal | Empresa privada (sector no regulado) | Administración pública (AGE) |
|---|---|---|---|
| **Qué decide la clasificación** | Si el proyecto es público, privado propio o tiene datos de terceros | De quién son el código y los datos: propios o de un cliente | La categoría ENS del sistema |
| **Cuentas personales** | La vía normal | Solo para consultas generales abstraídas; nunca código ni datos de la empresa o de clientes | Solo para consultas generales abstraídas; nunca código, datos ni información del servicio |
| **Modelos habituales** | Locales, clave de API o suscripción | Planes de empresa con contrato; on-premise opcional | Servicios comunes y modelos propios; proveedores con contrato y certificación ENS |
| **Marco aplicable** | Mínimo: condiciones del proveedor, licencias; el Reglamento de IA no aplica al uso puramente personal | Protección de datos, secretos empresariales, contratos con clientes, Reglamento de IA y, si vende productos con software, ciberresiliencia | Lo anterior, más ENS, contratación pública, reutilización y accesibilidad |
| **Riesgo principal** | El propio equipo: credenciales y datos personales al alcance del agente | Uso de cuentas personales sin alternativa corporativa | Adopción lenta o fuera de los cauces de seguridad y contratación |
| **Especificación** | Opcional | Recomendable en funcionalidades y trabajo para clientes | Práctica por defecto en funcionalidades y sistemas nuevos |
| **Vibe coding** | Aceptable en prototipos y herramientas personales | Solo prototipos internos | Solo prototipos fuera de los sistemas de la Administración |

Cada perfil completo: [personal](../perfiles/personal.md), [empresa privada](../perfiles/empresa.md) y [Administración General del Estado](../perfiles/age.md).

## Fuentes

- The New Stack, [*Vibe coding is passé. Karpathy has a new name for the future of software*](https://thenewstack.io/vibe-coding-is-passe/), febrero de 2026.
- Agarwal, Singhal, Macvean, Vasilescu y Breaux, [*Spec-Driven Development as Prescribed and as Practiced*](https://arxiv.org/abs/2608.25202), 2026.
- [*Specification Artifacts in Open-Source Pull Request Workflows Do Not Reduce Defects: An Empirical Test of Spec-Driven Development Claims*](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.84), ESEM 2026.
- GitHub, [Spec Kit](https://github.com/github/spec-kit).

---

[← Catálogo de casos de uso](../guia/04-casos-de-uso.md) · [Mapa de casos aplicados](README.md) · [Ejemplo con OpenCode](../ejemplos/opencode/marco.md)
