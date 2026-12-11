# Arquetipos de flujo

La mayoría de los procesos de una organización encajan en seis arquetipos básicos, que a su vez se combinan en arquetipos compuestos como A7 ([migración asistida](../aplicaciones/migracion-asistida.md)). Un arquetipo fija la **estructura** (pasos y patrón) y deja **huecos** que se rellenan con parámetros para cada caso. Así se generaliza sin perder calidad: el esqueleto se reutiliza y el conocimiento específico entra por configuración y skills.

Notación: `S1[política]` significa "el elemento S1, rellenado con la política del caso concreto".

| Nivel | Qué se generaliza | Qué cambia en cada caso |
|---|---|---|
| **Patrón** | La forma del flujo (P1–P8) | Todo lo demás |
| **Arquetipo** | Secuencia de pasos, patrón y tipos de elementos | Parámetros, skills, fuentes, umbrales |
| **Componente** | Piezas concretas: un conector, una skill, un evaluador, un hook | Nada; se reutilizan tal cual |
| **Instancia** | Nada | Es el flujo concreto en producción: arquetipo + configuración |

### A1 · Triaje

- **Señal:** Llegan muchas entradas heterogéneas que hay que repartir o resolver.
- **Secuencia:** Recibir → Clasificar → Priorizar → Resolver o asignar → Escalar
- **Fórmula:** P3 + P2 por ruta + O3[evento] + H2[sistema origen] + S2[base de conocimiento] + S3[ejemplos por categoría] + O4[criterio de escalado]
- **Parámetros:** `fuente``categorías``reglas de prioridad``acción por ruta``escalado``modelo clasificador`
- **Métrica:** Acierto de categoría · urgencias no escaladas · tiempo a primera respuesta
- **Instancias:** Soporte al cliente, incidencias IT, solicitudes a RR. HH., cribado de CVs

### A2 · Producción documental

- **Señal:** Hay que generar un documento con estructura conocida a partir de datos.
- **Secuencia:** Brief → Recopilar datos → Borrador → Revisar contra rúbrica → Aprobar
- **Fórmula:** P2 + P6[rúbrica] + H2/H3[fuentes] + S1[guía del dominio] + S3[documentos modelo] + O4[aprobador]
- **Parámetros:** `tipo de documento``fuentes``plantilla``rúbrica``máx. iteraciones``aprobador`
- **Métrica:** Cumplimiento de rúbrica · ediciones humanas por documento
- **Instancias:** Informe mensual, propuesta comercial, acta de reunión, artículo de blog

### A3 · Investigación y síntesis

- **Señal:** Una pregunta abierta que exige consultar fuentes que no se conocen de antemano.
- **Secuencia:** Pregunta → Planificar fuentes → Buscar en paralelo → Verificar → Sintetizar
- **Fórmula:** P5 + O1[trabajadores] + H1[búsqueda] + C2[notas] + P6[verificación de datos]
- **Parámetros:** `pregunta``fuentes permitidas``nº máx. de subagentes``profundidad``formato de salida`
- **Métrica:** Afirmaciones con fuente verificada · cobertura frente a revisión experta
- **Instancias:** Análisis de competidores, vigilancia normativa, due diligence, estado del arte

### A4 · Revisión y conformidad

- **Señal:** Hay que comprobar un documento o entregable contra una política o norma.
- **Secuencia:** Recibir → Dividir por áreas → Revisar contra política → Informe de hallazgos → Decisión humana
- **Fórmula:** P4[por área] + S1[política] + S2[normativa] + P6[consolidación] + O4[decisión]
- **Parámetros:** `tipo de documento``áreas``política aplicable``niveles de severidad``umbral de decisión`
- **Métrica:** Hallazgos detectados frente a experto (recall) · falsos positivos
- **Instancias:** Contratos, facturas, auditoría de gastos, revisión de código, accesibilidad

### A5 · Transformación de datos

- **Señal:** Datos de un origen deben limpiarse, convertirse y llevarse a otro destino.
- **Secuencia:** Extraer → Limpiar → Transformar → Validar → Cargar o publicar
- **Fórmula:** P2 + H3[código] + H2[origen, destino] + O2[validaciones] + G2[controles de calidad]
- **Parámetros:** `origen``esquema destino``reglas de limpieza``validaciones``frecuencia`
- **Métrica:** Registros válidos · discrepancias frente a control manual
- **Instancias:** Conciliación bancaria, migración de CRM, cuadro de mando, consolidación de Excel

### A6 · Ejecución operativa

- **Señal:** Un evento obliga a realizar acciones en varios sistemas.
- **Secuencia:** Disparador → Comprobar condiciones → Actuar en sistemas → Confirmar → Registrar
- **Fórmula:** P2 (P7 si no hay API) + O3[evento] + H2/H4[sistemas] + G1[permisos] + O4[acciones irreversibles]
- **Parámetros:** `disparador``condiciones previas``acciones y sistemas``acciones con aprobación``registro`
- **Métrica:** Tareas completadas sin intervención · errores por acción
- **Instancias:** Alta de empleado, gestión de pedidos, reservas, cierre de cuentas

### A8 · Pasarela de control (candidato)

- **Señal:** Todo lo que entra o sale de un modelo debe inspeccionarse y, si hace falta, transformarse o bloquearse.
- **Secuencia:** Interceptar → Inspeccionar → Transformar o bloquear → Dejar pasar → Restaurar → Registrar
- **Fórmula:** P2 + O2[pasarela] + H3[detectores] + S1[política] + C2[estado de sesión] + G1[salida solo por la pasarela] + G3
- **Parámetros:** `destinos``puntos de inserción``categorías y acción``umbral de bloqueo``retención`
- **Métrica:** Recall por categoría · utilidad de la respuesta · latencia añadida
- **Instancias:** Seudonimización de consultas a modelos públicos ([ficha de anonimización](../fichas/anonimizacion.md)). Pendiente de la regla de tres: filtro de inyección de instrucciones, control de acciones irreversibles

### A9 · Desarrollo agéntico

Desarrollado en [Desarrollo agéntico](../aplicaciones/desarrollo-agentico.md).

- **Qué es:** Un agente modifica código y comprueba su propio trabajo ejecutando tests, compilación, linter o comprobación de tipos.
- **Señal:** Hay que cambiar código que tiene una verificación ejecutable.
- **Secuencia:** Especificar → Explorar → Planificar → Implementar en rama → Verificar → Revisar con otro agente → Proponer con evidencias → Aprobación humana
- **Fórmula:** P7[acotado] + H3[verificación ejecutable] + S1[contexto del repositorio] + O1[revisor independiente] + G1[permisos de comandos] + O4[fusión] + G2[tasa de aceptación]
- **Parámetros:** `comando de verificación``nivel de autonomía``límite de pasos``modelo por rol``comandos permitidos``criterio de revisión`
- **Métrica:** Cambios aceptados sin cambios mayores · retrabajo tras revisión · defectos escapados
- **Instancias:** Funcionalidad nueva, corrección de bugs, generación de tests, actualización de dependencias, corrección de vulnerabilidades, refactor local

> [!NOTE]
> **Por qué A9 admite un agente autónomo.** Es el único arquetipo en que el entorno dice al agente, en cada vuelta, si va bien. Con una verificación ejecutable fiable, P7 deja de ser el último recurso. Sin ella, el cambio vuelve a ser A2 (borrador revisado por una persona).

## Un arquetipo, dos instancias

El mismo arquetipo A1 configurado para dos departamentos. El esqueleto, los componentes y la forma de evaluar son idénticos; solo cambia la configuración.

**`a1-soporte-clientes.yaml`**

```text
arquetipo: A1-triaje
nombre: soporte-clientes
disparador: correo en soporte@empresa
entrada: conector-correo
clasificador:
  modelo: pequeño
  categorias: [facturación, técnica, baja, otros]
  ejemplos: skills/soporte/ejemplos
prioridad:
  urgente_si: [cliente premium, caída de servicio]
rutas:
  facturación: {herramienta: crm-lectura,
                accion: borrador}
  técnica:     {conocimiento: kb-producto,
                accion: borrador}
  baja:        {skill: retencion,
                accion: borrador}
  otros:       {accion: escalar}
aprobacion:
  revisar: todos
  auto_enviar_si: facturación y confianza > 0.9
evaluacion: evals/soporte-50-casos
```

**`a1-solicitudes-rrhh.yaml`**

```text
arquetipo: A1-triaje
nombre: solicitudes-rrhh
disparador: formulario de la intranet
entrada: conector-formularios
clasificador:
  modelo: pequeño
  categorias: [vacaciones, nóminas,
               certificados, conflicto]
  ejemplos: skills/rrhh/ejemplos
prioridad:
  urgente_si: [conflicto, baja médica]
rutas:
  vacaciones:   {herramienta: sistema-ausencias,
                 accion: responder}
  nóminas:      {conocimiento: politica-retributiva,
                 accion: borrador}
  certificados: {skill: generar-certificado,
                 accion: borrador}
  conflicto:    {accion: escalar}
aprobacion:
  revisar: nóminas, certificados
evaluacion: evals/rrhh-40-casos
```

## Biblioteca de componentes compartidos

Estas piezas se construyen una vez y se reutilizan entre arquetipos. Son la inversión que más rentabiliza la generalización.

| Componente | Tipo | Lo usan | Qué aporta |
|---|---|---|---|
| Clasificador con ejemplos | `M1` `S3` | A1, A4 | Clasificar cualquier entrada a partir de una lista de categorías y ejemplos. |
| Evaluador por rúbrica | `P6` | A2, A3, A4 | Puntuar un texto contra criterios configurables y devolver correcciones. |
| Skill de estilo corporativo | `S1` | A1, A2, A3 | Tono, terminología y formato de la organización en todo lo que se redacta. |
| Conectores de sistemas | `H2` | Todos | Acceso a correo, CRM, ERP, documentos, con permisos ya definidos. |
| Verificador de fuentes | `P6` `H1` | A3, A4 | Comprobar que cada afirmación tiene respaldo en una fuente citada. |
| Hook de envío externo | `O2` | A1, A2, A6, A8 | Bloquear cualquier envío fuera de la organización sin aprobación y seudonimizar lo que sale hacia modelos públicos ([ficha de anonimización](../fichas/anonimizacion.md)). |
| Paso de aprobación | `O4` | Todos | Presentar propuesta, motivo y opciones a una persona, y registrar la decisión. |
| Registro de trazas | `G3` | Todos | Formato común de logs para comparar flujos y detectar fallos. |

## Composición de arquetipos

Los procesos reales suelen encadenar arquetipos. La salida de uno es la entrada del siguiente, con un formato acordado entre ambos.

- **A1 → A2:** se clasifica una solicitud y se genera el documento que responde a ella (oferta, certificado).
- **A3 → A2:** se investiga y después se redacta un informe con formato corporativo.
- **A5 → A4 → A6:** se consolidan las facturas, se revisan contra la política y se lanza el pago de las aprobadas.

## Reglas para generalizar bien

- **Regla de tres.** Convierte un flujo en arquetipo solo después de haber construido dos o tres instancias parecidas.
- **Conocimiento en skills.** Lo específico del dominio va en skills y ejemplos, nunca dentro del esqueleto del flujo.
- **Interfaces fijas.** Cada paso recibe y devuelve un formato acordado, para poder cambiar uno sin tocar los demás.
- **Pocos parámetros.** Si un arquetipo necesita más de diez parámetros para cubrir un caso, probablemente son dos arquetipos.
- **Aprobación por instancia.** Dónde interviene una persona depende del riesgo del caso concreto, no del arquetipo.
- **Evaluación por instancia.** La métrica es del arquetipo; el conjunto de casos de prueba es de cada instancia.

---

<!-- navegación -->
[← Elegir el patrón](06-elegir-patron.md) · [Índice](../index.md) · [Plantilla de diseño de flujo →](08-plantilla.md)
