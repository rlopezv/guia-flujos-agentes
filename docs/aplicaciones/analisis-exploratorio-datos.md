# A10 · Análisis exploratorio de datos

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 21 de diciembre de 2026 | marzo de 2027 | Ninguno; datos y escenario sintéticos | Ejemplo ilustrativo; no validado en un caso real |

Este documento desarrolla [A10 · Análisis exploratorio de datos](../guia/07-arquetipos.md#a10--análisis-exploratorio-de-datos) con una pregunta que exige explorar, calcular y contrastar datos. El agente aporta cálculos reproducibles; una persona interpreta y valida las conclusiones.

## Cuándo encaja

- **Encaja bien:** una pregunta concreta y abierta sobre datos; no existe un informe preparado y hace falta explorar hipótesis.
- **Encaja peor:** una transformación que se repite igual (A5), un informe periódico ya definido (A5 + A2), datos que no pueden usarse en el entorno de análisis o conclusiones que el agente no puede validar.

## Caso aplicado: investigar un aumento del tiempo de resolución

Una persona de operaciones ve en el cuadro de mando que el tiempo medio de resolución de las solicitudes de soporte ha pasado de **3,6 h a 5,6 h** de una semana a la siguiente, un 56 % más, con el mismo volumen. Pregunta: **¿qué explica el aumento y qué no se puede concluir con estos datos?** El cuadro de mando solo muestra la media; no hay un informe que responda.

El agente recibe una copia de solo lectura con las 400 solicitudes de las dos semanas, una por fila. Los datos son sintéticos y no contienen texto libre ni datos personales.

| Columna | Contenido |
|---|---|
| `id` | Identificador de la solicitud |
| `apertura`, `resolucion` | Fecha y hora de apertura y de cierre |
| `tipo` | `rutinaria` o `compleja` |
| `canal` | `correo` o `formulario` |
| `horas_espera_usuario` | Horas en que la solicitud estuvo parada a la espera de la persona usuaria |
| `horas_resolucion` | Tiempo de resolución que calcula el sistema y que usa el cuadro de mando |

### 1. Entender los datos

El agente comprueba recuentos, valores ausentes y rangos, y reproduce la media del cuadro de mando: 3,6 h y 5,6 h. Al desglosarla por tipo aparece algo extraño:

| Media informada | Semana 1 | Semana 2 |
|---|---:|---:|
| Rutinaria | 2,0 h | 3,0 h |
| Compleja | 10,0 h | 13,4 h |

Las solicitudes rutinarias habrían tardado un 50 % más sin ningún cambio conocido en su gestión. Antes de buscar causas, el agente comprueba cómo se calcula `horas_resolucion`: lo recalcula a partir de las fechas y de la espera.

| Solicitudes con espera | Semana 1 | Semana 2 |
|---|---:|---:|
| Total | 50 | 50 |
| `horas_resolucion` incluye la espera | 0 | 50 |

**La definición cambió entre las dos semanas:** hasta el 8 de noviembre el sistema descontaba la espera de la persona usuaria; desde el 9, no. Como indica el diseño, el agente se detiene y pregunta (O4, modo *preguntar*). La persona responsable confirma que hubo una actualización del sistema ese día y decide que el análisis use la definición antigua para las dos semanas: tiempo de trabajo, sin espera.

### 2. Comparar con la misma definición

| | Semana 1 | Semana 2 | Diferencia |
|---|---:|---:|---:|
| Media informada | 3,6 h | 5,6 h | 2,0 h |
| Media con la misma definición | 3,6 h | 4,6 h | **1,0 h** |

La mitad del aumento no es real: es el cambio de medida.

### 3. Descomponer el aumento real

Con la definición homogénea, el agente separa dos efectos: cuántas solicitudes de cada tipo hubo (composición) y cuánto tardó cada tipo (tiempo por tipo).

| Tipo | Semana 1 | Semana 2 |
|---|---|---|
| Rutinaria | 160 (80 %), media 2,0 h | 150 (75 %), media 2,0 h |
| Compleja | 40 (20 %), media 10,0 h | 50 (25 %), media 12,4 h |

```text
Efecto composición = Σ (cuota₂ − cuota₁) × media₁
                   = (0,75 − 0,80) × 2 + (0,25 − 0,20) × 10 = 0,4 h
Efecto tiempo      = Σ cuota₂ × (media₂ − media₁)
                   = 0,75 × 0 + 0,25 × (12,4 − 10)           = 0,6 h
Suma               = 1,0 h  (coincide con el aumento real)
```

Hubo más solicitudes complejas (0,4 h) y las complejas tardaron más (0,6 h). Las rutinarias no cambiaron.

### 4. Localizar dónde se concentra

| Complejas | Semana 1 | Semana 2 |
|---|---|---|
| Por correo | 25, media 10,0 h | 30, media 10,0 h |
| Por formulario | 15, media 10,0 h | 20, media **16,0 h** |

Todo el aumento del tiempo por tipo está en las solicitudes complejas que llegan por el formulario.

### 5. Contrastar

- El script se ejecuta de nuevo desde los datos de entrada y da las mismas cifras.
- Los recuentos por grupo suman 200 por semana.
- Las dos partes de la descomposición suman el aumento real.
- Las medianas cuentan la misma historia, así que el aumento no se debe a unos pocos casos extremos: mediana de las complejas por formulario de 10,0 h a 16,0 h y de las rutinarias, 2,0 h en ambas semanas.

### 6. Lo que entrega el agente

> **Respuesta.** De las 2,0 h de aumento del cuadro de mando, **1,0 h se debe a un cambio en la forma de medir** (desde el 9 de noviembre el sistema no descuenta la espera de la persona usuaria). La hora restante se reparte entre **más solicitudes complejas** (0,4 h) y **más tiempo en las complejas que llegan por formulario** (de 10 h a 16 h, 0,6 h). Las rutinarias y las complejas por correo no cambian.
>
> **Lo que no se puede concluir.** Por qué tardan más las complejas por formulario: los datos no tienen variables para explicarlo. Si dos semanas son una tendencia o una fluctuación: hace falta una serie más larga. Si el aumento de complejas es real o un cambio de clasificación.
>
> **Para seguir.** Corregir el cuadro de mando o anotar el cambio de definición; revisar con el equipo qué cambió en el formulario; repetir el análisis con más semanas.
>
> **Método.** Datos, script y supuestos adjuntos; cifras reproducibles.

### Por qué este caso necesita A10

- **El cuadro de mando llevaba a una decisión equivocada.** Con la media sola, la respuesta natural habría sido reforzar todo el equipo. La mitad del problema era de medida y la otra mitad estaba en un canal concreto.
- **La pregunta no tenía un informe hecho.** El recorrido (detectar el cambio de definición, homogeneizar, descomponer, localizar) se decide sobre la marcha según lo que van mostrando los datos. Por eso el patrón es P7 acotado y no una secuencia fija.
- **La comprobación ejecutable sostiene la autonomía.** Cada cifra sale de un script que se vuelve a ejecutar, y eso permite N2 en el cálculo. La interpretación y la decisión sobre la definición siguen siendo humanas.
- **No es A5 ni A2.** El entregable es una respuesta a una pregunta, no datos transformados para un destino. Si el análisis se repitiera cada semana, pasaría a ser A5 + A2.

### Diseño del flujo

```mermaid
flowchart TD
  P["Pregunta: ¿qué explica el aumento?"] --> D["Comprobar datos y reproducir la media"]
  D --> C{"¿Cambió la definición de la medida?"}
  C -->|Sí| H["Pedir confirmación humana"]
  H --> N["Homogeneizar las semanas"]
  C -->|No| N
  N --> X["Desglosar y calcular con código"]
  X --> V["Contrastar recuentos, sumas y reproducibilidad"]
  V --> R["Presentar resultado, límites y método"]
  R --> A["La persona valida la interpretación"]
```

- **Fórmula:** P7 acotado + H3[cálculo] + H2[origen de lectura] + G1[solo lectura] + C2[cuaderno de análisis de esta sesión] + O4[definiciones y conclusiones].
- **Herramientas:** lectura de una copia de los datos y ejecución de código en un entorno aislado; sin escritura en el origen ni acceso a red.
- **Límites:** máximo de pasos y de datos. Detenerse y preguntar si las definiciones no son comparables entre periodos o faltan campos críticos.
- **Evaluación:** casos sintéticos con resultados calculables de antemano, incluidas trampas como la de este caso (cambio de definición, duplicados, unidades distintas). Se verifica que los cálculos coinciden y se reproducen, que se detecta la trampa antes de concluir y que no se presenta una descomposición o una correlación como causa.
- **Autonomía:** N2 para explorar y calcular dentro del entorno acotado. Una persona decide sobre las definiciones y aprueba las conclusiones antes de usarlas.
- **Métrica:** cálculos reproducibles y correctos; trampas detectadas; conclusiones que exceden la evidencia.

## Datos y código del caso

En la carpeta [`caso-a10/`](caso-a10/):

- `solicitudes.csv`: las 400 solicitudes sintéticas.
- `generar_datos.py`: genera el CSV de forma determinista.
- `analisis.py`: reproduce todas las cifras de este documento.

```bash
cd docs/aplicaciones/caso-a10
python3 analisis.py
```

Solo necesitan Python 3, sin dependencias.

## Fuentes

No se usan fuentes externas. El escenario, los datos y las cifras son sintéticos.

---

[← Catálogo de casos de uso](../guia/04-casos-de-uso.md) · [Mapa de casos aplicados](README.md) · [Asistente conversacional (A11) →](asistente-conversacional.md)
