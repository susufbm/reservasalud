He leído la política de uso de IA de la asignatura.

# Declaración de uso de IA · Lab 2 · E020

## Entrada 1

- **Herramienta:** Claude (Claude Code, aplicación de escritorio)
- **Prompt (literal, copiado tal cual):**

      ayudame con esto siendo mi tutor y ayudandome a aprender.

- **Código recibido (el fragmento, o la ruta del archivo donde está):** no aplica
- **Dónde lo usé (parte, archivo o pregunta):** Parte 0 y Parte A (pasos A.1 a A.7)
- **Propósito (para qué lo necesitaba):** Te pedí ayuda para guiarme a enseñarme las órdenes que pone en el PDF.
- **Qué hace (con mis palabras; línea a línea si es corto):** Como tutor me explicaste cada paso con analogías para entenderlo.
- **Evidencia de ejecución:** no aplica

## Entrada 2

- **Herramienta:** Claude (Claude Code, aplicación de escritorio)
- **Prompt (literal, copiado tal cual):**

      el revisor peude ser cualquiera no ? de mis compañeros

      te he pasdo yo todos los archivos donde pone que el estudiante e020 tiene revisor ?

      o jesus fernandez?

- **Código recibido (el fragmento, o la ruta del archivo donde está):** no aplica
- **Dónde lo usé (parte, archivo o pregunta):** Paso A.4 (invitar al revisor) y Paso A.7 (código de clase)
- **Propósito (para qué lo necesitaba):** Porque está especificado en las primeras páginas que debemos tener un revisor, pero no aparece; se le ha colado al profesor.
- **Qué hace (con mis palabras; línea a línea si es corto):** Que necesito un revisor.
- **Evidencia de ejecución:** no aplica

## Entrada 3

- **Herramienta:** Claude (Claude Code, aplicación de escritorio)
- **Prompt (literal, copiado tal cual):**

      no funciona el navegador

      que debo de hacer dentro de la pagina esta

      pásame el código de cancelar

      pasame los dos codigos el de reservar y el de cancelar

      pasame los tres json para probar

- **Código recibido (el fragmento, o la ruta del archivo donde está):** no aplica
- **Dónde lo usé (parte, archivo o pregunta):** Parte B (pasos B.2 y B.3)
- **Propósito (para qué lo necesitaba):** Me ayudaste a probar la API.
- **Qué hace (con mis palabras; línea a línea si es corto):** Me ayudaste a probar la API.
- **Evidencia de ejecución:** no aplica

## Entrada 4

- **Herramienta:** Claude (Claude Code, aplicación de escritorio)
- **Prompt (literal, copiado tal cual):**

      donde esta lo de sonar

      de sonarqube que quieres

- **Código recibido (el fragmento, o la ruta del archivo donde está):** no aplica
- **Dónde lo usé (parte, archivo o pregunta):** Parte C (pasos C.1 a C.5)
- **Propósito (para qué lo necesitaba):** Encontrar los datos de SonarQube.
- **Qué hace (con mis palabras; línea a línea si es corto):** Me ayudaste a encontrar los datos de SonarQube.
- **Evidencia de ejecución:** no aplica

## Entrada 5

- **Herramienta:** Claude (Claude Code, aplicación de escritorio)
- **Prompt (literal, copiado tal cual):**

      Seguir con la D

      cuantas partes son ?

      vaamos

- **Código recibido (el fragmento, o la ruta del archivo donde está):** no aplica
- **Dónde lo usé (parte, archivo o pregunta):** Parte D (pasos D.1 a D.4)
- **Propósito (para qué lo necesitaba):** Me ayudé para seguir aprendiendo en forma de tutor, como antes.
- **Qué hace (con mis palabras; línea a línea si es corto):** Me ayudé para seguir aprendiendo en forma de tutor, como antes.
- **Evidencia de ejecución:** no aplica

## Entrada 6

- **Herramienta:** ChatGPT
- **Prompt (literal, copiado tal cual):**

      mejoramelo

- **Código recibido (el fragmento, o la ruta del archivo donde está):** no aplica
- **Dónde lo usé (parte, archivo o pregunta):** Paso D.3 (docs/adr/0001-arquitectura-hexagonal.md). Ese texto no se usó: el ADR final está reescrito con mis palabras.
- **Propósito (para qué lo necesitaba):** Lo usé para ayudarme en el maquillaje de un texto.
- **Qué hace (con mis palabras; línea a línea si es corto):** Lo usé para ayudarme en el maquillaje de un texto.
- **Evidencia de ejecución:** no aplica

## Entrada 7

- **Herramienta:** Claude (Claude Code, aplicación de escritorio)
- **Prompt (literal, copiado tal cual):**

      vamos con la siguiente

      eso hazlo tu

      hazlo tu ayudame como mi tutor y yo lo subo

- **Código recibido (el fragmento, o la ruta del archivo donde está):** la consulta corregida de `historial` en `src/citas_api/servicio_citas.py`:

      text(
          "SELECT id, profesional_id, especialidad, inicio, fin, estado FROM citas"
          " WHERE telefono = :t ORDER BY inicio"
      ),
      {"t": tel},

- **Dónde lo usé (parte, archivo o pregunta):** Parte E (pasos E.1 a E.5) y la descripción del PR #21, que redactó la IA y yo revisé y subí.
- **Propósito (para qué lo necesitaba):** Me ayudaste como tutor a hacer las pruebas.
- **Qué hace (con mis palabras; línea a línea si es corto):** Me ayudaste como tutor a hacer las pruebas. El `:t` hace que el teléfono vaya aparte como dato.
- **Evidencia de ejecución:** docs/evidencias/lab2/E7b_20261201T191605Z.txt y docs/evidencias/lab2/E6_20261201T191610Z.txt

## Entrada 8

- **Herramienta:** Gemini
- **Prompt (literal, copiado tal cual):**

      Actúa como revisor senior de código Python. Revisa este archivo como si fuera un Pull Request.
      Para cada problema indica: línea, principio o regla que incumple, gravedad (alta, media, baja)
      y una propuesta concreta de cambio. Incluye diseño (SOLID), seguridad, pruebas y estilo.

  (seguido del contenido de src/citas_api/servicio_citas.py)

- **Código recibido (el fragmento, o la ruta del archivo donde está):** no aplica (la revisión completa está en docs/evidencias/lab2/E8_revision-ia.md)
- **Dónde lo usé (parte, archivo o pregunta):** Paso F.2 y F.3 (docs/revision-estructural.md)
- **Propósito (para qué lo necesitaba):** La usé para que me revisara el código como un revisor.
- **Qué hace (con mis palabras; línea a línea si es corto):** La usé para que me revisara el código como un revisor.
- **Evidencia de ejecución:** docs/evidencias/lab2/E8_revision-ia.md

## Entrada 9

- **Herramienta:** Claude (Claude Code, aplicación de escritorio)
- **Prompt (literal, copiado tal cual):**

      pasamelo tu como en loas anteirores me pones la evidencia y yo lo mirok

      ponme la evidencia se te esta olvidando

- **Código recibido (el fragmento, o la ruta del archivo donde está):** no aplica
- **Dónde lo usé (parte, archivo o pregunta):** Parte F (pasos F.1 a F.3)
- **Propósito (para qué lo necesitaba):** Me ayudaste como tutor a revisar el código.
- **Qué hace (con mis palabras; línea a línea si es corto):** Me ayudaste como tutor a revisar el código.
- **Evidencia de ejecución:** no aplica

## Entrada 10

- **Herramienta:** Claude (Claude Code, aplicación de escritorio)
- **Prompt (literal, copiado tal cual):**

      pásame el código de errores, modelos y puertos

      sigue

- **Código recibido (el fragmento, o la ruta del archivo donde está):** src/citas_api/adaptadores/reloj_sistema.py, src/citas_api/adaptadores/notificador_smtp.py y los métodos `crear_esquema`, `citas_activas_de`, `obtener`, `actualizar` y `_consultar` de src/citas_api/adaptadores/repositorio_sql.py
- **Dónde lo usé (parte, archivo o pregunta):** Parte G (pasos G.1 a G.4). El código de dominio y `ReservarCita` lo transcribí del PDF de la guía; `CancelarCita` y `ConsultarHistorial` los escribí yo.
- **Propósito (para qué lo necesitaba):** Le pedí que me ayudase con parte del código.
- **Qué hace (con mis palabras; línea a línea si es corto):** `RelojSistema` es tan corto porque es una función que pasa la hora en ese momento. `actualizar` cambia el estado de la cita a cancelada.
- **Evidencia de ejecución:** docs/evidencias/lab2/E9_20261202T130403Z.txt

## Entrada 11

- **Herramienta:** Claude (Claude Code, aplicación de escritorio)
- **Prompt (literal, copiado tal cual):**

      33 passed, commit hecho, vamos con la G.6

      PR creado, vamos con la G.7

      rellename los huecos

      abreme el archivo que loo vea

      5 passed, vamos con la siguiente

      ponem a evidencia

- **Código recibido (el fragmento, o la ruta del archivo donde está):** en tests/unit/test_casos_de_uso.py, las pruebas `test_sin_profesionales_libres_lanza_sin_disponibilidad_y_no_notifica`, `test_cancelar_cita_inexistente_lanza_cita_no_encontrada`, `test_cancelar_cita_pasada_lanza_operacion_no_permitida`, `test_cancelar_con_24h_o_mas_se_permite` y `test_cancelar_con_menos_de_24h_se_rechaza`; el archivo tests/unit/test_api.py
- **Dónde lo usé (parte, archivo o pregunta):** Parte G (pasos G.5 a G.8) y las descripciones del PR #27 y del PR de las pruebas unitarias, que redactó la IA y yo revisé y subí. src/citas_api/api/app.py, src/citas_api/main.py, tests/unit/dobles.py y las dos primeras pruebas de test_casos_de_uso.py son de la guía.
- **Propósito (para qué lo necesitaba):** Me ayudaste como tutor con las pruebas.
- **Qué hace (con mis palabras; línea a línea si es corto):** Hay 2 SMS porque solo salieron bien dos reservas. La prueba de 24 h exactas existe porque antes el signo de menos hacía que un caso estuviese mal. `test_api.py` enchufa los dobles en la web en vez de PostgreSQL y Mailpit, y comprueba que devuelve 404 y 422.
- **Evidencia de ejecución:** docs/evidencias/lab2/E10b_20261202T140655Z.txt

## Entrada 12

- **Herramienta:** Claude (Claude Code, aplicación de escritorio)
- **Prompt (literal, copiado tal cual):**

      recuefad ponerme las evbidencias y yo l;as escribo con mis palabaras que no se olvice vamos con prisa rapidfo rapiod lo que no me necesites hazlo tu y vamos a ello

      E11a guardada con 2 broken, vamos con la siguiente

      ponme las evidencias y yo lo escribo

- **Código recibido (el fragmento, o la ruta del archivo donde está):** no aplica (la configuración de import-linter en pyproject.toml es de la guía)
- **Dónde lo usé (parte, archivo o pregunta):** Parte G (paso G.2) y Parte H (pasos H.1 a H.3), y la descripción del PR de import-linter, que redactó la IA y yo revisé y subí.
- **Propósito (para qué lo necesitaba):** Me ayudaste como tutor con la arquitectura.
- **Qué hace (con mis palabras; línea a línea si es corto):** Me ayudaste como tutor con la arquitectura.
- **Evidencia de ejecución:** no aplica

## Entrada 13

- **Herramienta:** Claude (Claude Code, aplicación de escritorio)
- **Prompt (literal, copiado tal cual):**

      #29 fusionado, pre-commit todo Passed

      ponme las evidencias y yo lo escribo

      hazlo tu dewsde mi navegador el punto 2 me refiero

      cuanto nso queda

      eso lo puedes escribir tu con mis palabras

- **Código recibido (el fragmento, o la ruta del archivo donde está):** no aplica (la regla .semgrep/reservasalud.yml y los archivos de plantillas/ son de la guía). La IA cambió la regla «main protegida» del repositorio con `gh api` (1 aprobación, Code Owners y los 4 checks obligatorios).
- **Dónde lo usé (parte, archivo o pregunta):** Parte I (pasos I.1 a I.6): ruleset de main (Paso I.5). Paso J.1: la IA rellenó la columna «Estado» de G0 a G3 (§7) y la columna v1.0.0 (§12) de docs/quality/PLAN-ACS.md con los datos medidos (Ruff, pytest y SonarQube).
- **Propósito (para qué lo necesitaba):** Me ayudaste como tutor con los gates.
- **Qué hace (con mis palabras; línea a línea si es corto):** Las políticas prohíben el merge, así que no se puede, y en el otro se necesita aprobación de una review, así que está bloqueado.
- **Evidencia de ejecución:** docs/evidencias/lab2/E14c_20261202T152840Z.txt

<!--
Si usáis IA: borrad la línea «No he usado IA.» y copiad el bloque de abajo una vez por cada uso,
numerando las entradas (## Entrada 1, ## Entrada 2…). La entrada de ejemplo sin tocar no cuenta.
Los siete campos son obligatorios; si fue solo como tutor o para la ortografía, escribid
«no aplica» en «Código recibido» y en «Evidencia de ejecución».

## Entrada N

- **Herramienta:**
- **Prompt (literal, copiado tal cual):**
- **Código recibido (el fragmento, o la ruta del archivo donde está):**
- **Dónde lo usé (parte, archivo o pregunta):**
- **Propósito (para qué lo necesitaba):**
- **Qué hace (con mis palabras; línea a línea si es corto):**
- **Evidencia de ejecución:**
-->
