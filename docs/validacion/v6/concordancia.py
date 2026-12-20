#!/usr/bin/env python3
# SPDX-License-Identifier: EUPL-1.2
"""V6: cobertura y acuerdo entre dos clasificaciones, y resultado de la conciliada.

Uso:
  python3 concordancia.py <hoja_a.csv> <hoja_b.csv> [--conciliacion <conciliacion.csv>]
  python3 concordancia.py --final <conciliacion.csv>

Las hojas son CSV con las columnas id y clasificacion (separador «,» o «;»).
Valores: A1–A11; una composición con el principal primero (A3+A2); NO ENCAJA;
INSUFICIENTE. Con --conciliacion escribe los 100 casos con la clasificación
común ya puesta donde las dos coinciden; las dos personas rellenan los huecos
juntas y el mismo fichero sirve para --final. El criterio del banco de pruebas es ≥ 80 % de casos asignados y
≥ 80 % de acuerdo inicial en el arquetipo principal, sobre los 100 casos.
Solo biblioteca estándar.
"""
import csv
import pathlib
import re
import sys
from collections import Counter

CARPETA = pathlib.Path(__file__).resolve().parent
UMBRAL = 80.0
ESPECIALES = ("NO ENCAJA", "INSUFICIENTE")


def normalizar(valor):
    v = re.sub(r"\s+", " ", valor.strip().upper())
    if v in ESPECIALES:
        return v
    codigos = [c.strip() for c in v.replace(" ", "").split("+")]
    if not codigos or not all(re.fullmatch(r"A([1-9]|1[01])", c) for c in codigos):
        return None
    return "+".join(codigos)


def muestra():
    with open(CARPETA / "muestra.csv", encoding="utf-8") as f:
        return {r["id"]: r for r in csv.DictReader(f)}


def leer(ruta, ids):
    texto = pathlib.Path(ruta).read_text(encoding="utf-8-sig")
    lineas = texto.splitlines()
    if not lineas:
        sys.exit(f"{ruta}: fichero CSV vacío")
    separador = ";" if lineas[0].count(";") > lineas[0].count(",") else ","
    valores, errores = {}, []
    lector = csv.DictReader(lineas, delimiter=separador)
    if not {"id", "clasificacion"}.issubset(lector.fieldnames or []):
        sys.exit(f"{ruta}: hacen falta las columnas id y clasificacion")
    for r in lector:
        identificador = (r.get("id") or "").strip()
        if identificador in valores:
            errores.append(f"{identificador}: id repetido")
            continue
        v = normalizar(r.get("clasificacion") or "")
        if v is None:
            errores.append(f"{identificador}: valor no válido «{r.get('clasificacion')}»")
        valores[identificador] = v
    faltan = sorted(set(ids) - set(valores))
    sobran = sorted(set(valores) - set(ids))
    if faltan or sobran or errores:
        sys.exit(f"{ruta}: " + "; ".join(errores + [f"faltan {faltan}" if faltan else "",
                                                  f"sobran {sobran}" if sobran else ""]).strip("; "))
    return valores


def principal(v):
    return v.split("+")[0]


def asignado(v):
    return v.startswith("A")


def pct(n, d):
    return 100.0 * n / d if d else 0.0


def kappa(a, b, ids):
    n = len(ids)
    po = sum(principal(a[i]) == principal(b[i]) for i in ids) / n
    ca, cb = Counter(principal(a[i]) for i in ids), Counter(principal(b[i]) for i in ids)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / (n * n)
    return (po - pe) / (1 - pe) if pe < 1 else 1.0


def formato(x, decimales=1):
    return f"{x:.{decimales}f}".replace(".", ",")


def comparar(ruta_a, ruta_b, salida=None):
    m = muestra()
    ids = list(m)
    a, b = leer(ruta_a, ids), leer(ruta_b, ids)
    for nombre, h in (("A", a), ("B", b)):
        n = sum(asignado(h[i]) for i in ids)
        print(f"Persona {nombre}: {n} de {len(ids)} asignados ({formato(pct(n, len(ids)))} %); "
              f"{sum(h[i] == 'NO ENCAJA' for i in ids)} NO ENCAJA; "
              f"{sum(h[i] == 'INSUFICIENTE' for i in ids)} INSUFICIENTE")
    iguales = [i for i in ids if principal(a[i]) == principal(b[i])]
    print(f"Acuerdo inicial en el arquetipo principal: {len(iguales)} de {len(ids)} "
          f"({formato(pct(len(iguales), len(ids)))} %); kappa de Cohen {formato(kappa(a, b, ids), 2)}")
    exactos = sum(a[i] == b[i] for i in ids)
    print(f"Acuerdo en la clasificación completa (con composición): {exactos} de {len(ids)}")
    clasificables = [i for i in ids if not (a[i] == b[i] == "INSUFICIENTE")]
    print(f"Casos clasificables (no INSUFICIENTE para las dos): {len(clasificables)}")
    print("Por tipo de agente de Google (acuerdo · asignados A · asignados B):")
    for tipo in sorted({m[i]["tipo"] for i in ids}):
        g = [i for i in ids if m[i]["tipo"] == tipo]
        print(f"  {tipo}: {sum(i in iguales for i in g)}/{len(g)} · "
              f"{sum(asignado(a[i]) for i in g)}/{len(g)} · {sum(asignado(b[i]) for i in g)}/{len(g)}")
    if salida:
        with open(salida, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["id", "persona_a", "persona_b", "clasificacion"])
            for i in ids:
                w.writerow([i, a[i], b[i], a[i] if a[i] == b[i] else ""])
        print(f"Conciliación escrita en {salida}: {sum(a[i] != b[i] for i in ids)} casos por acordar")


def final(ruta):
    m = muestra()
    ids = list(m)
    c = leer(ruta, ids)
    n = sum(asignado(c[i]) for i in ids)
    insuf = [i for i in ids if c[i] == "INSUFICIENTE"]
    print(f"Cobertura conciliada: {n} de {len(ids)} asignados ({formato(pct(n, len(ids)))} %); "
          f"sobre los clasificables, {n} de {len(ids) - len(insuf)} "
          f"({formato(pct(n, len(ids) - len(insuf)))} %)")
    print("Arquetipo principal:", ", ".join(
        f"{k} {v}" for k, v in sorted(Counter(principal(c[i]) for i in ids if asignado(c[i])).items(),
                                     key=lambda kv: (-kv[1], kv[0]))))
    print(f"Composiciones: {sum('+' in c[i] for i in ids)}")
    print("NO ENCAJA (candidatos a analizar):", ", ".join(i for i in ids if c[i] == "NO ENCAJA") or "ninguno")
    print(f"Criterio de cobertura (≥ {formato(UMBRAL)} % sobre {len(ids)}): "
          f"{'cumple' if pct(n, len(ids)) >= UMBRAL else 'no cumple'}")


def main():
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "--final":
        final(args[1])
    elif len(args) == 2:
        comparar(*args)
    elif len(args) == 4 and args[2] == "--conciliacion":
        comparar(args[0], args[1], args[3])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
