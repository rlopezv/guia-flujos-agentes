# Anonimización de consultas a modelos públicos

Implementación del componente compartido **hook de envío externo**: todo lo que sale hacia un modelo público pasa por una pasarela que retira datos personales, secretos e información confidencial, y restaura los datos reales en la respuesta.

**Fórmula:** `A5` + `A4` en línea / `P2` `O2` `H3` `S1` `S3` `C2` `G1` `O4` `G2` `G3`

|  | Seudonimización | Anonimización |
|---|---|---|
| **Qué hace** | Sustituye datos por marcadores y guarda la correspondencia para devolverlos en la respuesta | Elimina o generaliza sin vuelta atrás |
| **¿Sigue siendo dato personal?** | Sí, para quien tiene la tabla | No, si la reidentificación no es razonablemente posible |
| **Cuándo** | El usuario necesita la respuesta con los datos reales (correo a un cliente, informe) | Análisis, resúmenes, clasificación, donde los datos reales no aportan |

!!! note "Casi siempre es seudonimización reversible"

    Es una medida de seguridad y de privacidad desde el diseño, pero no sustituye la base jurídica ni el contrato con el proveedor. El texto libre nunca queda anonimizado al 100 %: los controles contractuales (sin entrenamiento, retención mínima, región) siguen siendo necesarios. La política la firma el delegado de protección de datos.

## El flujo

```mermaid
flowchart LR
  U["Prompt, adjuntos yresultados de herramientas"] --> I["Interceptar (O2)"]
  I --> D1["Detectar: reglas con validación,entropía, diccionarios (H3)"]
  D1 --> D2["Detectar: reconocimientode entidades local"]
  D2 --> P{"Decidir porpolítica (S1)"}
  P -->|secreto o categoría especial| B["Bloquear y avisar (O4)"]
  P -->|resto| T["Sustituir o generalizartabla en sesión (C2)"]
  T --> V{"Verificar residuo"}
  V -->|limpio| M["Modelo público"]
  V -->|quedan datos| B
  M --> R["Restaurar datos realessolo al presentar"]
  R --> L["Registrar sin valoresen claro (G3)"]
```

## Política por categoría

| Categoría | Ejemplos | Detección | Acción |
|---|---|---|---|
| **Secretos** | Claves de API, tokens, contraseñas, cadenas de conexión | Reglas + entropía | **Bloquear** y pedir que se retire |
| **Identificadores directos** | Nombre, documento de identidad, IBAN, tarjeta, correo, teléfono, nº de cliente | Reglas con dígito de control + entidades + diccionarios | Marcador tipado y consistente |
| **Categorías especiales** | Salud, afiliación, orientación, datos de menores | Entidades + modelo local | Bloquear o generalizar según política |
| **Cuasi-identificadores** | Cargo + sede, fechas exactas, edad, código postal | Modelo local + reglas | Generalizar (fecha → mes, edad → rango) |
| **Confidencial de negocio** | Clientes, proyectos en curso, cifras no publicadas | Diccionarios internos | Marcador (`<CLIENTE_A>`) |
| **Infraestructura** | Hosts, IP internas, rutas, nombres de almacenamiento | Reglas + diccionario de dominios | Marcador (`<HOST_1>`) |

## Ejemplo

**`Lo que escribe el usuario`**

```text
Redacta una respuesta a Lucía Fernández Ortega
(DNI 12345678Z, póliza HG-88213) que reclama el
reembolso de 412,50 € por la cancelación de su
vuelo del 14/03/2026 a Lisboa. Su gestor es
Andrés Molina, de la oficina de Valdeoro.
```

**`Lo que sale hacia el modelo público`**

```text
Redacta una respuesta a <PERSONA_1>
(<DOC_ID_1>, póliza <POLIZA_1>) que reclama el
reembolso de <IMPORTE_1> por la cancelación de su
vuelo de marzo de 2026 a <CIUDAD_1>. Su gestor es
<PERSONA_2>, de la oficina de <SEDE_1>.
```

Los marcadores son **tipados**, así que el modelo sabe que `<PERSONA_1>` es una persona y escribe "Estimada `<PERSONA_1>`". La fecha se **generaliza** en lugar de eliminarse. La sede se sustituye porque, junto al nombre del gestor, es un cuasi-identificador.

## Decisiones de diseño

- **Determinista, no agente.** Hace falta auditabilidad y baja latencia. Ningún paso lo decide el modelo público; un agente que decide qué ocultar no se puede certificar.
- **Cubrir todo el bucle agéntico.** No basta con el prompt del usuario: inspeccionar cada llamada al modelo, los resultados de herramientas que leen datos internos y las herramientas que sacan datos (búsquedas, URL, correo).
- **Tabla solo en la sesión.** Cifrada, con caducidad, nunca en memoria persistente ni en trazas. Marcadores nuevos en cada sesión para que el proveedor no enlace conversaciones.
- **Restaurar en el último momento.** Solo al presentar al usuario. Si hay que actuar con datos reales, lo hace una herramienta local; el modelo público nunca ve el valor.
- **Salida obligatoria por la pasarela.** Si las aplicaciones pueden llamar al proveedor directamente, alguien se saltará la pasarela. Las claves las custodia la pasarela y la red solo la deja salir a ella.
- **Bloquear con explicación.** El usuario ve qué se detectó y puede retirarlo o pedir una excepción registrada. Nunca un "enviar igualmente" silencioso.

## Dónde poner el punto de control

| Canal | Punto de control | ¿Seudonimiza y restaura? |
|---|---|---|
| **Agentes y aplicaciones con endpoint configurable** | Pasarela central + permisos del agente (sin lectura de ficheros de secretos) + hooks | Sí, de forma transparente |
| **Herramientas con inicio de sesión de suscripción** | La llamada va directa al proveedor: higiene del entorno, reglas de herramientas e inspección en el equipo | No en tránsito |
| **Chatbots web y aplicaciones del proveedor** | Prevención de fugas en navegador o equipo + herramienta de preparación o extensión aprobada | Sí, de forma manual |
| **Copilotos integrados en la suite ofimática** | Etiquetas de confidencialidad + prevención de fugas del propio ecosistema | No: bloquea |
| **Ingesta para búsqueda documental** | Transformación por lotes (A5) antes de indexar | Anonimiza, sin restaurar |

!!! note "Principio general"

    Poner la anonimización en la red, no en cada cliente: si solo la pasarela puede salir hacia los proveedores, cualquier herramienta pasa por ella o no funciona. Y el control más amplio es la higiene del entorno: lo que no está en el espacio de trabajo (datos reales, secretos en ficheros) no lo puede enviar ningún asistente.

## Evaluación

| Métrica | Umbral orientativo | Cómo |
|---|---|---|
| Recall de secretos | 100 % | Corpus con claves y tokens sintéticos en formato real |
| Recall de identificadores directos | ≥ 99 % por categoría | 200–500 textos reales etiquetados |
| Precisión | ≥ 90 % | La sobreanonimización degrada la utilidad |
| Utilidad | Sin caída significativa | Misma tarea con y sin pasarela, comparada con rúbrica (P6) |
| Restauración correcta | ≥ 99 % | Marcadores alterados por el modelo, plurales, mayúsculas |
| Reidentificación | Por debajo del azar razonable | Pedir a un modelo que adivine persona, empresa o sede a partir del texto saliente |

La ficha completa, con opciones de implementación, despliegue y la situación por canal, está en la [ficha de anonimización](../fichas/anonimizacion.md).
