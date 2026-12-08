# Plantilla de diseño de flujo

Copia esta ficha para cada flujo nuevo. Rellenarla es el entregable de los pasos 1 a 6 del método. Si usas un arquetipo, la sección 4 se reduce a sus parámetros.

**`ficha-flujo.md`**

```text
# Flujo: [nombre]

| Revisado | Próxima revisión | Contenido volátil | Estado |
|----------|------------------|-------------------|--------|
|          |                  |                   |        |

## 1. Resultado
- Entregable:
- Destinatario:
- Frecuencia / disparador (O3):
- Criterio de "bien hecho":

## 2. Proceso actual
| Paso | Quién lo hace hoy | Tipo (mecánico / criterio / riesgo) |
|------|-------------------|--------------------------------------|
|      |                   |                                      |

## 3. Arquetipo y patrón
- Arquetipo (A1–A9 o ninguno):
- Parámetros que lo configuran:
- Patrón principal (P1–P7):
- Patrones complementarios:
- Por qué este y no uno más simple:

## 4. Composición por paso
| Paso | Modelo (M1) | Herramientas (H) | Conocimiento (S) | Salida |
|------|-------------|------------------|------------------|--------|
|      |             |                  |                  |        |

## 5. Contexto y control
- Qué entra en el contexto de cada paso (C):
- Memoria necesaria (C2 / C3):
- Puntos de aprobación humana (O4):
- Reglas fijas / hooks (O2):
- Permisos (G1):

## 6. Seguridad
- Contenido no confiable que lee el flujo:
- Canales de salida y cómo se controlan:
- Servidores MCP, plugins y skills de terceros:

## 7. Evaluación
- Nº de casos de prueba:
- Métrica principal:
- Umbral para pasar a producción:

## 8. Operación
- Trazas y alertas (G3):
- Coste estimado por ejecución (G4):
- Responsable del flujo:

Fórmula resumen: A_ / P_ + [H_, S_, O_, G_]
```

---

<!-- navegación -->
[← A7 · Migración asistida](09-migracion-asistida.md) · [Índice](../index.md) · [Triaje de solicitudes de soporte →](11-ejemplo-triaje.md)
