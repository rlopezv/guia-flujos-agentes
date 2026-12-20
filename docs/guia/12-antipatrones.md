# Buenas prácticas y antipatrones

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Ninguno | Estable |

Cada práctica aparece junto al error que evita, cómo se comprueba que se cumple y dónde se explica en la guía. Esta página no define reglas nuevas: reúne en un solo sitio las que la guía desarrolla en otras páginas, para usarla como lista de revisión de un diseño. Si una práctica no tiene un antipatrón claro, la columna «Evita» lleva un guion.

## Diseño

| Haz | Evita | Cómo sabes que lo cumples | Dónde |
|---|---|---|---|
| Define qué es un resultado correcto antes de construir nada | Empezar por el modelo, la herramienta o el número de agentes | La ficha de flujo tiene el criterio de «bien hecho» antes del primer prototipo | [Método](05-metodo.md) |
| Elige el arquetipo por lo que produce el flujo | **Arquetipo forzado**: encajar un proceso en un arquetipo que no produce lo que necesita | La ficha indica el arquetipo, o «ninguno» con el caso anotado | [Arquetipos](07-arquetipos.md#elegir-un-arquetipo) |
| Empieza por el patrón más simple que resuelva el caso y sube solo si las *evals* lo justifican | **Multiagente por defecto**: añade coste y puntos de fallo | La ficha justifica el patrón frente a uno más simple con resultados de evaluación | [Elegir el patrón](06-elegir-patron.md) |
| Fija el techo de autonomía según el tipo de comprobación disponible | **Autonomía sin comprobación**: dar libertad al agente cuando nada le dice si va bien | La ficha indica el tipo de comprobación y un nivel N0–N3 coherente con él | [Comprobación y autonomía](07-arquetipos.md#comprobación-y-autonomía) |
| Pon la intervención humana donde el error es caro o irreversible | **Aprobar todo o nada** | Cada punto de aprobación de la ficha tiene un motivo: coste del error o irreversibilidad | [O4](03-elementos.md#o4--intervención-humana) |
| Usa P9 solo cuando los criterios de varias especialidades interactúan | **Debate como adorno**: más turnos y coste sin mejor resultado | Una evaluación muestra que P9 mejora a P4 o P6 con la misma calidad de partida | [P9](03-elementos.md#p9--deliberación-en-grupo) |
| En P8, fija destinos permitidos, quién es responsable en cada momento y cuándo se para | ***Handoffs* en círculo**: agentes que se devuelven el caso sin avanzar | El contrato de *handoff* incluye esos tres elementos y las trazas no muestran ciclos | [P8](03-elementos.md#p8--handoff-entre-pares) |

## Construcción

| Haz | Evita | Cómo sabes que lo cumples | Dónde |
|---|---|---|---|
| Describe cada herramienta como para una persona nueva: qué hace, cuándo usarla y qué devuelve | **Herramientas mal descritas**: si una persona no lo entendería, el modelo tampoco | Alguien ajeno al flujo sabe cuándo usar cada herramienta leyendo solo su descripción | [H1](03-elementos.md#h1--herramientas-tools) |
| Haz que cada herramienta devuelva solo los campos que el paso necesita | Herramientas que vuelcan registros completos al contexto, con datos que el modelo no necesita y que podría sacar fuera | Las salidas de las herramientas tienen campos definidos y los datos personales llegan ya seudonimizados | [Elementos](03-elementos.md#h1--herramientas-tools) |
| Da a cada paso solo el contexto que necesita: filtra, resume o delega en subagentes | **Contexto saturado**: volcar documentos y resultados completos degrada la calidad | Las trazas muestran qué entra en cada paso y no hay documentos completos sin motivo | [C1](03-elementos.md#c1--ventana-de-contexto) |
| Pon a todo bucle límite de pasos, límite de presupuesto y una definición de terminado | **Sin criterio de parada** | La configuración tiene los tres límites y una ruta segura al alcanzarlos | [Costes](14-costes.md#limita-el-gasto-y-la-demora) |
| Resuelve con código o reglas lo que no requiere criterio | Usar el modelo para lo que resuelve una regla, como detectar un despliegue fallido | Ninguna llamada al modelo hace una validación que podría hacer un script | [Costes](14-costes.md#limita-el-gasto-y-la-demora); [dónde vive la lógica](15-arquitectura.md#dónde-vive-la-lógica-modelo-script-o-hook) |
| Trata los scripts de las *skills* y los comandos como código: contrato, pruebas y revisión | Scripts improvisados que nadie prueba y que el agente llama con argumentos distintos en cada ejecución | Cada script tiene pruebas con casos fijos y un error legible; un comando o un *hook* lo ejecuta cuando el resultado no puede depender de que el modelo lo recuerde | [Cómo desarrollar los scripts](15-arquitectura.md#cómo-desarrollar-los-scripts) |
| Usa en cada paso el modelo más pequeño que mantenga el umbral de calidad | **Modelo grande en todos los pasos** | Hay una evaluación por paso con el modelo elegido | [Costes](14-costes.md) |

## Evaluación

| Haz | Evita | Cómo sabes que lo cumples | Dónde |
|---|---|---|---|
| Mantén un conjunto fijo de casos y evalúa cada cambio contra él | **Iterar sin *evals***: cada cambio arregla un ejemplo y rompe otro | Cada cambio del flujo va acompañado del resultado de la evaluación | [Método](05-metodo.md) |
| Incluye al menos 20 casos de cada tipo crítico (urgencias, casos que deben escalarse) | Dar por bueno un 100 % de acierto sobre cinco casos | El conjunto de evaluación indica cuántos casos tiene de cada tipo | [Método](05-metodo.md) |
| Incluye en las *evals* casos cuya respuesta correcta es «no consta» | **Premiar la invención**: si todos los casos tienen respuesta, inventar puntúa mejor que reconocer que falta un dato | Hay casos sin respuesta en las fuentes y el agente los resuelve con «no consta» o escalando | [Cuando falta un dato](10-seguridad.md#cuando-al-agente-le-falta-un-dato) |
| Verifica con quien no hizo el trabajo y calibra al juez antes de fiarte de él | **Autoaprobación**: el agente revisa su propio trabajo en el mismo contexto, o un juez que nunca se ha contrastado con personas decide qué pasa | El verificador trabaja en otro contexto, sin la explicación del ejecutor, y su acuerdo con una muestra revisada por personas está medido | [Verificación](16-verificacion.md#quién-verifica) |
| Repite cada caso de las *evals* y exige que pase todas las veces antes de subir la autonomía | Dar por fiable lo que acertó una vez | Cada caso crítico se ejecuta al menos tres veces y la regla de paso es acertar en todas | [Variación entre ejecuciones](16-verificacion.md#medir-la-variación-entre-ejecuciones) |
| Compara opciones por el coste por resultado aceptado | Comparar solo la factura por ejecución | El registro de la decisión incluye la tasa de aceptación y el coste total del periodo | [Costes](14-costes.md#compara-por-resultado-aceptado) |
| Revisa la evidencia (diff, datos, pruebas), no la explicación del agente | **Revisar el relato**: aprobar porque la explicación convence | La aprobación registra qué se comprobó | [Seguridad](10-seguridad.md) |

## Seguridad y personas

| Haz | Evita | Cómo sabes que lo cumples | Dónde |
|---|---|---|---|
| Rompe la combinación peligrosa con permisos y canales de salida | **Confiar en el prompt como defensa** | Ningún agente tiene a la vez datos privados, contenido no confiable y salida al exterior | [Seguridad](10-seguridad.md) |
| Da a cada agente sus propios permisos mínimos y, si deben ser distintos de verdad, su propia credencial | **Permisos heredados**: el agente que recibe un *handoff* actúa con los permisos del más privilegiado; dos agentes con la misma credencial tienen el mismo acceso real, se llamen como se llamen | Los permisos se definen por agente, no por sesión; lo crítico lo impide la credencial, no solo la configuración del *harness* | [Seguridad](10-seguridad.md); [identidad, contrato y permisos](15-arquitectura.md#identidad-contrato-y-permisos) |
| Anonimiza antes de que el dato salga, nunca pidiéndoselo al modelo externo | **Pedir al modelo externo que anonimice**: el dato ya ha salido al pedirlo | Los prompts de anonimización solo se ejecutan en modelos locales o gobernados y devuelven fragmentos, no texto reescrito | [Ficha de anonimización](../fichas/anonimizacion.md#prompts-detectar-en-local-y-avisar-no-proteger) |
| Busca fuera sin el contexto interno | Consultas de búsqueda con nombres, cifras o fragmentos de la organización | La búsqueda externa la hace un agente sin acceso a datos internos y sus consultas pasan por el filtro de salida | [Cuando falta un dato](10-seguridad.md#cuando-al-agente-le-falta-un-dato) |
| Protege lo crítico fuera del agente, por ejemplo la rama principal en el servidor | Fiarlo todo a reglas de texto en la configuración del agente | Un push forzado a la rama principal se rechaza aunque el agente lo intente | [Marco con OpenCode](../ejemplos/opencode/marco.md#7-clasificación-acceso-y-seguridad) |
| Si el flujo decide sobre personas, limita la autonomía a N1 y registra la decisión humana | Sellar la recomendación del agente sin revisarla | Hay registro de recomendación, decisión y motivo, y la evaluación se desglosa por grupos | [Marco legal](11-marco-legal.md#flujos-que-tratan-datos-de-personas-o-deciden-sobre-ellas) |
| Informa a las personas de que conversan con una IA | — | El asistente se presenta como sistema de IA al empezar | [Marco legal](11-marco-legal.md#flujos-que-tratan-datos-de-personas-o-deciden-sobre-ellas) |

## Operación

| Haz | Evita | Cómo sabes que lo cumples | Dónde |
|---|---|---|---|
| Haz que cada ejecución programada informe de su resultado y de sus errores | **Flujos programados mudos** | Cada ejecución deja traza y avisa si falla | [G3](03-elementos.md#g3--observabilidad) |
| Antes de producción, ten trazas, umbral de paso y una persona responsable | **Prototipo eterno**: funciona en demostraciones pero nunca entra en producción con garantías | La sección de operación de la ficha de flujo está completa | [Plantilla](08-plantilla.md) |
| En la vigilancia, revisa cada cierto tiempo qué alertas fueron útiles | Alertar tanto que nadie lea las alertas | Hay una métrica de alertas útiles sobre el total y se revisa | [A8](07-arquetipos.md#a8--vigilancia-y-alerta) |

## Fuentes

- Anthropic, [*Building effective agents*](https://www.anthropic.com/engineering/building-effective-agents), diciembre de 2024: empezar por lo más simple y diseñar con cuidado la interfaz de las herramientas.
- Anthropic, [*Writing effective tools for agents — with agents*](https://www.anthropic.com/engineering/writing-tools-for-agents): descripciones y respuestas de las herramientas.
- Anthropic, [*Best practices for Claude Code*](https://code.claude.com/docs/en/best-practices): el contexto se llena rápido y la calidad baja al llenarse.
- Simon Willison, [*The lethal trifecta for AI agents*](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/), junio de 2025.

---

<!-- navegación -->
[← Marco legal y propiedad intelectual](11-marco-legal.md) · [Índice](../index.md) · [Correspondencia con otros catálogos →](13-otros-catalogos.md)
