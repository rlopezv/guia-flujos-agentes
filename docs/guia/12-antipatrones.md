# Antipatrones

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Ninguno | Estable |

## Generales

- **Multiagente por defecto.** Añade coste y puntos de fallo. Justifícalo con una evaluación frente a un patrón más simple.
- **Herramientas mal descritas.** Si una persona nueva no entendería la herramienta por su descripción, el modelo tampoco.
- **Sin criterio de parada.** Todo bucle necesita límite de pasos, de presupuesto y una definición de "terminado".
- **Contexto saturado.** Volcar documentos y resultados completos degrada la calidad. Filtra, resume, delega en subagentes.
- **Aprobar todo o nada.** Pon la intervención humana solo donde el error es caro o irreversible.
- **Iterar sin evaluaciones.** Sin un conjunto de casos fijo, cada cambio arregla un ejemplo y rompe otro sin que lo veas.

## Diseño

- **Autonomía sin comprobación.** Dar a un agente libertad para decidir el recorrido cuando nada le dice si va bien. El tipo de comprobación fija el techo de autonomía ([arquetipos](07-arquetipos.md#comprobación-y-autonomía)).
- **Arquetipo forzado.** Encajar un proceso en un arquetipo que no produce lo que el proceso necesita. Si no encaja, diseña desde el patrón y anota el caso.
- **Debate como adorno.** Usar P9 donde una votación independiente (P4) o un evaluador (P6) bastan: multiplica turnos y coste sin mejorar el resultado.
- ***Handoffs* en círculo.** En P8, agentes que se devuelven el caso sin avanzar. Define destinos permitidos, un responsable actual y una condición de parada.

## Seguridad

- **Confiar en el prompt como defensa.** Pedir al modelo que ignore instrucciones ocultas ayuda, pero no protege. Rompe la combinación peligrosa con permisos y canales de salida ([seguridad](10-seguridad.md)).
- **Permisos heredados.** El agente que recibe un *handoff* o un resultado de otro agente actúa con los permisos del más privilegiado.
- **Revisar el relato.** Aprobar porque la explicación del agente convence, sin mirar el diff, los datos o las pruebas.

## Coste y operación

- **Modelo grande en todos los pasos.** Clasificar o extraer con el modelo más caro cuando uno pequeño basta.
- **Flujos programados mudos.** Ejecuciones por calendario o por evento sin aviso de resultado ni de error.
- **Prototipo eterno.** Un flujo que funciona en demostraciones pero nunca tiene trazas, umbral de paso a producción ni responsable.

---

<!-- navegación -->
[← Marco legal y propiedad intelectual](11-marco-legal.md) · [Índice](../index.md) · [Correspondencia con otros catálogos →](13-otros-catalogos.md)
