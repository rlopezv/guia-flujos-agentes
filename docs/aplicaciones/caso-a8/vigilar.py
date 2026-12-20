#!/usr/bin/env python3
# SPDX-License-Identifier: EUPL-1.2
"""Simula siete ejecuciones diarias de la vigilancia del caso de A8.

Reproduce todas las cifras del documento. Las reglas de esta simulación son
deterministas; en el flujo real, el modelo propone agrupaciones de mensajes y
redacta las alertas (ver el documento). Solo biblioteca estándar.
Uso: python3 vigilar.py [controlador.log]
"""
import pathlib
import re
import statistics
import sys
from collections import Counter, defaultdict

LINEA = re.compile(r'time="(?P<dia>\d{4}-\d{2}-\d{2})T[^"]*" level=(?P<nivel>\w+) msg="(?P<msg>[^"]*)" '
                   r'application=argocd/(?P<app>\S+)')

# Memoria del flujo (C3) al empezar la semana: agrupaciones confirmadas y estado de cada familia.
FAMILIAS = {
    "Cluster cache not ready, skipping reconciliation": "caché del clúster no lista",
    "Failed to get repository revision: context deadline exceeded": "timeouts del repo-server",
    "rpc error: code = DeadlineExceeded desc = repo-server request timed out": "timeouts del repo-server",
    "Sync operation retrying after error (<n>/<n>)": "reintentos de sincronización",
}
MEMORIA = {
    "caché del clúster no lista": {"estado": "aceptado", "umbral": 40, "historial": [20, 19, 21]},
    "timeouts del repo-server": {"estado": "aceptado", "umbral": 15, "historial": [7, 8, 7]},
    "reintentos de sincronización": {"estado": "vigilado", "historial": [2, 2, 2]},
}
# Lo que ya notifica Argo CD (on-sync-failed) no genera otra alerta: va a triaje (A1).
DERIVAR = re.compile(r"^sync failed:")
MINIMO_NUEVO = 5   # líneas en un día para alertar de algo nuevo
FACTOR = 2         # crecimiento que dispara una alerta


def firma(msg):
    """Normaliza los números sueltos para que el mismo mensaje cuente una sola vez."""
    return re.sub(r"\b\d+\b", "<n>", msg)


def decidir(familia, n, memoria, primeras_apariciones, resumen):
    estado = memoria.get(familia)
    if estado is None:  # nunca visto
        primeras_apariciones[familia] += 1
        if n >= MINIMO_NUEVO or primeras_apariciones[familia] >= 2:
            memoria[familia] = {"estado": "vigilado", "historial": [n], "alertado": n}
            resumen["alertas"] += 1
            return f"ALERTA nueva: «{familia}» ({n})"
        resumen["aislados"] += 1
        return f"aislado, se registra sin alerta: «{familia}» ({n})"
    previo = statistics.median(estado["historial"][-3:])
    estado["historial"].append(n)
    if estado["estado"] == "aceptado":
        if n > estado["umbral"]:
            resumen["alertas"] += 1
            return f"ALERTA por umbral: «{familia}» ({n})"
        return None
    if "alertado" in estado:
        if n >= FACTOR * estado["alertado"]:
            texto = f"ALERTA, empeora: «{familia}» ({n}; última alerta con {estado['alertado']})"
            estado["alertado"] = n
            resumen["alertas"] += 1
            return texto
        return None
    if n >= FACTOR * previo and n >= MINIMO_NUEVO:
        estado["alertado"] = n
        resumen["alertas"] += 1
        return f"ALERTA, crece: «{familia}» ({n}; mediana de los tres días previos {previo:g})"
    return None


def main():
    ruta = sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).with_name("controlador.log")
    por_dia = defaultdict(list)
    with open(ruta, encoding="utf-8") as f:
        for linea in f:
            m = LINEA.match(linea)
            por_dia[m["dia"]].append(m)
    memoria = {k: dict(v, historial=list(v["historial"])) for k, v in MEMORIA.items()}
    primeras_apariciones, resumen = Counter(), Counter()

    print("| Día | Líneas | warning o error | Decisión |")
    print("|---|---:|---:|---|")
    for dia in sorted(por_dia):
        lineas = por_dia[dia]
        relevantes = [m for m in lineas if m["nivel"] in ("warning", "error")]
        recuento, derivadas = Counter(), Counter()
        for m in relevantes:
            if DERIVAR.search(m["msg"]):
                derivadas[m["app"]] += 1
            else:
                f = firma(m["msg"])
                recuento[FAMILIAS.get(f, f)] += 1
        decisiones = [d for familia, n in sorted(recuento.items())
                      if (d := decidir(familia, n, memoria, primeras_apariciones, resumen))]
        for app, n in sorted(derivadas.items()):
            decisiones.append(f"a triaje, Argo CD ya lo notifica: sincronización fallida de {app} ({n})")
            resumen["derivados"] += 1
        resumen["lineas"] += len(lineas)
        resumen["relevantes"] += len(relevantes)
        print(f"| {dia} | {len(lineas)} | {len(relevantes)} | {'; '.join(decisiones) or '—'} |")

    print(f"\nTotal: {resumen['lineas']} líneas leídas, {resumen['relevantes']} de nivel warning o error, "
          f"{resumen['alertas']} alertas, {resumen['aislados']} aislado registrado, "
          f"{resumen['derivados']} derivado a triaje")
    print("\nRecuento diario por familia (sin los tres días previos de la memoria):")
    for familia, estado in memoria.items():
        historial = estado["historial"][3:] if familia in MEMORIA else estado["historial"]
        print(f"  {familia}: {historial}")


if __name__ == "__main__":
    main()
