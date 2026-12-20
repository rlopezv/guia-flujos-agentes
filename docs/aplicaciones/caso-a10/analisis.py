#!/usr/bin/env python3
# SPDX-License-Identifier: EUPL-1.2
"""Análisis del caso de A10: reproduce todas las cifras del documento.

Uso: python3 analisis.py [solicitudes.csv]
Solo biblioteca estándar.
"""
import csv
import datetime
import pathlib
import statistics
import sys
from collections import defaultdict


def cargar(ruta):
    with open(ruta, encoding="utf-8") as f:
        filas = list(csv.DictReader(f))
    for r in filas:
        r["semana"] = 1 if r["id"].startswith("S1") else 2
        a = datetime.datetime.fromisoformat(r["apertura"])
        b = datetime.datetime.fromisoformat(r["resolucion"])
        r["transcurridas"] = (b - a).total_seconds() / 3600
        r["espera"] = float(r["horas_espera_usuario"])
        r["informadas"] = float(r["horas_resolucion"])
    return filas


def media(valores):
    return sum(valores) / len(valores)


def h(x):
    return f"{x:.1f}".replace(".", ",") + " h"


def main():
    ruta = sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).with_name("solicitudes.csv")
    filas = cargar(ruta)
    semanas = (1, 2)

    print("## 1. Lo que muestra el cuadro de mando")
    for s in semanas:
        g = [r for r in filas if r["semana"] == s]
        print(f"Semana {s}: {len(g)} solicitudes, media informada {h(media([r['informadas'] for r in g]))}")
        for t in sorted({r["tipo"] for r in g}):
            print(f"  {t}: media informada {h(media([r['informadas'] for r in g if r['tipo'] == t]))}")

    print("\n## 2. Comprobación de la definición")
    for s in semanas:
        g = [r for r in filas if r["semana"] == s]
        descuenta = sum(abs(r["informadas"] - (r["transcurridas"] - r["espera"])) < 1e-6 for r in g)
        no_descuenta = sum(abs(r["informadas"] - r["transcurridas"]) < 1e-6 and r["espera"] > 0 for r in g)
        con_espera = sum(r["espera"] > 0 for r in g)
        print(f"Semana {s}: con espera {con_espera}; informadas = transcurridas − espera en {descuenta}/{len(g)}; "
              f"incluyen la espera en {no_descuenta}/{con_espera}")

    for r in filas:
        r["trabajo"] = r["transcurridas"] - r["espera"]  # misma definición en las dos semanas

    print("\n## 3. Medias con la misma definición (sin espera)")
    totales = {}
    for s in semanas:
        g = [r for r in filas if r["semana"] == s]
        totales[s] = media([r["trabajo"] for r in g])
        print(f"Semana {s}: {h(totales[s])}")
    informado = {s: media([r["informadas"] for r in filas if r["semana"] == s]) for s in semanas}
    print(f"Aumento informado {h(informado[2] - informado[1])}; real {h(totales[2] - totales[1])}; "
          f"debido al cambio de medida {h((informado[2] - informado[1]) - (totales[2] - totales[1]))}")

    print("\n## 4. Descomposición por tipo: composición y tiempo por tipo")
    tipos = sorted({r["tipo"] for r in filas})
    cuota, med = defaultdict(dict), defaultdict(dict)
    for s in semanas:
        g = [r for r in filas if r["semana"] == s]
        for t in tipos:
            gt = [r["trabajo"] for r in g if r["tipo"] == t]
            cuota[s][t], med[s][t] = len(gt) / len(g), media(gt)
            print(f"Semana {s} {t}: {len(gt)} ({cuota[s][t]:.0%}), media {h(med[s][t])}, "
                  f"mediana {h(statistics.median(gt))}")
    composicion = sum((cuota[2][t] - cuota[1][t]) * med[1][t] for t in tipos)
    tiempo = sum(cuota[2][t] * (med[2][t] - med[1][t]) for t in tipos)
    print(f"Efecto composición {h(composicion)}; efecto tiempo por tipo {h(tiempo)}; "
          f"suma {h(composicion + tiempo)}")

    print("\n## 5. Solicitudes complejas por canal")
    for s in semanas:
        for c in sorted({r["canal"] for r in filas}):
            gt = [r["trabajo"] for r in filas if r["semana"] == s and r["tipo"] == "compleja" and r["canal"] == c]
            print(f"Semana {s} compleja {c}: {len(gt)}, media {h(media(gt))}, mediana {h(statistics.median(gt))}")


if __name__ == "__main__":
    main()
