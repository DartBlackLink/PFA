# Cinco escenarios automatizados de la web pública

**Fecha:** 23/11/2026. **Participantes humanos:** 0. **Casos distintos:** 5. **Controles finales aprobados:** 23. Chromium real, contextos independientes, tres recorridos ADMIN y dos REPARTIDOR. Son pruebas ejecutadas, no cinco personas simuladas que contestaron encuestas.

| Caso | Rol | Viewport | Objetivo | Resultado final |
|---|---|---|---|---|
| A01 | admin | 1440×1000 | Flota: consulta, filtro y rechazo de capacidad negativa sin guardar | APROBADO, 3 controles |
| A02 | admin | 390×844 | Pedido vacío y preferencias inválidas; solo validación sin guardar | APROBADO, 4 controles |
| A03 | admin | 768×1024 | Rutas: consulta de ruta QA finalizada, mapa e historial v2 | APROBADO, 4 controles |
| R01 | repartidor | 1280×900 | Filtros activas/historial y consulta del acuse v2 | APROBADO, 5 controles |
| R02 | repartidor | 360×800 | Tema oscuro, perfil, mapa y persistencia de sesión tras recarga | APROBADO, 7 controles |

![Radiador técnico, no satisfacción](../evidencias/20261123-cinco-escenarios/radiador-cinco-escenarios.png)

## Procedimiento y conservación de datos

Se usaron las dos cuentas existentes mediante archivos privados locales, nunca valores en código o logs. El navegador bloqueó cualquier escritura operativa, salvo el login normal. No se crearon cuentas, pedidos, rutas, entregas o encuestas; no se cambiaron capacidades, preferencias o credenciales. Los negativos se comprobaron antes de guardar y se cancelaron. El caso QA finalizado del 20/11 sirvió para lectura de mapa, estado, acuse e historial. Este ensayo no repite generación/asignación/reoptimización del 20/11 ni acredita todas las entradas posibles.

## Fallos del instrumento y correcciones

1. Primer intento: cinco escenarios no concluyeron. El selector buscaba texto HTML donde Flutter publica texto accesible mediante `aria-label`. Las capturas privadas confirmaron valores visibles; no se atribuyó una caída a la aplicación.
2. Segundo intento: cuatro escenarios pasaron; en A01 el editor recibió `22-1` cuando se pretendía sustituir 225 por −1. El control del instrumento detectó el valor distinto antes de enviarlo. No se guardó.
3. Se usó la sincronización de foco ya existente en las pruebas del proyecto y se verificó el texto antes de pulsar Guardar. Se repitió solo A01: capacidad −1 rechazada y formulario cancelado. No se cambió la regla ni se aceptó cualquier valor para obtener un verde.
4. La revisión visual detectó una captura tomada antes de cargar el mapa base. Se repitieron solo los tres escenarios cartográficos, añadiendo respuestas de teselas OSM 200 y espera de renderización. No se da por probado el mapa base solo por dibujar una línea.

Se ejecutaron **14 contextos contando diagnóstico y repetición**, no catorce personas. El resumen muestra la última ejecución válida por cada uno de los cinco escenarios y conserva los cuatro informes: intento 1 (archivo auxiliar retirado de Git; registro conservado fuera del repositorio), intento 2 (archivo auxiliar retirado de Git; registro conservado fuera del repositorio), corrección A01 (archivo auxiliar retirado de Git; registro conservado fuera del repositorio) y mapas (archivo auxiliar retirado de Git; registro conservado fuera del repositorio). No se ocultan los fallos.

## Resultados y límites

Resumen completo (archivo auxiliar retirado de Git; registro conservado fuera del repositorio) · CSV (archivo auxiliar retirado de Git; registro conservado fuera del repositorio). Sin errores JavaScript ni HTTP API inesperados en los contextos registrados. Los tiempos conservados son del robot e incluyen red y arranque; no son tiempos humanos, satisfacción ni garantía de <500 ms. **SUS: sin respuestas; CSI: no medido.**

## Cómo repetir

En PFA: instalar las dependencias de prueba declaradas con `npm ci` y Chromium con `npx playwright install chromium`. Ejecutar `node tools/qa/cinco-sesiones-publicas.mjs`. No se necesita un token público. El directorio privado se puede indicar con `ECOLOGISTICA_CREDENTIAL_DIR`; la salida queda por defecto en `reports/semana16-publica`, excluida de Git. Los archivos de acceso deben ser los ya existentes, nunca crearse con claves fijas.

Precondiciones: conservar el vehículo QA-S16-001 a 225 kg, cliente QA con preferencias 16:00–18:00 y ruta QA 16536b5a v2 finalizada y recibida. Si la base cambia legítimamente, actualizar primero el caso y sus expectativas; no borrar datos ni relajar la prueba para hacerla pasar. El script portable publicado cambia únicamente resolución de dependencia/rutas de entrada y salida respecto al ejecutado localmente; mantiene los mismos escenarios y aserciones. Se verifica su sintaxis antes de la integración.

## Capturas originales

![ADMIN escritorio: filtro de flota](../evidencias/20261123-cinco-escenarios/A01.png)

![ADMIN móvil: preferencias del cliente QA](../evidencias/20261123-cinco-escenarios/A02.png)

![ADMIN tableta: ruta finalizada](../evidencias/20261123-cinco-escenarios/A03.png)

![REPARTIDOR escritorio: versión recibida](../evidencias/20261123-cinco-escenarios/R01.png)

![REPARTIDOR móvil: tema oscuro y ruta](../evidencias/20261123-cinco-escenarios/R02.png)

[Cierre](../README.md) · [Evaluación humana](PROTOCOLO_EVALUACION_HUMANA.md) · [README principal](../../../README.md).
