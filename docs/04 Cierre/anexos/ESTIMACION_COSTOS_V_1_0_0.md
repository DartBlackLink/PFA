# Estimación de costos del proyecto individual

**Fecha de elaboración:** 02/12/2026. **Versión:** 1.1.0. **Revisión de trazabilidad:** 03/12/2026. **Moneda:** PEN. **Alcance:** web ADMIN/REPARTIDOR, backend, datos, pruebas y documentación. No es una factura, una autorización de gasto ni una reconstrucción de horas realmente trabajadas.

## 1. Método y supuestos

Se estima por paquetes de trabajo a partir de los componentes existentes. Se valora el esfuerzo propio a **S/20 por hora**, un supuesto de planificación elegido para hacer visible el costo de oportunidad; no es una tarifa de mercado verificada ni un pago recibido por Jordy. Las horas son estimaciones, no partes de trabajo. No se convierten Story Points a horas o moneda. El equipo de cómputo se considera disponible; no se imputa una nueva compra.

| Paquete de trabajo | Esfuerzo estimado | Tarifa de referencia | Valor estimado |
|---|---:|---:|---:|
| Análisis y modelado | 24 h | S/20/h | S/480,00 |
| Backend, datos y migraciones | 48 h | S/20/h | S/960,00 |
| Web ADMIN: gestión y formularios | 44 h | S/20/h | S/880,00 |
| Web REPARTIDOR: operación y permisos | 32 h | S/20/h | S/640,00 |
| Optimización, mapas e incidencias | 44 h | S/20/h | S/880,00 |
| QA, seguridad y responsive | 36 h | S/20/h | S/720,00 |
| Documentación y cierre | 24 h | S/20/h | S/480,00 |
| Publicación y transferencia técnica | 16 h | S/20/h | S/320,00 |
| **Total esfuerzo** | **268 h** | | **S/5 360,00** |
| Provisión incremental de conectividad y energía | Bolsa de referencia | Sin cotización ni comprobante aportado | S/140,00 |
| **Base de costos / BAC referencial** | | | **S/5 500,00** |
| Reserva de gestión, fuera del BAC | 10 % de la base | Su uso requeriría decisión registrada | S/550,00 |
| **Envolvente de planificación** | | | **S/6 050,00** |

La reserva se mantiene **fuera del BAC** para no contar dos veces el mismo recurso. No se declara utilizada. El presupuesto vigente de este anexo es una nueva propuesta para el alcance individual; no reemplaza retroactivamente la línea base profesional del caso de clase ni la convierte en gastos reales.

**Relación de paquetes y trabajo verificado en Jira (consulta 03/12):**

| Paquete estimado | Claves relacionadas / fase | Relación con el avance |
|---|---|---|
| Análisis/modelado S/480 y documentación S/480 | Requisitos y seguimiento transversales; EN-005/EHAPP-22 | Preparación y evidencia de los seis sprints; no se vuelve a cargar por cada historia. |
| Backend/datos S/960 | EN-001 y reglas comunes de US-001 a US-012 | Soporte compartido; su valor está incluido una sola vez. |
| ADMIN S/880 y REPARTIDOR S/640 | US-001/002/003/004/006/007/008/009/010; US-011/012 en seguimiento | Formularios y operación por rol; las incidencias no contienen horas registradas. |
| Optimización/mapas/incidencias S/880 | US-005/006/009/010 y EN-002; Sprints 3–5 | Motor y recorrido local con operación de versiones. |
| QA/seguridad/responsive S/720 | EN-002/003/004/005 y criterios de las US | Verificación transversal; no confundir su costo estimado con cobertura o SP. |
| Publicación/transferencia S/320 y provisión S/140 | Preparación y hosting/operación de la entrega | Tiempo de configuración y recursos de referencia, aun usando planes gratuitos. |

Las claves contextualizan los paquetes; **no distribuyen retroactivamente horas o dinero por incidencia**. Los importes se contabilizan una vez en el presupuesto de ocho paquetes, sin convertir SP ni duplicar componentes compartidos. Jira confirma 15/17 elementos Finalizada y 76/84 SP; cero worklogs en los 17 elementos significa ausencia de registro, no trabajo ni costo nulos.



## 2. Factibilidad y sensibilidad

Las 268 horas equivalen a unas 22,3 h/semana si se distribuyeran en doce semanas. Esa equivalencia sirve para revisar viabilidad, no demuestra el horario que se trabajó. Manteniendo horas y provisión, una tarifa de S/15/h daría S/4 160 de base; S/25/h, S/6 840. Con tarifa S/20/h y variación de esfuerzo ±20 %, la base estaría entre S/4 428 y S/6 572, antes de reserva. Estas bandas evitan presentar una estimación puntual como exactitud contable.

## 3. Referencias del ejercicio EVM

El reporte 03 utiliza BAC S/5 500. Para mostrar las fórmulas, se modelan tres cortes comparativos con PV, EV e importe AC de referencia. Los cortes fueron preparados el 02/12; **no son registros financieros capturados en las fechas de las pruebas**. El AC ejecutado y la aceptación monetaria real siguen sin soporte aportado. Entradas (archivo auxiliar retirado de Git; registro conservado fuera del repositorio) · Cálculo exacto (archivo auxiliar retirado de Git; registro conservado fuera del repositorio).

## 4. Costo de ciclo de vida

| Etapa | Regla de estimación | Importe |
|---|---|---:|
| Construcción y preparación de entrega | Base descrita arriba, reserva excluida | S/5 500,00 |
| Mantenimiento anual | 4 h/mes × 12 × S/20/h | S/960,00/año |
| Operación y respaldo anual | Provisión de S/15/mes, no precio de un proveedor | S/180,00/año |
| Tres años de mantenimiento y operación | 3 × (960 + 180) | S/3 420,00 |
| Retiro y archivo | 4 h × S/20/h | S/80,00 |
| **Total de ciclo de vida a tres años** | Sin descuento financiero, inflación ni reserva consumida | **S/9 000,00** |

La publicación observada utiliza planes gratuitos; eso no elimina el esfuerzo de soporte ni garantiza gratuidad futura. La bolsa anual no corresponde a un servicio contratado. Si se incluyera toda la reserva inicial, el techo de referencia del ciclo sería S/9 550. No se suma la reserva dos veces ni se afirma que se haya pagado.

## 5. Control y sustitución por datos ejecutados

Para informar costo real, usar [el registro de horas/gastos](HORAS_Y_GASTOS_REALES.csv), referencias de comprobantes y aceptación por entregable. Registrar una nueva línea base solo con decisión explícita; no modificar el pasado para mejorar índices. Los soportes personales se conservan fuera de Git. Una solicitud de estimar no equivale a aprobar una ejecución financiera.

[README principal](../../../README.md) · [Reporte EVM](../03%20Reporte%20de%20An%C3%A1lisis%20de%20Valor%20Ganado%20-%20EVM%20V_1_0_0.md).
