# Marco legal y propiedad intelectual

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Todo el contenido normativo: se revisa cada trimestre | Orientativo; no es asesoramiento jurídico |

> [!NOTE]
> **No es asesoramiento jurídico.** Resume el marco español y europeo aplicable a diciembre de 2026 para orientar las preguntas que hay que hacer a los servicios jurídicos. Contenido volátil: revisar cada trimestre.

| Tema | Situación | Qué implica en los flujos |
|---|---|---|
| **Autoría del código generado** | La Ley de Propiedad Intelectual solo reconoce como autoras a personas físicas. El código generado sin aportación creativa humana difícilmente está protegido; la aportación humana (diseño, selección, modificación) sí puede estarlo | No dar por hecha la exclusividad sobre código generado. Dejar constancia de la aportación humana en la PR |
| **Software creado por personal asalariado** | Los derechos de explotación de un programa creado por una persona asalariada en el ejercicio de sus funciones corresponden al empleador, salvo pacto (art. 97.4 LPI) | Aplica a la parte humana del código. Revisar contratos con subcontratistas para que regulen el uso de IA y la titularidad |
| **Código y licencias de terceros** | Un modelo puede reproducir fragmentos de código con licencia | Escáner de licencias y de similitud en el pipeline; revisión de fragmentos largos; usar los filtros del proveedor si existen |
| **Condiciones del proveedor del modelo** | Titularidad del resultado, uso para entrenamiento, retención e indemnizaciones varían por proveedor y por tipo de cuenta (empresa o consumo) | Conocerlas antes de admitir un tipo de acceso en la matriz del marco |
| **Protección de datos** | RGPD y LOPDGDD | Sin datos personales reales en el entorno de desarrollo; seudonimización según la [ficha de anonimización](../fichas/anonimizacion.md) |
| **Reglamento europeo de IA** | Reglamento (UE) 2024/1689, modificado por el Reglamento (UE) 2026/1744. La obligación de alfabetización en IA aplica desde febrero de 2025. Las obligaciones de alto riesgo se aplazan a diciembre de 2027 (anexo III) y agosto de 2028 (anexo I) | Un asistente de código no suele ser de alto riesgo, pero lo que se desarrolla con él puede serlo. Formar a las personas que usan los agentes y documentarlo |
| **Responsabilidad por productos defectuosos** | La Directiva (UE) 2024/2853 incluye el software; plazo de transposición, 9 de diciembre de 2026 | El código generado tiene la misma responsabilidad que el escrito a mano. Revisión y pruebas igual de exigentes |
| **Ciberresiliencia** | Reglamento (UE) 2024/2847: notificación de vulnerabilidades explotadas desde el 11 de septiembre de 2026; aplicación general en diciembre de 2027 | Para quien comercializa productos con elementos digitales: inventario de componentes y gestión de vulnerabilidades también para lo generado por agentes |
| **Modelos públicos y cuentas personales** | No hay una norma general, europea ni española, que prohíba usarlos. Las restricciones vienen de la protección de datos (sin contrato de encargo de tratamiento), el deber de sigilo, la información clasificada, los secretos empresariales, la seguridad exigida a los servicios y las **instrucciones internas** de cada organización, que sí pueden prohibirlos | Admitidos para consultas generales con suficiente nivel de abstracción (ver [abstraer antes de seudonimizar](../fichas/anonimizacion.md#abstraer-antes-de-seudonimizar)). La seudonimización resuelve parte de lo relativo a datos personales, pero no la información confidencial que no es personal |
| **Sector público** | Requisitos adicionales: seguridad, contratación, reutilización, accesibilidad | Ver los [perfiles de organización](../perfiles/age.md) |

**Regla práctica:** el código generado es código de la organización, con la misma responsabilidad, revisión y pruebas que el escrito por personas. La PR indica que hubo asistencia de un agente.

## Flujos que tratan datos de personas o deciden sobre ellas

La tabla anterior se centra en el desarrollo. Cuando el flujo en funcionamiento trata datos personales, influye en decisiones sobre personas, conversa con ellas o publica contenido generado, aplican además otras obligaciones. Antes de diseñarlo, responde a cuatro preguntas:

| Pregunta | Si la respuesta es sí |
|---|---|
| ¿El flujo trata datos personales? | Base jurídica, minimización y contrato de encargo con el proveedor del modelo. Valora con el DPD si hace falta una evaluación de impacto (art. 35 RGPD) |
| ¿La decisión que afecta a una persona se basa únicamente en tratamiento automatizado y tiene efectos jurídicos o significativos? ¿Aunque una persona la firme, determina de hecho el resultado una puntuación o recomendación automática? | Valora si aplica el artículo 22 del RGPD. Por separado, comprueba si el ámbito es de alto riesgo según el Reglamento de IA. Ver el criterio de la guía, más abajo |
| ¿Conversa con personas? | Hay que informarles de que interactúan con un sistema de IA (art. 50 del Reglamento de IA) |
| ¿Genera contenido que se publica? | Revisa las obligaciones de transparencia del artículo 50 sobre contenido generado |

| Norma | Cuándo aplica | Qué implica en el flujo | Desde |
|---|---|---|---|
| **RGPD, art. 22** | Decisiones basadas únicamente en un tratamiento automatizado que producen efectos jurídicos o afectan de forma significativa a una persona | Solo con base en un contrato, una ley o el consentimiento explícito. Garantías: intervención humana, derecho a expresar su punto de vista y a impugnar la decisión, e información significativa sobre la lógica aplicada | En vigor |
| **RGPD, art. 35** | Tratamientos que probablemente entrañen un alto riesgo, en especial la evaluación sistemática de personas basada en un tratamiento automatizado | Evaluación de impacto antes de empezar el tratamiento, con el DPD | En vigor |
| **Reglamento de IA, anexo III** | Sistemas en ámbitos de alto riesgo: empleo (selección de personal, decisiones sobre la relación laboral, asignación de tareas y seguimiento del rendimiento o el comportamiento), acceso a prestaciones y servicios públicos esenciales, solvencia y seguros, educación, migración, justicia | Obligaciones para quien lo despliega: supervisión humana por personas competentes, registros, información a las personas afectadas o a la plantilla. Un sistema puede ser de alto riesgo aunque decida una persona, si su salida influye de forma material | 2 de diciembre de 2027 |
| **Reglamento de IA, art. 27** | Organismos públicos y entidades privadas que prestan servicios públicos y despliegan un sistema de alto riesgo | Evaluación de impacto en los derechos fundamentales antes del primer uso | 2 de diciembre de 2027 |
| **Reglamento de IA, art. 50** | Sistemas que interactúan con personas, generan contenido sintético o publican textos sobre asuntos de interés público | Informar de que se interactúa con una IA; marcar el contenido sintético; indicar que un texto publicado es generado salvo revisión humana con responsabilidad editorial | 2 de agosto de 2026 (marcado técnico: periodo transitorio hasta el 2 de diciembre de 2026 para sistemas ya comercializados) |

**Criterio de la guía.** No es una exigencia legal, sino la forma de diseñar estos flujos para que las obligaciones anteriores se puedan cumplir:

- **Si el flujo decide o influye de forma material en decisiones sobre personas, la autonomía máxima para esa decisión es N1.** El flujo recomienda y una persona decide, con criterio, tiempo y datos para discrepar: aprobar sin mirar no es intervención humana.
- **Se registra la recomendación, la decisión humana y su motivo.** Sin ese registro no se puede atender una impugnación ni medir cuánto se sigue la recomendación.
- **La evaluación se desglosa por grupos de personas** para detectar sesgos, además del acierto global.
- **Si el ámbito está en el anexo III, trátalo como alto riesgo** hasta que un análisis jurídico diga lo contrario. Las excepciones del artículo 6.3 (tareas procedimentales limitadas o preparatorias) no se aplican cuando el sistema elabora perfiles de personas.

**Arquetipos más expuestos:** A1 (cribado de candidaturas, solicitudes de prestaciones), A4 (revisión de expedientes de personas), A6 (acciones sobre cuentas o expedientes de personas), A8 (vigilar a personas, por ejemplo el rendimiento o el comportamiento de trabajadores), A10 (análisis con datos personales) y A11 (transparencia y memoria de la conversación).

## Fuentes

- [Real Decreto Legislativo 1/1996, texto refundido de la Ley de Propiedad Intelectual](https://www.boe.es/buscar/act.php?id=BOE-A-1996-8930), artículos 5 y 97.
- [Reglamento (UE) 2016/679, Reglamento General de Protección de Datos](http://data.europa.eu/eli/reg/2016/679/oj) y [Ley Orgánica 3/2018 (LOPDGDD)](https://www.boe.es/buscar/act.php?id=BOE-A-2018-16673).
- Tribunal de Justicia de la Unión Europea, [sentencia SCHUFA, asunto C‑634/21](https://curia.europa.eu/juris/document/document.jsf?text=&docid=280426&pageIndex=0&doclang=ES&mode=req&dir=&occ=first&part=1), 7 de diciembre de 2023: una puntuación puede ser una decisión automatizada si quien decide se apoya de forma determinante en ella.
- [Reglamento (UE) 2024/1689, de Inteligencia Artificial](http://data.europa.eu/eli/reg/2024/1689/oj).
- Comisión Europea, *AI Act Service Desk*, [ejemplos de alto riesgo en el ámbito del empleo](https://ai-act-service-desk.ec.europa.eu/en/employment-0), consultado en diciembre de 2026.
- Economist & Jurist, [*Verdades y mentiras del Ómnibus: ¿tengo que etiquetar el contenido generado con IA a partir del 2 de agosto de 2026?*](https://www.economistjurist.es/articulos-juridicos-destacados/verdades-y-mentiras-del-omnibus-tengo-que-etiquetar-el-contenido-generado-con-ia-a-partir-del-2-de-agosto-de-2026/): el Ómnibus no aplaza el artículo 50.
- [Reglamento (UE) 2026/1744, Ómnibus digital sobre IA](http://data.europa.eu/eli/reg/2026/1744/oj), publicado el 24 de julio de 2026: nuevo calendario de las obligaciones de alto riesgo.
- [Directiva (UE) 2024/2853, sobre responsabilidad por productos defectuosos](http://data.europa.eu/eli/dir/2024/2853/oj).
- [Reglamento (UE) 2024/2847, de Ciberresiliencia](http://data.europa.eu/eli/reg/2024/2847/oj).

---

<!-- navegación -->
[← Seguridad de los agentes](10-seguridad.md) · [Índice](../index.md) · [Buenas prácticas y antipatrones →](12-antipatrones.md)
