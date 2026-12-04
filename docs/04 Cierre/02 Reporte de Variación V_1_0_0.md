[← Volver al README Principal](../../README.md)

# Reporte de Variación del Proyecto

**Proyecto:** EcoLogística Huancayo. **Responsable:** Jordy Steve Chancasanampa Torres, modalidad individual. **Corte de seguimiento:** 03/12/2026. **Edición documental:** 04/12/2026. **Revisión:** 1.4.0. **Zona horaria:** America/Lima.

**Comparación:** compromisos funcionales y de gestión frente a resultados disponibles hasta el 03/12. Se distinguen diferencias observadas y referencias económicas; no se utiliza un calendario externo al proyecto para medir su desempeño.

## 1. Variación de Cronograma

| Métrica / Aspecto | Detalle |
|---|---|
| Resultados planificados | Desarrollar y verificar los incrementos del backlog, con seguimiento por sprint y criterios de cierre trazables. |
| Resultados reales | La consulta del 03/12 registra 15/17 elementos Finalizada y 76/84 SP. US-011 y US-012 siguen En curso; los sprints conservan estados active/future. Existen hitos técnicos de despliegue y pruebas fechados. |
| Variación obtenida | Hay diferencia entre avance de incidencias y cierre de iteraciones. No se cuantifica atraso en días ni velocidad de sprints sin calendario y cierre suficientes. |
| Causa raíz | Los cambios funcionales y pruebas se registraron con mayor continuidad que el calendario, esfuerzo y decisiones de cierre. |
| Respuesta planificada | Contrastar criterios de US-011/US-012 con pruebas y estados guardados; conciliar el calendario con decisiones reales, sin cambiar fechas históricas para aparentar cumplimiento. |

El corte histórico conservado mostraba 13 Finalizada y cuatro En curso. EN-004/EHAPP-18 y EN-005/EHAPP-22 figuran Finalizada en la consulta posterior, con resoluciones del 20/11. La diferencia entre cortes no demuestra dos funciones desarrolladas en diciembre.

## 2. Variación de Costo

| Métrica / Aspecto | Detalle |
|---|---|
| Resultados planificados | Base individual estimada S/5 500 y reserva de gestión separada S/550; paquetes de análisis, desarrollo, pruebas, documentación y publicación. |
| Resultados reales | No hay worklogs en las 17 incidencias consultadas ni registro completo de costos ejecutados. La estimación valora el alcance, pero no acredita gastos. |
| Variación obtenida | No calculable como desviación contable. En el ejercicio EVM, EV S/4 675 menos AC de referencia S/4 850 = CV −S/175; no es un sobrecosto pagado. |
| Causa raíz | Falta de registros por fecha, comprobantes y valoración aceptada por entregable. Las diferencias del modelo no se atribuyen a gastos ocurridos sin soporte. |
| Respuesta planificada | Registrar horas/costos con soporte y comparar bases homogéneas. Mantener estimación, reserva y ejecución separadas, sin convertir SP en dinero. |

## 3. Variación de Calidad

| Métrica / Aspecto | Detalle |
|---|---|
| Resultados planificados | Validar campos y permisos, coordenadas Huancayo, capacidad/turnos/ventanas, recepción de versiones y persistencia, incluyendo escenarios de rechazo y límites. |
| Resultados reales | Flujo público y lectura Neon del 20/11; cinco escenarios/23 controles del 23/11; GitHub: 30 E2E y 15 regresiones. Cobertura combinada backend del 18/11: 90,0625 %. |
| Variación obtenida | Run inicial 28/30, luego 30/30 tras corregir el auxiliar WebKit. Se corrigieron lectura accesible, foco y espera de mapa del instrumento. Los 27 sondeos públicos no acreditaron respuesta inferior a 500 ms. |
| Causa raíz | Interacción del robot con nodos transitorios/foco y capturas previas a carga de teselas; los tiempos públicos incluyen red/TLS y no solo procesamiento interno. |
| Respuesta planificada | Mantener aserciones de negocio y regresiones, comprobar el valor antes de enviar, esperar estado/mapa y conservar fallos e intentos. Investigar rendimiento con mediciones comparables antes de atribuir una causa interna. |

**Seguimiento:** Jordy mantiene cada acción con su resultado y evidencia. Esta corrección documental no se cuenta como nueva prueba de la aplicación; una campaña adicional se justifica por un cambio de código o un defecto reproducible.

[Índice de cierre](README.md) · [Fuentes e historial](anexos/METODOLOGIA_Y_FUENTES.md) · [Acciones de cierre](anexos/PENDIENTES_PARA_CIERRE.md).
