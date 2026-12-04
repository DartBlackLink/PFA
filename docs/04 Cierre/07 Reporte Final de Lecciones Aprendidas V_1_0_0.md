[← Volver al README Principal](../../README.md)

# Reporte Final de Lecciones Aprendidas (Final Lessons Learned Report)

**Proyecto:** EcoLogística Huancayo. **Responsable:** Jordy Steve Chancasanampa Torres, modalidad individual. **Corte de seguimiento:** 03/12/2026. **Edición documental:** 04/12/2026. **Revisión:** 1.4.0. **Zona horaria:** America/Lima.

**Fecha de reunión de cierre:** no consta una reunión formal celebrada. Se consolida el aprendizaje documentado por el responsable hasta el 03/12; se preservan las retrospectivas de cada sprint y las evidencias de prueba.

**Cómo leer la matriz:** cada fila reúne una experiencia, lo que conviene repetir, el problema que debe evitarse y una recomendación aplicable. No se limita a decir que hubo errores: transforma lo ocurrido en una forma concreta de trabajar mejor.

## 1. Matriz Consolidada de Aprendizajes

| Categoría de Gestión | Prácticas Efectivas (Qué mantener) | Oportunidades de Mejora (Qué evitar/ajustar) | Recomendación para Futuros Equipos |
|---|---|---|---|
| Desempeño del Equipo (Dinámica ágil y general) | Jordy separó responsabilidades de análisis, desarrollo, pruebas y documentación, aun siendo una sola persona. | El trabajo concentrado aumenta WIP y deja seguimiento para el final. | Limitar tareas simultáneas, reservar momentos de comprobación y registrar bloqueos con fecha y causa; no crear asistentes ficticios. |
| Evolución y Control del Alcance (Predictivo vs. Adaptativo) | Se conservaron RF/RNF, criterios y claves Jira; se distinguió función existente de incremento nuevo. | El Acta de siete sprints y la organización de seis requieren una decisión de alcance trazable. | Aprobar y versionar una rebaseline cuando corresponda; no renumerar ni borrar los antecedentes. |
| Desempeño e Integración del Cronograma Híbrido | Campañas, despliegue y runs tienen fecha y resultado comprobables. | Registrar una resolución tardía no muestra cuándo se desarrolló ni cuándo se aceptó. | Vincular hitos predictivos con entregables adaptativos y registrar inicio, prueba, aceptación y cierre de forma distinta. |
| Gestión del Presupuesto y Costos | Ahora se estima por paquetes, se hace visible el esfuerzo propio y se separa reserva del BAC. | Sin partes de horas o comprobantes no hay costo final real; una referencia profesional puede sobredimensionar un proyecto individual. | Dimensionar el presupuesto al alcance, registrar supuestos, valorar soporte/ciclo de vida y contrastar con ejecución desde el inicio. |
| Técnicas de Estimación (Velocidad, duración, recursos) | Se conservaron campañas con semillas y tamaños diferentes y el caso frío fallido. | Repetir tres destinos no representa toda la ciudad; SP no equivalen a horas o dinero. | Declarar dataset, caché, unidad y distribución; calibrar con datos reales y no mover umbrales después de ver resultados. |
| Procesos de Aseguramiento de Calidad | Se comprobaron contratos, negativos, permisos, persistencia y mapa en navegador; se conservaron intentos fallidos. | Un build válido no garantiza arranque; el robot puede fallar por accesibilidad/foco aunque el dato sea visible. | Aislar causa, confirmar entradas antes de enviar y esperar estados de negocio y teselas; repetir solo componentes afectados. |
| Involucramiento de Interesados (Stakeholders) | Se vincularon requisitos, claves Jira y escenarios; se separaron los informes por sprint y las pruebas por corte. | Mostrar la web o pasar pruebas no recoge la opinión de una persona. | Definir tareas neutrales, obtener respuestas independientes y registrar acuerdos; separar ejemplo numérico y medición humana. |
| Gestión de Riesgos, Incidentes e Impedimentos | Se preservaron datos y entregas anteriores al resolver ubicación, dependencias y versiones. | Una geometría dibujada no basta para demostrar factibilidad ni una notificación acredita recepción. | Validar restricciones en cálculo y confirmación, exigir acuse y comprobar estado en base; no confundir incidencia QA con tráfico real. |

## 2. Conclusiones de la Retrospectiva de Cierre

La principal mejora fue contrastar la misma operación en interfaz, API y PostgreSQL. Así se comprobó que una versión aprobada llegó al repartidor y que la entrega anterior no se alteró. La reoptimización no obtuvo una mejora de distancia/tiempo en el caso público; reconocer ese resultado evitó atribuir ahorros que el algoritmo no produjo.

La segunda lección fue comprobar el instrumento antes de culpar al producto. El texto accesible, el foco y el momento de captura explicaron varios fallos del robot. Las expectativas de negocio se conservaron y los intentos quedaron disponibles. El resultado final no borra lo que falló inicialmente.

En gestión, faltó registrar horas, gastos y aceptación con la misma continuidad que las pruebas. La estimación individual de S/5 500 permite planificar y explicar el costo de oportunidad, pero no reconstruye una contabilidad. El siguiente proyecto debe empezar ese registro desde el primer incremento y mantener la reserva separada.

El responsable conservará en Git las regresiones y el historial de cambios; las credenciales y los respaldos privados permanecerán fuera del repositorio. La recepción de entregables y la valoración de usuarios requieren sus propios registros. Los compromisos siguientes tienen responsable, resultado verificable y condición de cierre; no se afirma que ya se ejecutaron.

**Aplicación práctica de lo aprendido:** ante coordenadas repetidas, deduplicar la consulta vial y reconstruir correctamente sus índices; ante una nueva versión, comprobar aprobación, acuse y datos guardados; ante un fallo visual del robot, revisar foco y carga antes de modificar la lógica. En los tres casos se conserva el resultado esperado y se añade o mantiene una regresión que detecte la repetición del problema.

**Ajuste de gestión comprobado:** la consulta Jira del 03/12 permite describir 15/17 elementos finalizados sin sobrescribir la gráfica histórica de 13/17. Se mantiene como aprendizaje registrar horas y costos durante la ejecución: los 17 elementos consultados no tienen worklogs. La estimación positiva de S/5 500 valora el alcance; el estado Finalizada no demuestra un pago ni autoriza convertir SP en horas.

| Compromiso | Responsable | Evidencia para cerrarlo |
|---|---|---|
| Registrar esfuerzo/costos con soporte durante la ejecución | Jordy | Partes por fecha y referencia, presupuesto revisado y costo ejecutado distinguido del estimado. |
| Aplicar el instrumento humano y analizar sus limitaciones | Jordy | Respuestas anónimas originales y cálculo independiente; n real indicado. |
| Conciliar calendario y decisiones sin reescribir el pasado | Jordy | Versiones y decisiones efectivamente aprobadas, no fechas inferidas. |
| Mantener casos QA nuevos para regresión y transferencia | Jordy | Caso QA identificado, sin reiniciar una entrega finalizada ni usar datos operativos. |

[Retrospectiva Sprint 4](../03%20Implementaci%C3%B3n/Sprint%204/02%20Retrospectiva%20del%20Sprint%20V_1_0_0.md) · [Corrección de Actions](../03%20Implementaci%C3%B3n/evidencias/20261120-correccion-actions/RESULTADOS.md) · [Campaña pública](anexos/CINCO_ESCENARIOS_AUTOMATIZADOS_20261123.md).


[Índice de cierre](README.md) · [Fuentes, alcance de las cifras e historial](anexos/METODOLOGIA_Y_FUENTES.md).
