# Cambios

## 0.2.2 · 8 de diciembre de 2026

- Aviso de trabajo personal ampliado: elaborado a título personal, fuera del ejercicio de cualquier función pública, sin medios de ninguna organización y solo con información pública.
- Hoja de ruta: los repositorios antiguos se citan por su nombre, sin enlace, hasta recrearlos.

## 0.2.1 · 8 de diciembre de 2026

- Ficha de anonimización: «Encaja bien / encaja peor» en lista y tabla, que antes se leía como un solo párrafo.
- Se retira la sección «Sector público español» de la ficha; su contenido útil pasa a «Pasarela o aplicación». La ficha y los ejemplos de OpenCode remiten ahora a los tres perfiles por igual, no solo al de la AGE.
- Guía de uso de OpenCode: se alinea con el perfil AGE (cuentas personales solo para consultas abstraídas).

## 0.2.0 · 8 de diciembre de 2026

- La guía se lee directamente en GitHub: se retira MkDocs (configuración, dependencias y workflow de publicación).
- Avisos convertidos a la sintaxis de GitHub (`> [!NOTE]`, `> [!WARNING]`).
- Navegación anterior / índice / siguiente al final de cada página de la guía.
- Las comprobaciones solo necesitan Python 3 y detectan avisos con sintaxis de MkDocs.
- `tools/comprobar.py`: verifica que los enlaces de navegación de la guía siguen la numeración; prueba positiva y detección de un enlace incorrecto.

## 0.1.2 · 8 de diciembre de 2026

- Casos de uso: diagrama de cuadrantes según autonomía y repetición.
- `opencode.jsonc`: configuración de OpenCode 2 para trabajar en el repositorio (comandos permitidos, acceso fuera del proyecto y contenido externo con aprobación, lectura de secretos y `push --force` denegados).
- `ROADMAP.md`: trabajo pendiente (validación, repositorios relacionados, contenido, publicación).

## 0.1.1 · 8 de diciembre de 2026

- Anonimización: nueva sección "Antes de anonimizar: abstraer". Las consultas generales con suficiente nivel de abstracción se pueden hacer con modelos públicos y cuentas personales; niveles de caso completo, seudonimizado, generalizado y abstraído, y preguntas para comprobarlo.
- Marco legal: no hay una norma general que prohíba los modelos públicos o las cuentas personales; de dónde vienen las restricciones.
- Perfiles AGE y empresa: cuentas personales admitidas solo para consultas abstraídas; ejemplos de instrucciones internas (CGPJ 2/2026, Diputación de Cádiz).

## 0.1.0 · 8 de diciembre de 2026

Primera versión pública.

- Guía: taxonomía de 28 elementos, patrones P1–P7, arquetipos A1–A9, método, plantilla, migración asistida, desarrollo agéntico (incluido desde cero), anonimización, seguridad de los agentes, marco legal y antipatrones.
- Perfiles de ejemplo: personal, empresa privada y Administración General del Estado.
- Ficha resuelta de anonimización de consultas a modelos públicos.
- Ejemplo de marco común de desarrollo con OpenCode y su guía de uso.
- Banco de pruebas y plan de validación (definidos, no ejecutados).
- Plantillas: ficha de flujo, instrucciones del proyecto, especificación, entrada de catálogo.
