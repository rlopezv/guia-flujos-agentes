# Ejemplo: marco común de desarrollo con OpenCode

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | La configuración concreta de OpenCode está en el [anexo fechado](anexos/marco-opencode-2026-12.md) | Sin validar en un caso real; ver [banco de pruebas](../../validacion/banco-pruebas.md) |

Este ejemplo aplica el arquetipo **A9 · Desarrollo agéntico** con OpenCode. El cuerpo resume decisiones que no dependen de una versión concreta; las claves de configuración, comandos, rutas y demás detalles del producto se mantienen en el [anexo de diciembre de 2026](anexos/marco-opencode-2026-12.md). Comprueba allí la fecha y verifica los detalles antes de aplicarlos.

## 1. Propósito y principios

El propósito del marco es que personas y equipos trabajen con agentes de manera coherente, con controles proporcionales al acceso a modelos y a la clasificación del repositorio.

1. **Independiente del modelo:** define capacidades por rol, no por marca.
2. **Capacidad comprobada:** asigna un modelo a un rol solo después de medirlo con tareas representativas.
3. **Controles según el acceso:** distingue modelo local, vía corporativa, clave personal y suscripción de consumo.
4. **Terminado significa comprobado:** cada repositorio necesita una verificación que pueda ejecutarse.
5. **Contexto versionado:** instrucciones, límites y decisiones viven junto al proyecto.
6. **Una persona responde del cambio:** el agente propone; una persona revisa y aprueba.
7. **Degradación segura:** si falta un modelo apto, reduce autonomía en vez de eliminar controles.

Estos principios no sustituyen las políticas ni decisiones de cada organización. Los perfiles de ejemplo están en [personal](../../perfiles/personal.md), [empresa](../../perfiles/empresa.md) y [AGE](../../perfiles/age.md).

## 2. Arquitectura en cuatro capas

| Capa | Responsabilidad | Contenido principal |
|---|---|---|
| **Marco común** | Responsable del marco | Agentes, comandos, skills, plantillas y normas compartidas, sin modelos fijados |
| **Organización** | Plataforma y seguridad | Proveedores permitidos, asignación de modelos por rol, políticas y pasarela si existe |
| **Repositorio** | Equipo del proyecto | Instrucciones, verificación, clasificación, permisos, decisiones y especificaciones |
| **Persona** | Cada persona | Accesos propios permitidos y preferencias que no contradigan las capas superiores |

La precedencia y la forma de expresar cada capa dependen de la herramienta y su versión; se documentan en el [anexo de implementación](anexos/marco-opencode-2026-12.md#2-arquitectura-en-cuatro-capas). Una configuración de repositorio no debe presentarse como una barrera organizativa si la persona puede modificarla.

## 3. Contrato mínimo del repositorio

Cada repositorio de desarrollo agéntico necesita:

- Instrucciones del proyecto: propósito, comandos, estructura, convenciones y límites.
- Un comando de verificación repetible que cubra las pruebas de calidad pertinentes.
- Clasificación del repositorio y accesos a modelos autorizados para ella.
- Permisos mínimos para herramientas, archivos y sistemas externos.
- Decisiones y especificaciones vigentes, cuando el proyecto las necesite.

La implementación concreta de este contrato en OpenCode está en el [anexo](anexos/marco-opencode-2026-12.md#3-lo-que-debe-tener-cada-repositorio-contrato-mínimo).

## 4. Flujo de trabajo A9

El flujo separa decisiones humanas, exploración, implementación y comprobación:

1. Fijar objetivo y criterios de aceptación.
2. Explorar el código y el contexto relevante en modo de solo lectura.
3. Proponer un plan cuando el cambio lo requiera.
4. Implementar un cambio acotado en una rama.
5. Ejecutar la verificación y corregir fallos dentro de límites definidos.
6. Revisar de forma independiente y corregir hallazgos.
7. Preparar una propuesta con evidencias.
8. Obtener aprobación humana antes de integrar.

### Niveles de autonomía

| Nivel | Qué hace el agente | Supervisión necesaria |
|---|---|---|
| **N0 · Consulta** | Lee, explica y propone; no cambia el proyecto | Persona decide si aplica una propuesta |
| **N1 · Asistido** | Actúa con una persona presente que aprueba cada acción relevante | Aprobación durante la tarea |
| **N2 · Tarea acotada** | Completa una tarea con límites y entrega el resultado para revisión | Persona revisa y aprueba el cambio |
| **N3 · Desatendido** | Se ejecuta sin intervención en cada tarea | Evaluaciones, límites, trazas y supervisión por muestreo |

El nivel máximo depende de la fiabilidad de la comprobación, el riesgo de las acciones y la aptitud demostrada del modelo. Una acción irreversible puede exigir aprobación humana incluso si otras partes del flujo llegan a N2 o N3.

## 5. Roles de modelo y evaluación

Asigna roles por capacidad necesaria: razonamiento y planificación, implementación, revisión y tareas ligeras. Un mismo modelo puede cubrir más de un rol, pero conviene probarlos por separado: una buena implementación no demuestra que el modelo revise con pocos falsos positivos.

### 7.2 Banco de pruebas del marco

Un banco de pruebas usa tareas y repositorios de referencia estables, condiciones iguales y varias ejecuciones. Mide por rol: éxito en cambios, calidad de tests, defectos detectados, falsos positivos, razonamiento y resistencia a instrucciones maliciosas. Los umbrales determinan para qué rol y nivel se considera apto cada modelo.

El diseño y las tareas están en el [banco de pruebas general](../../validacion/banco-pruebas.md); la forma de conectarlo a la CLI de OpenCode queda en el [anexo fechado](anexos/marco-opencode-2026-12.md#72-banco-de-pruebas-del-marco).

## 6. Clasificación, acceso y seguridad

La matriz siguiente es una propuesta para adaptar, no una política universal. Cada responsable debe decidirla con las funciones pertinentes y considerando los contratos, datos y normas aplicables.

| Clasificación | Modelo propio | Vía corporativa aprobada | Acceso personal |
|---|---|---|---|
| **Público** | Permitido si cumple el proyecto | Permitido según contrato | Puede permitirse tras revisar condiciones y datos |
| **Interno general** | Permitido | Permitido según política | Solo para consultas abstraídas si el perfil lo admite |
| **Confidencial** | Permitido bajo control de la organización | Solo vía aprobada | No usar |
| **Restringido** | Solo en entorno autorizado | Según autorización expresa | No usar |

A esta matriz se añaden controles transversales: no incluir datos reales o secretos sin necesidad, mínimo privilegio, separación de contenido no confiable, aprobación de acciones irreversibles y trazas sin valores sensibles. Una configuración versionada ayuda a mantener consistencia, pero solo una política gestionada puede constituir un bloqueo que la persona no pueda cambiar.

## 7. Distribución y gobernanza

Mantén el marco común separado de la configuración de cada repositorio. Revisa cambios de agentes, comandos, skills y políticas como código; publica sus versiones y mide adopción, tasa de aceptación, retrabajo, defectos escapados, coste y bloqueos.

La implantación debe avanzar por fases: contrato mínimo, piloto asistido, extensión a equipos y aumento de autonomía solo cuando los resultados lo justifiquen. El anexo contiene un ejemplo de estructura de distribución y checklists para OpenCode, fechado en diciembre de 2026.

## 8. Implementación específica

El [anexo de diciembre de 2026](anexos/marco-opencode-2026-12.md) reúne ejemplos de `AGENTS.md`, configuración, agentes, comandos, políticas, proveedores, pipeline y checklists. Son detalles *[Volátiles]*: antes de usarlos, contrástalos con la documentación de la versión instalada y ejecuta el piloto de seguridad correspondiente.

## Fuentes (OpenCode, consultadas en diciembre de 2026)

Las fuentes de configuración y de las funciones específicas del producto están enumeradas en el [anexo fechado](anexos/marco-opencode-2026-12.md#fuentes-opencode-consultadas-en-diciembre-de-2026).
