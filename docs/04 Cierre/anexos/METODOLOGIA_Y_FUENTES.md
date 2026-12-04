# Metodología y procedencia de la revisión de cierre

**Revisión:** 1.4.0, 04/12/2026. Los reportes consolidan requisitos del proyecto, criterios, código, pruebas, fuentes de Jira y estimaciones. Los documentos originales de requisitos se mantienen como referencia de estructura y alcance, separados de los resultados ejecutados. Los informes no usan horarios de evaluación como hitos, riesgos o acciones del proyecto.

## Tres clases de información

1. **Ejecutado y registrado:** pruebas, respuestas HTTP, estados en Neon, capturas y transiciones exportadas de Jira. Siempre se indica fecha/entorno. No se declara una campaña de diciembre porque se haya redactado un reporte en diciembre.
2. **Estimado para planificación:** 268 horas, tarifa S/20/h, provisión S/140, base S/5 500 y reserva S/550. Son supuestos para el alcance individual, no facturas, partes de horas o una baseline retroactivamente aprobada.
3. **Ejemplos de cálculo:** PV/EV/AC de referencia y el vector ilustrativo CSI 4,5,4,4. Enseñan el método. AC no representa desembolsos; EV no certifica aceptación monetaria; CSI no procede de una encuesta aplicada. Los registros reales continúan separados.

## Historia y versionamiento

Se conservan nombres oficiales V_1_0_0 de los siete contenedores para no romper la ruta exigida. La revisión interna vigente se documenta en el [historial](HISTORIAL_REVISIONES.md), con respaldo externo de lo sustituido y sin borrar fuentes históricas. La estimación individual no cambia el Acta profesional anterior ni autoriza un rebaseline. No se modifican datos, Jira, app o despliegue al revisar estos textos.

## Jira y radiadores

Exportación del 20/11: 17 elementos EHAPP-8 a EHAPP-24, seis sprints; se excluyen épicas y EHAPP-25 administrativo. Se reprodujeron transiciones y cambios de estimación, incluidas reaperturas. Resultado: 13 Done, cuatro En curso y 68/84 SP. Son hechos de registro del corte, no productividad diaria o aceptación final. Los diagramas reconstruidos se distinguen de las dos capturas nativas. La consulta independiente del 03/12 registra 15 Finalizada, dos En curso y 76/84 SP; no se usa para completar una serie diaria sin los eventos de transición.

## Calidad y operación

CI/Pruebas del 20/11: 30 E2E y 15 regresiones. Backend local del 18/11: 145 pruebas y 90,0625 % de cobertura combinada. Flutter del 17/11: 103 aprobadas. Flujo público 20/11: versión 2 recibida, entrega finalizada y lectura Neon. Campaña 23/11: cinco escenarios/23 controles, con 14 contextos que incluyen intentos diagnósticos. Ninguna de esas cifras es el número de sujetos de una encuesta.

Sonar del 04/11 y los sondeos de rendimiento conservan su fecha/alcance; no se anuncian como medición actual de todo el proyecto. No se reutilizan tokens expuestos. Las capturas QA usan datos identificados; las claves y documentos privados no se publican.

## Reproducción

[Calculador y entradas](GUIA_REGISTRO_EVM.md); [campaña de cinco escenarios](CINCO_ESCENARIOS_AUTOMATIZADOS_20261123.md). El modo `estimado` del calculador conserva las fórmulas y rotula la naturaleza de las entradas. El modo real requiere fuentes privadas y no transforma ausencias en ceros. Los gráficos derivados se generan desde sus fuentes y se revisan renderizados. El Burndown presenta solo registros hasta el 20/11, sin una diagonal proyectada a una fecha externa al proyecto. Las capturas nativas se conservan sin alterar. Los programas originales de cortes anteriores se conservan para su reproducción, no se ejecutan para sobrescribir la revisión vigente.

Antes de integrar se comparan hashes, se comprueban enlaces y se escanean los archivos seleccionados. El respaldo queda fuera de PFA. No se hace commit/push en esta intervención.

[Cierre](../README.md) · [README principal](../../../README.md).
