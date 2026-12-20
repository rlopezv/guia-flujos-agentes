# Triaje de solicitudes de soporte

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Ninguno | Ejemplo ilustrativo |

**Resultado:** cada solicitud que llega al buzón de soporte queda clasificada, priorizada y con un borrador de respuesta en menos de cinco minutos. Bien hecho significa categoría correcta en el 95 % de los casos y ninguna urgencia sin escalar.

**Fórmula:** `P3` + `P2` por ruta + `O3` `H2` `S2` `S3` `O4` `G2` `G3`

```mermaid
flowchart LR
  E["Correo entrante(O3 evento)"] --> R{"Enrutadormodelo pequeño (P3)"}
  R -->|Facturación| F["Consultar cuenta (H2)→ borrador con S3"]
  R -->|Técnica| T["Buscar en base deconocimiento (S2) → borrador"]
  R -->|Baja| B["Datos del cliente (H2)→ oferta de retención"]
  R -->|Urgente / otros| H["Escalado directoa humano (O4)"]
  F --> Q["Revisión humanaantes de enviar (O4)"]
  T --> Q
  B --> Q
  Q --> S["Respuesta enviada+ traza (G3)"]
```

| Decisión | Elección | Motivo |
|---|---|---|
| Patrón | Enrutamiento + cadena corta por ruta | Los tipos de solicitud se conocen y cada uno sigue pasos fijos. No hace falta un agente autónomo. |
| Modelo | Pequeño para clasificar, mediano para redactar | La clasificación es sencilla y de alto volumen; la redacción necesita más criterio. |
| Herramientas | Conector del CRM en solo lectura | Necesita datos del cliente, pero no debe modificar nada. |
| Control humano | Revisión de todos los borradores al principio | Cuando las evaluaciones superen el umbral, se envían solos los de facturación simple. |
| Evaluación | 50 correos históricos etiquetados | Mide acierto de categoría y detección de urgencias antes de cada cambio. |

---

[← Índice de aplicaciones](README.md) · [Guía principal](../guia/01-vision-general.md) · [Ficha de anonimización](../fichas/anonimizacion.md)
