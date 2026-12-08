#!/usr/bin/env python3
# SPDX-License-Identifier: EUPL-1.2
"""Comprobaciones de coherencia de la guía.

1. Los documentos con tabla de revisión no tienen la próxima revisión vencida.
2. Los códigos de arquetipo (A1–A9) y de nivel de autonomía (N0–N3) existen.
3. Los enlaces relativos entre ficheros Markdown apuntan a ficheros existentes.
4. No quedan marcadores de contenido privado (enlaces a páginas privadas, "documento interno").
5. No quedan avisos con sintaxis de MkDocs ("!!! note"), que GitHub no muestra.
6. La navegación al final de las páginas de la guía sigue el orden numérico.

Uso: python tools/comprobar.py   (código de salida 1 si hay errores)
"""
import datetime
import pathlib
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
MESES = {m: i for i, m in enumerate(
    "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split(), 1)}
CARPETAS_CON_REVISION = ["docs/perfiles", "docs/fichas", "docs/ejemplos", "docs/validacion"]
MARCADORES_PRIVADOS = [r"claude\.ai/artifact", r"documento interno"]

errores = []


def ficheros_md():
    yield from (RAIZ / "docs").rglob("*.md")
    yield from RAIZ.glob("*.md")


def comprobar_revision(ruta, texto):
    m = re.search(r"\|\s*Revisado\s*\|\s*Próxima revisión\s*\|.*\n\|[-| ]+\|\n\|([^\n]*)\|", texto)
    if not m:
        errores.append(f"{ruta}: falta la tabla de revisión")
        return
    celdas = [c.strip() for c in m.group(1).split("|")]
    proxima = celdas[1] if len(celdas) > 1 else ""
    f = re.search(r"(" + "|".join(MESES) + r") de (\d{4})", proxima)
    if f:
        fecha = datetime.date(int(f.group(2)), MESES[f.group(1)], 1)
        hoy = datetime.date.today()
        if (hoy.year, hoy.month) > (fecha.year, fecha.month):
            errores.append(f"{ruta}: revisión vencida ({proxima})")


def comprobar_codigos(ruta, texto):
    for m in re.finditer(r"\bA(\d{1,2})\b", texto):
        if not 1 <= int(m.group(1)) <= 9:
            errores.append(f"{ruta}: arquetipo inexistente A{m.group(1)}")
    for m in re.finditer(r"\bN(\d)\b", texto):
        if not 0 <= int(m.group(1)) <= 3:
            errores.append(f"{ruta}: nivel de autonomía inexistente N{m.group(1)}")


def comprobar_enlaces(ruta, texto):
    sin_codigo = re.sub(r"```.*?```", "", texto, flags=re.S)
    for m in re.finditer(r"\]\(([^)#\s]+\.md)(#[^)]*)?\)", sin_codigo):
        destino = m.group(1)
        if destino.startswith(("http://", "https://")):
            continue
        if not (ruta.parent / destino).resolve().exists():
            errores.append(f"{ruta}: enlace roto a {destino}")


def comprobar_privado(ruta, texto):
    if ruta.name == "AGENTS.md" or ruta == pathlib.Path(__file__):
        return
    for patron in MARCADORES_PRIVADOS:
        if re.search(patron, texto, re.I):
            errores.append(f"{ruta}: marcador de contenido privado ({patron})")


def comprobar_formato(ruta, texto):
    if re.search(r"^!!! ", texto, re.M):
        errores.append(f"{ruta}: aviso con sintaxis de MkDocs; usar > [!NOTE]")


def comprobar_navegacion():
    paginas = sorted(
        (RAIZ / "docs/guia").glob("*.md"),
        key=lambda ruta: int(re.match(r"(\d+)-", ruta.name).group(1)),
    )
    for i, ruta in enumerate(paginas):
        lineas = [linea for linea in ruta.read_text(encoding="utf-8").splitlines() if linea.strip()]
        enlaces = re.findall(r"\]\(([^)#\s]+\.md)(?:#[^)]*)?\)", lineas[-1]) if lineas else []
        esperados = []
        if i > 0:
            esperados.append(paginas[i - 1].name)
        if i < len(paginas) - 1:
            esperados.append(paginas[i + 1].name)
        encontrados = [pathlib.Path(enlace).name for enlace in enlaces if pathlib.Path(enlace).name != "index.md"]
        if encontrados != esperados:
            rel = ruta.relative_to(RAIZ)
            errores.append(
                f"{rel}: navegación incorrecta al final "
                f"(esperada: {', '.join(esperados) or 'sin anterior ni siguiente'}; "
                f"encontrada: {', '.join(encontrados) or 'ninguna'})"
            )


for ruta in ficheros_md():
    texto = ruta.read_text(encoding="utf-8")
    rel = ruta.relative_to(RAIZ)
    if any(str(rel).startswith(c) for c in CARPETAS_CON_REVISION):
        comprobar_revision(rel, texto)
    comprobar_codigos(rel, texto)
    comprobar_enlaces(ruta, texto)
    comprobar_privado(rel, texto)
    comprobar_formato(rel, texto)

comprobar_navegacion()

if errores:
    print("\n".join(errores))
    sys.exit(1)
print("Comprobaciones superadas.")
