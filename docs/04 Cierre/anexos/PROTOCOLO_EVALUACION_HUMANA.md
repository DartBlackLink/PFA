# Protocolo de evaluación humana y satisfacción

**Versión:** 1.0.0. **Fecha:** 23/11/2026. **Estado:** instrumento preparado, todavía sin aplicación humana documentada.

## Qué se medirá y qué no

Los radiadores de Semana 16 muestran el avance del proyecto y el ánimo del responsable. No requieren inventar cinco miembros: EcoLogística es individual. La rúbrica visual sí solicita satisfacción y, para el gráfico propuesto, una dimensión CSI. No fija por sí sola una muestra de cinco personas para los radiadores. La muestra mínima de cinco corresponde al SUS solicitado en Semana 14; ese compromiso se conserva separado.

Las cinco sesiones del robot comprueban funciones. No observan comprensión, confianza, frustración ni satisfacción de personas. No se convierten en respuestas SUS, CSI o ánimo. Se conserva como único ánimo recibido el 5/5 de Jordy del 20/11; no se rellena el pasado.

## Preparación de una aplicación real

1. Convocar personas reales sin enviar mensajes en su nombre. Para el compromiso SUS de Semana 14 se necesitan al menos cinco; registrar el tamaño real obtenido.
2. Explicar el objetivo y pedir consentimiento para registrar tareas, tiempos y respuestas anónimas. Usar códigos aleatorios, sin nombres, DNI, correo ni claves en GitHub. No recopilar grabaciones personales sin consentimiento específico.
3. El responsable inicia la cuenta de prueba adecuada por un medio privado. No se publican credenciales ni se permite acceso a información ajena. Usar exclusivamente registros QA. Si se ensaya una entrega completa, preparar un caso nuevo autorizado; no reabrir rutas finalizadas ni entregar pedidos operativos.
4. Dar las tareas sin indicar la respuesta ni intervenir salvo bloqueo de seguridad. Registrar éxito, dificultad y observaciones. Si hubo ayuda, anotarla; el tiempo automatizado no sirve como tiempo humano.
5. Aplicar las diez preguntas del instrumento SUS ya preparado en [Usabilidad de Sprint 4](../../03%20Implementaci%C3%B3n/Sprint%204/04%20Usabilidad%20V_1_0_0.md). Recoger las respuestas individuales sin completarlas por terceros.
6. Para CSI, acordar previamente la definición propuesta siguiente y registrar respuestas independientes. No llamar validado científicamente a un cuestionario propio.

## Tareas neutrales por rol

| Rol | Consigna para la persona | Observación del evaluador |
|---|---|---|
| ADMIN | Encuentra el vehículo QA-S16-001 e indica su capacidad y estado. | Éxito, ayuda y dificultad; sin editar datos reales. |
| ADMIN | Encuentra el cliente QA y su horario preferido. | Diferenciar preferencia del cliente y ventana obligatoria de un pedido. |
| ADMIN | Consulta la ruta QA finalizada y explica la versión que recibió el repartidor. | Comprensión de estado, versión y acuse. |
| REPARTIDOR | Encuentra tus recorridos finalizados y abre el mapa de Huancayo. | Navegación, legibilidad y selección de ruta propia. |
| REPARTIDOR | Explica cómo informarías una incidencia y cómo comprobarías una actualización. | No registrar una congestión ficticia como real; usar un caso sintético autorizado si se opera. |

## CSI propuesto — distinto de SUS y de Mood

Escala de respuesta: 1 totalmente en desacuerdo; 2 en desacuerdo; 3 neutral; 4 de acuerdo; 5 totalmente de acuerdo. Es una **definición operativa propuesta para este proyecto**, no una fórmula universal ni una escala validada.

- C1. La información presentada me permitió resolver las tareas que intenté.
- C2. Entendí qué acciones podía realizar con mi rol.
- C3. Comprendí el estado de los pedidos y las versiones de las rutas.
- C4. Estoy satisfecho/a con la experiencia de las tareas realizadas.

Con cuatro respuestas válidas por persona: `CSI_persona = ((C1+C2+C3+C4)-4)/16 × 100`. El CSI global es el promedio de índices individuales completos. Ejemplo de límites matemáticos: cuatro respuestas 1 producen 0; cuatro respuestas 5 producen 100. **No son respuestas obtenidas ni resultados del proyecto.** Reportar n real, fecha, método, distribución y limitaciones. Si falta una respuesta, no sustituirla por 3 ni usar el registro como completo.

[Plantilla vacía de respuestas CSI](CSI_RESPUESTAS_REALES.csv). Para mostrar tamaño CSI en las burbujas se necesita una medición real comparable al corte; no interpolar satisfacción de noviembre hacia fechas anteriores. SUS usa su propio cálculo de ítems pares/impares y no se transforma automáticamente en CSI.

## Evidencia que permitirá cerrar la medición

Conservar respuestas anónimas originales, consentimiento por código, fecha, tareas, ayudas, fórmula y resultados. Publicar únicamente una selección sin datos personales y explicar las limitaciones. No usar las cinco sesiones automatizadas como sustituto.

[Cierre](../README.md) · [Pendientes](PENDIENTES_PARA_CIERRE.md) · [README principal](../../../README.md).

## Ejemplo de cálculo solicitado — no aplicado a personas

Para mostrar el cálculo se utiliza el vector **hipotético** C1=4, C2=5, C3=4, C4=4. La suma es 17; `(17−4)/16×100 = 81,25` puntos del **ejemplo CSI propuesto**. No es una respuesta de Jordy, de otro evaluador o de cinco usuarios. No se fabricó consentimiento, entrevista ni fecha de aplicación. El CSV de respuestas reales continúa vacío.

Si una persona respondiera así en una aplicación real, expresaría una valoración favorable con margen de mejora; aquí esa interpretación es solo condicional. No se afirma que alguien encontró o resolvió una dificultad concreta. El ánimo real 5/5 es otra pregunta, otra fecha y otra escala; no se utilizó para rellenar C1-C4.

Entradas sintéticas (archivo auxiliar retirado de Git; registro conservado fuera del repositorio) · Resultado y procedencia explícita (archivo auxiliar retirado de Git; registro conservado fuera del repositorio). **CSI real: no medido; n real: 0.**
