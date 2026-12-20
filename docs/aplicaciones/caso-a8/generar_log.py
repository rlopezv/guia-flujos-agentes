#!/usr/bin/env python3
# SPDX-License-Identifier: EUPL-1.2
"""Genera controlador.log, el log sintético del caso de A8.

Imita el formato logfmt del controlador de aplicaciones de Argo CD, pero los
mensajes, aplicaciones y direcciones son inventados. Determinista: siempre
produce el mismo fichero. Solo biblioteca estándar.
Uso: python3 generar_log.py
"""
import datetime
import hashlib
import pathlib

DIAS = [datetime.date(2026, 11, 16) + datetime.timedelta(days=i) for i in range(7)]
APPS = ["pagos", "catalogo", "facturas", "usuarios", "informes"]

# Líneas por día: (nivel, aplicación o None para repartir, mensaje, recuentos por día)
EVENTOS = [
    # Ruido conocido y estable
    ("info", None, "Reconciliation completed", [120] * 7),
    ("warning", None, "Cluster cache not ready, skipping reconciliation", [20, 18, 21, 19, 22, 20, 19]),
    ("warning", "informes", "Failed to get repository revision: context deadline exceeded", [4, 3, 5, 4, 3, 4, 4]),
    ("warning", "informes", "rpc error: code = DeadlineExceeded desc = repo-server request timed out", [3, 4, 3, 4, 4, 3, 4]),
    # Problema conocido que empeora en silencio
    ("warning", "catalogo", "Sync operation retrying after error ({n}/5)", [2, 2, 3, 5, 9, 15, 26]),
    # Problema nuevo: API obsoleta tras actualizar un chart
    ("warning", "pagos", "Resource uses deprecated API version policy/v1beta1, kind PodDisruptionBudget",
     [0, 0, 0, 6, 6, 6, 6]),
    # Error nuevo pero aislado
    ("error", "usuarios", "dial tcp 10.20.{n}.12:443: connect: connection refused", [0, 2, 0, 0, 0, 0, 0]),
    # Fallo de despliegue: Argo CD ya lo notifica (on-sync-failed) y va a triaje
    ("error", "facturas", "sync failed: ComparisonError: failed to load manifests: invalid YAML at line {n}",
     [0, 0, 0, 0, 0, 3, 0]),
]


def revision(texto):
    return hashlib.sha1(texto.encode()).hexdigest()[:10]


def main():
    lineas = []
    for d, dia in enumerate(DIAS):
        del_dia = []
        for e, (nivel, app, mensaje, recuentos) in enumerate(EVENTOS):
            for i in range(recuentos[d]):
                aplicacion = app or APPS[i % len(APPS)]
                texto = mensaje.format(n=(i % 5) + 1 if "{n}/5" in mensaje else 40 + i)
                del_dia.append((nivel, aplicacion, texto, e, i))
        paso = 86400 // len(del_dia)
        for k, (nivel, aplicacion, texto, e, i) in enumerate(sorted(del_dia, key=lambda x: (x[4], x[3]))):
            momento = datetime.datetime.combine(dia, datetime.time()) + datetime.timedelta(seconds=k * paso)
            lineas.append(f'time="{momento.isoformat()}Z" level={nivel} msg="{texto}" '
                          f'application=argocd/{aplicacion} revision={revision(f"{dia}{aplicacion}")}')
    destino = pathlib.Path(__file__).with_name("controlador.log")
    destino.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    print(f"{len(lineas)} líneas en {destino.name}")


if __name__ == "__main__":
    main()
