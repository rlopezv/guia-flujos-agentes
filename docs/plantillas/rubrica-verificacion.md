# Plantilla: rúbrica de verificación

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Ninguno | Sin validar en un caso real |

Opcional. Sirve para que un modelo o una persona verifique un resultado con criterios binarios, y para calibrar al juez antes de fiarse de él. Criterios y calibración se explican en [verificar el trabajo de los agentes](../guia/16-verificacion.md).

```markdown
# Rúbrica: <resultado que se verifica>

| Versión | Responsable | Verificador | Calibrada el | Acuerdo con personas |
|---|---|---|---|---|
| | | script / modelo / persona | | % por criterio |

## Qué recibe el verificador
El resultado y la evidencia (datos, fuentes, diff). No recibe la explicación del ejecutor.

## Criterios
Uno por fila, binarios y observables en el resultado. Marca los críticos.

| Código | Criterio | Crítico | Cómo se comprueba | Verificador |
|---|---|---|---|---|
| R-1 | <El resultado cita la fuente de cada cifra> | sí / no | <script / juez / persona> | |
| R-2 | | | | |

## Salida del verificador
Una entrada por criterio, con este formato:
- criterio: R-1
- razonamiento: <por qué, antes del veredicto>
- evidencia: <fragmento exacto que lo justifica>
- veredicto: cumple / no cumple

## Calibración
- Muestra revisada por personas: <n> casos, fecha.
- Acuerdo por criterio: R-1 <%>, R-2 <%>.
- «Cumple» falsos en criterios críticos: <n>.
- Se recalibra al cambiar: modelo, rúbrica, tipo de entrada.
```

Si un criterio se puede comprobar con un script, no se lo encargues a un modelo.
