# Revisión estructural de servicio_citas.py · E020

## Revisión SOLID y code smells

| Smell o principio | Dónde (línea) | Severidad | Comentario con Conventional Comments |
|---|---|---|---|
| OCP / dos fuentes de verdad | 15 y 88–91 | Alta: se equivoca en la duración de la cita. | issue (blocking): No lo dejaría fusionar así. Está escrita en dos sitios, como diccionario y como condición: si no es una de las especialidades, es un error. Propongo usar `DURACIONES[esp]` y quitar el if. |
| DRY | 122–133 y 163–174 | Media: hoy funciona, pero si cambias uno te olvidas del otro. | suggestion (non-blocking): Hoy funciona, pero si cambias uno te olvidas del otro. Propongo meterlo en una función `enviar_sms`. |
| DIP | 35, 131 y 172 (reloj en 80, 153 y 155) | Alta: deja la lógica de negocio atada a servicios externos. | issue (blocking): ServicioCitas crea dentro su conexión y llama a `datetime.now`. Propongo que se los pasen desde fuera como puertos (ADR-0001). |
| Capa de negocio que conoce HTTP | 12, 70, 111, 150 (y el resto de `raise`) | Media | suggestion (non-blocking): La lógica lanza HTTPException de fastapi; debería hacerlo la web. Propongo que lance su propio error. |

## Auditoría de la revisión con IA (Gemini, evidencia E8)

| Comentario de la IA (resumido) | Clasificación | Prueba que lo demuestra |
|---|---|---|
| 1. DIP: ServicioCitas crea la BD, el SMTP y usa `datetime.now()` | Correcto | Líneas 35, 131, 172 y 80, 153, 155, porque ServicioCitas crea dentro la BD, el SMTP y llama a `datetime.now()`. |
| 2. El solape solo compara `inicio = :i` | Correcto | Línea 103 y mi prueba `test_cardiologia_10_00_y_10_15` (Issue #17), porque solo compara `inicio = :i` en vez de comprobar si hay solape de intervalos. |
| 3. Una cita de cardiología a las 19:30 acaba después del cierre | Correcto | Mi prueba de cardiología a las 19:30, porque devuelve 201 y fin a las 20:15. |
| 4. Consulta N+1 en `historial` | Correcto | Líneas 187–191, porque el `SELECT nombre` está dentro del `for` y hace una consulta por cada cita en historial. |
| 5. HTTPException en el dominio (líneas 10 y 94, en Seguridad) | Alucinación | En la línea 10 está `EmailMessage` (no `HTTPException`) y en la 94 no hay `raise`; además lo mete en seguridad cuando es un tema de diseño/acoplamiento. |
| 6. Inyección CRLF en `msg["To"]` | Alucinación | Dice que hay inyección CRLF en `msg["To"]`, pero en la línea 74 se exige que sean dígitos (`isdigit()`), así que no puede colar `\r\n` ni pasar de 422. |
| 7. Sin control de acceso en `historial` y `cancelar` (líneas 139–144) | Alucinación | Cita las líneas 139–144 (que son el `return` de `reservar`), aunque en el fondo es cierto que no hay control de acceso. |
| 9. El SMS se envía dentro de la transacción | Alucinación | Dice que el SMS va «dentro de la transacción», pero el bloque `with self.engine.begin()` termina en la 119 y el SMS se envía después en la 122. |
| 10. DRY: extraer `_enviar_sms` | Discutible | Líneas 122–133 y 163–174, porque extraer `_enviar_sms` es una mejora de diseño/estilo válida, pero no es un fallo grave ni obligatorio en un código heredado pequeño. |

## Comparación de las dos revisiones

✎ ¿Qué encontrasteis vosotros que la IA no vio?

Yo encontré lo de traumatología; la IA no lo vio.

✎ ¿Qué vio la IA que vosotros no?

La IA vio el N+1 y lo de las 19:30.

✎ ¿Detectó la inyección SQL?

No la detectó porque ya estaba arreglada con `:t`.

✎ ¿Cuánto tiempo os habría costado comprobar todas sus afirmaciones si no tuvierais las pruebas de caracterización?

Mucho más; tendría que probarlo todo a mano.
