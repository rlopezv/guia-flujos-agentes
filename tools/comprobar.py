#!/usr/bin/env python3
# SPDX-License-Identifier: EUPL-1.2
"""Comprobaciones de coherencia de la guía.

Contenido (siempre):
 1. Cada documento de docs/ y ROADMAP.md empieza con la tabla de revisión, con
    fechas válidas y sin revisión vencida.
 2. Los códigos (M, H, S, C, P, O, G, A, N, V, T, R) están dentro de su rango, y
    cada patrón y arquetipo vigente aparece en la portada.
 3. Los enlaces relativos entre ficheros Markdown, y sus anclas, existen.
 4. No quedan marcadores de contenido privado.
 5. No quedan avisos con sintaxis de MkDocs.
 6. La navegación al final de las páginas de la guía sigue el orden numérico.
 7. Las fichas de elementos y de arquetipos tienen todos sus campos.
 8. Los perfiles tienen las diez secciones comunes, en orden.
 9. Los documentos con contenido volátil tienen sección de fuentes.
    Cada fila de buenas prácticas tiene sus cuatro campos y enlaza a dónde se explica.
10. CHANGELOG.md tiene «Sin publicar» y versiones ordenadas, y ninguna fecha de
    revisión es posterior a la última versión salvo que haya cambios sin publicar.
    Ni ROADMAP.md ni README.md repiten el número de versión.
11. El resumen de las carencias de calidad coincide con sus filas; los puntos
    abiertos aparecen en ROADMAP.md y los puntos cerrados citan carencias resueltas.
12. El registro de V2 tiene las columnas y los valores previstos.

Cambios (solo con --base REF, en las pull requests):
13. Si cambia el contenido, cambia CHANGELOG.md. El registro de V2 es un dato, no
    contenido: añadir filas no exige entrada.
14. Cada documento modificado actualiza su fecha de revisión.

Uso:
  python tools/comprobar.py               (código de salida 1 si hay errores)
  python tools/comprobar.py --base origin/main
"""
import argparse
import csv
import datetime
import pathlib
import re
import subprocess
import sys
import unicodedata
import urllib.parse

MESES = {m: i for i, m in enumerate(
    "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split(), 1)}
CABECERA_REVISION = ["Revisado", "Próxima revisión", "Contenido volátil", "Estado"]
MARCADORES_PRIVADOS = [r"claude\.ai/artifact", r"documento interno"]

# Rangos válidos de cada familia de códigos. Un código reservado se puede citar,
# pero no figura como arquetipo vigente (ninguno ahora; ver CONTRIBUTING.md).
CODIGOS = {
    "M": range(1, 4), "H": range(1, 5), "S": range(1, 4), "C": range(1, 5),
    "P": range(1, 10), "O": range(1, 5), "G": range(1, 5),
    "A": range(1, 12), "N": range(0, 4), "V": range(1, 7), "R": range(1, 5),
}
ARQUETIPOS_RESERVADOS = set()
TAREAS = range(1, 15)  # T01–T14

CAMPOS_ELEMENTO = ["Qué es", "Cuándo", "Evitar", "Ejemplo"]
CAMPOS_ARQUETIPO = ["Señal", "Secuencia", "Fórmula", "Parámetros", "Comprobación",
                    "Autonomía máxima", "Métrica", "Cuándo no", "Instancias"]
CABECERA_PRACTICAS = ["Haz", "Evita", "Cómo sabes que lo cumples", "Dónde"]
SECCIONES_PERFIL = ["Qué cambia", "Marco aplicable", "Matriz de accesos", "Cuentas personales",
                    "Datos y anonimización", "Modelos", "Proveedores", "Código generado y seguridad",
                    "Desarrollo guiado por especificaciones", "Lista de comprobación"]
# Ficheros cuyo cambio exige una entrada en CHANGELOG.md.
RUTAS_CON_CAMBIOS = ("docs/", "tools/", "AGENTS.md", "README.md", "ROADMAP.md", "CONTRIBUTING.md",
                     "LICENSE.md", "opencode.jsonc", ".github/")
# Registro de uso de V2: datos que se añaden con cada tarea, no contenido de la guía.
REGISTRO_V2 = "docs/validacion/v2/registro.csv"
COLUMNAS_V2 = ["fecha", "tarea", "tipo", "herramienta", "nivel", "comprobacion", "resultado",
               "incidente", "minutos", "ayudo", "estorbo", "cambio_guia"]
VALORES_V2 = {
    "tipo": {"contenido", "comprobaciones", "plantillas", "corrección", "revisión", "otro"},
    "nivel": {"N0", "N1", "N2", "N3"},
    "comprobacion": {"pasa", "falla", "no aplica"},
    "resultado": {"aceptada", "cambios menores", "cambios mayores", "descartada", "pendiente"},
}


# --- utilidades ---------------------------------------------------------------

def sin_codigo(texto):
    """Sustituye por líneas vacías los bloques de código cercados (``` o ~~~)."""
    salida, valla = [], None
    for linea in texto.splitlines():
        m = re.match(r"^\s{0,3}(`{3,}|~{3,})", linea)
        if valla is None and m:
            valla = m.group(1)
            salida.append("")
        elif valla is not None:
            if m and m.group(1)[0] == valla[0] and len(m.group(1)) >= len(valla) \
                    and linea.strip() == m.group(1):
                valla = None
            salida.append("")
        else:
            salida.append(linea)
    return "\n".join(salida)


def fecha(texto, con_dia=True):
    patron = r"(\d{1,2}) de (" + "|".join(MESES) + r") de (\d{4})" if con_dia \
        else r"(" + "|".join(MESES) + r") de (\d{4})"
    m = re.search(patron, texto)
    if not m:
        return None
    if con_dia:
        return datetime.date(int(m.group(3)), MESES[m.group(2)], int(m.group(1)))
    return datetime.date(int(m.group(2)), MESES[m.group(1)], 1)


def ancla(titulo):
    """Ancla que GitHub genera para un título."""
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", titulo.strip())
    t = re.sub(r"<[^>]+>", "", t).lower()
    t = "".join(c for c in t if c in " -_" or unicodedata.category(c)[0] in "LNM")
    return t.replace(" ", "-")


def anclas(texto):
    vistas, resultado = {}, set()
    for m in re.finditer(r"^#{1,6}\s+(.+?)\s*#*\s*$", sin_codigo(texto), re.M):
        base = ancla(m.group(1))
        n = vistas.get(base, 0)
        resultado.add(base if n == 0 else f"{base}-{n}")
        vistas[base] = n + 1
    return resultado


def tabla_revision(texto):
    """Devuelve las celdas de la tabla de revisión o None si no está al principio."""
    limpio = sin_codigo(texto)
    corte = re.search(r"^## ", limpio, re.M)
    cabeza = limpio[:corte.start()] if corte else limpio
    m = re.search(r"^\|(.+)\|\s*\n\|[-:| ]+\|\s*\n\|(.+)\|\s*$", cabeza, re.M)
    if not m:
        return None, None
    return [c.strip() for c in m.group(1).split("|")], [c.strip() for c in m.group(2).split("|")]


class Comprobador:
    def __init__(self, raiz, hoy=None):
        self.raiz = pathlib.Path(raiz)
        self.hoy = hoy or datetime.date.today()
        self.errores = []
        self.revisados = {}

    def error(self, ruta, mensaje):
        rel = ruta.relative_to(self.raiz) if isinstance(ruta, pathlib.Path) and ruta.is_absolute() else ruta
        self.errores.append(f"{rel}: {mensaje}")

    def documentos(self):
        return sorted((self.raiz / "docs").rglob("*.md"))

    def markdown(self):
        return self.documentos() + sorted(self.raiz.glob("*.md"))

    # --- 1. tabla de revisión --------------------------------------------------
    def revision(self, ruta, texto):
        cab, fila = tabla_revision(texto)
        if cab != CABECERA_REVISION:
            self.error(ruta, "falta la tabla de revisión al principio "
                             "(| Revisado | Próxima revisión | Contenido volátil | Estado |)")
            return
        if len(fila) != 4 or any(not c for c in fila):
            self.error(ruta, "la tabla de revisión tiene celdas vacías")
            return
        revisado = fecha(fila[0])
        if not revisado:
            self.error(ruta, f"fecha de revisión no válida: «{fila[0]}» (formato: 20 de diciembre de 2026)")
        elif revisado > self.hoy:
            self.error(ruta, f"fecha de revisión futura: {fila[0]}")
        else:
            self.revisados[ruta] = revisado
        proxima = fecha(fila[1], con_dia=False)
        if proxima and (self.hoy.year, self.hoy.month) > (proxima.year, proxima.month):
            self.error(ruta, f"revisión vencida ({fila[1]})")

    # --- 2. códigos ------------------------------------------------------------
    def codigos(self, ruta, texto):
        for familia, rango in CODIGOS.items():
            for m in re.finditer(rf"\b{familia}(\d{{1,2}})\b", texto):
                if int(m.group(1)) not in rango:
                    self.error(ruta, f"código inexistente {familia}{m.group(1)}")
        for m in re.finditer(r"\bT(\d{2})\b", texto):
            if int(m.group(1)) not in TAREAS:
                self.error(ruta, f"tarea inexistente T{m.group(1)}")

    def portada(self):
        ruta = self.raiz / "docs/index.md"
        texto = ruta.read_text(encoding="utf-8")
        for n in CODIGOS["P"]:
            if not re.search(rf"\bP{n} \*?[A-ZÁÉÍÓÚ]", texto):
                self.error(ruta, f"el patrón P{n} no figura en la tabla de códigos")
        for n in CODIGOS["A"]:
            if n not in ARQUETIPOS_RESERVADOS and not re.search(rf"^\| A{n} \|", texto, re.M):
                self.error(ruta, f"el arquetipo A{n} no figura en la tabla de arquetipos")

    # --- 3. enlaces ------------------------------------------------------------
    def enlaces(self, ruta, texto):
        limpio = sin_codigo(texto)
        for m in re.finditer(r"\]\(([^)#\s]+\.md)(#[^)\s]*)?\)", limpio):
            destino, fragmento = m.group(1), m.group(2)
            if destino.startswith(("http://", "https://")):
                continue
            objetivo = (ruta.parent / destino).resolve()
            if not objetivo.exists():
                self.error(ruta, f"enlace roto a {destino}")
            elif fragmento and len(fragmento) > 1:
                nombre = urllib.parse.unquote(fragmento[1:])
                if nombre not in anclas(objetivo.read_text(encoding="utf-8")):
                    self.error(ruta, f"ancla inexistente {destino}{fragmento}")
        propias = anclas(texto)
        for m in re.finditer(r"\]\((#[^)\s]+)\)", limpio):
            if urllib.parse.unquote(m.group(1)[1:]) not in propias:
                self.error(ruta, f"ancla inexistente {m.group(1)}")

    # --- 4 y 5. marcadores y formato ---------------------------------------------
    def privado(self, ruta, texto):
        if ruta.name in ("AGENTS.md", "CONTRIBUTING.md"):
            return
        for patron in MARCADORES_PRIVADOS:
            if re.search(patron, texto, re.I):
                self.error(ruta, f"marcador de contenido privado ({patron})")

    def formato(self, ruta, texto):
        if re.search(r"^!!! ", texto, re.M):
            self.error(ruta, "aviso con sintaxis de MkDocs; usar > [!NOTE]")
        if re.search(r"`[^`\n]+``[^`\n]+`", sin_codigo(texto)):
            self.error(ruta, "código en línea pegado a otro (``a``b``); separar con « · »")

    # --- 6. navegación ---------------------------------------------------------
    def navegacion(self):
        paginas = sorted((self.raiz / "docs/guia").glob("*.md"),
                         key=lambda r: int(re.match(r"(\d+)-", r.name).group(1)))
        for i, ruta in enumerate(paginas):
            lineas = [l for l in ruta.read_text(encoding="utf-8").splitlines() if l.strip()]
            enlaces = re.findall(r"\]\(([^)#\s]+\.md)(?:#[^)]*)?\)", lineas[-1]) if lineas else []
            esperados = []
            if i > 0:
                esperados.append(paginas[i - 1].name)
            if i < len(paginas) - 1:
                esperados.append(paginas[i + 1].name)
            encontrados = [pathlib.Path(e).name for e in enlaces if pathlib.Path(e).name != "index.md"]
            if encontrados != esperados:
                self.error(ruta, "navegación incorrecta al final "
                                 f"(esperada: {', '.join(esperados) or 'sin anterior ni siguiente'}; "
                                 f"encontrada: {', '.join(encontrados) or 'ninguna'})")

    # --- 7. fichas -------------------------------------------------------------
    def fichas(self, ruta, patron_titulo, campos):
        texto = sin_codigo(ruta.read_text(encoding="utf-8"))
        bloques = re.split(r"^(?=#{2,3} )", texto, flags=re.M)
        for bloque in bloques:
            m = re.match(patron_titulo, bloque)
            if not m:
                continue
            for campo in campos:
                if not re.search(rf"^- \*\*{re.escape(campo)}:\*\*", bloque, re.M):
                    self.error(ruta, f"la ficha «{m.group(1)}» no tiene el campo «{campo}»")

    def buenas_practicas(self):
        ruta = self.raiz / "docs/guia/12-antipatrones.md"
        texto = sin_codigo(ruta.read_text(encoding="utf-8"))
        filas = 0
        for tabla in re.findall(r"(?:^\|.*\|[ \t]*\n?)+", texto, re.M):
            lineas = [l for l in tabla.strip().splitlines() if not re.match(r"^\|[-:| ]+\|$", l)]
            cabecera = [c.strip() for c in lineas[0].strip("|").split("|")]
            if cabecera != CABECERA_PRACTICAS:
                continue
            for linea in lineas[1:]:
                filas += 1
                celdas = [c.strip() for c in re.sub(r"`[^`]*`", "x", linea).strip().strip("|").split("|")]
                if len(celdas) != 4 or not all(celdas):
                    self.error(ruta, f"práctica incompleta (Haz · Evita · Cómo sabes que lo cumples · Dónde; "
                                     f"usa «—» si no evita nada): {linea[:60]}")
                elif "](" not in celdas[3]:
                    self.error(ruta, f"la práctica no enlaza a dónde se explica: {celdas[0][:60]}")
        if not filas:
            self.error(ruta, "no hay tablas de buenas prácticas (| Haz | Evita | Cómo sabes que lo cumples | Dónde |)")

    def registro_v2(self):
        ruta = self.raiz / REGISTRO_V2
        if not ruta.exists():
            return
        with ruta.open(encoding="utf-8", newline="") as fichero:
            lector = csv.DictReader(fichero)
            if lector.fieldnames != COLUMNAS_V2:
                self.error(ruta, "columnas distintas de las previstas: " + ", ".join(COLUMNAS_V2))
                return
            for n, fila in enumerate(lector, start=2):
                if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", fila["fecha"] or ""):
                    self.error(ruta, f"fila {n}: fecha con formato AAAA-MM-DD")
                if not (fila["tarea"] or "").strip():
                    self.error(ruta, f"fila {n}: falta la tarea")
                for campo, validos in VALORES_V2.items():
                    if fila[campo] not in validos:
                        self.error(ruta, f"fila {n}: «{fila[campo]}» no es un valor de {campo} "
                                         f"({' / '.join(sorted(validos))})")

    # --- 8. perfiles -----------------------------------------------------------
    def perfiles(self):
        for ruta in sorted((self.raiz / "docs/perfiles").glob("*.md")):
            texto = sin_codigo(ruta.read_text(encoding="utf-8"))
            secciones = re.findall(r"^## (\d+)\. (.+)$", texto, re.M)
            numeros = [int(n) for n, _ in secciones]
            if numeros != list(range(1, len(SECCIONES_PERFIL) + 1)):
                self.error(ruta, f"un perfil tiene las secciones 1–{len(SECCIONES_PERFIL)} en orden "
                                 f"(encontradas: {numeros})")
                continue
            for (n, titulo), esperado in zip(secciones, SECCIONES_PERFIL):
                if not titulo.startswith(esperado):
                    self.error(ruta, f"la sección {n} debe empezar por «{esperado}» (es «{titulo}»)")

    # --- 9. fuentes ------------------------------------------------------------
    def fuentes(self, ruta, texto):
        limpio = sin_codigo(texto)
        cuerpo = limpio.split("\n## ", 1)[1] if "\n## " in limpio else limpio
        if "[Volátil]" in cuerpo and not re.search(r"^#{2,3} Fuentes", limpio, re.M):
            self.error(ruta, "tiene contenido marcado como [Volátil] pero no sección «Fuentes»")

    # --- 10. CHANGELOG ---------------------------------------------------------
    def changelog(self):
        ruta = self.raiz / "CHANGELOG.md"
        texto = ruta.read_text(encoding="utf-8")
        secciones = re.findall(r"^## (.+)$", texto, re.M)
        if not secciones or secciones[0].strip() != "Sin publicar":
            self.error(ruta, "la primera sección debe ser «## Sin publicar»")
            return
        sin_publicar = texto.split("## Sin publicar", 1)[1].split("\n## ", 1)[0]
        hay_pendientes = bool(re.search(r"^- ", sin_publicar, re.M))
        versiones = []
        for s in secciones[1:]:
            m = re.match(r"(\d+)\.(\d+)\.(\d+) · (.+)$", s.strip())
            if not m or not fecha(m.group(4)):
                self.error(ruta, f"versión mal formada: «{s}» (formato: ## 0.3.0 · 20 de diciembre de 2026)")
                return
            versiones.append(((int(m.group(1)), int(m.group(2)), int(m.group(3))), fecha(m.group(4))))
        for (v1, f1), (v2, f2) in zip(versiones, versiones[1:]):
            if v1 <= v2 or f1 < f2:
                self.error(ruta, f"versiones fuera de orden: {'.'.join(map(str, v1))} y {'.'.join(map(str, v2))}")
        if versiones and self.revisados and not hay_pendientes:
            ultima = versiones[0][1]
            for doc, revisado in sorted(self.revisados.items()):
                if revisado > ultima:
                    self.error(doc, f"revisado el {revisado:%d/%m/%Y}, después de la última versión "
                                    f"({ultima:%d/%m/%Y}): anota el cambio en «Sin publicar»")
        for nombre in ("ROADMAP.md", "README.md"):
            otro = self.raiz / nombre
            if otro.exists() and re.search(r"[Vv]ersi[oó]n \d+\.\d+", otro.read_text(encoding="utf-8")):
                self.error(otro, "no repitas el número de versión: vive solo en CHANGELOG.md")

    # --- 11. registro de carencias y hoja de ruta -------------------------------
    def registro_calidad(self):
        ruta = self.raiz / "docs/validacion/revision-calidad-2026-12.md"
        roadmap = self.raiz / "ROADMAP.md"
        texto = sin_codigo(ruta.read_text(encoding="utf-8"))
        prioridades = {"alta": 0, "media": 1, "baja": 2}
        estados = ("Resuelta en 0.3.0", "Resuelta después de 0.3.0", "Parcial", "Pendiente")
        recuentos = {estado: [0, 0, 0] for estado in estados}
        registros = {}

        for linea in texto.splitlines():
            m = re.match(r"^\|\s*RC-(\d+)\s*\|", linea)
            if not m:
                continue
            celdas = [celda.strip() for celda in linea.strip().strip("|").split("|")]
            codigo = f"RC-{int(m.group(1)):02d}"
            if len(celdas) != 5:
                self.error(ruta, f"{codigo}: fila de carencia con {len(celdas)} campos, se esperaban 5")
                continue
            if codigo in registros:
                self.error(ruta, f"{codigo}: aparece más de una vez")
                continue
            prioridad = celdas[2].lower()
            if prioridad not in prioridades:
                self.error(ruta, f"{codigo}: prioridad desconocida «{celdas[2]}»")
                continue
            estado_texto = celdas[4].lower()
            if estado_texto.startswith("resuelta en 0.3.0"):
                estado = estados[0]
            elif estado_texto.startswith("resuelta después de 0.3.0"):
                estado = estados[1]
            elif estado_texto.startswith("parcial"):
                estado = estados[2]
            elif estado_texto.startswith("pendiente"):
                estado = estados[3]
            else:
                self.error(ruta, f"{codigo}: estado desconocido «{celdas[4]}»")
                continue
            registros[codigo] = estado
            recuentos[estado][prioridades[prioridad]] += 1

        totales_prioridad = [
            sum(recuentos[estado][i] for estado in estados)
            for i in range(len(prioridades))
        ]
        esperado = {
            estado: (*recuentos[estado], sum(recuentos[estado]))
            for estado in estados
        }
        esperado["Total"] = (*totales_prioridad, sum(totales_prioridad))
        resumen = re.search(r"^## Resumen\s*$([\s\S]*?)(?=^## |\Z)", texto, re.M)
        if not resumen:
            self.error(ruta, "falta la sección «## Resumen»")
        else:
            filas = {}
            for linea in resumen.group(1).splitlines():
                if not linea.startswith("|") or re.match(r"^\|[-:| ]+\|$", linea):
                    continue
                celdas = [celda.strip() for celda in linea.strip().strip("|").split("|")]
                if len(celdas) != 5 or celdas[0] == "Estado":
                    continue
                etiqueta = celdas[0].strip("*")
                if etiqueta in filas:
                    self.error(ruta, f"el resumen repite la fila «{etiqueta}»")
                    continue
                try:
                    filas[etiqueta] = tuple(int(celda.strip("*")) for celda in celdas[1:])
                except ValueError:
                    self.error(ruta, f"la fila «{etiqueta}» del resumen contiene un recuento no numérico")
            for etiqueta in filas.keys() - esperado.keys():
                self.error(ruta, f"el resumen contiene una fila inesperada «{etiqueta}»")
            for estado, cifras in esperado.items():
                if filas.get(estado) != cifras:
                    self.error(ruta, f"el resumen de «{estado}» no coincide: "
                                     f"esperado {cifras}, encontrado {filas.get(estado)}")

        roadmap_texto = roadmap.read_text(encoding="utf-8")
        referencias_roadmap = {
            f"RC-{int(numero):02d}" for numero in re.findall(r"\bRC-(\d+)\b", roadmap_texto)
        }
        tareas = {}
        for linea in roadmap_texto.splitlines():
            m = re.match(r"^\s*-\s+\[([ xX])\](.*)$", linea)
            if not m:
                continue
            cerrado = m.group(1).lower() == "x"
            for numero in re.findall(r"\bRC-(\d+)\b", m.group(2)):
                codigo = f"RC-{int(numero):02d}"
                tareas.setdefault(codigo, set()).add(cerrado)

        for codigo, estado in registros.items():
            if estado in (estados[2], estados[3]) and codigo not in referencias_roadmap:
                self.error(ruta, f"{codigo}: está {estado.lower()} pero no figura en ROADMAP.md")
        for codigo, cierres in tareas.items():
            if codigo not in registros:
                self.error(roadmap, f"{codigo}: la tarea cita una carencia que no está en la revisión de calidad")
                continue
            estado = registros[codigo]
            if True in cierres and estado not in estados[:2]:
                self.error(roadmap, f"{codigo}: la tarea está marcada [x], pero su estado es {estado.lower()}")
            if False in cierres and estado in estados[:2]:
                self.error(roadmap, f"{codigo}: la tarea sigue [ ], pero su estado es {estado.lower()}")

    # --- 12 y 13. cambios respecto a una rama base -------------------------------
    def cambios(self, base):
        def git(*args):
            return subprocess.run(["git", *args], cwd=self.raiz, capture_output=True,
                                  text=True, check=True).stdout
        try:
            nombres = git("diff", "--name-only", f"{base}...HEAD").split()
        except subprocess.CalledProcessError as e:
            self.errores.append(f"git: no se puede comparar con {base}: {e.stderr.strip()}")
            return
        contenido = [n for n in nombres if n.startswith(RUTAS_CON_CAMBIOS) and n != REGISTRO_V2]
        if contenido and "CHANGELOG.md" not in nombres:
            self.errores.append("CHANGELOG.md: el cambio toca " + ", ".join(contenido[:5])
                                + ("…" if len(contenido) > 5 else "")
                                + " pero no añade nada en «Sin publicar»")
        for nombre in nombres:
            if not (nombre.startswith("docs/") and nombre.endswith(".md")):
                continue
            actual = self.raiz / nombre
            if not actual.exists():
                continue
            try:
                anterior = git("show", f"{base}:{nombre}")
            except subprocess.CalledProcessError:
                continue  # documento nuevo
            _, fila_antes = tabla_revision(anterior)
            _, fila_ahora = tabla_revision(actual.read_text(encoding="utf-8"))
            # Basta con que la fecha sea la de hoy: un documento se puede revisar
            # varias veces el mismo día.
            if fila_antes and fila_ahora and fila_antes[0] == fila_ahora[0] \
                    and fecha(fila_ahora[0]) != self.hoy:
                self.errores.append(f"{nombre}: has cambiado el documento; actualiza «Revisado» "
                                    f"(sigue en {fila_ahora[0]})")

    # --- ejecución ---------------------------------------------------------------
    def ejecutar(self, base=None):
        for ruta in self.markdown():
            texto = ruta.read_text(encoding="utf-8")
            if ruta.is_relative_to(self.raiz / "docs") or ruta.name == "ROADMAP.md":
                self.revision(ruta, texto)
            if ruta.name != "CHANGELOG.md":
                self.codigos(ruta, texto)
            self.enlaces(ruta, texto)
            self.privado(ruta, texto)
            self.formato(ruta, texto)
            if ruta.is_relative_to(self.raiz / "docs"):
                self.fuentes(ruta, texto)
        self.portada()
        self.navegacion()
        self.fichas(self.raiz / "docs/guia/03-elementos.md", r"#{3} ([MHSCPOG]\d+ · [^\n]+)", CAMPOS_ELEMENTO)
        self.fichas(self.raiz / "docs/guia/07-arquetipos.md", r"#{3} (A\d+ · [^\n]+)", CAMPOS_ARQUETIPO)
        self.perfiles()
        self.buenas_practicas()
        self.changelog()
        self.registro_calidad()
        self.registro_v2()
        if base:
            self.cambios(base)
        return self.errores


def main():
    parser = argparse.ArgumentParser(description="Comprobaciones de coherencia de la guía")
    parser.add_argument("--base", help="rama o commit con el que comparar (pull requests)")
    parser.add_argument("--hoy", help=argparse.SUPPRESS)  # AAAA-MM-DD, para las pruebas
    args = parser.parse_args()
    hoy = datetime.date.fromisoformat(args.hoy) if args.hoy else None
    errores = Comprobador(pathlib.Path(__file__).resolve().parent.parent, hoy).ejecutar(args.base)
    if errores:
        print("\n".join(errores))
        sys.exit(1)
    print("Comprobaciones superadas.")


if __name__ == "__main__":
    main()
