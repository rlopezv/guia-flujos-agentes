#!/usr/bin/env python3
# SPDX-License-Identifier: EUPL-1.2
"""V6: extrae el catálogo de casos de uso de Google Cloud, saca la muestra y genera la hoja.

Uso: python3 preparar.py <catalogo.html> <hoja.csv>

<catalogo.html> es la página del catálogo guardada desde el navegador. La muestra
(semilla fija) se compara con muestra.csv: si alguna huella no coincide, el catálogo
ha cambiado y el script lo dice. La hoja lleva identificador, sector y texto, sin el
tipo de agente de Google, para no condicionar la clasificación. No se guarda en el
repositorio: el texto es de Google y nombra organizaciones reales.
Solo biblioteca estándar.
"""
import csv
import hashlib
import html
import pathlib
import random
import re
import sys

SEMILLA = 20261220
TAMANO = 100
CARPETA = pathlib.Path(__file__).resolve().parent


def limpio(texto):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", texto))).strip()


def extraer(pagina):
    """Una entrada por elemento de lista que empieza por la organización en negrita."""
    inicio = pagina.rfind("<h2", 0, pagina.find("Automotive and Logistics</h2>"))
    if inicio < 0:
        sys.exit("No se encuentra el primer sector del catálogo: ¿es la página correcta?")
    entradas, sector, tipo, posicion = [], None, None, 0
    patron = r"<h2[^>]*>(.*?)</h2>|<h3[^>]*>(.*?)</h3>|<li[^>]*>(.*?)</li>"
    for m in re.finditer(patron, pagina[inicio:], re.S):
        if m.group(1) is not None:
            sector = limpio(m.group(1))
            if sector.lower().startswith("related"):
                break
            tipo, posicion = None, 0
        elif m.group(2) is not None:
            tipo, posicion = limpio(m.group(2)), 0
            if tipo == "Security":
                tipo = "Security Agents"
        elif tipo and "<b>" in m.group(3):
            posicion += 1
            texto = limpio(m.group(3)).lstrip("*").strip()
            entradas.append({"sector": sector, "tipo": tipo, "posicion": str(posicion),
                             "huella": hashlib.sha256(texto.encode("utf-8")).hexdigest()[:12],
                             "texto": texto})
    return entradas


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    entradas = extraer(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8", errors="replace"))
    elegidas = [entradas[i] for i in sorted(random.Random(SEMILLA).sample(range(len(entradas)), TAMANO))]
    print(f"{len(entradas)} entradas en el catálogo; muestra de {TAMANO} con semilla {SEMILLA}")
    with open(CARPETA / "muestra.csv", encoding="utf-8") as f:
        fijada = list(csv.DictReader(f))
    distintas = [m["id"] for m, e in zip(fijada, elegidas) if m["huella"] != e["huella"]]
    if len(fijada) != TAMANO or distintas:
        sys.exit(f"El catálogo no coincide con la muestra fijada ({len(distintas)} huellas distintas): "
                 "ha cambiado desde la copia del 22 de abril de 2026.")
    with open(sys.argv[2], "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["id", "sector", "texto", "clasificacion", "notas"])
        for m, e in zip(fijada, elegidas):
            w.writerow([m["id"], e["sector"], e["texto"], "", ""])
    print(f"Hoja escrita en {sys.argv[2]}; las {TAMANO} huellas coinciden con muestra.csv")


if __name__ == "__main__":
    main()
