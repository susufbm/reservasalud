# ADR-0001: Refactorizar citas-api a puertos y adaptadores (arquitectura hexagonal)

- **Estado:** propuesta
- **Fecha:** 2026-12-01
- **Decisores:** El autor y el revisor (o Tech Lead).

## Contexto
El código es un lío (240 y 13), casi todo lo sabe una persona (80 %) y está pegado a la base de datos, correo y reloj, así que da miedo tocarlo aunque tenga nota A. Hay que ordenarlo para probar rápido sin Docker.

## Opciones consideradas
1. **Hexagonal (puertos y adaptadores):** deja probar sin Docker, pero pide algún archivo más.
2. **Capas clásicas sin inversión de dependencias:** son más fáciles al principio, pero siguen pegadas a la base de datos.
3. **No refactorizar y probar solo de extremo a extremo con Docker:** ahorra cambios hoy, pero es lento y deja el miedo.
4. **No hacer nada:** deja todo igual.
5. **Reescribir desde cero:** tarda demasiado.

## Decisión
Elijo la arquitectura hexagonal porque separa las reglas de la base de datos, el correo y el reloj, y así podemos probar sin Docker.

## Consecuencias
- Positivas: Las pruebas van rápido sin Docker y cualquiera puede tocar el código sin miedo.
- Negativas (lo que aceptamos pagar): Toca crear algún archivo más y currar un poco más al principio para ordenarlo.
- Cómo sabremos si nos equivocamos (indicador y umbral): Si las pruebas unitarias siguen pidiendo Docker, si reservar no baja de 13 o si el punto crítico de 240 no mejora.
