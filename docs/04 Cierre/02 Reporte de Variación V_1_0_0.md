[← Volver al README Principal](../../README.md)

# Reporte de Variación (Variance Report)

**Proyecto:** EcoLogística Huancayo. **Responsable:** Jordy Steve Chancasanampa Torres, modalidad individual. **Fecha de corte documental:** 03/12/2026. **Revisión:** 1.3.0. **Zona horaria:** America/Lima.

**Periodo reportado:** revisión al 03/12, comparada con los cortes históricos conservados del 20–23/11. Se distinguen variaciones observadas y ejemplos monetarios de planificación.

**Cómo leer las tablas:** primero se identifica el compromiso; luego se contrasta con la evidencia obtenida. La variación expresa la diferencia; la causa explica por qué ocurrió y la respuesta indica cómo corregirla o prevenirla. Que un dato no esté registrado no significa que su valor sea cero.

## 1. Variación de Cronograma

| Métrica / Aspecto | Detalle |
|---|---|
| Resultados planificados | Presentar siete reportes trazables y sustentar gestión y producto en el turno recibido del 04/12. El calendario original de sprints debe distinguirse de la preparación final. |
| Resultados reales | Reportes, gráficos y evidencias preparados; la aplicación tiene ensayos públicos conservados. No están documentadas la aceptación final, una encuesta aplicada ni la ejecución financiera. |
| Variación obtenida | Diferencia de cumplimiento por entregable, no atraso cuantificado en días. No hay baseline autorizada suficiente para medir el desfase global. |
| Causa raíz | Se concentró el esfuerzo en desarrollo/verificación y se registró parcialmente la gestión. Jira conserva sprints activos/futuros que no coinciden con un cierre formal de sus issues. |
| Respuesta planificada | Jordy revisará fuentes de gestión y acuerdos reales antes de cerrar; mantendrá los cortes históricos y separará registro administrativo, prueba técnica y aceptación. |

**Lectura del cronograma:** una tarea técnicamente comprobada y una tarea administrativamente cerrada son estados distintos. Por eso se contrasta la fecha del ensayo con el estado de Jira, sin inventar días de retraso.

**Conciliación del avance:** la consulta Jira del 03/12 muestra 15 Finalizada y dos En curso, frente a 13/4 del corte conservado. EN-004/EHAPP-18 y EN-005/EHAPP-22 ya figuran Finalizada; sus fechas de resolución son del 20/11. No se afirma que se desarrollaron en diciembre. US-011 y US-012 mantienen el seguimiento abierto.

## 2. Variación de Costo

| Métrica / Aspecto | Detalle |
|---|---|
| Resultados planificados | Propuesta individual: base S/5 500 y reserva de gestión S/550, separada del BAC. Horas y tarifa son estimaciones de planificación. |
| Resultados reales | Jira confirma avance de alcance, pero las 17 incidencias consultadas no contienen registros de trabajo; no permiten calcular horas o costo ejecutado. Se mantiene estimación S/5 500 y reserva separada S/550, elaboradas al cierre, sin tratarlas como presupuesto aprobado retrospectivamente. |
| Variación obtenida | No calculable como costo real. En el ejemplo del reporte 03, EV de referencia S/4 675 frente a AC de cálculo S/4 850 produce CV −S/175. Esa resta no demuestra un sobrecosto pagado. |
| Causa raíz | Ausencia de partes de horas, comprobantes y valoración aceptada por entregable. En el ejemplo, AC es mayor que EV por construcción del caso; no se atribuye causalmente a un gasto ocurrido. |
| Respuesta planificada | Sustituir los importes de cálculo por registros con soporte, validar moneda/base temporal y registrar decisiones sobre reserva. Conservar la estimación como referencia, sin convertir SP a dinero. |

## 3. Variación de Calidad

| Métrica / Aspecto | Detalle |
|---|---|
| Resultados planificados (métricas/criterios) | Formularios válidos, permisos por rol, rutas Huancayo, capacidad/turnos/ventanas coherentes, recepción de versiones y persistencia. Conservar evidencia de los negativos y los bordes. |
| Resultados reales (defectos/pruebas) | 20/11: flujo público completo y lectura Neon; 23/11: cinco escenarios y 23 controles finales. CI del 20/11: 30 E2E y 15 regresiones. Cobertura combinada backend del 18/11: 90,0625 %. Cada cifra mantiene su entorno. |
| Variación obtenida | Run inicial 28/30 frente a repetición 30/30 tras corregir el auxiliar WebKit. La campaña pública detectó esperas/selección de accesibilidad del robot y las corrigió. No hay una nueva tasa de defectos o cobertura de diciembre. |
| Causa raíz | Nodos accesibles transitorios, foco del editor y captura anterior a carga de teselas. Los sondeos públicos incluyen red/TLS y no acreditan el umbral de 500 ms del expediente anterior. |
| Respuesta planificada | Mantener aserciones, confirmar texto antes de enviar, esperar OSM 200 y conservar intentos. No usar éxito de pruebas como satisfacción humana ni como certificación de seguridad. |

**Ejemplo de calidad:** se pasó de 28/30 a 30/30 E2E tras corregir el auxiliar de activación semántica de Flutter en WebKit. Se corrigió la interacción del instrumento, no se rebajó el resultado esperado. La prevención consiste en esperar un estado accesible y conservar las aserciones de negocio y los intentos anteriores.

**Responsable y cierre de acción:** Jordy mantiene cada acción con una evidencia verificable. Una corrección documental no dispara nuevas pruebas de la aplicación si el código no cambió; la siguiente campaña se justifica por cambios, fallos concretos o el ensayo de defensa.


[Índice de cierre](README.md) · [Fuentes, alcance de las cifras e historial](anexos/METODOLOGIA_Y_FUENTES.md).
