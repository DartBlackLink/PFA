[← Volver al README Principal](../../README.md)

# Reporte de Análisis de Valor Ganado - EVM (Earned Value Analysis Report)

**Proyecto:** EcoLogística Huancayo. **Responsable:** Jordy Steve Chancasanampa Torres, modalidad individual. **Corte de seguimiento:** 03/12/2026. **Edición documental:** 04/12/2026. **Revisión:** 1.4.0. **Zona horaria:** America/Lima.

**BAC de referencia:** S/5 500,00. **Estado general:** análisis con presupuesto estimado; no existe ejecución financiera acreditada.

El modelo usa la estimación por paquetes del [anexo de costos](anexos/ESTIMACION_COSTOS_V_1_0_0.md). PV, EV y AC de la tabla permiten explicar el método con importes razonables para el alcance individual. **Los valores de AC no son gastos ejecutados y los EV no acreditan trabajo monetariamente aceptado.** El registro financiero real sigue separado. Los cortes comparativos se elaboraron el 02/12 y no son partes contables históricos.

**Conceptos en términos simples:** BAC es la base presupuestada del alcance; PV, cuánto valor se esperaba completar hasta el corte; EV, el valor presupuestado del trabajo terminado y aceptado; AC, lo que costó ejecutarlo. Aquí se usan importes de referencia para enseñar el método: no se convierte el avance de Jira ni la cobertura de pruebas en dinero.

## 1. Métricas de Desempeño EVM

El periodo actual compara el corte de referencia del 02/12 con el del 23/11. La fecha anterior identifica una columna del ejercicio; no acredita un avance monetario registrado ese día.

| Métrica / Indicador | Periodo actual (ejemplo) | Acumulado actual (referencia 02/12) | Acumulado anterior (referencia 23/11) |
|---|---:|---:|---:|
| PV: valor planificado de referencia | S/ 550,00 | S/ 4 950,00 | S/ 4 400,00 |
| EV: valor ganado del ejemplo | S/ 550,00 | S/ 4 675,00 | S/ 4 125,00 |
| AC: importe de cálculo, no desembolso | S/ 560,00 | S/ 4 850,00 | S/ 4 290,00 |
| SV = EV − PV | S/ 0,00 | S/ -275,00 | S/ -275,00 |
| CV = EV − AC | S/ -10,00 | S/ -175,00 | S/ -165,00 |
| SPI = EV / PV | 1,0000 | 0,9444 | 0,9375 |
| CPI = EV / AC | 0,9821 | 0,9639 | 0,9615 |

Periodo: PV=4 950−4 400=S/550; EV=4 675−4 125=S/550; AC=4 850−4 290=S/560. Los índices del periodo se recalculan con esas diferencias; no se restan índices acumulados. El SV del periodo es cero y el CV es −S/10 dentro del ejercicio.

**Lectura de los índices:** un SPI de 1 significa ajuste al plan de valor; menor que 1, menos valor completado del previsto. Un CPI de 1 significa igual valor ganado que costo; menor que 1, menor eficiencia de costo en el modelo. SV y CV se expresan en soles; SPI y CPI son razones sin unidad. No se interpretan como duración ni como porcentaje de calidad.

**Qué cero es correcto:** el SV del periodo vale S/0 porque EV y PV del periodo son ambos S/550; significa ausencia de diferencia en ese tramo. No es costo cero: el AC del periodo del ejercicio es S/560. Se conserva la aritmética en lugar de inventar un gasto para eliminar un cero válido.

## 2. Porcentajes de Avance Acumulado (Respecto al BAC)

- **Planificado (PV/BAC):** 4 950/5 500 = **90,00 %** del modelo.
- **Ganado (EV/BAC):** 4 675/5 500 = **85,00 %** del modelo.
- **Gastado (AC/BAC):** 4 850/5 500 = **88,18 %** del modelo; el rótulo proviene de la plantilla, no indica desembolso acreditado.

No se confunden con cobertura, porcentaje de SP Done ni satisfacción. En un reporte financiero ejecutado, PV debe proceder de una baseline aprobada; EV de trabajo aceptado y valorado; AC de costos realmente incurridos.

**Relación con Jira:** 76/84 SP Finalizada al 03/12 equivale a 90,48 % del esfuerzo relativo registrado, pero no sustituye el EV/BAC 85 % del ejercicio monetario. Son bases distintas; no se recalcula EV multiplicando SP por soles ni se atribuye AC real a partir del estado de una historia.

## 3. Análisis de Desviaciones

**Cronograma del ejemplo:** SV=−S/275 y SPI=0,9444. El valor ganado está por debajo del plan de referencia. No significa 275 días ni determina la ruta crítica. La hipótesis de interpretación es que resta trabajo presupuestado por aceptar; no se declara que ese evento financiero haya ocurrido.

**Costo del ejemplo:** CV=−S/175 y CPI=0,9639. Bajo estos valores, el recurso de cálculo supera al valor ganado. No se atribuye a retrabajo facturado o a un consumo de reserva sin soporte.

**Causa raíz verificable en el proyecto:** falta de registro económico y de aceptación monetaria. La acción es capturar fuentes y sustituir las entradas; no ajustar retrospectivamente los índices para que se acerquen a uno.

## 4. Estimaciones a la Conclusión (EAC)

Se conserva precisión Decimal y se redondea solo al mostrar importes. Se aplican tres fórmulas de proyección de costo, que responden a hipótesis distintas.

| Fórmula | Sustitución del ejercicio | EAC de referencia | Interpretación |
|---|---|---:|---|
| 1. EAC = BAC/CPI | 5 500 / (4 675/4 850) | **S/5 705,88** | Persiste la eficiencia de costos. |
| 2. EAC = BAC/(CPI×SPI) | 5 500 / [(4 675/4 850)×(4 675/4 950)] | **S/6 041,52** | Eficiencia conjunta aplicada al presupuesto total del modelo. |
| 3. EAC = AC + (BAC−EV)/(CPI×SPI) | 4 850 + 825 / [(4 675/4 850)×(4 675/4 950)] | **S/5 756,23** | Conserva el importe acumulado y proyecta la parte restante. |

**Diferencia entre las tres proyecciones:** la primera considera solo eficiencia de costo; la segunda combina costo y cronograma sobre el total; la tercera mantiene el acumulado AC y proyecta únicamente el saldo BAC−EV. Son escenarios alternativos, no tres importes que deban sumarse.

**EAC seleccionado para explicar el caso:** fórmula 3, S/5 756,23. Es útil porque evita recalcular lo ya acumulado y aplica la hipótesis de desempeño al saldo. Su diferencia frente al BAC no autoriza gastar reserva ni constituye un pronóstico contable verificado.

**Verificación del cálculo:** las entradas del corte se muestran en la tabla y las sustituciones EAC en esta sección. Los archivos auxiliares CSV/JSON fueron retirados de Git por decisión del responsable; no se anuncian como descargables. Se conserva la [guía del calculador](anexos/GUIA_REGISTRO_EVM.md). Para costos ejecutados se requieren [registros con soporte](anexos/DATOS_EVM_REALES.csv); un dato ausente no se sustituye por cero.


[Índice de cierre](README.md) · [Fuentes, alcance de las cifras e historial](anexos/METODOLOGIA_Y_FUENTES.md).
