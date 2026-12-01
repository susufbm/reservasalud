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

## Sesión 2 (Partes D a F)

## Sesión 3 (Partes G y H)

## Sesión 4 (Partes I y J)
