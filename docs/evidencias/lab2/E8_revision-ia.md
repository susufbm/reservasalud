Herramienta: Gemini · Fecha: 2026-12-02 · Revisión en un chat

Revisión del PR sobre `ServicioCitas` (v0.9 heredada), enfocada en diseño/SOLID, seguridad, pruebas y estilo.
1. Diseño y SOLID
Acoplamiento a infraestructura y reloj real dentro de la clase

* Líneas: 29–38, 80, 131–133, 153, 155, 172–174.
* Principio / regla: DIP (Dependency Inversion Principle) y separación de dominio/infraestructura. `ServicioCitas` instancia `create_engine`, `smtplib.SMTP` y llama directamente a `datetime.now()`.
* Gravedad: Alta.
* Propuesta: Inyectar dependencias (repositorios/puertos de persistencia, notificador y reloj/proveedor de tiempo) en `__init__`, dejando el núcleo de reglas de negocio libre de I/O y llamadas directas al reloj del sistema.

Múltiples responsabilidades en `ServicioCitas` y métodos largos

* Líneas: 29–196 (`reservar` concentra validación, cálculo de horarios, disponibilidad, persistencia y envío de SMS; `__init__` ejecuta `crear_tablas()` y siembra datos).
* Principio / regla: SRP (Single Responsibility Principle) y cohesión por capa.
* Gravedad: Alta.
* Propuesta: Extraer validadores de entrada, cálculo de franja horaria/disponibilidad y envío de notificaciones a colaboradores o funciones dedicadas; mover inicialización de esquema/semilla a migraciones o script de arranque en vez de ejecutar DDL/DML en `__init__`.

Comprobación de solape por igualdad de hora de inicio en vez de intervalo

* Líneas: 98–103 (`inicio = :i`).
* Principio / regla: Regla de negocio / integridad de agenda. Una cita de `cardiologia` dura 45 minutos (ej. `10:00`–`10:45`), por lo que una cita a `10:15` solapa aunque `inicio` sea distinto.
* Gravedad: Alta.
* Propuesta: Comprobar solape de intervalos activos (`existente.inicio < nuevo_fin AND existente.fin > nuevo_inicio`) en la consulta de disponibilidad.

Cita que supera el horario de cierre de la clínica

* Líneas: 87, 88–91 (`inicio.time() > time(19, 30)` y `fin = inicio + timedelta(...)`).
* Principio / regla: Coherencia de regla de dominio de horario.
* Gravedad: Media.
* Propuesta: Clarificar y hacer explícita la regla en dominio: si `19:30` es límite de inicio o cierre efectivo, validar también `fin.time() <= hora_cierre` (o documentar/ajustar la regla acordada tras caracterizar).

Consulta N+1 en `historial`

* Líneas: 180–195 (`SELECT ... FROM citas` y luego un `SELECT nombre FROM profesionales` por cada cita).
* Principio / regla: Eficiencia de acceso a datos.
* Gravedad: Media.
* Propuesta: Resolver el nombre del profesional mediante `JOIN` en la consulta principal o cargando los profesionales en un diccionario en memoria.

Envío de correo/SMS dentro de la transacción o tras confirmar sin manejo de fallos transitorios

* Líneas: 106–134 y 159–174.
* Principio / regla: Atomicidad y resiliencia frente a efectos secundarios externos. Si SMTP falla o tarda, el comportamiento no está aislado ni desacoplado del commit de dominio.
* Gravedad: Media.
* Propuesta: Encapsular el envío tras la confirmación de la transacción detrás de una interfaz `NotificadorCitas` con manejo explícito de errores/reintentos.

2. Seguridad
Acoplamiento directo de dominio a `HTTPException` de FastAPI

* Líneas: 10, 69–87, 94, 146–157.
* Principio / regla: Frontera de capas / desacoplamiento de transporte. Lanzar excepciones HTTP desde la lógica de servicio ata el dominio a FastAPI y dificulta reutilizar el servicio en CLI, workers o tests unitarios sin capa web.
* Gravedad: Media.
* Propuesta: Definir excepciones de dominio propias (p. ej. `ValidacionCitaError`, `ConflictoAgendaError`, `CitaNoEncontradaError`) y mapearlas a códigos HTTP en la capa de rutas (`main.py`).

Cabeceras de correo construidas sin saneamiento ante inyección de cabeceras (CRLF)

* Líneas: 123–125 y 167–169 (`tel` viene de entrada de usuario y se concatena en `msg["To"]`).
* Principio / regla: Validación y saneamiento de entradas en sinks externos.
* Gravedad: Media.
* Propuesta: Validar estrictamente el formato telefónico (normalización a dígitos/E.164 esperado) antes de construir el destinatario y rechazar caracteres de control o saltos de línea.

Falta de control de acceso / autorización en `historial` y `cancelar` por teléfono/ID

* Líneas: 139–144 y 177–184.
* Principio / regla: Control de acceso y privacidad de datos (PII: teléfono y citas de pacientes).
* Gravedad: Media (depende del contexto del API, pero cualquier caller con un número o ID puede consultar historial o cancelar citas).
* Propuesta: Aplicar autenticación y autorización por propietario/rol en la capa API y evitar exponer datos sensibles sin verificación de identidad.

Cadena de conexión por defecto con credenciales embebidas en código

* Líneas: 31–34.
* Principio / regla: Gestión segura de configuración / secretos.
* Gravedad: Baja (entorno local de desarrollo, pero mala práctica si se reutiliza en otros entornos).
* Propuesta: Requerir configuración explícita por entorno en despliegues y mantener valores por defecto solo para desarrollo local documentado.

3. Pruebas
Dependencia de reloj real (`datetime.now()`) y servicios externos en tests

* Líneas: 35–37, 80, 131–133, 153, 155, 172–174.
* Principio / regla: Determinismo y aislamiento de pruebas unitarias.
* Gravedad: Alta.
* Propuesta: Inyectar una función/objeto `clock` (p. ej. `now: Callable[[], datetime]`) y dobles/fakes en pruebas para probar reglas temporales (como la ventana de 24 horas en `cancelar`) sin depender de la hora del sistema ni de PostgreSQL/SMTP.

Falta de cobertura unitaria directa sobre `ServicioCitas` y condiciones de borde

* Líneas: 67–196.
* Principio / regla: Pirámide de pruebas y cobertura de ramas críticas.
* Gravedad: Media.
* Propuesta: Mantener los tests de caracterización existentes intactos como red de seguridad y añadir tests unitarios de reglas de negocio (solape de intervalos, límite de 24 h en `cancelar`, cita ya pasada, `historial` vacío y ordenado).

4. Estilo y legibilidad
Cadena de `if/elif` encadenada y construcción repetitiva de `EmailMessage`

* Líneas: 68–87 y 122–134 vs. 166–174.
* Principio / regla: DRY (Don't Repeat Yourself) y claridad de flujo.
* Gravedad: Baja.
* Propuesta: Extraer una función auxiliar `_enviar_sms(destinatario, asunto, cuerpo)` para eliminar la duplicación de `EmailMessage` y `smtplib.SMTP`, y simplificar las validaciones con guardas claras o validadores dedicados.

Falta de anotaciones de tipos (`type hints`) y `datetime.now()` sin zona horaria consciente

* Líneas: 67, 80, 138, 153, 155, 177.
* Principio / regla: Tipado estático y consistencia temporal.
* Gravedad: Baja.
* Propuesta: Añadir type hints en firmas de métodos y unificar el manejo de fechas (`naive` vs. `aware`) para evitar errores al comparar o serializar en distintos husos horarios.
