# Perfil de ejemplo: Administración General del Estado

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | **Casi todo**: normas, guías y servicios cambian con frecuencia. Lo estable es la estructura (qué preguntar y dónde encaja en el marco) | Propuesta sin validar con un organismo. No es asesoramiento jurídico |

> Es un **perfil de organización** en el sentido del marco común de desarrollo ([marco](../ejemplos/opencode/marco.md), sección 2): fija qué accesos a modelos se admiten, qué controles aplican y qué requisitos debe cumplir el código. Cada ministerio u organismo lo concreta con su responsable de seguridad, su DPD y sus servicios jurídicos.
> Es uno de tres perfiles de ejemplo, con la misma estructura: **personal** ([personal](personal.md)), **empresa privada** ([empresa](empresa.md)) y **AGE**.
> Complementa la [ficha de anonimización](../fichas/anonimizacion.md) en lo relativo al sector público. Elaborado a partir de fuentes públicas; no refleja la situación de ningún organismo concreto.

---

## 1. Qué cambia respecto al marco general

| Tema del marco | En la AGE |
|---|---|
| Matriz clasificación × tipo de acceso ([marco](../ejemplos/opencode/marco.md#7-clasificación-acceso-y-seguridad)) | La clasificación del repositorio se deriva de la **categoría ENS** del sistema al que pertenece el código (sección 3) |
| Modelos públicos y cuentas personales (situación C de la guía de uso) | **Solo para consultas generales con suficiente nivel de abstracción** y para código ya publicado como abierto; nunca código, datos ni información del servicio (sección 4) |
| Modelos on-premise y corporativos | Preferencia por **servicios comunes** y modelos bajo control público; los de proveedores, solo con contrato y servicio con certificación ENS adecuada (secciones 6 y 7) |
| Requisitos del código (contrato mínimo del repositorio) | Se añaden ENS (desarrollo seguro), accesibilidad, interoperabilidad y lenguas cooficiales en `AGENTS.md` y en el agente revisor (sección 8) |
| Distribución del marco común | Candidato a **reutilización entre organismos** a través del Centro de Transferencia de Tecnología (sección 7) |
| Paso "Especificar" de A9 | **Desarrollo guiado por especificaciones** como práctica por defecto para funcionalidades y sistemas nuevos (sección 9) |
| Vibe coding | Solo prototipos desechables con datos sintéticos; nunca en sistemas de la Administración (sección 9) |
| Banco de pruebas y tabla de aptitud | Compartible entre organismos: cada uno tiene modelos distintos y todos se benefician de las mediciones de los demás |

---

## 2. Marco aplicable *[Volátil]*

| Norma o guía | Qué aporta a los flujos con agentes |
|---|---|
| **Esquema Nacional de Seguridad** (RD 311/2022) | Categoría del sistema (BÁSICA, MEDIA, ALTA) y medidas del anexo II. Las de desarrollo de aplicaciones y aceptación y puesta en servicio aplican igual al código generado por agentes |
| **CCN-STIC 863**, uso seguro de los sistemas de IA en el marco del ENS (CCN, noviembre de 2026) | No añade obligaciones: explica cómo cumplir las medidas del ENS cuando hay un modelo de IA en el sistema. Amplía el inventario (modelos, datos, cadena de terceros) y pide leer la categoría ENS junto con la clasificación del Reglamento de IA |
| **CCN-STIC 861** (IA ofensiva) y **CCN-CERT BP/36** | Amenazas que la IA multiplica; complementan a la 863 |
| **RGPD y LOPDGDD** | Sin datos personales reales en desarrollo; seudonimización y DPD del organismo |
| **Política de IA generativa de la AEPD** (27 de noviembre de 2025) | Política interna de la AEPD, no obligatoria para otros organismos. Útil como modelo: selección de soluciones, tratamiento de datos, diseño de casos de uso, supervisión humana y gobernanza |
| **Reglamento de IA** (UE 2024/1689, modificado por el Reglamento 2026/1744) | Alfabetización en IA del personal; alto riesgo aplazado a diciembre de 2027 (anexo III). Atención: el anexo III incluye el acceso a prestaciones y servicios públicos esenciales, la migración y la justicia, así que **lo que se desarrolla** puede ser de alto riesgo aunque el asistente de código no lo sea. Un organismo que despliega un sistema de alto riesgo debe hacer antes una **evaluación de impacto en los derechos fundamentales** (art. 27). Los asistentes que atienden a la ciudadanía deben informar de que son una IA desde agosto de 2026 (art. 50). Ver los [flujos que tratan datos de personas o deciden sobre ellas](../guia/11-marco-legal.md#flujos-que-tratan-datos-de-personas-o-deciden-sobre-ellas) |
| **Guía para la adopción ética de la IA en las Administraciones Públicas** (Ministerio para la Transformación Digital y de la Función Pública, noviembre de 2026) | Cómo aplica el Reglamento de IA a las administraciones según su papel (proveedor, responsable del despliegue), contratación, gobernanza de datos, supervisión humana y formación. Se actualizará periódicamente |
| **Ley de Contratos del Sector Público** (Ley 9/2017) | Todo acceso a modelos de proveedores requiere cobertura contractual |
| **Ley 40/2015**, arts. 157 y 158 | Reutilización de aplicaciones y transferencia de tecnología entre administraciones |
| **Accesibilidad** (RD 1112/2018) | Requisitos para sitios web y aplicaciones móviles del sector público, que el código generado debe cumplir |

---

## 3. Matriz de accesos derivada del ENS *(propuesta)*

La clasificación del repositorio se toma de la categoría ENS del sistema al que pertenece el código y de la información que maneja. Propuesta de partida, **a validar con el responsable de seguridad de cada organismo**:

| Clasificación del repositorio | On-premise o servicio común | Proveedor con contrato | Clave o suscripción personal |
|---|---|---|---|
| **Público** (código publicado como abierto) | Sí | Sí | Solo si el organismo lo admite expresamente |
| **Sistema ENS BÁSICA** | Sí | Con contrato y servicio con certificación ENS adecuada | Solo consultas abstraídas, sin código ni datos del sistema |
| **Sistema ENS MEDIA** | Sí | Con contrato y servicio certificado ENS MEDIA o superior | Solo consultas abstraídas, sin código ni datos del sistema |
| **Sistema ENS ALTA** | Sí, si el servicio está certificado para ALTA | Solo con servicio certificado ENS ALTA | Solo consultas abstraídas, sin código ni datos del sistema |
| **Información clasificada** | Fuera del alcance de este perfil | No | No |

Cuando el detector de la pasarela o el propio modelo es un servicio en la nube, el dato llega a ese proveedor: también ese servicio debe tener la certificación ENS que corresponda.

---

## 4. Cuentas personales y modelos públicos

**No hay una norma general que prohíba usar modelos públicos o cuentas personales.** Las restricciones proceden de:

- **Protección de datos:** con una cuenta personal no hay contrato de encargo de tratamiento ni garantías para transferencias fuera de la UE.
- **ENS:** el servicio que trata información de un sistema debe cumplirlo; una cuenta personal no es un servicio conforme.
- **Deber de sigilo** del personal público e **información clasificada:** protegen información que no es personal, y la seudonimización no la convierte en publicable.
- **Contratación:** la Administración no usa oficialmente servicios sin contrato.
- **Instrucciones internas** de cada organismo, que sí pueden prohibirlos expresamente. *[Volátil]* Ejemplos: la Instrucción 2/2026 del Consejo General del Poder Judicial limita la actividad jurisdiccional a los sistemas facilitados por las administraciones competentes o el propio Consejo, prohíbe introducir datos judiciales en sistemas no autorizados y permite usar otros sistemas para preparación o estudio con información de fuentes abiertas; la Diputación de Cádiz (noviembre de 2026) limita su uso a dos herramientas con cuentas corporativas y prohíbe introducir datos personales o sensibles en herramientas públicas.

Criterio del perfil:

| Uso | Modelos públicos o cuentas personales |
|---|---|
| **Consultas generales con suficiente nivel de abstracción** (cómo funciona algo, qué dice una norma, cómo resolver un tipo de problema, con ejemplos inventados) | **Sí. Es una buena práctica**, siempre que la instrucción del organismo no lo prohíba. Ver "Antes de anonimizar: abstraer" en la guía |
| Código ya publicado como abierto | Si el organismo lo admite |
| Casos con datos personales | Solo seudonimizados y si la política del organismo lo autoriza |
| Código, documentación o información no pública de sistemas de la Administración | No, aunque se seudonimice |
| Información clasificada | No, en ningún caso |
- Hipótesis: en la guía de uso, las situaciones más probables en la AGE son **A** (equipo gestionado) o **D** (sin modelos aptos todavía). Para la D, el marco sigue aportando las piezas que no dependen del modelo.

---

## 5. Datos y anonimización

- No consta un servicio común de la AGE para anonimizar las consultas a modelos públicos. *[Volátil]*
- **ADIA** (Asistente de Documentos con IA, Ministerio de la Presidencia, Justicia y Relaciones con las Cortes) *[Volátil]*: herramienta web de la Administración de Justicia para anonimizar y resumir documentos. Según el Ministerio, está disponible también para la ciudadanía y los profesionales en `adia.justicia.es`. Es un ejemplo sectorial: en las fuentes consultadas no consta un marco de uso para otros organismos de la AGE (condiciones, ENS, encargo de tratamiento).
- En desarrollo, la regla más eficaz es la higiene del entorno: datos sintéticos, secretos en un almacén, escáner de secretos.
- Si se usan modelos de proveedores, la pasarela de seudonimización de la ficha es obligatoria y su despliegue debe cumplir el ENS de la categoría correspondiente.

---

## 6. Modelos y servicios comunes *[Volátil]*

| Servicio | Estado conocido | Uso en el marco |
|---|---|---|
| **Plataforma Soberana de IA de la AGE** (Agencia Estatal de Administración Digital) | Suministro adjudicado en marzo de 2026 (expediente CEA747/2026). Prevista para desplegar modelos como ALIA y ofrecer IA generativa a organismos, sobre el CPD de El Escorial y NubeSARA. Disponibilidad efectiva: consultar al Centro de Servicios de la AEAD | Candidato a proveedor "on-premise o servicio común" en la matriz |
| **ALIA** | Familia pública de modelos abiertos en castellano y lenguas cooficiales | Pasar por el banco de pruebas para saber para qué roles es apto |
| **NubeSARA** | Nube de la Administración | Alojamiento de pasarela, detectores y modelos propios |

---

## 7. Proveedores y contratación

- El acceso a modelos de proveedores, pasarelas o herramientas de control requiere contrato. Revisar si existen acuerdos de contratación centralizada aplicables.
- La guía del Ministerio da criterios para planificar, evaluar riesgos y redactar pliegos alineados con el Reglamento de IA.
- Incluir en los pliegos: no uso de los datos para entrenamiento, retención, ubicación del tratamiento, certificación ENS del servicio, titularidad del resultado y obligaciones del proveedor sobre el uso de IA en desarrollos encargados.

### Reutilización entre organismos

- El marco común (agentes, comandos, skills, plantillas) y el banco de pruebas son buenos candidatos a publicarse en el **Centro de Transferencia de Tecnología** (Ley 40/2015, arts. 157 y 158).
- La **tabla de aptitud** del banco de pruebas es especialmente valiosa compartida: cada organismo tiene acceso a modelos distintos, y las mediciones de unos sirven a los demás.
- Antes de publicar, retirar cualquier configuración interna (proveedores, direcciones, políticas propias).

---

## 8. Código generado y seguridad

Se añaden a la sección "Límites" o "Convenciones" de `AGENTS.md` y al prompt del agente revisor:

| Requisito | Fuente | Qué comprobar |
|---|---|---|
| Desarrollo seguro | ENS, medidas de desarrollo de aplicaciones | Sin secretos en el código, validación de entradas, dependencias revisadas, pruebas antes de la puesta en servicio |
| Accesibilidad | RD 1112/2018 | Interfaces web y móviles conformes con los requisitos de accesibilidad aplicables |
| Interoperabilidad | Esquema Nacional de Interoperabilidad | Formatos y estándares exigidos |
| Lenguas cooficiales | Normativa del organismo | Textos de interfaz preparados para traducción |
| Reglamento de IA | Si el sistema desarrollado usa IA | Clasificación del sistema y obligaciones según la guía del Ministerio |

---

## 9. Desarrollo guiado por especificaciones y vibe coding

En la AGE, especificar antes de generar código no es solo una buena práctica: encaja con obligaciones que ya existen.

| Por qué en la AGE | Cómo lo aprovecha la especificación |
|---|---|
| **Trazabilidad y rendición de cuentas** | Cada requisito se puede vincular a su base normativa (la norma o el procedimiento que lo exige) y a los tests que lo comprueban |
| **Contratación** | Los pliegos de prescripciones técnicas ya son especificaciones. Si los desarrollos encargados entregan especificación, plan y criterios de aceptación en el repositorio, la recepción del contrato se puede comprobar contra ellos |
| **ENS: aceptación y puesta en servicio** | Criterios de aceptación definidos antes de implementar y pruebas que los comprueban dan la evidencia que piden las medidas de desarrollo y aceptación |
| **Reglamento de IA** | Si lo que se desarrolla es un sistema de IA de alto riesgo, la especificación alimenta la documentación técnica exigida |
| **Rotación y externalización** | El conocimiento queda en el repositorio, no en la empresa adjudicataria ni en la persona que se va |
| **Reutilización entre organismos** | Un sistema con especificación es mucho más fácil de reutilizar desde el Centro de Transferencia de Tecnología |
| **Requisitos transversales** | Accesibilidad, interoperabilidad, lenguas cooficiales y seguridad van en las reglas del proyecto ("constitución") y se aplican a toda especificación |

**Matices para no convertirlo en burocracia:**
- **Proporcional, no universal.** Especificar funcionalidades, sistemas nuevos y cambios que cruzan módulos. Las correcciones pequeñas, los refactors locales y los tests siguen el flujo normal de A9: la evidencia disponible no muestra mejora en esos casos.
- **Especificación anclada, no especificación como fuente.** El código y los tests son la verdad ejecutable; la especificación explica qué y por qué, y se actualiza en la misma PR que el código.
- **Corta.** De una a tres páginas, con "fuera de alcance" explícito. Si parece pseudocódigo, sobra detalle.
- **Revisada por una persona.** Una especificación equivocada que el código cumple da falsa confianza. La revisión humana de la especificación es el punto de control que más importa.
- **No duplicar el pliego.** La especificación del repositorio enlaza al pliego y a la norma; no los copia.

**Vibe coding:** útil para prototipos y exploración con datos sintéticos, fuera de cualquier sistema de la Administración. Un prototipo que se quiere llevar a producción empieza de nuevo por la especificación.

---

## 10. Lista de comprobación para un organismo

- [ ] Responsable de seguridad, DPD y servicios jurídicos identificados para el marco
- [ ] Matriz de accesos aprobada a partir de la propuesta de la sección 3
- [ ] Clasificación ENS de los repositorios
- [ ] Modelos disponibles: servicios comunes, propios y contratados; resultado del banco de pruebas
- [ ] Contratos revisados con las cláusulas de la sección 7
- [ ] Plan de alfabetización en IA del personal que usará los agentes
- [ ] Requisitos de la sección 8 incorporados a las plantillas de `AGENTS.md` y al agente revisor
- [ ] Criterio para cuándo es obligatorio especificar antes de implementar, y plantilla de especificación con las reglas del organismo
- [ ] Cláusula en los pliegos de desarrollo: entrega de especificación, plan y criterios de aceptación en el repositorio
- [ ] Decisión sobre publicar el marco común en el Centro de Transferencia de Tecnología

---

### Fuentes (consultadas en diciembre de 2026)

- Instrucción 2/2026 del CGPJ sobre sistemas de IA en la actividad jurisdiccional: https://www.boe.es/buscar/doc.php?id=BOE-A-2026-2205 y comentario: https://www.ospia.org/o-lab/comentario-a-la-instruccion-2-2026
- Instrucción de la Diputación de Cádiz sobre uso de IA: https://cadiznoticias.es/la-diputacion-limita-el-uso-de-inteligencia-artificial-a-dos-herramientas-y-obliga-a-revisar-cada-resultado/

- Desarrollo guiado por especificaciones en 2026, grados y críticas: https://dev.to/krlz/spec-driven-development-in-2026-what-it-is-the-tooling-and-how-teams-actually-use-it-2fk2
- Medición independiente del desarrollo guiado por especificaciones: https://uvik.net/blog/spec-driven-development-benchmark/
- Karpathy, del vibe coding a la ingeniería agéntica: https://businessdatasolutions.github.io/ai-wiki/sources/2026-04-29-andrej-karpathy-from-vibe-coding-to-agentic-engineering

- CCN-STIC 863, uso seguro de los sistemas de IA en el marco del ENS (resumen): https://legalauditors.es/ccn-stic-863-como-aplicar-las-medidas-del-ens-a-los-sistemas-de-inteligencia-artificial/
- Guía CCN-STIC 863 (PDF): https://www.ccn-cert.cni.es/es/800-guia-esquema-nacional-de-seguridad/7553-ccn-stic-863-uso-seguro-de-los-sistemas-de-inteligencia-artificial-en-el-marco-del-ens-pdf/file.html
- ADIA: Ministerio de Justicia, [*Inteligencia artificial en la Administración de Justicia*](https://www.mjusticia.gob.es/documents/d/asset-library-280387/202604_ia_administracion_de_justicia_alejandro_fernandez), abril de 2026 (funciones y acceso para ciudadanía y profesionales); Ministerio de Justicia, [*Boletín de la Dirección General de Transformación Digital*](https://www.mjusticia.gob.es/es/JusticiaEspana/ProyectosTransformacionJusticia/Documents/202406_Bolet%C3%ADn%20DG%20junio.pdf), junio de 2024 (versión 1 disponible en todo el territorio desde mayo de 2024)
- Guías CCN-STIC 861 y 862: https://www.ituser.es/ciberseguridad-aapp/2026/11/el-ccn-publica-dos-guias-para-adaptar-el-ens-a-las-amenazas-de-la-ia-y-la-computacion-cuantica
- Política de IA generativa de la AEPD: https://www.aepd.es/documento/politica-iag-aepd.pdf y https://www.legaltoday.com/legaltech/novedades-legaltech/la-aepd-publica-su-politica-interna-de-uso-de-inteligencia-artificial-la-primera-de-este-tipo-en-el-sector-publico-2025-11-27/
- Guía para la adopción ética de la IA en las AAPP: https://digital.gob.es/content/dam/portal-mtdfp/avance-digital/telecomunicacion-e-infraestructuras-digitales/estadisticas-e-informes/Guia-de-IA-en-las-AAPP.pdf y https://www.esmartcity.es/2026/11/24/nueva-guia-orientar-administraciones-publicas-adopcion-etica-ia
- Reglamento (UE) 2026/1744 (modificación del Reglamento de IA): https://lawandtechnology.eu/en/digital-omnibus-on-ai-official-journal-regulation-2026-1744/
- Aplazamientos del Reglamento de IA: https://www.gibsondunn.com/eu-ai-act-omnibus-agreement-postponed-high-risk-deadlines-and-other-key-changes/
- Plataforma Soberana de IA de la AGE (licitación): https://opendatalicit.com/licitaciones/19337698-plataforma-soberana-de-inteligencia-artificial-de-la-administracion-general-del
- CPD de El Escorial y plataforma pública de IA: https://www.datacentermarket.es/ciberseguridad/el-escorial-se-convierte-en-una-pieza-clave-de-la-nube-del-estado-y-de-la-futura-plataforma-publica-de-ia/
