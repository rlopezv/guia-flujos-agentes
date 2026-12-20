# Flujo: Anonimización de consultas a modelos públicos

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Productos, versiones, servicios y condiciones de proveedores: secciones marcadas con *[Volátil]*. Las secciones 0–7 (diseño del flujo) son estables | Sin validar en un caso real |

> Ficha según la plantilla de la *Guía de flujos con agentes* (taxonomía M/H/S/C/P/O/G, arquetipos A1–A11). Los nombres, documentos y datos de los ejemplos son ficticios.
> Es la implementación concreta del componente compartido **«hook de envío externo»**: todo lo que sale hacia un modelo público pasa por aquí.
> Cómo se adapta a cada contexto está en los perfiles: [personal](../perfiles/personal.md), [empresa](../perfiles/empresa.md) y [AGE](../perfiles/age.md).

**Fórmula resumen:** A5 + A4 en línea / P2 + O2[pasarela] + H3[detectores] + S1[política de datos] + S3[casos etiquetados] + C2[tabla de correspondencia] + G1[salida solo por pasarela] + O4[bloqueos] + G2[recall por categoría] + G3[trazas sin datos en claro]

---

## 0. Antes de empezar: anonimizar o seudonimizar

| | Seudonimización | Anonimización |
|---|---|---|
| Qué hace | Sustituye datos por marcadores y **guarda** la correspondencia para devolverlos en la respuesta | Elimina o generaliza sin posibilidad de vuelta |
| ¿Sigue siendo dato personal (RGPD)? | Sí, para quien tiene la tabla | No, si la reidentificación no es razonablemente posible |
| Cuándo | El usuario necesita la respuesta con los datos reales (correo a un cliente, informe) | Análisis, resúmenes, clasificación, código, donde los datos reales no aportan |

La mayoría de los casos «de anonimización» de consultas son en realidad **seudonimización reversible**. Conviene llamarla así: no exime de base jurídica ni del contrato de encargo con el proveedor, pero es una medida de seguridad y de privacidad desde el diseño (Directrices 01/2025 del CEPD sobre seudonimización). Esta ficha no es asesoramiento jurídico: la política de datos (S1) la firma el DPO.

**El texto libre nunca queda anonimizado al 100 %.** La pasarela reduce la exposición; los controles contractuales del proveedor (sin entrenamiento, retención cero o mínima, región) siguen siendo necesarios.

### Abstraer antes de seudonimizar

Antes de transformar un caso, comprueba si hace falta enviarlo. Muchas consultas
requieren una respuesta general, no el expediente concreto. Cuanto menos contexto
identificativo sale, menor es la exposición.

| Nivel | Qué sale | Ejemplo | Uso |
|---|---|---|---|
| **Caso completo** | El texto tal cual | «Redacta una respuesta a una clienta que reclama 412,50 € por un vuelo cancelado» | Solo en servicios autorizados para esos datos |
| **Seudonimizado** | El caso con marcadores reversibles | «Redacta una respuesta a `<PERSONA_1>` que reclama `<IMPORTE_1>`» | Cuando el caso concreto es necesario y la pasarela puede restaurar los datos |
| **Generalizado** | El caso sin detalles identificativos precisos | «Una clienta reclama el reembolso de un vuelo cancelado en marzo» | Cuando se necesita el tipo de caso, pero no sus datos exactos |
| **Abstraído** | La pregunta general, sin el caso | «¿Qué debe incluir una respuesta a una reclamación por cancelación de vuelo?» | Consultas de aprendizaje o diseño que no requieren el expediente |

Antes de enviarlo, pregunta:

- ¿Se podría identificar a una persona, organización, expediente o sistema con el texto o al combinarlo con consultas anteriores?
- ¿Incluye información no pública que no sea necesaria para responder?
- ¿Se puede sustituir por un ejemplo mínimo inventado?

Si el caso no es imprescindible, abstrae la consulta. Si sí lo es, aplica la
política de seudonimización de esta ficha; la abstracción no la sustituye.

---

## 1. Resultado

- **Entregable:** consulta saliente sin datos identificativos ni secretos + respuesta rehidratada para el usuario + traza auditable.
- **Destinatario:** el usuario o agente que consulta (no nota la pasarela) y el responsable de cumplimiento (lee las trazas).
- **Disparador (O3):** cada llamada a un modelo público. No es un flujo que se lanza: es un paso obligatorio en el camino de salida.
- **«Bien hecho»:** 0 secretos y 0 identificadores directos en lo que sale; la respuesta sigue siendo útil; latencia añadida aceptable.

## 2. Proceso actual

| Paso | Quién | Tipo |
|---|---|---|
| Copiar texto (correo, ticket, log, contrato) al chat del modelo | Usuario | Mecánico |
| Decidir qué borrar «a ojo» | Usuario | Criterio (inconsistente) |
| Pegar la respuesta y rellenar a mano los datos reales | Usuario | Mecánico |
| Nadie registra qué salió | — | **Riesgo** |

En flujos con agentes el riesgo crece: el contexto se llena solo con **resultados de herramientas** (ficheros leídos, respuestas MCP, búsquedas internas), y el usuario ni siquiera ve lo que se envía.

## 3. Arquetipo y patrón

- **Arquetipo:** compuesto en línea **A5 (transformación)** + **A4 (conformidad con política)**, ejecutado como **O2 (hook)** en cada salida.
- **Componente «pasarela de control»** (interceptar → inspeccionar → transformar o bloquear → dejar pasar → restaurar → registrar), descrito en la [biblioteca de componentes](../guia/07-arquetipos.md#pasarela-de-control). Hasta la versión 0.2 figuraba como arquetipo candidato A8; se retiró porque es un control que se coloca en el camino de cualquier flujo, no un proceso con resultado propio.
- **Patrón principal:** P2 encadenamiento determinista. Ningún paso lo decide el modelo público.
- **Por qué no uno más simple:** solo expresiones regulares no detectan nombres, direcciones ni cuasi-identificadores. **Por qué no un agente:** hace falta determinismo, auditabilidad y latencia baja; un agente que decide qué ocultar es imposible de certificar.

### Parámetros (máx. ~10)

| # | Parámetro | Ejemplo |
|---|---|---|
| 1 | Destinos cubiertos | API del proveedor X, asistente de código Y |
| 2 | Puntos de inserción | prompt del usuario · adjuntos · resultados de herramientas · respuesta |
| 3 | Categorías y acción por categoría | ver tabla de política |
| 4 | Diccionarios internos | clientes, empleados, proyectos, dominios y hosts internos |
| 5 | Idiomas | es, en, ca |
| 6 | Reversibilidad | sí (seudónimos) / no (supresión) por categoría |
| 7 | Ámbito de consistencia | mensaje · sesión (recomendado) · nunca entre sesiones |
| 8 | Umbral de bloqueo | cualquier secreto; > N detecciones residuales |
| 9 | Retención de la tabla de correspondencia | fin de sesión / 24 h |
| 10 | Escalado | a quién y por qué canal cuando se bloquea |

### Política por categoría (S1)

| Categoría | Ejemplos | Detección | Acción |
|---|---|---|---|
| Secretos | claves API, tokens, contraseñas, cadenas de conexión | regex + entropía | **Bloquear** (no se sustituye: se avisa y se pide retirarlo) |
| Identificadores directos | nombre, DNI/NIE, IBAN, tarjeta, email, teléfono, nº de póliza o de cliente | regex con dígito de control + NER + diccionarios | Seudónimo tipado consistente |
| Categorías especiales | salud, afiliación, orientación, datos de menores | NER + modelo local | Bloquear o generalizar, según política |
| Cuasi-identificadores | cargo + sede, fechas exactas, edad, código postal | modelo local + reglas | Generalizar (fecha → mes, edad → rango, ciudad → región) |
| Confidencial de negocio | nombre de cliente, proyecto en curso, cifras no publicadas | diccionarios internos | Seudónimo (`<CLIENTE_A>`, `<PROYECTO_1>`) |
| Infraestructura | hosts, IP internas, rutas, nombres de bucket | regex + diccionario de dominios | Seudónimo (`<HOST_1>`) |

## 4. Composición por paso

| # | Paso | Modelo (M1) | Herramientas (H) / Conocimiento (S) | Salida (interfaz fija) |
|---|---|---|---|---|
| 1 | **Interceptar** toda salida hacia el modelo público | — | O2: proxy / pasarela o hooks del arnés | texto + metadatos (usuario, destino, origen del fragmento) |
| 2 | **Detectar (determinista)** | — | H3: regex con validación (letra DNI/NIE, IBAN mod 97, Luhn), entropía para secretos, diccionarios internos | `[{tipo, inicio, fin, confianza, detector}]` |
| 3 | **Detectar (semántico)** | NER local (p. ej. spaCy es) y, opcional, modelo pequeño **local** para cuasi-identificadores | Presidio Analyzer con reconocedores propios; S3: ejemplos etiquetados | se fusiona con la lista anterior |
| 4 | **Decidir** por política | — | S1: tabla de política | acción por detección: sustituir · generalizar · suprimir · bloquear |
| 5 | **Transformar** | — | marcadores tipados y consistentes en la sesión; tabla en C2 (almacén local cifrado, nunca sale) | texto saliente + `id_tabla` |
| 6 | **Verificar residuo** | — | segunda pasada de detección sobre el texto **ya transformado** | 0 hallazgos → pasa; si no → bloquear o O4 |
| 7 | **Enviar** | M1 público | — | respuesta con marcadores |
| 8 | **Rehidratar** | — | sustitución desde la tabla + emparejamiento tolerante (`Persona 1`, `<persona_1>`) | respuesta con datos reales, **solo** en la presentación al usuario |
| 9 | **Registrar** | — | G3 | traza: destino, categorías y recuentos, acción, latencia. Nunca valores en claro |

### Ejemplo (instancia: soporte que redacta respuestas a reclamaciones)

Entrada del usuario:

```
Redacta una respuesta a Lucía Fernández Ortega (DNI 12345678Z, póliza HG-88213)
que reclama el reembolso de 412,50 € por la cancelación de su vuelo del 14/03/2026
a Lisboa. Su gestor es Andrés Molina, de la oficina de Valdeoro.
```

Lo que sale hacia el modelo público:

```
Redacta una respuesta a <PERSONA_1> (<DOC_ID_1>, póliza <POLIZA_1>)
que reclama el reembolso de <IMPORTE_1> por la cancelación de su vuelo de marzo de 2026
a <CIUDAD_1>. Su gestor es <PERSONA_2>, de la oficina de <SEDE_1>.
```

Decisiones de diseño visibles en el ejemplo: los marcadores son **tipados** (el modelo sabe que `<PERSONA_1>` es una persona y escribe «Estimada <PERSONA_1>»); la fecha se **generaliza**, no se elimina; «la oficina de Valdeoro» se sustituye porque junto a un nombre de gestor es un cuasi-identificador. El importe se seudonimiza aquí por política del cliente; en otros casos se deja, porque el modelo lo necesita para razonar.

## 5. Contexto y control

- **Contexto (C):** la tabla de correspondencia vive en memoria de trabajo de la sesión (C2), cifrada y con caducidad. **Nunca** en memoria persistente (C3) ni en las trazas. Seudónimos nuevos por sesión: reutilizarlos entre sesiones permite al proveedor enlazar conversaciones.
- **Aprobación humana (O4):** solo en bloqueos. El usuario ve qué se ha detectado y puede retirar el dato o pedir una excepción registrada; nunca un «enviar igualmente» silencioso.
- **Hooks (O2) en flujos con agentes:** no basta con filtrar lo que escribe el usuario. Hay que cubrir cada vuelta del bucle agéntico (M3):
  - antes de cada llamada al modelo (prompt + historial + resultados de herramientas);
  - después de cada herramienta que lee datos internos (ficheros, MCP, bases de datos);
  - antes de cada herramienta que **saca** datos (búsqueda web, fetch de URL, envío de correo): un agente puede filtrar datos en una URL o en una consulta de búsqueda.
- **Dónde rehidratar:** solo al presentar al usuario. Si el agente va a **actuar** con datos reales (enviar el correo), la acción la ejecuta una herramienta local que rehidrata en el último momento; el modelo público nunca ve el valor.
- **Permisos (G1):** la salida a modelos públicos solo es posible a través de la pasarela (red, claves de API custodiadas por la pasarela, no por las aplicaciones). Sin esto, la pasarela es opcional y alguien se la saltará.

## 6. Evaluación

| Métrica | Umbral orientativo | Cómo |
|---|---|---|
| Recall de secretos | 100 % | corpus con claves y tokens sintéticos reales en formato |
| Recall de identificadores directos | ≥ 99 % por categoría | 200–500 textos reales etiquetados (tickets, correos, logs) |
| Precisión | ≥ 90 % | la sobreanonimización degrada la utilidad («Banco de España» no es una persona) |
| Utilidad | sin caída significativa | misma tarea con y sin pasarela, comparada con rúbrica (P6) |
| Rehidratación correcta | ≥ 99 % | marcadores alterados por el modelo, plurales, mayúsculas |
| Reidentificación | por debajo del azar razonable | ataque de prueba: pedir a un modelo que adivine persona, empresa o sede a partir del texto saliente |
| Latencia añadida (p95) | definir por caso | medir en trazas |

El conjunto de evaluación crece con cada bloqueo o fuga detectados en producción, igual que el catálogo de patrones en A7.

## 7. Operación

- **Trazas (G3):** por llamada: destino, usuario o agente, categorías detectadas y recuentos, acción, residuo, latencia. Muestreo periódico revisado por cumplimiento.
- **Coste (G4):** la capa determinista y el NER son baratos; el modelo local para cuasi-identificadores es el coste principal. Activarlo solo en orígenes de riesgo (texto libre de clientes, documentos), no en código o logs.
- **Responsable:** plataforma (pasarela y detectores) + DPO (política S1) + cada equipo (diccionarios internos y casos de evaluación).

---

## Opciones de implementación *[Volátil · diciembre 2026]*

| Opción | Dónde actúa | Notas |
|---|---|---|
| **Microsoft Presidio** (Analyzer + Anonymizer + Deanonymize) | librería / servicio propio | base abierta más usada; añadir reconocedores para DNI/NIE, IBAN español, pólizas, etc. |
| **LiteLLM proxy** con hook de Presidio previo a la llamada | pasarela | enmascarado para toda una flota de modelos sin tocar aplicaciones |
| **Pasarelas de IA con guardarraíles** (Langfuse AI Gateway, Bifrost, LangSmith LLM Gateway, Portkey…) | pasarela gestionada o autoalojada | comprobar si cubren respuestas, si permiten rehidratar y dónde guardan las trazas |
| **Servidor MCP de anonimización** | dentro del arnés del agente | útil para asistentes de escritorio o de código; la tabla queda en el servidor local |
| **Hooks del arnés** (envío del prompt, antes/después de herramientas en Claude Code, OpenCode u otros) | arnés de agente | necesario para cubrir resultados de herramientas y salidas por herramientas |

### Despliegue en el puesto del desarrollador (sin LLM ni pasarela central) *[Volátil]*

No hace falta un LLM local. El único «modelo» es un NER pequeño (spaCy, CPU), y es opcional si basta con regex. Tres niveles, de menos a más cobertura:

| Nivel | Qué cubre | Cómo | Modelo |
|---|---|---|---|
| 1. Bloquear | secretos e identificadores obvios en el prompt y en llamadas a herramientas | hook del arnés (envío del prompt / antes de herramienta) con regex + detector de secretos; salida con código de bloqueo | ninguno |
| 2. Seudonimizar a demanda | textos que el desarrollador pega (tickets, logs, correos) | CLI o servidor MCP de anonimización (p. ej. prompt-anonymizer, MIT, admite español) o Presidio como librería | NER spaCy `es_core_news_sm` opcional |
| 3. Transparente | todo el tráfico, incluidos los resultados de herramientas | proxy local (LiteLLM + Presidio, o el proxy de prompt-anonymizer) y la herramienta apuntando a él con su variable de URL base | NER opcional |

Limitaciones a tener en cuenta:
- **En Claude Code los hooks no reescriben.** El hook de envío del prompt puede bloquearlo o añadir contexto, pero no sustituir el texto; después de una herramienta solo se puede reemplazar la salida de herramientas MCP. La lectura nativa de ficheros no se anonimiza con hooks: bloquear la lectura de ficheros sensibles y leerlos mediante un MCP anonimizador, o usar el nivel 3.
- **En OpenCode 2 sí se puede reescribir:** los plugins de servidor tienen un gancho `context` que modifica la petición justo antes de enviarla al modelo, y `tool.execute.after`, que puede cambiar el resultado de una herramienta. Permite seudonimizar dentro del cliente (ver el marco de desarrollo con OpenCode).
- **Proxy transparente con agentes de código:** si los marcadores llegan a los argumentos de las herramientas (rutas, hosts, nombres), el proxy debe rehidratarlos también en las llamadas a herramientas, o el agente escribirá `<HOST_1>` en un fichero de configuración.
- **LLM Guard:** su detección de entidades está pensada para inglés; para español, Presidio con reconocedores propios.
- **Lo local se puede saltar.** Para una obligación corporativa (G1), el nivel 3 debería ser una pasarela central con las claves custodiadas; lo local sirve como primera barrera y para equipos pequeños.

### Chatbots web (Claude, ChatGPT, Gemini, Copilot…)

Aquí no hay API que interceptar: el punto de control (O2) pasa al navegador y la revisión humana (O4) la hace el propio usuario antes de enviar.

| Opción | Qué hace | Seudonimiza y restaura | Notas |
|---|---|---|---|
| Extensión en la web del chatbot | detecta al pegar o escribir, sustituye por marcadores, restaura en la respuesta | sí | muchas extensiones pequeñas y recientes con pocos usuarios: leen todo lo que pasa por la web del chatbot. Exigir código abierto, auditar y desplegar con lista permitida por política del navegador |
| «Mesa de preparación» aparte (web local, app de escritorio o página interna) | el usuario anonimiza, copia, pega en el chatbot, pega la respuesta y restaura | sí, manual | no toca el chatbot; fácil de auditar; admite diccionarios corporativos |
| DLP corporativo del navegador (p. ej. Microsoft Purview con Edge for Business y equipos gestionados) | bloquea pegar o subir datos sensibles a sitios de IA | no, solo bloquea | red de seguridad obligatoria; no ayuda a «preparar» el prompt |

Limitaciones específicas:
- **Adjuntos:** PDF, Word y capturas se saltan casi todas las herramientas de texto. Preparar el fichero aparte o bloquear la subida por DLP.
- **Consistencia en la conversación:** la tabla tiene que durar toda la conversación; si se regenera en cada mensaje, `<PERSONA_1>` cambia de significado.
- **Historial del chatbot:** lo enviado queda en su historial, memoria y proyectos. Complementar con plan de empresa y condiciones de no entrenamiento y retención.
- **Documentos y capturas:** no subir nunca el original. PDF, Word y PowerPoint → extraer el texto en local, anonimizarlo y pegar solo el texto (así no salen tampoco metadatos, cambios eliminados ni comentarios). Si el formato importa (contrato que hay que devolver), redactar en la propia aplicación con la herramienta de redacción real (en PDF, un rectángulo negro encima no borra el texto que hay debajo) y revisar metadatos con el inspector de documentos. Capturas y PDF escaneados → recortar y tapar zonas sobre una copia generada de nuevo (borra también los metadatos de la imagen), o pasar antes el texto por un OCR local y anonimizarlo como texto.
- **Prototipo:** «Mesa de anonimización» (repositorio propio, en preparación): página que funciona entera en el navegador. Detecta DNI/NIE, CIF, IBAN, tarjetas, correos, teléfonos, referencias, secretos, nombres (heurística) y diccionario corporativo; usa marcadores consistentes en toda la conversación; restaura la respuesta; extrae texto de PDF, DOCX y PPTX; y permite tapar zonas de capturas y páginas escaneadas.
- **Combinación recomendada:** DLP del navegador (bloqueo obligatorio) + mesa de preparación o extensión aprobada (seudonimización) + formación breve sobre cuasi-identificadores.

### Herramientas existentes *[Volátil · revisado en diciembre de 2026]*

| Familia | Ejemplos | Qué aportan | Qué vigilar |
|---|---|---|---|
| Plataformas de control del uso de IA (extensión + agente + consola) | Prompt Security (SentinelOne), Harmonic Security, Nightfall, LayerX (Akamai) | política central, redacción o bloqueo en línea en chatbots web y asistentes de código, avisos al usuario, auditoría, inventario de IA no autorizada | suelen redactar, bloquear o avisar, más que seudonimizar y restaurar; comprobar si clasifican en el equipo o en su nube; precio por usuario |
| DLP del ecosistema | Microsoft Purview (Edge for Business, Endpoint DLP) | probablemente ya licenciado; bloquea pegar o subir datos sensibles | no prepara el prompt, solo bloquea |
| Motores de desidentificación (para montar pasarela o tratar documentos) | Limina (antes Private AI) con PrivateGPT, Tonic Textual, Presidio (abierto; módulo de imágenes en beta) | reconocimiento contextual multilingüe, sustitución sintética consistente, PDF/DOCX/imágenes con OCR, despliegue propio | son piezas, no producto para el usuario final; hay que integrarlos |
| Extensiones ligeras para usuarios | Caviard, ChatWall, NoLeak, DataAnonymiser, FileFusion, PrivacyScrubber, promptonym (abierta) | seudonimizar y restaurar dentro de la web del chatbot | editores pequeños; una extensión con acceso a la web del chatbot puede leer los prompts; auditar antes de permitir |

Criterios de evaluación: identificadores españoles (DNI/NIE/CIF/IBAN con validación), recall por categoría con corpus propio en español, dónde se procesa (equipo, nube propia, nube del proveedor), si restaura la respuesta, cobertura de adjuntos y asistentes de código, y despliegue y bloqueo por política.

### Contexto: identificación indirecta, acumulada y por conocimiento del modelo

La detección por entidades (regex, NER, diccionarios) no ve el contexto. Riesgos que quedan fuera y cómo cubrirlos:

| Riesgo | Ejemplo | Medida |
|---|---|---|
| Identificación indirecta en un mensaje | «la jefa de servicio de la única oficina de Valdeoro que pidió la baja en marzo» | detector contextual con modelo **local** que evalúa el mensaje completo, devuelve riesgo y propone generalizaciones; revisión humana si el riesgo es alto |
| Efecto mosaico en la conversación | cada mensaje es inocuo, la suma identifica | evaluar el texto saliente junto con lo ya enviado en esa conversación; umbral de riesgo acumulado; proponer abrir conversación nueva |
| Conocimiento del propio modelo | cargos públicos, casos conocidos, sucesos en prensa | prueba de reidentificación: preguntar a un modelo local «¿quién podría ser?» antes de enviar, en casos de riesgo alto |
| Contexto del agente | historial, resultados de herramientas, ficheros leídos | la pasarela procesa el array completo de mensajes en cada vuelta con la misma tabla; anonimizar los resultados de herramientas antes de que entren al contexto |
| Sobreanonimización que destruye el contexto útil | el modelo pierde roles, relaciones u orden temporal | marcadores tipados con rol (`[PERSONA_1]`, gestor), desplazamiento de fechas que conserva intervalos en lugar de borrarlas, rangos para edades e importes |
| Mismo dato, distinto contexto | cargo público en ejercicio de sus funciones, datos ya publicados (BOE) | excepciones de política explícitas y registradas; por defecto, tratar como dato personal |

Evaluación: añadir al corpus casos de identificación indirecta y conversaciones de varios turnos; medir reidentificación, no solo recall de entidades.

### Matriz de cobertura por canal *[Volátil · diciembre 2026]*

Tres capas en todos los canales: (1) control de cuenta (solo cuentas corporativas con condiciones de no entrenamiento y retención), (2) inspección y anonimización del contenido, (3) descubrimiento del uso de IA no autorizada.

| Canal | Ejemplos | Punto de control | Anonimiza y restaura | Estado en esta ficha |
|---|---|---|---|---|
| Agentes de código con endpoint configurable | OpenCode, Claude Code | pasarela (URL base del proveedor) + permisos del agente (sin lectura de `.env`, secretos) + hooks | sí, en la pasarela | cubierto |
| Asistentes de IDE sin endpoint configurable | algunos asistentes integrados en IDE | controles empresariales del proveedor (exclusiones de contenido) o DLP de equipo | no | **hueco** |
| Aplicaciones y agentes propios | servicios que llaman a APIs de modelos | pasarela obligatoria + control de salida de red | sí | cubierto |
| Ingesta para RAG o ajuste | indexar documentos en un servicio externo | transformación por lotes (A5) antes de indexar | anonimiza, sin restaurar | parcial |
| Chatbots web | ChatGPT, Claude, Gemini en navegador | DLP del navegador + mesa o extensión aprobada | sí, manual o con extensión | cubierto |
| Apps de escritorio | ChatGPT Desktop, Claude Desktop | DLP de equipo (agente) o bloqueo y gestión de apps | no | **hueco** |
| Microsoft 365 Copilot | Copilot Chat, Copilot en Word/Excel/PowerPoint | Purview DLP para Copilot (bloquear prompts con tipos sensibles; excluir ficheros etiquetados; impedir búsqueda web con datos sensibles) + etiquetas de confidencialidad | no: bloquea | **hueco**, se gobierna con etiquetas y DLP, no con anonimización |
| Móvil y cuentas personales | apps móviles, cuentas gratuitas | MDM + control de cuenta (solo corporativas) | no | **hueco** |
| Agentes con conectores | proyectos, GPT personalizados, agentes de Copilot Studio que leen SharePoint, correo o bases de datos | permisos mínimos del conector + etiquetas; DLP en línea si existe | no aplica: el dato no pasa por un prompt | **hueco** |

Política para desarrollo: en código no seudonimizar identificadores (rompe el trabajo); proteger secretos, datos de clientes en fixtures, logs y volcados, y nombres de infraestructura interna. Complementar con escaneo de secretos antes de commit.

### Cuentas personales integradas en la plataforma

Cuando la plataforma usa las cuentas privadas de los usuarios (suscripciones de consumo o claves de API personales), la organización no tiene contrato de encargo con el proveedor, no controla el entrenamiento ni la retención y no puede auditar. **La anonimización pasa de ser una capa más a ser el control principal**, y hay que subir el listón.

**Marco (no es asesoramiento jurídico; lo decide el DPD):**
- Sentencia TJUE C-413/23 P (EDPS c. SRB, 4/9/2025): un dato seudonimizado puede no ser dato personal para el destinatario que no puede reidentificar razonablemente; para quien guarda la tabla sigue siéndolo. Apoya el diseño «la tabla nunca sale de la plataforma», pero en texto libre los cuasi-identificadores y el conocimiento del propio modelo hacen difícil alegar que el proveedor no puede reidentificar.
- *[Volátil]* Condiciones de consumo: en Claude (consumo), si el usuario permite el entrenamiento la retención es de 5 años; si no, 30 días. La organización no puede imponer ni verificar ese ajuste.
- La información confidencial no personal (borradores, seguridad, difusión limitada) no la resuelve la anonimización: se bloquea por política.

**Formas de integrar una cuenta personal** *[Volátil]*:

| Vía | Ejemplo | ¿Pasa por la pasarela? | Notas |
|---|---|---|---|
| Clave de API personal (BYOK) | clave de la consola del proveedor guardada en la plataforma | sí: anonimización completa en servidor | la mejor opción técnica; condiciones de API, no de consumo; custodiar claves por usuario |
| Inicio de sesión con suscripción en herramientas de terceros | «Sign in with ChatGPT» (Plus/Pro) en herramientas participantes, OpenCode | sí, si la plataforma o la herramienta es participante | revisar condiciones de uso profesional |
| Suscripción Claude (Pro/Max/Team) en OpenCode ≥ 2.2.3 | proveedor «Claude Agent»: OpenCode ejecuta el Claude Code oficial en local (Claude Agent SDK); Claude Code hace las llamadas al modelo y OpenCode pone herramientas, permisos y subagentes | por defecto **no** (la llamada sale de Claude Code a Anthropic); el proveedor `claude-agent` admite `baseURL` y cabeceras hacia un proxy, pero entonces se usa la credencial de la pasarela, no la suscripción personal (verificar) | en este modo Claude usa las herramientas y permisos de OpenCode y **no carga** ajustes, CLAUDE.md, hooks, MCP ni memoria de Claude Code → valen las reglas de OpenCode; el hueco es solo la salida al modelo. Anthropic no ha publicado un anuncio propio: confirmar condiciones antes de uso oficial |
| Suscripción Claude mediante plugins OAuth de terceros | plugins que reutilizan el token de Claude Pro/Max | — | prohibido por Anthropic (OAuth de consumo solo para Claude Code y Claude.ai); no usar |
| Suscripción Claude en claude.ai | web, escritorio | no | vía manual: mesa + pegar |
| Interfaz web, escritorio o móvil del proveedor | ChatGPT, Claude, Gemini | no | mesa o extensión aprobada obligatoria; DLP del navegador para forzar el camino |

**Plataforma OpenCode y Claude Code: equivalencia de controles** *[Volátil]*

- Claude Code **dentro** de OpenCode (Claude Agent): se aplican las reglas de OpenCode a herramientas y permisos; falta controlar la salida al modelo.
- Claude Code **por separado**: es otro cliente; las reglas de OpenCode no le afectan. Hay que replicarlas con la configuración gestionada de Claude Code (`managed-settings.json` en el equipo, válida con cualquier tipo de cuenta; o ajustes gestionados desde servidor en planes Team/Enterprise).
- Principio: poner la anonimización en la red, no en el cliente. Si solo la pasarela puede salir hacia los proveedores, cualquier cliente pasa por ella o no funciona; en los clientes solo quedan las reglas de herramientas, generadas desde una política única.

| Control | OpenCode | Claude Code (independiente) |
|---|---|---|
| Salida al modelo por la pasarela | `baseURL` del proveedor (también en `claude-agent`) | `ANTHROPIC_BASE_URL` + credencial de pasarela en el bloque `env` de la configuración gestionada |
| Prohibir lectura de secretos | permisos de herramientas en la configuración | `permissions.deny` (p. ej. `Read(./.env)`, `Read(./secrets/**)`) |
| Impedir que el usuario amplíe permisos | configuración central | `allowManagedPermissionRulesOnly`, `disableBypassPermissionsMode` |
| Filtros propios (detector de secretos y datos personales) | plugins | hooks gestionados + `allowManagedHooksOnly` (bloquean, no reescriben) |
| Servidores MCP permitidos | lista en la configuración | lista gestionada de MCP |
| Distribución | configuración en el repositorio / remota | fichero gestionado por sistema o ajustes gestionados desde servidor |
| Bloqueo de salidas directas | red: solo la pasarela llega a `api.anthropic.com`, `api.openai.com`, etc. | igual |

**Patrón general para todas las integraciones (sin quitar el acceso)**

El criterio no depende de la marca sino de **por dónde sale la llamada al modelo**:

| Tipo | Herramientas *[Volátil · dic. 2026]* | Qué se puede hacer |
|---|---|---|
| A. Endpoint configurable con clave de API | OpenCode; Claude Code (`ANTHROPIC_BASE_URL`); Codex CLI (`openai_base_url` o `model_providers`); Gemini CLI (`GOOGLE_GEMINI_BASE_URL` + clave de pasarela); GitHub Copilot con BYOK local o modelos personalizados de empresa | pasarela → seudonimización transparente y restauración |
| B. Inicio de sesión con suscripción | Codex con «Sign in with ChatGPT»; Gemini CLI con cuenta de Google (ignora la URL base y va directo); Claude Code/Claude Agent con suscripción; modelos alojados de Copilot | la llamada va directa al proveedor: no se seudonimiza en tránsito → higiene del entorno + reglas de herramientas + inspección en el equipo |
| C. Aplicación del proveedor (web, escritorio, IDE con backend fijo) | ChatGPT, Claude, Gemini, Copilot Chat, Cursor | exclusiones de contenido (Copilot Business/Enterprise), DLP de navegador o equipo en modo aviso, mesa o extensión para seudonimizar a mano |
| D. Copilotos dentro del propio tenant | Microsoft 365 Copilot, Gemini en Workspace | etiquetas de confidencialidad + DLP del propio ecosistema |

Reglas comunes:
1. **Higiene del entorno (el control más general):** sin datos reales en entornos de desarrollo (datos sintéticos), secretos en un almacén y no en ficheros, escaneo de secretos antes de commit, exclusiones de contenido. Lo que no está en el espacio de trabajo no lo puede enviar ningún asistente, con ninguna cuenta.
2. **Bloquear solo las API directas, no los productos:** desde los equipos, cerrar `api.openai.com`, `api.anthropic.com`, `generativelanguage.googleapis.com`… salvo para la pasarela. Así el tráfico con clave de API pasa por la pasarela y las aplicaciones de chat siguen disponibles (verificar qué endpoints usa cada inicio de sesión con suscripción antes de cerrar nada).
3. **Respuesta graduada, no prohibición:** secretos, categorías especiales y contenido clasificado → bloquear; resto de datos personales → avisar y ofrecer seudonimizar (mesa); todo lo demás → permitir y registrar.
4. **Una política, varios formatos:** generar desde un único fichero las reglas de OpenCode, Claude Code, Codex, Gemini CLI y Copilot, con el mismo detector.

**Endurecimiento para cuentas personales:**
1. Bloquear (no seudonimizar) secretos, categorías especiales y contenido clasificado o de difusión limitada.
2. Seudónimos nuevos en cada conversación; nunca reutilizados entre sesiones (el proveedor puede enlazarlas por la cuenta).
3. Generalizar los cuasi-identificadores de forma agresiva; revisión humana obligatoria antes de enviar.
4. La tabla de correspondencia nunca sale de la plataforma; restaurar solo dentro de ella.
5. Solo texto extraído: sin subir archivos originales.
6. Declaración del usuario al vincular la cuenta (entrenamiento desactivado, memoria desactivada, chats temporales) + formación; tratarla como no verificable.
7. Registro de lo que salió (categorías, recuentos, huella del texto) para rendir cuentas.
8. Prueba periódica de reidentificación sobre muestras reales.

### Despliegue en nube y Kubernetes *[Volátil]*

**Servicios gestionados (diciembre 2026):**

| Proveedor | Servicio | Español / IDs España | Reversible | Despliegue |
|---|---|---|---|---|
| AWS | Comprehend `DetectPiiEntities` | detección PII en inglés y español | no (devuelve posiciones; el mapeo lo hace tu código) | API |
| AWS | Bedrock Guardrails, `ApplyGuardrail` (sin invocar modelo; vale para modelos de otros proveedores) | probar | no: enmascara con `{NAME}`, `{EMAIL}` | API |
| Azure | AI Language PII (texto) y Document PII (PDF/Word, preview) | español; DNI reconocido mejor aislado que en párrafo: probar | no | API o **contenedor** (conectado o desconectado) → K8s propio |
| GCP | Sensitive Data Protection | infoTypes españoles (p. ej. `SPAIN_CIF_NUMBER`) | **sí**: cifrado determinista AES-SIV + `content.reidentify`, sin tabla que guardar | API |

**Pila propia en Kubernetes (soberana, válida también en nube privada):**
1. Pasarela: LiteLLM (guardrail Presidio, `output_parse_pii` para restaurar; probar la ruta del proveedor usado) o Kong AI Gateway Enterprise (AI Sanitizer, contenedor de PII propio).
2. Detección: Presidio analyzer + anonymizer con reconocedores españoles propios (DNI/NIE/CIF/IBAN con control, diccionarios), o contenedor PII de Azure / Limina.
3. Tabla de correspondencia: Redis con TTL y cifrado, o cifrado determinista con KMS.
4. Control de salida: NetworkPolicy / egress gateway; solo la pasarela llega a los proveedores; claves custodiadas en la pasarela.
5. Clientes: interfaz de chat interna, asistentes de código y agentes apuntando a la pasarela; la «mesa» para lo manual.
6. Trazas sin valores en claro (OpenTelemetry / Langfuse).
7. Alternativa que reduce el problema: modelo bajo control propio (modelos abiertos en GPU del clúster, o modelos gestionados en región UE con contrato) → la anonimización deja de ser la única barrera.

Nota: si el detector es un servicio del mismo proveedor de nube, el dato ya ha llegado a ese proveedor; la pasarela protege frente al proveedor del modelo y los registros, no frente a la nube. Los requisitos adicionales de cada contexto (seguridad, ubicación de los datos, contratación) están en los perfiles.

### Pasarela o aplicación

- **Pasarela:** centraliza el cumplimiento y la auditoría.
- **Capa de aplicación:** mejor cuando la decisión necesita contexto del negocio o hay que restaurar los datos para usuarios autorizados.
- **En la práctica:** la pasarela como red de seguridad obligatoria, y reglas en la aplicación donde hagan falta.

## Ocho preguntas de arranque

1. ¿Qué destinos públicos hay que cubrir y por qué vías se llega hoy a ellos?
2. ¿Qué entra en el contexto: solo lo que escribe el usuario, o también adjuntos y resultados de herramientas?
3. ¿Qué categorías bloquean, cuáles se seudonimizan, cuáles se generalizan? (firmado por el DPO)
4. ¿Hace falta rehidratar la respuesta? ¿Dónde y para quién?
5. ¿Qué diccionarios internos existen (clientes, empleados, proyectos, dominios) y quién los mantiene?
6. ¿Puede bloquearse la salida directa a los proveedores para que la pasarela sea obligatoria?
7. ¿Con qué corpus real se evalúa y quién lo etiqueta?
8. ¿Qué latencia y coste por llamada son aceptables?

## Encaja bien / encaja peor

**Encaja bien:**

- Asistentes internos que usan modelos públicos.
- Agentes que leen sistemas internos.
- Soporte, área legal y recursos humanos, con mucho texto libre.
- Desarrolladores que pegan logs y configuración.

**Encaja peor:**

| Situación | Alternativa |
|---|---|
| El valor de la tarea está en el dato identificativo (comprobar si una persona concreta aparece en una lista) | Modelo local o privado |
| El sentido del documento depende de cuasi-identificadores que no se pueden generalizar | Modelo privado o revisión humana |

---

### Fuentes

- CEPD, Directrices 01/2025 sobre seudonimización: https://www.edpb.europa.eu/our-work-tools/documents/public-consultations/2025/guidelines-012025-pseudonymisation_en
- Microsoft Presidio como guardarraíl de LLM: https://dev.to/bspann/presidio-as-an-llm-guardrail-gcf
- Enmascarado antes de un LLM externo (AWS Builder): https://builder.aws.com/content/3KRVrxhWdgefAOkPJtcTPaJBTh4/dont-send-that-to-the-llm-a-practical-guide-to-pii-masking
- Langfuse AI Gateway, guardarraíles (nov. 2026): https://langfuse.com/changelog/2026-11-27-ai-gateway-guardrails
- LangSmith LLM Gateway, redacción: https://docs.langchain.com/langsmith/llm-gateway-redaction
- Redacción en pasarela frente a aplicación (TrueFoundry): https://www.truefoundry.com/fr/blog/pii-redaction-llm-gateway-vs-application
- prompt-anonymizer (librería y servidor MCP): https://pypi.org/project/prompt-anonymizer/
- Evaluación de anonimizadores NER frente a LLM: https://arxiv.org/pdf/2602.12806
- Plugins de servidor de OpenCode (ganchos `context` y `tool.execute`): https://opencode.ai/docs/build/plugins/server/
