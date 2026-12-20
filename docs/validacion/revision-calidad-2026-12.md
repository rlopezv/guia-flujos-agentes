# Revisión de calidad: diciembre de 2026

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Ninguno | Registro cerrado; los puntos pendientes se siguen en la hoja de ruta |

Revisión completa de la guía en su versión 0.2.3: contenido, coherencia interna, fuentes, cobertura frente a otros catálogos y método de mantenimiento. Cada carencia tiene un código (RC), una prioridad, la solución aplicada o propuesta y su estado. Los cambios aplicados están en la versión 0.3.0 del fichero `CHANGELOG.md`. Lo pendiente está en la hoja de ruta (`ROADMAP.md`) con el mismo código. La [segunda revisión](#segunda-revisión-versión-031) añade lo detectado tras la versión 0.3.1.

**Prioridad.** *Alta*: afecta a la credibilidad o a la corrección de la guía. *Media*: afecta al uso o a la coherencia. *Baja*: forma.

## Resumen

| Estado | Alta | Media | Baja | Total |
|---|---|---|---|---|
| Resuelta en 0.3.0 | 5 | 10 | 3 | 18 |
| Resuelta después de 0.3.0 | 3 | 12 | 5 | 20 |
| Parcial | 1 | 0 | 0 | 1 |
| Pendiente | 2 | 2 | 2 | 6 |
| **Total** | **11** | **24** | **10** | **45** |

## Rigor y fuentes

| Código | Carencia | Prioridad | Solución | Estado |
|---|---|---|---|---|
| RC-01 | P1–P7 reproducen la clasificación de Anthropic (*Building effective agents*) y la «combinación peligrosa» es la *lethal trifecta* de Simon Willison, sin atribución | Alta | Nota de origen en las fichas de patrones, atribución en la página de seguridad y página de [correspondencias](../guia/13-otros-catalogos.md) | Resuelta en 0.3.0 |
| RC-02 | Solo una de las doce páginas de la guía tenía fuentes. El marco legal citaba normas y fechas sin enlaces; OWASP, sin enlace | Alta | Sección «Fuentes» en elementos, seguridad, marco legal, correspondencias, desarrollo agéntico y banco de pruebas. Norma en `CONTRIBUTING.md` y comprobación: un documento con contenido volátil debe tener fuentes | Resuelta en 0.3.0 |
| RC-03 | Desarrollo agéntico afirmaba, sin fuente, que especificar antes de programar reduce defectos. Un estudio de 2026 sobre pull requests de proyectos abiertos no encuentra esa reducción | Alta | Párrafo reescrito con los dos estudios disponibles y un criterio práctico: medir en la propia organización | Resuelta en 0.3.0 |

## Cobertura del modelo

| Código | Carencia | Prioridad | Solución | Estado |
|---|---|---|---|---|
| RC-04 | Ni los arquetipos ni el método se han validado en un caso real | Alta | Plan V1–V6 del [banco de pruebas](banco-pruebas.md). Empezar por V6, que no necesita modelos, y por V2 en este mismo repositorio | Pendiente |
| RC-05 | «La mayoría de los procesos encajan en seis arquetipos» se afirmaba sin datos | Alta | La afirmación pasa a ser una hipótesis. Validación V6: clasificar 100 casos publicados | Parcial: V6 provisional, con cobertura del 83 % y acuerdo inicial del 71 % entre una persona y una sesión de modelo; falta una segunda persona |
| RC-06 | Faltaban patrones presentes en otros catálogos: deliberación en grupo o debate, orquestación jerárquica, plan explícito revisable (libro de tareas) y la diferencia entre agentes como herramientas y traspaso | Media | P9 · Deliberación en grupo; variantes de P5; tabla de correspondencias | Resuelta en 0.3.0 |
| RC-07 | Faltaban arquetipos para dos usos frecuentes: asistente conversacional y análisis exploratorio de datos | Media | Fichas A11 y A10, cada una desarrollada con un caso sintético aplicado | Resuelta después de 0.3.0 |
| RC-08 | La lista de arquetipos mezclaba funciones (A1–A6), dominios (A7, A9) y un control (A8) | Media | Grupos básicos y compuestos de dominio; A8 pasa a componente «pasarela de control» y su código queda reservado | Resuelta en 0.3.0 |
| RC-09 | La relación entre comprobación disponible y autonomía, la idea más útil de los arquetipos, solo aparecía en una nota de A9 | Media | Sección «Comprobación y autonomía», niveles N0–N3 generales y campos «Comprobación» y «Autonomía máxima» en cada ficha | Resuelta en 0.3.0 |
| RC-10 | Las fichas de arquetipo no decían cuándo no usarlos y no había ayuda para elegir uno | Media | Campo «Cuándo no» y tabla «¿qué produce el flujo?» | Resuelta en 0.3.0 |
| RC-19 | La guía central era delgada frente a sus anexos: método de siete líneas, sin ejemplo de principio a fin, seis antipatrones | Media | Visión general ampliada; ejemplo del método con ficha de flujo completa y página de costes | Resuelta después de 0.3.0 |
| RC-20 | La página de seguridad no trataba la comunicación entre agentes (ASI07), aunque P8 la introduce | Media | Control «Comunicación entre agentes» y antipatrón de permisos heredados | Resuelta en 0.3.0 |
| RC-37 | La documentación no ofrece un modelo claro de un sistema ejecutable con agentes ni relaciona sus componentes, contratos, composición e implementación | Media | Página 15, «Arquitectura de un agente implementado»: definición, ejecución y sesión; componentes y quién activa cada uno; dónde vive la lógica (modelo, script o *hook*) y cómo desarrollar los scripts; identidad, contrato y permisos; composición; alternativas de implementación y organización neutral de ficheros. Correspondencias con OpenCode, Claude Code y Codex en un anexo fechado. Sin códigos nuevos | Resuelta después de 0.3.0 |

## Coherencia interna

| Código | Carencia | Prioridad | Solución | Estado |
|---|---|---|---|---|
| RC-11 | A7 no tenía ficha en la página de arquetipos y A8 aparecía entre A6 y A9 | Baja | Ficha de A7 y orden por grupos | Resuelta en 0.3.0 |
| RC-12 | Los parámetros de todos los arquetipos se mostraban como un único bloque de código con comillas invertidas visibles | Media | Parámetros separados por « · » y comprobación que detecta código en línea pegado | Resuelta en 0.3.0 |
| RC-13 | M1 y H2 nombraban productos sin marcarlos como volátiles, contra la norma del propio repositorio | Baja | Descripciones genéricas | Resuelta en 0.3.0 |
| RC-14 | Casi ningún documento de la guía, las aplicaciones o las plantillas tenía tabla de revisión, y el script no lo detectaba | Media | Tabla en todos los documentos de `docs/` y en la hoja de ruta; comprobación en todo `docs/` | Resuelta en 0.3.0 |
| RC-15 | Los perfiles no tenían la «misma estructura de diez secciones»: el de la AGE tenía once y los títulos variaban | Media | Diez secciones comunes con el mismo inicio de título; plantilla de perfil y comprobación | Resuelta en 0.3.0 |
| RC-21 | Afirmaciones discutibles: A9 como «único» arquetipo con verificación (A5 también la tiene) y «P7 si no hay API» en A6 (sin API se usa H4) | Baja | Corregidas | Resuelta en 0.3.0 |
| RC-28 | El script solo comprobaba los códigos A y N, no las anclas de los enlaces ni la estructura de las fichas, y no tenía pruebas | Media | Todas las familias de códigos, anclas, campos de fichas, perfiles, fuentes y pruebas automáticas en `tools/test_comprobar.py` | Resuelta en 0.3.0 |

## Mantenimiento y método

| Código | Carencia | Prioridad | Solución | Estado |
|---|---|---|---|---|
| RC-16 | La reorganización del 11 de diciembre (P8, página 09, aplicaciones) se publicó sin entrada en el CHANGELOG, y la hoja de ruta decía «versión 0.1.x» cuando la última era la 0.2.2 | Alta | Entrada 0.2.3 reconstruida a partir del historial; la versión deja de figurar fuera del CHANGELOG | Resuelta en 0.3.0 |
| RC-17 | No había ningún mecanismo que impidiera desalinear el CHANGELOG y el contenido | Alta | Sección «Sin publicar», anotación en la misma pull request y comprobaciones: con `--base`, cambio de contenido sin entrada o documento sin fecha actualizada hacen fallar el CI; sin `--base`, una fecha de revisión posterior a la última versión sin entradas pendientes también falla | Resuelta en 0.3.0 |
| RC-18 | No había normas ni plantillas de autoría, y la estructura de los documentos variaba | Media | [`CONTRIBUTING.md`](../../CONTRIBUTING.md), plantillas en `tools/plantillas/` y plantilla de pull request | Resuelta en 0.3.0 |
| RC-22 | El bloque `policies` de `opencode.jsonc` usa una forma (`tool.use`, `read:*.env`) que no aparece en la documentación pública consultada, que muestra políticas con permisos anidados o `experimental.policies` con `provider.use`. Si no carga, los «nunca» no se aplican | Media | Sintaxis confirmada en la documentación de OpenCode V2; `debug config` carga las políticas y las pruebas con `.env` ficticio y `git push --force` (también con la opción tras otros argumentos) quedan bloqueadas | Resuelta después de 0.3.0 |
| RC-23 | El repositorio ya es accesible públicamente, pero la hoja de ruta mantiene «hacerlo público» como pendiente y cita repositorios privados y ramas internas | Media | Retiradas de la hoja de ruta las menciones al estado privado y los nombres de ramas internas; se conserva el trabajo técnico pendiente | Resuelta después de 0.3.0 |
| RC-24 | La ficha de anonimización y el marco con OpenCode concentran mucho contenido volátil; su revisión trimestral es costosa para una sola persona | Media | Opciones de implementación y detalles de configuración trasladados a anexos con nombres estables y fecha de consulta interna; los documentos principales conservan el diseño y los criterios estables | Resuelta después de 0.3.0 |
| RC-25 | Anglicismos sin criterio común (*handoff*, *workflow*, *evals*) | Baja | Norma y glosario revisados; los términos técnicos más asentados se mantienen en inglés, con equivalencia orientativa solo en el glosario. Usos coherentes en las fichas y la guía | Resuelta después de 0.3.0 |
| RC-26 | La guía y el ejemplo de implementación presuponen una carpeta `docs/decisiones/` y una plantilla propia sin aclarar si hacen falta; tampoco queda suficientemente delimitado qué pertenece a esta guía y qué a sus repositorios de apoyo | Baja | Revisar el alcance de la guía y publicar un mapa de repositorios de apoyo con su función, estado y relación con ella. Comprobar las referencias actuales a `docs/decisiones/` y decidir si se adopta una convención ADR/MADR existente o si hay una necesidad concreta que justifique material propio. No crear la carpeta ni una plantilla antes de esa decisión | Pendiente |
| RC-27 | Errata en el nombre del repositorio `prompt-engieneering-tutorial` | Baja | Corregir al recrear el repositorio | Pendiente (en la hoja de ruta, 2.5) |

## Segunda revisión: versión 0.3.1

Revisión del estado del repositorio tras la versión 0.3.1, con los cambios posteriores sin publicar. Los cambios aplicados figuran en «Sin publicar» de `CHANGELOG.md`.

| Código | Carencia | Prioridad | Solución | Estado |
|---|---|---|---|---|
| RC-29 | Los patrones `*-f*` y `*--force*` de `git push` en `opencode.jsonc` bloqueaban sin preguntar pushes legítimos (ramas como `feature-flags`, `--follow-tags`) y no cubrían `-uf` ni `+rama` | Media | Patrones `-f*`, `* -f*` y `*--force*`; nota de sus límites y protección de la rama principal en el servidor como garantía | Resuelta después de 0.3.0 |
| RC-30 | El caso de A11 incluía C3 (memoria persistente) en su fórmula, pero el texto dice que no la necesita | Baja | C1: hilo de la conversación, sin memoria persistente | Resuelta después de 0.3.0 |
| RC-31 | El anexo de OpenCode copiaba el marco completo, incluidos principios, flujo y gobernanza, junto a un documento principal reescrito: dos versiones del mismo contenido estable | Media | Como en la ficha de anonimización: lo estable, en el marco; en el anexo, solo lo que depende de la versión de OpenCode, con apartados del mismo nombre | Resuelta después de 0.3.0 |
| RC-32 | La evaluación del triaje (30 casos, «ninguna urgencia sin escalar») tenía poca potencia: un 90 % en 30 casos es compatible con un 74–97 % real | Media | 60 casos con al menos 20 urgentes, lectura del resultado con intervalos y nota sobre el tamaño del conjunto de evaluación en el método | Resuelta después de 0.3.0 |
| RC-33 | El caso de A10 partía de datos ya desglosados y apenas exigía explorar | Media | Caso con 400 solicitudes sin agregar, un cambio de definición que detectar, descomposición y localización, con datos, script y pruebas que reproducen las cifras | Resuelta después de 0.3.0 |
| RC-34 | La comprobación con `--base` exigía cambiar la fecha de revisión aunque ya fuera la del día, lo que impedía revisar dos veces un documento el mismo día | Media | La fecha de hoy se acepta; prueba nueva | Resuelta después de 0.3.0 |
| RC-35 | Seguían referencias a secciones antiguas del marco con OpenCode (7.2, 7.3, 7.5) en el banco de pruebas, la guía de uso y el perfil AGE | Baja | Enlaces a los apartados con nombre | Resuelta después de 0.3.0 |
| RC-36 | Anglicismo «grounded» en el índice de aplicaciones; la página 13 no recogía la nota que Anthropic ha añadido a *Building effective agents* | Baja | Corregidos | Resuelta después de 0.3.0 |

## Tercera revisión: carencias detectadas tras A8

| Código | Carencia | Prioridad | Solución | Estado |
|---|---|---|---|---|
| RC-38 | El marco legal solo trataba el desarrollo de código. No cubría los flujos que tratan datos de personas o deciden sobre ellas, aunque A1 proponía el cribado de CVs con N2, A4 remitía al marco legal para las decisiones con efectos jurídicos y A11 no mencionaba la obligación de informar de que se conversa con una IA | Alta | Bloque nuevo en el marco legal (arts. 22 y 35 del RGPD; anexo III y arts. 27 y 50 del Reglamento de IA) con cuatro preguntas previas y el criterio de la guía (N1 para decisiones sobre personas, registro de la decisión humana, evaluación por grupos). Advertencias en A1, A4, A8 y A11, campo en la plantilla de ficha de flujo, transparencia en el caso de A11 y obligaciones del sector público en el perfil AGE | Resuelta después de 0.3.0 |
| RC-39 | La guía tenía antipatrones pero no buenas prácticas, y las prácticas estaban dispersas por varias páginas | Media | La página 12 pasa a «Buenas prácticas y antipatrones»: cada práctica, con el error que evita, cómo se comprueba y dónde se explica, ordenadas por fase. Recoge los 16 antipatrones anteriores. `comprobar.py` verifica los cuatro campos y el enlace | Resuelta después de 0.3.0 |
| RC-40 | La tabla resumen de este registro y la coherencia entre el estado de cada RC y la hoja de ruta se mantienen a mano | Baja | `tools/comprobar.py` recuenta las carencias por estado y prioridad, compara el resultado con la tabla resumen, exige que cada RC pendiente o parcial aparezca en la hoja de ruta y que los puntos cerrados citen RC resueltas | Resuelta después de 0.3.0 |

## Cuarta revisión: casos de la práctica diaria

Carencias detectadas al contrastar la guía con situaciones de uso diario: scripts para acotar el no determinismo (incorporado a RC-37), consultas a modelos no gobernados, agentes que inventan o buscan fuera lo que les falta, especificación y verificación del trabajo de los agentes, y resultado provisional de V6.

| Código | Carencia | Prioridad | Solución | Estado |
|---|---|---|---|---|
| RC-41 | Las consultas a modelos no gobernados solo se tratan con la pasarela y la mesa de preparación. No se dice cuándo sirve un prompt para anonimizar y cuándo es un antipatrón, no hay un prompt de aviso para los chatbots web, la política por categoría ya incluía secretos e infraestructura pero no decía que una credencial filtrada se rota ni cubría topología, versiones, configuración y logs, y no se recogen los ajustes de privacidad de los proveedores más extendidos | Alta | Ficha de anonimización: apartado «Prompts: detectar en local y avisar, no proteger» (antipatrón de pedírselo al modelo externo; detector local que devuelve fragmentos, no texto reescrito, y sustitución por script; prompt de aviso como detector a posteriori, sin repetir el valor y con la acción según el tipo); categorías de secretos (rotar si han salido) e infraestructura ampliadas; apartado «Ajustes mínimos en modelos no corporativos», que reducen la exposición pero no convierten una cuenta personal en canal válido. Anexo: tabla fechada de Claude, ChatGPT y Gemini (entrenamiento, retención, chat temporal, memoria, excepciones y qué hace el usuario). Perfil personal y práctica en la página 12 | Resuelta después de 0.3.0 |
| RC-42 | La guía no diseña el bucle que evita que el agente invente un dato que le falta o lo busque fuera llevando contexto interno en la consulta | Alta | Sección «Cuando al agente le falta un dato» en la página de seguridad: «no consta» como resultado válido, citas comprobadas por un script con vuelta al generador, fuentes por orden y búsqueda sin contexto interno, con diagrama. Control «Búsqueda sin contexto interno», variante de P6 con evaluador determinista, casos «no consta» en G2, riesgos en A3 y A11, enlace desde los retos y dos prácticas en la página 12 | Resuelta después de 0.3.0 |
| RC-43 | No se mide la variación entre ejecuciones y las herramientas devuelven más datos de los necesarios | Media | *Evals* que repiten cada caso varias veces y exigen que pase todas (*pass^k*); herramientas que devuelven solo los campos necesarios, ya seudonimizados | Pendiente |
| RC-44 | La guía no explica si escribir una especificación antes de construir aporta algo fuera del desarrollo agéntico (A9), ni cuándo no compensa. La verificación con un modelo como juez solo se menciona: no se explica cómo separar quien ejecuta de quien verifica, cómo escribir la rúbrica ni cómo calibrar al juez | Media | **La especificación previa queda como opción, no como requisito.** El criterio de la guía sigue siendo el paso 1 del método: definir qué es un resultado correcto antes de construir, con el formato que convenga. Se añade cuándo puede compensar una especificación escrita (el resultado lo revisa otra persona, sus criterios se convierten en *evals*, el trabajo se encarga a terceros) y cuándo no (prototipos, exploración, tareas pequeñas), sin cambiar lo que fija cada perfil. EARS o Gherkin, solo como formatos posibles. En P6 y en la comprobación por rúbrica: verificador separado del ejecutor (otro contexto y, si se puede, otro modelo), un criterio binario cada vez con el razonamiento antes del veredicto y la evidencia citada, sesgos conocidos y calibración del juez contra una muestra revisada por personas, que se repite al cambiar el modelo o la rúbrica. Qué sustituye el juez (filtrar y priorizar la revisión humana en N1–N2) y qué no (comprobaciones ejecutables y aprobación humana de lo irreversible). Plantilla opcional de rúbrica de verificación, que complemente la de especificación. Capa semántica en el banco de pruebas. En V2, un agente verificador de este repositorio para lo que `comprobar.py` no puede comprobar. Las herramientas (Spec Kit, OpenSpec, Kiro) se actualizan en A9, sin repetirlas; NIST SP 800-218A se dirige a quien produce modelos y sistemas de IA, y solo se cita si encaja | Pendiente |
| RC-45 | La validación V6 provisional da un acuerdo inicial del 71 % (kappa 0,67), por debajo del 80 %. La guía no aclara las fronteras A5/A10, A2/A3, A3/A11 y A2/A11, ni cómo se elige el principal de una composición, ni si la recomendación y la predicción sin agente o la investigación científica entran en su alcance. La correspondencia de la página 13 para los agentes de empleado es demasiado estrecha | Alta | En «Elegir un arquetipo», un criterio de desempate para cada frontera con un ejemplo de la muestra y una regla para el principal de una composición. Decisión explícita sobre el alcance de la recomendación, la predicción y la investigación científica. Ampliar la correspondencia de la página 13. Repetir la medición del acuerdo con los casos en desacuerdo o con una muestra nueva | Pendiente |

## Fuentes

- Anthropic, [*Building effective agents*](https://www.anthropic.com/engineering/building-effective-agents), diciembre de 2024.
- Simon Willison, [*The lethal trifecta for AI agents*](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/), junio de 2025.
- OpenCode, [documentación de permisos](https://opencode.ai/docs/permissions/) y [de políticas](https://opencode.ai/docs/policies/), consultadas en diciembre de 2026.
- [*Specification Artifacts in Open-Source Pull Request Workflows Do Not Reduce Defects*](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.84), ESEM 2026.
- Las fuentes de cada catálogo comparado están en la [página de correspondencias](../guia/13-otros-catalogos.md#fuentes).
