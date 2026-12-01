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
