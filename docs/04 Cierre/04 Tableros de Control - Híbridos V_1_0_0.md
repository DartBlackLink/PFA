[← Volver al README Principal](../../README.md)

# Tableros de Control Híbridos (Hybrid Dashboards)

**Proyecto:** EcoLogística Huancayo. **Responsable:** Jordy Steve Chancasanampa Torres, modalidad individual. **Fecha de corte documental:** 02/12/2026. **Revisión:** 1.1.0. **Zona horaria:** America/Lima.

**Frecuencia de actualización:** después de una integración verificada, un cambio de backlog o una revisión de entrega. Esta publicación es una instantánea documental, no monitoreo en tiempo real.

## 1. Justificación de Métricas (Principio Less is More)

El docente necesita rastrear requisito, implementación y evidencia; el responsable necesita distinguir operación, planificación y pendientes; ADMIN/REPARTIDOR necesitan estados y versiones coherentes. Cada indicador tiene unidad, fuente, fecha y decisión asociada. No se promedian cobertura, SP, encuestas y éxito de pruebas como si fueran la misma variable.

## 2. Tabla Semáforo (RAG Chart) por Componente

Verde: evidencia suficiente para el caso descrito. Ámbar: preparado o con alcance limitado. Rojo: requisito sin evidencia de ejecución. El color no es una calificación docente.

| Componente / Entregable | Enfoque | Estado | Observación / Umbral |
|---|---|---|---|
| Código fuente, migraciones y arquitectura | Predictivo | Verde al alcance documentado | Flutter y FastAPI separados; configuración privada excluida. No afirma seguridad absoluta. |
| Flujo web publicado | Adaptativo | Verde para los casos ejecutados | Caso completo del 20/11 y consultas/validaciones del 23/11; no todas las combinaciones posibles. |
| Pruebas y regresión | Adaptativo | Verde al corte 20–23/11 | CI/Pruebas aprobados; cinco escenarios finales y 23 controles. No es nueva cobertura de diciembre. |
| Backlog y calendario | Adaptativo | Ámbar | 68/84 SP Done en exportación del 20/11; estados de sprint no equivalen a cierre formal. |
| Presupuesto y EVM | Predictivo | Ámbar | Estimación por paquetes y cálculo reproducible; ejecución económica sin registros. |
| Satisfacción y cierre administrativo | Mixto | Ámbar | Instrumento preparado; CSI del gráfico es un ejemplo sin encuesta aplicada. Aceptación no registrada. |

## 3. Gráficos de Desempeño Predictivo y Ágil

### 3.1 Tendencias de Variación y Valor Ganado (Líneas)

![Tendencia EVM con importes de referencia](evidencias/20261202-estimacion-cierre/01-evm-referencia.png)

**Interpretación:** las tres curvas provienen del ejercicio de planificación de S/5 500. Al corte de referencia, EV S/4 675 queda S/275 bajo PV y S/175 bajo AC. El gráfico no registra pagos o aceptación observados. Para tomar decisiones financieras se requieren fuentes ejecutadas, no solo curvas coherentes.

### 3.2 Flujo Acumulado / Áreas Apiladas

![Flujo de elementos reconstruido desde Jira](evidencias/graficos/03-flujo-acumulado-real.png)

**Interpretación:** refleja transiciones de los 17 elementos exportados hasta el 20/11: 13 Done y cuatro En curso. Cuenta elementos, no dinero ni horas. El salto de registro puede ser actualización administrativa tardía; no implica trabajo realizado en un día. No se extiende la serie a diciembre sin nuevos eventos fuente.

### 3.3 Relación Costo-Cronograma (SPI vs. CPI con tamaño CSI)

![Ejemplo de integración de SPI, CPI y tamaño CSI](evidencias/20261202-estimacion-cierre/02-burbuja-ejemplo.png)

**Interpretación:** el punto usa SPI y CPI del ejercicio monetario. El área representa el CSI de ejemplo 81,25, calculado a partir del vector ilustrativo 4,5,4,4. **No se aplicó una encuesta para obtenerlo.** No es una opinión de Jordy ni de cinco usuarios. Muestra el formato de integración de tres indicadores; no existe una relación temporal observada entre las cifras. La satisfacción real permanece sin medición.

### 3.4 Medidores de Estado (Gauges) / Gráficos de Barras

![Controles ejecutados por escenario técnico](evidencias/20261123-cinco-escenarios/radiador-cinco-escenarios.png)

**Interpretación:** A01/A02/A03/R01/R02 contienen 3/4/4/5/7 controles finales aprobados. Sus diferencias expresan distinto alcance de prueba, no mejor rendimiento de un usuario. Hubo 14 contextos con diagnósticos y repeticiones preservados. No se registran como personas ni se convierten a SUS/CSI.

**Fuentes:** [datos de Jira](evidencias/resumen-jira.json), [campaña pública](anexos/CINCO_ESCENARIOS_AUTOMATIZADOS_20261123.md), [ejercicio financiero](evidencias/20261202-estimacion-cierre/evm-resultados-referencia.json), [instrumento humano](anexos/PROTOCOLO_EVALUACION_HUMANA.md).


[Índice de cierre](README.md) · [Fuentes, alcance de las cifras e historial](anexos/METODOLOGIA_Y_FUENTES.md) · [Control de rúbrica](anexos/CONTROL_RUBRICA_SEMANA16.md).
