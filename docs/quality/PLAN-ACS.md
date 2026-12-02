# Plan de ACS · ReservaSalud · v0.1

<!--
Estructura de las diapositivas 3.8.3 (contenido mínimo de cada sección) y 3.8.4
(extracto del plan v3.2 de ReservaSalud) del Tema 3.
Este documento explica el QUÉ y el PORQUÉ. El CÓMO ejecutable vive en el repositorio:
.github/workflows/, .pre-commit-config.yaml, pyproject.toml, sonar-project.properties...
Cada cambio de este plan se hace por Pull Request, como el código.
-->

| Versión | Fecha | Autor | Cambios |
|---|---|---|---|
| 0.0 | — | — | Plantilla vacía |
| 0.1 | 2026-12-01 | E020 | Versión inicial del plan con el diagnóstico, los gates, los riesgos y la forma de trabajar. |

## 1. Propósito, alcance y contexto  ·  Lab 2

citas-api es una API, es decir, una forma de acceder a una app de citas, y te permite reservar, cancelar y ver el historial, y hace acciones según un código JSON que le des. Lo utilizan los clientes de la clínica privada en España.

**Línea base (Parte C, evidencias E4 y E5)**

| Medida | Valor |
|---|---|
| Líneas de código | 622 |
| Deuda técnica | 36 min |
| Ratio de deuda técnica | 0,2 % (A) |
| Issues de seguridad | 9 (seguridad E) |
| Security Hotspots | 0 |
| Duplicaciones | 0,0 % |
| V(G) de `reservar` / `cancelar` | 13 / 5 |
| Hotspot | servicio_citas.py: 10 cambios × V(G) 24 = 240 (16 veces main.py) |
| Bus factor | 80 % de los cambios de servicio_citas.py son de una persona |
| Vulnerabilidad | Inyección SQL en el historial de pacientes (crítica) |

**Requisitos de calidad medibles**

| ID | Característica · subcaracterística | Requisito medible | Cómo se mide (evidencia) |
|---|---|---|---|
| RC-1 | Seguridad · Confidencialidad | 0 vulnerabilidades altas o críticas abiertas más allá del plazo de §8 | Semgrep y Trivy en G1, SonarQube Cloud en G2 |
| RC-2 | Mantenibilidad · Modularidad | 0 contratos de arquitectura rotos en main | import-linter en G0 y G1 |
| RC-3 | Mantenibilidad · Capacidad para ser probado | Ninguna función del código nuevo con V(G) > 10 | Ruff (regla C901) |
| RC-4 | Mantenibilidad · Capacidad para ser probado | Todas las pruebas de `make unitarias` pasan sin Docker | pytest con `make unitarias` |
| RC-5 | Eficiencia de desempeño · Comportamiento temporal | El 95 % de las peticiones a POST /citas responde en menos de 500 ms, porque el paciente no espera más | Se medirá en el Lab 5 |

## 2. Marco normativo  ·  Lab 2

- **RGPD:** No puedes utilizar datos de pacientes reales, no puedes pegarle a una IA los datos de pacientes y los registros no pueden quedar con información sensible.
- **NIS2:** NIS2 es para servicios importantes; en este caso afecta a la sanidad, que es sumamente importante.
- **AI Act:** La IA de sugerencia de huecos es de riesgo mínimo porque simplemente actúa por disponibilidad y no lleva datos sensibles.

## 3. Organización y roles  ·  Lab 2

| Tarea | Autor (E020) | Revisor (JesusFB4) | Profesor (Tech Lead) |
|---|---|---|---|
| Escribir el código y abrir el PR | R/A | C | I |
| Revisar y aprobar el PR | C | R/A | I |
| Aprobar el plan de ACS | R | I | A |
| Decidir los umbrales de los gates | C | I | R/A |

## 4. Objetivos de calidad (SLI, SLO y presupuesto de error)  ·  Lab 5
<!-- Se completa en el Lab 5. -->

## 5. Estándares y Definition of Done  ·  Lab 2

Un PR está terminado cuando cumple todo esto:

1. **Poner nombre claro a los cambios:** empezar los títulos y mensajes con una palabra fácil de Conventional Commits (`feat:`, `fix:`, `docs:`, `chore:`, `ci:`) para saber de un vistazo qué hemos hecho.
2. **Conectar con la tarea:** escribir en la explicación qué número de tarea estamos terminando para que quede unida y se cierre.
3. **Todo en verde:** esperar a que los gates G0 a G3 (pre-commit, GitHub Actions, SonarQube Cloud y la aprobación del revisor) comprueben nuestro trabajo y nos den luz verde sin encontrar errores.
4. **Comprobar que nada se rompe:** pasar las pruebas antes de juntar los cambios para estar seguros de que lo que ya funcionaba sigue yendo bien.
5. **Usar la IA con cabeza:** leer y entender siempre lo que nos propone el ordenador antes de usarlo, enviar los cambios nosotros mismos con nuestro nombre y declarar cada uso en `docs/lab2-ia.md` con el prompt literal.

## 6. Estrategia de pruebas  ·  Lab 2 (inicio) y Lab 3

Pirámide: muchas unitarias abajo y pocas de integración, porque son rápidas.

## 7. Quality Gates  ·  Lab 2 (G0–G3), Lab 3 (G5), Lab 4 (G4), Lab 5 (G6)

| Gate | Criterio | Herramienta | Umbral | Acción | Responsable | Evidencia | Estado |
|---|---|---|---|---|---|---|---|
| G0 | Antes de cada commit: estilo, secretos y arquitectura | pre-commit con Ruff, Gitleaks e import-linter | 0 errores de estilo (Ruff), 0 secretos y 0 fallos de arquitectura (import-linter) | Hard | Yo (el autor) | La salida del pre-commit en la terminal | Implantado: `.pre-commit-config.yaml` (E12a, E12b) |
| G1 | En cada PR: build, pruebas, SAST y SCA | GitHub Actions con pytest, Semgrep y Trivy | 0 tests fallidos en pytest y 0 vulnerabilidades críticas o altas en Semgrep y Trivy | Hard | Yo (el autor) | El pipeline en verde en GitHub Actions | Implantado: checks «G1 · Build, estilo, arquitectura y pruebas», «G1 · SAST (Semgrep)» y «G1 · SCA (Trivy)» (E13a, E13b, E14a) |
| G2 | Calidad del código nuevo («Clean as You Code») | SonarQube Cloud con «Sonar way» | 0 bugs o vulnerabilidades nuevas en SonarQube | Soft al principio para no bloquear y luego hard | Yo (el autor) | El panel de SonarQube en el PR | Implantado: check «G2 · SonarQube Cloud (Sonar way)» (E13b) |
| G3 | Una aprobación de un propietario del código | CODEOWNERS y ruleset de GitHub | Mínimo 1 aprobación de un CODEOWNER | Hard (bloqueado por el ruleset de GitHub) | El revisor | La aprobación registrada en el PR | Implantado: `.github/CODEOWNERS` y ruleset «main protegida» (E14b, E14c) |
| G4 | Antes de desplegar en Kubernetes | Se define en el Lab 4 | 0 fallos graves de seguridad en la imagen y que arranque bien | Hard antes de subirlo a Kubernetes | Yo (el autor) | El informe del escaneo de la imagen | Planificado (Lab 4) |
| G5 | Calidad de las pruebas | Se define en el Lab 3 | Llegar a la cobertura mínima de pruebas (por ejemplo, 80 %) y que detecten si alguien rompe algo en el código | Hard | Yo (el autor) | El informe de cobertura de los tests | Planificado (Lab 3) |
| G6 | Al sacar una versión en producción | Se define en el Lab 5 | Que la web responda en menos de 500 ms (RC-5) y sin errores nuevos al sacar la versión | Hard (vuelta atrás si falla) | Yo (el autor) | La gráfica de tiempos y errores en producción | Planificado (Lab 5) |

## 8. Seguridad y cadena de suministro  ·  Lab 2 y Lab 4

**Plazos de corrección:** crítica 48 horas; alta 7 días.

**Controles al terminar el Lab 2:** Dependabot, Gitleaks, Semgrep, Trivy, SonarQube y el aviso privado de seguridad (advisory) de GitHub.

## 9. Despliegue y gestión de cambios  ·  Lab 4

## 10. Observabilidad e incidentes  ·  Lab 5

## 11. Fiabilidad y resiliencia  ·  Lab 5

## 12. Métricas e informes  ·  Lab 2 (línea base) y Lab 5

| Medida | Línea base (Lab 2, Parte C) | v1.0.0 (Parte J) |
|---|---|---|
| Líneas de código | 622 | 385 |
| Deuda técnica | 36 min | 0 min |
| Ratio de deuda técnica | 0,2 % (A) | 0,0 % (A) |
| Issues de seguridad | 9 (seguridad E) | 0 (seguridad A) |
| Security Hotspots | 0 | 0 |
| Duplicaciones | 0,0 % | 0,0 % |
| V(G) de `reservar` / `cancelar` | 13 / 5 | V(G) máxima 8 (Ruff); `reservar` ya no existe |
| Hotspot (cambios × V(G)) de servicio_citas.py | 240 | Ya no existe (G.6) |
| Bus factor de servicio_citas.py | 80 % de una persona | Ya no existe (G.6) |
| Pruebas automáticas | 1 (ejemplo) | 43 (33 de caracterización y 10 unitarias), cobertura 99,3 % |

## 13. Riesgos  ·  Lab 2

| Riesgo | Probabilidad | Impacto | Mitigación |
|---|---|---|---|
| Bus factor | Alta | Alto | Apuntar todo en documentos (plan, decisiones y bitácora), que otro compañero revise los cambios y dejar pruebas que expliquen cómo va el código. |
| Inyección SQL | Media | Alto | Hacer una prueba que falle con el ataque, arreglar la consulta para que pase en verde y poner una regla automática para que no vuelva a pasar. |
| Refactor | Media | Medio | Escribir pruebas antes de tocar nada para tener una red de seguridad que avise si rompemos algo que ya funcionaba. |

## 14. Mejora continua y revisión  ·  Lab 2

- **¿Cada cuánto se revisa?** Al final de cada lab o cuando cambie algo importante en el proyecto.
- **¿Quién lo aprueba?** El profesor (que es quien tiene la «A» de aprobar en la tabla RACI).
- **¿Dónde queda el historial?** En GitHub, gracias a los commits, las ramas y los PR que vamos abriendo.
