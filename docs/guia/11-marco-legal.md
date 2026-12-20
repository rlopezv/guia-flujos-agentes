# Marco legal y propiedad intelectual

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Todo el contenido normativo: se revisa cada trimestre | Orientativo; no es asesoramiento jurídico |

> [!NOTE]
> **No es asesoramiento jurídico.** Resume el marco español y europeo aplicable a diciembre de 2026 para orientar las preguntas que hay que hacer a los servicios jurídicos. Contenido volátil: revisar cada trimestre.

| Tema | Situación | Qué implica en los flujos |
|---|---|---|
| **Autoría del código generado** | La Ley de Propiedad Intelectual solo reconoce como autoras a personas físicas. El código generado sin aportación creativa humana difícilmente está protegido; la aportación humana (diseño, selección, modificación) sí puede estarlo | No dar por hecha la exclusividad sobre código generado. Dejar constancia de la aportación humana en la PR |
| **Software creado por personal asalariado** | Los derechos de explotación de un programa creado por una persona asalariada en el ejercicio de sus funciones corresponden al empleador, salvo pacto (art. 97.4 LPI) | Aplica a la parte humana del código. Revisar contratos con subcontratistas para que regulen el uso de IA y la titularidad |
| **Código y licencias de terceros** | Un modelo puede reproducir fragmentos de código con licencia | Escáner de licencias y de similitud en el pipeline; revisión de fragmentos largos; usar los filtros del proveedor si existen |
| **Condiciones del proveedor del modelo** | Titularidad del resultado, uso para entrenamiento, retención e indemnizaciones varían por proveedor y por tipo de cuenta (empresa o consumo) | Conocerlas antes de admitir un tipo de acceso en la matriz del marco |
| **Protección de datos** | RGPD y LOPDGDD | Sin datos personales reales en el entorno de desarrollo; seudonimización según la [ficha de anonimización](../fichas/anonimizacion.md) |
| **Reglamento europeo de IA** | Reglamento (UE) 2024/1689, modificado por el Reglamento (UE) 2026/1744. La obligación de alfabetización en IA aplica desde febrero de 2025. Las obligaciones de alto riesgo se aplazan a diciembre de 2027 (anexo III) y agosto de 2028 (anexo I) | Un asistente de código no suele ser de alto riesgo, pero lo que se desarrolla con él puede serlo. Formar a las personas que usan los agentes y documentarlo |
| **Responsabilidad por productos defectuosos** | La Directiva (UE) 2024/2853 incluye el software; plazo de transposición, 9 de diciembre de 2026 | El código generado tiene la misma responsabilidad que el escrito a mano. Revisión y pruebas igual de exigentes |
| **Ciberresiliencia** | Reglamento (UE) 2024/2847: notificación de vulnerabilidades explotadas desde el 11 de septiembre de 2026; aplicación general en diciembre de 2027 | Para quien comercializa productos con elementos digitales: inventario de componentes y gestión de vulnerabilidades también para lo generado por agentes |
| **Modelos públicos y cuentas personales** | No hay una norma general, europea ni española, que prohíba usarlos. Las restricciones vienen de la protección de datos (sin contrato de encargo de tratamiento), el deber de sigilo, la información clasificada, los secretos empresariales, la seguridad exigida a los servicios y las **instrucciones internas** de cada organización, que sí pueden prohibirlos | Admitidos para consultas generales con suficiente nivel de abstracción (ver [abstraer antes de seudonimizar](../fichas/anonimizacion.md#abstraer-antes-de-seudonimizar)). La seudonimización resuelve parte de lo relativo a datos personales, pero no la información confidencial que no es personal |
| **Sector público** | Requisitos adicionales: seguridad, contratación, reutilización, accesibilidad | Ver los [perfiles de organización](../perfiles/age.md) |

**Regla práctica:** el código generado es código de la organización, con la misma responsabilidad, revisión y pruebas que el escrito por personas. La PR indica que hubo asistencia de un agente.

## Fuentes

- [Real Decreto Legislativo 1/1996, texto refundido de la Ley de Propiedad Intelectual](https://www.boe.es/buscar/act.php?id=BOE-A-1996-8930), artículos 5 y 97.
- [Reglamento (UE) 2016/679, Reglamento General de Protección de Datos](http://data.europa.eu/eli/reg/2016/679/oj) y [Ley Orgánica 3/2018 (LOPDGDD)](https://www.boe.es/buscar/act.php?id=BOE-A-2018-16673).
- [Reglamento (UE) 2024/1689, de Inteligencia Artificial](http://data.europa.eu/eli/reg/2024/1689/oj).
- [Reglamento (UE) 2026/1744, Ómnibus digital sobre IA](http://data.europa.eu/eli/reg/2026/1744/oj), publicado el 24 de julio de 2026: nuevo calendario de las obligaciones de alto riesgo.
- [Directiva (UE) 2024/2853, sobre responsabilidad por productos defectuosos](http://data.europa.eu/eli/dir/2024/2853/oj).
- [Reglamento (UE) 2024/2847, de Ciberresiliencia](http://data.europa.eu/eli/reg/2024/2847/oj).

---

<!-- navegación -->
[← Seguridad de los agentes](10-seguridad.md) · [Índice](../index.md) · [Antipatrones →](12-antipatrones.md)
