[← Volver al README Principal](../../README.md)

# Tableros de Control Híbridos (Hybrid Dashboards)

**Proyecto:** EcoLogística Huancayo. **Responsable:** Jordy Steve Chancasanampa Torres, modalidad individual. **Corte de seguimiento:** 03/12/2026. **Edición documental:** 04/12/2026. **Revisión:** 1.4.0. **Zona horaria:** America/Lima.

**Frecuencia de actualización:** después de una integración verificada, un cambio de backlog o una revisión de entrega. Esta publicación es una instantánea documental, no monitoreo en tiempo real.

## 1. Justificación de Métricas (Principio Less is More)

El responsable del proyecto necesita relacionar requisito, implementación y evidencia, y distinguir operación, planificación y pendientes. ADMIN/REPARTIDOR necesitan estados y versiones coherentes. Cada indicador tiene unidad, fuente, fecha y decisión asociada. No se promedian cobertura, SP, encuestas y éxito de pruebas como si fueran la misma variable.

**Por qué es híbrido:** combina el seguimiento predictivo de presupuesto, hitos y entregables con el seguimiento adaptativo del backlog y las pruebas de los incrementos. El tablero ayuda a decidir dónde actuar; no reemplaza los reportes que justifican cada cifra.

## 2. Tabla Semáforo (RAG Chart) por Componente

Verde: evidencia suficiente para el caso descrito. Ámbar: preparado o con alcance limitado. Rojo: requisito sin evidencia de ejecución. El estado se limita a los casos y fuentes indicados, no a todas las combinaciones posibles.

| Componente / Entregable | Enfoque | Estado | Observación / Umbral |
|---|---|---|---|
| Código fuente, migraciones y arquitectura | Predictivo | Verde al alcance documentado | Flutter y FastAPI separados; configuración privada excluida. No afirma seguridad absoluta. |
| Flujo web publicado | Adaptativo | Verde para los casos ejecutados | Caso completo del 20/11 y consultas/validaciones del 23/11; no todas las combinaciones posibles. |
| Pruebas y regresión | Adaptativo | Verde al corte 20–23/11 | CI/Pruebas aprobados; cinco escenarios finales y 23 controles. No es nueva cobertura de diciembre. |
| Backlog y calendario | Adaptativo | Ámbar | Consulta 03/12: 76/84 SP y 15/17 elementos Finalizada; US-011 y US-012 En curso. Los sprints conservan estados administrativos active/future; no acreditan cierre formal. |
| Presupuesto y EVM | Predictivo | Ámbar | Estimación por paquetes y cálculo reproducible; ejecución económica sin registros. |
| Satisfacción y cierre administrativo | Mixto | Ámbar | Instrumento preparado; CSI del gráfico es un ejemplo sin encuesta aplicada. Aceptación no registrada. |

## 3. Gráficos de Desempeño Predictivo y Ágil

### 3.1 Tendencias de Variación y Valor Ganado (Líneas)

![Tendencia EVM con importes de referencia](evidencias/20261202-estimacion-cierre/01-evm-referencia.png)

**Interpretación:** las tres curvas provienen del ejercicio de planificación de S/5 500. Al corte de referencia, EV S/4 675 queda S/275 bajo PV y S/175 bajo AC. El gráfico no registra pagos o aceptación observados. Para tomar decisiones financieras se requieren fuentes ejecutadas, no solo curvas coherentes.

**Cómo leer los ejes:** el horizontal representa los cortes de referencia y el vertical soles. La distancia entre EV y PV permite ver la variación de cronograma del ejercicio; entre EV y AC, la variación de costo. Las curvas no muestran ubicación de vehículos ni tráfico.

### 3.2 Flujo Acumulado / Áreas Apiladas

![Flujo de elementos reconstruido desde Jira](evidencias/graficos/03-flujo-acumulado-real.png)

**Interpretación:** refleja transiciones de los 17 elementos exportados hasta el 20/11: 13 Done y cuatro En curso. Cuenta elementos, no dinero ni horas. El salto de registro puede ser actualización administrativa tardía; no implica trabajo realizado en un día. No se extiende la serie a diciembre sin nuevos eventos fuente.

**Lectura del flujo:** cada franja representa un estado del trabajo. Si la franja En curso aumenta y Done no crece, hay acumulación que conviene revisar. Esta interpretación es una señal de seguimiento; el gráfico, por sí solo, no demuestra la causa de un bloqueo.

**Comparación actual:** la consulta del 03/12 registra 15 Finalizada y dos En curso. La imagen anterior conserva 13/4 porque corresponde al corte histórico, no es un panel en vivo. Las resoluciones de EN-004 y EN-005 datan del 20/11; la actualización documental no acredita dos funciones recién desarrolladas.

### 3.3 Relación Costo-Cronograma (SPI vs. CPI con tamaño CSI)

![Ejemplo de integración de SPI, CPI y tamaño CSI](evidencias/20261202-estimacion-cierre/02-burbuja-ejemplo.png)

**Interpretación:** el punto usa SPI y CPI del ejercicio monetario. El área representa el CSI de ejemplo 81,25, calculado a partir del vector ilustrativo 4,5,4,4. **No se aplicó una encuesta para obtenerlo.** No es una opinión de Jordy ni de cinco usuarios. Muestra el formato de integración de tres indicadores; no existe una relación temporal observada entre las cifras. La satisfacción real permanece sin medición.

### 3.4 Medidores de Estado (Gauges) / Gráficos de Barras

![Controles ejecutados por escenario técnico](evidencias/20261123-cinco-escenarios/radiador-cinco-escenarios.png)

**Interpretación:** A01/A02/A03/R01/R02 contienen 3/4/4/5/7 controles finales aprobados. Sus diferencias expresan distinto alcance de prueba, no mejor rendimiento de un usuario. Hubo 14 contextos con diagnósticos y repeticiones preservados. No se registran como personas ni se convierten a SUS/CSI.

**Decisión asociada:** mantener las regresiones de los casos verdes y revisar los elementos ámbar con su soporte. No pasar un componente a verde solo porque se completó su texto; se requiere la evidencia que falta.

**Fuentes:** datos de Jira (archivo auxiliar retirado de Git; registro conservado fuera del repositorio), [campaña pública](anexos/CINCO_ESCENARIOS_AUTOMATIZADOS_20261123.md), ejercicio financiero (archivo auxiliar retirado de Git; registro conservado fuera del repositorio), [instrumento humano](anexos/PROTOCOLO_EVALUACION_HUMANA.md).


[Índice de cierre](README.md) · [Fuentes, alcance de las cifras e historial](anexos/METODOLOGIA_Y_FUENTES.md).
