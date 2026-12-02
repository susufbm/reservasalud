# Bitácora del Lab 2 · ReservaSalud

Una entrada por sesión: qué hice, qué medí, qué me bloqueó y cómo lo resolví.
Las cifras que pide la guía se copian aquí; el anexo de evidencias las referencia.

## Sesión 1 (Partes 0 a C)

### Parte 0

`python3 --version; docker --version; docker compose version; make --version | head -1`

```
Python 3.12.3
Docker version 29.9.2, build a82e528
Docker Compose version v5.6.1
GNU Make 4.3
```

`docker ps -a --filter name=oralab-26ai`

```
CONTAINER ID   IMAGE                                                COMMAND                  CREATED       STATUS                        PORTS                    NAMES
e93aa02e2502   container-registry.oracle.com/database/free:latest   "/bin/bash -c $SCRIP…"   5 weeks ago   Exited (255) 29 minutes ago   0.0.0.0:1521->1521/tcp   oralab-26ai
```

✎ ¿Qué versión de Docker Compose tenéis y por qué la guía pide la 2.x o posterior?

Tengo la v5.6.1 y la pide porque Compose va integrado en Docker.

### Parte A

✎ ¿Qué diferencia hay, en la nota, entre copiar una función de una IA y declararlo bien, y dejar que un agente haga vuestros commits? ¿Por qué creéis que la política distingue así los dos casos?

Si hace nuestros commits, entonces es menos 35 % o 3 puntos, pero si lo utilizamos y lo decimos, entonces se queda con la nota en sí, porque cada commit es una revisión nuestra.

### B.3 · Reglas de negocio de `reservar` y `cancelar`

**`reservar`**

1. Especialidad que no está en DURACIONES → 422 → «Especialidad desconocida»
2. Sin paciente o sin teléfono → 422 → «Faltan datos del paciente»
3. Teléfono: cuando (tras quitar espacios y un + inicial) no son todo dígitos o tiene menos de 9 dígitos → 422 → «Teléfono no válido»
4. Formato de fecha no válido → 422 → «Fecha no válida»
5. Inicio antes de ahora → 422 → «No se puede reservar en el pasado»
6. Fin de semana (weekday() >= 5) → 422 → «La consulta no abre en fin de semana»
7. Minutos no múltiplos de 15 o segundos distintos de 0 → 422 → «Las citas empiezan cada 15 minutos»
8. Fuera del horario de consulta (08:00–19:30) → 422 → «Fuera del horario de consulta»
9. Sin profesionales libres: cuando todos los profesionales de esa especialidad ya tienen una cita 'activa' con exactamente el mismo inicio → 409 → «No hay profesionales libres»
10. Duración según especialidad (45 min cardiología, 30 min el resto) → sin error, calcula el fin

**`cancelar`**

11. La cita no existe → 404 → «La cita no existe»
12. La cita no está activa (ya estaba cancelada) → 409 → «La cita ya estaba cancelada»
13. La cita ya ha pasado (inicio < ahora) → 409 → «La cita ya ha pasado»
14. Menos de 24 horas de antelación → 409 → «Solo se puede cancelar con 24 horas de antelación»
15. Actualiza estado a 'cancelada' y envía aviso por SMS → sin error

**Rechazos probados en /docs (POST /citas, 01/12/2026)**

| Cambio en el JSON | Code | detail | Regla |
|---|---|---|---|
| `"inicio": "2026-12-09T10:00:00"` con los 3 cardiólogos ya ocupados a esa hora | 409 | «No hay profesionales libres» | 9 |
| `"inicio": "2026-12-12T10:00:00"` (sábado) | 422 | «La consulta no abre en fin de semana» | 6 |
| `"inicio": "2026-12-09T10:10:00"` | 422 | «Las citas empiezan cada 15 minutos» | 7 |

### B.4 · Mapa de componentes

✎ ¿Cuántas flechas rojas os han salido? ¿Qué significa eso para probar `reservar` sin arrancar Docker?

3 flechas rojas: base de datos, SMTP y reloj. Sin Docker no se puede probar porque falla la conexión.


### C.1 · Línea base de SonarQube Cloud

| Medida | Valor | Qué me dice |
|---|---|---|
| Lines of Code | 622 | Es un proyecto pequeño. |
| Maintainability rating y número de issues | A · 27 issues en total (0 de mantenibilidad) | Mantenibilidad A. |
| Technical Debt | 36 min | Poca deuda. |
| Technical Debt Ratio | 0,2 % | Poca deuda respecto al tamaño. |
| Security issues y Security Hotspots | 9 issues (seguridad E) · 0 hotspots | Seguridad mala. |
| Duplications | 0,0 % | No hay código repetido. |

### C.2 · Ruff y complejidad ciclomática

`ruff check src --select C901 --config 'lint.mccabe.max-complexity=1' --output-format concise`

```
src/citas_api/servicio_citas.py:40:9: C901 `crear_tablas` is too complex (3 > 1)
src/citas_api/servicio_citas.py:67:9: C901 `reservar` is too complex (13 > 1)
src/citas_api/servicio_citas.py:143:9: C901 `cancelar` is too complex (5 > 1)
src/citas_api/servicio_citas.py:176:9: C901 `historial` is too complex (2 > 1)
```

✎ Vuestro cálculo de V(G) para `cancelar`, el valor de Ruff para `reservar` y qué umbral de V(G) propondríais para el código nuevo (y por qué)

`cancelar`: 4 if, V(G) = 5. Sin controlar el reloj: 3, la 1, la 2 y la 5. `reservar`: 13. Umbral: 10, porque con más de 10 hay demasiados caminos que probar.

### C.3 · Hotspots y bus factor

| Archivo | Cambios (commits) | Suma de V(G) de sus funciones | Cambios × V(G) |
|---|---|---|---|
| src/citas_api/servicio_citas.py | 10 | 24 | 240 |
| src/citas_api/main.py | 3 | 5 | 15 |

✎ ¿Qué archivo es el hotspot y por cuánto? ¿Qué porcentaje de sus cambios hizo una sola persona y qué riesgo supone (bus factor, Tema 2, §2.2, págs. 38 y 39)? ¿Cuántos de los 15 mensajes de commit siguen Conventional Commits?

servicio_citas.py, 16 veces más. 80 % Marta; el riesgo es que si se va nadie sabe tocar el código. 4 de 15.

### C.4 · Ratio de deuda técnica

Ratio = 36 min / (30 min/línea × 622 líneas) = 36 / 18660 = 0,19 % → A

✎ ¿Refleja la calificación el miedo del equipo a tocar este código?

No refleja el miedo del equipo. La calificación A de SonarQube solo mide el tiempo estimado para corregir code smells (mantenibilidad superficial) frente al tamaño total del código.

### C.5 · Inyección SQL en el historial

✎ ¿Qué severidad le habéis asignado y por qué? Según el plan de ReservaSalud (Tema 3, §3.8.4, pág. 155: crítica 48 h · alta 7 días), ¿de cuánto tiempo disponéis para corregirla? ¿La detectó SonarQube en C.1, y cómo la clasificó?

He escogido crítica: no requiere autenticación y es sencillo de explotar. Tenemos 48 horas. SonarQube la pone como bloqueante.

## Sesión 2 (Partes D a F)

### Parte D

Me costó explicar la decisión con mis propias palabras sin tirar de IA, y lo resolví bajándolo a cosas sencillas del día a día hasta que me sonó natural.

### E.2 · La cita de las 10:15

✎ ¿Es lo que esperaríais en una clínica?

No es lo que esperarías en una clínica real, porque si la doctora ya está ocupada atendiendo a alguien hasta las 10:45 no puede atender a otro paciente a las 10:15. No lo corregimos ahora y solo lo fijamos tal cual está porque primero queremos tener la red de pruebas lista para no romper cosas sin querer; ya se arreglará cuando toque cambiar el código con calma.

### E.3 · Horario: partición de equivalencia y valores límite

✎ Clases de equivalencia y representantes

Si pides cita antes de abrir, por ejemplo a las 07:30 en un día laborable, no es válida. Si la pides dentro del horario y en múltiplo de 15 minutos, como a las 10:00 entre semana, sí es válida. Si pasas del último inicio permitido, por ejemplo a las 20:00, no es válida. Tampoco vale si los minutos no van de 15 en 15, como a las 10:05, ni si eliges sábado o domingo, como un sábado a las 10:00.

| Clase de equivalencia de la hora de inicio | ¿Válida o no válida? | Representante elegido |
|---|---|---|
| Antes de la apertura | No válida | 07:30 (día laborable) |
| Dentro del horario, en múltiplos de 15 minutos | Válida | 10:00 (entre semana) |
| Después del último inicio permitido | No válida | 20:00 |
| Minuto que no es múltiplo de 15 | No válida | 10:05 |
| Sábado o domingo | No válida | Sábado a las 10:00 |

✎ Valores límite

En los bordes cada 15 minutos, si miramos la apertura a las 08:00, las 07:45 quedan justo debajo y no valen, las 08:00 están en el límite y sí valen, y las 08:15 quedan justo encima y también valen. En el último inicio a las 19:30, las 19:15 quedan justo debajo y valen, las 19:30 están en el límite y valen, y las 19:45 quedan justo encima y ya no valen.

| Límite | Valor justo debajo | Valor en el límite | Valor justo encima |
|---|---|---|---|
| Apertura (08:00), con paso de 15 min | 07:45 (no vale) | 08:00 (vale) | 08:15 (vale) |
| Último inicio (19:30), con paso de 15 min | 19:15 (vale) | 19:30 (vale) | 19:45 (no vale) |

✎ Cardiología a las 19:30: ¿a qué hora termina? ¿Lo acepta la API?

La cita termina a las 20:15. Si la clínica cierra a las 19:30 no tiene mucho sentido, porque al profesional le toca quedarse fuera de hora y el paciente se arriesga a quedarse sin atención tranquila o a que le cierren encima.

### E.4 · La regla de las 24 horas

Porque depende de la hora o el día en que lances la prueba: si la pasas un viernes o a las 20:00, el tiempo que falta hasta la cita de mañana cambia y puede cruzar fines de semana o quedar a menos o más de 24 horas según el reloj, haciendo que a veces pase y a veces falle.

### E.5 · Inyección SQL: primero en rojo, después en verde

✎ ¿Por qué primero la prueba en rojo y después el arreglo?

Porque así tenemos trazabilidad y aprendemos cómo arreglar el error.

## Sesión 3 (Partes G y H)

### G.2 · Puertos

✎ ¿Qué tres «flechas rojas» de vuestro mapa de la Parte B se han convertido en puertos? ¿Por qué el reloj es un puerto y no una simple llamada a `datetime.now()`?

La base de datos → `RepositorioCitas`, el SMTP → `Notificador` y el reloj → `Reloj`. El reloj es un puerto porque así es modular e independiente de lo externo.

### G.8 · Tiempo y determinismo de la suite

✎ Vuestros valores medidos, el cálculo completo y la respuesta del paso 6

Valores medidos (E10a): tc = 78,3 ms por prueba de caracterización y tu = 1,6 ms por prueba unitaria. N = 400 pruebas y f = 0,9.

| Paso | Cálculo |
|---|---|
| T_todas = N × tc | 400 × 78,3 ms = 31 320 ms = 31,32 s |
| T_pirámide = f × N × tu + (1 − f) × N × tc | 0,9 × 400 × 1,6 ms + 0,1 × 400 × 78,3 ms = 576 ms + 3 132 ms = 3 708 ms = 3,7 s |
| Cociente | 31,32 / 3,708 = 8,45 |
| Comprobación | 8,45 está entre 1 y tc / tu = 48,9 |

Sí, lo cumple por la E10b, y es determinista por el RelojFijo.

### H.2 · Prueba de fuego de los contratos

✎ ¿Por qué se rompe también el contrato de los casos de uso si no habéis tocado `aplicacion/`? ¿Qué os dice eso sobre las dependencias transitivas?

Se rompe por la cadena de imports.

## Sesión 4 (Partes I y J)

### I.4 · La CVE que bloquea G1

✎ ¿Qué ventaja tiene Trivy en el pipeline frente a Dependabot, y qué ventaja tiene Dependabot frente a Trivy?

Trivy revisa el código justo cuando alguien abre un PR o sube cambios a main, mientras que Dependabot vigila el proyecto siempre aunque nadie toque el código.
Prueba de fuego de G3: no fusionar.
