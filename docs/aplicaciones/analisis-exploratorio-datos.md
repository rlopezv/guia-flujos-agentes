# A10 · Análisis exploratorio de datos

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Ninguno; datos y escenario sintéticos | Ejemplo ilustrativo; no validado en un caso real |

Este documento desarrolla [A10 · Análisis exploratorio de datos](../guia/07-arquetipos.md#a10--análisis-exploratorio-de-datos) con una pregunta que exige explorar, calcular y contrastar datos. El agente aporta cálculos reproducibles; una persona interpreta y valida las conclusiones.

## Cuándo encaja

- **Encaja bien:** una pregunta concreta y abierta sobre datos; no existe un informe preparado y hace falta explorar hipótesis.
- **Encaja peor:** una transformación que se repite igual (A5), un informe periódico ya definido (A5 + A2), datos que no pueden usarse en el entorno de análisis o conclusiones que el agente no puede validar.

## Caso aplicado: investigar un aumento del tiempo de resolución

Una persona de operaciones pregunta por qué aumentó el tiempo medio de resolución entre dos semanas, aunque el volumen de solicitudes no cambió. El conjunto es sintético, agregado y no contiene texto libre ni identificadores.

### Pregunta y datos

La pregunta es: **¿qué componente explica el aumento y qué no se puede concluir con estos datos?**

| Tipo de solicitud | Casos semana 1 | Media de resolución semana 1 | Casos semana 2 | Media de resolución semana 2 |
|---|---:|---:|---:|---:|
| Rutinaria | 80 | 2 h | 80 | 2 h |
| Compleja | 20 | 10 h | 20 | 20 h |
| **Total** | **100** | **3,6 h** | **100** | **5,6 h** |

Comprobación de las medias:

```text
Semana 1: (80 × 2 h + 20 × 10 h) / 100 = 3,6 h
Semana 2: (80 × 2 h + 20 × 20 h) / 100 = 5,6 h
Cambio:   5,6 h − 3,6 h = 2 h (+55,6 %)
```

### Flujo y comprobaciones

1. **Entender los datos:** comprobar columnas, unidades, recuentos, valores ausentes y que las dos semanas usan la misma definición de «resuelta».
2. **Calcular con código:** reproducir las medias ponderadas a partir de los datos de entrada; no promediar las medias de categorías sin ponderar.
3. **Contrastar:** comprobar que el total de casos coincide, comparar los resultados con una segunda agregación y repetir el cálculo.
4. **Presentar:** entregar tabla, fórmula, código o consulta reproducible, supuestos y límites.

El resultado permite afirmar que el aumento se concentra en la categoría compleja y que el volumen y la media rutinaria se mantienen. **No permite explicar por qué** aumentó el tiempo de esa categoría: para eso harían falta variables y una investigación adicional. La persona responsable valida si los datos y la interpretación responden a la pregunta.

### Diseño del flujo

- **Fórmula:** P7 acotado + H3[cálculo] + H2[origen de lectura] + G1[solo lectura] + C2[análisis de esta sesión] + O4[validación de conclusiones].
- **Herramientas:** lectura de una copia de datos sintéticos y ejecución de código en un entorno aislado; sin escritura en el origen ni acceso a red.
- **Límites:** máximo de pasos y de datos; detenerse y pedir aclaración si las definiciones no son comparables o faltan campos críticos.
- **Evaluación:** casos sintéticos con resultados calculables de antemano. Se verifica la igualdad de los cálculos, las unidades, la reproducción y que no se presente correlación o descomposición como causa.
- **Autonomía:** N2 para explorar y calcular dentro del entorno acotado. Una persona aprueba las conclusiones antes de usarlas.
- **Métrica:** cálculos reproducibles y correctos; errores de interpretación; conclusiones que exceden la evidencia.

Este caso es A10 y no A5: el entregable es una respuesta a una pregunta, no un conjunto de datos transformado para un destino. Tampoco es solo A2: el contenido depende de explorar y calcular antes de redactar.

## Fuentes

No se usan fuentes externas. El escenario, los datos y las cifras son sintéticos.

---

[← Índice de aplicaciones](README.md) · [Guía principal](../guia/01-vision-general.md) · [Asistente conversacional (A11) →](asistente-conversacional.md)
