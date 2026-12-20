# Plantilla: ficha de flujo

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Ninguno | Estable |

Copia este bloque para cada flujo nuevo. Se explica en la [guía](../guia/08-plantilla.md).

```markdown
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
- Arquetipo (A1–A11 o ninguno):
- Por qué este arquetipo (criterio de desempate aplicado, si lo hubo):
- Parámetros que lo configuran:
- Patrón principal (P1–P9):
- Patrones complementarios:
- Por qué este y no uno más simple:
- Tipo de comprobación (ejecutable / rúbrica / humana):
- Autonomía máxima (N0–N3):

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
- Personas afectadas: ¿trata datos personales? ¿decide o influye en decisiones sobre personas? ¿conversa con ellas? ¿publica contenido generado?
- Obligaciones que se derivan y cómo se cumplen (marco legal):

## 7. Evaluación
- Nº de casos de prueba:
- Métrica principal:
- Verificador de cada criterio (script / modelo calibrado / persona):
- Repeticiones por caso y regla de paso (todas / alguna):
- Umbral para pasar a producción:

## 8. Operación
- Trazas y alertas (G3):
- Coste estimado por ejecución (G4):
- Responsable del flujo:

Fórmula resumen: A_ / P_ + [H_, S_, O_, G_]
```
