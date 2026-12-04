# Verificación de Semana 16 y web pública — 20/11/2026

**Responsable:** Jordy, proyecto individual. **Entorno:** Wasmer Web/FastAPI y Neon PostgreSQL; zona America/Lima. **Método:** navegador real CUA, comprobaciones HTTPS controladas y consultas PostgreSQL de solo lectura. No se cambiaron fuentes, cuentas, Docker, configuración de hosting, Jira ni GitHub. Los registros QA son sintéticos y quedan identificados; no se borró información.

## Resultado por pantalla y operación

| Pantalla / aspecto | Operación realizada | Resultado / evidencia |
|---|---|---|
| Login ADMIN | Acceso del usuario y consultas autorizadas | APROBADO en este ensayo. API `/auth/me` confirma ADMIN. |
| Nuevo pedido | Guardar vacío | APROBADO: bloquea cliente, producto, peso y destino incompletos. |
| Ubicación | Buscar Huamanmarca y seleccionar resultado | APROBADO: -12.0708548, -75.2083245, Huancayo. |
| Pedido QA | Guardar cliente, carga, ubicación confirmada y ventana | APROBADO: pedido registrado y conservado; no se usó el pedido de otro cliente. |
| Planificar | Seleccionar solo QA y un equipo; usar inicio de ventana | APROBADO: cálculo genético factible, vista previa, mapa y confirmación persistente. |
| Restricción temporal | Observar pedido anterior de ventana vencida | APROBADO al alcance observado: advertencia visible; no se seleccionó ni modificó ese pedido. |
| Mapa | Revisar propuesta y geometría almacenada | APROBADO: calles de Huancayo y geometría dentro del ámbito comprobado. Imagen 01. |
| Login REPARTIDOR | Acceso con cuenta existente, perfil y rutas propias | APROBADO. Sin creación de accesos ni cambio de claves. |
| Permisos | REPARTIDOR consulta módulos ADMIN | APROBADO: 403 esperado; anónimo recibe 401. No se creó un segundo repartidor para probar acceso cruzado entre dos identidades. |
| Recepción e inicio | Confirmar v1 e iniciar por botones | APROBADO: fecha real de inicio almacenada. |
| Incidencia | Reportar congestión sintética con posición pública manual | APROBADO: aviso recibido por ADMIN. No GPS personal ni tráfico en vivo. Imagen 04. |
| Reoptimización | Calcular, revisar y aprobar alternativa | APROBADO funcionalmente: versión 2 calculada y aprobada. Mismo tiempo/distancia; no se afirma mejora. Imagen 05. |
| Recepción nueva versión | REPARTIDOR actualiza y confirma v2 | APROBADO: `version_recibida=2` y `recibido_en` en Neon. Imagen 06 y JSON final. |
| Entrega | Confirmar entrega de QA | APROBADO: ENTREGADO y ruta FINALIZADA. Imágenes 07/08. |
| Gestión de incidencia | Registrar resolución QA desde ADMIN | APROBADO por interfaz: incidencia marcada resuelta y motivo visible. |
| Persistencia | Consultar API y directamente Neon | APROBADO: v2, acuse y entrega; tres pedidos previos y fechas de la ruta anterior intactos. |
| Sesión y filtros REPARTIDOR | Recargar; alternar Todas, Activas e Historial | APROBADO: sesión conserva el rol; cero activas tras finalizar y dos rutas en historial. |
| Repartidores ADMIN | Buscar licencia sintética y consultar el perfil existente | APROBADO al alcance de consulta/filtro; no se crearon accesos ni se modificaron cuentas. Imagen 12. |
| Clientes | Filtrar QA, editar contacto y guardar preferencias | APROBADO al alcance QA. Rechazo de 16:00–15:00, guardado de 16:00–18:00 y referencias. Imagen 09. |
| Flota | Registrar QA-S16-001, buscar y editar capacidad | APROBADO: creado a 200 kg, rechazó −1 y guardó 225 kg. API confirmó persistencia; imagen 11 y JSON adicional. No se borraron vehículos. |
| Responsive/tema | REPARTIDOR oscuro a 360×800 | APROBADO visual al alcance de la pantalla: controles y texto utilizables. Se restauraron viewport y tema. Imagen 10. No certifica WCAG completa. |
| Reportes/PDF | Descargar por API y renderizar PDF v2 | APROBADO: una página legible, ruta y estado correctos; no es una certificación de emisiones. |
| CI / Pruebas GitHub | Consultar ejecuciones existentes | APROBADO: success, mismo SHA; no se ejecutó una nueva suite solo por redactar documentos. |
| CD Wasmer | Consultar workflow y configuración | PENDIENTE: producción skipped; flujo configurado para VPS, sin entrega automática Wasmer acreditada. |
| Rendimiento público | 27 sondeos HTTPS completos | PENDIENTE del umbral <500 ms: los 27 lo superaron; máximo 1,908 s, incluye conexión/red. No equivale a caída ni a tiempo interno del backend. |
| Borrados / todos los CRUD de identidades | No ejecutados en esta campaña | NO VERIFICADO NUEVAMENTE: conservar datos y cuentas. Consultar suites anteriores, sin atribuirles este entorno público. |

## Evidencia consultable

**41 comprobaciones HTTP registradas:** 27 iniciales, 10 posteriores y 4 de confirmación adicional. Son operaciones/contratos; no se cuentan como 41 tests unitarios ni se suman a las suites históricas.

Confirmación adicional de cliente, vehículo e incidencia (archivo auxiliar retirado de Git; registro conservado fuera del repositorio).

- 27 comprobaciones HTTPS iniciales (archivo auxiliar retirado de Git; registro conservado fuera del repositorio).
- Estado final y lectura directa Neon (archivo auxiliar retirado de Git; registro conservado fuera del repositorio).
- Runs GitHub consultados (archivo auxiliar retirado de Git; registro conservado fuera del repositorio).
- [PDF generado por el backend público](../evidencias/20261120-verificacion-publica/reporte-ruta-qa-final.pdf).
- [Vista renderizada y revisada del PDF](../evidencias/20261120-verificacion-publica/reporte-ruta-qa-final.png).

![Propuesta vial Huancayo](../evidencias/20261120-verificacion-publica/01-propuesta-huancayo.jpg)

![Caso finalizado, versión 2 recibida](../evidencias/20261120-verificacion-publica/08-ruta-finalizada-version2.jpg)

## Alcance y límites del resultado al corte

Los siete archivos y enlaces existen, las fórmulas EVM se verifican y los datos simulados permanecen rotulados. Se añadieron capturas auténticas y una respuesta real de ánimo actual. Al corte de esta campaña no constan registros completos de costos/horas, resultados SUS/CSI o recepción formal de los entregables. Las curvas agregadas son reconstrucciones, no capturas históricas de un sprint cerrado. El ensayo funcional no certifica todas las combinaciones ni sustituye la validación de criterios pendientes. No se declara cumplimiento integral a partir de una campaña acotada.

Hubo incidencias de la herramienta al editar Flutter con `setValue`, al actuar durante una transición y al aplicar un selector exacto a una etiqueta con tooltip duplicado. Se resolvieron usando entrada de teclado, lectura de estado actual y controles observados. No se registran como defectos corregidos de la aplicación. La extracción de un lector PDF sustituyó algunos acentos; la renderización visual conservó correctamente esos caracteres.

[Cierre](../README.md) · [Pendientes](PENDIENTES_PARA_CIERRE.md) · [README principal](../../../README.md).

**Integración documental:** 23/11/2026. Las operaciones y capturas anteriores corresponden al 20/11; esta integración no se presenta como una repetición funcional del 23/11.
