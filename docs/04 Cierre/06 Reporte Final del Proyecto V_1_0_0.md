[← Volver al README Principal](../../README.md)

# Reporte Final del Proyecto (Final Project Report)

**Proyecto:** EcoLogística Huancayo. **Responsable:** Jordy Steve Chancasanampa Torres, modalidad individual. **Fecha de corte documental:** 03/12/2026. **Revisión:** 1.3.0. **Zona horaria:** America/Lima.

**Fecha de cierre:** revisión técnica-documental al 03/12/2026. La aceptación administrativa final no está formalizada. El reporte reúne resultados disponibles y decisiones de preparación, sin reemplazar la recepción real de la entrega.

## 1. Descripción General del Proyecto

EcoLogística adapta el caso académico DistriRápido a Huancayo, Junín, Perú. El ámbito acordado incluye Huancayo, El Tambo, Chilca y alrededores urbanos de Pilcomayo, San Agustín de Cajas, Huancán, Huayucachi y Sapallanga. America/Lima se conserva como zona horaria de Perú. Los antecedentes del caso original se mantienen en sus versiones históricas.

El problema es organizar pedidos, recursos y recorridos respetando capacidad, horarios y operación del repartidor. La solución integra Flutter Web, FastAPI, PostgreSQL, cálculo genético y cartografía. ADMIN prepara y confirma; REPARTIDOR consulta rutas propias, opera entregas e informa incidencias. La revisión/aprobación y el acuse evitan dar por recibida una ruta solo porque se envió. El sistema está publicado manualmente en Wasmer/Neon.

Los clientes Android y sus evidencias previas se conservan, pero esta revisión se concentra en la web y la documentación. No hubo compilación Android ni validación nueva de un teléfono físico en diciembre.

**Integración del producto:** Flutter presenta formularios y mapas; FastAPI comprueba permisos, datos y restricciones; PostgreSQL conserva pedidos, asignaciones e historial. Wasmer aloja la web/API y Neon la base publicada. Ver una pantalla demuestra interfaz; consultar el estado guardado permite contrastar persistencia.

## 2. Resumen de Desempeño

### 2.1 Alcance (Predictivo y Adaptativo)

**Objetivos y criterios de éxito:** administrar recursos/clientes/pedidos; planificar recorridos factibles; visualizar Huancayo; registrar entregas e incidencias; revisar la planificación y mantener su historial. El criterio es persistencia y autorización por acción, no solo apertura de pantallas.

**Predictivo:** arquitectura, esquema/migraciones, restricciones, criterios de calidad y documentos. **Adaptativo:** backlog de 12 US y cinco EN, distribuido en seis sprints registrados. El Acta histórica proponía siete; la diferencia se explica mediante adenda y no se trata como una aprobación retrospectiva de rebaseline.

**Evidencia de cumplimiento:** exportación del 20/11 con 13/17 Done y 68/84 SP; ensayos públicos del 19/20 y cinco escenarios del 23/11. **Variaciones e impacto:** cuatro elementos del corte histórico Jira estaban En curso, hay funciones con pruebas que no equivalen a aceptación de cada criterio, y el cierre de gestión requiere fuentes adicionales. No se afirma aceptación integral por un porcentaje del tablero.

**Consulta Jira del 03/12:** 15/17 elementos Finalizada y 76/84 SP; dos elementos mantienen En curso: EHAPP-23/US-011 y EHAPP-24/US-012. La tabla por sprint del [reporte 05](05%20Radiadores%20de%20Informaci%C3%B3n%20V_1_0_0.md) permite seguir las claves y distinguir el dato actual de las capturas históricas. No se cambió Jira ni se repitió la campaña funcional.

### 2.2 Calidad

**Requisitos:** campos validados, permisos en servidor, recursos/ventanas factibles, coordenadas del ámbito, confirmación explícita y conservación de entregas ante cambios. La matriz de aceptación separa GOLD, felices, infelices y borde.

| Evidencia | Fecha / entorno | Resultado y límite |
|---|---|---|
| Backend local | 18/11 | 145 pruebas y cobertura combinada 90,0625 %; no cobertura de toda la web publicada. |
| Flutter | 17/11 | 103 pruebas aprobadas en ese corte. |
| CI/Pruebas GitHub | 20/11 | Runs success; 30 E2E en tres motores y 15 regresiones. No constituye nuevo análisis Sonar. |
| Operación pública | 20/11 | Pedido QA, plan, asignación, inicio, incidencia, revisión v2, acuse y entrega; lectura Neon confirmó estado final y datos anteriores intactos. |
| Cinco escenarios públicos | 23/11 | 23 controles finales; 14 contextos con diagnóstico; sin escrituras operativas. Mapas y teselas revisados en las capturas finales. |
| Revisión documental | 02/12 | Presupuesto estimado, nuevas tablas EVM y gráficos coherentes; no nueva ejecución funcional de la aplicación. |

**Requisitos eximidos o variaciones:** no existe dispensa docente documentada. Encuestas y costo real no se acreditan mediante tests. CD Wasmer y el umbral público de respuesta siguen como compromisos del expediente anterior; no se añaden como nuevos criterios de Semana 16. En los 27 sondeos del 20/11 los tiempos de ida/vuelta superaron 500 ms, incluyendo red/TLS. No se sustituyen por métricas locales ni se presentan como tiempo interno del servidor.

**Lectura de la calidad:** las pruebas backend examinan reglas y contratos; las Flutter, componentes y comportamiento del cliente; las E2E recorren acciones desde el navegador. La cobertura indica qué código instrumentado fue ejercitado: 90,0625 % corresponde al backend del corte indicado, no al porcentaje de toda la aplicación terminada.

### 2.3 Cronograma

| Hito / Entrega | Enfoque | Fecha planificada / referencia | Fecha real acreditada | Variación / Impacto |
|---|---|---|---|---|
| Sprint 1 | Adaptativo | 28/09 en Jira | Sprint aún active en corte 20/11 | Issues Done no acreditan ceremonia cerrada. |
| Sprint 2 | Adaptativo | 07/10 en Jira | Sprint future en corte 20/11 | Estado administrativo por reconciliar; no duración real deducida. |
| Sprint 3 | Adaptativo | 21/10 en Jira | Sprint future en corte 20/11 | No se declara cierre formal a partir de una prueba. |
| Sprints 4–6 | Adaptativo | Sin fechas registradas | Existen como future en corte 20/11 | No se calcula velocidad de iteraciones no cerradas. |
| Publicación manual | Adaptativo | Sin baseline temporal aprobada aportada | 19/11 | Web/API/Neon comprobados; no despliegue automático. |
| Flujo público completo | Adaptativo | Campaña técnica QA | 20/11 | Ruta FINALIZADA v2 recibida; no entrega comercial. |
| Revisión multi-resolución | Adaptativo | Cinco escenarios de verificación | 23/11 | Casos de consulta/validación; no encuesta de cinco personas. |
| Actualización documental | Predictivo | Preparación de evaluación final | 02/12 | No cambia estados de Jira ni datos operativos. |
| Sustentación | Predictivo | 04/12, 14:00–14:20 según cronograma recibido | No realizada al corte | Confirmar turno si el docente comunica cambios. |

La preparación del video y la exposición se atenderá después de esta intervención documental. Esa decisión no modifica los entregables de la consigna.

### 2.4 Costo

**Presupuesto aprobado y tolerancia:** no se aportó aprobación económica. La propuesta individual preparada al cierre estima base/BAC S/5 500 y reserva de gestión S/550 fuera del BAC: envolvente S/6 050. Se desglosa por 268 h, tarifa referencial y provisión directa. No equivale a pagos.

**Costo final real:** no registrado. **Estimación a la conclusión para explicar EVM:** S/5 756,23 según fórmula 3 del ejercicio; no costo final facturado. **Ciclo de vida a tres años:** S/9 000, sin reserva consumida, descuento ni inflación. [Supuestos y sensibilidad](anexos/ESTIMACION_COSTOS_V_1_0_0.md).

**Costo visible y trazable:** los ocho paquetes suman S/5 360 de esfuerzo estimado: análisis S/480, backend S/960, ADMIN S/880, REPARTIDOR S/640, optimización/mapas/incidencias S/880, QA S/720, documentación S/480 y publicación S/320. Más S/140 de provisión = S/5 500. La relación con claves Jira se explica en el anexo de costos; son paquetes transversales, no importes a sumar por historia ni horas registradas en Jira.

## 3. Resumen de Riesgos, Incidentes e Impedimentos

| ID / Descripción | Tipo | Impacto real documentado | Respuesta aplicada |
|---|---|---|---|
| INC-01: consultas viales redundantes / coordenada única | Incidente técnico | Campaña fría fallida y petición vial 400. | Deduplicación, expansión de índices y contrato de punto único; regresiones conservadas. |
| INC-02: horarios/ETA en asignación | Incidente técnico | Riesgo de propuesta incoherente y métricas incompletas. | Evaluación común, persistencia de ETA y rechazo sin sustituir una ruta válida. |
| INC-03: entorno Wasmer | Impedimento de despliegue resuelto | Dependencias incompatibles y arranque 500. | Requisitos WASIX separados, comando válido y variables privadas persistidas. |
| INC-04: sincronización del instrumento | Incidente de prueba | Timeouts / lectura de texto o foco incorrectos. | Lectura accesible, confirmación del valor, espera de OSM; informes previos conservados. |
| RSK-01: mapas/hosting | Riesgo operativo vigente | Dependencia externa y latencia, sin SLA acreditado. | Controles de error, límites y distinción entre tiempo estimado y tráfico en vivo. |
| RSK-02: fuentes de gestión incompletas | Riesgo de cierre | No se acredita ejecución financiera ni satisfacción. | Estimación explícita, registro separado e instrumento preparado; revisión con evidencia antes de aceptar. |

## 4. Evaluación del Éxito y Cierre

**Satisfacción de interesados:** el cuestionario no tiene respuestas reales registradas. El valor 81,25 usado en una burbuja es un ejemplo numérico, no un resultado de encuesta. **Satisfacción y reconocimiento del equipo:** modalidad individual; ánimo actual de Jordy 5/5, comunicado el 20/11. Es otra pregunta y no mide satisfacción de usuarios ni un clima histórico.

**Transición operativa:** Jordy conserva el desarrollo en D:/UC/App/ecologistica y la copia de publicación en PFA. Código, migraciones, instrucciones y evidencias están separados; los accesos se entregan privadamente. Preparar un caso nuevo para demostrar operaciones; mantener intactas las rutas finalizadas y sus fechas.

**Criterio de transición:** la entrega debe permitir localizar código, migraciones, instrucciones, evidencia y accesos privados. La demostración debe distinguir propuesta calculada, asignación confirmada, nueva versión aprobada y acuse del repartidor; ninguna de esas acciones sustituye a las otras.

**Cierre administrativo:** registrar receptor, versión, observaciones, decisiones y soporte cuando la revisión ocurra. No se documenta una firma o reunión inexistente. La entrega puede someterse a revisión documental; su título de reporte final no significa aceptación ya concedida.

![Ruta pública QA finalizada y versión recibida](evidencias/20261120-verificacion-publica/08-ruta-finalizada-version2.jpg)

Persistencia Neon (archivo auxiliar retirado de Git; registro conservado fuera del repositorio) · [Matriz de aceptación](../03%20Implementaci%C3%B3n/MATRIZ_FINAL_BACKLOG_WEB.md) · [Restricciones y competencias de la consigna general](anexos/MATRIZ_RESTRICCIONES_Y_COMPETENCIAS.md).


[Índice de cierre](README.md) · [Fuentes, alcance de las cifras e historial](anexos/METODOLOGIA_Y_FUENTES.md).
