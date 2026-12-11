# Plantilla: entrada de catálogo de migración

Una entrada por patrón del catálogo de una migración asistida (arquetipo A7). Se explica en [Migración asistida](../aplicaciones/migracion-asistida.md).

```yaml
id: CAP-XXX-00
titulo:
origen:        # cómo se hacía antes
señales:       # patrones detectables (regex, ficheros, ausencias)
riesgo:        # qué pasa si no se adapta
destino:       # cómo lo ofrece la plataforma nueva
cambio:        # qué hacer, con ejemplo antes/después
verificacion:  # cómo comprobar que quedó bien
severidad:     # bloqueante | pérdida | cambio | limpieza | recomendación
ambito:        # unidad | plataforma
estado:        # activa | en pruebas | pausada
```
