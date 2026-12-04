[⌂ README principal](../../README.md) | [← Anterior](03%20Registro%20de%20riesgos%20V_1_2_0.md)

# Presupuesto del proyecto

| Campo | Valor |
| --- | --- |
| Proyecto | EcoLogística Huancayo - DistriRápido S.A.C. |
| Responsable | Jordy Steve Chancasanampa Torres |
| Modalidad | Individual; responsabilidades Scrum adaptadas |
| Fecha de revisión | 09/10/2026 |
| Versión documental | 1.2.0 |
| Estado | Especificación y plan de trabajo; validación según criterios de aceptación |

## Marco y alcance de estimación

La consigna fija S/500,000 para desarrollo MVP, equivalente aproximado citado USD135,000, y S/120,000 de operación/mantenimiento anual. Son parámetros del caso, no dinero gastado por el estudiante. No se utiliza un tipo de cambio actual ni se declara una cotización de proveedores. Referencia de conversión del propio caso: 500,000/135,000=3.7037037 S/USD; solo sirve para comparación académica.

## Estimación profesional por categoría

| Categoría | USD | % del subtotal sin reserva |
| --- | --- | --- |
| RRHH (CAPEX) | 105000 | 87.14% |
| Herramientas | 3000 | 2.49% |
| Infraestructura/servicios MVP | 12500 | 10.37% |
| Subtotal | 120500 | 100.00% |
| Contingencia 12% del subtotal | 14460 | No aplica |
| Total | 134960 | No aplica |

Total comparativo con tasa implícita del caso: S/499,851.85; margen frente al techo académico: S/148.15. Es un margen muy reducido y no acredita viabilidad con cotizaciones reales; la reserva está incluida y no debe contarse dos veces. Redondear solo al presentar, no en cálculos intermedios.

## Desglose de recursos humanos

| Rol profesional | Horas | USD/h | USD |
| --- | --- | --- | --- |
| PM/Analista | 400 | 35 | 14000 |
| Arquitectura | 360 | 45 | 16200 |
| Desarrollo senior | 800 | 45 | 36000 |
| Desarrollo junior | 592 | 25 | 14800 |
| QA | 480 | 30 | 14400 |
| UI/UX | 320 | 30 | 9600 |
| Total | 2952 | No aplica | 105000 |

Horas y tarifas son hipótesis de un equipo profesional hipotético, conservadas del presupuesto inicial; no representan experiencia, sueldo ni horas ejecutadas por Jordy. 2,952 h /14 semanas≈210.86 h de equipo por semana, equivalentes a 5.27 personas a 40 h/semana. Este modelo no demuestra capacidad de una persona. La capacidad académica se estima por horas disponibles reales y se ajusta con velocidad; todavía no hay registro para calcularla.

## Herramientas e infraestructura: supuestos auditables

| Concepto | Cantidad/horizonte | USD unitario supuesto | USD total |
| --- | --- | --- | --- |
| Herramientas ALM/diseño/QA | 4 meses de bolsa presupuestaria | 750 | 3000 |
| Cómputo API y motor | 4 meses | 1125 | 4500 |
| BD gestionada y backups | 4 meses | 750 | 3000 |
| Mapas/tráfico | 4 meses | 375 | 1500 |
| CI/CD y almacenamiento | 4 meses | 375 | 1500 |
| Configuración, observabilidad y dominio/certificados | Bolsa única | 2000 | 2000 |
| Infraestructura total | No aplica | No aplica | 12500 |

Son asignaciones de presupuesto para justificar el total heredado, no precios actuales ni servicios contratados. La bolsa se distribuye en cuatro meses para cubrir las catorce semanas, conservando los totales; los importes mensuales son límites de asignación hipotéticos, no tarifas verificadas. Si las cotizaciones los superan, ajustar alcance o presupuesto antes de contratar. Antes de aprobar gasto: cotización, moneda, impuestos, límites, vigencia y horizonte. No usar estas cantidades como evidencia de pago.

## Costo de ciclo de vida del software

Horizonte de análisis del caso: tres años. Con S/500,000 de inversión y S/120,000 anual, costo simple sin descuento ni retiro=S/860,000. Este cálculo incluye mantenimiento/soporte anual como bolsa del caso y no suma otra vez los mismos servicios. El desglose anual, crecimiento, renovación y retiro requieren estimación adicional antes de contratación. El TCO de vehículos de RF-06 es un modelo distinto del costo del software; no mezclar ambos totales.

## Gastos personales y control

Flutter/Dart, PostgreSQL y Git se utilizan sin canon de licencia; el esfuerzo de análisis, desarrollo, pruebas y soporte sí tiene valor económico. Figma, Jira, hosting, mapas, dominio, energía y hardware: presupuesto personal controlado por registro de compras. La guía de cierre solicita los comprobantes para calcular ejecución real. Registrar únicamente compras reales con fecha, proveedor, concepto, moneda, monto y comprobante; una tabla vacía significa sin registro, no sin gasto.

**Aclaración de la entrega individual — 03/12/2026:** el cierre usa una estimación propia de S/5 500 de base (268 h × S/20 + S/140), reserva de gestión S/550 separada y ciclo de vida estimado S/9 000 a tres años. [Desglose y relación con Jira](../04%20Cierre/anexos/ESTIMACION_COSTOS_V_1_0_0.md). No se sustituye el marco profesional anterior ni se presenta esta estimación como gasto pagado.

## Gestión de la reserva

Uso ligado a riesgo identificado, importe solicitado, decisión y saldo. No transferir una bolsa a gasto realizado sin evidencia. Revisar estimación por sprint y actualizar historial ante cambio de alcance, tarifas o duración. El informe de estado distingue presupuesto de referencia de ejecución; la guía de cierre define cómo registrar gasto real.

## Historial de control de cambios

| Versión | Fecha | Responsable | Cambio |
|---|---|---|---|
| 1.0.0 | 27/09/2026 | Jordy Steve Chancasanampa Torres | Versión previa del repositorio; conservada en historial Git y respaldo de revisión. |
| 1.1.0 | 07/10/2026 | Jordy Steve Chancasanampa Torres | Refinamiento documental: requisitos verificables, trazabilidad, decisiones y estado real de evidencias. Calendario propuesto, RN-023 y guía de ajustes alineados. Sin modificación del software ni cierre de sprint. |
| 1.2.0 | 09/10/2026 | Jordy Steve Chancasanampa Torres | Coherencia con el incremento comprobado, navegación y expediente S1/S2. |

[⌂ README principal](../../README.md) | [← Anterior](03%20Registro%20de%20riesgos%20V_1_2_0.md)
