#!/usr/bin/env python3
# SPDX-License-Identifier: EUPL-1.2
"""Pruebas de tools/comprobar.py.

Cada prueba copia el repositorio a una carpeta temporal, siembra un error y
comprueba que se detecta. La primera comprueba que el repositorio, tal como está,
no da errores con la fecha de la última versión.

Uso: python tools/test_comprobar.py
"""
import csv
import datetime
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

HERRAMIENTAS = pathlib.Path(__file__).resolve().parent
RAIZ = HERRAMIENTAS.parent
sys.path.insert(0, str(HERRAMIENTAS))
import comprobar  # noqa: E402


def ultima_version():
    texto = (RAIZ / "CHANGELOG.md").read_text(encoding="utf-8")
    m = re.search(r"^## \d+\.\d+\.\d+ · (.+)$", texto, re.M)
    return comprobar.fecha(m.group(1))


HOY = max(ultima_version(), max(
    comprobar.fecha(c[1][0]) for c in (
        comprobar.tabla_revision(r.read_text(encoding="utf-8")) for r in (RAIZ / "docs").rglob("*.md"))
    if c[1]))


class Copia(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        self.raiz = self.tmp / "repo"
        shutil.copytree(RAIZ, self.raiz, ignore=shutil.ignore_patterns(".git", "__pycache__"))

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def errores(self, hoy=HOY, base=None):
        return comprobar.Comprobador(self.raiz, hoy).ejecutar(base)

    def cambiar(self, ruta, viejo, nuevo):
        fichero = self.raiz / ruta
        texto = fichero.read_text(encoding="utf-8")
        self.assertIn(viejo, texto, f"la prueba no encuentra «{viejo}» en {ruta}")
        fichero.write_text(texto.replace(viejo, nuevo, 1), encoding="utf-8")

    def cambiar_sin_publicar(self, contenido):
        fichero = self.raiz / "CHANGELOG.md"
        texto = fichero.read_text(encoding="utf-8")
        texto, cambios = re.subn(
            r"(## Sin publicar\n\n).*?(?=\n## )",
            lambda m: m.group(1) + contenido + "\n",
            texto,
            count=1,
            flags=re.S,
        )
        self.assertEqual(cambios, 1, "no se encuentra la sección «Sin publicar»")
        fichero.write_text(texto, encoding="utf-8")

    def anadir(self, ruta, texto):
        fichero = self.raiz / ruta
        fichero.write_text(fichero.read_text(encoding="utf-8") + texto, encoding="utf-8")

    def detecta(self, fragmento, **kwargs):
        errores = self.errores(**kwargs)
        self.assertTrue(any(fragmento in e for e in errores),
                        f"no se detectó «{fragmento}». Errores: {errores}")


class Contenido(Copia):
    def test_repositorio_actual_sin_errores(self):
        self.assertEqual(self.errores(), [])

    def test_falta_tabla_de_revision(self):
        self.cambiar("docs/guia/02-taxonomia.md", "| Revisado | Próxima revisión |", "| Revisión | Próxima |")
        self.detecta("falta la tabla de revisión")

    def test_fecha_futura(self):
        futura = HOY + datetime.timedelta(days=40)
        meses = list(comprobar.MESES)
        self.cambiar("docs/guia/02-taxonomia.md", "| 20 de diciembre de 2026 |",
                     f"| {futura.day} de {meses[futura.month - 1]} de {futura.year} |")
        self.detecta("fecha de revisión futura")

    def test_revision_vencida(self):
        self.detecta("revisión vencida", hoy=datetime.date(2027, 4, 2))

    def test_codigo_fuera_de_rango(self):
        self.anadir("docs/guia/12-antipatrones.md", "\nVer P10.\n")
        self.detecta("código inexistente P10")

    def test_ancla_rota(self):
        self.anadir("docs/guia/05-metodo.md", "\n[x](03-elementos.md#no-existe)\n")
        self.detecta("ancla inexistente 03-elementos.md#no-existe")

    def test_ancla_valida_con_tildes(self):
        self.anadir("docs/guia/05-metodo.md", "\n[x](07-arquetipos.md#a2--producción-documental)\n")
        self.assertFalse(any("ancla" in e for e in self.errores()))

    def test_campo_de_arquetipo(self):
        self.cambiar("docs/guia/07-arquetipos.md", "- **Cuándo no:** Categorías", "- **Límites:** Categorías")
        self.detecta("«A1 · Triaje» no tiene el campo «Cuándo no»")

    def test_campo_de_elemento(self):
        self.cambiar("docs/guia/03-elementos.md", "- **Evitar:** Usar el modelo más caro", "- Usar el modelo más caro")
        self.detecta("«M1 · Modelo» no tiene el campo «Evitar»")

    def test_practica_sin_enlace(self):
        self.cambiar("docs/guia/12-antipatrones.md", "| [Método](05-metodo.md) |\n| Elige", "| Método |\n| Elige")
        self.detecta("no enlaza a dónde se explica")

    def test_practica_incompleta(self):
        self.cambiar("docs/guia/12-antipatrones.md", "| Informa a las personas de que conversan con una IA | — |",
                     "| Informa a las personas de que conversan con una IA | |")
        self.detecta("práctica incompleta")

    def test_seccion_de_perfil(self):
        self.cambiar("docs/perfiles/empresa.md", "## 7. Proveedores y contratos", "## 7. Contratos")
        self.detecta("la sección 7 debe empezar por «Proveedores»")

    def test_volatil_sin_fuentes(self):
        self.anadir("docs/guia/02-taxonomia.md", "\n## Extra\n\nDato *[Volátil]*.\n")
        self.detecta("no sección «Fuentes»")

    def test_codigo_en_linea_pegado(self):
        self.anadir("docs/guia/12-antipatrones.md", "\n- **Parámetros:** `a``b`\n")
        self.detecta("código en línea pegado")

    def test_navegacion(self):
        self.cambiar("docs/guia/06-elegir-patron.md", "[Arquetipos de flujo →](07-arquetipos.md)",
                     "[Plantilla →](08-plantilla.md)")
        self.detecta("navegación incorrecta")

    def test_arquetipo_ausente_de_la_portada(self):
        self.cambiar("docs/index.md", "| A10 |", "| X10 |")
        self.detecta("el arquetipo A10 no figura")


class Changelog(Copia):
    def test_revision_posterior_a_la_version(self):
        self.cambiar_sin_publicar("Nada por ahora.")
        self.cambiar("CHANGELOG.md", "## 0.3.1 · 20 de diciembre de 2026", "## 0.3.1 · 19 de diciembre de 2026")
        self.detecta("después de la última versión")

    def test_revision_posterior_con_cambios_pendientes(self):
        self.cambiar("CHANGELOG.md", "## 0.3.1 · 20 de diciembre de 2026", "## 0.3.1 · 19 de diciembre de 2026")
        self.cambiar_sin_publicar("- Cambio pendiente.")
        self.assertFalse(any("última versión" in e for e in self.errores()))

    def test_sin_publicar_obligatorio(self):
        self.cambiar("CHANGELOG.md", "## Sin publicar", "## Pendiente")
        self.detecta("«## Sin publicar»")

    def test_versiones_desordenadas(self):
        self.cambiar("CHANGELOG.md", "## 0.2.2 ·", "## 0.4.0 ·")
        self.detecta("versiones fuera de orden")

    def test_version_repetida_fuera_del_changelog(self):
        self.anadir("ROADMAP.md", "\nVersión 0.3.0 en curso.\n")
        self.detecta("vive solo en CHANGELOG.md")


class RegistroCalidad(Copia):
    def estado_rc(self, codigo, estado):
        fichero = self.raiz / "docs/validacion/revision-calidad-2026-12.md"
        lineas = fichero.read_text(encoding="utf-8").splitlines()
        for i, linea in enumerate(lineas):
            if linea.startswith(f"| {codigo} |"):
                celdas = linea.rsplit("|", 2)
                lineas[i] = celdas[0] + f"| {estado} |" + celdas[2]
                fichero.write_text("\n".join(lineas) + "\n", encoding="utf-8")
                return
        self.fail(f"no se encuentra {codigo}")

    def test_resumen_debe_coincidir_con_las_carencias(self):
        ruta = "docs/validacion/revision-calidad-2026-12.md"
        texto = (self.raiz / ruta).read_text(encoding="utf-8")
        fila = re.search(r"^\| Pendiente \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|$", texto, re.M)
        alta, media, baja, total = (int(n) for n in fila.groups())
        self.cambiar(ruta, fila.group(0), f"| Pendiente | {alta} | {media} | {baja + 1} | {total + 1} |")
        self.detecta("el resumen de «Pendiente» no coincide")

    def test_carencia_abierta_debe_figurar_en_roadmap(self):
        self.cambiar("ROADMAP.md", "herramientas (RC-43).", "herramientas.")
        self.detecta("RC-43: está pendiente pero no figura en ROADMAP.md")

    def test_tarea_cerrada_exige_carencia_resuelta(self):
        self.estado_rc("RC-22", "Pendiente")
        self.detecta("RC-22: la tarea está marcada [x], pero su estado es pendiente")

    def test_tarea_abierta_no_puede_citar_carencia_resuelta(self):
        self.estado_rc("RC-44", "Resuelta después de 0.3.0")
        self.detecta("RC-44: la tarea sigue [ ], pero su estado es resuelta después de 0.3.0")


class CambiosConBase(Copia):
    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.raiz, check=True, capture_output=True)

    def setUp(self):
        super().setUp()
        self.git("init", "-q")
        self.git("-c", "user.name=prueba", "-c", "user.email=prueba@example.org", "add", "-A")
        self.git("-c", "user.name=prueba", "-c", "user.email=prueba@example.org", "commit", "-qm", "base")
        self.git("tag", "base")

    def confirmar(self):
        self.git("-c", "user.name=prueba", "-c", "user.email=prueba@example.org", "commit", "-qam", "cambio")

    def test_cambio_sin_changelog(self):
        self.cambiar("docs/guia/12-antipatrones.md", "## Diseño\n", "## Diseño\n\nTexto nuevo.\n")
        self.confirmar()
        self.detecta("no añade nada en «Sin publicar»", base="base")

    def test_cambio_sin_fecha_de_revision(self):
        self.cambiar("docs/guia/12-antipatrones.md", "## Diseño\n", "## Diseño\n\nTexto nuevo.\n")
        self.cambiar_sin_publicar("- Texto nuevo.")
        self.confirmar()
        self.detecta("actualiza «Revisado»", hoy=datetime.date(2026, 12, 21), base="base")

    def test_segunda_revision_el_mismo_dia(self):
        self.cambiar("docs/guia/12-antipatrones.md", "## Diseño\n", "## Diseño\n\nTexto nuevo.\n")
        self.cambiar_sin_publicar("- Texto nuevo.")
        self.confirmar()
        self.assertEqual(self.errores(hoy=datetime.date(2026, 12, 20), base="base"), [])

    def test_cambio_completo(self):
        self.cambiar("docs/guia/12-antipatrones.md", "## Diseño\n", "## Diseño\n\nTexto nuevo.\n")
        self.cambiar("docs/guia/12-antipatrones.md", "| 20 de diciembre de 2026 |", "| 21 de diciembre de 2026 |")
        self.cambiar_sin_publicar("- Texto nuevo.")
        self.confirmar()
        self.assertEqual(self.errores(hoy=datetime.date(2026, 12, 21), base="base"), [])


class CasoA10(Copia):
    """El caso de A10 se puede reproducir y el documento coincide con el cálculo."""

    def test_datos_deterministas(self):
        carpeta = self.raiz / "docs/aplicaciones/caso-a10"
        original = (carpeta / "solicitudes.csv").read_bytes()
        subprocess.run([sys.executable, "-I", str(carpeta / "generar_datos.py")], check=True, capture_output=True)
        self.assertEqual((carpeta / "solicitudes.csv").read_bytes(), original)

    def test_cifras_del_documento(self):
        carpeta = RAIZ / "docs/aplicaciones/caso-a10"
        salida = subprocess.run([sys.executable, "-I", str(carpeta / "analisis.py")], check=True,
                                capture_output=True, text=True).stdout
        documento = (RAIZ / "docs/aplicaciones/analisis-exploratorio-datos.md").read_text(encoding="utf-8")
        for cifra in ["media informada 5,6 h", "media informada 3,0 h", "media informada 13,4 h",
                      "Semana 2: 4,6 h", "Efecto composición 0,4 h", "efecto tiempo por tipo 0,6 h",
                      "compleja formulario: 20, media 16,0 h, mediana 16,0 h"]:
            self.assertIn(cifra, salida)
        for cifra in ["5,6 h", "3,0 h", "13,4 h", "4,6 h", "0,4 h", "0,6 h", "16,0 h", "12,4 h"]:
            self.assertIn(cifra, documento)


class CasoA8(Copia):
    """El caso de A8 se puede reproducir y el documento coincide con la simulación."""

    def test_log_determinista(self):
        carpeta = self.raiz / "docs/aplicaciones/caso-a8"
        original = (carpeta / "controlador.log").read_bytes()
        subprocess.run([sys.executable, "-I", str(carpeta / "generar_log.py")], check=True, capture_output=True)
        self.assertEqual((carpeta / "controlador.log").read_bytes(), original)

    def test_cifras_del_documento(self):
        carpeta = RAIZ / "docs/aplicaciones/caso-a8"
        salida = subprocess.run([sys.executable, "-I", str(carpeta / "vigilar.py")], check=True,
                                capture_output=True, text=True).stdout
        documento = (RAIZ / "docs/aplicaciones/vigilancia-alerta.md").read_text(encoding="utf-8")
        for cifra in ["1122 líneas leídas, 282 de nivel warning o error, 3 alertas, 1 aislado registrado, "
                      "1 derivado a triaje",
                      "ALERTA nueva: «Resource uses deprecated API version policy/v1beta1",
                      "ALERTA, crece: «reintentos de sincronización» (5; mediana de los tres días previos 2)",
                      "ALERTA, empeora: «reintentos de sincronización» (15; última alerta con 5)",
                      "reintentos de sincronización: [2, 2, 3, 5, 9, 15, 26]"]:
            self.assertIn(cifra, salida)
        for cifra in ["1.122 líneas leídas, 282", "**3 alertas**", "| 2 | 2 | 3 | 5 | 9 | 15 | 26 |",
                      "(5; mediana previa 2)", "(15; última alerta con 5)"]:
            self.assertIn(cifra, documento)


class ValidacionV6(unittest.TestCase):
    """La muestra de V6 está completa y los scripts calculan acuerdo y cobertura."""

    CARPETA = RAIZ / "docs/validacion/v6"

    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        with (self.CARPETA / "muestra.csv").open(encoding="utf-8") as fichero:
            self.ids = [fila["id"] for fila in csv.DictReader(fichero)]

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def hoja(self, nombre, valores, separador=","):
        ruta = self.tmp / nombre
        with ruta.open("w", newline="", encoding="utf-8-sig") as fichero:
            escritor = csv.writer(fichero, delimiter=separador, lineterminator="\n")
            escritor.writerow(["id", "sector", "texto", "clasificacion", "notas"])
            for identificador, valor in zip(self.ids, valores):
                escritor.writerow([identificador, "", "", valor, ""])
        return ruta

    def ejecutar(self, *args):
        return subprocess.run(
            [sys.executable, "-I", str(self.CARPETA / "concordancia.py"), *map(str, args)],
            capture_output=True, text=True,
        )

    def test_muestra_completa(self):
        self.assertEqual(self.ids, [f"V6-{n:03d}" for n in range(1, 101)])

    def test_acuerdo_cobertura_y_conciliacion(self):
        a = ["A1"] * 70 + ["A3+A2"] * 10 + ["NO ENCAJA"] * 10 + ["INSUFICIENTE"] * 10
        b = ["A1"] * 70 + ["A3"] * 10 + ["A6"] * 10 + ["INSUFICIENTE"] * 10
        conciliacion = self.tmp / "conciliacion.csv"
        resultado = self.ejecutar(self.hoja("a.csv", a), self.hoja("b.csv", b, ";"),
                                  "--conciliacion", conciliacion)
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertIn("Persona A: 80 de 100 asignados (80,0 %)", resultado.stdout)
        self.assertIn("Persona B: 90 de 100 asignados (90,0 %)", resultado.stdout)
        self.assertIn("Acuerdo inicial en el arquetipo principal: 90 de 100 (90,0 %)", resultado.stdout)
        self.assertIn("20 casos por acordar", resultado.stdout)
        final = self.ejecutar("--final", self.hoja("final.csv", a))
        self.assertEqual(final.returncode, 0, final.stderr)
        self.assertIn("Criterio de cobertura (≥ 80,0 % sobre 100): cumple", final.stdout)

    def test_resultados_reproducibles(self):
        salida = self.ejecutar(self.CARPETA / "clasificacion-persona.csv",
                               self.CARPETA / "clasificacion-sesion.csv").stdout
        final = self.ejecutar("--final", self.CARPETA / "conciliacion.csv").stdout
        documento = (self.CARPETA / "resultados.md").read_text(encoding="utf-8")
        for cifra in ["Acuerdo inicial en el arquetipo principal: 71 de 100 (71,0 %); kappa de Cohen 0,67",
                      "Acuerdo en la clasificación completa (con composición): 62 de 100"]:
            self.assertIn(cifra, salida)
        for cifra in ["Cobertura conciliada: 83 de 100 asignados (83,0 %); sobre los clasificables, "
                      "83 de 89 (93,3 %)",
                      "Arquetipo principal: A2 23, A11 15, A10 12, A5 10, A1 5, A3 4, A6 4, A8 4, A9 4, A4 2",
                      "Composiciones: 16"]:
            self.assertIn(cifra, final)
        for cifra in ["83 de 100 (83 %)", "71 de 100 (71 %)", "0,67", "62 de 100", "83 de 89 (93,3 %)",
                      "A2 23 · A11 15 · A10 12 · A5 10 · A1 5 · A3 4 · A6 4 · A8 4 · A9 4 · A4 2",
                      "Hay 16 composiciones"]:
            self.assertIn(cifra, documento)

    def test_detecta_codigo_no_valido(self):
        a = ["A12"] + ["A1"] * 99
        resultado = self.ejecutar(self.hoja("a.csv", a), self.hoja("b.csv", ["A1"] * 100))
        self.assertNotEqual(resultado.returncode, 0)
        self.assertIn("V6-001: valor no válido «A12»", resultado.stderr)

    def test_detecta_identificador_repetido(self):
        hoja = self.hoja("a.csv", ["A1"] * 100)
        texto = hoja.read_text(encoding="utf-8-sig")
        hoja.write_text(texto.replace("V6-002,", "V6-001,", 1), encoding="utf-8-sig")
        resultado = self.ejecutar(hoja, self.hoja("b.csv", ["A1"] * 100))
        self.assertNotEqual(resultado.returncode, 0)
        self.assertIn("V6-001: id repetido", resultado.stderr)


class Utilidades(unittest.TestCase):
    def test_anclas_como_github(self):
        self.assertEqual(comprobar.ancla("P5 · Orquestador–trabajadores"), "p5--orquestadortrabajadores")
        self.assertEqual(comprobar.ancla("2. Marco aplicable *[Volátil]*"), "2-marco-aplicable-volátil")
        self.assertEqual(comprobar.ancla("Fuentes (OpenCode, consultadas en diciembre de 2026)"),
                         "fuentes-opencode-consultadas-en-diciembre-de-2026")

    def test_bloques_de_codigo(self):
        texto = "a\n````markdown\n```\n# dentro\n```\n````\nb"
        self.assertNotIn("dentro", comprobar.sin_codigo(texto))

    def test_plantillas_de_autoria_al_dia(self):
        arquetipo = (HERRAMIENTAS / "plantillas/ficha-arquetipo.md").read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"^- \*\*(.+?):\*\*", arquetipo, re.M), comprobar.CAMPOS_ARQUETIPO)
        perfil = (HERRAMIENTAS / "plantillas/perfil.md").read_text(encoding="utf-8")
        titulos = re.findall(r"^## \d+\. (.+)$", perfil, re.M)
        self.assertEqual(len(titulos), len(comprobar.SECCIONES_PERFIL))
        for titulo, esperado in zip(titulos, comprobar.SECCIONES_PERFIL):
            self.assertTrue(titulo.startswith(esperado), (titulo, esperado))
        elemento = (HERRAMIENTAS / "plantillas/ficha-elemento.md").read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"^- \*\*(.+?):\*\*", elemento, re.M)[:4], comprobar.CAMPOS_ELEMENTO)


if __name__ == "__main__":
    unittest.main(verbosity=1)
