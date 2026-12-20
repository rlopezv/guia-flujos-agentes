# Perfil de ejemplo: uso personal y código abierto

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Condiciones de los proveedores y referencias normativas (secciones 2, 4 y 6) | Propuesta sin validar. No es asesoramiento jurídico |

> **Perfil de organización** en el sentido del [marco común de desarrollo](../ejemplos/opencode/marco.md) (sección 2): aquí la "organización" es una persona que trabaja en proyectos propios, personales o de código abierto. Es el perfil con menos restricciones externas, pero no sin controles: el riesgo principal pasa de la normativa a **tu propio equipo**, donde están tus credenciales, tu correo y tus datos.
> Si trabajas con código o datos de un cliente o de tu empleador, **este perfil no aplica**: usa el del cliente o el de empresa.

---

## 1. Qué cambia respecto al marco general

| Tema del marco | En el perfil personal |
|---|---|
| Matriz clasificación × tipo de acceso | Casi trivial: todos los accesos admitidos para tus proyectos (sección 3) |
| Cuentas personales | Son la vía normal (sección 4) |
| Perfil de organización y configuración gestionada | No existe: todo va en tu configuración global (capa de persona) |
| Seguridad de los agentes | **Más importante que en una organización**: tu equipo personal no tiene aislamiento ni vigilancia (sección 8) |
| Coste | Lo pagas tú: límites de gasto y modelos locales cobran peso (sección 6) |
| Vibe coding | Aceptable en prototipos y herramientas personales (sección 9) |

---

## 2. Marco aplicable *[Volátil]*

| Norma | Qué implica |
|---|---|
| **Reglamento de IA** | No se aplica a las personas físicas que usan IA en una actividad puramente personal y no profesional (art. 2.10). Si publicas o comercializas lo que desarrollas, las obligaciones dependen de qué sea |
| **RGPD** | La actividad exclusivamente personal o doméstica queda fuera; pero si tu proyecto trata datos de otras personas (usuarios de una aplicación que publicas), aplica |
| **Propiedad intelectual y licencias** | El código generado sin aportación creativa humana difícilmente está protegido; el que reproduzca código de terceros puede infringir su licencia. Importa al publicar en código abierto |
| **Condiciones del proveedor** | Con cuentas de consumo, el proveedor puede usar tus conversaciones para entrenar si no lo desactivas, y la retención varía. Revísalas |

---

## 3. Matriz de accesos

| Clasificación | Modelo local | Clave de API personal | Suscripción personal |
|---|---|---|---|
| **Público** (código abierto, proyectos sin datos sensibles) | Sí | Sí | Sí |
| **Privado propio** (código que no quieres publicar, ideas de negocio) | Sí | Sí, con entrenamiento desactivado | Sí, con entrenamiento desactivado |
| **Con datos personales de terceros** | Preferente | Con seudonimización | Evitar |

---

## 4. Cuentas personales

- Son la vía normal. Desactiva el uso para entrenamiento y la memoria de la cuenta si no los quieres.
- Revisa los [ajustes mínimos](../fichas/anonimizacion.md#ajustes-mínimos-en-modelos-no-corporativos) y dónde está cada uno en Claude, ChatGPT y Gemini ([anexo](../fichas/anexos/implementacion.md#ajustes-de-privacidad-por-proveedor)). Si trabajas con chatbots web, el [prompt de aviso](../fichas/anonimizacion.md#prompts-detectar-en-local-y-avisar-no-proteger) te avisa cuando ya has pegado algo sensible: úsalo para reaccionar (rotar una clave, borrar la conversación), no como protección.
- Una **clave de API** tiene normalmente condiciones más favorables que una suscripción de consumo (sin entrenamiento por defecto en muchos proveedores) y permite poner un proxy local delante.
- Si mezclas proyectos personales y de trabajo en el mismo equipo, separa cuentas y carpetas: una cuenta personal no debe tocar nunca código del trabajo.

---

## 5. Datos y anonimización

- Tus propios datos los decides tú; los de terceros (usuarios, clientes de un proyecto) no.
- Datos de prueba sintéticos también en proyectos personales: es la costumbre que evita errores el día que el proyecto deja de serlo.
- La mesa de anonimización o un proxy local de seudonimización basta cuando haya datos de terceros.

---

## 6. Modelos y coste

| Opción | Cuándo |
|---|---|
| **Modelos locales** (en tu equipo o en un servidor propio) | Coste cero por uso, privacidad total; capacidad limitada por tu hardware. Pásalos por el banco de pruebas para saber para qué roles sirven |
| **Clave de API de pago por uso** | Mejor calidad; fija un **límite de gasto** en la consola del proveedor y un límite de pasos en los agentes |
| **Suscripción** | Coste fijo; útil si el uso es intenso y constante |

Con presupuesto limitado: modelo ligero o local para explorar y resumir, y el más capaz solo para planificar y revisar.

---

## 7. Proveedores

Sin contratación formal. Antes de elegir, revisa: uso para entrenamiento, retención, titularidad del resultado y si el proveedor permite usar su suscripción en herramientas de terceros (algunos lo prohíben expresamente).

---

## 8. Código generado y seguridad: el riesgo está en tu equipo

En un equipo personal, un agente con acceso amplio puede llegar a tus claves SSH, tokens de GitHub, correo, gestor de contraseñas o cookies del navegador. *Prompt injection* no distingue entre equipos personales y corporativos.

- Trabaja en un **contenedor o entorno de desarrollo desechable** para tareas autónomas (N2 o más).
- **Tokens con alcance mínimo y caducidad** para lo que use el agente (p. ej. un token de GitHub limitado a un repositorio).
- No ejecutes el agente en tu carpeta personal ni con acceso a tus ficheros de configuración.
- Revisa toda dependencia nueva que añada el agente antes de instalarla.

---

## 9. Desarrollo guiado por especificaciones y vibe coding

- **Vibe coding:** aceptable para prototipos, scripts personales y exploración. Si el proyecto crece o se publica, pásalo a A9 con comprobación automática.
- **Especificación:** opcional, pero útil en cuanto el proyecto tiene más de una funcionalidad o lo retomas tras semanas: la especificación es la memoria que tú también vas a necesitar.

---

## 10. Lista de comprobación

- [ ] Entrenamiento y memoria desactivados en las cuentas de los proveedores, si así lo quieres
- [ ] Límite de gasto en las claves de API
- [ ] Proyectos personales separados de cualquier código de trabajo
- [ ] Entorno aislado para tareas autónomas; tokens de alcance mínimo
- [ ] Sin datos de terceros reales en los proyectos, o seudonimizados
- [ ] Licencia elegida antes de publicar código generado con asistencia

---

### Fuentes

- Reglamento (UE) 2024/1689 (Reglamento de IA), art. 2.10, y su modificación por el Reglamento (UE) 2026/1744: https://lawandtechnology.eu/en/digital-omnibus-on-ai-official-journal-regulation-2026-1744/
- Propiedad intelectual del código generado por IA: https://protecciondatos-lopd.com/empresas/inteligencia-artificial/derechos/programacion-codigo-fuente/
