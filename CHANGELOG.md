# Cambios

Cada cambio de contenido se anota en «Sin publicar» en la misma pull request que lo introduce. Al publicar una versión, esa sección pasa a llevar número y fecha. El procedimiento está en [`CONTRIBUTING.md`](CONTRIBUTING.md#cambios-y-versiones) y `tools/comprobar.py` lo hace cumplir.

## Sin publicar

### Añadido

- Prueba de revisiones repetidas el mismo día actualizada a la fecha de diciembre de 2026.

### Corregido

## 0.4.0 · 20 de diciembre de 2026

Primera validación de la guía (V6, aprobada con condiciones), inicio rápido, verificación y preparación de V2. Detalle de cada carencia en [`docs/validacion/revision-calidad-2026-12.md`](docs/validacion/revision-calidad-2026-12.md).

### Añadido

- **RC-07:** documentos de aplicación para A10 y A11, cada uno con un caso sintético y sus criterios de evaluación y control.
- **RC-33:** el caso de A10 parte de 400 solicitudes sin agregar, con un cambio de definición que el agente debe detectar, descomposición del aumento y localización. Datos, generador y script en `docs/aplicaciones/caso-a10/`; pruebas que comprueban que los datos se regeneran igual y que las cifras del documento coinciden con el cálculo.
- Segunda revisión de calidad (RC-29 a RC-36) en `docs/validacion/revision-calidad-2026-12.md`.
- Arquetipo **A8 · Vigilancia y alerta**: observar fuentes de forma continua y alertar solo de lo nuevo o de lo que empeora, con memoria de lo ya visto. Documento de aplicación con un log sintético de Argo CD, simulación reproducible de siete ejecuciones diarias (`docs/aplicaciones/caso-a8/`), frontera con el triaje y pruebas que comprueban log y cifras. Caso de uso «Vigilancia de logs de despliegue».
- **RC-37:** ampliado el alcance de la carencia de arquitectura: contratos e identidad, ejecución y sesión, componentes, composición, alternativas de implementación y organización neutral de ficheros.
- **RC-38:** el marco legal cubre los flujos que tratan datos de personas o deciden sobre ellas: cuatro preguntas previas, artículos 22 y 35 del RGPD, anexo III y artículos 27 y 50 del Reglamento de IA, y el criterio de la guía (N1 para decisiones sobre personas, registro de la decisión humana, evaluación por grupos). Advertencias en A1, A4, A8 y A11, campo nuevo en la plantilla de ficha de flujo y transparencia en el caso de A11.
- **RC-39:** la página 12 pasa a «Buenas prácticas y antipatrones», con cada práctica junto al error que evita, cómo se comprueba y dónde se explica. `comprobar.py` verifica su estructura.
- Registro de RC-38 a RC-40 en la revisión de calidad.
- **RC-37:** página 15, «Arquitectura de un agente implementado»: definición, ejecución y sesión; componentes y quién los activa; dónde vive la lógica (modelo, script o *hook*) y cómo desarrollar los scripts; identidad, contrato y permisos; composición; alternativas de implementación y organización neutral de ficheros. Anexo fechado con las correspondencias en OpenCode, Claude Code y Codex. La página 12 añade la práctica sobre los scripts y amplía la de permisos con la credencial de cada agente.
- Registro de RC-41 a RC-43 (cuarta revisión: casos de la práctica diaria).
- Registro de RC-44: verificación del trabajo de los agentes y cuándo compensa una especificación previa, como opción y no como requisito.
- **RC-41:** la ficha de anonimización explica dónde sirve un prompt (detector local que devuelve fragmentos, prompt de aviso en chatbots web como detector a posteriori) y dónde es un antipatrón (pedir al modelo externo que anonimice); amplía las categorías de secretos (rotar si han salido) e infraestructura, y recoge los ajustes mínimos en modelos no corporativos. El anexo añade una tabla fechada de Claude, ChatGPT y Gemini con entrenamiento, retención, chat temporal, memoria y qué hace el usuario. La página 12 añade la práctica de no pedir al modelo externo que anonimice.
- **RC-42:** la página de seguridad añade «Cuando al agente le falta un dato»: «no consta» como resultado válido, citas comprobadas por un script, fuentes por orden y búsqueda sin contexto interno. Control nuevo, variante de P6 con evaluador determinista, casos «no consta» en G2, riesgos en A3 y A11 y dos prácticas nuevas en la página 12.
- **RC-40:** `tools/comprobar.py` recalcula el resumen de carencias y comprueba la correspondencia entre RC abiertas o parciales y la hoja de ruta, y entre puntos cerrados y RC resueltas. Se añaden pruebas para los recuentos y los desajustes.
- **V6 aprobada con condiciones:** cobertura original del 83 % (sujeta a la decisión de alcance) y acuerdo inicial del 71 %, kappa 0,67 (no cumple), entre una persona y una sesión de modelo sin contexto. El informe contrasta los arquetipos con los tipos de agente de Google y rastrea los patrones P1–P9 hasta las referencias de la página 13; distingue ese apoyo conceptual del acuerdo estimado del 87 %, que queda pendiente de evaluar con nuevos casos.
- **RC-45:** «Elegir un arquetipo» añade criterios para las fronteras A5/A10, A2/A3, A3/A11 y A2/A11, una regla para ordenar composiciones y aclara el alcance de predicciones, recomendaciones e investigación científica sin un flujo agéntico. La página 13 amplía la correspondencia de agentes de empleado.
- **RC-26:** se delimita en el README el alcance de la guía y el papel de sus repositorios de apoyo, con enlace a su mapa en la hoja de ruta. Las rutas de decisiones y especificaciones se aclaran como opcionales en el marco, la guía de uso y la plantilla; no se añade una plantilla propia.
- **RC-27:** se corrige en la hoja de ruta `prompt-engieneering-tutorial` por `prompt-engineering-tutorial`.
- **V6 · Cobertura de los arquetipos:** protocolo y resumen de resultados en `docs/validacion/v6/`. La muestra, los scripts y las hojas de clasificación fueron ficheros de trabajo y no se conservan en el repositorio.
- **RC-46:** página de [inicio rápido](docs/inicio-rapido.md), con siete preguntas desde el resultado hasta la ficha de flujo, enlazada desde la portada y el README.
- **RC-44:** página 16, «Verificar el trabajo de los agentes»: verificador separado del ejecutor, rúbricas binarias con razonamiento y evidencia, sesgos conocidos del modelo como juez, calibración, qué sustituye y qué no, y cuándo compensa una especificación previa, como opción. Plantilla opcional de rúbrica de verificación.
- **RC-43:** cada caso de las *evals* se ejecuta varias veces y para automatizar cuenta acertar en todas (*pass^k*); las herramientas devuelven solo los campos que el paso necesita.
- **V2:** protocolo y registro de tareas en `docs/validacion/v2/`. `comprobar.py` valida el registro y no exige entrada en el CHANGELOG al añadir filas; `AGENTS.md` pide registrar cada tarea que proponga un agente.
- Diagramas de flujo en las aplicaciones A8–A11 que no los tenían y un esquema de la relación entre patrones, arquetipos, componentes e instancias en la página 7.

### Cambiado

- «Casos de uso aplicados» sustituye el índice general de aplicaciones y ofrece un mapa A1–A11 con enlaces desde las fichas y los casos relacionados.
- La portada añade un mapa navegable de arquetipos y casos aplicados.
- **RC-25:** la norma de estilo prioriza el término técnico más asentado en la comunidad, aunque sea inglés; las traducciones orientativas quedan en el glosario. Se armonizan *handoff*, *workflow*, *evals*, *prompt chaining*, *routing* y *prompt injection*.
- Recuperado el diagrama Mermaid y la tabla resumen del caso de triaje. Los anexos volátiles usan nombres estables; su fecha de consulta y el aviso de vigencia quedan dentro de cada documento.
- **RC-31:** el marco con OpenCode recupera todo el diseño estable (agentes y comandos, flujo, roles de modelo, banco, degradación, tipos de acceso, distribución, pipeline, gobernanza, adopción e información para implantar). El anexo queda solo con lo que depende de la versión de OpenCode, en apartados con el mismo nombre que el marco.
- **RC-32:** la evaluación del triaje pasa a 60 casos con al menos 20 urgentes, con lectura del resultado mediante intervalos. El método advierte del margen de error con pocos casos.
- **RC-35:** las referencias a secciones antiguas del marco (7.2, 7.3, 7.5) pasan a enlaces con nombre.
- **RC-36:** «grounded» sustituido por «basada en fuentes aprobadas». La página 13 recoge la nota de Anthropic que remite a Managed Agents.
- La advertencia de A1 precisa cuándo puede aplicar el artículo 22 del RGPD; el marco legal distingue sus condiciones del criterio de alto riesgo del Reglamento de IA y recoge la sentencia SCHUFA (C‑634/21) sobre puntuaciones que determinan de hecho una decisión.
- El código **A8**, reservado desde que la pasarela de control dejó de ser candidata, se reasigna a Vigilancia y alerta. `CONTRIBUTING.md` admite reasignar una sola vez el código de un candidato que nunca se consolidó. «Vigilancia normativa» pasa de las instancias de A3 a las de A8.
- Perfil AGE: ADIA queda como ejemplo sectorial de Justicia, sin disponibilidad confirmada para otros organismos de la AGE, con fuentes del Ministerio. Se cierra el punto de la hoja de ruta sobre ADIA sin abrir una búsqueda general de soluciones equivalentes. Se añaden las obligaciones del Reglamento de IA para organismos que despliegan sistemas de alto riesgo o atienden a la ciudadanía.
- En A1, «cribado de CVs» pasa a «cribado de candidaturas», con la advertencia de alto riesgo.
- La visión general remite al inicio rápido y al método en lugar de repetir el recorrido.
- La ficha de flujo y la plantilla piden por qué se eligió el arquetipo, el verificador de cada criterio y las repeticiones por caso.
- Banco de pruebas: un modelo como juez solo sustituye a las dos personas si se ha calibrado contra ellas, y para N2 y N3 cuenta acertar en todas las repeticiones.
- P6, G2, H1, la tabla de comprobación, el control de mínimo privilegio y la página 12, con tres prácticas nuevas, enlazan con la verificación.
- El README tiene una sola fila para la hoja de ruta, con el mapa de repositorios de apoyo, y presenta el inicio rápido.
- `CONTRIBUTING.md` aclara que reasignar el código de un candidato no cuenta como cambio de significado a efectos de versión.
- Las pruebas del CHANGELOG ya no dependen del número de la última versión.

### Corregido

- El enlace de la sentencia SCHUFA apunta al texto de la sentencia C‑634/21, en español.
- **RC-29:** los patrones de `git push` en las políticas de OpenCode ya no bloquean ramas con «-f» en el nombre ni `--follow-tags`; sus límites se documentan y se recomienda proteger la rama principal en el servidor.
- **RC-30:** la fórmula del caso de A11 usa C1, no C3 (memoria persistente).
- **RC-34:** `tools/comprobar.py --base` acepta un documento cuya fecha de revisión ya es la del día.
- `.gitignore` excluye los archivos `.zip` y los ficheros `:Zone.Identifier` que puede crear una copia desde Windows a WSL.

## 0.3.1 · 20 de diciembre de 2026

- **RC-22:** políticas de OpenCode verificadas; los patrones bloquean la lectura de `.env` y `git push --force`, también cuando la opción aparece después de otros argumentos.
- **RC-23:** retiradas de la hoja de ruta las menciones al estado privado de repositorios y a nombres de ramas internas.
- Pruebas de `tools/comprobar.py` adaptadas para cubrir tanto la sección «Sin publicar» vacía como la que contiene cambios.
- **RC-19:** visión general ampliada, ejemplo completo del método con ficha de flujo y página estable de costes añadidos.
- **RC-24:** opciones de implementación de anonimización y detalles de OpenCode trasladados a anexos fechados.

## 0.3.0 · 20 de diciembre de 2026

Revisión de calidad de diciembre de 2026. Detalle de cada carencia, su prioridad y su estado en [`docs/validacion/revision-calidad-2026-12.md`](docs/validacion/revision-calidad-2026-12.md).

### Añadido

- Patrón **P9 · Deliberación en grupo** (chat de grupo o debate con moderador). La taxonomía pasa a 31 elementos.
- Variantes de P5: jerárquica, con libro de tareas y trabajadores como herramientas frente a traspaso.
- Arquetipos **A10 · Análisis exploratorio de datos** y **A11 · Asistente conversacional**.
- Campos nuevos en cada arquetipo: tipo de comprobación, autonomía máxima y cuándo no usarlo. Regla general entre comprobación y autonomía, con los niveles N0–N3 definidos para cualquier flujo.
- Ayuda para elegir arquetipo («¿qué produce el flujo?») y ficha propia de A7 en la página de arquetipos.
- Página 13, **correspondencia con otros catálogos** (Anthropic, OpenAI, Microsoft, Google, LangGraph, Andrew Ng, Liu et al.), con fuentes.
- Secciones de fuentes en los elementos, la seguridad, el marco legal, el desarrollo agéntico y el banco de pruebas. Atribución de P1–P7 a Anthropic y de la combinación peligrosa a Simon Willison.
- Seguridad: comunicación entre agentes (ASI07 de OWASP) y control de permisos en los traspasos.
- Antipatrones de diseño, seguridad, coste y operación.
- Modos de intervención humana (notificar, preguntar, revisar) en O4.
- Validación **V6**: cobertura de los arquetipos con una muestra de casos publicados.
- [`CONTRIBUTING.md`](CONTRIBUTING.md): normas mínimas de contenido y método de cambios y versiones. Plantillas de autoría en `tools/plantillas/` y plantilla de pull request.
- `tools/comprobar.py`: tabla de revisión en todos los documentos, campos de las fichas, estructura de los perfiles, anclas de los enlaces, fuentes en el contenido volátil, rangos de todos los códigos, coherencia de `CHANGELOG.md` y, con `--base`, entrada obligatoria en «Sin publicar» y fecha de revisión actualizada en cada documento modificado. Pruebas en `tools/test_comprobar.py`.

### Cambiado

- Arquetipos agrupados en básicos y compuestos de dominio. Los parámetros se separan con « · » (antes se mostraban como un único bloque de código).
- A6 ya no propone P7 cuando no hay API: sin API se usa H4.
- P8 pasa a llamarse **Traspaso entre pares** (*handoff*); el código no cambia.
- Los tres perfiles comparten exactamente las diez secciones comunes. En el de la AGE, «Reutilización entre organismos» pasa a ser un apartado de «Proveedores y contratación».
- Tabla de revisión al principio de todos los documentos, incluida la portada.
- Elementos M1 y H2 sin nombres de productos.
- Desarrollo agéntico: la evidencia sobre el desarrollo guiado por especificaciones se resume con fuentes y ya no afirma que reduzca defectos.
- La hoja de ruta y el README ya no repiten el número de versión.

### Retirado

- **A8 · Pasarela de control** deja de ser arquetipo candidato y pasa a ser un componente de la biblioteca. El código A8 queda reservado.

### Corregido

- Tildes en el diagrama de casos de uso y signo sobrante en la migración asistida.

## 0.2.3 · 11 de diciembre de 2026

Entrada añadida en la revisión del 20 de diciembre de 2026: el cambio se publicó sin anotarlo.

- La guía pasa de 15 a 12 páginas. Los desarrollos de arquetipos y casos se trasladan a `docs/aplicaciones/`, con su propio índice. La página de anonimización de la guía se integra en la ficha.
- Patrón **P8 · Handoff entre pares**, con contrato de traspaso y métrica, y caso de uso de diagnóstico con transferencia entre especialidades.
- Página nueva de retos técnicos, operativos y de seguridad (09).
- Banco de pruebas: pasa a llamarse «de modelos» y cita `pasarela-llm.git` como laboratorio para proporcionar modelos locales.
- Hoja de ruta: `pasarela-llm.git` sustituye a `ollama-environment`.

## 0.2.2 · 8 de diciembre de 2026

- Aviso de trabajo personal ampliado: elaborado a título personal, fuera del ejercicio de cualquier función pública, sin medios de ninguna organización y solo con información pública.
- Hoja de ruta: los repositorios antiguos se citan por su nombre, sin enlace, hasta recrearlos.

## 0.2.1 · 8 de diciembre de 2026

- Ficha de anonimización: «Encaja bien / encaja peor» en lista y tabla, que antes se leía como un solo párrafo.
- Se retira la sección «Sector público español» de la ficha; su contenido útil pasa a «Pasarela o aplicación». La ficha y los ejemplos de OpenCode remiten ahora a los tres perfiles por igual, no solo al de la AGE.
- Guía de uso de OpenCode: se alinea con el perfil AGE (cuentas personales solo para consultas abstraídas).

## 0.2.0 · 8 de diciembre de 2026

- La guía se lee directamente en GitHub: se retira MkDocs (configuración, dependencias y workflow de publicación).
- Avisos convertidos a la sintaxis de GitHub (`> [!NOTE]`, `> [!WARNING]`).
- Navegación anterior / índice / siguiente al final de cada página de la guía.
- Las comprobaciones solo necesitan Python 3 y detectan avisos con sintaxis de MkDocs.
- `tools/comprobar.py`: verifica que los enlaces de navegación de la guía siguen la numeración; prueba positiva y detección de un enlace incorrecto.

## 0.1.2 · 8 de diciembre de 2026

- Casos de uso: diagrama de cuadrantes según autonomía y repetición.
- `opencode.jsonc`: configuración de OpenCode 2 para trabajar en el repositorio (comandos permitidos, acceso fuera del proyecto y contenido externo con aprobación, lectura de secretos y `push --force` denegados).
- `ROADMAP.md`: trabajo pendiente (validación, repositorios relacionados, contenido, publicación).

## 0.1.1 · 8 de diciembre de 2026

- Anonimización: nueva sección "Antes de anonimizar: abstraer". Las consultas generales con suficiente nivel de abstracción se pueden hacer con modelos públicos y cuentas personales; niveles de caso completo, seudonimizado, generalizado y abstraído, y preguntas para comprobarlo.
- Marco legal: no hay una norma general que prohíba los modelos públicos o las cuentas personales; de dónde vienen las restricciones.
- Perfiles AGE y empresa: cuentas personales admitidas solo para consultas abstraídas; ejemplos de instrucciones internas (CGPJ 2/2026, Diputación de Cádiz).

## 0.1.0 · 8 de diciembre de 2026

Primera versión pública.

- Guía: taxonomía de 28 elementos, patrones P1–P7, arquetipos A1–A9, método, plantilla, migración asistida, desarrollo agéntico (incluido desde cero), anonimización, seguridad de los agentes, marco legal y antipatrones.
- Perfiles de ejemplo: personal, empresa privada y Administración General del Estado.
- Ficha resuelta de anonimización de consultas a modelos públicos.
- Ejemplo de marco común de desarrollo con OpenCode y su guía de uso.
- Banco de pruebas y plan de validación (definidos, no ejecutados).
- Plantillas: ficha de flujo, instrucciones del proyecto, especificación, entrada de catálogo.
