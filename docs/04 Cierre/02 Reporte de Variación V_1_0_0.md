[← Volver al README Principal](../../README.md)

# Reporte de Variación (Variance Report)

**Proyecto:** EcoLogística Huancayo. **Responsable:** Jordy Steve Chancasanampa Torres, modalidad individual. **Fecha de corte documental:** 02/12/2026. **Revisión:** 1.1.0. **Zona horaria:** America/Lima.

**Periodo reportado:** revisión al 02/12, comparada con el corte del 23/11. Se distinguen variaciones observadas y ejemplos monetarios de planificación.

## 1. Variación de Cronograma

| Métrica / Aspecto | Detalle |
|---|---|
| Resultados planificados | Presentar siete reportes trazables y sustentar gestión y producto en el turno recibido del 04/12. El calendario original de sprints debe distinguirse de la preparación final. |
| Resultados reales | Reportes, gráficos y evidencias preparados; la aplicación tiene ensayos públicos conservados. No están documentadas la aceptación final, una encuesta aplicada ni la ejecución financiera. |
| Variación obtenida | Diferencia de cumplimiento por entregable, no atraso cuantificado en días. No hay baseline autorizada suficiente para medir el desfase global. |
| Causa raíz | Se concentró el esfuerzo en desarrollo/verificación y se registró parcialmente la gestión. Jira conserva sprints activos/futuros que no coinciden con un cierre formal de sus issues. |
| Respuesta planificada | Jordy revisará fuentes de gestión y acuerdos reales antes de cerrar; mantendrá los cortes históricos y separará registro administrativo, prueba técnica y aceptación. |

## 2. Variación de Costo

| Métrica / Aspecto | Detalle |
|---|---|
| Resultados planificados | Propuesta individual: base S/5 500 y reserva de gestión S/550, separada del BAC. Horas y tarifa son estimaciones de planificación. |
| Resultados reales | Sin costos/horas ejecutados acreditados. La propuesta se elaboró el 02/12; no se denomina presupuesto aprobado retrospectivamente. |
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

**Responsable y cierre de acción:** Jordy mantiene cada acción con una evidencia verificable. Una corrección documental no dispara nuevas pruebas de la aplicación si el código no cambió; la siguiente campaña se justifica por cambios, fallos concretos o el ensayo de defensa.


[Índice de cierre](README.md) · [Fuentes, alcance de las cifras e historial](anexos/METODOLOGIA_Y_FUENTES.md) · [Control de rúbrica](anexos/CONTROL_RUBRICA_SEMANA16.md).
