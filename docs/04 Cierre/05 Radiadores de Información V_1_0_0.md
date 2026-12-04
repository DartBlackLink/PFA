[← Volver al README Principal](../../README.md)

# Radiadores de Información (Information Radiators)

**Proyecto:** EcoLogística Huancayo. **Responsable:** Jordy Steve Chancasanampa Torres, modalidad individual. **Corte de seguimiento:** 03/12/2026. **Edición documental:** 04/12/2026. **Revisión:** 1.4.0. **Zona horaria:** America/Lima.

**Marco ágil utilizado:** Scrum adaptado a un proyecto individual. Se representa al responsable único y el backlog registrado; no se añade un equipo de cinco personas. El historial de Jira y las capturas conservan sus fechas.

**Diferencia con el reporte 04:** el tablero híbrido resume la salud global del proyecto; estos radiadores muestran cómo se distribuye y cambia el trabajo ágil. SP significa puntos de historia: una estimación relativa de esfuerzo y complejidad, no horas ni dinero.

**Cortes de lectura:** las curvas y capturas de noviembre se preservan. Para el estado vigente se consultó Jira el 03/12: 76 SP Finalizada y 8 SP En curso, de 84; 15 elementos finalizados y dos En curso, de 17. Los registros de trabajo están vacíos: esa ausencia no permite inferir costo cero ni horas ejecutadas.

## 1. Burndown Chart (Trabajo Restante)

![Trabajo restante registrado hasta el corte del 20/11](evidencias/graficos/02-burndown-real-referencia.png)

**Análisis de velocidad y tasa de finalización:** quedan 16 SP fuera de Done sobre 84 estimados en el corte del 20/11. La curva se reconstruyó con transiciones, incluidas reaperturas. El gráfico presenta únicamente la serie observada y termina en la fecha de su corte. No se añade una fecha objetivo ajena al calendario del proyecto ni una línea ideal sin aprobación. No se calcula velocidad de sprints no cerrados ni se completan días futuros con cierres supuestos.

## 2. Burnup Chart (Trabajo Completado y Cambios de Alcance)

![Alcance y trabajo registrado como Done](evidencias/graficos/01-burnup-real.png)

**Análisis de alcance vs. trabajo aceptado:** el registro muestra 68/84 SP Done, 80,95238095 %. Es avance administrativo del backlog; no recepción formal del producto ni valor ganado monetario. Las estimaciones se aplican según la fecha de su cambio, evitando imponer el alcance actual a todo el pasado. Las evidencias de ejecución se consultan separadamente.

**Lectura conjunta:** Burndown responde cuánto falta; Burnup, cuánto se completó y si cambió el alcance. Sus 16 SP restantes y 68 SP Done suman los 84 SP del corte. Esa coherencia no convierte el porcentaje administrativo en aceptación del producto.

## 3. Task Board / Tablero Kanban

![Resumen reconstruido del backlog](evidencias/graficos/04-kanban-reconstruido.png)

![Captura original del backlog](evidencias/20261120-verificacion-publica/02-jira-backlog-original.jpg)

![Captura original del tablero activo](evidencias/20261120-verificacion-publica/03-jira-tablero-activo-original.jpg)

**Análisis de flujo y cuellos de botella:** el agregado contiene 13 Done y cuatro En curso: EHAPP-18/EN-004, EHAPP-22/EN-005, EHAPP-23/US-011 y EHAPP-24/US-012. El tablero activo nativo corresponde al Sprint 1 y muestra solo dos Done; no representa los 17 elementos agregados. No se alteró Jira para obtener un gráfico de cierre. Los sprints futuros sin fechas no proporcionan una curva histórica nativa verificable.

**Uso del tablero:** revisar primero los cuatro elementos En curso, identificar qué criterio o soporte impide cerrarlos y limitar trabajo nuevo hasta resolverlo. Las capturas nativas muestran la vista original; el gráfico agregado reúne elementos de varios sprints y no debe presentarse como una captura del tablero activo.

**Detalle por sprint según la consulta del 03/12 (sin modificar Jira):**

| Sprint | Elementos asociados | Finalizada / total | SP Finalizada / total | Lectura del avance |
|---|---|---:|---:|---|
| 1 | EHAPP-8, EHAPP-9 | 2/2 | 6/6 | Base técnica y acceso por rol. |
| 2 | EHAPP-10, EHAPP-11, EHAPP-12 | 3/3 | 13/13 | Flota, conductores y pedidos. |
| 3 | EHAPP-13 | 1/1 | 13/13 | Generación de rutas optimizadas. |
| 4 | EHAPP-14, EHAPP-15, EHAPP-16 | 3/3 | 15/15 | Rendimiento, mapa y dashboard. |
| 5 | EHAPP-17, EHAPP-19, EHAPP-20, EHAPP-21 | 4/4 | 21/21 | Seguridad, PDF, incidencias y reoptimización. |
| 6 | EHAPP-18, EHAPP-22, EHAPP-23, EHAPP-24 | 2/4 | 8/16 | EN-004 y EN-005 finalizadas; US-011 y US-012 En curso. |

![Comparación entre el corte conservado y la consulta Jira del 03/12](evidencias/graficos/11-comparacion-jira-20261203.png)

La consulta actual conserva Sprint 1 active y Sprints 2–6 future. Una incidencia Finalizada y un sprint cerrado son hechos distintos. Fuente: [consulta de los 17 elementos en Jira](https://ecologistica.atlassian.net/issues/?jql=project%20%3D%20EHAPP%20AND%20key%20%3E%3D%20EHAPP-8%20AND%20key%20%3C%3D%20EHAPP-24%20ORDER%20BY%20key). El porcentaje de puntos usa 76/84; el de elementos, 15/17. Ninguno equivale a costo ejecutado ni recepción formal de la entrega.

## 4. Mood Chart (Estado de Ánimo del Equipo)

| Integrante / Rol | Sprint 1 | Sprint 2 | Sprint 3 | Sprint final / valoración actual |
|---|---|---|---|---|
| Jordy / responsable único | Sin autovaloración registrada | Sin autovaloración registrada | Sin autovaloración registrada | 5/5, respuesta directa del 20/11/2026 |

![Autovaloración individual documentada](evidencias/graficos/10-mood-actual-20261120.png)

**Interpretación del clima laboral:** el punto expresa ánimo actual favorable de una persona. No permite reconstruir el clima de iteraciones anteriores ni inferir una tendencia. Tampoco mide satisfacción de clientes, SUS o CSI. El registro se conserva con su fecha, sin extenderlo al 02/12 por suposición.

## 5. Tableros de Retrospectiva

![Aprendizajes y acciones consolidados](evidencias/graficos/08-retrospectiva-consolidada.png)

**Lo que funcionó bien:** comprobar UI, API y base; mantener datos previos y evidencias negativas; diferenciar propuesta, aprobación y recepción. **Oportunidades de mejora:** registrar costos/calendario durante la ejecución y obtener valoración humana. **Acciones implementadas:** validaciones temporales, persistencia de ETA, deduplicación vial, caso de coordenada única y sincronización del instrumento de accesibilidad. Las acciones restantes tienen responsable y evidencia de cierre en el anexo. El radiador consolida retrospectivas existentes; no acredita una reunión final celebrada.

## 6. Radiador complementario de verificación técnica

![Cinco escenarios técnicos de la web pública](evidencias/20261123-cinco-escenarios/radiador-cinco-escenarios.png)

Cinco escenarios automatizados y 23 controles finales aprobados el 23/11, con mapa base OSM comprobado antes de capturar. Son pruebas técnicas, no cinco participantes humanos. Los intentos y las correcciones de lectura/foco del instrumento se mantienen en el [informe reproducible](anexos/CINCO_ESCENARIOS_AUTOMATIZADOS_20261123.md).


[Índice de cierre](README.md) · [Fuentes, alcance de las cifras e historial](anexos/METODOLOGIA_Y_FUENTES.md).
