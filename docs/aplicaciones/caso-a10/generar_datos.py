#!/usr/bin/env python3
# SPDX-License-Identifier: EUPL-1.2
"""Genera solicitudes.csv, el conjunto sintético del caso de A10.

Determinista: siempre produce el mismo fichero. Solo biblioteca estándar.
Uso: python3 generar_datos.py
"""
import csv
import datetime
import pathlib

# (semana, tipo, canal, número de solicitudes, horas de trabajo medias, desviación)
GRUPOS = [
    (1, "rutinaria", "correo", 90, 2, 0.5),
    (1, "rutinaria", "formulario", 70, 2, 0.5),
    (1, "compleja", "correo", 25, 10, 3),
    (1, "compleja", "formulario", 15, 10, 3),
    (2, "rutinaria", "correo", 85, 2, 0.5),
    (2, "rutinaria", "formulario", 65, 2, 0.5),
    (2, "compleja", "correo", 30, 10, 3),
    (2, "compleja", "formulario", 20, 16, 3),
]
INICIO = {1: datetime.datetime(2026, 11, 2, 8, 0), 2: datetime.datetime(2026, 11, 9, 8, 0)}
ESPERA = {1: 3, 2: 4}  # horas en espera de la persona usuaria, una de cada cuatro solicitudes


def horas_de_trabajo(n, media, desviacion):
    """Valores simétricos alrededor de la media: la media del grupo es exacta."""
    valores = []
    for i in range(n // 2):
        valores += [media + desviacion, media - desviacion]
    if n % 2:
        valores.append(media)
    return valores


def main():
    filas, contador = [], {1: 0, 2: 0}
    for semana, tipo, canal, n, media, desviacion in GRUPOS:
        for trabajo in horas_de_trabajo(n, media, desviacion):
            k = contador[semana]
            contador[semana] += 1
            espera = ESPERA[semana] if k % 4 == 0 else 0
            apertura = INICIO[semana] + datetime.timedelta(minutes=37 * k)
            resolucion = apertura + datetime.timedelta(hours=trabajo + espera)
            # Hasta el 8 de noviembre el sistema descontaba la espera; desde el 9, no.
            informado = trabajo if semana == 1 else trabajo + espera
            filas.append({
                "id": f"S{semana}-{k + 1:03d}",
                "apertura": apertura.isoformat(timespec="minutes"),
                "resolucion": resolucion.isoformat(timespec="minutes"),
                "tipo": tipo,
                "canal": canal,
                "horas_espera_usuario": f"{espera:g}",
                "horas_resolucion": f"{informado:g}",
            })
    destino = pathlib.Path(__file__).with_name("solicitudes.csv")
    with destino.open("w", newline="", encoding="utf-8") as f:
        escritor = csv.DictWriter(f, fieldnames=list(filas[0]), lineterminator="\n")
        escritor.writeheader()
        escritor.writerows(filas)
    print(f"{len(filas)} solicitudes en {destino.name}")


if __name__ == "__main__":
    main()
