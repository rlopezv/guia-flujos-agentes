# Perfil de ejemplo: empresa privada en la UE (sector no regulado)

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 8 de diciembre de 2026 | marzo de 2027 | Referencias normativas y condiciones de proveedores (secciones 2, 6 y 7) | Propuesta sin validar con una empresa. No es asesoramiento jurídico |

> **Perfil de organización** en el sentido del [marco común de desarrollo](../ejemplos/opencode/marco.md) (sección 2) para una empresa privada de la UE que desarrolla software (producto propio o para clientes) fuera de sectores con regulación específica (banca, seguros, sanidad, energía…). Marco regulatorio menos exigente que el de la AGE: sin ENS ni contratación pública, pero con protección de datos, secretos empresariales, obligaciones con clientes y, si vende productos con software, ciberresiliencia.
> Para sectores regulados, este perfil es solo un punto de partida.

---

## 1. Qué cambia respecto al marco general

| Tema del marco | En una empresa privada |
|---|---|
| Matriz clasificación × tipo de acceso | La clasificación depende sobre todo de **de quién es el código y los datos**: propios o de un cliente (sección 3) |
| Cuentas personales | Solo para consultas generales con suficiente nivel de abstracción y código ya publicado; nunca código ni datos de la empresa o de clientes (sección 4) |
| Modelos | Normalmente planes de empresa de proveedores comerciales, con contrato de encargo de tratamiento; on-premise opcional (sección 6) |
| Contratación | Libre, sin procedimiento público: la adopción puede ser rápida, pero hay que revisar las condiciones igual (sección 7) |
| Contratos con clientes | Pueden prohibir o limitar el uso de IA sobre su código o sus datos: **mandan sobre la matriz** |
| Gobernanza | Más ligera: un responsable del marco, el DPD si la empresa lo necesita, y los responsables de cada cliente |

---

## 2. Marco aplicable *[Volátil]*

| Norma | Qué implica en los flujos con agentes |
|---|---|
| **RGPD y LOPDGDD** | Contrato de encargo de tratamiento con el proveedor del modelo si van datos personales; sin datos personales reales en desarrollo |
| **Secretos empresariales** (Ley 1/2019) | La protección exige medidas razonables para mantener el secreto. Enviar código o información estratégica a un servicio sin las garantías adecuadas puede debilitarla |
| **Reglamento de IA** (UE 2024/1689, modificado por el 2026/1744) | Alfabetización en IA del personal. Si la empresa desarrolla sistemas de IA, sus obligaciones dependen del riesgo del sistema (alto riesgo aplazado a diciembre de 2027) |
| **Responsabilidad por productos defectuosos** (Directiva 2024/2853) | Incluye el software. El código generado tiene la misma responsabilidad que el escrito a mano |
| **Ciberresiliencia** (Reglamento 2024/2847) | Si la empresa comercializa productos con elementos digitales: notificación de vulnerabilidades explotadas desde septiembre de 2026; aplicación general en diciembre de 2027 |
| **NIS2** | Solo si la empresa entra en su ámbito por sector y tamaño, según su transposición en España. Comprobarlo |
| **Contratos con clientes** | Confidencialidad, titularidad del código entregado y, cada vez más, cláusulas sobre uso de IA |

---

## 3. Matriz de accesos

| Clasificación del repositorio | On-premise | Plan de empresa con contrato | Clave o suscripción personal |
|---|---|---|---|
| **Público** (código abierto de la empresa) | Sí | Sí | Solo si la empresa lo admite |
| **Interno** (producto propio) | Sí | Sí | No |
| **Cliente** (código o datos de un cliente) | Según contrato con el cliente | Según contrato con el cliente | No |
| **Confidencial** (estrategia, seguridad, secretos empresariales) | Sí | Solo si las condiciones del proveedor lo cubren (sin entrenamiento, retención acordada) | No |

---

## 4. Cuentas personales

Es el riesgo más habitual en empresas: personas que usan su suscripción personal porque es más cómodo o porque la empresa no ofrece alternativa ("IA en la sombra").

- No se admiten para código ni datos de la empresa o de clientes.
- **Sí para consultas generales con suficiente nivel de abstracción**: cómo funciona algo, cómo resolver un tipo de problema, con ejemplos inventados. Es una buena práctica que conviene enseñar, porque reduce la tentación de pegar el caso real (ver "Antes de anonimizar: abstraer" en la guía).
- No hay una norma que lo prohíba con carácter general: la restricción viene de la protección de datos, los secretos empresariales, los contratos con clientes y la política interna de la empresa.
- La mejor prevención es **ofrecer una alternativa corporativa** cómoda; prohibir sin alternativa empuja al uso oculto.
- Se combinan con las medidas de la ficha de anonimización: prevención de fugas en el navegador y bloqueo de las API directas salvo por la vía corporativa.

---

## 5. Datos y anonimización

- Sin datos reales de clientes en entornos de desarrollo: datos sintéticos.
- Pasarela de seudonimización cuando haya datos personales o de clientes en los flujos ([ficha de anonimización](../fichas/anonimizacion.md)).
- Diccionarios internos con nombres de clientes y proyectos, para que no salgan aunque el texto no tenga datos personales.

---

## 6. Modelos y servicios *[Volátil]*

| Opción | Cuándo |
|---|---|
| **Plan de empresa de un proveedor comercial** | La vía más habitual: condiciones sin entrenamiento, retención acordada, inicio de sesión corporativo |
| **Proveedor a través de una nube que ya se usa** | Si la empresa ya tiene contrato con una nube que ofrece los modelos, se aprovecha ese marco contractual y su región |
| **On-premise o nube privada** | Para código confidencial o clientes que lo exigen. Pasar los modelos por el banco de pruebas |

### Programas públicos de apoyo a pymes en España *[Volátil · diciembre de 2026]*

| Programa | Qué es | Estado |
|---|---|---|
| **Bono de IA para pymes y autónomos** (Plan IA360) | Unos 600 millones para proyectos que transformen procesos con IA, no para suscripciones. Proveedores tecnológicos europeos que aporten valor propio (desarrollo, integración, datos, conocimiento sectorial). Diagnóstico previo, caso de uso concreto, medición de resultados, pagos por hitos y formación del personal | Anunciado en septiembre de 2026. Piloto y preparación normativa en el primer semestre de 2027; convocatoria general antes de que acabe 2027. Aún no se puede solicitar |
| **Red Neurona** | Red de centros donde las pymes prueban soluciones de IA con sus propios datos, con mentoría del CDTI y del ICEX y un centro de capacidad avanzada para prototipos | Piloto constituido el 23 de noviembre de 2026 en Extremadura con 28 empresas; extensión a otras comunidades prevista en 2027 |

No son una plataforma pública con modelos: no ofrecen acceso a modelos como servicio. Encajan con el marco en otro punto: el bono exige **diagnóstico, medición de resultados y formación**, que es lo que aportan el banco de pruebas, las métricas del marco y la alfabetización en IA.

---

## 7. Proveedores y contratos

Sin contratación pública, pero con la misma revisión:
- Contrato de encargo de tratamiento si van datos personales.
- No uso de datos para entrenamiento; retención; región del tratamiento.
- Titularidad del resultado e indemnizaciones del proveedor.
- Inicio de sesión corporativo y gestión de bajas de personal.
- Revisar los contratos con clientes antes de usar agentes en sus proyectos, y añadir una cláusula de uso de IA en los nuevos.

---

## 8. Requisitos del código generado

| Requisito | Qué comprobar |
|---|---|
| Licencias de terceros | Escáner de licencias y de similitud en el pipeline |
| Seguridad | Mismas revisiones y pruebas que el código escrito a mano; dependencias nuevas revisadas |
| Productos con elementos digitales | Inventario de componentes (SBOM) y gestión de vulnerabilidades, si aplica el Reglamento de Ciberresiliencia |
| Requisitos del cliente | Los que fije el contrato (accesibilidad, normas de codificación, auditoría) |

---

## 9. Desarrollo guiado por especificaciones y vibe coding

- **Especificación:** recomendable para funcionalidades y trabajo para clientes. Los criterios de aceptación de la especificación sirven también para la aceptación del cliente.
- **Vibe coding:** solo prototipos internos y pruebas de concepto con datos sintéticos; nunca en código entregado a clientes ni en producción.

---

## 10. Lista de comprobación

- [ ] Responsable del marco y, si procede, DPD identificados
- [ ] Plan de empresa con condiciones revisadas (entrenamiento, retención, región, encargo de tratamiento)
- [ ] Matriz de accesos aprobada, con la columna "cliente" revisada contra los contratos vigentes
- [ ] Alternativa corporativa disponible antes de prohibir las cuentas personales
- [ ] Plan de alfabetización en IA del personal
- [ ] Escáner de licencias y de secretos en el pipeline
- [ ] Comprobado si aplican el Reglamento de Ciberresiliencia y NIS2

---

### Fuentes

- Reglamento (UE) 2026/1744 (modificación del Reglamento de IA): https://lawandtechnology.eu/en/digital-omnibus-on-ai-official-journal-regulation-2026-1744/
- Reglamento de Ciberresiliencia, obligaciones de notificación: https://digital-strategy.ec.europa.eu/en/policies/cra-reporting
- Bono de IA para pymes (600 millones): https://www.autonomosyemprendedor.es/articulo/todo-digital/autonomos-pymes-necesitaran-proyecto-concreto-ia-optar-600-millones-que-anuncia-gobierno/20260929151926056060.html
- Red Neurona: https://iaenunminuto.com/noticias/2026-11-23-gobierno-red-neurona-ia-pymes-extremadura/
- Directiva de responsabilidad por productos defectuosos, transposición: https://www.faegredrinker.com/en/insights/publications/2026/6/transposing-the-eus-new-product-liability-directive-a-member-state-progress-report
- Propiedad intelectual del código generado por IA: https://protecciondatos-lopd.com/empresas/inteligencia-artificial/derechos/programacion-codigo-fuente/
